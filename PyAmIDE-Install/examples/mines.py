# Minesweeper: click uncovers a field, F toggles flag mode, N new game.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import random
from amigaui import Window

COLS, ROWS, MINES, C = 16, 10, 24, 14
w = Window("Mines", COLS * C + 4, ROWS * C + 16)


def around(x, y):
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dx or dy) and 0 <= x + dx < COLS and 0 <= y + dy < ROWS:
                yield x + dx, y + dy


def new():
    global mines, seen, flags, state, flag_mode
    mines, seen, flags, state, flag_mode = set(), set(), set(), "", False
    draw()


def lay(safe):
    free = [(x, y) for y in range(ROWS) for x in range(COLS) if (x, y) != safe]
    while len(mines) < MINES:
        mines.add(free.pop(random.getrandbits(16) % len(free)))


def open_field(p):
    global state
    if p in flags or p in seen:
        return
    if not mines:
        lay(p)
    if p in mines:
        state = "BOOM! N = new game"
        return
    todo = [p]
    while todo:
        q = todo.pop()
        if q in seen:
            continue
        seen.add(q)
        near = list(around(*q))
        if not any(n in mines for n in near):
            todo += [n for n in near if n not in seen and n not in flags]
    if len(seen) == COLS * ROWS - MINES:
        state = "You win! N = new game"


def draw():
    w.clear()
    w.text(4, 3, state or "Mines: %d   F: %s" % (MINES - len(flags), "FLAG" if flag_mode else "uncover"))
    for y in range(ROWS):
        for x in range(COLS):
            px, py = 2 + x * C, 14 + y * C
            if (x, y) in seen:
                w.frame(px, py, C, C, 1)
                n = sum(1 for q in around(x, y) if q in mines)
                if n:
                    w.text(px + 3, py + 3, str(n))
            else:
                w.button(px, py, C, C, "")
                if (x, y) in flags:
                    w.text(px + 3, py + 3, "F", 3)
            if state and (x, y) in mines:
                w.text(px + 3, py + 3, "*")


new()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "key" and chr(a).lower() == "n":
            new()
        elif kind == "key" and chr(a).lower() == "f":
            flag_mode = not flag_mode
            draw()
        elif kind == "down" and not state:
            p = ((a - 2) // C, (b - 14) // C)
            if 0 <= p[0] < COLS and 0 <= p[1] < ROWS:
                if flag_mode and p not in seen:
                    flags.symmetric_difference_update([p])
                else:
                    open_field(p)
                draw()
finally:
    w.close()
