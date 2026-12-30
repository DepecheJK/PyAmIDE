# First project: blink the POWER light on the case.
# Nothing to connect - nothing can be damaged.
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

CIAA_PRA = 0xBFE001          # port A of the CIA-A chip
LED = 0x02                   # bit 1: 0 = bright, 1 = dim


def led(on):
    value = peek_b(CIAA_PRA)
    if on:
        value &= ~LED & 0xFF
    else:
        value |= LED
    poke_b(CIAA_PRA, value)   # change only the LED bit


was = peek_b(CIAA_PRA) & LED
try:
    for i in range(10):
        led(True)
        print("bright")
        time.sleep(0.5)
        led(False)
        print("dim")
        time.sleep(0.5)
finally:
    led(not was)             # restore the state from before the program
