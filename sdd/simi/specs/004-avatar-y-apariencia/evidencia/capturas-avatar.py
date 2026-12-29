"""T76 (004): los cuatro avatares, el brillo, el encuadre «Cara» en el traductor y la pantalla Avatar en claro y oscuro.

Uso: python capturas-avatar.py <serial>

Con `unityDevDebug` instalado en el moto g84 y los datos borrados al empezar. Elige cada avatar en Ajustes > Avatar,
el brillo al 50, 150 y 100 % con un toque en la pista, «Cara» en el encuadre (y vuelve al traductor para ver su
botón), y saca la pantalla Avatar en claro y, con `cmd uimode night yes`, en oscuro (restaurado al terminar). Deja las
capturas `t76-*.png` en esta carpeta.
"""

import sys
import time
from pathlib import Path

from dispositivo import APP, Device

HERE = Path(__file__).resolve().parent


def brightness_track(d):
    d.scroll_to("Brillo")
    node = d.find("Brillo", exact=True)
    x1, y1, x2, y2 = map(int, node.get("bounds").replace("][", ",").strip("[]").split(","))
    return x1, x2, (y1 + y2) // 2


def set_brightness(d, value):
    x1, x2, y = brightness_track(d)
    # La pista del Slider de Material deja medio pulgar a cada lado (unos 10 dp, 28 px a 420 ppp)
    left, right = x1 + 28, x2 - 28
    d.tap(round(left + (value - 50) / 100 * (right - left)), y)
    time.sleep(2.5)


def open_avatar(d):
    d.tap_text("Ajustes")
    time.sleep(1.5)
    d.tap_text("Avatar", exact=True)
    time.sleep(4)


def scroll_top(d):
    for _ in range(4):
        d.swipe(540, 1300, 540, 2000, 300)
    time.sleep(1)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    d = Device(sys.argv[1])
    night = d.shell("cmd uimode night")
    try:
        d.shell("cmd uimode night no")
        d.shell(f"pm clear {APP}")
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(3)
        open_avatar(d)
        d.screencap(str(HERE / "t76-avatar-claro.png"))
        for name in ("Mateo", "Rosa", "Valeria", "Lucía"):
            d.tap_text(name, exact=True)
            time.sleep(4)
            d.screencap(str(HERE / f"t76-elegido-{name.lower().replace('í', 'i')}.png"))
        for value in (50, 150, 100):
            set_brightness(d, value)
            d.screencap(str(HERE / f"t76-brillo-{value}.png"))
        scroll_top(d)
        d.scroll_to("Cara")
        d.tap_text("Cara", exact=True)
        time.sleep(3)
        d.tap_text("Traductor")
        time.sleep(4)
        d.screencap(str(HERE / "t76-traductor-cara.png"))
        print("encuadre en el traductor:", [n.get("content-desc") for n in d.nodes() if "ncuadre" in (n.get("content-desc") or "")])
        d.shell("cmd uimode night yes")
        time.sleep(3)
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(3)
        open_avatar(d)
        d.screencap(str(HERE / "t76-avatar-oscuro.png"))
    finally:
        d.shell("cmd uimode night " + ("yes" if "yes" in night else "no"))
        print("modo noche restaurado:", d.shell("cmd uimode night"))


if __name__ == "__main__":
    main()
