#!/usr/bin/env python3
"""T39 (003): la cabecera del avatar con el motor real en el moto g84 y, con el simulado, en los AVD de 5,5 pulgadas y
de API 29. Conduce la app por adb, captura, graba a 15 fotogramas por segundo y mide el negro en la zona del avatar.
El escenario del anfitrión se anuncia como «Avatar listo» (su rectángulo es el del avatar en los dos estados de la
cabecera) y el botón de la franja como «Ocultar avatar» (expandida) o «Mostrar avatar» (compacta).
Uso: fase6-guion.py <serial> <carpeta-evidencia> [paso...]
Pasos con unityDevDebug: lista, entrada, mama, colores, vuelta, transiciones, teclado, accesibilidad, logcat
Pasos con mockDevDebug en los AVD: filas (maki_x86_64_55in), api29 (Pixel_4_-_API_29_-_10)"""
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw

SERIAL, OUT = sys.argv[1], Path(sys.argv[2])
STEPS = sys.argv[3:]
PKG = "com.makisimi.app.dev"
ACTIVITY = f"{PKG}/com.makisimi.app.MainActivity"
BOUNDS = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]")
FFMPEG = r"C:\Users\david\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
STAGE = r"^Avatar (listo|cargando|no respondió)$"
HIDE = r"^Ocultar avatar$"
SHOW = r"^Mostrar avatar$"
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


def find(root, desc=None, text=None, text_re=None, cls=None):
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


def find_all(root, desc):
    return [n for n in root.iter("node") if re.match(desc, n.get("content-desc", ""))]


def tap_at(x, y):
    sh("shell", "input", "tap", str(int(x)), str(int(y)))


def tap(desc=None, text=None, root=None):
    node = find(root if root is not None else dump(), desc=desc, text=text)
    if node is None:
        log("NO ENCONTRADO:", desc or text)
        return None
    tap_at(*center(bounds(node)))
    return node


SECTIONS = ("Traductor", "Catálogo", "Ajustes")


def section_nodes(root):
    """Los ítems de la píldora del menú: el activo muestra su nombre; los demás, solo su descripción (012, D-09)."""
    return [n for n in root.iter("node") if n.get("text") in SECTIONS or n.get("content-desc") in SECTIONS]


def tap_section(name):
    for node in section_nodes(dump()):
        if name in (node.get("text"), node.get("content-desc")):
            tap_at(*center(bounds(node)))
            return node
    log("NO ENCONTRADO: sección", name)
    return None


def dock_top(root):
    nodes = section_nodes(root)
    return min(bounds(n)[1] for n in nodes) - 24 if nodes else screen_size()[1] - 300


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


def black_fraction(path, rect, scale=1.0):
    r = tuple(int(v * scale) for v in rect)
    im = Image.open(path).convert("RGB").crop(r)
    px = list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())
    return sum(1 for p in px if max(p) < 40) / max(1, len(px))


def shot(name, rect=None):
    path = OUT / f"fase6-{name}.png"
    path.write_bytes(sh("exec-out", "screencap", "-p", binary=True))
    black = black_fraction(path, rect) if rect else None
    log(f"captura {path.name} rect={rect} negro={'-' if black is None else f'{black:.1%}'}")
    return path, black


def ime_rect():
    """El rectángulo visible del teclado: desde API 30, su InsetsSource; en API 29, el borde superior que el teclado
    declara en su ventana (mGivenContentInsets) mientras se muestra."""
    for line in sh("shell", "dumpsys", "window").splitlines():
        m = re.search(r"InsetsSource id=\d+ #\d+ type=ime frame=\[(\d+),(\d+)\]\[(\d+),(\d+)\].*visible=true", line)
        if m:
            return tuple(map(int, m.groups()))
    if "mInputShown=true" not in sh("shell", "dumpsys", "input_method"):
        return None
    text = sh("shell", "dumpsys", "window", "windows")
    block = text[text.find("InputMethod}"):]
    m = re.search(r"mGivenContentInsets=\[0,(\d+)\]", block)
    width, height = screen_size()
    return (0, int(m.group(1)), width, height) if m else None


