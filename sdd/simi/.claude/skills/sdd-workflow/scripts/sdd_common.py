"""Lectura compartida de los artefactos SDD (specs/NNN-nombre/{spec,plan,tasks}.md)."""

import re
import sys
from pathlib import Path

FEATURE_DIR = re.compile(r"^(\d{3})-([a-z0-9][a-z0-9-]*)$")
STATE_LINE = re.compile(r"^>\s*\*\*Estado:\*\*\s*(\w+)", re.M)
PHASE_HEADING = re.compile(r"^##\s+Fase\s+(\d+)\s*[:.-]?\s*(.*)$")
TASK_LINE = re.compile(r"^- \[( |x|X)\] \*\*(T\d+)\*\*\s*(\[P\])?\s*(.*)$")
REQUIREMENT_HEADING = re.compile(r"^###\s+(RF-\d+)\b[:\s]*(.*)$", re.M)
REQUIREMENT_ID = re.compile(r"\bRF-\d+\b")
PENDING_MARKER = re.compile(r"\[(ACLARAR|COMPLETAR)\b[^\]]*\]")

APPROVED = "Aprobado"
DRAFT = "Borrador"


def configure_output():
    """Salida en UTF-8 también en consolas de Windows."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def read(path):
    try:
        return Path(path).read_text(encoding="utf-8-sig")
    except OSError:
        return None


def section(text, title_pattern):
    """Cuerpo de la sección de nivel 2 cuyo título cumple el patrón, o None."""
    match = re.search(rf"^##\s+(?:\d+\.\s*)?{title_pattern}.*$", text, re.M | re.I)
    if not match:
        return None
    rest = text[match.end():]
    following = re.search(r"^##\s", rest, re.M)
    return rest[: following.start()] if following else rest


def has_content(body):
    """Hay algo más que comentarios, marcadores y líneas vacías."""
    if body is None:
        return False
    cleaned = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    cleaned = PENDING_MARKER.sub("", cleaned)
    return bool(re.search(r"\w", cleaned))


def state_of(text):
    """Estado declarado en la cabecera del artefacto, o None si no existe o no lo declara."""
    if text is None:
        return None
    match = STATE_LINE.search(text)
    return match.group(1) if match else None


def feature_dirs(root):
    specs = Path(root) / "specs"
    if not specs.is_dir():
        return []
    return sorted(entry for entry in specs.iterdir() if entry.is_dir() and FEATURE_DIR.match(entry.name))


def next_feature_number(root):
    numbers = [int(FEATURE_DIR.match(entry.name).group(1)) for entry in feature_dirs(root)]
    return max(numbers, default=0) + 1


def parse_tasks(text):
    """Devuelve las fases de tasks.md con sus tareas.

    [{"number": 1, "name": "Dominio", "tasks": [{"id", "done", "parallel", "title", "body"}]}]
    """
    phases = []
    current_task = None
    for line in (text or "").split("\n"):
        heading = PHASE_HEADING.match(line)
        if heading:
            phases.append({"number": int(heading.group(1)), "name": heading.group(2).strip(), "tasks": []})
            current_task = None
            continue
        task = TASK_LINE.match(line)
        if task:
            if not phases:
                phases.append({"number": 0, "name": "Sin fase", "tasks": []})
            current_task = {
                "id": task.group(2),
                "done": task.group(1).lower() == "x",
                "parallel": task.group(3) is not None,
                "title": task.group(4).strip(),
                "body": "",
            }
            phases[-1]["tasks"].append(current_task)
            continue
        if current_task is not None:
            if line.startswith("#"):
                current_task = None
            else:
                current_task["body"] += line + "\n"
    return phases


def requirement_blocks(spec_text):
    """{"RF-001": "texto de su sección"} a partir de los encabezados ### RF-NNN."""
    text = spec_text or ""
    matches = list(REQUIREMENT_HEADING.finditer(text))
    blocks = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        next_section = re.search(r"^##\s", text[match.end():end], re.M)
        if next_section:
            end = match.end() + next_section.start()
        blocks[match.group(1)] = text[match.start():end]
    return blocks


def feature_summary(directory):
    """Estado derivado de una funcionalidad a partir de sus archivos."""
    directory = Path(directory)
    spec = read(directory / "spec.md")
    plan = read(directory / "plan.md")
    tasks = read(directory / "tasks.md")

    phases = parse_tasks(tasks)
    all_tasks = [task for phase in phases for task in phase["tasks"]]
    done = sum(1 for task in all_tasks if task["done"])
    pending_phase = next((phase for phase in phases if any(not task["done"] for task in phase["tasks"])), None)
    next_task = (
        next(task for task in pending_phase["tasks"] if not task["done"]) if pending_phase else None
    )

    spec_state, plan_state, tasks_state = state_of(spec), state_of(plan), state_of(tasks)

    if spec is None:
        stage, action = "especificar", "Redactar spec.md"
    elif spec_state != APPROVED:
        stage, action = "aclarar", "Resolver aclaraciones y aprobar spec.md (puerta 1)"
    elif plan is None or plan_state != APPROVED:
        stage, action = "planificar", "Redactar plan.md, auditarlo y aprobarlo (puerta 2)"
    elif tasks is None or tasks_state != APPROVED or not all_tasks:
        stage, action = "desglosar", "Redactar y aprobar tasks.md"
    elif pending_phase is not None:
        stage = "implementar"
        action = f"Implementar la fase {pending_phase['number']}: {pending_phase['name']}"
    else:
        stage, action = "cerrada", "Nada pendiente"

    return {
        "name": directory.name,
        "stage": stage,
        "next_action": action,
        "states": {"spec": spec_state, "plan": plan_state, "tasks": tasks_state},
        "tasks_total": len(all_tasks),
        "tasks_done": done,
        "current_phase": (
            {
                "number": pending_phase["number"],
                "name": pending_phase["name"],
                "pending": [task["id"] for task in pending_phase["tasks"] if not task["done"]],
            }
            if pending_phase
            else None
        ),
        "next_task": f"{next_task['id']} {next_task['title']}" if next_task else None,
    }
