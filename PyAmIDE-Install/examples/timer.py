# Stopwatch and timer (e.g. 25 minutes of work - the pomodoro technique).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import time
from amigaui import Window, gfx, intu, ask, message

w = Window("Stopwatch and timer", 300, 70, ticks=True)
running, acc, t0, limit = False, 0, 0, 0
BUTTONS = ["Start/Stop", "Reset", "Timer"]


def elapsed():
    return acc + (time.ticks_diff(time.ticks_ms(), t0) if running else 0)


def show():
    ms = elapsed()
    if limit:
        ms = max(0, limit - ms)
    s = ms // 1000
    w.text(96, 12, "%02d:%02d:%02d.%d" % (s // 3600, s // 60 % 60, s % 60, ms % 1000 // 100), 2, 0)


def draw():
    w.clear()
    for i, b in enumerate(BUTTONS):
        w.button(6 + i * 98, 40, 92, 18, b)
    show()


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "tick" and running:
            show()
            if limit and elapsed() >= limit:
                running, acc = False, limit
                show()
                intu.DisplayBeep(0)
                message("Time is up!")
        elif kind == "down" and 40 <= b < 58:
            n = min(2, max(0, (a - 6) // 98))
            if n == 0:
                acc = elapsed()
                running = not running
                t0 = time.ticks_ms()
            elif n == 1:
                running, acc, limit = False, 0, 0
            else:
                m = ask("How many minutes?", "25")
                if m and m.isdigit():
                    running, acc, limit, t0 = True, 0, int(m) * 60000, time.ticks_ms()
            draw()
finally:
    w.close()
