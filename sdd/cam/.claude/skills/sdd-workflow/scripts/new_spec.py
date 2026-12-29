#!/usr/bin/env python3
"""Crea la carpeta de una funcionalidad nueva: specs/NNN-nombre/ con spec.md, plan.md y tasks.md.

Uso: python new_spec.py <nombre-corto> [--title "Título legible"] [--root .] [--json]
"""

import argparse
import datetime
import json
import re
import sys
import unicodedata
from pathlib import Path

from sdd_common import configure_output, next_feature_number

TEMPLATES = {"spec.template.md": "spec.md", "plan.template.md": "plan.md", "tasks.template.md": "tasks.md"}


def slugify(text):
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return slug


def main():
    configure_output()
    parser = argparse.ArgumentParser(description="Crea la carpeta de una funcionalidad SDD.")
    parser.add_argument("name", help="nombre corto de la funcionalidad, por ejemplo: password-reset")
    parser.add_argument("--title", help="título legible; por defecto se deriva del nombre")
    parser.add_argument("--root", default=".", help="raíz del proyecto (por defecto: .)")
    parser.add_argument("--json", action="store_true", help="salida en JSON")
    options = parser.parse_args()

    slug = slugify(options.name)
    if not slug:
        print("El nombre debe contener letras o números.", file=sys.stderr)
        return 2

    root = Path(options.root).resolve()
    existing = [entry.name for entry in (root / "specs").glob(f"[0-9][0-9][0-9]-{slug}")]
    if existing:
        print(f"Ya existe una funcionalidad con ese nombre: specs/{existing[0]}", file=sys.stderr)
        return 2

    number = f"{next_feature_number(root):03d}"
    folder = root / "specs" / f"{number}-{slug}"
    folder.mkdir(parents=True)

    typed = options.name.strip()
    title = options.title or (typed if typed != slug else slug.replace("-", " ").capitalize())
    values = {
        "{{FEATURE_ID}}": number,
        "{{FEATURE_NAME}}": slug,
        "{{FEATURE_TITLE}}": title,
        "{{DATE}}": datetime.date.today().isoformat(),
    }
    templates_dir = Path(__file__).resolve().parent.parent / "templates"
    created = []
    for template_name, target_name in TEMPLATES.items():
        content = (templates_dir / template_name).read_text(encoding="utf-8")
        for placeholder, value in values.items():
            content = content.replace(placeholder, value)
        (folder / target_name).write_text(content, encoding="utf-8", newline="\n")
        created.append(f"specs/{folder.name}/{target_name}")

    warnings = []
    if not (root / "docs" / "constitution.md").is_file():
        warnings.append("No existe docs/constitution.md: crear la constitución antes de especificar.")
    if not (root / "AGENTS.md").is_file():
        warnings.append("No existe AGENTS.md en la raíz.")

    if options.json:
        print(json.dumps({"feature": folder.name, "directory": f"specs/{folder.name}", "files": created, "warnings": warnings}, indent=2, ensure_ascii=False))
    else:
        print(f"Funcionalidad creada: specs/{folder.name}")
        for path in created:
            print(f"  - {path}")
        for warning in warnings:
            print(f"AVISO: {warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
