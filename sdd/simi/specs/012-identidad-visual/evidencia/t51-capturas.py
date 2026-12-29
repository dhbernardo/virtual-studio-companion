#!/usr/bin/env python3
"""T51 (012): la cuadrícula del catálogo con la letra normal y, con `font_scale` 1,3 del sistema, el catálogo y el
traductor, con el APK `mockDevDebug` ya instalado.

Uso: t51-capturas.py <serial> <carpeta> <nombre-del-dispositivo> [--sin-normal]

Deja `fuente-<nombre>-catalogo.png`, `letra130-<nombre>-catalogo.png` y `letra130-<nombre>-traductor.png`. Restaura
el `font_scale` que hubiera al terminar. La app se vuelve a abrir tras cambiar la escala para que todas sus ventanas
(también las de los `Popup`) nazcan con ella.
"""
import os
import re
import subprocess
import sys
import time

serial, out, name = sys.argv[1], sys.argv[2], sys.argv[3]
with_normal = "--sin-normal" not in sys.argv
env = dict(os.environ, MSYS_NO_PATHCONV="1")
adb = ["adb", "-s", serial]
PKG = "com.makisimi.app.dev"
os.makedirs(out, exist_ok=True)


def sh(*args):
    return subprocess.run(adb + list(args), capture_output=True, env=env)


def shot(file):
    path = os.path.join(out, file)
    open(path, "wb").write(sh("exec-out", "screencap", "-p").stdout)
    print("captura", path)


def dump():
    sh("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return sh("exec-out", "cat", "/sdcard/ui.xml").stdout.decode("utf-8", "replace")


def wait_for(label, seconds):
    deadline = time.time() + seconds
    while time.time() < deadline:
        m = re.search(r'(?:text|content-desc)="%s"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"' % label, dump())
        if m:
            return [int(g) for g in m.groups()]
        time.sleep(0.5)
    raise SystemExit(f"no aparece {label}")


def open_app():
    sh("shell", "am", "force-stop", PKG)
    sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
    wait_for("Avatar listo", 30)
    time.sleep(4)


def catalog():
    b = wait_for("Catálogo", 10)
    sh("shell", "input", "tap", str((b[0] + b[2]) // 2), str((b[1] + b[3]) // 2))
    wait_for("Alfabeto", 10)
    time.sleep(2.5)


previous = sh("shell", "settings", "get", "system", "font_scale").stdout.decode().strip()
try:
    if with_normal:
        sh("shell", "settings", "put", "system", "font_scale", "1.0")
        open_app()
        catalog()
        shot(f"fuente-{name}-catalogo.png")
    sh("shell", "settings", "put", "system", "font_scale", "1.3")
    open_app()
    shot(f"letra130-{name}-traductor.png")
    catalog()
    shot(f"letra130-{name}-catalogo.png")
finally:
    restore = ["delete", "system", "font_scale"] if previous in ("", "null") else ["put", "system", "font_scale", previous]
    sh("shell", "settings", *restore)
    print("font_scale restaurado:", previous)