def screen_size():
    m = re.search(r"(\d+)x(\d+)", sh("shell", "wm", "size"))
    return int(m.group(1)), int(m.group(2))


def density():
    m = re.search(r"(\d+)", sh("shell", "wm", "density"))
    return int(m.group(1)) / 160


def app_windows():
    """Ventanas de la app de arriba abajo: (nombre, rect, flags) según dumpsys window (los Popup no salen en
    uiautomator)."""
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


# --- Cabecera ------------------------------------------------------------------------------------------------------

def stage_rect(root=None):
    """El rectángulo del avatar: el escenario o, compacta, la cara (que lo cubre entero y uiautomator lista en su lugar)."""
    root = root if root is not None else dump()
    node = find(root, desc=STAGE)
    if node is not None:
        return bounds(node)
    face = face_node(root)
    return bounds(face) if face is not None else None


def face_node(root):
    for node in find_all(root, SHOW):
        if bounds(node)[0] < 500:
            return node
    return None


def toggle(root):
    """El botón de la franja: la cara compacta lleva la misma etiqueta, pero es más ancha que alta en la franja no."""
    for node in find_all(root, rf"{HIDE[:-1]}|{SHOW[1:]}"):
        l, t, r, b = bounds(node)
        if l > 500:
            return node
    return None


def header_state(root=None):
    node = toggle(root if root is not None else dump())
    if node is None:
        return None
    return "expandida" if re.match(HIDE, node.get("content-desc", "")) else "compacta"


def strip_rect(root=None):
    root = root if root is not None else dump()
    node = toggle(root)
    if node is None:
        return None
    _, t, _, b = bounds(node)
    width, _ = screen_size()
    return (0, t - 16, width, b + 16)


def strip_texts(root):
    """Los textos de la franja, en su alto (el estado del motor, el título de la seña y «n de m»)."""
    rect = strip_rect(root)
    if rect is None:
        return []
    _, top, _, bottom = rect
    found = []
    for node in root.iter("node"):
        text = node.get("text", "")
        if text and top <= center(bounds(node))[1] <= bottom:
            found.append(text)
    return found


def wait_header(state, seconds=10):
    root = wait_for(lambda r: header_state(r) == state, seconds)
    log(f"cabecera {state}:", root is not None)
    time.sleep(0.6)
    return root if root is not None else dump()


def launch(clear=False):
    sh("logcat", "-c")
    sh("shell", "am", "force-stop", PKG)
    if clear:
        sh("shell", "pm", "clear", PKG)
    sh("shell", "am", "start", "-n", ACTIVITY)
    root = wait_for(lambda r: find(r, desc=r"^Avatar listo$") is not None, 60)
    log("avatar listo en el traductor:", root is not None)
    # Tras borrar los datos, el primer arranque en un emulador lento pierde el primer toque de los segundos siguientes
    # (también sin los cambios de la 012): se espera a que se asiente
    time.sleep(6.0 if clear else 1.5)


def go_catalog():
    tap_section("Catálogo")
    root = wait_for(lambda r: header_state(r) is not None, 15)
    log("catálogo:", header_state(root) if root is not None else None,
        "| avatar =", stage_rect(root) if root is not None else None)
    time.sleep(1.0)
    return root if root is not None else dump()


def go_translator():
    tap_section("Traductor")
    root = wait_for(lambda r: find(r, desc=r"^Avatar listo$") is not None and header_state(r) is None, 15)
    time.sleep(1.0)
    return root if root is not None else dump()


def open_category(name):
    for _ in range(8):
        root = dump()
        # «Familia (22)» antes de la 012; desde su tarjeta de categoría, el nombre solo (el recuento va aparte)
        node = find(root, text_re=rf"^{name}(?: \(\d+\))?$")
        if node is not None and bounds(node)[3] < dock_top(root):
            tap_at(*center(bounds(node)))
            break
        swipe(540, dock_top(root) - 80, 540, dock_top(root) - 680, 500)
        time.sleep(0.6)
    else:
        log("NO ENCONTRADO: categoría", name)
        return None
    root = wait_for(lambda r: find(r, text="Reproducir todo") is not None or find(r, text_re=r"^Vacía") is not None, 10)
    log(f"categoría {name} abierta:", root is not None)
    return root


