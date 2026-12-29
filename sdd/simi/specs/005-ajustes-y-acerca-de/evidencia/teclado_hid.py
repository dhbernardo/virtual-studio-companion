"""Teclado HID virtual (herramienta `hid` de Android sobre /dev/uhid) para manejar TalkBack con sus atajos.

Uso: python teclado_hid.py <paso> [<paso> ...]   con pasos: next, prev, click, wait:<ms>, key:<mod>:<usage>
Atajos de TalkBack (mapa por defecto, modificador Alt): Alt+→ siguiente, Alt+← anterior, Alt+Intro pulsar.
"""
import json
import os
import subprocess
import sys

SERIAL = "ZT322JPN6C"
ENV = dict(os.environ, MSYS_NO_PATHCONV="1")
DESCRIPTOR = [0x05, 0x01, 0x09, 0x06, 0xA1, 0x01, 0x05, 0x07, 0x19, 0xE0, 0x29, 0xE7, 0x15, 0x00, 0x25, 0x01, 0x75,
              0x01, 0x95, 0x08, 0x81, 0x02, 0x95, 0x01, 0x75, 0x08, 0x81, 0x01, 0x95, 0x05, 0x75, 0x01, 0x05, 0x08,
              0x19, 0x01, 0x29, 0x05, 0x91, 0x02, 0x95, 0x01, 0x75, 0x03, 0x91, 0x01, 0x95, 0x06, 0x75, 0x08, 0x15,
              0x00, 0x25, 0x65, 0x05, 0x07, 0x19, 0x00, 0x29, 0x65, 0x81, 0x00, 0xC0]
ALT = 0x04
RIGHT, LEFT, ENTER = 0x4F, 0x50, 0x28


def commands(steps, gap):
    out = [{"id": 1, "command": "register", "name": "Maki evidencia teclado", "vid": 0x18D1, "pid": 0x4F4B,
            "bus": "usb", "descriptor": DESCRIPTOR},
           {"id": 1, "command": "delay", "duration": 2500}]

    def press(mod, usage):
        out.extend([
            {"id": 1, "command": "report", "report": [mod, 0, 0, 0, 0, 0, 0, 0]},
            {"id": 1, "command": "delay", "duration": 60},
            {"id": 1, "command": "report", "report": [mod, 0, usage, 0, 0, 0, 0, 0]},
            {"id": 1, "command": "delay", "duration": 60},
            {"id": 1, "command": "report", "report": [mod, 0, 0, 0, 0, 0, 0, 0]},
            {"id": 1, "command": "delay", "duration": 60},
            {"id": 1, "command": "report", "report": [0, 0, 0, 0, 0, 0, 0, 0]},
            {"id": 1, "command": "delay", "duration": gap},
        ])

    for s in steps:
        if s == "next":
            press(ALT, RIGHT)
        elif s == "prev":
            press(ALT, LEFT)
        elif s == "click":
            press(ALT, ENTER)
        elif s.startswith("wait:"):
            out.append({"id": 1, "command": "delay", "duration": int(s[5:])})
        elif s.startswith("key:"):
            _, mod, usage = s.split(":")
            press(int(mod, 16), int(usage, 16))
    out.append({"id": 1, "command": "delay", "duration": 500})
    return out


def run(steps, gap=1600):
    data = "\n".join(json.dumps(c) for c in commands(steps, gap)) + "\n"
    subprocess.run(["adb", "-s", SERIAL, "shell", "hid", "-"], input=data, text=True, env=ENV,
                   capture_output=True)


if __name__ == "__main__":
    run(sys.argv[1:])
