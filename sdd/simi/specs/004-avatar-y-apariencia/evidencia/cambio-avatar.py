"""T77 (004): el primer cambio a cada avatar inactivo y la vuelta a Lucía, sin fotogramas negros (012 RNF-004).

Uso: python cambio-avatar.py <serial>

Con `unityDevDebug` instalado (adaptado de `specs/012-identidad-visual/evidencia/t53-transiciones.py`). Por cada avatar
inactivo, en un arranque en frío distinto (así es el primer cambio de su proceso), abre Ajustes > Avatar con Lucía
actual, graba con `screenrecord` a 540 × 1200, elige el avatar, espera y vuelve a Lucía. Saca los fotogramas con
ffmpeg a 15 por segundo y cuenta como negro un píxel con los tres canales por debajo de 40, como la 003 y la 012. Un
fotograma «tiene negro» si el negro del rectángulo del escenario pasa del 5 % (el umbral de la 012) o, con un avatar
de ropa oscura, de su propio nivel en reposo más 5 puntos. Deja `cambio-<avatar>.mp4`, una hoja por grabación y el
registro `logs/cambio-avatar.txt`.
"""

import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image, ImageDraw

from dispositivo import APP, ENV, Device

HERE = Path(__file__).resolve().parent
FFMPEG = (r"C:\Users\david\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
          r"\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe")
SCALE = 0.5
AVATARS = ["Mateo", "Rosa", "Valeria"]


def black(image, rect):
    crop = image.crop(tuple(int(v * SCALE) for v in rect)).convert("RGB")
    data = list(crop.getdata())
    return sum(1 for p in data if max(p) < 40) / len(data)


def bounds(node):
    return tuple(int(v) for v in node.get("bounds").replace("][", ",").strip("[]").split(","))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    d = Device(sys.argv[1])
    log = []

    def note(text):
        print(text, flush=True)
        log.append(text)

    total = 0
    for name in AVATARS:
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(2)
        d.tap_text("Ajustes")
        time.sleep(1.5)
        d.tap_text("Avatar", exact=True)
        time.sleep(3)
        stage = bounds(d.find("Avatar listo"))
        target, lucia = d.find(name, exact=True), d.find("Lucía", exact=True)
        rec = subprocess.Popen(["adb", "-s", d.serial, "shell", "screenrecord", "--size", "540x1200", "--time-limit",
                                "9", "--bit-rate", "8000000", "/sdcard/cambio.mp4"], env=ENV,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        d.tap(*d.center(target))
        time.sleep(3.5)
        d.tap(*d.center(lucia))
        rec.wait(timeout=30)
        time.sleep(1)
        video = HERE / f"cambio-{name.lower()}.mp4"
        subprocess.run(["adb", "-s", d.serial, "pull", "/sdcard/cambio.mp4", str(video)], env=ENV, capture_output=True)
        work = Path(tempfile.gettempdir()) / f"maki-cambio-{name.lower()}"
        work.mkdir(parents=True, exist_ok=True)
        for old in work.glob("*.png"):
            old.unlink()
        subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(video), "-vf", "fps=15",
                        str(work / "f%04d.png")], capture_output=True)
        frames = sorted(work.glob("f*.png"))
        values = [black(Image.open(p), stage) for p in frames]
        # Nivel en reposo: el mínimo de la grabación es Lucía quieta; el del avatar, la mediana a mitad de grabación
        middle = sorted(values[len(values) // 3: len(values) // 2])
        rest = middle[len(middle) // 2] if middle else 0
        limit = max(0.05, rest + 0.05)
        dark = [i for i, v in enumerate(values) if v > limit]
        total += len(dark)
        note(f"{name}: {len(frames)} fotogramas a 15 fps; escenario {stage}; negro máximo {max(values):.1%}, "
             f"en reposo con {name} {rest:.1%}, umbral {limit:.1%}; fotogramas con negro: {len(dark)} {dark}")
        thumbs = [Image.open(p).convert("RGB").resize((90, 200)) for p in frames[::3]]
        sheet = Image.new("RGB", (90 * 12, 220 * ((len(thumbs) + 11) // 12)), "white")
        draw = ImageDraw.Draw(sheet)
        for i, thumb in enumerate(thumbs):
            x, y = (i % 12) * 90, (i // 12) * 220
            sheet.paste(thumb, (x, y))
            draw.text((x + 2, y + 202), f"f{i * 3:03d}", fill="black")
        sheet.save(HERE / f"cambio-{name.lower()}-hoja.png")
    note(f"Total de fotogramas con negro en las seis transiciones: {total}")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "cambio-avatar.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    d.shell(f"am force-stop {APP}")


if __name__ == "__main__":
    main()
