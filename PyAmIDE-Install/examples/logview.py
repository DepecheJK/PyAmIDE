# Log viewer: / filters lines, R reloads, arrows scroll.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
from amigaui import Window, ask

path = ask("Log file (empty = sample)", "")
word, top = "", 0
DEMO = ["12:00:01 INFO  gateway start", "12:00:05 INFO  connected to broker", "12:01:10 WARN  weak signal",
        "12:02:00 ERROR no reply from sensor T3", "12:02:30 INFO  sensor T3 is back"]


def load():
    if not path:
        return DEMO
    try:
        with open(path) as f:
            keep = []
            for line in f:
                keep.append(line.rstrip("\r\n"))
                if len(keep) > 500:
                    keep.pop(0)
        return keep
    except OSError as e:
        return ["Error: %s" % e]


lines = load()
w = Window("Log", 560, 160)


def view():
    return [x for x in lines if word.lower() in x.lower()]


def draw():
    w.clear()
    found = view()
    w.text(4, 2, "Lines: %d   filter: %s   (/ filter, R reload)" % (len(found), word or "-"), 2)
    for i, x in enumerate(found[top:top + (w.size()[1] - 14) // 9]):
        pen = 3 if "ERR" in x else 2 if "WARN" in x else 1
        w.text(4, 14 + i * 9, x[:w.size()[0] // 8 - 1], pen)


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "raw" and a in (0x4C, 0x4D):
            top = max(0, min(max(0, len(view()) - 1), top + (3 if a == 0x4D else -3)))
        elif kind == "key" and a == ord("/"):
            word, top = ask("Show lines containing", word) or "", 0
        elif kind == "key" and chr(a).lower() == "r":
            lines = load()
        elif kind != "resize":
            continue
        draw()
finally:
    w.close()
