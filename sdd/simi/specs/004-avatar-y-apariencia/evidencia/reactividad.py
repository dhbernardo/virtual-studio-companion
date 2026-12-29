"""T115 y T116 (004): reactividad del encuadre, el fondo y el brillo en la pantalla Avatar (RNF-001, A-17).

Uso: python reactividad.py <serial> <etiqueta> [intentos] [--solo=encuadre|fondo|brillo]

Con `unityDevDebug` instalado y la app en Ajustes > Avatar, con el modo que se quiera medir ya elegido (adaptado de
`t53-transiciones.py` y `t53-resalte.py` de la 012). Activa «Mostrar toques» (restaurado al terminar) y, por ajuste
y por intento, graba con `screenrecord` a 540 × 1200, toca el control (un chip de encuadre, una muestra de fondo o la
pista del brillo un paso más allá del valor, alternando ida y vuelta), saca los fotogramas a 60 por segundo con ffmpeg
(`fps=60`, paso fijo de 16,7 ms) y mide desde el fotograma en que aparece el círculo del toque hasta el primero en que
cambia el rectángulo del escenario. `input tap` baja y suelta en el mismo instante, así que la aparición del círculo
es la suelta (cuando actúan los chips, las muestras y el toque en la pista); contar desde ahí da una cota superior.
Un fotograma «cambia» si más del umbral de los píxeles del escenario difiere en más de 24 niveles de un fotograma de
antes del toque; el umbral (el 2 % o el triple del ruido en reposo, el mayor) queda por encima del movimiento en
reposo del avatar, que se mide en cada grabación. Si el escenario cambia en el mismo fotograma que aparece el círculo
o antes (el círculo de «Mostrar toques» se dibuja con algo de retraso), cuenta 0 ms. Un intento sin círculo o sin
cambio se repite.
Deja el registro en `logs/reactividad-<etiqueta>.txt`.
"""

import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image, ImageStat

from dispositivo import ENV, Device

HERE = Path(__file__).resolve().parent
FFMPEG = (r"C:\Users\david\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
          r"\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe")
SCALE = 0.5
STEP = 4
LEVELS = 24


def bounds(node):
    return tuple(int(v) for v in node.get("bounds").replace("][", ",").strip("[]").split(","))


def pixels(path, rect):
    box = tuple(int(v * SCALE) for v in rect)
    with Image.open(path) as image:
        crop = image.convert("RGB").crop(box)
        w, h = crop.size
        px = crop.load()
        return [px[x, y] for y in range(0, h, STEP) for x in range(0, w, STEP)]


def changed(a, b):
    return sum(1 for p, q in zip(a, b) if max(abs(p[i] - q[i]) for i in range(3)) > LEVELS) / len(a)


def record(d, tap, work):
    rec = subprocess.Popen(["adb", "-s", d.serial, "shell", "screenrecord", "--size", "540x1200", "--time-limit", "3",
                            "--bit-rate", "12000000", "/sdcard/reac.mp4"], env=ENV,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.3)
    d.tap(*tap)
    rec.wait(timeout=30)
    time.sleep(0.5)
    video = work / "reac.mp4"
    subprocess.run(["adb", "-s", d.serial, "pull", "/sdcard/reac.mp4", str(video)], env=ENV, capture_output=True)
    for old in work.glob("f*.png"):
        old.unlink()
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(video), "-vf", "fps=60", str(work / "f%04d.png")],
                   capture_output=True)
    return sorted(work.glob("f*.png"))


def mean_luma(path, rect):
    box = tuple(int(v * SCALE) for v in rect)
    with Image.open(path) as image:
        return ImageStat.Stat(image.convert("L").crop(box)).mean[0]


def measure_brightness(frames, stage, tap):
    """Como `measure`, pero el cambio del escenario es un salto de su luminancia media: un paso de brillo cambia el
    avatar en unos 5 niveles, por debajo del umbral por píxel, y el movimiento en reposo apenas mueve la media."""
    touch = (tap[0] - 40, tap[1] - 40, tap[0] + 40, tap[1] + 40)
    first = pixels(frames[10], touch)
    t0 = next((i for i in range(11, len(frames)) if changed(pixels(frames[i], touch), first) > 0.08), None)
    base = mean_luma(frames[10], stage)
    noise = max(abs(mean_luma(frames[i], stage) - base) for i in range(11, 50))
    threshold = max(0.5, noise * 3)
    t1 = next((i for i in range(11, len(frames)) if abs(mean_luma(frames[i], stage) - base) > threshold), None)
    return t0, t1, threshold


