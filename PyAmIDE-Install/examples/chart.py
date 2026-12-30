# Bar chart from a CSV file (rows: name;value).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
from amigaui import Window, message, choose_file

data = [("Jan", 12), ("Feb", 18), ("Mar", 9), ("Apr", 25), ("May", 31), ("Jun", 22)]


def load(path):
    out = []
    with open(path) as f:
        for line in f:
            p = line.replace(",", ";").strip().split(";")
            if len(p) >= 2:
                try:
                    out.append((p[0], float(p[1])))
                except ValueError:
                    pass
    return out


w = Window("Chart", 480, 180)


def draw():
    W, H = w.size()
    w.clear()
    top = max([v for _, v in data] + [1])
    step = max(1, (W - 20) // max(1, len(data)))
    for i, (name, v) in enumerate(data):
        h = int(max(0, v) * (H - 36) / top)
        x = 10 + i * step
        w.rect(x + 2, H - 14 - h, step - 4, h, 3)
        w.text(x + 2, H - 10, name[:max(1, step // 8)])
        w.text(x + 2, max(2, H - 24 - h), ("%g" % v)[:max(1, step // 8)])
    w.line(6, H - 13, W - 6, H - 13, 1)


def open_csv():
    global data
    p = choose_file("Choose a CSV file")
    if p:
        try:
            d = load(p)
            if d:
                data = d[:40]
            else:
                message("No name;value data")
        except OSError as e:
            message("Error: %s" % e)


quit_now = False


def stop():
    global quit_now
    quit_now = True


w.menu([("File", [("Open CSV...", "O", open_csv), ("Quit", "Q", stop)])])
draw()
try:
    for kind, a, b in w.events():
        if kind == "menu":
            a()
            draw()
        elif kind == "resize":
            draw()
        if kind == "close" or quit_now:
            break
finally:
    w.close()
