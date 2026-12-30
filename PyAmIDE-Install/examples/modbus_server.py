# Modbus TCP device simulator: the Amiga acts as a sensor (registers 0-99).
# Register 0: temperature x10, 1: humidity %, 2: read counter, the rest is writable.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import random, socket, struct

registers = [215, 45, 0] + [0] * 97


def answer(frame):
    tid, _, _, unit, function, address, value = struct.unpack(">HHHBBHH", frame[:12])
    if function == 3 and 0 < value <= 100 - address:
        registers[0] += random.getrandbits(8) % 3 - 1
        registers[2] = (registers[2] + 1) & 0xFFFF
        data = b"".join(struct.pack(">H", r & 0xFFFF) for r in registers[address:address + value])
        body = struct.pack(">BBB", unit, 3, len(data)) + data
    elif function == 6 and address < 100:
        registers[address] = value
        print("Write: register %d = %d" % (address, value))
        body = frame[6:12]
    else:
        body = struct.pack(">BBB", unit, function | 0x80, 2 if function in (3, 6) else 1)
    return struct.pack(">HHH", tid, 0, len(body)) + body


def main():
    port = int(input("Port [1502]: ") or 1502)
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port))
    s.listen(1)
    print("Waiting on port %d (Ctrl-C quits)" % port)
    try:
        while True:
            c, _ = s.accept()
            print("Client connected")
            try:
                buf = b""
                while True:
                    part = c.recv(260)
                    if not part:
                        break
                    buf += part
                    while len(buf) >= 12:
                        c.send(answer(buf[:12]))
                        buf = buf[12:]
            except OSError as e:
                print("Error:", e)
            finally:
                c.close()
    except KeyboardInterrupt:
        print("Done.")
    finally:
        s.close()


main()
