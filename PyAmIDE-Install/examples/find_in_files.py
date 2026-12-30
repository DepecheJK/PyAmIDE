# Search for text in all files of a drawer (and its subdrawers).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import os


def walk(d):
    for n in os.listdir(d):
        p = d + n if d.endswith(":") or d.endswith("/") else d + "/" + n
        if os.stat(p)[0] & 0x4000:
            yield from walk(p)
        else:
            yield p


root = input("Drawer [PROGDIR:]: ") or ""
what = input("Text to find: ").lower().encode()
ext = input("Only files ending with (e.g. .py, Enter = all): ").lower()
hits = files = 0
if what:
    try:
        for p in walk(root or os.getcwd()):
            if not p.lower().endswith(ext):
                continue
            files += 1
            with open(p, "rb") as f:
                for i, line in enumerate(f):
                    if what in line.lower():
                        hits += 1
                        print("%s:%d: %s" % (p, i + 1, line.strip()[:60]))
    except OSError as e:
        print("Error:", e)
    except KeyboardInterrupt:
        print("Interrupted.")
print("Hits: %d in %d files." % (hits, files))
