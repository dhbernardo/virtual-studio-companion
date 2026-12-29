#!/usr/bin/env python3
"""Auditoría heurística de seguridad de un proyecto Android.

Sin dependencias: python audit_security.py [carpeta-del-proyecto] [--strict]
"""

import argparse
import os
import re
import sys
import xml.etree.ElementTree as ET

ANDROID_NS = "{http://schemas.android.com/apk/res/android}"
# unityLibrary: módulo generado por Unity (no se edita); fixtures: entradas de prueba de los scripts
SKIP_DIRS = {"build", ".gradle", ".git", ".idea", "node_modules", "unityLibrary", "fixtures"}
TEST_SEGMENTS = {"test", "androidTest", "testDebug", "sharedTest"}
SENSITIVE = r"token|password|passwd|contrase|secret|nationalid|documento|approval|cvv|card|refresh|authorization"

# (código, severidad, patrón, mensaje) sobre líneas de Kotlin de producción
KOTLIN_RULES = [
    ("SEC010", "error", re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]+"),
     "llave secreta de una pasarela de pago en el código; solo debe existir en el backend"),
    ("SEC011", "warning", re.compile(r"\bpk_live_[A-Za-z0-9]+"),
     "llave pública de producción escrita en el código; definirla en BuildConfig por variante"),
    ("SEC012", "error", re.compile(r'"http://(?!localhost|127\.0\.0\.1|10\.0\.2\.2|schemas\.android\.com)'),
     "URL sin TLS; usar https"),
    ("SEC013", "error",
     re.compile(r"(?:\bLog\.[vdiwe]|\bprintln|\bTimber\.[vdiwe])\s*\(.*(?:" + SENSITIVE + ")", re.I),
     "registro que puede incluir un dato sensible"),
    ("SEC014", "warning", re.compile(r"\bprintln\s*\(|\.printStackTrace\s*\("),
     "println / printStackTrace en código de producción; usar el registro de la app"),
    ("SEC015", "error", re.compile(r"HttpLoggingInterceptor\.Level\.BODY"),
     "registro de cuerpos HTTP: vuelca contraseñas, datos personales y datos de pago"),
    ("SEC016", "error",
     re.compile(r"hostnameVerifier\s*\{\s*_\s*,\s*_\s*->\s*true|ALLOW_ALL_HOSTNAME_VERIFIER"
                r"|:\s*X509TrustManager\b|checkServerTrusted\s*\([^)]*\)\s*(?:=\s*Unit|\{\s*\})"),
     "validación TLS desactivada o TrustManager propio"),
    ("SEC017", "warning", re.compile(r"\bgetSharedPreferences\s*\(|\bPreferenceManager\b"),
     "SharedPreferences; usar DataStore y cifrar lo sensible con Keystore"),
    ("SEC018", "warning", re.compile(r"javaScriptEnabled\s*=\s*true|setJavaScriptEnabled\s*\(\s*true"),
     "WebView con JavaScript activado"),
    ("SEC019", "error", re.compile(r"MODE_WORLD_(?:READABLE|WRITEABLE)"),
     "archivo accesible por otras apps"),
    ("SEC020", "warning", re.compile(r"\bGlobalScope\b"),
     "GlobalScope; usar un scope con ciclo de vida"),
]

COMMENT_LINE = re.compile(r"^\s*(?://|/\*|\*)")
RELEASE_BLOCK = re.compile(r"\brelease\s*\{|getByName\s*\(\s*\"release\"\s*\)\s*\{")
# R8 activo: DSL clásico (isMinifyEnabled) o el de AGP 9.3+ (optimization { enable = true })
R8_ENABLED = re.compile(r"isMinifyEnabled\s*=\s*true|optimization\s*\{[^}]*\benable\s*=\s*true", re.S)
# Línea que aplica el plugin de aplicación (propio o de convención) sin `apply false`
APPLICATION_PLUGIN = re.compile(
    r"^\s*(?:alias\(libs\.plugins\.[\w.]*android\.application\)|id\(\"com\.android\.application\"\))\s*$", re.M
)


