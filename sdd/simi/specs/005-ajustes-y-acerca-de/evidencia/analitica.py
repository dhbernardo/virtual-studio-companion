"""T117 y T140 (005): los pasos en la app de la comprobación de la analítica. Lo llama `analitica.sh`.

Uso: python analitica.py <serial> conceder|tema|desactivar|cierre

- conceder: borra los datos (consentimiento desconocido), arranca en frío y concede en Ajustes; escribe la marca.
- tema: elige «Oscuro» y después «Claro» en Ajustes.
- desactivar: desactiva en Ajustes y escribe la marca; cambia el tema dos veces, traduce una frase, reproduce una seña
  del catálogo y pasa por las tres secciones de la píldora, Ajustes, «Acerca de», «Licencias» y la política.
- cierre: borra los datos, abre la app y captura Ajustes (`t140-ajustes-tras-borrar.png`).

La marca es la hora del teléfono (`date +'%m-%d %H:%M:%S.000'`, el formato de `logcat -v time`), en
`logs/<tarea>-marca.txt`.
"""

import sys
import time
from pathlib import Path

from dispositivo import APP, Device

HERE = Path(__file__).resolve().parent
SWITCH = "Compartir estadísticas de uso"


def mark(d, name):
    stamp = d.shell("date +'%m-%d %H:%M:%S.000'")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / f"{name}-marca.txt").write_text(stamp + "\n", encoding="utf-8")
    print(f"marca {name}: {stamp}")


def ready(d):
    d.cold_start()
    if d.find("Avatar listo", timeout=60) is None:
        raise SystemExit("el motor no llegó a estar listo")
    time.sleep(3)


def settings(d):
    """Lleva a la raíz de Ajustes desde cualquier pantalla de la app."""
    for _ in range(4):
        if d.find("APARIENCIA", exact=True, timeout=2) is not None:
            return
        # La sección sin elegir de la píldora lleva su nombre como descripción; la elegida, como texto
        tab = [n for n in d.nodes() if n.get("content-desc") == "Ajustes"]
        if tab:
            d.tap(*d.center(tab[0]))
            time.sleep(1.5)
        else:
            d.shell("input keyevent KEYCODE_BACK")
            time.sleep(1)
    if d.find("APARIENCIA", exact=True, timeout=3) is None:
        raise SystemExit("no llego a Ajustes")


def checkables(d):
    """Los nodos marcables de Ajustes: los tres chips del tema (estrechos) y la fila del interruptor (ancha)."""
    out = []
    for n in d.nodes():
        if n.get("checkable") == "true":
            x1, _, x2, _ = map(int, n.get("bounds").replace("][", ",").strip("[]").split(","))
            out.append((x2 - x1, n.get("checked")))
    return out


def switch_state(d):
    wide = [checked for width, checked in checkables(d) if width > 800]
    return wide[0] if wide else "?"


def theme_marked(d):
    chips = [checked for width, checked in checkables(d) if width <= 800]
    names = ("Claro", "Oscuro", "Sistema")
    return [name for name, checked in zip(names, chips) if checked == "true"]


def toggle(d, want):
    d.tap_text(SWITCH, exact=True)
    time.sleep(2)
    state = switch_state(d)
    print(f"interruptor: {state} (se quería {want})")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    d = Device(sys.argv[1])
    step = sys.argv[2]
    if step == "conceder":
        d.shell(f"pm clear {APP}")
        ready(d)
        settings(d)
        print(f"interruptor al entrar: {switch_state(d)}")
        toggle(d, "true")
        mark(d, "t117")
    elif step == "tema":
        settings(d)
        d.tap_text("Oscuro", exact=True)
        time.sleep(3)
        d.tap_text("Claro", exact=True)
        time.sleep(3)
        d.screencap(HERE / "t117-claro-con-consentimiento.png")
    elif step == "desactivar":
        settings(d)
        toggle(d, "false")
        mark(d, "t140")
        d.tap_text("Oscuro", exact=True)
        time.sleep(2)
        d.tap_text("Sistema", exact=True)
        time.sleep(2)
        # Traducir una frase
        d.tap_text("Traductor", exact=True)
        time.sleep(3)
        d.tap(954, 1934)
        d.find("Escribe en español", timeout=10)
        d.shell("input text 'Hola%sDavid'")
        d.tap_text("Traducir", exact=True)
        time.sleep(8)
        # Reproducir una seña del catálogo
        d.tap_text("Catálogo", exact=True)
        time.sleep(2)
        d.tap_text("Saludos", exact=True)
        d.tap_text("Reproducir seña hola", exact=True)
        time.sleep(5)
        d.shell("input keyevent KEYCODE_BACK")
        time.sleep(1)
        # Ajustes, Acerca de, Licencias y la política
        d.tap_text("Ajustes", exact=True)
        d.find("APARIENCIA", exact=True)
        d.scroll_to("Maki Simi 1.0.0")
        node = [n for n in d.nodes() if "Acerca de" in ((n.get("text") or "") + (n.get("content-desc") or ""))][-1]
        d.tap(*d.center(node))
        d.find("CONTACTO Y LEGAL", exact=True)
        d.tap_text("Licencias", exact=True)
        time.sleep(2)
        d.shell("input keyevent KEYCODE_BACK")
        d.tap_text("Política de privacidad", exact=True)
        time.sleep(2)
        d.shell("input keyevent KEYCODE_BACK")
        time.sleep(1)
        d.tap_text("Traductor", exact=True)
        time.sleep(2)
        print("recorrido hecho")
    elif step == "cierre":
        d.shell(f"pm clear {APP}")
        ready(d)
        settings(d)
        print(f"interruptor tras borrar: {switch_state(d)}")
        print(f"tema marcado: {theme_marked(d)}")
        d.screencap(HERE / "t140-ajustes-tras-borrar.png")


if __name__ == "__main__":
    main()
