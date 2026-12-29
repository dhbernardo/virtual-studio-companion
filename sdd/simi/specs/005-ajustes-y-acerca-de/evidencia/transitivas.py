"""Revisión de las dependencias de ejecución de las variantes de tienda (spec 005, T64; plan §3, A-21).

Guion de un solo uso, como los de specs/003-catalogo-de-senas/evidencia/. Lee las salidas de
`./gradlew :app:dependencies --configuration <variante>RuntimeClasspath`, busca cada coordenada en la caché de
Gradle (~/.gradle/caches/modules-2/files-2.1), saca las licencias de su POM (o de sus POM padres), lista los
`META-INF/NOTICE*` y `META-INF/LICENSE*` de su JAR o del `classes.jar` de su AAR y copia cada NOTICE tal cual en
evidencia/notices/<grupo>__<artefacto>.txt. Escribe la tabla en evidencia.md, bajo «Revisión de las dependencias
transitivas», con la columna de la entrada en «sin entrada» (la rellena la T127), e imprime cuántas coordenadas
distintas hay. Los archivos locales de core/unity/unityLibrary/libs (jar y aar sin POM) van en filas propias.

Uso: python specs/005-ajustes-y-acerca-de/evidencia/transitivas.py <salida-mock> <salida-unity>
"""

import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CACHE = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1"
EVIDENCE = HERE.parent / "evidencia.md"
NOTICES = HERE / "notices"
UNITY_LIBS = ROOT / "core" / "unity" / "unityLibrary" / "libs"
SECTION = "## Revisión de las dependencias transitivas"

# «+--- grupo:artefacto:versión -> resuelta (c)»; los (c) son restricciones de un BOM, no dependencias
LINE = re.compile(r"[+\\]--- ([^:\s]+):([^:\s]+):(\S+)(?: -> (\S+))?(?: \((\*|c|n)\))?\s*$")
LINE_NO_VERSION = re.compile(r"[+\\]--- ([^:\s]+):([^:\s]+) -> (\S+)(?: \((\*|c|n)\))?\s*$")


def coordinates(path):
    found = {}
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        match = LINE.search(raw)
        if match:
            group, artifact, version, resolved, mark = match.groups()
        else:
            match = LINE_NO_VERSION.search(raw)
            if not match:
                continue
            group, artifact, resolved, mark = match.groups()
            version = resolved
        if mark == "c":
            continue
        found[(group, artifact)] = resolved or version
    return found


def version_dir(group, artifact, version):
    path = CACHE / group / artifact / version
    return path if path.is_dir() else None


def files_in(directory, suffix):
    return sorted(p for p in directory.glob("*/*") if p.name.endswith(suffix)) if directory else []


def local_name(tag):
    return tag.rsplit("}", 1)[-1]


def pom_licenses(group, artifact, version, depth=0):
    poms = files_in(version_dir(group, artifact, version), ".pom")
    if not poms or depth > 4:
        return []
    try:
        root = ET.parse(poms[0]).getroot()
    except ET.ParseError:
        return []
    names = []
    parent = None
    for child in root:
        tag = local_name(child.tag)
        if tag == "licenses":
            for license_node in child:
                for field in license_node:
                    if local_name(field.tag) == "name" and field.text:
                        names.append(" ".join(field.text.split()))
        elif tag == "parent":
            parent = {local_name(f.tag): (f.text or "").strip() for f in child}
    if not names and parent:
        return pom_licenses(parent.get("groupId", ""), parent.get("artifactId", ""), parent.get("version", ""),
                            depth + 1)
    return names


def meta_inf(archive_bytes):
    """Los NOTICE y LICENSE de META-INF de un JAR, con su contenido."""
    entries = {}
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as jar:
        for name in jar.namelist():
            upper = name.upper()
            if upper.startswith("META-INF/") and ("NOTICE" in upper or "LICENSE" in upper) and not name.endswith("/"):
                entries[name] = jar.read(name)
    return entries


def archive_entries(path):
    data = path.read_bytes()
    if path.suffix == ".aar":
        with zipfile.ZipFile(io.BytesIO(data)) as aar:
            if "classes.jar" not in aar.namelist():
                return {}
            data = aar.read("classes.jar")
    try:
        return meta_inf(data)
    except zipfile.BadZipFile:
        return {}


def review(group, artifact, version):
    directory = version_dir(group, artifact, version)
    licenses = pom_licenses(group, artifact, version)
    archives = files_in(directory, ".aar") + [p for p in files_in(directory, ".jar") if not p.name.endswith(
        ("-sources.jar", "-javadoc.jar"))]
    entries = {}
    for archive in archives[:1]:
        entries = archive_entries(archive)
    notices = {name: content for name, content in entries.items() if "NOTICE" in name.upper()}
    if notices:
        NOTICES.mkdir(exist_ok=True)
        # Un solo aviso por componente: el primero en orden alfabético
        name = sorted(notices)[0]
        (NOTICES / f"{group}__{artifact}.txt").write_bytes(notices[name])
    found = "en caché" if directory else "no está en la caché"
    return licenses, sorted(entries), found


def cell(text):
    return text.replace("|", "\\|")


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    merged = {}
    origin = {}
    for label, path in (("mock", argv[1]), ("unity", argv[2])):
        for key, version in coordinates(path).items():
            merged.setdefault(key, version)
            origin.setdefault(key, set()).add(label)
    rows = []
    for (group, artifact), version in sorted(merged.items()):
        licenses, entries, found = review(group, artifact, version)
        variants = "+".join(sorted(origin[(group, artifact)]))
        rows.append((f"{group}:{artifact}", version, variants, "; ".join(licenses) or f"(sin POM: {found})",
                     ", ".join(e.removeprefix("META-INF/") for e in entries) or "—"))
    for local in sorted(UNITY_LIBS.glob("*")) if UNITY_LIBS.is_dir() else []:
        if local.suffix in (".jar", ".aar"):
            entries = archive_entries(local)
            rows.append((f"unityLibrary/libs/{local.name}", "local", "unity", "(archivo local sin POM)",
                         ", ".join(e.removeprefix("META-INF/") for e in sorted(entries)) or "—"))
    lines = [
        SECTION,
        "",
        "Salidas de `./gradlew :app:dependencies --configuration mockProdReleaseRuntimeClasspath` y "
        "`--configuration unityProdReleaseRuntimeClasspath` en `evidencia/deps-*.txt`; tabla de "
        "`evidencia/transitivas.py` (T64), una fila por coordenada distinta, sin las restricciones `(c)` de los BOM. "
        f"Coordenadas distintas: {len(merged)}; archivos locales de Unity: {len(rows) - len(merged)}.",
        "",
        "| Coordenada | Versión | Variantes | Licencia (POM) | META-INF | Entrada |",
        "|------------|---------|-----------|----------------|----------|---------|",
    ]
    for coordinate, version, variants, licenses, entries in rows:
        lines.append(f"| `{cell(coordinate)}` | {cell(version)} | {variants} | {cell(licenses)} | {cell(entries)} "
                     "| sin entrada |")
    table = "\n".join(lines) + "\n"
    text = EVIDENCE.read_text(encoding="utf-8")
    if SECTION in text:
        start = text.index(SECTION)
        following = text.find("\n## ", start + len(SECTION))
        text = text[:start] + table + (text[following:] if following != -1 else "")
    else:
        text = text.rstrip("\n") + "\n\n" + table
    EVIDENCE.write_text(text, encoding="utf-8", newline="\n")
    print(f"coordenadas distintas: {len(merged)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
