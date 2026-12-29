#!/usr/bin/env python3
"""Auditoría heurística de animaciones en Jetpack Compose.

Sin dependencias: python audit_animations.py [dir] [--strict]
"""

import argparse
import os
import re
import sys

SKIP_DIRS = {"build", ".gradle", ".git", ".idea", "node_modules"}

# Llamadas que aceptan el parámetro `label`
LABELLED_CALLS = re.compile(
    r"(?<![\w.])(animate(?:Float|Color|Dp|Int|IntOffset|IntSize|Offset|Size|Rect|Value)AsState"
    r"|updateTransition|rememberInfiniteTransition|AnimatedContent|Crossfade)\s*\("
    r"|\.(animate(?:Float|Color|Dp|Int|IntOffset|IntSize|Offset|Size|Rect|Value))\s*\("
)

BARE_TRANSITION_CALL = re.compile(
    r"\.(animate(?:Float|Color|Dp|Int|IntOffset|IntSize|Offset|Size|Rect|Value))\s*\{"
)

# (código, severidad, patrón, mensaje)
LINE_RULES = [
    (
        "ANIM002",
        "error",
        re.compile(r"\.swipeable\s*\(|\brememberSwipeableState\s*\("),
        "API swipeable obsoleta; usar AnchoredDraggable",
    ),
    (
        "ANIM002",
        "error",
        re.compile(r"\.animateItemPlacement\s*\("),
        "animateItemPlacement obsoleto; usar Modifier.animateItem()",
    ),
    (
        "ANIM003",
        "warning",
        re.compile(r"=\s*Animatable\s*\("),
        "Animatable fuera de remember: se recrea en cada recomposición",
    ),
]

COMMENT_LINE = re.compile(r"^\s*(?://|/\*|\*)")
DECLARATION = re.compile(r"\bfun\s+(?:<[^>]*>\s*)?(?:[\w.<>?, ]+\.)?$")


def walk(root):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith(".kt"):
                yield os.path.join(current, name)


def call_arguments(source, open_paren):
    """Texto entre el paréntesis de apertura y su cierre, o None si no cierra."""
    depth = 0
    for index in range(open_paren, len(source)):
        char = source[index]
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return source[open_paren + 1:index]
    return None


def audit_file(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        source = handle.read()
    findings = []

    for match in LABELLED_CALLS.finditer(source):
        line_start = source.rfind("\n", 0, match.start()) + 1
        prefix = source[line_start:match.start()]
        if COMMENT_LINE.match(prefix) or DECLARATION.search(prefix) or prefix.lstrip().startswith("import "):
            continue
        arguments = call_arguments(source, match.end() - 1)
        if arguments is None or re.search(r"\blabel\s*=", arguments):
            continue
        name = match.group(1) or match.group(2)
        line = source.count("\n", 0, match.start()) + 1
        findings.append((path, line, "ANIM001", "warning", f"{name} sin parámetro label"))

    for number, text in enumerate(source.split("\n"), start=1):
        if COMMENT_LINE.match(text) or text.lstrip().startswith("import "):
            continue
        # Propiedad de transición llamada solo con lambda final: no puede llevar label
        bare = BARE_TRANSITION_CALL.search(text)
        if bare:
            findings.append(
                (path, number, "ANIM001", "warning", f"{bare.group(1)} sin parámetro label")
            )
        for code, severity, pattern, message in LINE_RULES:
            if not pattern.search(text):
                continue
            if code == "ANIM003" and "remember" in text:
                continue
            findings.append((path, number, code, severity, message))

    return findings


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Auditoría heurística de animaciones en Jetpack Compose."
    )
    parser.add_argument("root", nargs="?", default=".", help="directorio a analizar (por defecto: .)")
    parser.add_argument("--strict", action="store_true", help="trata los avisos como errores")
    options = parser.parse_args()

    root = os.path.abspath(options.root)
    if not os.path.isdir(root):
        print(f"No existe el directorio: {root}", file=sys.stderr)
        return 2

    files = list(walk(root))
    findings = sorted(
        (finding for path in files for finding in audit_file(path)),
        key=lambda finding: (finding[0], finding[1]),
    )

    for path, line, code, severity, message in findings:
        location = os.path.relpath(path).replace("\\", "/")
        print(f"{location}:{line} [{code}] {severity}: {message}")

    errors = sum(1 for finding in findings if finding[3] == "error")
    warnings = len(findings) - errors
    print(f"\n{len(files)} archivos Kotlin analizados: {errors} errores, {warnings} avisos.")

    return 1 if errors or (options.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
