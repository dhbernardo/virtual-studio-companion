#!/usr/bin/env python3
"""Comprueba que los artefactos SDD cumplen el formato y son coherentes entre sí.

Uso: python validate.py [--root .] [--feature NNN] [--strict] [--json]
Sale con código 1 si hay errores (o avisos, con --strict).
"""

import argparse
import json
import re
import sys
from pathlib import Path

from sdd_common import (
    APPROVED,
    PENDING_MARKER,
    REQUIREMENT_ID,
    configure_output,
    feature_dirs,
    has_content,
    parse_tasks,
    read,
    requirement_blocks,
    section,
    state_of,
)
import sdd_projects

AGENTS_SOFT_LIMIT = 150
AGENTS_HARD_LIMIT = 300
EARS_KEYWORDS = re.compile(r"\b(CUANDO|MIENTRAS|SI|DONDE)\b")
SCRIPT_PLACEHOLDER = re.compile(r"\{\{[A-Z_]+\}\}")
STORY_ID = re.compile(r"\bHU-\d+\b")


class Report:
    def __init__(self):
        self.findings = []

    def error(self, where, message):
        self.findings.append({"severity": "error", "where": where, "message": message})

    def warning(self, where, message):
        self.findings.append({"severity": "warning", "where": where, "message": message})

    def count(self, severity):
        return sum(1 for finding in self.findings if finding["severity"] == severity)


def check_constitution(root, report):
    where = "docs/constitution.md"
    text = read(root / "docs" / "constitution.md")
    if not text or not text.strip():
        report.error(where, "no existe o está vacía")
        return
    for title in ("Misión", "Stack", "Principios"):
        if section(text, title) is None:
            report.error(where, f"falta la sección «{title}»")
    principles = re.findall(r"^###\s+P\d+\b", text, re.M)
    if len(principles) < 3:
        report.error(where, f"tiene {len(principles)} principios con formato «### P1 ...»; mínimo 3")
    elif len(principles) > 12:
        report.warning(where, f"tiene {len(principles)} principios; con más de 10 dejan de recordarse")
    blocks = re.split(r"^###\s+P\d+\b", text, flags=re.M)[1:]
    for index, block in enumerate(blocks, start=1):
        body = block.split("\n## ")[0]
        if not re.search(r"\*\*Verificación:\*\*\s*\S", body):
            report.error(where, f"el principio P{index} no dice cómo se verifica")
    if PENDING_MARKER.search(text):
        report.warning(where, "quedan marcadores [COMPLETAR] o [ACLARAR]")
    if SCRIPT_PLACEHOLDER.search(text):
        report.error(where, "quedan marcadores {{...}} de plantilla sin sustituir")


def check_agents(root, report):
    where = "AGENTS.md"
    text = read(root / "AGENTS.md")
    if not text or not text.strip():
        report.error(where, "no existe o está vacío")
        return
    lines = len(text.rstrip("\n").split("\n"))
    if lines > AGENTS_HARD_LIMIT:
        report.error(where, f"{lines} líneas; mover el detalle a docs/ (máximo recomendado: {AGENTS_SOFT_LIMIT})")
    elif lines > AGENTS_SOFT_LIMIT:
        report.warning(where, f"{lines} líneas; supera las {AGENTS_SOFT_LIMIT} recomendadas")
    commands = section(text, "Comandos")
    if commands is None:
        report.error(where, "falta la sección «Comandos»")
    elif not re.search(r"`[^`\n]+`", commands):
        report.error(where, "la sección «Comandos» no contiene comandos exactos entre comillas invertidas")
    if section(text, "L[íi]mites") is None:
        report.warning(where, "falta la sección «Límites» (lo que el agente nunca debe hacer)")
    if "constitution.md" not in text:
        report.warning(where, "no enlaza a docs/constitution.md")
    if PENDING_MARKER.search(text) or SCRIPT_PLACEHOLDER.search(text):
        report.error(where, "quedan marcadores sin completar")

    claude = read(root / "CLAUDE.md")
    if claude is not None and "@AGENTS.md" not in claude:
        report.warning("CLAUDE.md", "existe pero no importa @AGENTS.md: ese agente no leerá AGENTS.md")
    if (root / "CLAUDE.local.md").is_file() and claude is None:
        report.warning("CLAUDE.local.md", "existe sin un CLAUDE.md que importe @AGENTS.md: desactiva la lectura de AGENTS.md")


