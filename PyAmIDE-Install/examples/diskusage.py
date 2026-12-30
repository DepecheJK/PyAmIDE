# Disk usage: bars for drawers and files, a click enters a drawer.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import os
from amigaui import Window, ask, message


def join(a, b):
    return a + b if a.endswith(":") or a.endswith("/") else a + "/" + b


def size_of(path, depth=0):
    try:
        st = os.stat(path)
        if not st[0] & 0x4000:
            return st[6]
        if depth > 6:
            return 0
        return sum(size_of(join(path, n), depth + 1) for n in os.listdir(path))
    except OSError:
        return 0


path = ask("Drawer to examine", "PROGDIR:") or "PROGDIR:"
w = Window("Disk usage", 480, 160)
items, history = [], []


def scan():
    global items
    w.clear()
    w.text(4, 2, "Counting...")
    try:
        items = [(size_of(join(path, n)), n) for n in os.listdir(path)]
    except OSError as e:
        message("Error: %s" % e)
        items = []
    items.sort(reverse=True)


def draw():
    w.clear()
    total = sum(s for s, n in items)
    w.text(4, 2, ("%s  total %d KB  (click here = back)" % (path, total // 1024))[:w.size()[0] // 8 - 1], 2)
    big = items[0][0] if items and items[0][0] else 1
    bar = w.size()[0] - 260
    for i, (s, n) in enumerate(items[:(w.size()[1] - 14) // 10]):
        y = 14 + i * 10
        w.text(4, y, n[:20])
        w.rect(170, y, max(1, bar * s // big), 7, 3)
        w.text(w.size()[0] - 80, y, "%6d KB" % (s // 1024))


scan()
draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "down":
            if b < 12 and history:
                path = history.pop()
            elif b >= 14 and (b - 14) // 10 < len(items):
                new = join(path, items[(b - 14) // 10][1])
                try:
                    os.listdir(new)
                except OSError:
                    continue
                history.append(path)
                path = new
            else:
                continue
            scan()
            draw()
finally:
    w.close()
