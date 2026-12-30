# Viewer for IFF ILBM pictures (including the ones from paint.py).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import struct
from amigaui import Window, gfx, message, choose_file
from amigalite import peek_b, peek_l


def load(path):
    with open(path, "rb") as f:
        head = f.read(12)
        if head[:4] != b"FORM" or head[8:] != b"ILBM":
            raise ValueError("this is not an ILBM")
        bm = cmap = body = None
        while body is None:
            h = f.read(8)
            if len(h) < 8:
                break
            n = struct.unpack(">I", h[4:])[0]
            d = f.read(n + (n & 1))[:n]
            if h[:4] == b"BMHD":
                bm = struct.unpack(">HHhhBBBB", d[:12])
            elif h[:4] == b"CMAP":
                cmap = d
            elif h[:4] == b"BODY":
                body = d
    if not (bm and body and cmap):
        raise ValueError("incomplete file")
    return bm, cmap, body


def rows(bm, body):
    width, height, planes, mask, comp = bm[0], bm[1], bm[4], bm[5], bm[6]
    rb = (width + 15) // 16 * 2
    pos = 0
    total = planes + (1 if mask == 1 else 0)
    for y in range(height):
        lines = []
        for p in range(total):
            if not comp:
                line = body[pos:pos + rb]
                pos += rb
            else:  # ByteRun1
                line = bytearray()
                while len(line) < rb:
                    c = body[pos]
                    pos += 1
                    if c < 128:
                        line += body[pos:pos + c + 1]
                        pos += c + 1
                    elif c > 128:
                        line += body[pos:pos + 1] * (257 - c)
                        pos += 1
            lines.append(line)
        yield y, lines[:planes]


path = choose_file("Choose an IFF picture")
if path:
    try:
        bm, cmap, body = load(path)
    except (OSError, ValueError) as e:
        message("Error: %s" % e)
    else:
        width, height = bm[0], bm[1]
        w = Window("Picture %dx%d" % (width, height), width, height)
        cm = peek_l(w.scr + 48)
        pens = {}

        def pen(i):
            if i not in pens:
                r, g, b = cmap[i * 3:i * 3 + 3] if i * 3 + 2 < len(cmap) else (0, 0, 0)
                pens[i] = gfx.ObtainBestPenA(cm, r * 0x1010101, g * 0x1010101, b * 0x1010101, 0)
            return pens[i]

        def draw():
            W, H = w.size()
            for y, planes in rows(bm, body):
                if y >= H:
                    break
                start, prev = 0, None
                for x in range(min(width, W) + 1):
                    v = 0
                    if x < min(width, W):
                        for b, line in enumerate(planes):
                            if line[x >> 3] & (128 >> (x & 7)):
                                v |= 1 << b
                    else:
                        v = -1
                    if v != prev:
                        if prev is not None:
                            w.rect(start, y, x - start, 1, pen(prev))
                        start, prev = x, v

        try:
            draw()
            for kind, a, b in w.events():
                if kind == "close" or (kind == "key" and a == 27):
                    break
                if kind == "resize":
                    draw()
        finally:
            for p in pens.values():
                gfx.ReleasePen(cm, p)
            w.close()
