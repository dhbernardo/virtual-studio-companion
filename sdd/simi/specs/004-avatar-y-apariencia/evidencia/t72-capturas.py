"""T72: capturas de la pantalla Avatar con mockDevDebug en claro y en oscuro, y de la superficie simulada con el brillo
al 50 y al 150 %. Uso: python t72-capturas.py <serial> (con la app ya instalada). Deja el brillo en 100 y el tema en claro.
"""

import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dispositivo import APP, Device  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def bounds(node):
    return list(map(int, re.findall(r"\d+", node.get("bounds"))))


def tap_until(dev, x, y, expected, attempts=4):
    """Toca (x, y) hasta que aparece [expected]: en el emulador, el primer toque tras abrir la app a veces se pierde."""
    for _ in range(attempts):
        dev.tap(x, y)
        if dev.find(expected, timeout=8) is not None:
            return
    raise RuntimeError(f"No aparece «{expected}»")


def open_avatar(dev):
    dev.shell(f"am force-stop {APP}")
    dev.shell(f"am start -W -n {APP}/com.makisimi.app.MainActivity")
    if dev.find("Traductor", exact=True, timeout=30) is None:
        raise RuntimeError("La app no llega al traductor")
    time.sleep(3)
    # Coordenadas de una pantalla de 1080 × 2400 (maki_x86_64_api36): el engranaje de la píldora y la fila «Avatar»
    tap_until(dev, 775, 2158, "Apariencia, brillo")
    tap_until(dev, 500, 450, "Volver a Ajustes")
    time.sleep(3)


def slider(dev):
    """El SeekBar «Brillo» de la lista desplazable, ya por encima de la píldora (que empieza en y = 2075); el escenario
    queda fijo arriba y se ve en la misma captura."""
    for _ in range(8):
        nodes = dev.nodes()
        seek = [bounds(n) for n in nodes if (n.get("class") or "").endswith("SeekBar")]
        named = [bounds(n) for n in nodes if n.get("content-desc") == "Brillo"]
        hit = [b for b in named if b in seek and b[3] < 2000]
        if hit:
            return hit[0]
        dev.swipe(540, 1900, 540, 1500, 400)
        time.sleep(2)
    raise RuntimeError("No encuentro el deslizador del brillo")


def drag_to(dev, side):
    """Arrastra el brillo hasta su extremo; en el emulador el arrastre a veces se queda corto, así que lo repite."""
    target = "brillo 50 %" if side == "left" else "brillo 150 %"
    for _ in range(4):
        x1, y1, x2, y2 = slider(dev)
        y = (y1 + y2) // 2
        end = max(x1 - 20, 0) if side == "left" else min(x2 + 20, 1079)
        dev.swipe((x1 + x2) // 2, y, end, y, 1500)
        time.sleep(3)
        if target in (dev.find("Avatar simulado").get("content-desc") or ""):
            return
    raise RuntimeError(f"El brillo no llega a {target}")


def main():
    dev = Device(sys.argv[1])
    dev.shell("cmd uimode night no")
    open_avatar(dev)
    dev.screencap(os.path.join(OUT, "t72-avatar-claro.png"))
    dev.shell("cmd uimode night yes")
    time.sleep(4)
    dev.screencap(os.path.join(OUT, "t72-avatar-oscuro.png"))
    dev.shell("cmd uimode night no")
    time.sleep(4)
    open_avatar(dev)
    drag_to(dev, "left")
    dev.screencap(os.path.join(OUT, "t72-brillo-50.png"))
    print(dev.find("Avatar simulado").get("content-desc"))
    drag_to(dev, "right")
    dev.screencap(os.path.join(OUT, "t72-brillo-150.png"))
    print(dev.find("Avatar simulado").get("content-desc"))
    # Deja el brillo como estaba: 100 %, en el centro del deslizador
    x1, y1, x2, y2 = slider(dev)
    dev.tap((x1 + x2) // 2, (y1 + y2) // 2)
    time.sleep(3)
    print(dev.find("Avatar simulado").get("content-desc"))


if __name__ == "__main__":
    main()
