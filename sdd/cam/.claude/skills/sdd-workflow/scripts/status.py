#!/usr/bin/env python3
"""Muestra en qué etapa está cada funcionalidad y cuál es la siguiente acción.

Uso: python status.py [--root .] [--feature NNN] [--json]
"""

import argparse
import json
import sys
from pathlib import Path

from sdd_common import configure_output, feature_dirs, feature_summary, read
from sdd_projects import declared_projects, project_progress

STAGES = ["especificar", "aclarar", "planificar", "desglosar", "implementar", "cerrada"]


def main():
    configure_output()
    parser = argparse.ArgumentParser(description="Estado de las funcionalidades SDD.")
    parser.add_argument("--root", default=".", help="raíz del proyecto (por defecto: .)")
    parser.add_argument("--feature", help="número o nombre de una funcionalidad concreta")
    parser.add_argument("--json", action="store_true", help="salida en JSON")
    options = parser.parse_args()

    root = Path(options.root).resolve()
    foundation = {
        "constitution": (root / "docs" / "constitution.md").is_file()
        and (root / "docs" / "constitution.md").stat().st_size > 0,
        "agents": (root / "AGENTS.md").is_file() and (root / "AGENTS.md").stat().st_size > 0,
    }
    directories = feature_dirs(root)
    if options.feature:
        directories = [entry for entry in directories if options.feature in entry.name]
    projects = declared_projects(root)
    features = []
    for entry in directories:
        summary = feature_summary(entry)
        summary["projects"] = project_progress(read(entry / "tasks.md"), projects) if projects else []
        features.append(summary)

    if options.json:
        print(json.dumps({"foundation": foundation, "projects": projects, "features": features}, indent=2, ensure_ascii=False))
        return 0

    print("Base del proyecto")
    print(f"  docs/constitution.md : {'presente' if foundation['constitution'] else 'FALTA'}")
    print(f"  AGENTS.md            : {'presente' if foundation['agents'] else 'FALTA'}")
    if not foundation["constitution"]:
        print("  Siguiente acción: crear la constitución.")
    elif not foundation["agents"]:
        print("  Siguiente acción: crear AGENTS.md.")

    if projects:
        print("\nProyectos declarados")
        for project in projects:
            depends = f" (depende de: {', '.join(project['depends_on'])})" if project["depends_on"] else ""
            print(f"  {project['name']:<12} {project['folder']}/{depends}")

    print("\nFuncionalidades")
    if not features:
        print("  (ninguna en specs/)")
    for feature in features:
        position = STAGES.index(feature["stage"]) + 1
        print(f"\n  {feature['name']}")
        print(f"    Etapa     : {feature['stage']} ({position}/{len(STAGES)})")
        if feature["tasks_total"] and feature["stage"] in ("implementar", "cerrada"):
            print(f"    Tareas    : {feature['tasks_done']}/{feature['tasks_total']}")
        if feature["projects"] and feature["stage"] in ("implementar", "cerrada"):
            parts = [f"{item['name']} {item['done']}/{item['total']}" for item in feature["projects"]]
            print(f"    Proyectos : {' · '.join(parts)}")
        phase = feature["current_phase"]
        if feature["stage"] == "implementar" and phase:
            print(f"    Fase      : {phase['number']} - {phase['name']} (pendientes: {', '.join(phase['pending'])})")
            print(f"    Siguiente : {feature['next_task']}")
        print(f"    Acción    : {feature['next_action']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
