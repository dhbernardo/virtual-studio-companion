#!/usr/bin/env python3
"""T08 (003): comprobación de la fase 1 con el motor real en el moto g84. Conduce la app por adb, captura y mide.
Los flotantes, el lápiz, los avisos y la insignia van en ventanas Popup que `uiautomator dump` no lista (solo vuelca la
ventana activa): sus rectángulos se leen de `dumpsys window windows` y se tocan por coordenadas.
Uso: t08_drive.py <serial> <carpeta-evidencia> [paso...]   (sin pasos corre todos)"""
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw

SERIAL, OUT = sys.argv[1], Path(sys.argv[2])
STEPS = set(sys.argv[3:])
PKG = "com.makisimi.app.dev"
ACTIVITY = f"{PKG}/com.makisimi.app.MainActivity"
BOUNDS = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]")
FFMPEG = r"C:\Users\david\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
DP = 2.5  # 400 dpi
BUTTON, GAP = int(48 * DP), int(8 * DP)
OUT.mkdir(parents=True, exist_ok=True)
LOG = []


def log(*parts):
    line = time.strftime("%H:%M:%S") + " " + " ".join(str(p) for p in parts)
    print(line, flush=True)
    LOG.append(line)


def sh(*args, binary=False, timeout=120):
    r = subprocess.run(["adb", "-s", SERIAL, *args], capture_output=True, timeout=timeout)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def dump():
    sh("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return ET.fromstring(sh("exec-out", "cat", "/sdcard/ui.xml", binary=True).decode("utf-8", "replace"))


def bounds(node):
    return tuple(map(int, BOUNDS.match(node.get("bounds")).groups()))


def center(rect):
    x1, y1, x2, y2 = rect
    return (x1 + x2) // 2, (y1 + y2) // 2


def find(root, desc=None, text=None, cls=None):
    for node in root.iter("node"):
        if desc and re.match(desc, node.get("content-desc", "")):
            return node
        if text and node.get("text", "") == text:
            return node
        if cls and node.get("class", "") == cls:
            return node
    return None


def count(root, text):
    return sum(1 for node in root.iter("node") if node.get("text", "") == text)


def tap_at(x, y):
    sh("shell", "input", "tap", str(int(x)), str(int(y)))


def tap(desc=None, text=None, root=None):
    node = find(root or dump(), desc=desc, text=text)
    if node is None:
        log("NO ENCONTRADO:", desc or text)
        return None
    tap_at(*center(bounds(node)))
    return node


def wait_for(pred, seconds, step=0.4):
    end = time.time() + seconds
    while time.time() < end:
        root = dump()
        if pred(root):
            return root
        time.sleep(step)
    return None


def black_fraction(path, rect, scale=1):
    r = tuple(int(v * scale) for v in rect)
    im = Image.open(path).convert("RGB").crop(r)
    px = list(im.getdata())
    return sum(1 for p in px if max(p) < 40) / max(1, len(px))


def stage_rect(root=None):
    node = find(root or dump(), desc=r"^Avatar (listo|cargando|no respondió)$")
    return bounds(node) if node is not None else None


def shot(name, rect=None):
    path = OUT / f"fase1-{name}.png"
    path.write_bytes(sh("exec-out", "screencap", "-p", binary=True))
    black = black_fraction(path, rect) if rect else None
    log(f"captura {path.name} rect={rect} negro={'-' if black is None else f'{black:.1%}'}")
    return path, black


def windows():
    """Ventanas de la app de arriba abajo: (nombre, rect, flags) según dumpsys window."""
    text = sh("shell", "dumpsys", "window", "windows")
    result = []
    current = None
    for line in text.splitlines():
        m = re.search(r"Window #(\d+) Window\{\w+ u0 (.+)\}:", line)
        if m:
            current = {"index": int(m.group(1)), "name": m.group(2), "rect": None, "flags": ""}
            result.append(current)
            continue
        if current is None:
            continue
        f = re.search(r" frame=\[(\d+),(\d+)\]\[(\d+),(\d+)\]", line)
        if f and current["rect"] is None:
            current["rect"] = tuple(map(int, f.groups()))
        fl = re.search(r"fl=([A-Z_ ]+)", line)
        if fl and not current["flags"]:
            current["flags"] = fl.group(1).strip()
    return [w for w in result if "emergente" in w["name"] or "makisimi" in w["name"] or "InputMethod" in w["name"]]


def popups():
    return [w for w in windows() if "emergente" in w["name"] and w["rect"]]


def classify():
    """Reconoce cada Popup por su rectángulo: insignia (arriba), columna de flotantes (alta), lápiz (48 dp) y avisos."""
    found = {}
    for w in popups():
        l, t, r, b = w["rect"]
        width, height = r - l, b - t
        if width == 0 and height == 0:
            found["avisos (vacío)"] = w["rect"]
        elif height > 3 * BUTTON:
            found["flotantes"] = w["rect"]
        elif width == BUTTON and height == BUTTON:
            found["lápiz"] = w["rect"]
        elif t < 400:
            found["insignia"] = w["rect"]
        else:
            found["avisos"] = w["rect"]
    return found


def log_windows(label):
    log(f"ventanas ({label}), de arriba abajo:")
    for w in windows():
        log(f"  #{w['index']} {w['name']} rect={w['rect']} {w['flags']}")


def tap_pencil():
    rect = classify().get("lápiz")
    if rect is None:
        log("NO ENCONTRADO: ventana del lápiz")
        return False
    tap_at(*center(rect))
    return True


def tap_control(index):
    """Botón [index] de la columna de flotantes: pausar/reanudar 0, detener 1, repetir 2, velocidad 3, encuadre 4."""
    rect = classify().get("flotantes")
    if rect is None:
        log("NO ENCONTRADO: ventana de los flotantes")
        return False
    l, t, r, _ = rect
    tap_at((l + r) / 2, t + BUTTON / 2 + index * (BUTTON + GAP))
    return True


def launch():
    sh("logcat", "-c")
    sh("shell", "am", "force-stop", PKG)
    sh("shell", "am", "start", "-n", ACTIVITY)
    root = wait_for(lambda r: find(r, desc=r"^Avatar (listo|cargando)$") is not None, 30)
    log("escenario visible:", root is not None)
    root = wait_for(lambda r: find(r, desc=r"^Avatar listo$") is not None, 30)
    log("avatar listo:", root is not None)
    time.sleep(2.5)


def type_text(text):
    sh("shell", "input", "text", text.replace(" ", "%s"))


def open_composer():
    tap_pencil()
    root = wait_for(lambda r: find(r, cls="android.widget.EditText") is not None, 8)
    log("hoja abierta desde el lápiz (Popup):", root is not None)
    time.sleep(0.8)
    return root


def close_composer():
    sh("shell", "input", "keyevent", "4")
    time.sleep(0.6)
    sh("shell", "input", "keyevent", "4")
    wait_for(lambda r: find(r, cls="android.widget.EditText") is None, 6)


def translate(text):
    open_composer()
    clear = find(dump(), desc=r"^Limpiar")
    if clear is not None:
        tap_at(*center(bounds(clear)))
        time.sleep(0.4)
    type_text(text)
    time.sleep(0.6)
    tap(text="Traducir")


def strip_desc(root):
    for node in root.iter("node"):
        d = node.get("content-desc", "")
        if re.match(r"^(Signando|Deletreando|En pausa|Avatar en reposo)", d):
            return d
    return None


def step_controls():
    """Flotantes, lápiz e insignia en sus Popup sobre el avatar real y pulsables durante una frase."""
    launch()
    rect = stage_rect()
    log("rectángulo del escenario:", rect)
    shot("01-traductor-listo", rect)
    log_windows("traductor listo")
    log("popups reconocidos:", classify())
    # 16 señas de medio segundo largo con el motor real: da tiempo a pausar, reanudar y detener desde los Popup
    translate("Hola buenos dias David Hola buenos dias David")
    root = wait_for(lambda r: strip_desc(r) is not None and strip_desc(r).startswith(("Signando", "Deletreando")), 10)
    log("frase en curso:", strip_desc(root) if root is not None else None)
    tap_control(0)
    shot("02-frase-flotantes-sobre-avatar", rect)
    root = wait_for(lambda r: (strip_desc(r) or "").startswith("En pausa"), 5)
    log("Pausar desde el Popup durante la frase:", strip_desc(root) if root is not None else "NO")
    shot("03-pausado-desde-popup", rect)
    tap_control(0)
    root = wait_for(lambda r: (strip_desc(r) or "").startswith(("Signando", "Deletreando")), 5)
    log("Reanudar desde el Popup:", strip_desc(root) if root is not None else "NO")
    tap_control(1)
    root = wait_for(lambda r: strip_desc(r) == "Avatar en reposo", 5)
    log("Detener desde el Popup:", strip_desc(root) if root is not None else "NO")


def step_sheet():
    """La hoja de escritura (ventana de aplicación) queda encima de los Popup; el aviso dentro de la hoja no se duplica."""
    open_composer()
    time.sleep(0.5)
    shot("04-hoja-encima-de-los-popups")
    log_windows("hoja abierta")
    root = dump()
    clear = find(root, desc=r"^Limpiar")
    if clear is not None:
        tap_at(*center(bounds(clear)))
        time.sleep(0.4)
    type_text("!!! ???")
    time.sleep(0.6)
    tap(text="Traducir")
    root = wait_for(lambda r: count(r, "No hay señas para este texto") > 0, 6)
    n = count(root, "No hay señas para este texto") if root is not None else 0
    log("aviso «No hay señas» con la hoja abierta: nodos en la hoja =", n, "| popup de avisos:",
        classify().get("avisos", "vacío"))
    shot("05-aviso-dentro-de-la-hoja")
    close_composer()


def step_notice_popup():
    """Con la hoja cerrada, un aviso se muestra en el Popup de avisos, una sola vez."""
    translate("Hola 123 David")
    root = wait_for(lambda r: strip_desc(r) == "Avatar en reposo", 20)
    log("frase con un candidato a palabra ignorada signada:", root is not None)
    root = dump()
    pieces = [n.get("content-desc") for n in root.iter("node") if re.search(r", (con seña|se deletrea|no se signa)$", n.get("content-desc", ""))]
    log("piezas de la franja:", pieces)
    ignored = None
    for node in root.iter("node"):
        if node.get("content-desc", "").endswith(", no se signa"):
            ignored = node
    log("pieza ignorada:", ignored.get("content-desc") if ignored is not None else None)
    if ignored is not None:
        tap_at(*center(bounds(ignored)))
        time.sleep(0.7)
        found = classify()
        root = dump()
        log("aviso en el Popup de avisos:", found.get("avisos"), "| nodos del aviso en la ventana principal:",
            count(root, "Esta palabra no se signa"))
        shot("06-aviso-en-popup-sobre-avatar", stage_rect(root))


def record_transition(target, rect, label):
    node = find(dump(), text=target)
    x, y = center(bounds(node))
    rec = subprocess.Popen(["adb", "-s", SERIAL, "shell", "screenrecord", "--size", "540x1200", "--time-limit", "4",
                            "--bit-rate", "6000000", "/sdcard/trans.mp4"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    tap_at(x, y)
    rec.wait(timeout=20)
    frames = OUT / f"frames-{label}"
    frames.mkdir(exist_ok=True)
    for old in frames.glob("*"):
        old.unlink()
    subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/trans.mp4", str(frames / "trans.mp4")], capture_output=True)
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(frames / "trans.mp4"), "-vf", "fps=15",
                    str(frames / "f%03d.png")], capture_output=True)
    values = [black_fraction(f, rect, scale=0.5) for f in sorted(frames.glob("f*.png"))]
    log(f"transición {label}: {len(values)} fotogramas a 15 fps; negro máximo en la zona del avatar = {max(values):.1%}")
    log("  negro por fotograma (15-50): " + " ".join(f"{v:.0%}" for v in values[15:50]))
    dark = [i for i, v in enumerate(values) if v > 0.05]
    log("  fotogramas con negro > 5 %:", f"{dark[0]}..{dark[-1]}" if dark else "ninguno")
    sheet(frames, OUT / f"fase1-transicion-{label}.png")
    for f in frames.glob("*"):
        f.unlink()
    frames.rmdir()
    return max(values)


def sheet(folder, out, first=17):
    frames = sorted(folder.glob("f*.png"))[first - 1:first + 15]
    w, h = 216, 480
    img = Image.new("RGB", (w * 4, h * 4), "white")
    draw = ImageDraw.Draw(img)
    for i, f in enumerate(frames):
        im = Image.open(f).convert("RGB").resize((w, h))
        x, y = (i % 4) * w, (i // 4) * h
        img.paste(im, (x, y))
        draw.text((x + 4, y + 4), f.stem, fill="red")
    img.save(out)
    log("hoja de fotogramas:", out.name, len(frames))


def step_settings():
    """Ajustes (rectángulo mínimo) sin negro y vuelta al traductor sin negro, a 15 fotogramas por segundo."""
    rect = stage_rect()
    content = (0, rect[1], 1080, rect[3]) if rect else (0, 250, 1080, 2000)
    record_transition("Ajustes", content, "traductor-a-ajustes")
    time.sleep(1.5)
    shot("07-ajustes-rectangulo-minimo", content)
    log_windows("Ajustes")
    record_transition("Traductor", rect, "ajustes-a-traductor")
    time.sleep(2.0)
    shot("08-vuelta-al-traductor", stage_rect())
    tap_control(2)
    time.sleep(1.5)
    log("Repetir tras la vuelta:", strip_desc(dump()))
    shot("09-repetir-tras-la-vuelta", stage_rect())


def step_talkback():
    """TalkBack: ventanas de accesibilidad que ve el servicio y lo que escribe en logcat al tocar el lápiz."""
    service = "com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService"
    sh("logcat", "-c")
    sh("shell", "settings", "put", "secure", "enabled_accessibility_services", service)
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(5)
    acc = sh("shell", "dumpsys", "accessibility")
    log("servicios habilitados:", [l.strip()[:120] for l in acc.splitlines() if "Enabled services" in l][:2])
    attrs = [l.strip()[:200] for l in acc.splitlines() if re.search(r"Window\[|AccessibilityWindowInfo|type=|title=", l)]
    log("ventanas de accesibilidad:", len(attrs))
    for l in attrs[:30]:
        log("  ", l)
    rect = classify().get("lápiz")
    if rect:
        tap_at(*center(rect))  # con TalkBack, un toque enfoca y anuncia
        time.sleep(2.5)
        rect2 = classify().get("flotantes")
        if rect2:
            l, t, r, _ = rect2
            tap_at((l + r) / 2, t + BUTTON / 2 + 3 * (BUTTON + GAP))  # velocidad
            time.sleep(2.5)
    lines = [l for l in sh("logcat", "-d").splitlines() if re.search(r"TalkBack|talkback|Speech|speak|utterance", l, re.I)]
    log("líneas de TalkBack en logcat:", len(lines))
    for l in lines[:20]:
        log("  ", l[-170:])
    sh("shell", "settings", "put", "secure", "enabled_accessibility_services", "")
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "0")
    time.sleep(2)
    log("TalkBack desactivado:", "Enabled services:{}" in sh("shell", "dumpsys", "accessibility"))


def step_logcat():
    errors = [l[-140:] for l in sh("logcat", "-d").splitlines()
              if re.search(r"E Unity|F libc|SIGSEGV|FATAL EXCEPTION|E AndroidRuntime", l) and "AssetPackManager" not in l]
    log("logcat errores:", errors[:6] or "ninguno")


ALL = [("controls", step_controls), ("sheet", step_sheet), ("notice", step_notice_popup), ("settings", step_settings),
       ("talkback", step_talkback), ("logcat", step_logcat)]
for name, fn in ALL:
    if STEPS and name not in STEPS:
        continue
    log(f"== paso {name}")
    try:
        fn()
    except Exception as e:  # noqa: BLE001 - guion de evidencia
        log("ERROR en", name, repr(e))
(OUT / "fase1-guion.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
