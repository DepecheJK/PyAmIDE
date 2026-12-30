# Unit converter.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
UNITS = {
    "length": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "inch": 0.0254, "foot": 0.3048, "mile": 1609.344},
    "mass": {"g": 0.001, "dag": 0.01, "kg": 1, "t": 1000, "pound": 0.45359237, "ounce": 0.028349523},
    "data": {"B": 1, "KB": 1024, "MB": 1048576, "GB": 1073741824},
    "speed": {"m/s": 1, "km/h": 1 / 3.6, "mph": 0.44704, "knot": 0.514444},
    "temperature": {"C": 0, "F": 0, "K": 0},
}


def temp(v, a, b):
    c = v if a == "C" else (v - 32) * 5 / 9 if a == "F" else v - 273.15
    return c if b == "C" else c * 9 / 5 + 32 if b == "F" else c + 273.15


names = sorted(UNITS)
while True:
    print("\n" + "  ".join("%d %s" % (i + 1, n) for i, n in enumerate(names)) + "  0 quit")
    n = input("Kind: ")
    if n == "0" or not n:
        break
    try:
        kind = names[int(n) - 1]
        table = UNITS[kind]
        print("Units:", ", ".join(sorted(table)))
        a, b = input("From: "), input("To: ")
        v = float(input("Value: ").replace(",", "."))
        r = temp(v, a, b) if kind == "temperature" else v * table[a] / table[b]
        print("%g %s = %g %s" % (v, a, r, b))
    except (ValueError, KeyError, IndexError):
        print("I don't understand")
