"""H-34: con el motor real, «Atrás» llega a la app (UnityBackBridge, 5227dfc).

Con unityDevDebug instalada en el teléfono: del detalle de una seña vuelve a la lista de su categoría, de la lista a
las categorías y, con el teclado de la búsqueda abierto, lo cierra sin salir de la vista. Deja capturas y dice si
cada paso fue bien.

Uso: h34-atras-motor-real.py <serial> <carpeta>
"""
import os
import re
import subprocess
import sys
import time

serial, out = sys.argv[1], sys.argv[2]
env = dict(os.environ, MSYS_NO_PATHCONV="1")
adb = ["adb", "-s", serial]
PKG = "com.makisimi.app.dev"
BOUNDS = r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"'
os.makedirs(out, exist_ok=True)


def sh(*args):
    return subprocess.run(adb + list(args), capture_output=True, env=env)


def shot(name):
    path = os.path.join(out, f"h34-{name}.png")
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
    return None


def tap(rect):
    sh("shell", "input", "tap", str((rect[0] + rect[2]) // 2), str((rect[1] + rect[3]) // 2))


def keyboard_shown():
    text = sh("shell", "dumpsys", "input_method").stdout.decode("utf-8", "replace")
    return "mInputShown=true" in text or "isInputViewShown=true" in text


results = []


def check(name, ok):
    results.append((name, ok))
    print(f"   {name}: {'bien' if ok else 'MAL'}")


sh("shell", "am", "force-stop", PKG)
sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
check("el motor real está listo", wait_for("Avatar listo", 60) is not None)
tap(wait_for("Catálogo", 10))
wait_for("Alfabeto", 10)
for _ in range(8):
    tile = find(dump(), "Familia")
    if tile and tile[3] < 2050:
        break
    sh("shell", "input", "swipe", "540", "1900", "540", "1300", "500")
    time.sleep(1)
tap(tile)
check("se abre la lista de Familia", wait_for("Reproducir todo", 10) is not None)
time.sleep(1)
tap(wait_for("abuela", 10))
check("se abre el detalle de abuela", wait_for("Categoría: Familia", 10) is not None)
time.sleep(1.5)
shot("detalle")

sh("shell", "input", "keyevent", "KEYCODE_BACK")
time.sleep(1.5)
xml = dump()
check("«Atrás» desde el detalle vuelve a la lista de Familia",
      find(xml, "Reproducir todo") is not None and find(xml, "Categoría: Familia") is None)
shot("vuelta-a-la-lista")

sh("shell", "input", "keyevent", "KEYCODE_BACK")
time.sleep(1.5)
xml = dump()
check("«Atrás» desde la lista vuelve a las categorías",
      find(xml, "Alfabeto|Familia") is not None and find(xml, "Reproducir todo") is None)

tap(wait_for("Buscar una seña", 10))
time.sleep(1)
sh("shell", "input", "text", "mama")
time.sleep(1.5)
check("el teclado de la búsqueda está abierto", keyboard_shown())
shot("teclado-abierto")
sh("shell", "input", "keyevent", "KEYCODE_BACK")
time.sleep(1.5)
check("«Atrás» con el teclado abierto lo cierra", not keyboard_shown())
check("y la app sigue en el catálogo con la búsqueda", find(dump(), "mama") is not None)
shot("teclado-cerrado")
sh("shell", "am", "force-stop", PKG)
print("RESULTADO", "CORRECTO" if all(ok for _, ok in results) else "FALLA")