def walk(root, suffixes):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith(suffixes):
                yield os.path.join(current, name)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return ""


def segments(path, root):
    return os.path.relpath(path, root).replace("\\", "/").split("/")


def is_test_source(path, root):
    return any(segment in TEST_SEGMENTS for segment in segments(path, root))


def is_debug_source(path, root):
    return "debug" in segments(path, root)


def line_of(text, needle):
    index = text.find(needle)
    return text.count("\n", 0, index) + 1 if index >= 0 else 1


def block_after(text, start):
    """Contenido del bloque de llaves que empieza en la primera '{' desde start."""
    open_brace = text.find("{", start)
    depth = 0
    for index in range(open_brace, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[open_brace + 1:index]
    return text[open_brace + 1:]


def audit_manifest(path, root, findings):
    text = read(path)
    try:
        tree = ET.fromstring(text)
    except ET.ParseError:
        findings.append((path, 1, "SEC001", "warning", "manifiesto que no se pudo interpretar"))
        return
    debug = is_debug_source(path, root)

    application = tree.find("application")
    if application is not None:
        if application.get(ANDROID_NS + "usesCleartextTraffic") == "true" and not debug:
            findings.append((path, line_of(text, "usesCleartextTraffic"), "SEC002", "error",
                             "usesCleartextTraffic activado"))
        if application.get(ANDROID_NS + "debuggable") == "true":
            findings.append((path, line_of(text, "debuggable"), "SEC003", "error",
                             "debuggable escrito en el manifiesto"))
        has_rules = (application.get(ANDROID_NS + "dataExtractionRules")
                     or application.get(ANDROID_NS + "fullBackupContent"))
        # Los manifiestos de un flavor o build type se fusionan sobre el de main: solo main declara las copias
        in_main = "main" in segments(path, root)
        if application.get(ANDROID_NS + "allowBackup") != "false" and not has_rules and not debug and in_main:
            findings.append((path, line_of(text, "<application"), "SEC004", "warning",
                             "copias de seguridad sin reglas de exclusión para la sesión"))

        for kind in ("activity", "activity-alias", "service", "receiver", "provider"):
            for component in application.findall(kind):
                if component.get(ANDROID_NS + "exported") != "true":
                    continue
                categories = {
                    category.get(ANDROID_NS + "name")
                    for category in component.iter("category")
                }
                if "android.intent.category.LAUNCHER" in categories:
                    continue
                if component.get(ANDROID_NS + "permission"):
                    continue
                name = component.get(ANDROID_NS + "name") or kind
                findings.append((path, line_of(text, name), "SEC005", "warning",
                                 f"{kind} {name} exportado sin permiso; confirmar que debe serlo"))


def audit_network_config(path, root, findings):
    text = read(path)
    if "network-security-config" not in text or is_debug_source(path, root):
        return
    without_debug = re.sub(r"<debug-overrides>.*?</debug-overrides>", "", text, flags=re.S)
    if 'cleartextTrafficPermitted="true"' in without_debug:
        findings.append((path, line_of(text, 'cleartextTrafficPermitted="true"'), "SEC002", "error",
                         "tráfico en claro permitido fuera de debug"))
    if re.search(r'<certificates\s+src="user"', without_debug):
        findings.append((path, line_of(text, 'src="user"'), "SEC006", "error",
                         "confianza en certificados de usuario fuera de debug"))


def audit_kotlin(path, findings):
    for number, line in enumerate(read(path).split("\n"), start=1):
        if COMMENT_LINE.match(line):
            continue
        for code, severity, pattern, message in KOTLIN_RULES:
            if pattern.search(line):
                findings.append((path, number, code, severity, message))


def convention_release_blocks(root):
    """Bloques release definidos en los plugins de convención de build-logic (AGP con configuración centralizada)."""
    blocks = []
    logic = os.path.join(root, "build-logic")
    if not os.path.isdir(logic):
        return blocks
    for path in walk(logic, (".kt",)):
        text = read(path)
        for match in RELEASE_BLOCK.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            blocks.append((path, line, block_after(text, match.start())))
    return blocks


def audit_release_block(path, line, block, findings):
    if not R8_ENABLED.search(block):
        findings.append((path, line, "SEC031", "error",
                         "release sin R8 (isMinifyEnabled = true u optimization { enable = true })"))
    if re.search(r"isDebuggable\s*=\s*true", block):
        findings.append((path, line, "SEC032", "error", "release depurable"))


def audit_gradle(path, root, findings, convention_blocks):
    text = read(path)
    if "build-logic" in segments(path, root) or not APPLICATION_PLUGIN.search(text):
        return
    if re.search(r'(?:storePassword|keyPassword)\s*=\s*"[^"$]+"', text):
        findings.append((path, line_of(text, "Password"), "SEC033", "error",
                         "contraseña de firma escrita en el archivo de build"))
    match = RELEASE_BLOCK.search(text)
    if match:
        line = text.count("\n", 0, match.start()) + 1
        audit_release_block(path, line, block_after(text, match.start()), findings)
        return
    if convention_blocks:
        # El módulo aplica un plugin de convención: el bloque release vive en build-logic
        for block_path, line, block in convention_blocks:
            audit_release_block(block_path, line, block, findings)
        return
    findings.append((path, 1, "SEC030", "warning", "no se encontró el bloque release"))


def audit_proguard(path, findings):
    for number, line in enumerate(read(path).split("\n"), start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if stripped.startswith(("-dontobfuscate", "-dontoptimize", "-dontshrink")):
            findings.append((path, number, "SEC040", "warning", f"{stripped.split()[0]} anula R8"))
        if re.match(r"-keep\s+class\s+[\w.]+\.\*\*\s*\{\s*\*;\s*\}", stripped):
            findings.append((path, number, "SEC041", "warning",
                             "regla -keep sobre un paquete entero; limitarla a lo necesario"))


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Auditoría heurística de seguridad Android.")
    parser.add_argument("root", nargs="?", default=".", help="carpeta del proyecto Android (por defecto: .)")
    parser.add_argument("--strict", action="store_true", help="trata los avisos como errores")
    options = parser.parse_args()

    root = os.path.abspath(options.root)
    if not os.path.isdir(root):
        print(f"No existe el directorio: {root}", file=sys.stderr)
        return 2

    findings = []
    scanned = 0
    for path in walk(root, (".xml",)):
        if is_test_source(path, root):
            continue
        if os.path.basename(path) == "AndroidManifest.xml":
            audit_manifest(path, root, findings)
            scanned += 1
        elif "/res/xml/" in path.replace("\\", "/"):
            audit_network_config(path, root, findings)
    for path in walk(root, (".kt",)):
        if is_test_source(path, root) or "build-logic" in segments(path, root):
            continue
        audit_kotlin(path, findings)
        scanned += 1
    convention_blocks = convention_release_blocks(root)
    for path in walk(root, (".gradle.kts",)):
        audit_gradle(path, root, findings, convention_blocks)
        scanned += 1
    for path in walk(root, (".pro",)):
        audit_proguard(path, findings)
        scanned += 1

    if os.path.isfile(os.path.join(root, "settings.gradle.kts")) and not os.path.isfile(
        os.path.join(root, "gradle", "verification-metadata.xml")
    ):
        findings.append((os.path.join(root, "gradle"), 1, "SEC050", "warning",
                         "falta gradle/verification-metadata.xml (verificación de dependencias)"))

    findings.sort(key=lambda finding: (finding[0], finding[1]))
    for path, line, code, severity, message in findings:
        location = os.path.relpath(path).replace("\\", "/")
        print(f"{location}:{line} [{code}] {severity}: {message}")

    errors = sum(1 for finding in findings if finding[3] == "error")
    warnings = len(findings) - errors
    print(f"\n{scanned} archivos analizados: {errors} errores, {warnings} avisos.")
    return 1 if errors or (options.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