def scroll_to(desc):
    """Desplaza la lista con el dedo hasta que el nodo [desc] esté sobre la barra inferior."""
    for _ in range(10):
        root = dump()
        node = find(root, desc=desc)
        if node is not None and bounds(node)[3] < list_rect(root)[3]:
            return root
        lst = list_rect(root)
        swipe(300, lst[3] - 60, 300, lst[1] + 300, 600)
        time.sleep(0.6)
    log("NO ENCONTRADO:", desc)
    return None


def back_to_categories():
    if find(dump(), desc=r"^Atrás$") is not None:
        tap(desc=r"^Atrás$")
    wait_for(lambda r: find(r, text_re=r"^Familia \(") is not None, 8)


def list_rect(root):
    """El área de la lista: el nodo desplazable más grande bajo la franja (termina sobre la barra inferior)."""
    strip = strip_rect(root)
    lists = [bounds(n) for n in root.iter("node") if n.get("scrollable") == "true" and bounds(n)[1] >= strip[1]]
    if not lists:
        return (0, strip[3], screen_size()[0], dock_top(root))
    l, t_, r, b = max(lists, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
    # La lista sigue bajo la píldora, que flota encima: los gestos empiezan por encima de ella
    return (l, t_, r, min(b, dock_top(root)))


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
    scale = 540 / screen_size()[0]
    values = [black_fraction(f, rect, scale=scale) for f in sorted(frames.glob("f*.png"))]
    log(f"transición {label}: {len(values)} fotogramas a 15 fps, zona {rect}; negro máximo = {max(values):.1%}")
    dark = [i for i, v in enumerate(values) if v > 0.05]
    log("  fotogramas con negro > 5 %:", f"{dark[0]}..{dark[-1]}" if dark else "ninguno")
    sheet(frames, OUT / f"fase6-transicion-{label}.png")
    for f in frames.glob("*"):
        f.unlink()
    frames.rmdir()
    return max(values)


def changed_from(frames):
    """El primer fotograma que difiere del primero: la hoja empieza ahí (dos antes), no en un índice fijo."""
    base = Image.open(frames[0]).convert("L").resize((108, 240))
    for i, f in enumerate(frames):
        im = Image.open(f).convert("L").resize((108, 240))
        diff = sum(abs(a - b) for a, b in zip(base.tobytes(), im.tobytes())) / (108 * 240)
        if diff > 2:
            return max(0, i - 2)
    return 0


def sheet(folder, out):
    frames = sorted(folder.glob("f*.png"))
    start = changed_from(frames)
    frames = frames[start:start + 16]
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


def union(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))


# --- Pasos con el motor real ---------------------------------------------------------------------------------------

STATE = {}


def step_list():
    """La lista bajo la cabecera expandida y la cara en la franja compacta (RF-014)."""
    launch(clear=True)
    root = go_catalog()
    log("primera vez, la cabecera está", header_state(root))
    open_category("Familia")
    root = dump()
    avatar, strip = stage_rect(root), strip_rect(root)
    STATE["expanded"] = avatar
    log("expandida: avatar =", avatar, "| franja =", strip, "| alto del avatar dp =", (avatar[3] - avatar[1]) / density())
    first = find(root, text="abuela")
    log("primera fila bajo la franja:", first is not None and bounds(first)[1] >= strip[3])
    shot("01-familia-expandida", avatar)
    tap(desc=HIDE)
    root = wait_header("compacta")
    face = stage_rect(root)
    STATE["face"] = face
    log("compacta: cara =", face, "| lado dp =", (face[2] - face[0]) / density(), "| franja =", strip_rect(root))
    path, _ = shot("02-familia-compacta", face)
    Image.open(path).crop(face).resize((280, 280)).save(OUT / "fase6-02-cara-recorte.png")


