"""Modo de varios proyectos: se activa solo si la constitución tiene la sección «## Proyectos».

Sin esa sección, declared_projects() devuelve [] y ninguna comprobación de este módulo se ejecuta.
"""

import re
from pathlib import Path

from sdd_common import (
    APPROVED,
    PENDING_MARKER,
    has_content,
    parse_tasks,
    read,
    section,
    state_of,
)

AGENTS_SOFT_LIMIT = 150
PHASE_PROJECT = re.compile(r"^([\w.-]+)\s*(?:—|–|-|:)\s*\S")
APPLIES_TO = re.compile(r"\*\*Aplica a:\*\*\s*(.+)")


def _clean(cell):
    return cell.strip().strip("`*").strip()


def declared_projects(root):
    """Proyectos declarados en la constitución: [{"name", "folder", "depends_on"}]."""
    text = read(Path(root) / "docs" / "constitution.md")
    if not text:
        return []
    body = section(re.sub(r"<!--.*?-->", "", text, flags=re.S), "Proyectos")
    if body is None:
        return []
    projects = []
    for line in body.split("\n"):
        line = line.strip()
        if not line.startswith("|") or PENDING_MARKER.search(line):
            continue
        cells = [_clean(cell) for cell in line.strip("|").split("|")]
        if len(cells) < 2 or not cells[0] or cells[0].lower() == "proyecto" or set(cells[0]) <= set("-: "):
            continue
        depends_raw = cells[2] if len(cells) > 2 else ""
        depends_on = [_clean(item) for item in re.split(r"[,;]", depends_raw)]
        projects.append({
            "name": cells[0],
            "folder": cells[1].rstrip("/"),
            "depends_on": [item for item in depends_on if item and set(item) - set("—–- ")],
        })
    return projects


def phase_project(phase_name, project_names):
    """Proyecto al que pertenece una fase titulada «proyecto — nombre», o None."""
    match = PHASE_PROJECT.match(phase_name)
    return match.group(1) if match and match.group(1) in project_names else None


def project_progress(tasks_text, projects):
    """Avance por proyecto: [{"name", "total", "done"}], en el orden de aparición en tasks.md."""
    names = [project["name"] for project in projects]
    progress = {}
    for phase in parse_tasks(tasks_text):
        name = phase_project(phase["name"], names)
        if name is None:
            continue
        entry = progress.setdefault(name, {"name": name, "total": 0, "done": 0})
        entry["total"] += len(phase["tasks"])
        entry["done"] += sum(1 for task in phase["tasks"] if task["done"])
    return list(progress.values())


def affected_projects(plan_text, projects):
    """Proyectos declarados que el plan nombra en su sección «Proyectos afectados»."""
    body = section(plan_text or "", "Proyectos afectados") or ""
    return [project["name"] for project in projects if re.search(rf"\b{re.escape(project['name'])}\b", body)]


def check_foundation(root, projects, report):
    """Coherencia de la declaración de proyectos y de sus AGENTS.md."""
    root = Path(root)
    where = "docs/constitution.md"
    names = [project["name"] for project in projects]
    for name in sorted({name for name in names if names.count(name) > 1}):
        report.error(where, f"el proyecto «{name}» está declarado más de una vez")

    for project in projects:
        for dependency in project["depends_on"]:
            if dependency not in names:
                report.error(where, f"«{project['name']}» depende de «{dependency}», que no está declarado")
            elif dependency == project["name"]:
                report.error(where, f"«{project['name']}» depende de sí mismo")

        folder = root / project["folder"]
        if not folder.is_dir():
            report.error(where, f"la carpeta «{project['folder']}/» del proyecto «{project['name']}» no existe")
            continue
        agents_where = f"{project['folder']}/AGENTS.md"
        agents = read(folder / "AGENTS.md")
        if not agents or not agents.strip():
            report.error(agents_where, "no existe o está vacío")
            continue
        commands = section(agents, "Comandos")
        if commands is None or not re.search(r"`[^`\n]+`", commands):
            report.error(agents_where, "falta la sección «Comandos» con comandos exactos entre comillas invertidas")
        lines = len(agents.rstrip("\n").split("\n"))
        if lines > AGENTS_SOFT_LIMIT:
            report.warning(agents_where, f"{lines} líneas; supera las {AGENTS_SOFT_LIMIT} recomendadas")
        if PENDING_MARKER.search(agents):
            report.error(agents_where, "quedan marcadores sin completar")

    constitution = read(root / "docs" / "constitution.md") or ""
    for match in APPLIES_TO.finditer(constitution):
        for item in re.split(r"[,;]| y ", match.group(1)):
            target = _clean(item).rstrip(".")
            if target and target.lower() != "todos" and target not in names and not PENDING_MARKER.search(item):
                report.error(where, f"un principio se aplica a «{target}», que no es un proyecto declarado")


def check_feature(name, directory, projects, report):
    """Comprobaciones de plan.md y tasks.md propias del modo de varios proyectos."""
    directory = Path(directory)
    names = [project["name"] for project in projects]
    plan = read(directory / "plan.md")
    tasks = read(directory / "tasks.md")
    affected = affected_projects(plan, projects)

    if plan is not None and state_of(plan) == APPROVED:
        where = f"specs/{name}/plan.md"
        if not affected:
            report.error(where, "la sección «Proyectos afectados» falta o no nombra ningún proyecto declarado")
        for project in affected:
            if not re.search(rf"^###\s+{re.escape(project)}\b", plan, re.M):
                report.error(where, f"no hay una subsección «### {project}» con el diseño de ese proyecto")
        if len(affected) > 1 and not has_content(section(plan, "Contratos entre proyectos")):
            report.error(where, "afecta a varios proyectos y falta la sección «Contratos entre proyectos»")

    if tasks is not None and state_of(tasks) == APPROVED:
        where = f"specs/{name}/tasks.md"
        phases = parse_tasks(tasks)
        owners = []
        for phase in phases:
            owner = phase_project(phase["name"], names)
            owners.append(owner)
            if owner is None:
                report.error(where, f"la fase {phase['number']} no empieza por un proyecto declarado («proyecto — nombre»)")
            elif affected and owner not in affected:
                report.error(where, f"la fase {phase['number']} es de «{owner}», que el plan no lista como afectado")
        for project in affected:
            if project not in owners:
                report.warning(where, f"el plan afecta a «{project}» y no hay ninguna fase de ese proyecto")
        for project in projects:
            own = [index for index, owner in enumerate(owners) if owner == project["name"]]
            for dependency in project["depends_on"]:
                theirs = [index for index, owner in enumerate(owners) if owner == dependency]
                if own and theirs and min(own) < max(theirs):
                    report.warning(
                        where,
                        f"hay fases de «{project['name']}» antes de terminar las de «{dependency}», del que depende",
                    )

