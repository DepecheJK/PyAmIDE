# Back up a drawer into a new drawer with the date in its name.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import os, time


def join(d, n):
    return d + n if d.endswith(":") or d.endswith("/") else d + "/" + n


def copy_tree(src, dst):
    os.mkdir(dst)
    files = size = 0
    for n in os.listdir(src):
        a, b = join(src, n), join(dst, n)
        if os.stat(a)[0] & 0x4000:
            f, s = copy_tree(a, b)
        else:
            with open(a, "rb") as i, open(b, "wb") as o:
                s = 0
                while True:
                    d = i.read(8192)
                    if not d:
                        break
                    o.write(d)
                    s += len(d)
            f = 1
            print(a)
        files += f
        size += s
    return files, size


src = input("What to copy (drawer): ")
dest = input("Where to (e.g. Work:Backups/): ")
if src and dest:
    stamp = "backup-%04d%02d%02d-%02d%02d" % time.localtime()[:5]
    try:
        files, size = copy_tree(src, join(dest, stamp))
        print("Done: %d files, %d KB in %s" % (files, size // 1024, join(dest, stamp)))
    except OSError as e:
        print("Error:", e)
