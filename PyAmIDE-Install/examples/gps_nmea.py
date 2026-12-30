# GPS data in NMEA format: from a recorded file or from the serial port (name AUX:).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
DEMO = ["$GPGGA,120000,5307.0000,N,01800.0000,E,1,07,1.2,60.0,M,,M,,*4F",
        "$GPGGA,120001,5307.0120,N,01800.0300,E,1,08,1.0,61.5,M,,M,,*41"]


def degrees(value, side):
    point = value.find(".")
    head = point - 2
    result = int(value[:head]) + float(value[head:]) / 60
    return -result if side in ("S", "W") else result


def parse(line):
    f = line.strip().split("*")[0].split(",")
    if len(f) < 10 or f[0][-3:] != "GGA" or not f[2] or not f[4]:
        return None
    return {"time": "%s:%s:%s" % (f[1][:2], f[1][2:4], f[1][4:6]), "lat": degrees(f[2], f[3]),
            "lon": degrees(f[4], f[5]), "sats": int(f[7] or 0), "alt": float(f[9] or 0)}


def show(line):
    p = parse(line)
    if p:
        print("%s  %.5f %.5f  alt. %.1f m  sat. %d" % (p["time"], p["lat"], p["lon"], p["alt"], p["sats"]))


name = input("NMEA file or AUX: (empty = sample): ")
try:
    if not name:
        for line in DEMO:
            show(line)
    else:
        with open(name) as f:
            print("Ctrl-C quits")
            while True:
                line = f.readline()
                if not line:
                    break
                show(line)
except KeyboardInterrupt:
    print("Done.")
except (OSError, ValueError) as e:
    print("Error:", e)
