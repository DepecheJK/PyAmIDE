# Hex view of a file (arrows scroll).
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
from amigaui import Window, message, choose_file

path = choose_file("Choose a file")
if path:
    w = Window("Hex: " + path[-30:], 608, 170)
    offset = 0

    def draw():
        rows = max(1, w.size()[1] // 9)
        w.clear()
        with open(path, "rb") as f:
            f.seek(offset)
            for r in range(rows):
                d = f.read(16)
                if not d:
                    break
                hexa = " ".join("%02x" % c for c in d)
                text = "".join(chr(c) if 32 <= c < 127 else "." for c in d)
                w.text(4, r * 9 + 1, "%06x  %-47s  %s" % (offset + r * 16, hexa, text))
        return rows

    try:
        rows = draw()
        for kind, a, b in w.events():
            if kind == "close" or (kind == "key" and a == 27):
                break
            if kind == "raw" and a in (0x4C, 0x4D, 0x4E, 0x4F):
                step = {0x4C: -16, 0x4D: 16, 0x4F: -16 * rows, 0x4E: 16 * rows}[a]
                offset = max(0, offset + step)
                rows = draw()
            elif kind == "resize":
                rows = draw()
    except OSError as e:
        message("Error: %s" % e)
    finally:
        w.close()
