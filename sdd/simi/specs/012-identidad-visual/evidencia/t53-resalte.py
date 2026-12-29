#!/usr/bin/env python3
"""T53 (012): cuánto tarda el resalte de la píldora desde el toque, en los fotogramas a 60 fps de t53-transiciones.py.

Uso: t53-resalte.py <carpeta-de-t53-transiciones> [claro|oscuro]

Para cada transición (`work-*/60/f*.png`, a 540 × 1200):
- el toque es el primer fotograma en que el interior de la píldora, que es opaca, cambia de verdad respecto al primero
  (la onda de la pulsación y el nombre del ítem nuevo); el ruido del vídeo no pasa del umbral;
- los bordes del resalte son la tirada más larga del turquesa activo en una fila que lo cruza;
- el deslizamiento empieza cuando los dos bordes se han movido más de 12 px (al cambiar el ítem activo de ancho, la
  píldora se recentra y los bordes se mueven hasta 7 px sin que el resalte se deslice);
- llega cuando los dos bordes están a 1 px de los del último fotograma.
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(sys.argv[1])
THEME = sys.argv[2] if len(sys.argv) > 2 else "claro"
ACTIVE = {"claro": (10, 118, 108), "oscuro": (127, 216, 204)}[THEME]
PILL = (118, 1050, 418, 1110)  # el interior de la píldora en el moto g84, a media resolución
ROW = 1067
FPS = 60


def edges(image):
    px = image.load()
    best, run, start = (0, 0, 0), 0, 0
    for x in range(PILL[0], PILL[2]):
        if all(abs(px[x, ROW][i] - ACTIVE[i]) <= 20 for i in range(3)):
            if run == 0:
                start = x
            run += 1
            if run > best[0]:
                best = (run, start, x)
        else:
            run = 0
    return best[1], best[2]


def changed(a, b):
    """Píxeles del interior de la píldora que cambian más de 60 niveles en algún canal."""
    pa, pb = a.crop(PILL).load(), b.crop(PILL).load()
    w, h = PILL[2] - PILL[0], PILL[3] - PILL[1]
    return sum(1 for y in range(0, h, 2) for x in range(0, w, 2)
               if max(abs(pa[x, y][i] - pb[x, y][i]) for i in range(3)) > 60)


def ms(frames):
    return round(frames * 1000 / FPS)


for work in sorted(ROOT.glob("work-*")):
    images = [Image.open(f).convert("RGB") for f in sorted((work / "60").glob("f*.png"))]
    e = [edges(im) for im in images]
    tap = next(i for i in range(1, len(images)) if changed(images[0], images[i]) > 40)
    first, final = e[0], e[-1]
    move = next(i for i in range(tap, len(e)) if abs(e[i][0] - first[0]) > 12 and abs(e[i][1] - first[1]) > 12)
    end = next(i for i in range(move, len(e)) if abs(e[i][0] - final[0]) <= 1 and abs(e[i][1] - final[1]) <= 1)
    print(f"{work.name[5:]:22s} toque f{tap:<4d} empieza a deslizarse +{ms(move - tap):4d} ms  llega +{ms(end - tap):4d} ms")
