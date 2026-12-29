"""T80 (004): la pausa con un cambio de avatar pendiente elegido en la pantalla, Atrás y el modo avión.

Uso: python pausa-pantalla.py <serial>

Con la variante de evidencia instalada (`variante-evidencia.patch`: marcas de `onPause`, `onResume`, las entregas y
`avatarChanged` en logcat). Borra los datos y arranca en frío; en Ajustes > Avatar:

- (a) elige Mateo y pulsa Inicio en el acto; mide el bloqueo entre «onPause start» y «onPause end» y cuenta `am_anr`.
- (b) vuelve, elige Rosa, pulsa Inicio, espera 5 s (más que el plazo de 2 s) y vuelve; lee el orden de `onResume` y
  `avatarChanged`, si alguna fila dice «Cambiando…», cuál marca «Actual» y `avatar_id` en DataStore.
- Atrás del sistema y el botón de la barra vuelven a Ajustes.
- Con el modo avión, arranca en frío, elige Valeria y el brillo al 120 % (capturas), y quita el modo avión.

Deja el registro en `logs/pausa-pantalla.txt`, el extracto de logcat en `logs/pausa-pantalla-logcat.txt` y las
capturas `t80-*.png`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ENV, Device

HERE = Path(__file__).resolve().parent
KEYS = ("MakiEvidence", "while trying to pause", "Motor IK listo")


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def open_avatar(d):
    d.tap_text("Ajustes")
    time.sleep(1.5)
    d.tap_text("Avatar", exact=True)
    time.sleep(3)


def stamp(line):
    return float(line.split()[0])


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
    open_avatar(d)
    adb(serial, "logcat", "-c")
    adb(serial, "logcat", "-b", "events", "-c")

    # (a) Elegir Mateo y pulsar Inicio en el acto
    mateo = d.center(d.find("Mateo", exact=True))
    d.shell(f"input tap {mateo[0]} {mateo[1]} && input keyevent KEYCODE_HOME")
    time.sleep(6)
    lines = [l for l in adb(serial, "logcat", "-d", "-v", "epoch").splitlines() if any(k in l for k in KEYS)]
    start = next(stamp(l) for l in lines if "onPause start" in l)
    end = next(stamp(l) for l in lines if "onPause end" in l)
    anr = adb(serial, "logcat", "-b", "events", "-d").count("am_anr")
    note(f"(a) bloqueo de onPause {round((end - start) * 1000)} ms; «while trying to pause» "
         f"{sum('while trying to pause' in l for l in lines)}; am_anr {anr}")
    note("    " + " | ".join(l.split("MakiEvidence: ")[-1] for l in lines if "MakiEvidence" in l and
                             ("SetAvatar" in l or "avatarChanged" in l or "onPause" in l or "onStop" in l)))

    # (b) Volver, elegir Rosa, Inicio, 5 s fuera y volver
    d.shell("input keyevent KEYCODE_APP_SWITCH")
    time.sleep(2)
    d.tap(540, 1200)
    d.find("Volver a Ajustes", timeout=10)
    time.sleep(2)
    adb(serial, "logcat", "-c")
    rosa = d.center(d.find("Rosa", exact=True))
    d.shell(f"input tap {rosa[0]} {rosa[1]} && input keyevent KEYCODE_HOME")
    time.sleep(5)
    d.shell("input keyevent KEYCODE_APP_SWITCH")
    time.sleep(2)
    d.tap(540, 1200)
    d.find("Volver a Ajustes", timeout=10)
    time.sleep(3)
    lines_b = [l for l in adb(serial, "logcat", "-d", "-v", "epoch").splitlines() if any(k in l for k in KEYS)]
    order = [l.split("MakiEvidence: ")[-1] for l in lines_b if "MakiEvidence" in l and any(
        k in l for k in ("SetAvatar", "avatarChanged", "onPause", "onStop", "onResume", "edit"))]
    texts = [n.get("text") or n.get("content-desc") or "" for n in d.nodes()]
    changing = [t for t in texts if "Cambiando" in t]
    rosa_row = d.find("Rosa", exact=True)
    d.screencap(str(HERE / "t80-b-vuelta.png"))
    note(f"(b) orden en logcat: {order}")
    note(f"    filas «Cambiando…»: {changing}; avatar_id guardado: "
         f"{'SignAvatarIK_Ch26' in d.prefs()}; textos con «Actual»: {[t for t in texts if 'Actual' in t]}")
    note(f"    Rosa en pantalla: {rosa_row is not None}")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "pausa-pantalla-logcat.txt").write_text("\n".join(lines + ["", "--- (b) ---"] + lines_b) + "\n",
                                                            encoding="utf-8")

    # Atrás del sistema y botón de la barra
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(2)
    back_system = d.find("Avatar", exact=True, timeout=3) is not None and d.find("Volver a Ajustes", timeout=1) is None
    d.tap_text("Avatar", exact=True)
    time.sleep(3)
    d.tap_text("Volver a Ajustes")
    time.sleep(2)
    back_bar = d.find("Volver a Ajustes", timeout=1) is None and d.find("Avatar", exact=True, timeout=3) is not None
    d.screencap(str(HERE / "t80-ajustes.png"))
    note(f"Atrás del sistema vuelve a Ajustes: {back_system}; el botón de la barra: {back_bar}")

    # Modo avión
    previous = d.shell("settings get global airplane_mode_on")
    d.shell("cmd connectivity airplane-mode enable")
    try:
        time.sleep(2)
        d.cold_start()
        ready = d.find("Avatar listo", timeout=30) is not None
        time.sleep(2)
        open_avatar(d)
        d.tap_text("Valeria", exact=True)
        time.sleep(4)
        d.screencap(str(HERE / "t80-avion-valeria.png"))
        d.scroll_to("Brillo")
        d.swipe(540, 1900, 540, 1500, 400)
        time.sleep(1.5)
        node = d.find("Brillo", exact=True)
        x1, y1, x2, y2 = (int(v) for v in node.get("bounds").replace("][", ",").strip("[]").split(","))
        left, right = x1 + 28, x2 - 28
        d.tap(round(left + 0.7 * (right - left)), (y1 + y2) // 2)
        time.sleep(3)
        label = [t for t in (n.get("text") or "" for n in d.nodes()) if t.endswith("%")]
        d.screencap(str(HERE / "t80-avion-brillo.png"))
        note(f"Modo avión ({d.shell('settings get global airplane_mode_on')}): motor listo {ready}; Valeria guardada "
             f"{'SignAvatarIK_Ch07' in d.prefs()}; porcentajes en pantalla {label}")
    finally:
        if previous != "1":
            d.shell("cmd connectivity airplane-mode disable")
        note(f"modo avión restaurado: {d.shell('settings get global airplane_mode_on')}")
    (HERE / "logs" / "pausa-pantalla.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
