#!/usr/bin/env python3
"""T30 (003): comprobación del catálogo con el motor real en el moto g84. Conduce la app por adb, captura y mide.
La ventana flotante y la lista viven en la ventana de la Activity (uiautomator las ve); los avisos del catálogo y la
insignia van en Popup, que `uiautomator dump` no lista: sus rectángulos se leen de `dumpsys window windows`.
Uso: fase5-guion.py <serial> <carpeta-evidencia> [paso...]   (sin pasos corre todos salvo sync y sync-fallo)
Pasos: lista, mama, alfabeto, colores, transiciones, teclado, apaisado, accesibilidad, siembra, logcat;
       sync y sync-fallo esperan instalada la compilación de prueba correspondiente (versión empaquetada distinta,
       con o sin los eventos de catálogo descartados)."""
import json
import re
import sqlite3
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
ROOT = Path(__file__).resolve().parents[3]
CATALOG = ROOT / "core/database/src/main/assets/catalog.json"
DP = 2.5  # 400 dpi
ASPECT = 1.25
HANDLE = r"^Mover la ventana del avatar$"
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


def inside(point, rect):
    x, y = point
    l, t, r, b = rect
    return l <= x <= r and t <= y <= b


def find(root, desc=None, text=None, cls=None, text_re=None):
    for node in root.iter("node"):
        if desc and re.match(desc, node.get("content-desc", "")):
            return node
        if text and node.get("text", "") == text:
            return node
        if text_re and re.match(text_re, node.get("text", "")):
            return node
        if cls and node.get("class", "") == cls:
            return node
    return None


def tap_at(x, y):
    sh("shell", "input", "tap", str(int(x)), str(int(y)))


def tap(desc=None, text=None, root=None):
    node = find(root if root is not None else dump(), desc=desc, text=text)
    if node is None:
        log("NO ENCONTRADO:", desc or text)
        return None
    tap_at(*center(bounds(node)))
    return node


def swipe(x1, y1, x2, y2, millis=400):
    sh("shell", "input", "swipe", str(int(x1)), str(int(y1)), str(int(x2)), str(int(y2)), str(millis))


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


def shot(name, rect=None):
    path = OUT / f"fase5-{name}.png"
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


def log_windows(label):
    log(f"ventanas ({label}), de arriba abajo:")
    for w in windows():
        log(f"  #{w['index']} {w['name']} rect={w['rect']} {w['flags']}")


def ime_rect():
    """El rectángulo visible del teclado según los insets de la ventana (la ventana InputMethod ocupa toda la pantalla)."""
    for line in sh("shell", "dumpsys", "window").splitlines():
        m = re.search(r"InsetsSource id=\d+ #\d+ type=ime frame=\[(\d+),(\d+)\]\[(\d+),(\d+)\].*visible=true", line)
        if m:
            return tuple(map(int, m.groups()))
    return None


# --- Catálogo -----------------------------------------------------------------------------------------------------

def stage_rect(root=None):
    node = find(root if root is not None else dump(), desc=r"^Avatar (listo|cargando|no respondió)$")
    return bounds(node) if node is not None else None


def window_rect(root=None):
    """La ventana flotante: el asa es su fila superior y el alto es 1,25 veces el ancho (WindowBounds.ASPECT)."""
    node = find(root if root is not None else dump(), desc=HANDLE)
    if node is None:
        return None
    l, t, r, _ = bounds(node)
    return (l, t, r, t + round((r - l) * ASPECT))


def bubble_rect(root=None):
    node = find(root if root is not None else dump(), desc=r"^Mostrar avatar$")
    return bounds(node) if node is not None else None


def progress(root):
    node = find(root, text_re=r"^\d+ de \d+$")
    return node.get("text") if node is not None else None


