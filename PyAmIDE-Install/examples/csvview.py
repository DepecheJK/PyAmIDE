# CSV table viewer: arrows scroll, S sorts by the leftmost visible column.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
from amigaui import Window, ask, message

DEMO = ["sensor;room;temperature;humidity", "T1;lounge;21.5;44", "T2;kitchen;23.0;51",
        "T3;bedroom;19.0;48", "T4;bathroom;24.5;70", "T5;garage;9.5;60"]


def parse(lines):
    lines = [x.rstrip("\r\n") for x in lines if x.strip()]
    sep = ";" if lines and ";" in lines[0] else ","
    return [x.split(sep) for x in lines]


def number(s):
    try:
        return (0, float(s), "")
    except ValueError:
        return (1, 0.0, s.lower())


path = ask("CSV file (empty = sample)", "")
try:
    if path:
        with open(path) as f:
            rows = parse(f.readlines(16000))
    else:
        rows = parse(DEMO)
except OSError as e:
    message("Error: %s" % e)
    rows = parse(DEMO)
if not rows:
    rows = [["(empty file)"]]
head, data = rows[0], rows[1:]
cols = max(len(r) for r in rows)
width = [min(20, max(len(r[i]) for r in rows if i < len(r))) for i in range(cols)]
top, left = 0, 0
w = Window("CSV table", 500, 150)


def line(r):
    out = ""
    for i in range(left, cols):
        v = r[i][:width[i]] if i < len(r) else ""
        out += v + " " * (width[i] - len(v) + 2)
    return out[:w.size()[0] // 8 - 1]


def draw():
    w.clear()
    w.text(4, 2, line(head), 2)
    w.line(0, 12, w.size()[0], 12, 1)
    for k, r in enumerate(data[top:top + (w.size()[1] - 16) // 9]):
        w.text(4, 16 + k * 9, line(r))


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "raw" and a in (0x4C, 0x4D):
            top = max(0, min(max(0, len(data) - 1), top + (1 if a == 0x4D else -1)))
            draw()
        elif kind == "raw" and a in (0x4E, 0x4F):
            left = max(0, min(cols - 1, left + (1 if a == 0x4E else -1)))
            draw()
        elif kind == "key" and chr(a).lower() == "s":
            data.sort(key=lambda r: number(r[left] if left < len(r) else ""))
            draw()
        elif kind == "resize":
            draw()
finally:
    w.close()