def check_spec(name, text, report):
    where = f"specs/{name}/spec.md"
    approved = state_of(text) == APPROVED
    if state_of(text) is None:
        report.error(where, "falta la línea «> **Estado:** Borrador | Aprobado»")
    if SCRIPT_PLACEHOLDER.search(text):
        report.error(where, "quedan marcadores {{...}} de plantilla sin sustituir")

    pending = PENDING_MARKER.findall(text)
    if pending and approved:
        report.error(where, f"está aprobada con {len(pending)} marcadores [ACLARAR] / [COMPLETAR] sin resolver")
    elif pending:
        report.warning(where, f"{len(pending)} marcadores [ACLARAR] / [COMPLETAR] por resolver")

    if not STORY_ID.search(text):
        report.error(where, "no hay historias de usuario (HU-01 ...)")
    elif not re.search(r"HU-\d+\s*\(P[123]\)", text):
        report.warning(where, "las historias de usuario no llevan prioridad (P1, P2, P3)")

    blocks = requirement_blocks(text)
    if not blocks:
        report.error(where, "no hay requisitos funcionales con formato «### RF-001: ...»")
    for requirement, block in blocks.items():
        if not re.search(r"\bDEBE\b", block):
            report.error(where, f"{requirement} no usa «el sistema DEBE» (sintaxis EARS)")
        if "```gherkin" not in block or not re.search(r"^\s*Escenario( esquema)?:", block, re.M):
            report.error(where, f"{requirement} no tiene ningún escenario Gherkin")
        elif not (re.search(r"^\s*Cuando\b", block, re.M) and re.search(r"^\s*Entonces\b", block, re.M)):
            report.error(where, f"{requirement}: su escenario no tiene «Cuando» y «Entonces»")
    if blocks and not any(EARS_KEYWORDS.search(block) for block in blocks.values()):
        report.warning(where, "todos los requisitos son universales; revisar si faltan eventos, estados o errores")
    if blocks and not any(re.search(r"\bSI\b.*\bENTONCES\b", block, re.S) for block in blocks.values()):
        report.warning(where, "ningún requisito cubre un comportamiento no deseado (SI ... ENTONCES ...)")

    if not has_content(section(text, "Fuera de alcance")):
        note = report.error if approved else report.warning
        note(where, "la sección «Fuera de alcance» falta o está vacía")
    if not has_content(section(text, "Casos l[íi]mite")):
        report.warning(where, "la sección «Casos límite» falta o está vacía")
    return set(blocks)


def check_plan(name, text, requirements, spec_state, report):
    where = f"specs/{name}/plan.md"
    state = state_of(text)
    if state is None:
        report.error(where, "falta la línea «> **Estado:** ...»")
    if SCRIPT_PLACEHOLDER.search(text):
        report.error(where, "quedan marcadores {{...}} de plantilla sin sustituir")
    if state != APPROVED:
        return
    if spec_state != APPROVED:
        report.error(where, "está aprobado, pero spec.md no lo está")
    if PENDING_MARKER.search(text):
        report.error(where, "está aprobado con marcadores [ACLARAR] / [COMPLETAR] sin resolver")
    mentioned = set(REQUIREMENT_ID.findall(text))
    missing = sorted(requirements - mentioned)
    if missing:
        report.error(where, f"no dice cómo se implementan: {', '.join(missing)}")
    unknown = sorted(mentioned - requirements)
    if unknown:
        report.error(where, f"menciona requisitos que no existen en spec.md: {', '.join(unknown)}")
    for title in ("Riesgos", "Estrategia de pruebas", "Cumplimiento de la constituci[óo]n"):
        if not has_content(section(text, title)):
            report.error(where, f"la sección «{title.replace('[óo]', 'ó')}» falta o está vacía")
    audit = section(text, "Auditor[íi]a de consistencia")
    if audit is None or not re.search(r"\*\*Resultado:\*\*\s*APROBADA", audit):
        report.error(where, "está aprobado sin una auditoría de consistencia con resultado APROBADA (puerta 2)")


