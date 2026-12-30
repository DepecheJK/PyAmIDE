# Analogue and digital clock, scales with the window.
# The face is drawn once; every second only the hands change (fast on a stock A1200).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import math, time
from amigaui import Window

w = Window("Clock", 160, 140, ticks=True)
shown = None
old = []  # hands on screen: (cx, cy, x, y)


def face():
    W, H = w.size()
    cx, cy = W // 2, (H - 12) // 2
    rx, ry = max(8, W // 2 - 8), max(8, (H - 12) // 2 - 4)
    w.clear()
    for i in range(12):
        a = i * math.pi / 6
        w.rect(cx + int(math.sin(a) * rx) - 1, cy - int(math.cos(a) * ry) - 1, 3, 2, 1)
    old.clear()
    return cx, cy, rx, ry


def hands(t):
    cx, cy, rx, ry = geometry
    new = []
    for turn, size in (((t[3] % 12 + t[4] / 60) / 12, 0.5), (t[4] / 60, 0.75), (t[5] / 60, 0.85)):
        a = turn * 2 * math.pi
        new.append((cx, cy, cx + int(math.sin(a) * rx * size), cy - int(math.cos(a) * ry * size)))
    for line in old:
        w.line(*line, 0)
    for pen, line in enumerate(new, 1):
        w.line(*line, pen)
    old[:] = new
    w.text(cx - 32, w.size()[1] - 10, "%02d:%02d:%02d" % t[3:6])


try:
    geometry = face()
    hands(time.localtime())
    for kind, a, b in w.events():
        if kind == "close":
            break
        t = time.localtime()
        if kind == "resize":
            geometry = face()
            hands(t)
        elif kind == "tick" and t[5] != shown:
            shown = t[5]
            hands(t)
finally:
    w.close()
