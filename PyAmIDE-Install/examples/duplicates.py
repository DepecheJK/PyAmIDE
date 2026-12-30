# Finds files with identical contents (size, then SHA-256). Deletes nothing.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import os, hashlib, binascii


def walk(d):
    try:
        names = os.listdir(d)
    except OSError:
        print("Skipped (cannot read):", d)
        return
    for n in names:
        p = d + n if d.endswith(":") or d.endswith("/") else d + "/" + n
        try:
            st = os.stat(p)
        except OSError:
            print("Skipped (cannot read):", p)
            continue
        if st[0] & 0x4000:
            yield from walk(p)
        else:
            yield p, st[6]


def digest(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            d = f.read(4096)
            if not d:
                return binascii.hexlify(h.digest())
            h.update(d)


root = input("Drawer [current]: ") or os.getcwd()
sizes = {}
for p, size in walk(root):
    if size:
        sizes.setdefault(size, []).append(p)
wasted = 0
for size, paths in sizes.items():
    if len(paths) < 2:
        continue
    same = {}
    for p in paths:
        try:
            same.setdefault(digest(p), []).append(p)
        except OSError:
            print("Skipped (in use):", p)
    for group in same.values():
        if len(group) > 1:
            print("\nIdentical (%d B):" % size)
            for p in group:
                print("  ", p)
            wasted += size * (len(group) - 1)
print("\nDuplicates take %d KB." % (wasted // 1024))
