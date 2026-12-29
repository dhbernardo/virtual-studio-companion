"""T111 (005): recorrer Ajustes, «Acerca de», «Licencias» y la política con TalkBack, por delegación (el agente).

Uso: python talkback.py <serial> [pistas]

Requisitos que el guion no toca: TalkBack 17 instalado, con «Mostrar respuesta hablada» y el «Modo de diagnóstico»
(sus registros `SpeechControllerImpl: Speaking fragment text=…` son lo que se apunta) activados en su configuración
para desarrolladores. El guion enciende TalkBack (`enabled_accessibility_services`), lleva la app a cada pantalla con
toques inyectados (que TalkBack no intercepta) y recorre sus elementos con el atajo de TalkBack Alt+→, pulsado desde un
teclado HID virtual (`teclado_hid.py`, herramienta `hid` de Android). Graba cada pantalla con `screenrecord` y apunta,
en orden, lo que TalkBack dice, en `logs/t111-<pantalla>.txt`. Al terminar apaga TalkBack, devuelve el tema a
«Sistema» y comprueba los ajustes de accesibilidad.
"""

import re
import subprocess
import sys
import time
from pathlib import Path

from dispositivo import ENV, Device
from externas import open_about
from teclado_hid import run as keys

HERE = Path(__file__).resolve().parent
TALKBACK = "com.google.android.marvin.talkback/com.google.android.marvin.talkback.TalkBackService"


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def spoken(serial):
    out = adb(serial, "logcat", "-d", "-v", "time")
    adb(serial, "logcat", "-c")
    return [(m.group(1), m.group(2)) for m in
            re.finditer(r"^(\d\d-\d\d [\d:.]+) .*?Speaking fragment text=\"(.*?)\", utteranceId", out, re.M)]


def sweep(serial, name, steps, gap=2600, tail=0):
    """Recorre `steps` elementos con Alt+→ (y espera `tail` ms en el último) y guarda lo dicho, en orden, con su hora."""
    adb(serial, "logcat", "-c")
    seconds = min(180, int((steps * (gap + 300) + tail) / 1000) + 8)
    rec = subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--size", "720x1600", "--time-limit",
                            str(seconds), f"/sdcard/t111-{name}.mp4"], env=ENV)
    time.sleep(1)
    keys(["next"] * steps + ([f"wait:{tail}"] if tail else []), gap=gap)
    said = spoken(serial)
    rec.wait()
    adb(serial, "pull", f"/sdcard/t111-{name}.mp4", str(HERE / f"t111-{name}.mp4"))
    adb(serial, "shell", "rm", f"/sdcard/t111-{name}.mp4")
    lines = [f"{t}  {text}" for t, text in said]
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / f"t111-{name}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"--- {name}: {len(said)} anuncios")
    for line in lines:
        print("  " + line)


def hints(serial, d):
    """Segunda pasada: más tiempo en cada fila de «Acerca de» y en «Ver la versión publicada», para oír las pistas."""
    open_about(d)
    d.shell(f"settings put secure enabled_accessibility_services {TALKBACK}")
    d.shell("settings put secure accessibility_enabled 1")
    time.sleep(6)
    adb(serial, "logcat", "-c")
    sweep(serial, "acerca-pistas", 12, gap=5000)
    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    time.sleep(2)
    sweep(serial, "politica-pista", 47, gap=2200, tail=7000)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    d = Device(serial)
    if len(sys.argv) > 2 and sys.argv[2] == "pistas":
        try:
            hints(serial, d)
        finally:
            d.shell("settings delete secure enabled_accessibility_services")
            d.shell("settings put secure accessibility_enabled 0")
            print("accesibilidad después:", d.shell("settings get secure enabled_accessibility_services"),
                  d.shell("settings get secure accessibility_enabled"))
        return
    before = (d.shell("settings get secure enabled_accessibility_services"),
              d.shell("settings get secure accessibility_enabled"))
    print(f"accesibilidad antes: {before}")

    # Ajustes con «Oscuro» elegido, desde arriba
    open_about(d)
    d.shell("input keyevent KEYCODE_BACK")
    d.find("APARIENCIA", exact=True)
    d.tap_text("Oscuro", exact=True)
    time.sleep(1.5)
    d.shell(f"settings put secure enabled_accessibility_services {TALKBACK}")
    d.shell("settings put secure accessibility_enabled 1")
    time.sleep(6)
    adb(serial, "logcat", "-c")
    sweep(serial, "ajustes", 16)

    # Acerca de
    d.scroll_to("Maki Simi 1.0.0")
    node = [n for n in d.nodes() if "Acerca de" in ((n.get("text") or "") + (n.get("content-desc") or ""))][-1]
    d.tap(*d.center(node))
    d.find("CONTACTO Y LEGAL", exact=True)
    time.sleep(2)
    sweep(serial, "acerca", 16)

    # Licencias
    d.tap_text("Licencias", exact=True)
    d.find("Maki Simi usa estos componentes de terceros.", exact=True)
    time.sleep(2)
    sweep(serial, "licencias", 40, gap=2200)

    # La política, hasta «Ver la versión publicada»
    d.shell("input keyevent KEYCODE_BACK")
    d.find("CONTACTO Y LEGAL", exact=True)
    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    time.sleep(2)
    sweep(serial, "politica", 52, gap=2200)

    # Apagar TalkBack y dejar el tema como estaba
    if before[0] in ("null", ""):
        d.shell("settings delete secure enabled_accessibility_services")
    else:
        d.shell(f"settings put secure enabled_accessibility_services {before[0]}")
    d.shell(f"settings put secure accessibility_enabled {before[1]}")
    time.sleep(3)
    d.shell("input keyevent KEYCODE_BACK")
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(1)
    d.find("APARIENCIA", exact=True)
    d.tap_text("Sistema", exact=True)
    after = (d.shell("settings get secure enabled_accessibility_services"),
             d.shell("settings get secure accessibility_enabled"))
    print(f"accesibilidad después: {after}")
    print("TalkBack en marcha: " + ("sí" if "talkback" in d.shell("dumpsys accessibility | grep -i 'Bound services'")
                                    .lower() else "no"))


if __name__ == "__main__":
    main()
