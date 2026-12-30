# Read the joystick in port 2. Read only - safe.
# Fire ends the program (or it ends after 30 seconds).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import time

try:                            # 1.29: direct memory access is built in
    from amiga import peek_b, peek_w, poke_b
except ImportError:             # 1.28: the same through uctypes
    import uctypes

    def _reg(addr, kind):
        return uctypes.struct(addr, {"v": kind | 0}, uctypes.NATIVE)

    def peek_b(addr):
        return _reg(addr, uctypes.UINT8).v

    def peek_w(addr):
        return _reg(addr, uctypes.UINT16).v

    def poke_b(addr, value):
        _reg(addr, uctypes.UINT8).v = value

JOY1DAT = 0xDFF00C           # joystick directions, port 2
CIAA_PRA = 0xBFE001          # bit 7: Fire button (0 = pressed)


def joystick():
    v = peek_w(JOY1DAT)
    x = v ^ (v >> 1)
    directions = []
    if x & 0x100:
        directions.append("up")
    if x & 0x001:
        directions.append("down")
    if v & 0x200:
        directions.append("left")
    if v & 0x002:
        directions.append("right")
    fire = not peek_b(CIAA_PRA) & 0x80
    return directions, fire


print("Move the joystick in port 2. Fire = quit.")
last = None
start = time.time()
while time.time() - start < 30:
    directions, fire = joystick()
    if directions != last:
        print(" ".join(directions) or "centre")
        last = directions
    if fire:
        print("Fire!")
        break
    time.sleep_ms(50)
