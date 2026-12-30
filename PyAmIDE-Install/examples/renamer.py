# Rename many files at once: replaces part of the name, shows the plan first.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import os


def join(a, b):
    return a + b if a.endswith(":") or a.endswith("/") else a + "/" + b


def plan(names, old, new):
    taken = set(n.lower() for n in names)
    result = []
    for n in sorted(names):
        if old in n:
            target = n.replace(old, new)
            if target and target.lower() not in taken and ":" not in target and "/" not in target:
                taken.add(target.lower())
                result.append((n, target))
    return result


folder = input("Drawer [current]: ") or os.getcwd()
old = input("Replace this part: ")
new = input("With: ")
try:
    changes = plan(os.listdir(folder), old, new) if old else []
    for a, b in changes:
        print("%s -> %s" % (a, b))
    if not changes:
        print("Nothing to rename.")
    elif input("Rename %d files? (y/n): " % len(changes)).lower() == "y":
        for a, b in changes:
            os.rename(join(folder, a), join(folder, b))
        print("Done.")
except OSError as e:
    print("Error:", e)
