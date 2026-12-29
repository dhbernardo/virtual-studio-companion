"""T96 (004): tono de las manos de los cuatro avatares frente a los seis colores de escena (A-10, plan §5).

Uso: python specs/004-avatar-y-apariencia/evidencia/manos.py

Lee las capturas `manos-<avatar>.png` de esta carpeta (moto g84, traductor, en reposo, torso, brillo 100 %), toma
la media de 3×3 píxeles en cada punto de PUNTOS (al menos cinco por mano, en las dos manos, con zonas iluminadas y
en sombra), da su color y su luminancia relativa con la fórmula de `MakiThemeContrastTest` (WCAG 2.1 en sRGB),
la mínima y la máxima por avatar y, con las dos, cuántos de los seis colores de escena dan 3 a 1 o más frente a su
`tint` en claro y en oscuro (`MakiPalette.kt`). Sale con 1 si algún avatar queda con menos de dos en algún tema.
"""

import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent

# (x, y) en píxeles de la captura de 1080×2400; «i» es la mano izquierda de la imagen y «d» la derecha
PUNTOS = {
    "lucia": {"i": [(485, 1464), (507, 1481), (474, 1447), (500, 1470), (496, 1492)],
              "d": [(619, 1464), (608, 1492), (636, 1481), (597, 1520), (625, 1509)]},
    "valeria": {"i": [(456, 1498), (484, 1521), (467, 1543), (501, 1549), (495, 1530)],
                "d": [(624, 1521), (607, 1543), (641, 1554), (615, 1530), (652, 1504)]},
    "rosa": {"i": [(465, 1512), (487, 1534), (454, 1495), (504, 1557), (476, 1568)],
             "d": [(633, 1523), (655, 1512), (616, 1546), (644, 1557), (666, 1540)]},
    "mateo": {"i": [(454, 1436), (476, 1470), (504, 1492), (465, 1503), (532, 1520)],
              "d": [(633, 1492), (655, 1470), (616, 1520), (644, 1537), (666, 1503)]},
}

NOMBRES = {
    "lucia": "Lucía (SignAvatarIK)",
    "valeria": "Valeria (SignAvatarIK_Ch07)",
    "rosa": "Rosa (SignAvatarIK_Ch26)",
    "mateo": "Mateo (SignAvatarIK_Ch31)",
}

# `tint` de los seis colores (MakiPalette.kt; en oscuro, Negro es `Black`)
TINTS = {
    "claro": {"Arena": 0xEFDDBB, "Crema": 0xFBF1D9, "Lavanda": 0xDCD3F5, "Aguamarina": 0xA9DED3,
              "Pizarra": 0x3E4B5E, "Negro": 0x141414},
    "oscuro": {"Arena": 0x5E4E33, "Crema": 0x5C5440, "Lavanda": 0x3F3666, "Aguamarina": 0x1E5A50,
               "Pizarra": 0x263040, "Negro": 0x000000},
}


def channel(c):
    v = c / 255
    return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def hex_lum(value):
    return luminance(((value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF))


def contrast(a, b):
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def sample(image, x, y):
    pixels = [image.getpixel((x + dx, y + dy))[:3] for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
    return tuple(round(sum(p[i] for p in pixels) / len(pixels)) for i in range(3))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    short = []
    print("| Avatar | Mano | Punto | Color | Luminancia |")
    print("|--------|------|-------|-------|------------|")
    ranges = {}
    for avatar, hands in PUNTOS.items():
        image = Image.open(HERE / f"manos-{avatar}.png").convert("RGB")
        values = []
        for hand, points in hands.items():
            for x, y in points:
                rgb = sample(image, x, y)
                lum = luminance(rgb)
                values.append(lum)
                print(f"| {NOMBRES[avatar]} | {hand} | ({x}, {y}) | #{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X} | {lum:.3f} |")
        ranges[avatar] = (min(values), max(values))
    print()
    print("| Avatar | Mínima | Máxima | Claro (3 a 1) | Oscuro (3 a 1) |")
    print("|--------|--------|--------|---------------|----------------|")
    for avatar, (low, high) in ranges.items():
        cells = []
        for theme, tints in TINTS.items():
            fitting = [name for name, tint in tints.items()
                       if all(contrast(v, hex_lum(tint)) >= 3 for v in (low, high))]
            cells.append(f"{len(fitting)}: {', '.join(fitting) or '—'}")
            if len(fitting) < 2:
                short.append(f"{theme}: {NOMBRES[avatar]}")
        print(f"| {NOMBRES[avatar]} | {low:.3f} | {high:.3f} | {cells[0]} | {cells[1]} |")
    if short:
        print("\nCon menos de dos colores:", "; ".join(short))
        sys.exit(1)


if __name__ == "__main__":
    main()
