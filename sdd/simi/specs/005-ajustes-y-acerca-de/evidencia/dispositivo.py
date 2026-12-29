"""Ayudas comunes de los scripts de evidencia de la 005 (copia de la 004): adb, capturas y toques por texto con uiautomator."""

import os
import re
import subprocess
import time
import xml.etree.ElementTree as ET

APP = "com.makisimi.app.dev"
ACTIVITY = f"{APP}/com.makisimi.app.MainActivity"
ENV = dict(os.environ, MSYS_NO_PATHCONV="1")


class Device:
    def __init__(self, serial):
        self.serial = serial

    def shell(self, command, check=False):
        out = subprocess.run(["adb", "-s", self.serial, "shell", command], capture_output=True, text=True, env=ENV,
                             encoding="utf-8", errors="replace")
        if check and out.returncode != 0:
            raise RuntimeError(out.stderr)
        return out.stdout.strip()

    def screencap(self, path):
        with open(path, "wb") as f:
            subprocess.run(["adb", "-s", self.serial, "exec-out", "screencap", "-p"], stdout=f, check=True)
        return path

    def cold_start(self):
        self.shell(f"am force-stop {APP}")
        return self.shell(f"am start -W -n {ACTIVITY}")

    def nodes(self):
        for _ in range(5):
            raw = self.shell("uiautomator dump /sdcard/ui.xml >/dev/null && cat /sdcard/ui.xml")
            start = raw.find("<?xml")
            if start >= 0:
                try:
                    return list(ET.fromstring(raw[start:]).iter("node"))
                except ET.ParseError:
                    pass
            time.sleep(1)
        return []

    @staticmethod
    def center(node):
        x1, y1, x2, y2 = map(int, re.findall(r"\d+", node.get("bounds")))
        return (x1 + x2) // 2, (y1 + y2) // 2

    def find(self, text, exact=False, timeout=10):
        deadline = time.time() + timeout
        while time.time() < deadline:
            for node in self.nodes():
                for attr in ("text", "content-desc"):
                    value = node.get(attr) or ""
                    if (value == text) if exact else (text in value):
                        return node
            time.sleep(0.5)
        return None

    def tap_text(self, text, exact=False, timeout=10):
        node = self.find(text, exact, timeout)
        if node is None:
            raise RuntimeError(f"No encuentro «{text}» en pantalla")
        self.tap(*self.center(node))
        return node

    def tap(self, x, y):
        self.shell(f"input tap {x} {y}")

    def swipe(self, x1, y1, x2, y2, ms=300):
        self.shell(f"input swipe {x1} {y1} {x2} {y2} {ms}")

    def scroll_to(self, text, attempts=8):
        for _ in range(attempts):
            node = self.find(text, timeout=2)
            if node is not None:
                return node
            self.swipe(540, 1700, 540, 1100, 400)
        raise RuntimeError(f"No llego a «{text}» desplazando")

    def prefs(self):
        return self.shell(f"run-as {APP} strings files/datastore/user_preferences.preferences_pb")