def check_tasks(name, text, requirements, plan_state, report):
    where = f"specs/{name}/tasks.md"
    state = state_of(text)
    if state is None:
        report.error(where, "falta la línea «> **Estado:** ...»")
    if SCRIPT_PLACEHOLDER.search(text):
        report.error(where, "quedan marcadores {{...}} de plantilla sin sustituir")
    phases = parse_tasks(text)
    tasks = [task for phase in phases for task in phase["tasks"]]
    if state != APPROVED:
        if any(task["done"] for task in tasks):
            report.error(where, "hay tareas marcadas como hechas, pero tasks.md no está aprobado")
        return
    if plan_state != APPROVED:
        report.error(where, "está aprobado, pero plan.md no lo está")
    if not tasks:
        report.error(where, "no hay tareas con formato «- [ ] **T01** título»")
        return
    if any(phase["number"] == 0 for phase in phases):
        report.error(where, "hay tareas fuera de una sección «## Fase N: nombre»")

    identifiers = [task["id"] for task in tasks]
    duplicated = sorted({identifier for identifier in identifiers if identifiers.count(identifier) > 1})
    if duplicated:
        report.error(where, f"identificadores repetidos: {', '.join(duplicated)}")

    covered = set()
    for task in tasks:
        body = task["body"]
        if not re.search(r"Hecho cuando:\s*\S", body):
            report.error(where, f"{task['id']} no tiene «Hecho cuando:»")
        if not re.search(r"Requisitos:\s*\S", body):
            report.warning(where, f"{task['id']} no indica qué requisitos cubre")
        covered |= set(REQUIREMENT_ID.findall(body))
    missing = sorted(requirements - covered)
    if missing:
        report.error(where, f"ninguna tarea cubre: {', '.join(missing)}")
    unknown = sorted(covered - requirements)
    if unknown:
        report.error(where, f"hay tareas que citan requisitos inexistentes: {', '.join(unknown)}")

    # Las fases se implementan en orden: no puede haber trabajo hecho después de una fase incompleta
    incomplete_seen = False
    for phase in phases:
        if incomplete_seen and any(task["done"] for task in phase["tasks"]):
            report.error(where, f"la fase {phase['number']} tiene tareas hechas con una fase anterior incompleta")
        if any(not task["done"] for task in phase["tasks"]):
            incomplete_seen = True


def check_feature(directory, report, projects=()):
    name = directory.name
    spec = read(directory / "spec.md")
    if spec is None:
        report.error(f"specs/{name}", "falta spec.md")
        return
    requirements = check_spec(name, spec, report)
    plan = read(directory / "plan.md")
    tasks = read(directory / "tasks.md")
    if plan is not None:
        check_plan(name, plan, requirements, state_of(spec), report)
    if tasks is not None:
        check_tasks(name, tasks, requirements, state_of(plan), report)
    if projects:
        sdd_projects.check_feature(name, directory, projects, report)


def main():
    configure_output()
    parser = argparse.ArgumentParser(description="Valida los artefactos SDD de un proyecto.")
    parser.add_argument("--root", default=".", help="raíz del proyecto (por defecto: .)")
    parser.add_argument("--feature", help="validar solo la funcionalidad cuyo nombre contenga este texto")
    parser.add_argument("--strict", action="store_true", help="trata los avisos como errores")
    parser.add_argument("--json", action="store_true", help="salida en JSON")
    options = parser.parse_args()

    root = Path(options.root).resolve()
    report = Report()
    projects = sdd_projects.declared_projects(root)
    if not options.feature:
        check_constitution(root, report)
        check_agents(root, report)
        if projects:
            sdd_projects.check_foundation(root, projects, report)

    directories = feature_dirs(root)
    numbers = [entry.name[:3] for entry in directories]
    for number in sorted({number for number in numbers if numbers.count(number) > 1}):
        report.error("specs/", f"hay más de una carpeta con el número {number}")
    if options.feature:
        directories = [entry for entry in directories if options.feature in entry.name]
        if not directories:
            report.error("specs/", f"no hay ninguna funcionalidad que contenga «{options.feature}»")
    for directory in directories:
        check_feature(directory, report, projects)

    errors, warnings = report.count("error"), report.count("warning")
    if options.json:
        print(json.dumps({"errors": errors, "warnings": warnings, "findings": report.findings}, indent=2, ensure_ascii=False))
    else:
        for finding in report.findings:
            label = "ERROR" if finding["severity"] == "error" else "AVISO"
            print(f"[{label}] {finding['where']}: {finding['message']}")
        print(f"\n{len(directories)} funcionalidades revisadas: {errors} errores, {warnings} avisos.")
    return 1 if errors or (options.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
