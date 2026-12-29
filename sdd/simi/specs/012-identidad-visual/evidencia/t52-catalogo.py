"""T52: Familia expandida, compacta y compacta sonando, y el detalle con sus botones, con unityDevDebug en el moto g84.

Uso: t52-catalogo.py <serial> <carpeta> <claro|oscuro>
"""
import os
import re
import subprocess
import sys
import time

serial, out, theme = sys.argv[1], sys.argv[2], sys.argv[3]
env = dict(os.environ, MSYS_NO_PATHCONV="1")
adb = ["adb", "-s", serial]
PKG = "com.makisimi.app.dev"
BOUNDS = r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"'
os.makedirs(out, exist_ok=True)


def sh(*args):
    return subprocess.run(adb + list(args), capture_output=True, env=env)


def shot(name):
    path = os.path.join(out, f"t52-{theme}-{name}.png")
    open(path, "wb").write(sh("exec-out", "screencap", "-p").stdout)
    print("captura", path)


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


sh("shell", "cmd", "uimode", "night", "yes" if theme == "oscuro" else "no")
sh("shell", "pm", "clear", PKG)
sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
wait_for("Avatar listo", 30)
time.sleep(2)
tap(wait_for("Catálogo", 5))
wait_for("Alfabeto", 10)
for _ in range(8):
    tile = find(dump(), "Familia")
    if tile and tile[3] < 2050:
        break
    sh("shell", "input", "swipe", "540", "1900", "540", "1300", "500")
    time.sleep(1)
tap(tile)
wait_for("Reproducir todo", 10)
time.sleep(1.5)
# Desplazar la cuadrícula pliega la cabecera: se despliega con su botón
show = find(dump(), "Mostrar avatar")
if show:
    tap(show)
wait_for("Ocultar avatar", 5)
time.sleep(3)
shot("familia-expandida")

tap(wait_for("Ocultar avatar", 5))
wait_for("Mostrar avatar", 5)
time.sleep(2)
shot("familia-compacta")

# Sonando con la cabecera compacta: «Reproducir todo» la expande; se vuelve a plegar mientras suena
tap(wait_for("Reproducir todo", 5))
time.sleep(2.5)
hide = find(dump(), "Ocultar avatar")
if hide:
    tap(hide)
    time.sleep(1.5)
shot("familia-compacta-sonando")
stop = find(dump(), "Detener")
if stop:
    tap(stop)
time.sleep(2)

# El detalle de la primera seña, desplazado hasta sus botones
show = find(dump(), "Mostrar avatar")
if show:
    tap(show)
    time.sleep(1.5)
row = wait_for("abuela", 5)
tap(row)
wait_for("Categoría: Familia", 10)
time.sleep(2.5)
sh("shell", "input", "swipe", "540", "1900", "540", "900", "600")
time.sleep(2)
shot("detalle-botones")
