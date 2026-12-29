"""T108 y T110 (005): recorre Ajustes, la política, «Acerca de», «Licencias», Apache 2.0 y Nunito (OFL), y vuelve con Atrás.

Uso: python recorrido.py <serial> <prefijo> [--tema Claro|Oscuro|Sistema] [--sin-arranque]

Arranca en frío (salvo `--sin-arranque`), entra en Ajustes, elige el tema si se pide, y guarda una captura de cada
pantalla en `<prefijo>-<pantalla>.png`, junto a este archivo. Tras cada paso comprueba con `pidof` que el proceso sigue
siendo el mismo (no se cerró) y, al final, que tres Atrás desde «Licencias» dejan otra vez Ajustes. Escribe en la salida
estándar el pid, los pasos y el resultado.
"""

import argparse
import sys
import time
from pathlib import Path

from dispositivo import APP, Device

HERE = Path(__file__).resolve().parent


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("serial")
    p.add_argument("prefijo")
    p.add_argument("--tema")
    p.add_argument("--sin-arranque", action="store_true")
    a = p.parse_args()
    d = Device(a.serial)

    if not a.sin_arranque:
        d.cold_start()
        if d.find("Ajustes", exact=True, timeout=40) is None:
            raise SystemExit("La app no llegó a la pantalla principal")
        time.sleep(4)
    pid = d.shell(f"pidof {APP}")
    print("pid", pid)

    def shot(name):
        time.sleep(1.5)
        path = HERE / f"{a.prefijo}-{name}.png"
        d.screencap(path)
        now = d.shell(f"pidof {APP}")
        print(f"{name}: {path.name} pid={now}", "OK" if now == pid else "PROCESO DISTINTO")
        if now != pid:
            raise SystemExit("la app se cerró")

    def back():
        d.shell("input keyevent KEYCODE_BACK")
        time.sleep(1.2)

    d.tap_text("Ajustes", exact=True)
    d.find("APARIENCIA", exact=True)
    if a.tema:
        d.tap_text(a.tema, exact=True)
        time.sleep(1.5)
    shot("ajustes")
    d.swipe(540, 1700, 540, 700, 400)
    shot("ajustes-abajo")
    d.swipe(540, 700, 540, 1900, 400)
    time.sleep(1)

    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    shot("politica")
    back()

    d.scroll_to("Acerca de")
    nodes = [n for n in d.nodes() if (n.get("text") or n.get("content-desc") or "") == "Acerca de"]
    d.tap(*d.center(nodes[-1]))
    d.find("CONTACTO Y LEGAL", exact=True)
    shot("acerca")

    d.tap_text("Licencias", exact=True)
    d.find("Maki Simi usa estos componentes de terceros.", exact=True)
    shot("licencias")
    d.tap_text("Kotlin", exact=True)
    d.find("Apache License", timeout=10)
    shot("apache")
    back()
    d.tap_text("Nunito", exact=True)
    d.find("SIL Open Font License", timeout=10)
    shot("ofl")
    back()
    back()
    back()
    ok = d.find("APARIENCIA", exact=True, timeout=5) is not None
    shot("vuelta")
    print("vuelve a Ajustes:", "sí" if ok else "NO")


if __name__ == "__main__":
    main()
