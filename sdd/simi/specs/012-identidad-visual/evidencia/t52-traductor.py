"""T52: el traductor signando con los tres encuadres, en claro u oscuro, con unityDevDebug en el moto g84.

Uso: t52-traductor.py <serial> <carpeta> <claro|oscuro>
Borra los datos de la app (encuadre por defecto: cuerpo), traduce desde la hoja y captura mientras Lucía signa; después
cambia el encuadre (torso, cara) y repite la frase para cada captura. Los Popup no salen en el volcado de uiautomator:
los flotantes se tocan por coordenadas (moto g84, 1080 × 2400).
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
PENCIL = (954, 1934)
DENSITY = 2.5  # moto g84: 400 ppp
PHRASE = "hola%smama%spapa%sabuela%sgracias"
os.makedirs(out, exist_ok=True)


def sh(*args):
    return subprocess.run(adb + list(args), capture_output=True, env=env)


def tap(xy):
    sh("shell", "input", "tap", str(xy[0]), str(xy[1]))


def shot(name):
    path = os.path.join(out, f"t52-{theme}-{name}.png")
    open(path, "wb").write(sh("exec-out", "screencap", "-p").stdout)
    print("captura", path)


def dump():
    sh("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return sh("exec-out", "cat", "/sdcard/ui.xml").stdout.decode("utf-8", "replace")


def find(xml, pattern):
    m = re.search(r'(?:text|content-desc)="%s"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"' % pattern, xml)
    if not m:
        return None
    return (int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2


def wait_for(pattern, seconds):
    deadline = time.time() + seconds
    while time.time() < deadline:
        xy = find(dump(), pattern)
        if xy:
            return xy
        time.sleep(0.5)
    raise SystemExit(f"no aparece {pattern}")


sh("shell", "cmd", "uimode", "night", "yes" if theme == "oscuro" else "no")
sh("shell", "pm", "clear", PKG)
sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
wait_for("Avatar listo", 30)
time.sleep(2)

tap(PENCIL)
time.sleep(1.5)
xml = dump()
m = re.search(r'class="android.widget.EditText"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap(((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2))
sh("shell", "input", "text", PHRASE)
time.sleep(0.8)
translate = wait_for("Traducir", 5)
tap(translate)
time.sleep(1.6)
shot("traductor-signando-cuerpo")

# La columna de flotantes va centrada en el escenario: repetir en el centro y el encuadre dos botones más abajo
# (48 dp más 8 de separación cada uno)
m = re.search(r'content-desc="Avatar listo"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', dump())
top, bottom = int(m.group(2)), int(m.group(4))
center = (top + bottom) // 2
step = round(56 * DENSITY)
x = round(40 * DENSITY)
replay, framing = (x, center), (x, center + 2 * step)
print("escenario", top, bottom, "repetir", replay, "encuadre", framing)
time.sleep(4)
for name in ("torso", "cara"):
    tap(framing)
    time.sleep(1.5)
    tap(replay)
    time.sleep(1.6)
    shot(f"traductor-signando-{name}")
    time.sleep(4)

# Vuelve al encuadre de cuerpo para la siguiente pasada
tap(framing)
