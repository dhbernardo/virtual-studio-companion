"""T122 (004): la analítica de los ajustes con y sin consentimiento (RF-013, P8).

Uso: python analitica.py <serial> <concedido|sin-consentimiento>

Con la variante de evidencia instalada (`debug.maki.consent=granted` concede el consentimiento al arrancar, porque hasta
la 005 no hay interfaz para hacerlo). Activa el modo de depuración de Analytics y los registros `FA` y `FA-SVC`,
borra los datos, arranca en frío y, en Ajustes > Avatar, cambia el avatar (Mateo), el encuadre (Torso), el fondo
(Arena), la vida en reposo (la apaga), el brillo (120 %) y el modo (Ahorro), y restablece. Vuelca logcat y cuenta
las líneas de Analytics relevantes (eventos registrados y propiedades de usuario). Deja el registro en
`logs/analitica-<modo>.txt`; al terminar quita el modo de depuración y la propiedad.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ENV, Device

HERE = Path(__file__).resolve().parent
RELEVANT = ("Logging event", "setting_changed", "appearance_reset", "avatar_id", "Setting user property",
            "Event recorded", "Upload")


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def tap_slider(d, label, fraction):
    d.scroll_to(label)
    d.swipe(540, 1900, 540, 1500, 400)
    time.sleep(1.5)
    node = d.find(label, exact=True)
    x1, y1, x2, y2 = (int(v) for v in node.get("bounds").replace("][", ",").strip("[]").split(","))
    d.tap(round(x1 + 28 + fraction * (x2 - x1 - 56)), (y1 + y2) // 2)
    time.sleep(2)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, mode = sys.argv[1], sys.argv[2]
    d = Device(serial)
    adb(serial, "shell", "setprop", "debug.firebase.analytics.app", APP)
    adb(serial, "shell", "setprop", "log.tag.FA", "VERBOSE")
    adb(serial, "shell", "setprop", "log.tag.FA-SVC", "VERBOSE")
    adb(serial, "shell", "setprop", "debug.maki.consent", "granted" if mode == "concedido" else "''")
    try:
        d.shell(f"am force-stop {APP}")
        d.shell(f"pm clear {APP}")
        adb(serial, "logcat", "-c")
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(3)
        d.tap_text("Ajustes")
        time.sleep(1.5)
        d.tap_text("Avatar", exact=True)
        time.sleep(3)
        d.tap_text("Mateo", exact=True)
        time.sleep(4)
        d.scroll_to("Torso")
        d.tap_text("Torso", exact=True)
        time.sleep(2)
        d.scroll_to("Negro")
        d.tap_text("Arena", exact=True)
        time.sleep(2)
        d.scroll_to("Vida en reposo de la cara")
        d.tap_text("Vida en reposo de la cara", exact=True)
        time.sleep(2)
        tap_slider(d, "Brillo", 0.7)
        d.scroll_to("Ahorro")
        d.tap_text("Ahorro", exact=True)
        time.sleep(2)
        for _ in range(3):
            d.scroll_to("Restablecer apariencia")
            time.sleep(1)
            d.tap_text("Restablecer apariencia", exact=True)
            if d.find("Restablecer", exact=True, timeout=4) is not None:
                break
        d.tap_text("Restablecer", exact=True)
        time.sleep(15)
        raw = adb(serial, "logcat", "-d")
    finally:
        adb(serial, "shell", "setprop", "debug.firebase.analytics.app", ".none.")
        adb(serial, "shell", "setprop", "debug.maki.consent", "''")
    lines = raw.splitlines()
    fa = [l for l in lines if (" FA" in l or "FA-SVC" in l) and any(k in l for k in RELEVANT)]
    events = [l for l in lines if "Logging event" in l]
    props = [l for l in lines if "Setting user property" in l]
    out = [f"Líneas de logcat: {len(lines)}", f"Líneas de Analytics relevantes: {len(fa)}",
           f"Eventos registrados: {len(events)}", f"Propiedades de usuario: {len(props)}", ""]
    out += fa
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / f"analitica-{mode}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:4]))
    print("debug.firebase.analytics.app =", adb(serial, "shell", "getprop", "debug.firebase.analytics.app").strip())


if __name__ == "__main__":
    main()
