"""T113 (005): volver a la app tras girar en otra app y tras cerrar el proceso.

Uso: python volver.py <serial>

Con `unityDevDebug` instalado. Primera parte: desde la política abre «Ver la versión publicada» en Chrome, gira el
teléfono a apaisado con `user_rotation` (el giro automático está apagado), lo devuelve y vuelve con Atrás, grabando
desde antes de girar hasta después de volver; compara `pidof` antes y después y abre el traductor para ver que el
escenario no vuelve a cargar. Segunda parte: con la app en segundo plano en «Licencias», «Acerca de», la política y el
texto de Apache 2.0, `am kill` y volver por la intención del icono (`am start` MAIN/LAUNCHER); captura antes y después.
`accelerometer_rotation` y `user_rotation` se apuntan antes y se comprueban después. Registro en `logs/t113.txt`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ENV, Device
from externas import open_about

HERE = Path(__file__).resolve().parent
out = []


def log(text):
    print(text)
    out.append(text)


def texts(d):
    return [(n.get("text") or n.get("content-desc") or "") for n in d.nodes()]


def scroll_until(d, text, tries=14):
    for _ in range(tries):
        if d.find(text, exact=True, timeout=1) is not None:
            return
        d.swipe(540, 1900, 540, 400, 200)
    raise RuntimeError(f"no llego a «{text}»")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    d = Device(serial)
    accel = d.shell("settings get system accelerometer_rotation")
    user = d.shell("settings get system user_rotation")
    log(f"antes: accelerometer_rotation={accel} user_rotation={user}")

    # Parte 1: girar en el navegador y volver
    open_about(d)
    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    scroll_until(d, "Ver la versión publicada")
    pid = d.shell(f"pidof {APP}")
    log(f"pid antes: {pid}")
    d.tap_text("Ver la versión publicada", exact=True)
    time.sleep(5)
    rec = subprocess.Popen(["adb", "-s", serial, "shell", "screenrecord", "--size", "720x1600", "--time-limit", "30",
                            "/sdcard/t113-giro.mp4"], env=ENV)
    time.sleep(1.5)
    d.shell("settings put system user_rotation 1")
    time.sleep(4)
    d.screencap(HERE / "t113-chrome-apaisado.png")
    log("Chrome girado a apaisado (captura t113-chrome-apaisado.png)")
    d.shell(f"settings put system user_rotation {user}")
    time.sleep(3)
    d.shell("input keyevent KEYCODE_BACK")
    time.sleep(3)
    d.screencap(HERE / "t113-vuelta-politica.png")
    on_policy = "Ver la versión publicada" in texts(d)
    log(f"de vuelta en la política: {on_policy}")
    d.tap(320, 2170)  # Traductor en la píldora
    time.sleep(1)
    d.screencap(HERE / "t113-vuelta-traductor.png")
    now = texts(d)
    loading = any("Preparando el avatar" in t or "se está preparando" in t for t in now)
    log(f"indicador de carga del motor al volver al traductor: {loading}")
    rec.wait()
    subprocess.run(["adb", "-s", serial, "pull", "/sdcard/t113-giro.mp4", str(HERE / "t113-giro.mp4")], env=ENV,
                   capture_output=True)
    d.shell("rm /sdcard/t113-giro.mp4")
    after = d.shell(f"pidof {APP}")
    log(f"pid después: {after} ({'el mismo' if after == pid else 'DISTINTO'})")
    orientation = [line.strip() for line in d.shell("dumpsys window").splitlines() if "mCurrentRotation" in line
                   or "mRotation=" in line][:1]
    log(f"rotación de la pantalla al volver: {orientation}")

    # Parte 2: am kill en segundo plano y volver por el icono
    def launcher():
        # La misma intención que el icono del lanzador. No se usa `monkey`, que al terminar enciende el giro automático
        d.shell(f"am start -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -f 0x10200000 "
                f"-n {APP}/com.makisimi.app.MainActivity")

    def kill_and_return(name, expected):
        before = d.shell(f"pidof {APP}")
        seen_before = {t for t in texts(d) if len(t) > 3}
        d.screencap(HERE / f"t113-{name}-antes.png")
        d.shell("input keyevent KEYCODE_HOME")
        time.sleep(2)
        d.shell(f"am kill {APP}")
        time.sleep(2)
        killed = d.shell(f"pidof {APP}")
        launcher()
        ok = d.find(expected, timeout=30) is not None
        time.sleep(3)
        seen_after = {t for t in texts(d) if len(t) > 3}
        d.screencap(HERE / f"t113-{name}-despues.png")
        same = len(seen_before & seen_after) / max(1, len(seen_before))
        log(f"{name}: pid {before} -> tras am kill «{killed or 'sin proceso'}» -> {d.shell(f'pidof {APP}')}; "
            f"reabre con «{expected}»: {ok}; textos visibles iguales que antes: {same:.0%}")

    d.tap(766, 2170)
    open_about(d)
    d.tap_text("Licencias", exact=True)
    d.find("Maki Simi usa estos componentes de terceros.", exact=True)
    kill_and_return("licencias", "Maki Simi usa estos componentes de terceros.")
    d.shell("input keyevent KEYCODE_BACK")
    d.find("CONTACTO Y LEGAL", exact=True)
    kill_and_return("acerca", "CONTACTO Y LEGAL")
    d.tap_text("Política de privacidad", exact=True)
    d.find("Versión del", timeout=10)
    d.swipe(540, 1700, 540, 900, 300)
    time.sleep(1)
    kill_and_return("politica", "Política de privacidad")
    d.shell("input keyevent KEYCODE_BACK")
    d.find("CONTACTO Y LEGAL", exact=True)
    d.tap_text("Licencias", exact=True)
    d.tap_text("Kotlin", exact=True)
    d.find("Apache License Version 2.0, January 2004", timeout=10)
    kill_and_return("apache", "Apache License 2.0")

    accel_after = d.shell("settings get system accelerometer_rotation")
    user_after = d.shell("settings get system user_rotation")
    log(f"después: accelerometer_rotation={accel_after} user_rotation={user_after} "
        f"({'como antes' if (accel_after, user_after) == (accel, user) else 'DISTINTO'})")
    (HERE / "logs").mkdir(exist_ok=True)
    (HERE / "logs" / "t113.txt").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
