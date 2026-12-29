"""T38 (004): duración de `edit` de DataStore en el teléfono (RNF-001, A-17).

Uso: python datastore-edit.py <serial>

Con la variante de evidencia instalada y `debug.maki.bright30=1`, la app escribe el brillo 30 veces, una por segundo,
5 s después de que el motor esté listo, y anota cada `edit` en logcat («MakiEvidence: edit N us»). Toma las 30
últimas antes de «bright30 done», las ordena y da el p95 por rango más cercano (la 29.ª de 30). Registro en
`logs/datastore-edit.txt`.
"""

import math
import re
import subprocess
import sys
import time
from pathlib import Path

from dispositivo import ACTIVITY, APP, ENV

LOGS = Path(__file__).resolve().parent / "logs"


def adb(serial, *args):
    return subprocess.run(["adb", "-s", serial, *args], capture_output=True, text=True, env=ENV,
                          encoding="utf-8", errors="replace").stdout


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial = sys.argv[1]
    adb(serial, "shell", "setprop", "debug.maki.bright30", "1")
    try:
        adb(serial, "shell", "am", "force-stop", APP)
        adb(serial, "logcat", "-c")
        adb(serial, "shell", "am", "start", "-W", "-n", ACTIVITY)
        deadline = time.time() + 120
        raw = ""
        while time.time() < deadline and "bright30 done" not in raw:
            time.sleep(3)
            raw = adb(serial, "logcat", "-d", "-s", "MakiEvidence")
    finally:
        adb(serial, "shell", "setprop", "debug.maki.bright30", "''")
    lines = raw.split("bright30 done")[0].splitlines()
    edits = [int(m.group(1)) for m in (re.search(r"edit (\d+) us", l) for l in lines) if m][-30:]
    assert len(edits) == 30, edits
    ordered = sorted(edits)
    p95 = ordered[math.ceil(0.95 * len(ordered)) - 1]
    out = [f"Duraciones (µs, en orden): {edits}", f"Ordenadas: {ordered}",
           f"p95 por rango más cercano (29.ª de 30): {p95} µs = {p95 / 1000:.1f} ms",
           f"Mediana: {ordered[14]} µs; máximo {ordered[-1]} µs"]
    LOGS.mkdir(exist_ok=True)
    (LOGS / "datastore-edit.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
