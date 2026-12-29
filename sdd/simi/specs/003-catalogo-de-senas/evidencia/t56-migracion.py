"""T56: instalar la app actual sobre una base de la versión 1 y de la versión 2 y buscar en el catálogo.

Para cada APK antigua: instalación limpia, arranque hasta que la siembra llena la base, versión de la base y su
columna `normalized`; después la app actual encima (`adb install -r`), la base pasa a la versión 3 y las búsquedas
«frente cuerpo», «pasta dental», «no se» y «seno» dan lo que dicen A-24 y A-26, con una captura de cada una.

Uso: t56-migracion.py <serial> <carpeta> <apk-actual> <apk-v1> <apk-v2>
"""
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import time

serial, out, current, *olds = sys.argv[1:]
env = dict(os.environ, MSYS_NO_PATHCONV="1")
adb = ["adb", "-s", serial]
PKG = "com.makisimi.app.dev"
BOUNDS = r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"'
os.makedirs(out, exist_ok=True)

SEARCHES = [
    # consulta escrita, lo que debe aparecer en los resultados, lo que no debe aparecer
    ("frente cuerpo", ["frente cuerpo", "Cuerpo y salud"], ["No hay una seña"]),
    ("pasta dental", ["dentifrico", "Casa"], ["No hay una seña"]),
    ("no se", ["No hay una seña"], ["senos"]),
    ("seno", ["senos"], ["No hay una seña"]),
]


def sh(*args, check=False):
    result = subprocess.run(adb + list(args), capture_output=True, env=env)
    if check and result.returncode != 0:
        raise SystemExit(f"falló {' '.join(args)}: {result.stderr.decode(errors='replace')}")
    return result


def shot(name):
    path = os.path.join(out, f"t56-{name}.png")
    open(path, "wb").write(sh("exec-out", "screencap", "-p").stdout)
    print("   captura", os.path.basename(path))


def dump():
    sh("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return sh("exec-out", "cat", "/sdcard/ui.xml").stdout.decode("utf-8", "replace")


def find(xml, pattern):
    m = re.search(r'(?:text|content-desc)="(?:%s)"[^>]*?%s' % (pattern, BOUNDS), xml)
    return None if not m else tuple(int(g) for g in m.groups())


def wait_for(pattern, seconds):
    deadline = time.time() + seconds
    while time.time() < deadline:
        found = find(dump(), pattern)
        if found:
            return found
        time.sleep(0.5)
    raise SystemExit(f"no aparece {pattern}")


def tap(rect):
    sh("shell", "input", "tap", str((rect[0] + rect[2]) // 2), str((rect[1] + rect[3]) // 2))


def database():
    """La versión de la base y las filas de frente_cuerpo y dentifrico, leídas con run-as."""
    folder = tempfile.mkdtemp()
    for suffix in ("", "-wal", "-shm"):
        data = sh("exec-out", "run-as", PKG, "cat", f"databases/maki.db{suffix}").stdout
        if data and not data.startswith(b"cat:"):
            open(os.path.join(folder, f"maki.db{suffix}"), "wb").write(data)
    connection = sqlite3.connect(os.path.join(folder, "maki.db"))
    version = connection.execute("PRAGMA user_version").fetchone()[0]
    rows = connection.execute(
        "SELECT id, normalized FROM signs WHERE id IN ('frente_cuerpo', 'dentifrico') ORDER BY id"
    ).fetchall()
    count = connection.execute("SELECT COUNT(*) FROM signs").fetchone()[0]
    connection.close()
    return version, count, [(i, n.replace("́", " | ")) for i, n in rows]


def launch_and_seed():
    sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
    tap(wait_for("Catálogo", 30))
    wait_for("Alfabeto", 30)
    time.sleep(2)
    sh("shell", "am", "force-stop", PKG)


for label, old in zip(("v1", "v2"), olds):
    print(f"== base {label}: {os.path.basename(old)}")
    sh("uninstall", PKG)
    sh("install", "-t", old, check=True)
    launch_and_seed()
    version, count, rows = database()
    print(f"   antes: versión {version}, {count} señas, {rows}")
    sh("install", "-r", "-t", current, check=True)
    launch_and_seed()
    version, count, rows = database()
    print(f"   después: versión {version}, {count} señas, {rows}")
    ok = version == 3 and count > 0
    sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
    tap(wait_for("Catálogo", 30))
    for query, expected, absent in SEARCHES:
        # El buscador vacío dice «Buscar una seña»; con texto, dice la consulta anterior
        xml = dump()
        field = find(xml, "Buscar una seña") or find(xml, "|".join(re.escape(q) for q, _, _ in SEARCHES))
        if field is None:
            raise SystemExit("no encuentro el buscador")
        tap(field)
        time.sleep(0.5)
        # Vacía lo que hubiera y escribe la consulta («%s» es un espacio para input text)
        sh("shell", "input", "keyevent", "KEYCODE_MOVE_END")
        for _ in range(20):
            sh("shell", "input", "keyevent", "KEYCODE_DEL")
        sh("shell", "input", "text", query.replace(" ", "%s"))
        time.sleep(2)
        sh("shell", "input", "keyevent", "KEYCODE_BACK")  # cierra el teclado para ver los resultados
        time.sleep(1)
        xml = dump()
        seen = [e for e in expected if e in xml]
        wrong = [a for a in absent if a in xml]
        good = len(seen) == len(expected) and not wrong
        ok = ok and good
        print(f"   «{query}»: {'bien' if good else 'MAL'} (aparece {seen}, no debía aparecer {wrong})")
        shot(f"{label}-{query.replace(' ', '-')}")
    print(f"   resultado {label}: {'CORRECTO' if ok else 'FALLA'}")
    sh("shell", "am", "force-stop", PKG)
