#!/usr/bin/env python3
"""T53 (012): graba traductor → catálogo → traductor con unityDevDebug y mide el negro y el resalte de la píldora.

Uso: t53-transiciones.py <serial> <carpeta-de-salida> [claro|oscuro]

Graba la pantalla con `screenrecord` (a la mitad de resolución), toca «Catálogo» y después «Traductor» en la píldora
y saca los fotogramas con ffmpeg. A 15 fotogramas por segundo cuenta el negro (un píxel con los tres canales por
debajo de 40, como en la 003) en toda la pantalla y en el rectángulo del avatar y deja una hoja de cada transición
desde el toque; los fotogramas a 60 por segundo quedan en `work-*/60` para t53-resalte.py, que mide el resalte de la
píldora. Deja también un registro en la carpeta.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

SERIAL, OUT = sys.argv[1], Path(sys.argv[2])
THEME = sys.argv[3] if len(sys.argv) > 3 else "claro"
PKG = "com.makisimi.app.dev"
FFMPEG = r"C:\Users\david\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
BOUNDS = r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"'
SCALE = 0.5  # la grabación va a 540 × 1200
OUT.mkdir(parents=True, exist_ok=True)
LOG = []


def log(*parts):
    line = " ".join(str(p) for p in parts)
    LOG.append(line)
    print(line)


def adb(*args, timeout=60):
    return subprocess.run(["adb", "-s", SERIAL, *args], capture_output=True, timeout=timeout)


def dump():
    adb("shell", "uiautomator", "dump", "/sdcard/ui.xml")
    return adb("exec-out", "cat", "/sdcard/ui.xml").stdout.decode("utf-8", "replace")


def find(xml, label):
    m = re.search(r'(?:text|content-desc)="%s"[^>]*?%s' % (re.escape(label), BOUNDS), xml)
    return None if not m else tuple(int(g) for g in m.groups())


def wait_for(label, seconds):
    deadline = time.time() + seconds
    while time.time() < deadline:
        found = find(dump(), label)
        if found:
            return found
        time.sleep(0.5)
    raise SystemExit(f"no aparece {label}")


def center(rect):
    return (rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2


def black(im, rect):
    crop = im.crop(tuple(int(v * SCALE) for v in rect))
    data = crop.get_flattened_data() if hasattr(crop, "get_flattened_data") else crop.getdata()
    return sum(1 for p in data if max(p[:3]) < 40) / max(1, len(data))


def frames(video, fps, folder):
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.png"):
        old.unlink()
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(video), "-vf", f"fps={fps}",
                    str(folder / "f%04d.png")], capture_output=True)
    return sorted(folder.glob("f*.png"))


def sheet(paths, out, first, count=16):
    chosen = paths[first:first + count]
    thumbs = [Image.open(p).convert("RGB").resize((135, 300)) for p in chosen]
    canvas = Image.new("RGB", (135 * 8, 320 * ((len(thumbs) + 7) // 8)), "white")
    draw = ImageDraw.Draw(canvas)
    for i, thumb in enumerate(thumbs):
        x, y = (i % 8) * 135, (i // 8) * 320
        canvas.paste(thumb, (x, y))
        draw.text((x + 4, y + 302), f"f{first + i:03d}", fill="black")
    canvas.save(out)


def tap_frame(paths, dock):
    """El primer fotograma en que el interior de la píldora, que es opaca, cambia más que el ruido del vídeo."""
    inner = (dock[0] + 60, dock[1] + 20, dock[2] - 60, dock[3] - 20)
    box = tuple(int(v * SCALE) for v in inner)
    base = Image.open(paths[0]).convert("RGB").crop(box).load()
    w, h = box[2] - box[0], box[3] - box[1]
    for i, path in enumerate(paths[1:], start=1):
        px = Image.open(path).convert("RGB").crop(box).load()
        changed = sum(1 for y in range(0, h, 2) for x in range(0, w, 2)
                      if max(abs(px[x, y][c] - base[x, y][c]) for c in range(3)) > 60)
        if changed > 40:
            return i
    return 0


def transition(label, tap_label, stage_label="Avatar listo"):
    before = dump()
    target = find(before, tap_label)
    dock = find(before, "Traductor"), find(before, "Catálogo"), find(before, "Ajustes")
    dock_rect = (min(d[0] for d in dock) - 60, min(d[1] for d in dock), max(d[2] for d in dock) + 60,
                 max(d[3] for d in dock))
    stage_before = find(before, stage_label)
    rec = subprocess.Popen(["adb", "-s", SERIAL, "shell", "screenrecord", "--size", "540x1200", "--time-limit", "4",
                            "--bit-rate", "8000000", "/sdcard/t53.mp4"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    adb("shell", "input", "tap", *map(str, center(target)))
    rec.wait(timeout=30)
    time.sleep(1.0)
    stage_after = find(dump(), stage_label)
    work = OUT / f"work-{label}"
    work.mkdir(exist_ok=True)
    video = work / "t53.mp4"
    adb("pull", "/sdcard/t53.mp4", str(video))

    # Negro a 15 fotogramas por segundo, en toda la pantalla y en la unión de los dos rectángulos del avatar
    at15 = frames(video, 15, work / "15")
    # Una sección sin avatar (Ajustes) no publica rectángulo: cuenta el de la otra
    rects = [r for r in (stage_before, stage_after) if r]
    stage = (min(r[0] for r in rects), min(r[1] for r in rects), max(r[2] for r in rects), max(r[3] for r in rects))
    whole = (0, 0, 1080, 2400)
    values = [(black(Image.open(p).convert("RGB"), whole), black(Image.open(p).convert("RGB"), stage)) for p in at15]
    log(f"{label}: {len(at15)} fotogramas a 15 fps; negro máximo en pantalla {max(v[0] for v in values):.1%}, "
        f"en el avatar {max(v[1] for v in values):.1%} (rectángulos {stage_before} → {stage_after})")
    dark = [i for i, v in enumerate(values) if v[1] > 0.05]
    log("  fotogramas con más del 5 % de negro en el avatar:", f"{dark}" if dark else "ninguno")

    # Los fotogramas a 60 por segundo, para t53-resalte.py
    frames(video, 60, work / "60")
    # La hoja empieza un fotograma antes del toque: el primero en que el interior de la píldora cambia de verdad
    sheet(at15, OUT / f"t53-{THEME}-{label}.png", max(0, tap_frame(at15, dock_rect) - 1))
    return values


adb("shell", "cmd", "uimode", "night", "yes" if THEME == "oscuro" else "no")
adb("shell", "am", "force-stop", PKG)
adb("shell", "am", "start", "-W", "-n", f"{PKG}/com.makisimi.app.MainActivity")
wait_for("Avatar listo", 30)
time.sleep(3)
transition("traductor-a-catalogo", "Catálogo")
time.sleep(2)
transition("catalogo-a-traductor", "Traductor")
(OUT / f"t53-{THEME}.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
