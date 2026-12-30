# JSON viewer as a tree: a click opens and closes a branch, arrows scroll.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import json
from amigaui import Window, ask, message

DEMO = {"device": "gateway-1", "online": True, "sensors": [
    {"name": "temp", "value": 21.5, "unit": "C"}, {"name": "hum", "value": 44, "unit": "%"}],
    "network": {"ip": "192.168.1.50", "port": 1883}}

path = ask("JSON file (empty = sample)", "")
doc = DEMO
if path:
    try:
        with open(path) as f:
            doc = json.loads(f.read())
    except (OSError, ValueError) as e:
        message("Error: %s" % e)
opened, top, shown = {""}, 0, []


def walk(value, name, depth, key):
    if isinstance(value, (dict, list)):
        mark = "-" if key in opened else "+"
        shown.append((depth, "%s %s (%d)" % (mark, name, len(value)), key))
        if key in opened:
            pairs = value.items() if isinstance(value, dict) else enumerate(value)
            for k, v in pairs:
                walk(v, str(k), depth + 1, "%s/%s" % (key, k))
    else:
        shown.append((depth, "  %s: %s" % (name, json.dumps(value)), None))


w = Window("JSON", 420, 160)


def draw():
    shown.clear()
    walk(doc, "document", 0, "")
    w.clear()
    for i, (depth, label, key) in enumerate(shown[top:top + w.size()[1] // 9]):
        w.text(4 + depth * 16, 2 + i * 9, label[:(w.size()[0] - depth * 16) // 8 - 1])


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "down":
            n = top + (b - 2) // 9
            if 0 <= n < len(shown) and shown[n][2] is not None:
                opened.symmetric_difference_update([shown[n][2]])
                draw()
        elif kind == "raw" and a in (0x4C, 0x4D):
            top = max(0, min(len(shown) - 1, top + (3 if a == 0x4D else -3)))
            draw()
        elif kind == "resize":
            draw()
finally:
    w.close()
