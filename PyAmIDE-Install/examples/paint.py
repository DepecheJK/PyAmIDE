# Painting: pencil, line, rectangle, ellipse, eraser, colours, saving an IFF ILBM picture.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import struct
from amigalite import peek_b, peek_l, peek_bytes, poke_l, poke_bytes, alloc_vec, free_vec, MEMF_CLEAR
from amigaui import Window, gfx, message, confirm, choose_file

TOOLS = ["Pencil", "Line", "Box", "Filled", "Oval", "Eraser"]
w = Window("Paint", 520, 190, mouse=True)
depth = peek_b(w.scr + 189)  # Screen.BitMap.Depth
colors = min(16, 1 << depth)
tool, color = 0, 1
start = last = None
TOP, CW, CH = 28, 320, 140


def toolbar():
    for i, t in enumerate(TOOLS):
        w.button(i * 60, 0, 58, 13, t, i == tool)
    for c in range(colors):
        w.rect(c * 20, 15, 18, 11, c)
        w.frame(c * 20, 15, 18, 11, 1)
    w.frame(color * 20 - 1, 14, 20, 13, 2)


def canvas_frame():
    w.frame(0, TOP, CW + 2, CH + 2, 1)


def clear():
    w.rect(1, TOP + 1, CW, CH, 0)


def shape(x1, y1, x2, y2):
    if tool == 1:
        w.line(x1, y1, x2, y2, color)
    elif tool == 2:
        w.frame(min(x1, x2), min(y1, y2), abs(x2 - x1) + 1, abs(y2 - y1) + 1, color)
    elif tool == 3:
        w.rect(min(x1, x2), min(y1, y2), abs(x2 - x1) + 1, abs(y2 - y1) + 1, color)
    elif tool == 4:
        rx, ry = abs(x2 - x1), abs(y2 - y1)
        rx = min(rx, x1 - 1, CW - x1)
        ry = min(ry, y1 - TOP - 1, TOP + CH - y1)
        if rx > 0 and ry > 0:
            w.ellipse(x1, y1, rx, ry, color)


def inside(x, y):
    return max(1, min(CW, x)), max(TOP + 1, min(TOP + CH, y))


@micropython.viper
def c2p(chunky: ptr8, out: ptr8, width: int, planes: int, rowbytes: int):
    x = 0
    while x < width:
        p = chunky[x]
        b = 0
        while b < planes:
            if p & (1 << b):
                i = b * rowbytes + (x >> 3)
                out[i] = out[i] | (128 >> (x & 7))
            b += 1
        x += 1


def read_planes(body, n, rowbytes):
    """Read the canvas (ReadPixelArray8 needs a helper RastPort)."""
    wide = (CW + 15) // 16 * 16
    bm = gfx.AllocBitMap(wide, 1, depth, 0, 0)
    temp = alloc_vec(100, MEMF_CLEAR)
    chunky = alloc_vec(wide * CH + 16, MEMF_CLEAR)
    poke_bytes(temp, peek_bytes(w.rp, 100))
    poke_l(temp, 0)  # no layer
    poke_l(temp + 4, bm)
    gfx.ReadPixelArray8(w.rp, 1, TOP + 1, CW, TOP + CH, chunky, temp)
    view = memoryview(body)
    for y in range(CH):
        c2p(chunky + y * wide, view[y * n * rowbytes:], CW, n, rowbytes)
    gfx.FreeBitMap(bm)
    free_vec(chunky)
    free_vec(temp)


def save():
    path = choose_file("Save an IFF picture", save=True)
    if not path:
        return
    w.title("Saving...")
    n = min(depth, 4)
    cmap = bytearray()
    buf = alloc_vec(12, MEMF_CLEAR)
    cm = peek_l(w.scr + 44 + 4)  # ViewPort.ColorMap
    for c in range(1 << n):
        gfx.GetRGB32(cm, c, 1, buf)
        cmap += bytes((peek_b(buf), peek_b(buf + 4), peek_b(buf + 8)))
    free_vec(buf)
    rowbytes = (CW + 15) // 16 * 2
    body = bytearray(rowbytes * n * CH)
    read_planes(body, n, rowbytes)
    bmhd = struct.pack(">HHhhBBBBHBBhh", CW, CH, 0, 0, n, 0, 0, 0, 0, 10, 11, 320, 256)

    def chunk(k, d):
        return k + struct.pack(">I", len(d)) + d + (b"\0" if len(d) & 1 else b"")

    data = b"ILBM" + chunk(b"BMHD", bmhd) + chunk(b"CMAP", bytes(cmap)) + chunk(b"BODY", bytes(body))
    with open(path, "wb") as f:
        f.write(chunk(b"FORM", data))
    w.title("Paint")
    message("Saved: " + path)


quit_now = False


def stop():
    global quit_now
    quit_now = True


def redraw():
    w.clear()
    toolbar()
    canvas_frame()


w.menu([("File", [("Clear", "N", clear), ("Save IFF...", "S", save), ("Quit", "Q", stop)])])
redraw()
try:
    for kind, a, b in w.events():
        if kind == "close" or quit_now:
            break
        if kind == "menu":
            a()
        elif kind == "resize":
            redraw()
        elif kind == "down":
            if b < 14 and a // 60 < len(TOOLS):
                tool = a // 60
                toolbar()
            elif 15 <= b < 26 and a // 20 < colors:
                color = a // 20
                w.rect(0, 14, colors * 20 + 2, 13, 0)
                toolbar()
            elif TOP < b <= TOP + CH and 0 < a <= CW:
                start = last = (a, b)
                if tool in (0, 5):
                    w.point(a, b, color if tool == 0 else 0)
        elif kind == "move" and start:
            p = inside(a, b)
            if tool == 0:
                w.line(last[0], last[1], p[0], p[1], color)
            elif tool == 5:
                w.rect(max(1, p[0] - 4), max(TOP + 1, p[1] - 3), 8, 6, 0)
            last = p
        elif kind == "up" and start:
            x, y = inside(a, b)
            shape(start[0], start[1], x, y)
            start = None
        if quit_now:
            break
finally:
    w.close()
