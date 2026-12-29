"""T95 y T80 (004): Unity en pausa con un `SetAvatar` pendiente (D-02, A-31).

Uso: python avatar-pausa.py <serial> <a|b> [avatar...]

Con la variante de evidencia instalada (`variante-evidencia.patch`). En cada intento borra los datos de la app
(así ningún avatar está guardado ni cargado), fija `debug.maki.choose` al avatar inactivo, que la variante elige con
`setAvatarId` 3 s después de que la vía vea listo, y arranca en frío con el búfer de eventos vaciado.

- a: pulsa Inicio en cuanto logcat muestra la entrega de `SetAvatar`, mide el bloqueo del hilo de interfaz entre las
  marcas «onPause start» y «onPause end» de `MainActivity` (alrededor de `UnityPlayer.pause()`), busca el aviso
  «while trying to pause the Unity Engine» y cuenta `am_anr` en el búfer de eventos. Un intento por avatar.
- b: pulsa Inicio nada más listo, así que la elección se guarda y `SetAvatar` se entrega con la Activity en pausa
  (pulsando Inicio en la entrega, como en a, el motor contesta antes de pausarse, en unos 150 ms); a los 12 s de la
  entrega lee `avatar_id` en DataStore (el plazo de 10 s ya lo devolvió al valor
  confirmado), a los 15 s vuelve con `am start` y espera `avatarChanged` después de `onResume`; lee `avatar_id` otra
  vez (la respuesta tardía lo vuelve a guardar).

Deja el extracto de logcat de cada intento en `logs/pausa-<modo>-<avatar>.txt`.
"""

import subprocess
import sys
import time
from pathlib import Path

from dispositivo import ACTIVITY, APP, ENV

LOGS = Path(__file__).resolve().parent / "logs"
KEYS = ("MakiEvidence", "while trying to pause", "am_anr", "Motor IK listo", "ANR")


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def prefs(serial):
    return adb(serial, "shell", f"run-as {APP} strings files/datastore/user_preferences.preferences_pb")


def wait_line(proc, needle, timeout, sink):
    deadline = time.time() + timeout
    while time.time() < deadline:
        line = proc.stdout.readline()
        if not line:
            break
        if any(k in line for k in KEYS):
            sink.append(line.rstrip())
        if needle in line:
            return line
    raise SystemExit(f"no aparece «{needle}»")


def stamp(line):
    return float(line.split()[0])


def attempt(serial, mode, avatar):
    adb(serial, "shell", "am", "force-stop", APP)
    adb(serial, "shell", "pm", "clear", APP)
    adb(serial, "shell", "setprop", "debug.maki.choose", avatar)
    adb(serial, "logcat", "-c")
    adb(serial, "logcat", "-b", "events", "-c")
    proc = subprocess.Popen(["adb", "-s", serial, "logcat", "-v", "epoch"], stdout=subprocess.PIPE, text=True,
                            env=ENV, encoding="utf-8", errors="replace")
    lines = []
    result = {}
    try:
        adb(serial, "shell", "am", "start", "-n", ACTIVITY)
        # a: Inicio en la entrega de SetAvatar; b: Inicio nada más listo (tras la tanda del arranque), así que la
        # elección, 3 s después de listo, se guarda y se entrega con la Activity ya en pausa
        wait_line(proc, f"deliver SetAvatar {avatar}" if mode == "a" else "deliver SetSpeed", 90, lines)
        adb(serial, "shell", "input", "keyevent", "KEYCODE_HOME")
        start = stamp(wait_line(proc, "onPause start", 20, lines))
        end = stamp(wait_line(proc, "onPause end", 20, lines))
        result["bloqueo_ms"] = round((end - start) * 1000)
        if mode == "a":
            time.sleep(8)
        else:
            chosen = stamp(wait_line(proc, f"deliver SetAvatar {avatar}", 20, lines))
            time.sleep(max(0.0, chosen + 12 - time.time()))
            result["a_los_12s"] = "avatar_id" in prefs(serial) and avatar in prefs(serial)
            time.sleep(max(0.0, chosen + 15 - time.time()))
            adb(serial, "shell", "am", "start", "-n", ACTIVITY)
            wait_line(proc, "onResume", 20, lines)
            wait_line(proc, f"avatarChanged {avatar}", 60, lines)
            time.sleep(2)
            result["al_volver"] = avatar in prefs(serial)
        proc.terminate()
        rest = adb(serial, "logcat", "-d", "-v", "epoch")
        lines += [l for l in rest.splitlines() if any(k in l for k in KEYS) and l not in lines]
    finally:
        proc.kill()
        adb(serial, "shell", "setprop", "debug.maki.choose", "''")
    result["pausa_unity"] = [l for l in lines if "while trying to pause" in l]
    result["am_anr"] = adb(serial, "logcat", "-b", "events", "-d").count("am_anr")
    LOGS.mkdir(exist_ok=True)
    (LOGS / f"pausa-{mode}-{avatar}.txt").write_text("\n".join(lines) + f"\n\n{result}\n", encoding="utf-8")
    print(avatar, result, flush=True)
    adb(serial, "shell", "am", "force-stop", APP)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, mode = sys.argv[1], sys.argv[2]
    avatars = sys.argv[3:] or (["SignAvatarIK_Ch07", "SignAvatarIK_Ch26", "SignAvatarIK_Ch31"] if mode == "a"
                               else ["SignAvatarIK_Ch31"])
    for avatar in avatars:
        attempt(serial, mode, avatar)


if __name__ == "__main__":
    main()
