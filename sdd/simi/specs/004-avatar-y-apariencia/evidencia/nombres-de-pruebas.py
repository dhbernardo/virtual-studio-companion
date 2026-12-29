"""Comprueba que una clase de prueba tiene todos los nombres que le dan el plan y las tareas de la 004 (T22).

Uso: python specs/004-avatar-y-apariencia/evidencia/nombres-de-pruebas.py <Clase> <archivo-de-prueba>

Reúne los nombres entre comillas latinas que la §4 del plan da a la clase (cada «`Clase`: «…», «…»» de la tabla de
trazabilidad) y los del «Hecho cuando» de cada tarea de tasks.md que filtra esa clase, y busca cada uno en el archivo
de prueba, sin los caracteres que Kotlin no admite en un nombre entre comillas invertidas. Sale con 0 si están todos y
con 1 si falta alguno, que lista.
"""

import re
import sys
from pathlib import Path

FEATURE = Path(__file__).resolve().parent.parent
# Lo que la JVM no admite en el nombre de un método, ni Kotlin entre comillas invertidas
FORBIDDEN = str.maketrans("", "", ".;[]/<>:\\")
QUOTED = re.compile(r"«([^»]+)»")


def normalize(name: str) -> str:
    return " ".join(name.translate(FORBIDDEN).split())


def plan_names(test_class: str) -> list[str]:
    """Los nombres de la §4 del plan: tras «`Clase`:» hasta la siguiente clase citada o el fin de la celda."""
    text = (FEATURE / "plan.md").read_text(encoding="utf-8")
    start = text.index("## 4. Trazabilidad")
    end = text.index("## 5. Contratos")
    names = []
    segment = re.compile(r"`" + re.escape(test_class) + r"`:(.*?)(?=;\s*`|\||$)", re.MULTILINE)
    for match in segment.finditer(text[start:end]):
        names += QUOTED.findall(match.group(1))
    return names


def task_names(test_class: str) -> list[str]:
    """Los nombres del «Hecho cuando» de cada tarea que filtra la clase, sin las notas del plan que lo siguen."""
    names = []
    for line in (FEATURE / "tasks.md").read_text(encoding="utf-8").splitlines():
        if "Hecho cuando" not in line or f"*{test_class}*" not in line:
            continue
        line = line.split("en el mismo commit")[0]
        names += QUOTED.findall(line)
    return names


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    test_class, test_file = sys.argv[1], Path(sys.argv[2])
    source = normalize(test_file.read_text(encoding="utf-8"))
    wanted = list(dict.fromkeys(normalize(name) for name in plan_names(test_class) + task_names(test_class)))
    missing = [name for name in wanted if f"`{name}`" not in source]
    print(f"{test_class}: {len(wanted)} nombres, {len(wanted) - len(missing)} presentes")
    for name in missing:
        print(f"  falta: {name}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