def step_entry():
    """La entrada al catálogo con la cabecera compacta guardada: sin pasar por expandida y sin negro."""
    launch()
    translator = stage_rect()
    face = STATE.get("face") or (0, 0, 1, 1)
    peak = record("traductor-a-catalogo-compacta", union(translator, face), lambda: tap_section("Catálogo"), seconds=7)
    root = dump()
    log("al entrar, la cabecera está", header_state(root), "| cara =", stage_rect(root), "| negro máximo", f"{peak:.1%}")
    shot("03-entrada-compacta", stage_rect(root))


def step_mama():
    """«mama» resaltada en Familia mientras se signa, con la cabecera expandida al reproducir (RF-003, RF-015)."""
    open_category("Familia")
    log("antes de reproducir, la cabecera está", header_state())
    scroll_to(r"^Reproducir seña mama$")
    tap(desc=r"^Reproducir seña mama$")
    # «mama» dura 0,7 s a 1×: una ráfaga de capturas (unos 0,3 s cada una), sin volcados, que tardan casi lo mismo
    for i in range(5):
        shot(f"04-mama-{i + 1}", STATE.get("expanded"))
    root = dump()
    log("tras la seña: cabecera", header_state(root), "| avatar =", stage_rect(root))
    wait_for(lambda r: find(r, desc=r"^Reproduciendo$") is None, 10)
    log("al terminar la cabecera sigue", header_state())
    back_to_categories()


def step_colors():
    """«Reproducir todo» de Colores con «n de m» y el título de la seña en la franja (RF-008, RNF-005)."""
    open_category("Colores")
    tap(text="Reproducir todo")
    root = wait_for(lambda r: any(re.match(r"^\d+ de \d+$", t) for t in strip_texts(r)), 10, step=0.2)
    log("franja con la categoría sonando:", strip_texts(root) if root is not None else None)
    shot("05-colores-n-de-m", strip_rect(root) if root is not None else None)
    tap(desc=r"^Detener$")
    wait_for(lambda r: find(r, desc=r"^Reproduciendo$") is None, 10)


def step_back():
    """Volver al traductor mientras signa: la seña sigue y el encuadre es el guardado del traductor (RF-016, A-12)."""
    tap(text="Reproducir todo")
    wait_for(lambda r: find(r, desc=r"^Reproduciendo$") is not None, 5, step=0.2)
    root = go_translator()
    texts = [n.get("text") for n in root.iter("node") if n.get("text")]
    descs = [n.get("content-desc") for n in root.iter("node") if re.match(r"^(Encuadre|Pausar|Detener)", n.get("content-desc", ""))]
    log("en el traductor mientras signa: textos =", texts[:12], "| controles =", descs)
    shot("06-traductor-mientras-signa", stage_rect(root))
    time.sleep(2.0)
    shot("06b-traductor-encuadre-guardado", stage_rect())
    # «Detener» va en un Popup que uiautomator no lista: se espera a que la cola termine
    wait_for(lambda r: not any(n.get("text") == "verde" for n in r.iter("node")), 30, step=1.0)
    go_catalog()
    back_to_categories()