def current_row(root):
    """La glosa de la fila resaltada: Compose funde en la fila (pulsable) la descripción «Reproduciendo» de su icono,
    así que el nodo abarca la fila entera; la glosa es el primer texto dentro de su alto."""
    row = find(root, desc=r"^Reproduciendo$")
    if row is None:
        return None
    l0, t0, _, b0 = bounds(row)
    candidates = []
    for node in root.iter("node"):
        text = node.get("text", "")
        if not text or node.get("class") != "android.widget.TextView":
            continue
        l, t, _, b = bounds(node)
        if t >= t0 - 2 and b <= b0 + 2 and l >= l0 - 2:
            candidates.append((t, l, text))
    return min(candidates)[2] if candidates else None


def launch(clear=False):
    sh("logcat", "-c")
    sh("shell", "am", "force-stop", PKG)
    if clear:
        sh("shell", "pm", "clear", PKG)
    sh("shell", "am", "start", "-n", ACTIVITY)
    root = wait_for(lambda r: find(r, desc=r"^Avatar listo$") is not None, 40)
    log("avatar listo en el traductor:", root is not None)
    time.sleep(1.5)


def go_catalog():
    tap(text="Catálogo")
    root = wait_for(lambda r: find(r, desc=HANDLE) is not None and find(r, text_re=r"^Familia \(") is not None, 15)
    log("catálogo con ventana y lista:", root is not None, "ventana =", window_rect(root))
    time.sleep(1.0)
    return root if root is not None else dump()


def go_translator():
    tap(text="Traductor")
    root = wait_for(lambda r: find(r, desc=r"^Avatar listo$") is not None, 15)
    log("traductor con escenario:", stage_rect(root) if root is not None else None)
    time.sleep(1.0)


def go_back_to_categories():
    """Vuelve a la lista de categorías solo si hay una categoría abierta (atrás desde la lista saldría del catálogo)."""
    if find(dump(), desc=r"^Atrás$") is not None:
        sh("shell", "input", "keyevent", "4")
    wait_for(lambda r: find(r, text_re=r"^Familia \(") is not None, 8)


def free_x(root):
    """Una abscisa fuera de la ventana flotante: las filas ocupan todo el ancho y la ventana solo su lado."""
    win = window_rect(root)
    return 900 if win is None or win[2] < 850 else 180


def scroll_to_row(gloss):
    """Desplaza la lista de señas hasta que la fila [gloss] esté a la vista (están en orden alfabético)."""
    for _ in range(12):
        root = dump()
        node = find(root, text=gloss)
        if node is not None and bounds(node)[3] < 2060:
            return root
        swipe(960, 1900, 960, 1000, 500)
        time.sleep(0.5)
    log("NO ENCONTRADO: fila", gloss)
    return None


def open_category(name):
    """Abre una categoría por su nombre; si su tarjeta cae bajo la ventana, desplaza la lista (los toques sobre la
    ventana no llegan a la lista: RF-016)."""
    for _ in range(6):
        root = dump()
        node = find(root, text_re=rf"^{name} \(\d+\)$")
        if node is not None and bounds(node)[3] < 2060:
            tap_at(free_x(root), center(bounds(node))[1])
            break
        swipe(960, 1900, 960, 1100, 500)
        time.sleep(0.6)
    else:
        log("NO ENCONTRADO: categoría", name)
        return None
    root = wait_for(lambda r: find(r, text="Reproducir todo") is not None, 10)
    log(f"categoría {name} abierta:", root is not None)
    return root


def play_all():
    tap(text="Reproducir todo")


def stop_playback():
    tap(desc=r"^Detener$")
    wait_for(lambda r: progress(r) is None and find(r, desc=r"^Reproduciendo$") is None, 10)


def evidence_events():
    """Las líneas MakiEvidence de logcat (instrumentación temporal: tipo del evento, glosa e índice de los tramos)."""
    return [l.split("MakiEvidence", 1)[1].strip(": ") for l in sh("logcat", "-d").splitlines() if "MakiEvidence" in l]


def expected_glosses(category_id):
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    category = next(c for c in data["categories"] if c["id"] == category_id)
    return sorted((s["gloss"] for s in category["signs"]), key=lambda g: g.replace("ñ", "n{"))


