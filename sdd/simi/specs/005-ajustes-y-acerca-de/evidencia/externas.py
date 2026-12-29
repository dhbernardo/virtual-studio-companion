"""T112, T137, T138 y T139 (005): abrir de verdad el correo, Play Store, el selector de compartir y el navegador.

Uso: python externas.py <serial>

Con `unityDevDebug` instalado. Para cada acción de «Acerca de» (y «Ver la versión publicada» de la política) graba la
pantalla, da dos toques seguidos en la fila (dos `input tap` en el mismo `adb shell`), cuenta en logcat las líneas
`START u0` del `ActivityTaskManager` que abren otra app y en `dumpsys activity activities` las actividades de destino,
guarda una captura (`t<NNN>-*.png`) y vuelve a la app sin dejar nada (en Gmail, «Descartar»). Termina con «redactar
el correo, Inicio, icono de Maki Simi» (el icono se simula con `am start` y la misma intención MAIN/LAUNCHER). Todo
queda en `logs/externas.txt`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ENV, Device

HERE = Path(__file__).resolve().parent
out = []


def log(text):
    print(text)
    out.append(text)


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def app_uid(serial):
    for line in adb(serial, "shell", "pm", "list", "packages", "-U", APP).splitlines():
        if line.startswith(f"package:{APP} "):
            return line.split("uid:")[1].split(",")[0].strip()
    return "?"


def starts(serial):
    """Las líneas `START u0` que pide Maki Simi (su uid) hacia otra app; las redirecciones de la otra app no cuentan."""
    lines = adb(serial, "logcat", "-d", "-v", "time", "-s", "ActivityTaskManager:I").splitlines()
    uid = app_uid(serial)
    return [line for line in lines if "START u0" in line and f"from uid {uid} " in line
            and "com.makisimi.app.dev/com.makisimi.app.MainActivity" not in line]


def history(d, needle):
    raw = d.shell("dumpsys activity activities")
    return sum(1 for line in raw.splitlines() if "Hist" in line and needle in line)


def focus(d):
    return next((line.strip() for line in d.shell("dumpsys window").splitlines() if "mCurrentFocus" in line), "")


def record(serial, name, seconds):
    return subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--size", "720x1600", "--time-limit",
                             str(seconds), f"/sdcard/{name}.mp4"], env=ENV)


def pull(serial, name, proc):
    proc.wait()
    adb(serial, "pull", f"/sdcard/{name}.mp4", str(HERE / f"{name}.mp4"))
    adb(serial, "shell", "rm", f"/sdcard/{name}.mp4")


def open_about(d):
    d.cold_start()
    d.find("Avatar listo", timeout=60)
    time.sleep(3)
    d.tap(766, 2170)
    d.find("APARIENCIA", exact=True)
    d.scroll_to("Maki Simi 1.0.0")
    node = [n for n in d.nodes() if "Acerca de" in ((n.get("text") or "") + (n.get("content-desc") or ""))][-1]
    d.tap(*d.center(node))
    d.find("CONTACTO Y LEGAL", exact=True)


def double_tap(d, text):
    node = d.find(text, exact=True)
    x, y = d.center(node)
    d.shell(f"input tap {x} {y} ; input tap {x} {y}")


def back_to_app(d, tries=6):
    for _ in range(tries):
        if "com.makisimi.app.dev/" in focus(d):
            return True
        d.shell("input keyevent KEYCODE_BACK")
        time.sleep(1.5)
    return "com.makisimi.app.dev/" in focus(d)


def action(serial, d, task, text, needle, wait=5, extract=None, leave=None):
    log(f"\n=== {task}: «{text}» (dos toques)")
    adb(serial, "logcat", "-c")
    rec = record(serial, f"{task}-dos-toques", 15)
    time.sleep(1)
    double_tap(d, text)
    time.sleep(wait)
    d.screencap(HERE / f"{task}-destino.png")
    found = starts(serial)
    log(f"START hacia otra app: {len(found)}")
    for line in found:
        log("  " + line)
    log(f"actividades «{needle}» en la pila: {history(d, needle)}")
    log("foco: " + focus(d))
    if extract:
        extract()
    pull(serial, f"{task}-dos-toques", rec)
    if leave:
        leave()
    log("de vuelta en Maki Simi: " + str(back_to_app(d)))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    d = Device(serial)
    rotation = d.shell("settings get system accelerometer_rotation")
    log(f"giro automático al empezar: {rotation}")
    open_about(d)

    def gmail_fields():
        for n in d.nodes():
            rid = n.get("resource-id") or ""
            if rid.endswith((":id/peoplekit_chip", ":id/subject", ":id/body", ":id/composearea_tap_trap_bottom")) \
                    or rid.endswith(":id/wc_body_layout"):
                log(f"  {rid.split('/')[-1]}: «{n.get('text')}»")

    def gmail_discard():
        d.tap_text("Más opciones", exact=True)
        d.tap_text("Descartar", exact=True)
        time.sleep(2)

    action(serial, d, "t112", "Enviar sugerencia o reportar un problema", "ComposeActivityGmail",
           extract=gmail_fields, leave=gmail_discard)
    action(serial, d, "t137", "Valorar", "com.android.vending", wait=6)

    def share_into_gmail():
        d.swipe(540, 2000, 540, 500, 400)  # abre la hoja entera
        time.sleep(2)
        target = d.find("Gmail", exact=True, timeout=8)
        if target is None:
            log("  Gmail no aparece en el selector")
            return
        d.tap(*d.center(target))
        time.sleep(5)
        d.screencap(HERE / "t138-texto-en-gmail.png")
        for n in d.nodes():
            rid = n.get("resource-id") or ""
            if rid.endswith((":id/subject", ":id/body")) or "Maki Simi:" in (n.get("text") or ""):
                log(f"  en Gmail {rid.split('/')[-1]}: «{n.get('text')}»")
        gmail_discard()

    action(serial, d, "t138", "Compartir", "ChooserActivity", wait=4, leave=share_into_gmail)

    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    for _ in range(14):
        if d.find("Ver la versión publicada", exact=True, timeout=1) is not None:
            break
        d.swipe(540, 1900, 540, 400, 200)
    time.sleep(1)
    def chrome_url():
        for n in d.nodes():
            if (n.get("resource-id") or "").endswith(":id/url_bar"):
                log(f"  barra de direcciones de Chrome: «{n.get('text')}»")

    action(serial, d, "t139", "Ver la versión publicada", "com.android.chrome", wait=6, extract=chrome_url)
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(1.5)

    # Redactar el correo, Inicio, icono de Maki Simi (plan §8, H-65)
    log("\n=== t112: redactar, Inicio, icono")
    d.find("CONTACTO Y LEGAL", exact=True)
    rec = record(serial, "t112-inicio-icono", 25)
    time.sleep(1)
    d.tap_text("Enviar sugerencia o reportar un problema", exact=True)
    time.sleep(4)
    d.screencap(HERE / "t112-redactando.png")
    log("redactando, foco: " + focus(d))
    d.shell("input keyevent KEYCODE_HOME")
    time.sleep(2)
    # La intención del icono; `monkey` no sirve, porque al terminar enciende el giro automático
    d.shell(f"am start -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -f 0x10200000 "
            f"-n {APP}/com.makisimi.app.MainActivity")
    time.sleep(4)
    d.screencap(HERE / "t112-tras-icono.png")
    log("tras el icono, foco: " + focus(d))
    log(f"redacciones de Gmail en la pila: {history(d, 'ComposeActivityGmail')}")
    for line in d.shell("dumpsys activity activities").splitlines():
        if line.startswith("  * Task{") and ("gm.compose" in line or "makisimi" in line):
            log("  " + line.strip()[:160])
        if "dat=mailto:" in line:
            log("  " + line.strip()[:300])
    pull(serial, "t112-inicio-icono", rec)
    # Limpieza: vuelve a la redacción desde Recientes y la descarta (no deja borradores en la cuenta)
    d.shell("input keyevent KEYCODE_APP_SWITCH")
    time.sleep(2)
    d.tap_text("Gmail", exact=True)
    time.sleep(2)
    log(f"giro automático tras Recientes: {d.shell('settings get system accelerometer_rotation')}")
    d.shell(f"settings put system accelerometer_rotation {rotation}")
    time.sleep(2)
    gmail_discard()
    log(f"giro automático al terminar: {d.shell('settings get system accelerometer_rotation')}")
    log(f"redacciones de Gmail tras descartar: {history(d, 'ComposeActivityGmail')}")

    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "externas.txt").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
