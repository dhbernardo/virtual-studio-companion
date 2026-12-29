#!/usr/bin/env python3
"""Auditoría de fronteras entre módulos de la app Android.

Sin dependencias: python audit_modules.py [carpeta-del-proyecto] [--strict]
"""

import argparse
import os
import re
import sys

INCLUDE = re.compile(r'"(:[\w:.-]+)"')
INCLUDE_CALL = re.compile(r"\binclude\s*\(([^)]*)\)", re.S)
# project(":core:unity").projectDir = file("core/unity/unityLibrary")  |  = unityModule (un val con file("…"))
PROJECT_DIR = re.compile(r'project\s*\(\s*"(:[\w:.-]+)"\s*\)\s*\.projectDir\s*=\s*(?:file\s*\(\s*"([^"]+)"\s*\)|(\w+))')
FILE_VAL = re.compile(r'val\s+(\w+)\s*=\s*file\s*\(\s*"([^"]+)"\s*\)')
PROJECT_DEP = re.compile(r'(\w+)\s*\(\s*(?:platform\s*\(\s*)?project\s*\(\s*(?:path\s*=\s*)?"(:[\w:.-]+)"')
ACCESSOR_DEP = re.compile(r"(\w+)\s*\(\s*(?:platform\s*\(\s*)?projects((?:\.[a-z][\w]*)+)\s*\)")
STRING_DEP = re.compile(r'\w+\s*\(\s*"([\w.-]+:[\w.-]+:[^"]+)"')
DYNAMIC_VERSION = re.compile(r'"[^"\n]*(?:\d\.\+|\+"|latest\.(?:release|integration))')
ANDROID_PLUGIN = re.compile(r"\.android\.(?:application|library|feature)|\bandroid\s*\{")
ANDROID_IMPORT = re.compile(r"^\s*import\s+(android|androidx)\.")

CORE_SUPPORT = {"model", "common", "designsystem", "ui", "testing"}
SKIP_DIRS = {"build", ".gradle", ".git", ".idea"}


def kind_of(module):
    """Clasifica un módulo por su ruta de Gradle."""
    parts = module.strip(":").split(":")
    if parts == ["app"]:
        return "app", None
    if parts[0] == "feature" and len(parts) == 3 and parts[2] in ("domain", "presentation"):
        return f"feature-{parts[2]}", parts[1]
    if parts[0] == "core" and len(parts) == 2:
        return (f"core-{parts[1]}" if parts[1] in CORE_SUPPORT else "adapter"), parts[1]
    return "other", None


def is_test_configuration(configuration):
    return configuration.startswith(("test", "androidTest"))


def check_dependency(source, target):
    """Devuelve (severidad, mensaje) si la dependencia source -> target rompe una regla."""
    source_kind, source_name = kind_of(source)
    target_kind, target_name = kind_of(target)

    if target_kind == "app":
        return "error", "ningún módulo puede depender de :app"
    if source_kind in ("app", "other"):
        return None

    if target_kind.startswith("feature") and not (
        source_kind == "feature-presentation"
        and target_kind == "feature-domain"
        and source_name == target_name
    ):
        return "error", "solo :app y la presentación de la misma feature pueden depender de una feature"

    allowed = {
        "feature-presentation": {"feature-domain", "core-model", "core-common", "core-designsystem", "core-ui"},
        "feature-domain": {"core-model", "core-common"},
        "core-model": {"core-common"},
        "core-common": set(),
        "core-designsystem": set(),
        "core-ui": {"core-designsystem", "core-model", "core-common"},
        "core-testing": {"core-model", "core-common"},
        "adapter": {"core-model", "core-common"},
    }[source_kind]

    if target_kind in allowed:
        return None
    if source_kind == "adapter" and target_kind == "adapter":
        return "warning", "un adaptador depende de otro adaptador; justificarlo o extraer un puerto"
    if target_kind == "core-testing":
        return "error", ":core:testing solo se usa en configuraciones de prueba"
    if target_kind == "adapter":
        return "error", "depende de un adaptador; debe depender del puerto en :core:model"
    return "error", f"dependencia no permitida para un módulo de tipo {source_kind}"


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return None


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def included_modules(root):
    settings = read(os.path.join(root, "settings.gradle.kts"))
    if settings is None:
        return None
    modules = []
    for call in INCLUDE_CALL.finditer(settings):
        modules.extend(INCLUDE.findall(call.group(1)))
    return modules