# --- Pasos --------------------------------------------------------------------------------------------------------

def step_list():
    """La lista se ve detrás del avatar (fondo transparente) y la cara en la burbuja."""
    launch()
    root = go_catalog()
    win = window_rect(root)
    behind = [n.get("text") for n in root.iter("node") if n.get("text") and inside(center(bounds(n)), win)]
    log("textos de la lista bajo la ventana (uiautomator):", behind)
    shot("01-lista-detras-del-avatar", win)
    log_windows("catálogo")
    tap(desc=r"^Minimizar$")
    root = wait_for(lambda r: bubble_rect(r) is not None, 8)
    bub = bubble_rect(root)
    log("burbuja:", bub, "lado dp =", (bub[2] - bub[0]) / DP if bub else None)
    path, black = shot("02-burbuja-con-la-cara", bub)
    Image.open(path).crop(bub).resize((280, 280)).save(OUT / "fase5-02-burbuja-recorte.png")
    tap(desc=r"^Mostrar avatar$")
    root = wait_for(lambda r: find(r, desc=HANDLE) is not None, 8)
    log("ventana restaurada:", window_rect(root))


def step_mama():
    """Reproducir «mama» desde Familia: la fila se resalta y la ventana la signa encima de la lista (RF-003)."""
    sh("logcat", "-c")
    open_category("Familia")
    scroll_to_row("mama")
    win = window_rect()
    tap(desc=r"^Reproducir seña mama$")
    # «mama» dura 0,7 s a 1×: la captura va antes que cualquier volcado (un volcado tarda casi lo mismo)
    shot("03-mama-resaltada", win)
    root = wait_for(lambda r: find(r, desc=r"^Reproduciendo$") is not None, 3, step=0.05)
    log("fila resaltada (volcado durante la seña):", current_row(root) if root is not None else "no alcanzado")
    root = wait_for(lambda r: find(r, desc=r"^Reproduciendo$") is None, 10)
    log("fila liberada al terminar:", root is not None)
    log("eventos:", evidence_events())
    go_back_to_categories()


def step_alphabet():
    """Deletreo (letras del Alfabeto) legible en tamaño medio: tres capturas durante «Reproducir todo»."""
    open_category("Alfabeto")
    play_all()
    for i in range(3):
        time.sleep(1.6)
        root = dump()
        log("alfabeto:", progress(root), current_row(root))
        shot(f"04-alfabeto-{i + 1}-{current_row(root) or 'x'}", window_rect(root))
    stop_playback()
    log("Detener vacía la cola:", progress(dump()))
    go_back_to_categories()


def step_colors():
    """«Reproducir todo» de Colores: «n de 12», fila en curso, y span.gloss frente a las glosas del catálogo."""
    open_category("Colores")
    sh("logcat", "-c")
    play_all()
    seen = []
    end = time.time() + 30
    while time.time() < end:
        root = dump()
        p, row = progress(root), current_row(root)
        if p is None and seen:
            break
        if (p, row) != (seen[-1] if seen else None):
            seen.append((p, row))
            if p is not None and len([s for s in seen if s[0] is not None]) == 2:
                shot(f"05-colores-{p.replace(' ', '-')}", window_rect(root))
        time.sleep(0.15)
    log("secuencia (n de m, fila):", seen)
    events = evidence_events()
    spans = [e for e in events if e.startswith("event type=span")]
    glosses = [re.search(r'"gloss":"([^"]*)"', e).group(1) for e in spans if '"gloss":"' in e]
    expected = expected_glosses("colors")
    log("started:", [e for e in events if e.startswith("event type=started")])
    log("span.gloss del motor:", glosses)
    log("glosas del catálogo:   ", expected)
    log("coinciden:", glosses == expected, "| tramos:", len(spans), "| completed:",
        any(e.startswith("event type=completed") for e in events))
    go_back_to_categories()


