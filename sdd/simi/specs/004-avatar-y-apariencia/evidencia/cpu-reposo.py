"""Protocolo de CPU en reposo de la 004 (tasks.md, fase 8; A-08 y A-17).

Uso: python cpu-reposo.py <serial> <applicationId> <etiqueta> [tandas] [segundos] [--no-start]

Anota y fija los ajustes del teléfono, arranca la app en el traductor (salvo --no-start, para medir con lo que ya
está en pantalla, por ejemplo un modo elegido en la pantalla Avatar y vuelto al traductor), espera 30 s y mide
tandas de tiempo de CPU (utime + stime de /proc/<pid>/stat) con la pantalla comprobada al principio y al final de
cada una. Restaura los ajustes al terminar y deja el registro en logs/cpu-<etiqueta>.txt.
"""

import statistics
import subprocess
import sys
import time
from pathlib import Path

LOGS = Path(__file__).resolve().parent / "logs"


def adb(serial, *args):
    out = subprocess.run(["adb", "-s", serial, "shell", *args], capture_output=True, text=True)
    return out.stdout.strip()


def cpu_ticks(serial, app_id):
    stat = adb(serial, f"cat /proc/$(pidof {app_id})/stat")
    fields = stat.rsplit(")", 1)[1].split()
    # Tras el último «)»: el campo 3 es el primero, así que utime (14) y stime (15) son los índices 11 y 12
    return int(fields[11]) + int(fields[12]), stat.split()[0]


def screen(serial):
    # En el moto g84 «Display Power» no trae el estado: se toma de dumpsys display (mScreenState)
    lines = adb(serial, "dumpsys power | grep -E 'mWakefulness=|Display Power: state='")
    lines += "\n" + adb(serial, "dumpsys display | grep -m1 mScreenState")
    return " | ".join(line.strip() for line in lines.splitlines() if line.strip())


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    serial, app_id, label = args[0], args[1], args[2]
    batches = int(args[3]) if len(args) > 3 else 3
    seconds = int(args[4]) if len(args) > 4 else 120
    start = "--no-start" not in sys.argv
    log = []

    def note(text):
        print(text, flush=True)
        log.append(text)

    saved = {
        "stay_on_while_plugged_in": adb(serial, "settings get global stay_on_while_plugged_in"),
        "screen_brightness_mode": adb(serial, "settings get system screen_brightness_mode"),
        "screen_brightness": adb(serial, "settings get system screen_brightness"),
        "airplane_mode_on": adb(serial, "settings get global airplane_mode_on"),
        "screen_off_timeout": adb(serial, "settings get system screen_off_timeout"),
    }
    note(f"Ajustes anotados: {saved}")
    adb(serial, "cmd connectivity airplane-mode enable")
    # El teléfono se carga como AC (no USB): «stayon usb» deja apagar la pantalla, así que se usa «stayon true» y,
    # por si acaso, un apagado de pantalla de 30 minutos
    adb(serial, "svc power stayon true")
    adb(serial, "settings put system screen_off_timeout 1800000")
    adb(serial, "input keyevent KEYCODE_WAKEUP")
    adb(serial, "wm dismiss-keyguard")
    adb(serial, "settings put system screen_brightness_mode 0")
    adb(serial, "settings put system screen_brightness 128")
    note("Fijados: modo avión, stayon true, apagado de pantalla 30 min, brillo manual 128")
    clk = adb(serial, "getconf CLK_TCK") or "100"
    hz = int(clk) if clk.isdigit() else 100
    note(f"CLK_TCK = {hz}")
    try:
        if start:
            adb(serial, f"am force-stop {app_id}")
            adb(serial, f"am start -W -n {app_id}/com.makisimi.app.MainActivity")
        time.sleep(30)
        values = []
        index = 0
        while len(values) < batches and index < batches + 3:
            index += 1
            before_screen = screen(serial)
            t0, pid = cpu_ticks(serial, app_id)
            time.sleep(seconds)
            t1, pid1 = cpu_ticks(serial, app_id)
            after_screen = screen(serial)
            on = all("Awake" in s and "State=ON" in s for s in (before_screen, after_screen))
            cpu = (t1 - t0) / hz
            note(f"Tanda {index}: pid {pid}->{pid1}, ticks {t0}->{t1}, CPU {cpu:.2f} s en {seconds} s")
            note(f"  antes: {before_screen}")
            note(f"  después: {after_screen}")
            if on and pid == pid1:
                values.append(cpu)
            else:
                note("  tanda descartada (pantalla apagada o proceso distinto): se repite")
        note(f"Valores: {[round(v, 2) for v in values]}; mediana {statistics.median(values):.2f} s")
    finally:
        adb(serial, f"settings put global stay_on_while_plugged_in {saved['stay_on_while_plugged_in']}")
        adb(serial, f"settings put system screen_brightness_mode {saved['screen_brightness_mode']}")
        adb(serial, f"settings put system screen_brightness {saved['screen_brightness']}")
        adb(serial, f"settings put system screen_off_timeout {saved['screen_off_timeout']}")
        if saved["airplane_mode_on"] != "1":
            adb(serial, "cmd connectivity airplane-mode disable")
        restored = {
            "stay_on_while_plugged_in": adb(serial, "settings get global stay_on_while_plugged_in"),
            "screen_brightness_mode": adb(serial, "settings get system screen_brightness_mode"),
            "screen_brightness": adb(serial, "settings get system screen_brightness"),
            "airplane_mode_on": adb(serial, "settings get global airplane_mode_on"),
            "screen_off_timeout": adb(serial, "settings get system screen_off_timeout"),
        }
        note(f"Ajustes restaurados: {restored} (iguales: {restored == saved})")
        LOGS.mkdir(exist_ok=True)
        (LOGS / f"cpu-{label}.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
