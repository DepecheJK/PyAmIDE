# Calendar: left/right arrows change the month, up/down the year.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import time
from amigaui import Window

NAMES = ["January", "February", "March", "April", "May", "June", "July", "August",
         "September", "October", "November", "December"]
now = time.localtime()
year, month = now[0], now[1]
w = Window("Calendar", 244, 90)


def days(y, m):
    if m == 2:
        return 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def weekday(y, m, d):  # 0 = Monday (Sakamoto's formula)
    t = (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)
    y -= m < 3
    return (y + y // 4 - y // 100 + y // 400 + t[m - 1] + d - 1) % 7


def draw():
    w.clear()
    w.text(8, 3, "< %s %d >" % (NAMES[month - 1], year))
    w.text(8, 16, "Mo  Tu  We  Th  Fr  Sa  Su", 2)
    pos = weekday(year, month, 1)
    for d in range(1, days(year, month) + 1):
        today = (year, month, d) == (now[0], now[1], now[2])
        w.text(8 + pos % 7 * 32, 28 + pos // 7 * 10, "%2d" % d, 2 if today else 1, 3 if today else 0)
        pos += 1


draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "raw" and a in (0x4E, 0x4F, 0x4C, 0x4D):
            if a == 0x4C:
                year += 1
            elif a == 0x4D:
                year -= 1
            else:
                month += 1 if a == 0x4E else -1
                if month == 0:
                    year, month = year - 1, 12
                elif month == 13:
                    year, month = year + 1, 1
            draw()
        elif kind == "down" and b < 14:
            month += 1 if a > 100 else -1
            if month == 0:
                year, month = year - 1, 12
            elif month == 13:
                year, month = year + 1, 1
            draw()
        elif kind == "resize":
            draw()
finally:
    w.close()