def record(label, rect, action, seconds=4):
    rec = subprocess.Popen(["adb", "-s", SERIAL, "shell", "screenrecord", "--size", "540x1200", "--time-limit",
                            str(seconds), "--bit-rate", "6000000", "/sdcard/trans.mp4"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    action()
    rec.wait(timeout=30)
    frames = OUT / f"frames-{label}"
    frames.mkdir(exist_ok=True)
    for old in frames.glob("*"):
        old.unlink()
    subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/trans.mp4", str(frames / "trans.mp4")], capture_output=True)
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(frames / "trans.mp4"), "-vf", "fps=15",
                    str(frames / "f%03d.png")], capture_output=True)
    if callable(rect):
        rect = rect()
    values = [black_fraction(f, rect, scale=0.5) for f in sorted(frames.glob("f*.png"))]
    log(f"transición {label}: {len(values)} fotogramas a 15 fps, zona {rect}; negro máximo = {max(values):.1%}")
    log("  negro por fotograma (15-45): " + " ".join(f"{v:.0%}" for v in values[15:45]))
    dark = [i for i, v in enumerate(values) if v > 0.05]
    log("  fotogramas con negro > 5 %:", f"{dark[0]}..{dark[-1]}" if dark else "ninguno")
    sheet(frames, OUT / f"fase5-transicion-{label}.png")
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


def step_transitions():
    """Traductor ↔ catálogo, medio ↔ grande y minimizar ↔ restaurar grabados a 15 fps: 0 % de negro (RNF-006)."""
    root = go_catalog()
    medium = window_rect(root)
    go_translator()
    stage = stage_rect()
    record("traductor-a-catalogo", medium, lambda: tap(text="Catálogo"))
    time.sleep(1.0)
    record("catalogo-a-traductor", stage, lambda: tap(text="Traductor"))
    time.sleep(1.0)
    go_catalog()
    record("medio-a-grande", lambda: window_rect(), lambda: tap(desc=r"^Tamaño grande$"))
    large = window_rect()
    log("ventana grande:", large, "ancho dp =", (large[2] - large[0]) / DP)
    shot("06-ventana-grande", large)
    record("grande-a-medio", medium, lambda: tap(desc=r"^Tamaño medio$"))
    record("minimizar", lambda: bubble_rect(), lambda: tap(desc=r"^Minimizar$"))
    record("restaurar", medium, lambda: tap(desc=r"^Mostrar avatar$"))
    log("ventana tras restaurar:", window_rect())


def step_keyboard():
    """Con la ventana abajo y el teclado abierto, la ventana queda por encima del teclado, reducida si hace falta."""
    root = dump()
    handle = find(root, desc=HANDLE)
    hx, hy = center(bounds(handle))
    swipe(hx, hy, 980, 2150, 600)
    root = wait_for(lambda r: (window_rect(r) or (0, 0, 0, 0))[1] > 1200, 6)
    log("ventana arrastrada abajo a la derecha:", window_rect(root))
    tap_at(*center(bounds(find(root, cls="android.widget.EditText"))))
    wait_for(lambda r: ime_rect() is not None, 6)
    time.sleep(1.0)
    root = dump()
    ime = ime_rect()
    win = window_rect(root)
    log("teclado:", ime, "| ventana:", win, "| por encima del teclado:", bool(ime and win and win[3] <= ime[1] + 2),
        "| alto dp =", (win[3] - win[1]) / DP if win else None)
    shot("07-ventana-sobre-el-teclado", win)
    sh("shell", "input", "keyevent", "4")
    root = wait_for(lambda r: ime_rect() is None and (window_rect(r) or (0, 0, 0, 0))[1] > 1200, 8)
    log("sin teclado la ventana vuelve a:", window_rect(root), "| teclado:", ime_rect())
    if root is None:
        shot("07b-sin-teclado", window_rect())
        root = dump()
    handle = find(root, desc=HANDLE)
    hx, hy = center(bounds(handle))
    swipe(hx, hy, 120, 400, 600)
    root = wait_for(lambda r: (window_rect(r) or (9999, 9999, 0, 0))[1] < 1000, 6)
    log("ventana devuelta arriba a la izquierda:", window_rect(root))


