"""T108 y T118 (004): arranque en frío, como la 012 («Arranque en frío»).

Uso: python arranque-frio.py <serial> <etiqueta> [veces]

Con la app ya instalada y abierta una vez: `veces` arranques en frío (`am force-stop` y `am start -W`), con 2 s de
espera entre uno y otro; da cada `TotalTime`, la mediana, el mínimo y el máximo, y deja el registro en
`logs/arranque-<etiqueta>.txt`.
"""

import statistics
import subprocess
import sys
import time
from pathlib import Path

from dispositivo import ACTIVITY, APP, ENV

LOGS = Path(__file__).resolve().parent / "logs"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    serial, label = sys.argv[1], sys.argv[2]
    times = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    adb = ["adb", "-s", serial, "shell"]
    subprocess.run(adb + ["am", "start", "-W", "-n", ACTIVITY], capture_output=True, env=ENV)
    time.sleep(5)
    values = []
    for _ in range(times):
        subprocess.run(adb + ["am", "force-stop", APP], env=ENV)
        time.sleep(2)
        out = subprocess.run(adb + ["am", "start", "-W", "-n", ACTIVITY], capture_output=True, text=True,
                             env=ENV).stdout
        values.append(int(next(l.split(":")[1] for l in out.splitlines() if l.startswith("TotalTime"))))
        time.sleep(3)
    lines = [f"TotalTime (ms): {values}",
             f"mediana {statistics.median(values)} ms, mínimo {min(values)} ms, máximo {max(values)} ms"]
    LOGS.mkdir(exist_ok=True)
    (LOGS / f"arranque-{label}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
