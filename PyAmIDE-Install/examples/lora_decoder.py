# LoRaWAN decoder for the Cayenne LPP format (paste the hex payload from the LNS server).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import struct

TYPES = {0x00: ("digital input", 1, 1, False), 0x01: ("digital output", 1, 1, False),
         0x02: ("analog input", 2, 100, True), 0x67: ("temperature C", 2, 10, True),
         0x68: ("humidity %", 1, 2, False), 0x73: ("pressure hPa", 2, 10, False),
         0x65: ("light lx", 2, 1, False), 0x66: ("motion", 1, 1, False)}


def decode(data):
    out, i = [], 0
    while i + 2 <= len(data):
        channel, kind = data[i], data[i + 1]
        if kind not in TYPES:
            raise ValueError("unknown type 0x%02x" % kind)
        name, size, divide, signed = TYPES[kind]
        raw = data[i + 2:i + 2 + size]
        if len(raw) < size:
            raise ValueError("payload cut short")
        value = 0
        for b in raw:
            value = value * 256 + b
        if signed and value >= 1 << (8 * size - 1):
            value -= 1 << (8 * size)
        out.append((channel, name, value / divide if divide > 1 else value))
        i += 2 + size
    return out


def from_hex(s):
    s = s.replace(" ", "")
    if len(s) % 2:
        raise ValueError("odd number of characters")
    return bytes(int(s[i:i + 2], 16) for i in range(0, len(s), 2))


print("Example: 03 67 01 10 05 68 5A  (temperature and humidity)")
while True:
    line = input("Hex (empty = quit): ")
    if not line:
        break
    try:
        for channel, name, value in decode(from_hex(line)):
            print("channel %d: %s = %s" % (channel, name, value))
    except ValueError as e:
        print("Error:", e)
