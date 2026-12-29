"""T113 y T114 (004): «Fondo de la app» y los seis colores en el traductor, en la cabecera del catálogo expandida y
compacta y en el indicador de carga del traductor durante un arranque en frío (adaptado de
`specs/012-identidad-visual/evidencia/t51-capturas.py` y `t52-catalogo.py`).

Uso: python capturas-colores.py <serial> <carpeta> <claro|oscuro> [--solo-carga]

Con `unityDevDebug` instalado. Pone el sistema en claro u oscuro (`cmd uimode night`, restaurado al terminar), borra los
datos (tema «Sistema») y, por cada fondo elegido en Ajustes > Avatar, deja `t113-<tema>-<fondo>-<vista>.png` con las
vistas `traductor`, `catalogo-expandida`, `catalogo-compacta` y `carga` (28 capturas).
"""

import os
import sys
import time

from PIL import Image

from dispositivo import APP, ACTIVITY, Device

BACKGROUNDS = ["Fondo de la app", "Arena", "Crema", "Lavanda", "Verde agua", "Pizarra", "Negro"]


def slug(name):
    return {"Fondo de la app": "app", "Verde agua": "verde-agua"}.get(name, name.lower())


def choose(d, name):
    d.tap_text("Ajustes")
    time.sleep(1.5)
    d.tap_text("Avatar", exact=True)
    time.sleep(3)
    d.scroll_to("Negro")
    d.tap_text(name, exact=True)
    time.sleep(2)


def catalog(d, shot):
    d.tap_text("Catálogo")
    d.find("Alfabeto", timeout=10)
    time.sleep(1)
    for _ in range(8):
        tile = d.find("Familia", timeout=2)
        if tile is not None and d.center(tile)[1] < 2050:
            break
        d.swipe(540, 1900, 540, 1300, 500)
        time.sleep(1)
    d.tap(*d.center(tile))
    d.find("Reproducir todo", timeout=10)
    time.sleep(1.5)
    if d.find("Mostrar avatar", timeout=2) is not None:
        d.tap_text("Mostrar avatar")
    d.find("Ocultar avatar", timeout=5)
    time.sleep(3)
    shot("catalogo-expandida")
    d.tap_text("Ocultar avatar")
    d.find("Mostrar avatar", timeout=5)
    time.sleep(2)
    shot("catalogo-compacta")
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(1)


def hair(image):
    """Píxeles del pelo turquesa de Lucía en el escenario: si hay, el avatar ya se ve."""
    region = image.crop((300, 500, 780, 1100)).convert("RGB").resize((120, 150))
    return sum(1 for r, g, b in region.getdata() if r < 130 and g > 160 and b > 160)


def splash(image):
    small = image.convert("RGB").resize((54, 120))
    return sum(1 for r, g, b in small.getdata() if r < 40 and 100 < g < 140 and 95 < b < 130) / (54 * 120)


def loading(d, path):
    """Arranque en frío con una ráfaga de capturas: se queda la última sin splash ni avatar, la del indicador de
    carga («Preparando el avatar…»). Hasta tres intentos."""
    for _ in range(3):
        d.shell(f"am force-stop {APP}")
        time.sleep(1)
        d.shell(f"am start -n {ACTIVITY}")
        frames = []
        for i in range(12):
            frame = f"{path}.{i}.png"
            d.screencap(frame)
            with Image.open(frame) as image:
                frames.append((frame, splash(image), hair(image)))
            if frames[-1][2] > 40:
                break
        chosen = None
        for frame, splashy, hairy in frames:
            if hairy > 40:
                break
            if splashy < 0.2:
                chosen = frame
        for frame, _, _ in frames:
            if frame != chosen:
                os.remove(frame)
        if chosen:
            os.replace(chosen, path)
            return True
    return False


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, out, theme = [a for a in sys.argv[1:] if not a.startswith("--")]
    d = Device(serial)
    previous = d.shell("cmd uimode night")
    try:
        d.shell("cmd uimode night " + ("yes" if theme == "oscuro" else "no"))
        d.shell(f"pm clear {APP}")
        d.cold_start()
        d.find("Avatar listo", timeout=30)
        time.sleep(2)
        for name in BACKGROUNDS:
            def shot(view, name=name):
                d.screencap(os.path.join(out, f"t113-{theme}-{slug(name)}-{view}.png"))
            choose(d, name)
            if "--solo-carga" not in sys.argv:
                d.tap_text("Traductor")
                time.sleep(3)
                shot("traductor")
                catalog(d, shot)
            ok = loading(d, os.path.join(out, f"t113-{theme}-{slug(name)}-carga.png"))
            print(name, "carga capturada" if ok else "carga NO capturada", flush=True)
            d.find("Avatar listo", timeout=30)
            time.sleep(2)
    finally:
        d.shell("cmd uimode night " + ("yes" if "yes" in previous else "no"))
        print("modo noche restaurado:", d.shell("cmd uimode night"))


if __name__ == "__main__":
    main()
