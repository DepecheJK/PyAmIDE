# Text editor with the basics: file, find/replace, word wrap, statistics.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import time
from amigaui import Window, ask, message, confirm, choose_file

lines = [""]
row = col = top = 0
name = None
dirty = False
wrap = True
w = Window("Editor", 600, 200)


def cols():
    return max(10, w.size()[0] // 8 - 1)


def rows():
    return max(3, (w.size()[1] - 12) // 9)


def status():
    W, H = w.size()
    w.rect(0, H - 11, W, 11, 3)
    w.text(4, H - 10, ("%s%s  line %d/%d  col %d" % (name or "(no name)", "*" if dirty else "",
           row + 1, len(lines), col + 1))[:cols()], 2, 3)


def line(i):
    y = (i - top) * 9
    w.rect(0, y, w.size()[0], 9, 0)
    if i < len(lines):
        off = max(0, col - cols() + 1) if i == row else 0
        w.text(2, y + 1, lines[i][off:off + cols()])
        if i == row:
            c = col - off
            w.text(2 + c * 8, y + 1, lines[i][col] if col < len(lines[i]) else " ", 0, 1)


def draw():
    global top
    top = min(top, row)
    if row >= top + rows():
        top = row - rows() + 1
    w.clear()
    for i in range(top, min(top + rows(), len(lines))):
        line(i)
    status()


def do_wrap():
    """Word wrap at the right edge."""
    global row, col
    limit = cols() - 1
    if not wrap or len(lines[row]) <= limit:
        return False
    s = lines[row]
    cut = s.rfind(" ", 0, limit)
    if cut < 1:
        return False
    lines[row] = s[:cut]
    lines.insert(row + 1, s[cut + 1:])
    if col > cut:
        row += 1
        col -= cut + 1
    return True


def discard_ok():
    return not dirty or confirm("Discard unsaved changes?")


def new():
    global lines, row, col, name, dirty
    if discard_ok():
        lines, row, col, name, dirty = [""], 0, 0, None, False


def load():
    global lines, row, col, name, dirty
    if not discard_ok():
        return
    p = choose_file("Open a text")
    if p:
        try:
            with open(p) as f:
                lines = f.read().replace("\r", "").replace("\t", "    ").split("\n")
            row, col, name, dirty = 0, 0, p, False
        except (OSError, UnicodeError) as e:
            message("Cannot open: %s" % e)


def save(as_new=False):
    global name, dirty
    p = name
    if as_new or not p:
        p = choose_file("Save as", save=True)
    if p:
        try:
            with open(p, "w") as f:
                f.write("\n".join(lines))
            name, dirty = p, False
        except OSError as e:
            message("Write error: %s" % e)


def find():
    global row, col, last
    s = ask("Find", last)
    if s:
        last = s
        for k in range(len(lines) + 1):
            i = (row + k) % len(lines)
            j = lines[i].find(s, col + 1 if k == 0 else 0)
            if j >= 0:
                row, col = i, j
                return
        message("Not found")


def replace():
    global dirty, col
    a = ask("Replace: what", last)
    if not a:
        return
    b = ask("Replace with")
    if b is None:
        return
    n = 0
    for i in range(len(lines)):
        n += lines[i].count(a)
        lines[i] = lines[i].replace(a, b)
    dirty = dirty or n > 0
    col = min(col, len(lines[row]))
    message("Replaced: %d" % n)


def stats():
    text = " ".join(lines)
    message("Words: %d\nCharacters: %d\nLines: %d" % (len(text.split()), sum(len(x) for x in lines), len(lines)))


def insert(s):
    global col, dirty
    lines[row] = lines[row][:col] + s + lines[row][col:]
    col += len(s)
    dirty = True


def date():
    t = time.localtime()
    insert("%04d-%02d-%02d %02d:%02d" % t[:5])


def toggle_wrap():
    global wrap
    wrap = not wrap
    message("Word wrap: " + ("on" if wrap else "off"))


last = ""
quit_now = False


def stop():
    global quit_now
    quit_now = discard_ok()


w.menu([("File", [("New", "N", new), ("Open...", "O", load), ("Save", "S", save),
                  ("Save as...", "A", lambda: save(True)), None, ("Quit", "Q", stop)]),
        ("Tools", [("Find...", "F", find), ("Replace...", "R", replace), ("Insert date", "D", date),
                       ("Word wrap", "W", toggle_wrap), ("Statistics", "I", stats)])])
draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            stop()
        elif kind == "menu":
            a()
            draw()
        elif kind == "resize":
            draw()
        elif kind == "down":
            row = min(len(lines) - 1, top + max(0, b) // 9)
            col = min(len(lines[row]), max(0, a - 2) // 8)
            draw()
        elif kind == "key":
            old = row
            if a == 13:
                lines.insert(row + 1, lines[row][col:])
                lines[row] = lines[row][:col]
                row, col, dirty = row + 1, 0, True
                draw()
            elif a == 8 or a == 127:
                if a == 8 and col:
                    col -= 1
                    lines[row] = lines[row][:col] + lines[row][col + 1:]
                elif a == 8 and row:
                    col = len(lines[row - 1])
                    lines[row - 1] += lines.pop(row)
                    row -= 1
                elif a == 127 and col < len(lines[row]):
                    lines[row] = lines[row][:col] + lines[row][col + 1:]
                elif a == 127 and row + 1 < len(lines):
                    lines[row] += lines.pop(row + 1)
                dirty = True
                draw()
            elif 32 <= a < 127:
                insert(chr(a))
                if do_wrap():
                    draw()
                else:
                    line(row)
                    status()
        elif kind == "raw":
            if a == 0x4C:
                row = max(0, row - 1)
            elif a == 0x4D:
                row = min(len(lines) - 1, row + 1)
            elif a == 0x4F:
                col = max(0, col - 1)
            elif a == 0x4E:
                col = col + 1
            else:
                continue
            col = min(col, len(lines[row]))
            draw()
        if quit_now:
            break
finally:
    w.close()
