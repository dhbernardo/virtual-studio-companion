"""T79 y T119 (004): la restauración del proceso (`am kill` con la app en segundo plano) en el catálogo y en Avatar.

Uso: python restauracion.py <serial> catalogo <etiqueta> [veces]
     python restauracion.py <serial> avatar <etiqueta>

- catalogo: abre Familia con la cabecera expandida y, `veces` veces, pulsa Inicio, `am kill`, comprueba que `pidof`
  queda vacío, vuelve desde recientes y captura la cabecera (`t79-<etiqueta>-<n>.png`).
- avatar: abre Ajustes > Avatar, pulsa Inicio, `am kill`, vuelve desde recientes, elige «Cara» sin pasar por el
  traductor y captura (`t119-<etiqueta>.png`).

El registro queda en `logs/restauracion-<modo>-<etiqueta>.txt`.
"""

import sys
import time
from pathlib import Path

from dispositivo import APP, Device

HERE = Path(__file__).resolve().parent


def background_and_kill(d, note):
    pid = d.shell(f"pidof {APP}")
    d.shell("input keyevent KEYCODE_HOME")
    time.sleep(2)
    d.shell(f"am kill {APP}")
    time.sleep(1)
    after = d.shell(f"pidof {APP}")
    note(f"pidof antes {pid or '—'}, tras am kill «{after}»")
    return after == ""


def from_recents(d, note):
    d.shell("input keyevent KEYCODE_APP_SWITCH")
    time.sleep(2)
    d.tap(540, 1200)
    time.sleep(1)
    found = d.find("Avatar listo", timeout=30) is not None
    note(f"vuelta desde recientes: pid nuevo {d.shell(f'pidof {APP}')}, motor listo {found}")
    time.sleep(3)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, mode, label = sys.argv[1], sys.argv[2], sys.argv[3]
    times = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    d = Device(serial)
    log = []

    def note(text):
        print(text, flush=True)
        log.append(text)

    d.cold_start()
    d.find("Avatar listo", timeout=30)
    time.sleep(2)
    if mode == "catalogo":
        d.tap_text("Catálogo")
        d.find("Alfabeto", timeout=10)
        for _ in range(8):
            tile = d.find("Familia", timeout=2)
            if tile is not None and d.center(tile)[1] < 2050:
                break
            d.swipe(540, 1900, 540, 1300, 500)
            time.sleep(1)
        d.tap(*d.center(tile))
        d.find("Reproducir todo", timeout=10)
        if d.find("Mostrar avatar", timeout=2) is not None:
            d.tap_text("Mostrar avatar")
        time.sleep(3)
        for n in range(1, times + 1):
            killed = background_and_kill(d, note)
            from_recents(d, note)
            expanded = d.find("Ocultar avatar", timeout=5) is not None
            d.screencap(str(HERE / f"t79-{label}-{n}.png"))
            note(f"vuelta {n}: proceso muerto {killed}, cabecera expandida {expanded}")
    else:
        d.tap_text("Ajustes")
        time.sleep(1.5)
        d.tap_text("Avatar", exact=True)
        time.sleep(3)
        killed = background_and_kill(d, note)
        from_recents(d, note)
        on_avatar = d.find("Volver a Ajustes", timeout=5) is not None
        d.scroll_to("Cara")
        d.tap_text("Cara", exact=True)
        time.sleep(3)
        nodes = [n.get("text") or n.get("content-desc") or "" for n in d.nodes()]
        d.screencap(str(HERE / f"t119-{label}.png"))
        note(f"proceso muerto {killed}, de vuelta en Avatar {on_avatar}; textos con «Cara»: "
             f"{[t for t in nodes if 'Cara' in t or 'cara' in t]}")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / f"restauracion-{mode}-{label}.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
