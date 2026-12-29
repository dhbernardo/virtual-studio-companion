"""T50: con el motor real, «Reproducir» signa las seis señas que antes se deletreaban o iban a otro lema (A-25).

Pulsa «Reproducir» en `el`, `tu`, `si`, `que` y `como` (Preguntas y pronombres) y en `te` (Comida), y después
«Reproducir todo» en Preguntas y pronombres. De logcat lee los eventos que Unity manda a la app
(«[SignAvatar → Android] {json}»): cada seña debe llegar como un `span` de `kind` `sign` con su glosa, sin letras
ni `comer`. Unity solo escribe esos eventos en logcat dentro del editor, así que se usa una compilación de
unityDevDebug sin commit cuyo `UnitySignAvatarGateway.dispatch` escribe con la etiqueta `MakiEvidence` el tipo, la
clase, la glosa y el índice de cada evento, nunca el texto (como en la fase 5).

Uso: t50-motor-real.py <serial> <carpeta>
"""
import json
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
EVENT = "[SignAvatar → Android] "
os.makedirs(out, exist_ok=True)
# En el orden de la lista, para que llegar a cada una solo pida bajar
SIGNS = [("grammar", "Preguntas y pronombres", ["como", "el", "que", "si", "tu"]), ("food", "Comida", ["te"])]


def sh(*args):
    return subprocess.run(adb + list(args), capture_output=True, env=env)


def shot(name):
    path = os.path.join(out, f"t50-{name}.png")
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


def scroll_to(pattern, limit=2050, swipes=12, from_top=False):
    if from_top:
        for _ in range(swipes):
            sh("shell", "input", "swipe", "540", "1450", "540", "2000", "300")
        time.sleep(1)
    # Desplazamientos cortos y lentos: con uno rápido la lista salta casi una pantalla y la fila buscada puede pasar
    # de debajo del borde a debajo de la cabecera sin verse nunca entre los dos
    for _ in range(swipes * 3):
        found = find(dump(), pattern)
        if found and 300 < found[1] and found[3] < limit:
            return found
        sh("shell", "input", "swipe", "540", "1700", "540", "1300", "1200")
        time.sleep(0.6)
    seen = re.findall(r'content-desc="Reproducir seña ([^"]*)"[^>]*?bounds="\[\d+,(\d+)\]', dump())
    raise SystemExit(f"no llego a {pattern}; se ven {seen}")


def events():
    """Los eventos de Unity a la app desde el último `logcat -c`."""
    lines = sh("logcat", "-d", "-s", "MakiEvidence").stdout.decode("utf-8", "replace").splitlines()
    found = []
    for line in lines:
        i = line.find(EVENT)
        if i >= 0:
            try:
                found.append(json.loads(line[i + len(EVENT):]))
            except json.JSONDecodeError:
                pass
    return found


def wait_idle(seconds=15):
    """Espera a que el motor diga `completed` o `stopped` después de la orden."""
    deadline = time.time() + seconds
    while time.time() < deadline:
        if any(e.get("type") in ("completed", "stopped") for e in events()):
            return
        time.sleep(0.5)


ok = True
sh("shell", "am", "force-stop", PKG)
sh("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
wait_for("Avatar listo", 60)
tap(wait_for("Catálogo", 10))
wait_for("Alfabeto", 10)
for category_id, name, ids in SIGNS:
    tap(scroll_to(re.escape(name)))
    wait_for("Reproducir todo", 10)
    time.sleep(1.5)
    for sign_id in ids:
        sh("logcat", "-c")
        tap(scroll_to(f"Reproducir seña {sign_id}", limit=2000, from_top=True))
        wait_idle()
        spans = [e for e in events() if e.get("type") == "span"]
        kinds = [(e.get("kind"), e.get("gloss"), e.get("word")) for e in spans]
        good = len(spans) == 1 and spans[0].get("kind") == "sign" and spans[0].get("gloss") == sign_id
        ok = ok and good
        print(f"   {category_id}/{sign_id}: {'bien' if good else 'MAL'} {kinds}")
        if sign_id in ("el", "como", "te"):
            shot(f"{sign_id}")
    if category_id == "grammar":
        # «Reproducir todo» de la categoría: las seis glosas de A-25 que hay en ella llegan como señas
        for _ in range(12):
            sh("shell", "input", "swipe", "540", "1450", "540", "2000", "300")
        time.sleep(1.5)
        sh("logcat", "-c")
        tap(wait_for("Reproducir todo", 10))
        wait_idle(seconds=120)
        spans = [e for e in events() if e.get("type") == "span"]
        signed = {e.get("gloss") for e in spans if e.get("kind") == "sign"}
        letters = sorted({e.get("word") for e in spans if e.get("kind") == "letter"})
        missing = [s for s in ids if s not in signed]
        good = not missing and "comer" not in signed
        ok = ok and good
        print(f"   Reproducir todo: {'bien' if good else 'MAL'}: {len(spans)} tramos, {len(signed)} glosas signadas, "
              f"sin signar {missing}, palabras deletreadas {letters}")
        sh("shell", "input", "keyevent", "KEYCODE_BACK")
        time.sleep(1.5)
        sh("shell", "input", "keyevent", "KEYCODE_BACK")
        time.sleep(1.5)
        tap(wait_for("Catálogo", 10))
        wait_for("Alfabeto|Comida", 10)
print("RESULTADO", "CORRECTO" if ok else "FALLA")