def step_transitions():
    """Traductor ↔ catálogo y expandida ↔ compacta por botón, por desplazamiento y soltando a medias, a 15 fps."""
    root = go_catalog()
    if header_state(root) != "expandida":
        tap(desc=HIDE if header_state(root) == "expandida" else SHOW)
        root = wait_header("expandida")
    expanded = stage_rect(root)
    go_translator()
    translator = stage_rect()
    zone = union(expanded, translator)
    record("traductor-a-catalogo", zone, lambda: tap_section("Catálogo"), seconds=7)
    time.sleep(1.0)
    record("catalogo-a-traductor", zone, lambda: tap_section("Traductor"), seconds=7)
    time.sleep(1.0)
    go_catalog()
    open_category("Verbos")
    # Buscar Verbos desplaza con el dedo la lista de categorías, y eso pliega la cabecera
    if header_state() == "compacta":
        tap(desc=SHOW)
    root = wait_header("expandida")
    expanded = stage_rect(root)
    log("Verbos, expandida: avatar =", expanded)
    record("boton-plegar", expanded, lambda: tap(desc=HIDE), seconds=6)
    wait_header("compacta")
    record("boton-desplegar", expanded, lambda: tap(desc=SHOW), seconds=6)
    root = wait_header("expandida")
    lst = list_rect(root)
    x = lst[2] // 3
    record("desplazar-plegar", expanded, lambda: swipe(x, lst[3] - 50, x, lst[1] + 50, 700))
    wait_header("compacta")
    root = dump()
    lst = list_rect(root)

    def unfold():
        for _ in range(5):
            swipe(x, lst[1] + 60, x, lst[3] - 40, 350)

    record("desplazar-desplegar", expanded, unfold, seconds=6)
    root = wait_header("expandida")
    rng = expanded[3] - expanded[1]
    lst = list_rect(root)
    y0 = lst[1] + 200
    record("soltar-cerca-de-expandida", expanded, lambda: swipe(x, y0 + int(rng * 0.3), x, y0, 900))
    log("tras soltar a un 30 %:", header_state())
    record("soltar-cerca-de-compacta", expanded, lambda: swipe(x, y0 + int(rng * 0.7), x, y0, 900))
    log("tras soltar a un 70 %:", wait_header("compacta") is not None and header_state())
    back_to_categories()


def step_keyboard():
    """El teclado abierto con la cabecera compacta: tapa el final de la lista, nunca el avatar ni la franja."""
    root = dump()
    tap_at(*center(bounds(find(root, cls="android.widget.EditText"))))
    wait_for(lambda r: ime_rect() is not None, 6)
    root = wait_header("compacta")
    ime = ime_rect()
    strip = strip_rect(root)
    log("teclado:", ime, "| franja:", strip, "| franja por encima del teclado:", bool(ime and strip and strip[3] <= ime[1]),
        "| cara:", stage_rect(root))
    shot("07-teclado-cabecera-compacta", stage_rect(root))
    sh("shell", "input", "keyevent", "4")
    time.sleep(1.0)
    log("al cerrar el teclado la cabecera sigue", header_state())


def step_accessibility():
    """Con TalkBack: el orden de ventanas y la franja leída con el título de la seña y «n de m» (RNF-005)."""
    service = "com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService"
    launch()
    go_catalog()
    back_to_categories()
    open_category("Colores")
    sh("shell", "settings", "put", "secure", "enabled_accessibility_services", service)
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(5)
    # Con TalkBack un toque solo enfoca: se reproduce con doble toque sobre el botón
    node = find(dump(), text="Reproducir todo")
    if node is not None:
        x, y = center(bounds(node))
        tap_at(x, y)
        time.sleep(0.4)
        tap_at(x, y)
        time.sleep(0.12)
        tap_at(x, y)
    root = wait_for(lambda r: any(re.match(r"^\d+ de \d+$", t) for t in strip_texts(r)), 10, step=0.3)
    log("ventanas de la app con TalkBack activo, de arriba abajo (dumpsys window):")
    for w in app_windows():
        log(f"  #{w['index']} {w['name']} rect={w['rect']} {w['flags']}")
    log("franja con TalkBack:", strip_texts(root) if root is not None else None)
    if root is not None:
        status = [n for n in root.iter("node") if any(re.match(r"^\d+ de \d+$", c.get("text", "")) for c in n.iter("node"))]
        log("nodo de la franja que agrupa título y «n de m»:", [(n.get("class"), n.get("content-desc"), n.get("focusable")) for n in status[-2:]])
    sh("shell", "settings", "delete", "secure", "enabled_accessibility_services")
    sh("shell", "settings", "put", "secure", "accessibility_enabled", "0")
    sh("shell", "am", "force-stop", "com.google.android.marvin.talkback")
    time.sleep(2)
    log("TalkBack desactivado:", "Enabled services:{}" in sh("shell", "dumpsys", "accessibility"))
    launch()


def step_logcat():
    """Errores del motor o del proceso en logcat durante la sesión."""
    errors = [l[-140:] for l in sh("logcat", "-d").splitlines()
              if re.search(r"E Unity|F libc|SIGSEGV|FATAL EXCEPTION|E AndroidRuntime", l) and "AssetPackManager" not in l]
    log("logcat errores:", errors[:6] or "ninguno")


