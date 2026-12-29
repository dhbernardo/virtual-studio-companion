"""T109 (005): cambiar el tema con una frase en curso y el motor real, y arrancar en frío con «Oscuro».

Uso: python tema-motor.py <serial>

Con `unityDevDebug` instalado y el tema en «Sistema». Apunta el modo noche del teléfono, graba la pantalla con
`screenrecord`, escribe y traduce una frase larga y, mientras el avatar signa, pasa en Ajustes por Claro, Oscuro y
Sistema y cambia el modo del teléfono con `cmd uimode night yes` y `no`. En cada paso guarda una captura
(`t109-<paso>.png`) y el extracto de `dumpsys window windows` de la ventana de Maki Simi (apariencia `apr=` y tipos
que no están en su visibilidad de serie). Vuelve al traductor y apunta las descripciones del escenario hasta que la frase termina. Después
elige «Oscuro», cierra la app y la abre en frío grabando (`t109-frio-oscuro.mp4`). Devuelve el modo noche y el tema
a como estaban, y escribe todo en `logs/t109.txt`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import ACTIVITY, APP, ENV, Device

HERE = Path(__file__).resolve().parent
PHRASE = "Hola David. " * 12 + "Gracias"  # 74 señas, unos 45 s: sigue en curso al volver


def window_extract(d):
    raw = d.shell("dumpsys window windows")
    lines, inside = [], False
    for line in raw.splitlines():
        if "Window #" in line:
            inside = "com.makisimi.app.MainActivity" in line
            if inside:
                lines.append(line.strip())
            continue
        if inside and any(k in line for k in ("apr=", "vsysui=", "non-default-visibility", "isVisible=")):
            lines.append("    " + line.strip())
    return "\n".join(lines)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    d = Device(serial)
    out = []

    def log(text):
        print(text)
        out.append(text)

    before = d.shell("cmd uimode night")
    log(f"modo del teléfono antes: {before}")
    d.cold_start()
    d.find("Avatar listo", timeout=60)
    time.sleep(3)
    subprocess.run(["adb", "-s", serial, "logcat", "-c"], env=ENV)
    rec = subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--time-limit", "170",
                            "/sdcard/t109-frase.mp4"], env=ENV)
    time.sleep(1)

    def step(name):
        time.sleep(2)
        d.screencap(HERE / f"t109-{name}.png")
        log(f"--- {name} ({time.strftime('%H:%M:%S')})\n{window_extract(d)}")

    d.tap(954, 1934)  # lápiz: abre la hoja de escribir
    d.find("Escribe en español", timeout=10)
    d.shell("input text '" + PHRASE.replace(" ", "%s") + "'")
    time.sleep(1)
    d.tap_text("Traducir", exact=True)
    time.sleep(3)
    log("escenario al traducir: " + next((n.get("content-desc") for n in d.nodes()
                                            if (n.get("content-desc") or "").startswith("Signando")), "?"))
    step("frase-en-curso")
    d.tap(766, 2170)  # Ajustes en la píldora
    d.find("APARIENCIA", exact=True)
    for theme in ("Claro", "Oscuro", "Sistema"):
        d.tap_text(theme, exact=True)
        step(theme.lower())
    d.shell("cmd uimode night yes")
    step("telefono-oscuro")
    d.shell("cmd uimode night no")
    step("telefono-claro")
    d.shell("input keyevent KEYCODE_BACK")  # vuelve al traductor
    seen = []
    deadline = time.time() + 120
    while time.time() < deadline:
        descs = [n.get("content-desc") or n.get("text") or "" for n in d.nodes()]
        # «Avatar listo» es la descripción fija del escenario; el estado de la frase va en otro nodo
        stage = next((x for x in descs if x.startswith("Signando")), "") or next(
            (x for x in descs if x.startswith(("Avatar en reposo", "Avatar en pausa"))), "")
        if stage and (not seen or seen[-1] != stage):
            seen.append(stage)
            log(f"escenario ({time.strftime('%H:%M:%S')}): {stage}")
        if any(x.startswith("Signando") for x in seen) and stage and not stage.startswith("Signando"):
            break
        time.sleep(1)
    rec.wait()
    subprocess.run(["adb", "-s", serial, "pull", "/sdcard/t109-frase.mp4", str(HERE / "t109-frase.mp4")], env=ENV,
                   capture_output=True)
    d.shell("rm /sdcard/t109-frase.mp4")
    step("vuelta-traductor")

    # Arranque en frío con «Oscuro»
    d.tap(766, 2170)
    d.find("APARIENCIA", exact=True)
    d.tap_text("Oscuro", exact=True)
    time.sleep(2)
    d.shell(f"am force-stop {APP}")
    rec = subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--time-limit", "12",
                            "/sdcard/t109-frio.mp4"], env=ENV)
    time.sleep(1.5)
    d.shell(f"am start -n {ACTIVITY}")
    rec.wait()
    subprocess.run(["adb", "-s", serial, "pull", "/sdcard/t109-frio.mp4", str(HERE / "t109-frio-oscuro.mp4")],
                   env=ENV, capture_output=True)
    d.shell("rm /sdcard/t109-frio.mp4")
    step("frio-oscuro")

    # Restaurar
    d.tap(766, 2170)
    d.find("APARIENCIA", exact=True)
    d.tap_text("Sistema", exact=True)
    time.sleep(1)
    d.shell("cmd uimode night " + ("yes" if "yes" in before else "no"))
    log(f"modo del teléfono después: {d.shell('cmd uimode night')}")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "t109.txt").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
