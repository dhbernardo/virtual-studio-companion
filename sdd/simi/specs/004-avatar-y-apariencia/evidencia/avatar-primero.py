"""T37 (004): el primer `SetAvatar` a cada avatar inactivo, desde su entrega hasta `avatarChanged` (D-02).

Uso: python avatar-primero.py <serial> [intentos]

Necesita instalada la variante de evidencia (`evidencia/variante-evidencia.patch` sobre `unityDevDebug`): escribe en
logcat, con la etiqueta `MakiEvidence`, cada orden que entrega `UnitySignAvatarGateway` y cada `avatarChanged`, y
lee la propiedad `debug.maki.avatar` como valor por defecto del códec de `avatar_id`. Por avatar inactivo, hace
`intentos` arranques en frío (sin `avatar_id` guardado), mide la entrega de `SetAvatar` → `avatarChanged` y el «Motor
IK listo en X ms» de Unity y deja el extracto de cada intento en `logs/setavatar-<avatar>-<n>.txt`.
"""

import re
import subprocess
import sys
import time
from pathlib import Path

from dispositivo import APP, ACTIVITY, ENV

LOGS = Path(__file__).resolve().parent / "logs"
AVATARS = ["SignAvatarIK_Ch07", "SignAvatarIK_Ch26", "SignAvatarIK_Ch31"]


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def stamp(line):
    return float(line.split()[0])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    attempts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    LOGS.mkdir(exist_ok=True)
    rows = []
    try:
        for avatar in AVATARS:
            adb(serial, "shell", "setprop", "debug.maki.avatar", avatar)
            for n in range(1, attempts + 1):
                adb(serial, "shell", "am", "force-stop", APP)
                saved = adb(serial, "shell", f"run-as {APP} strings files/datastore/user_preferences.preferences_pb")
                assert "avatar_id" not in saved, saved
                adb(serial, "logcat", "-c")
                adb(serial, "shell", "am", "start", "-W", "-n", ACTIVITY)
                deadline = time.time() + 90
                lines = []
                while time.time() < deadline:
                    raw = adb(serial, "logcat", "-d", "-v", "epoch")
                    lines = [l for l in raw.splitlines() if "MakiEvidence" in l or "Motor IK listo" in l]
                    if any(f"avatarChanged {avatar}" in l for l in lines):
                        break
                    time.sleep(1)
                (LOGS / f"setavatar-{avatar}-{n}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
                sent = next(stamp(l) for l in lines if f"deliver SetAvatar" in l and avatar in l)
                changed = next(stamp(l) for l in lines if f"avatarChanged {avatar}" in l)
                ik = [re.search(r"Motor IK listo en (\d+) ?ms", l) for l in lines]
                ik = [int(m.group(1)) for m in ik if m]
                ms = round((changed - sent) * 1000)
                rows.append((avatar, n, ms, ik))
                print(f"{avatar} #{n}: entrega→avatarChanged {ms} ms; Motor IK listo {ik}", flush=True)
                time.sleep(3)
    finally:
        adb(serial, "shell", "setprop", "debug.maki.avatar", "''")
        adb(serial, "shell", "am", "force-stop", APP)
    print()
    for avatar in AVATARS:
        worst = max(r[2] for r in rows if r[0] == avatar)
        print(f"Peor {avatar}: {worst} ms")
    print(f"Peor total: {max(r[2] for r in rows)} ms")


if __name__ == "__main__":
    main()
