"""T118 (005): leer la política y una licencia en modo avión.

Uso: python avion.py <serial>

Activa el modo avión (`cmd connectivity airplane-mode enable`), arranca la app en frío, abre la política desde
«Acerca de» (título, «Versión del …» y el primer apartado) y el texto de Nunito desde «Licencias», con una captura de
cada una, y desactiva el modo avión. Apunta `settings get global airplane_mode_on` en cada paso.
"""

import sys
import time
from pathlib import Path

from dispositivo import Device
from externas import open_about

HERE = Path(__file__).resolve().parent


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    d = Device(sys.argv[1])
    print("antes:", d.shell("settings get global airplane_mode_on"))
    d.shell("cmd connectivity airplane-mode enable")
    time.sleep(3)
    print("activado:", d.shell("settings get global airplane_mode_on"))
    try:
        open_about(d)
        d.tap_text("Política de privacidad", exact=True)
        version = d.find("Versión del", timeout=10)
        texts = [n.get("text") or "" for n in d.nodes() if n.get("text")]
        print("política:", " | ".join(t[:70] for t in texts[:6]))
        print("«Versión del …» visible:", version is not None)
        time.sleep(1)
        d.screencap(HERE / "t118-politica-avion.png")
        d.shell("input keyevent KEYCODE_BACK")
        d.tap_text("Licencias", exact=True)
        d.tap_text("Nunito", exact=True)
        ofl = d.find("SIL Open Font License", timeout=10)
        print("Nunito (OFL) visible:", ofl is not None)
        time.sleep(1)
        d.screencap(HERE / "t118-nunito-avion.png")
    finally:
        d.shell("cmd connectivity airplane-mode disable")
        time.sleep(2)
        print("después:", d.shell("settings get global airplane_mode_on"))


if __name__ == "__main__":
    main()
