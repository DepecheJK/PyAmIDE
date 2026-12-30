# TCP network tool: DNS, port scanner, client and a simple server.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, time


def resolve(host, port=80):
    return socket.getaddrinfo(host, port)[0][-1]


def connect(host, port, timeout=5):
    s = socket.socket()
    if hasattr(s, "settimeout"):
        s.settimeout(timeout)
    s.connect(resolve(host, port))
    return s


def scan():
    host = input("Host: ")
    ports = input("Ports [21,22,23,25,80,110,143,443,8080]: ") or "21,22,23,25,80,110,143,443,8080"
    for p in ports.split(","):
        try:
            connect(host, int(p), 2).close()
            print(p, "OPEN")
        except OSError:
            print(p, "closed")


def client():
    s = connect(input("Host: "), int(input("Port: ")))
    print("Connected. An empty line quits.")
    try:
        while True:
            line = input("> ")
            if not line:
                break
            s.send((line + "\r\n").encode())
            print(s.recv(1024).decode())
    finally:
        s.close()


def server():
    port = int(input("Port [2000]: ") or 2000)
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port))
    s.listen(1)
    print("Waiting for a connection on port", port)
    c, addr = s.accept()
    try:
        c.send(b"The Amiga is listening. Send 'quit' to finish.\r\n")
        while True:
            d = c.recv(512)
            if not d or d.strip() == b"quit":
                break
            print(d.decode().strip())
            c.send(b"OK\r\n")
    finally:
        c.close()
        s.close()


while True:
    print("\n1 host address  2 port scanner  3 TCP client  4 TCP server  0 quit")
    n = input("Choice: ")
    try:
        if n == "1":
            print(resolve(input("Host: ")))
        elif n == "2":
            scan()
        elif n == "3":
            client()
        elif n == "4":
            server()
        elif n == "0":
            break
    except (OSError, ValueError, KeyboardInterrupt) as e:
        print("Error:", e)
