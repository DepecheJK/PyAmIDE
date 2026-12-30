# File manager: browse, copy, rename, delete, new drawer.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import os
from amigaui import Window, ask, message, confirm

path = "SYS:"
items, sel, top = [], 0, 0
w = Window("Files", 440, 190)
BUTTONS = ["Up", "Go...", "Copy", "Rename", "Delete", "New"]


def join(a, b):
    return a + b if a.endswith(":") or a.endswith("/") else a + "/" + b


def scan():
    global items, sel, top
    found = []
    try:
        for n in os.listdir(path):
            st = os.stat(join(path, n))
            found.append((not st[0] & 0x4000, n.lower(), n, st[6]))
    except OSError as e:
        message("Error: %s" % e)
    items, sel, top = sorted(found), 0, 0


def rows():
    return max(1, (w.size()[1] - 30) // 9)


def draw():
    global top
    top = min(top, sel)
    if sel >= top + rows():
        top = sel - rows() + 1
    w.clear()
    for i, b in enumerate(BUTTONS):
        w.button(i * 72 + 2, 2, 68, 13, b)
    w.text(4, 18, path[-50:], 2)
    cols = w.size()[0] // 8 - 1
    for k, it in enumerate(items[top:top + rows()]):
        on = k + top == sel
        label = "%-36s %9s" % (it[2][:36], it[3] if it[0] else "(drawer)")
        w.text(4, 29 + k * 9, label[:cols], 2 if on else 1, 3 if on else 0)


def current():
    return join(path, items[sel][2]) if items else None


def copy(src, dst):
    with open(src, "rb") as a, open(dst, "wb") as b:
        while True:
            d = a.read(4096)
            if not d:
                break
            b.write(d)


def up():
    global path
    p = path.rstrip("/")
    i = max(p.rfind("/"), p.rfind(":"))
    if i >= 0:
        path = p[:i + 1] if p[i] == ":" else p[:i]


def action(n):
    global path
    try:
        if n == 0:
            up()
        elif n == 1:
            p = ask("Path", path)
            if p:
                path = p
        elif n == 2 and items and items[sel][0]:
            d = ask("Copy to (full path)", current())
            if d and d != current():
                copy(current(), d)
        elif n == 3 and items:
            d = ask("New name", items[sel][2])
            if d:
                os.rename(current(), join(path, d))
        elif n == 4 and items:
            if confirm("Delete %s ?" % items[sel][2]):
                if items[sel][0]:
                    os.remove(current())
                else:
                    os.rmdir(current())
        elif n == 5:
            d = ask("Name of the new drawer")
            if d:
                os.mkdir(join(path, d))
    except OSError as e:
        message("Error: %s" % e)
    scan()
    draw()


scan()
draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "down":
            if b < 15 and a // 72 < len(BUTTONS):
                action(a // 72)
            elif b >= 28 and top + (b - 28) // 9 < len(items):
                n = top + (b - 28) // 9
                if n == sel and not items[sel][0]:
                    path = current()
                    scan()
                sel = n
                draw()
        elif kind == "raw" and a in (0x4C, 0x4D) and items:
            sel = max(0, min(len(items) - 1, sel + (1 if a == 0x4D else -1)))
            draw()
        elif kind == "key" and a == 13 and items and not items[sel][0]:
            path = current()
            scan()
            draw()
        elif kind == "key" and a == 8:
            action(0)
finally:
    w.close()
