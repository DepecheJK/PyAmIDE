# MQTT 3.1.1 client: sending and receiving messages (QoS 0).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, struct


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


def recv(sock, n):
    d = b""
    while len(d) < n:
        p = sock.recv(n - len(d))
        if not p:
            raise OSError("connection closed")
        d += p
    return d


def read_packet(sock):
    kind = recv(sock, 1)[0]
    n, mul = 0, 1
    while True:
        b = recv(sock, 1)[0]
        n += (b & 127) * mul
        mul *= 128
        if not b & 128:
            return kind, recv(sock, n) if n else b""


host = input("Broker [test.mosquitto.org]: ") or "test.mosquitto.org"
port = int(input("Port [1883]: ") or 1883)
topic = input("Topic [amiga/test]: ") or "amiga/test"
s = socket.socket()
try:
    s.connect(socket.getaddrinfo(host, port)[0][-1])
    s.send(pack(0x10, text("MQTT") + bytes((4, 2, 0, 0)) + text("amiga-pyamide")))
    kind, body = read_packet(s)
    if kind != 0x20 or body[1]:
        raise OSError("the broker refused the connection (%d)" % body[1])
    print("Connected.")
    if input("(s)end or (r)eceive? [r]: ") == "s":
        while True:
            msg = input("Message (empty = quit): ")
            if not msg:
                break
            s.send(pack(0x30, text(topic) + msg.encode()))
    else:
        s.send(pack(0x82, b"\x00\x01" + text(topic) + b"\x00"))
        print("Waiting for messages (Ctrl-C quits)...")
        while True:
            kind, body = read_packet(s)
            if kind & 0xF0 == 0x30:
                n = struct.unpack(">H", body[:2])[0]
                print("%s: %s" % (body[2:2 + n].decode(), body[2 + n:]))
    s.send(b"\xe0\x00")
except KeyboardInterrupt:
    print("Done.")
except OSError as e:
    print("Error:", e)
finally:
    s.close()
