# Information about the computer: processor, memory, volumes, assigns.
# Needs the PyAmIDE libraries (amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import sys, os, gc, platform
import amigalite as amiga

print("System:     ", platform.platform())
try:
    print("Hardware:   ", platform.amiga_info())
except AttributeError:
    pass
print("MicroPython:", sys.version)
gc.collect()
print("Program memory: %d KB free" % (gc.mem_free() // 1024))
for name in ("volumes", "assigns"):
    f = getattr(amiga, name, None)
    if f:
        print("\n" + ("Volumes:" if name == "volumes" else "Assigns:"))
        for item in f():
            print("  ", item)