def measure(frames, stage, tap):
    """Fotograma del círculo del toque (t0), fotograma del primer cambio del escenario (t1) y el umbral usado. La
    base es un fotograma de antes del toque (el 10.º; el toque llega hacia el 75.º) y el umbral sale del ruido del
    escenario entre el 10.º y el 50.º, todos contra la base."""
    touch = (tap[0] - 40, tap[1] - 40, tap[0] + 40, tap[1] + 40)
    first = pixels(frames[10], touch)
    t0 = next((i for i in range(11, len(frames)) if changed(pixels(frames[i], touch), first) > 0.08), None)
    base = pixels(frames[10], stage)
    noise = max(changed(pixels(frames[i], stage), base) for i in range(11, 50))
    threshold = max(0.02, noise * 3)
    t1 = next((i for i in range(11, len(frames)) if changed(pixels(frames[i], stage), base) > threshold), None)
    return t0, t1, threshold


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, label = sys.argv[1], sys.argv[2]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    attempts = int(args[2]) if len(args) > 2 else 10
    d = Device(serial)
    work = Path(tempfile.mkdtemp(prefix="maki-reac-"))
    previous = d.shell("settings get system show_touches")
    log = []

    def note(text):
        print(text, flush=True)
        log.append(text)

    only = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--solo=")]
    results = {}
    try:
        d.shell("settings put system show_touches 1")
        stage = bounds(d.find("Avatar listo"))
        for name in only or ("encuadre", "fondo", "brillo"):
            if name == "encuadre":
                d.scroll_to("Torso")
                taps = [d.center(d.find("Torso", exact=True)), d.center(d.find("Cuerpo", exact=True))]
            elif name == "fondo":
                d.scroll_to("Negro")
                taps = [d.center(d.find("Arena", exact=True)), d.center(d.find("Crema", exact=True))]
            else:
                d.scroll_to("Brillo")
                # Que la pista quede por encima de la píldora de navegación
                d.swipe(540, 1900, 540, 1500, 400)
                time.sleep(1.5)
                x1, y1, x2, y2 = bounds(d.find("Brillo", exact=True))
                left, right, y = x1 + 28, x2 - 28, (y1 + y2) // 2
                taps = [(round(left + (v - 50) / 100 * (right - left)), y) for v in (110, 100)]
            # Se parte del segundo valor, así el primer intento cambia al primero
            d.tap(*taps[1])
            time.sleep(1.5)
            values = []
            for n in range(attempts):
                tap = taps[n % 2]
                for _ in range(3):
                    frames = record(d, tap, work)
                    t0, t1, threshold = (measure_brightness if name == "brillo" else measure)(frames, stage, tap)
                    if t0 is not None and t1 is not None:
                        break
                    # Un intento sin círculo o sin cambio (el toque no llegó) se repite desde el valor contrario
                    d.tap(*taps[(n + 1) % 2])
                    time.sleep(1.5)
                ms = None if t0 is None or t1 is None else round(max(0, t1 - t0) * 1000 / 60)
                values.append(ms)
                note(f"{name} #{n + 1}: toque en {tap}, círculo en f{t0}, escenario cambia en f{t1} "
                     f"(umbral {threshold if threshold is None else round(threshold, 3)}): {ms} ms")
                time.sleep(1)
            results[name] = values
        for name, values in results.items():
            ok = [v for v in values if v is not None]
            note(f"{name}: {values}; máximo {max(ok) if ok else None} ms ({len(ok)} de {len(values)} medidos)")
    finally:
        d.shell(f"settings put system show_touches {previous if previous in ('0', '1') else 0}")
        note(f"show_touches restaurado: {d.shell('settings get system show_touches')}")
        shutil.rmtree(work, ignore_errors=True)
        (HERE / "logs").mkdir(exist_ok=True)
        (HERE / "logs" / f"reactividad-{label}.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