def custom_project_dirs(root):
    """Módulos cuyo projectDir se fija en settings.gradle.kts (por ejemplo, un módulo generado fuera del árbol)."""
    settings = read(os.path.join(root, "settings.gradle.kts")) or ""
    files = dict(FILE_VAL.findall(settings))
    directories = {}
    for module, literal, variable in PROJECT_DIR.findall(settings):
        path = literal or files.get(variable)
        if path:
            directories[module] = os.path.join(root, *path.split("/"))
    return directories


def audit_module(root, module, findings, custom_dirs):
    directory = custom_dirs.get(module) or os.path.join(root, *module.strip(":").split(":"))
    build_file = os.path.join(directory, "build.gradle.kts")
    text = read(build_file)
    if text is None:
        if module in custom_dirs and os.path.isfile(os.path.join(directory, "build.gradle")):
            # Módulo externo (generado, en Groovy): se incluye tal cual y no se auditan sus dependencias
            return
        findings.append((os.path.join(root, "settings.gradle.kts"), 1, "MOD004", "warning",
                         f"{module} está incluido pero no tiene build.gradle.kts"))
        return

    dependencies = [(m.group(1), m.group(2), m.start()) for m in PROJECT_DEP.finditer(text)]
    dependencies += [
        (m.group(1), m.group(2).replace(".", ":"), m.start()) for m in ACCESSOR_DEP.finditer(text)
    ]
    for configuration, target, index in dependencies:
        violation = check_dependency(module, target)
        if violation is None:
            continue
        severity, message = violation
        if is_test_configuration(configuration) and kind_of(target)[0] != "app":
            # En pruebas se admite :core:testing y lo mismo que en producción
            if kind_of(target)[0] == "core-testing":
                continue
        findings.append((build_file, line_of(text, index), "MOD001", severity,
                         f"{module} -> {target}: {message}"))

    for match in STRING_DEP.finditer(text):
        findings.append((build_file, line_of(text, match.start()), "MOD003", "warning",
                         f'"{match.group(1)}" lleva la versión escrita; usar el catálogo libs'))

    if kind_of(module)[0] in ("core-model", "core-common", "feature-domain"):
        plugin = ANDROID_PLUGIN.search(text)
        if plugin:
            findings.append((build_file, line_of(text, plugin.start()), "MOD002", "error",
                             f"{module} debe ser Kotlin puro y aplica configuración de Android"))
        source_root = os.path.join(directory, "src", "main")
        for current, dirs, files in os.walk(source_root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                if not name.endswith(".kt"):
                    continue
                path = os.path.join(current, name)
                for number, line in enumerate((read(path) or "").split("\n"), start=1):
                    if ANDROID_IMPORT.match(line):
                        findings.append((path, number, "MOD002", "error",
                                         f"{module} debe ser Kotlin puro: {line.strip()}"))


def audit_versions(root, findings):
    paths = [os.path.join(root, "gradle", "libs.versions.toml")]
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        paths += [os.path.join(current, name) for name in files if name.endswith(".gradle.kts")]
    for path in paths:
        text = read(path)
        if text is None:
            continue
        for match in DYNAMIC_VERSION.finditer(text):
            findings.append((path, line_of(text, match.start()), "MOD003", "error",
                             "versión dinámica; fijar una versión exacta"))


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Auditoría de fronteras entre módulos Android.")
    parser.add_argument("root", nargs="?", default=".", help="carpeta del proyecto Android (por defecto: .)")
    parser.add_argument("--strict", action="store_true", help="trata los avisos como errores")
    options = parser.parse_args()

    root = os.path.abspath(options.root)
    modules = included_modules(root) if os.path.isdir(root) else None
    if modules is None:
        print(f"No se encontró settings.gradle.kts en: {root}", file=sys.stderr)
        return 2

    findings = []
    if os.path.isdir(os.path.join(root, "buildSrc")):
        findings.append((os.path.join(root, "buildSrc"), 1, "MOD005", "error",
                         "existe buildSrc; mover la lógica a build-logic"))
    custom_dirs = custom_project_dirs(root)
    for module in modules:
        audit_module(root, module, findings, custom_dirs)
    audit_versions(root, findings)

    findings.sort(key=lambda finding: (finding[0], finding[1]))
    for path, line, code, severity, message in findings:
        location = os.path.relpath(path).replace("\\", "/")
        print(f"{location}:{line} [{code}] {severity}: {message}")

    errors = sum(1 for finding in findings if finding[3] == "error")
    warnings = len(findings) - errors
    print(f"\n{len(modules)} módulos analizados: {errors} errores, {warnings} avisos.")
    return 1 if errors or (options.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
