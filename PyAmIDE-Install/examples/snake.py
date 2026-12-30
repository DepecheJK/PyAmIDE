# Snake: arrows steer, space starts again.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import random
from amigaui import Window

CELL, COLS, ROWS = 8, 38, 20
w = Window("Snake", COLS * CELL, ROWS * CELL + 12, ticks=True)


def cell(p, pen):
    w.rect(p[0] * CELL + 1, p[1] * CELL + 13, CELL - 1, CELL - 1, pen)


def food_place():
    while True:
        p = (random.getrandbits(16) % COLS, random.getrandbits(16) % ROWS)
        if p not in snake:
            return p


def reset():
    global snake, step, nextstep, food, dead, ticks
    snake = [(10, 10), (9, 10), (8, 10)]
    step = nextstep = (1, 0)
    food, dead, ticks = food_place(), False, 0
    draw()


def draw():
    w.clear()
    w.text(4, 2, "Score: %d%s" % (len(snake) - 3, "   GAME OVER - space" if dead else ""))
    w.line(0, 11, COLS * CELL, 11, 1)
    for p in snake:
        cell(p, 1)
    cell(food, 3)


def move():
    global food, dead, step
    step = nextstep
    head = (snake[0][0] + step[0], snake[0][1] + step[1])
    if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS) or head in snake[:-1]:
        dead = True
        draw()
        return
    snake.insert(0, head)
    cell(head, 1)
    if head == food:
        food = food_place()
        draw()
    else:
        cell(snake.pop(), 0)


KEYS = {0x4C: (0, -1), 0x4D: (0, 1), 0x4F: (-1, 0), 0x4E: (1, 0)}
reset()
try:
    for kind, a, b in w.events():
        if kind == "close":
            break
        if kind == "resize":
            draw()
        elif kind == "raw" and a in KEYS:
            d = KEYS[a]
            if d[0] != -step[0] or d[1] != -step[1]:
                nextstep = d
        elif kind == "key" and a == 32:
            reset()
        elif kind == "tick" and not dead:
            ticks += 1
            if ticks % 2 == 0:
                move()
finally:
    w.close()