def step_landscape():
    """En apaisado la ventana se reduce para caber en el alto disponible (A-15). Con el motor real el reproductor de
    Unity pide orientación vertical a la Activity (defaultScreenOrientation del proyecto Unity) y el giro no ocurre:
    el paso lo deja constar y la geometría se comprueba con el motor simulado."""
    if find(dump(), desc=HANDLE) is None:
        launch()
        go_catalog()
    requested = [l.strip()[:80] for l in sh("shell", "dumpsys", "window").splitlines() if "mLastOrientation=" in l]
    log("orientación pedida por la Activity (1 = vertical, -1 = sin preferencia):", requested[:1])
    sh("shell", "settings", "put", "system", "accelerometer_rotation", "0")
    sh("shell", "wm", "user-rotation", "lock", "1")
    root = wait_for(lambda r: r.get("rotation") == "1", 8)
    if root is None:
        log("la pantalla no gira (rotation sigue en 0): la Activity está bloqueada en vertical")
        sh("shell", "wm", "user-rotation", "lock", "0")
        return
    time.sleep(1.0)
    root = dump()
    win = window_rect(root)
    log("apaisado: ventana =", win, "| ancho dp =", (win[2] - win[0]) / DP if win else None,
        "| alto dp =", (win[3] - win[1]) / DP if win else None)
    shot("08-apaisado", win)
    sh("shell", "wm", "user-rotation", "lock", "0")
    wait_for(lambda r: r.get("rotation") == "0", 8)
    time.sleep(0.8)
    log("vertical de nuevo: ventana =", window_rect())


def step_accessibility():
    """Orden de ventanas que ve un servicio de accesibilidad con el catálogo abierto (Popups de avisos e insignia)."""
    service = "com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService"
    sh("shell", "settings", "put", "secure", "enabled_accessibility_services", service)
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(5)
    acc = sh("shell", "dumpsys", "accessibility")
    attrs = [l.strip()[:200] for l in acc.splitlines() if re.search(r"AccessibilityWindowInfo|title=|type=", l)]
    log("ventanas de accesibilidad:", len(attrs))
    for l in attrs[:24]:
        log("  ", l)
    log_windows("catálogo con TalkBack")
    # Borrar la clave (no vaciarla) y parar el proceso: con «put ""» TalkBack volvía a activarse solo
    sh("shell", "settings", "delete", "secure", "enabled_accessibility_services")
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "0")
    sh("shell", "am", "force-stop", "com.google.android.marvin.talkback")
    time.sleep(2)
    log("TalkBack desactivado:", "Enabled services:{}" in sh("shell", "dumpsys", "accessibility"),
        "| servicios:", sh("shell", "settings", "get", "secure", "enabled_accessibility_services").strip())


def pull_db():
    """Versión y recuentos del catálogo guardado (run-as de la compilación de depuración); None si aún no hay base."""
    folder = OUT / "db"
    folder.mkdir(exist_ok=True)
    for name in ("maki.db", "maki.db-wal", "maki.db-shm"):
        data = sh("exec-out", "run-as", PKG, "cat", f"databases/{name}", binary=True)
        (folder / name).write_bytes(data)
    version, counts = None, None
    try:
        con = sqlite3.connect(folder / "maki.db")
        try:
            version = con.execute("SELECT version FROM catalog_meta").fetchone()
            counts = con.execute("SELECT (SELECT COUNT(*) FROM categories), (SELECT COUNT(*) FROM signs)").fetchone()
        finally:
            con.close()
    except sqlite3.Error:
        pass
    for name in ("maki.db", "maki.db-wal", "maki.db-shm"):
        try:
            (folder / name).unlink(missing_ok=True)
        except OSError:
            pass
    return version[0] if version else None, counts