# --- Pasos con el motor simulado en los AVD -------------------------------------------------------------------------

def visible_rows(root, area):
    return sorted({n.get("text") for n in root.iter("node")
                   if n.get("content-desc", "").startswith("Reproducir seña")
                   and area[1] <= center(bounds(n))[1] <= area[3]})


def step_rows():
    """Cuántas filas de Familia quedan visibles con la cabecera expandida en el AVD de 5,5 pulgadas (§8)."""
    launch(clear=True)
    go_catalog()
    open_category("Familia")
    # Buscar Familia desplazando la cuadrícula pliega la cabecera: se despliega con su botón antes de contar
    if header_state() == "compacta":
        tap(desc=SHOW)
    root = wait_header("expandida")
    area = list_rect(root)
    plays = [n for n in root.iter("node") if n.get("content-desc", "").startswith("Reproducir seña")
             and area[1] <= center(bounds(n))[1] <= area[3]]
    log(f"pantalla {screen_size()} a {density():.3f}: avatar = {stage_rect(root)}, lista = {area},",
        f"filas visibles enteras o en parte = {len(plays)}")
    shot("08-55in-familia-expandida", stage_rect(root))


def step_api29():
    """En API 29, con el teclado abierto, la franja queda por encima y el final de la lista se alcanza (D-07)."""
    launch(clear=True)
    root = go_catalog()
    before = stage_rect(root)
    tap_at(*center(bounds(find(root, cls="android.widget.EditText"))))
    wait_for(lambda r: ime_rect() is not None, 8)
    root = wait_header("compacta")
    tap(desc=SHOW)
    root = wait_header("expandida")
    ime = ime_rect()
    after = stage_rect(root)
    strip = strip_rect(root)
    log("sin teclado: avatar =", before, "| con teclado y expandida: avatar =", after, "| franja =", strip,
        "| teclado =", ime, "| franja por encima del teclado:", bool(ime and strip and strip[3] <= ime[1]))
    shot("09-api29-teclado-expandida", after)
    # Con el teclado abierto la lista se ve en una franja baja: un arrastre lento y corto pliega la cabecera menos de
    # la mitad y, al soltarlo, vuelve a expandida (003, el pegado de la cabecera); con gestos rápidos se pliega y la
    # lista baja, como haría el usuario
    for _ in range(14):
        swipe(540, ime[1] - 30, 540, strip[3] + 60, 60)
        time.sleep(0.7)
    root = dump()
    # Antes de la 012, «Verbos (130)»; desde su tarjeta de categoría, el recuento es un texto aparte, «130 señas»
    rows = [(n.get("text"), bounds(n)) for n in root.iter("node")
            if re.match(r"^(?:.+ \(\d+\)|\d+ señas?)$", n.get("text", ""))]
    log("tras desplazar con el teclado abierto: cabecera", header_state(root), "| últimas categorías =", rows[-2:],
        "| la última por encima del teclado:", bool(rows and rows[-1][1][3] <= ime_rect()[1]))
    shot("10-api29-teclado-final-de-la-lista")
    sh("shell", "input", "keyevent", "4")


ALL = {"lista": step_list, "entrada": step_entry, "mama": step_mama, "colores": step_colors, "vuelta": step_back,
       "transiciones": step_transitions, "teclado": step_keyboard, "accesibilidad": step_accessibility,
       "logcat": step_logcat, "filas": step_rows, "api29": step_api29}
for name in STEPS:
    fn = ALL[name]
    log(f"== {name}: {fn.__doc__.strip().splitlines()[0]}")
    try:
        fn()
    except Exception as e:  # noqa: BLE001 - el guion sigue con el paso siguiente y deja constancia
        log(f"ERROR en {name}: {e!r}")
log_path = OUT / "fase6-guion.log"
with log_path.open("a", encoding="utf-8") as f:
    f.write("\n".join(LOG) + "\n")
print("registro:", log_path)
