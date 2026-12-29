"""T120 (004): el orden del arranque con la apariencia guardada y la vuelta tras salir con Atrás (plan §8).

Uso: python orden-arranque.py <serial>

Con la variante de evidencia instalada (`variante-evidencia.patch`, que escribe en logcat cada orden que entrega
`UnitySignAvatarGateway`). Borra los datos y elige en Ajustes > Avatar Mateo, Torso, Arena, la vida en reposo al
40 %, el brillo al 120 % y Ahorro; arranca en frío, extrae las órdenes entregadas y captura a Mateo sobre Arena; sale
con Atrás desde el traductor y vuelve con `am start`, con `pidof` antes y después. Deja `logs/orden-arranque.txt` y las
capturas `t120-*.png`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ENV, Device

HERE = Path(__file__).resolve().parent
WATCHED = ("SetAvatar", "SetFraming", "SetIdleMotion", "SetBrightness", "SetFrameRates")


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def slider(d, label, value):
    d.scroll_to(label)
    d.swipe(540, 1900, 540, 1500, 400)
    time.sleep(1.5)
    node = d.find(label, exact=True)
    x1, y1, x2, y2 = (int(v) for v in node.get("bounds").replace("][", ",").strip("[]").split(","))
    low, high = (0, 100) if label == "Intensidad" else (50, 150)
    d.tap(round(x1 + 28 + (value - low) / (high - low) * (x2 - x1 - 56)), (y1 + y2) // 2)
    time.sleep(2)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    d = Device(serial)
    log = []

    def note(text):
        print(text, flush=True)
        log.append(text)

    d.shell(f"am force-stop {APP}")
    d.shell(f"pm clear {APP}")
    d.cold_start()
    d.find("Avatar listo", timeout=30)
    time.sleep(2)
    d.tap_text("Ajustes")
    time.sleep(1.5)
    d.tap_text("Avatar", exact=True)
    time.sleep(3)
    d.tap_text("Mateo", exact=True)
    time.sleep(4)
    d.scroll_to("Torso")
    time.sleep(1)
    d.tap_text("Torso", exact=True)
    time.sleep(2)
    d.scroll_to("Negro")
    time.sleep(1)
    d.tap_text("Arena", exact=True)
    time.sleep(2)
    slider(d, "Intensidad", 40)
    slider(d, "Brillo", 120)
    d.scroll_to("Ahorro")
    time.sleep(1)
    d.tap_text("Ahorro", exact=True)
    time.sleep(2)
    percents = [t for t in (n.get("text") or "" for n in d.nodes()) if t.endswith("%")]
    note(f"Elegidos en la pantalla; porcentajes visibles: {percents}")
    note(f"DataStore: {d.prefs()!r}")

    adb(serial, "logcat", "-c")
    d.cold_start()
    d.find("Avatar listo", timeout=30)
    time.sleep(5)
    lines = [l for l in adb(serial, "logcat", "-d", "-s", "MakiEvidence").splitlines() if "deliver" in l]
    watched = [l.split("deliver ", 1)[1] for l in lines if any(f"deliver {w}" in l for w in WATCHED)]
    note("Órdenes entregadas en el arranque en frío:")
    for l in lines:
        note("  " + l)
    names = [w.split()[0] for w in watched]
    note(f"Vigiladas, en orden: {names}; una vez cada una y en el orden esperado: {names == list(WATCHED)}")
    d.screencap(str(HERE / "t120-mateo-arena.png"))

    before = d.shell(f"pidof {APP}")
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(4)
    gone = d.shell(f"pidof {APP}")
    d.shell(f"am start -W -n {APP}/com.makisimi.app.MainActivity")
    d.find("Avatar listo", timeout=30)
    time.sleep(4)
    after = d.shell(f"pidof {APP}")
    d.screencap(str(HERE / "t120-vuelta.png"))
    note(f"Atrás: pidof antes {before}, tras salir «{gone}», al volver {after}; distinto: {before != after}")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "orden-arranque.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
