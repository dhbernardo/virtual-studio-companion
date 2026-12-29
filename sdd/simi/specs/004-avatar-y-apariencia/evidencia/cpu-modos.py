"""T78 (004): el protocolo de CPU con el modo elegido en la pantalla Avatar.

Uso: python cpu-modos.py <serial> <sufijo> <tandas> <modo>...

Por cada modo («Normal», «Ahorro»): abre Ajustes > Avatar, lo elige, vuelve al traductor y ejecuta
`cpu-reposo.py <serial> com.makisimi.app.dev <modo>-<sufijo> <tandas> 120 --no-start`.
"""

import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from dispositivo import Device

HERE = Path(__file__).resolve().parent


def chosen(d, mode):
    """Si el chip del modo está marcado: el nodo marcable es el padre del texto."""
    raw = d.shell("uiautomator dump /sdcard/ui.xml >/dev/null && cat /sdcard/ui.xml")
    root = ET.fromstring(raw[raw.find("<?xml"):])
    for parent in root.iter("node"):
        for child in parent:
            if child.get("text") == mode:
                return parent.get("checked") == "true"
    return False


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, suffix, batches, modes = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    d = Device(serial)
    for mode in modes:
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(2)
        d.tap_text("Ajustes")
        time.sleep(1.5)
        d.tap_text("Avatar", exact=True)
        time.sleep(3)
        d.scroll_to(mode)
        for _ in range(3):
            if chosen(d, mode):
                break
            d.tap_text(mode, exact=True)
            time.sleep(2)
        print(f"{mode} marcado en la pantalla: {chosen(d, mode)}", flush=True)
        d.tap_text("Traductor")
        time.sleep(3)
        label = f"{mode.lower()}-{suffix}"
        print(f"{mode} elegido en la pantalla; midiendo {label}", flush=True)
        subprocess.run([sys.executable, str(HERE / "cpu-reposo.py"), serial, "com.makisimi.app.dev", label, batches,
                        "120", "--no-start"], check=True)


if __name__ == "__main__":
    main()