def step_seed():
    """Siembra inicial (pm clear + arranque, tres veces): duración registrada por la instrumentación temporal."""
    for attempt in range(3):
        launch(clear=True)
        time.sleep(3)
        log(f"siembra {attempt + 1}:", [e for e in evidence_events() if e.startswith("seed")])
    log("versión guardada y recuento:", pull_db())


def watch_db(seconds):
    """Versión guardada cada medio segundo desde el arranque: muestra la siembra y el reemplazo."""
    seen = []
    start = time.time()
    while time.time() - start < seconds:
        version, counts = pull_db()
        if not seen or seen[-1][1] != version:
            seen.append((round(time.time() - start, 1), version, counts))
        time.sleep(0.5)
    return seen


def step_sync():
    """Compilación de prueba con otra versión empaquetada: el motor avisa listo con dbc15dc9, la app pide el catálogo
    y lo reemplaza."""
    sh("logcat", "-c")
    sh("shell", "am", "force-stop", PKG)
    sh("shell", "pm", "clear", PKG)
    sh("shell", "am", "start", "-n", ACTIVITY)
    log("versión guardada desde el arranque (s, versión, recuentos):", watch_db(14))
    events = evidence_events()
    log("eventos de catálogo:", [e for e in events if "catalog" in e or e.startswith("seed")][:12])
    log("tras la sincronización:", pull_db())
    errors = [l[-160:] for l in sh("logcat", "-d").splitlines() if re.search(r" E (catalog|MakiSimi)", l)]
    log("errores catalog/MakiSimi:", errors or "ninguno")


def step_sync_failure():
    """Compilación de prueba que descarta la respuesta a GetCatalog: pasado el plazo se conserva el catálogo anterior
    y se registra catalog/sync."""
    sh("logcat", "-c")
    sh("shell", "am", "force-stop", PKG)
    sh("shell", "pm", "clear", PKG)
    sh("shell", "am", "start", "-n", ACTIVITY)
    log("versión guardada desde el arranque (s, versión, recuentos):", watch_db(18))
    log("eventos de catálogo:", [e for e in evidence_events() if "catalog" in e or e.startswith("seed")][:8])
    errors = [l[-160:] for l in sh("logcat", "-d").splitlines() if re.search(r" E (catalog|MakiSimi)", l)]
    log("errores catalog/MakiSimi:", errors or "ninguno")
    go_catalog()
    shot("09-catalogo-conservado-tras-el-fallo", window_rect())


def step_logcat():
    """Errores del motor o del proceso en logcat y tamaño del catálogo empaquetado (RNF-003)."""
    errors = [l[-140:] for l in sh("logcat", "-d").splitlines()
              if re.search(r"E Unity|F libc|SIGSEGV|FATAL EXCEPTION|E AndroidRuntime", l) and "AssetPackManager" not in l]
    log("logcat errores:", errors[:6] or "ninguno")
    log("tamaño de assets/catalog.json:", CATALOG.stat().st_size, "bytes")


ALL = [("lista", step_list), ("mama", step_mama), ("alfabeto", step_alphabet), ("colores", step_colors),
       ("transiciones", step_transitions), ("teclado", step_keyboard), ("apaisado", step_landscape),
       ("accesibilidad", step_accessibility), ("siembra", step_seed), ("logcat", step_logcat),
       ("sync", step_sync), ("sync-fallo", step_sync_failure)]
for name, fn in ALL:
    if STEPS and name not in STEPS:
        continue
    if not STEPS and name in ("sync", "sync-fallo"):
        continue
    log(f"== {name}: {fn.__doc__.strip().splitlines()[0]}")
    try:
        fn()
    except Exception as e:  # noqa: BLE001 - el guion sigue con el paso siguiente y deja constancia
        log(f"ERROR en {name}: {e!r}")
log_path = OUT / "fase5-guion.log"
with log_path.open("a", encoding="utf-8") as f:
    f.write("\n".join(LOG) + "\n")
print("registro:", log_path)
