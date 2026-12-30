# Calculator in a window (mouse or keyboard).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import math
from amigaui import Window

KEYS = ["C", "(", ")", "/", "7", "8", "9", "*", "4", "5", "6", "-", "1", "2", "3", "+", "0", ".", "sqr", "="]
w = Window("Calculator", 192, 132)
expr = ""


def draw():
    w.clear()
    w.rect(4, 4, 180, 14, 2)
    w.text(8, 7, expr[-21:], 1, 2)
    for i, k in enumerate(KEYS):
        w.button(4 + i % 4 * 46, 24 + i // 4 * 21, 42, 18, k)


def press(k):
    global expr
    if k == "C":
        expr = ""
    elif k in ("=", "sqr"):
        try:
            if any(c not in "0123456789.+-*/() e" for c in expr):
                expr = ""
            v = eval(expr)
            if k == "sqr":
                v = math.sqrt(v)
            expr = str(int(v)) if v == int(v) else str(v)
        except Exception:
            expr = "Error"
    else:
        expr = ("" if expr == "Error" else expr) + k
    draw()


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "down" and b >= 24:
            i = (b - 24) // 21 * 4 + min(3, (a - 4) // 46)
            if 0 <= i < len(KEYS):
                press(KEYS[i])
        elif kind == "key":
            if a == 27:
                break
            if a == 13:
                press("=")
            elif a == 8:
                expr = expr[:-1]
                draw()
            elif chr(a) in KEYS:
                press(chr(a).upper())
finally:
    w.close()
