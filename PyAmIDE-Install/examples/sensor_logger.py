# Sensor logger: MQTT data into a CSV file, a warning when limits are crossed.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, struct, time


def pack(kind, body):
    out, n = bytearray([kind]), len(body)
    while True:
        b, n = n % 128, n // 128
        out.append(b | (128 if n else 0))
        if not n:
            return bytes(out) + body


def text(s):
    b = s.encode()
    return struct.pack(">H", len(b)) + b


def recv(s, n):
    data = b""
    while len(data) < n:
        part = s.recv(n - len(data))
        if not part:
            raise OSError("connection closed")
        data += part
    return data


def packet(s):
    kind = recv(s, 1)[0]
    n, mul = 0, 1
    while True:
        b = recv(s, 1)[0]
        n += (b & 127) * mul
        mul *= 128
        if not b & 128:
            return kind, recv(s, n) if n else b""


def check(value, low, high):
    return "TOO LOW" if value < low else "TOO HIGH" if value > high else ""


def main():
    host = input("Broker [test.mosquitto.org]: ") or "test.mosquitto.org"
    topic = input("Topic [amiga/sensors/#]: ") or "amiga/sensors/#"
    low = float(input("Lower limit [18]: ") or 18)
    high = float(input("Upper limit [26]: ") or 26)
    name = input("CSV file [RAM:sensors.csv]: ") or "RAM:sensors.csv"
    s = socket.socket()
    try:
        s.connect(socket.getaddrinfo(host, 1883)[0][-1])
        s.send(pack(0x10, text("MQTT") + bytes((4, 2, 0, 0)) + text("amiga-logger")))
        if packet(s)[1][1]:
            raise OSError("the broker refused the connection")
        s.send(pack(0x82, b"\x00\x01" + text(topic) + b"\x00"))
        print("Writing to %s (Ctrl-C quits)" % name)
        while True:
            kind, body = packet(s)
            if kind & 0xF0 != 0x30:
                continue
            n = struct.unpack(">H", body[:2])[0]
            source = body[2:2 + n].decode()
            try:
                value = float(body[2 + n:])
            except ValueError:
                continue
            t = time.localtime()
            alarm = check(value, low, high)
            row = "%02d:%02d:%02d;%s;%.2f;%s" % (t[3], t[4], t[5], source, value, alarm)
            with open(name, "a") as f:
                f.write(row + "\n")
            print(row)
            if alarm:
                print("\a", end="")
    except KeyboardInterrupt:
        print("Done.")
    except OSError as e:
        print("Error:", e)
    finally:
        s.close()


main()
