# Zone thermostat (floor heating): setpoints, hysteresis, valve states. Simulated data.
# Click a zone to select it, + and - change its setpoint.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import random
from amigaui import Window

HYST = 0.3
zones = [["lounge", 21.0, 19.8], ["kitchen", 20.0, 20.4], ["bedroom", 18.5, 18.0], ["bathroom", 23.0, 21.5],
         ["study", 20.5, 20.5], ["hall", 19.0, 19.6]]
valves = [False] * len(zones)
selected, ticks = 0, 0
w = Window("Thermostat", 420, 100, ticks=True)


def control(current, target, on):
    if current < target - HYST:
        return True
    if current > target + HYST:
        return False
    return on


def step():
    for i, z in enumerate(zones):
        valves[i] = control(z[2], z[1], valves[i])
        z[2] += (0.1 if valves[i] else -0.05) + (random.getrandbits(8) % 3 - 1) * 0.02


def draw():
    w.clear()
    w.text(4, 2, "Zone         Target  Now    Valve", 2)
    for i, (name, target, current) in enumerate(zones):
        y = 14 + i * 10
        on = i == selected
        w.text(4, y, "%-12s %5.1f  %5.1f   %s" % (name, target, current, "HEAT" if valves[i] else "closed"),
               2 if on else 1, 3 if on else 0)
    w.text(4, 14 + len(zones) * 10 + 4, "Zones heating: %d of %d" % (sum(valves), len(zones)))


step()
draw()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "tick":
            ticks += 1
            if ticks % 10:
                continue
            step()
        elif kind == "down" and 14 <= b < 14 + len(zones) * 10:
            selected = (b - 14) // 10
        elif kind == "key" and a in (43, 61):
            zones[selected][1] += 0.5
        elif kind == "key" and a == 45:
            zones[selected][1] -= 0.5
        elif kind != "resize":
            continue
        draw()
finally:
    w.close()
