# Modbus TCP client: read and write registers of a PLC, meter or inverter.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, struct, time


def request(tid, unit, function, address, value):
    return struct.pack(">HHHBBHH", tid, 0, 6, unit, function, address, value)


def receive(s, n):
    data = b""
    while len(data) < n:
        part = s.recv(n - len(data))
        if not part:
            raise OSError("connection closed")
        data += part
    return data


def call(s, unit, function, address, value):
    s.send(request(1, unit, function, address, value))
    length = struct.unpack(">HHH", receive(s, 6))[2]
    body = receive(s, length)
    if body[1] & 0x80:
        raise OSError("Modbus error, code %d" % body[2])
    return body


def read(s, unit, address, count):
    body = call(s, unit, 3, address, count)
    return struct.unpack(">%dH" % (body[2] // 2), body[3:3 + body[2]])


def main():
    host = input("Device address [127.0.0.1]: ") or "127.0.0.1"
    port = int(input("Port [1502]: ") or 1502)
    unit = int(input("Unit number [1]: ") or 1)
    s = socket.socket()
    try:
        s.connect(socket.getaddrinfo(host, port)[0][-1])
        while True:
            cmd = input("(r)ead, (m)onitor, (w)rite, empty = quit: ")
            if not cmd:
                break
            address = int(input("First register [0]: ") or 0)
            if cmd == "w":
                call(s, unit, 6, address, int(input("Value 0-65535: ")))
                print("Written.")
                continue
            count = int(input("How many registers [4]: ") or 4)
            for n in range(20 if cmd == "m" else 1):
                print(" ".join("%5d" % v for v in read(s, unit, address, count)))
                if cmd == "m":
                    time.sleep(2)
    except (OSError, ValueError) as e:
        print("Error:", e)
    finally:
        s.close()


main()
