# Chat between two computers on a local network (take turns: you write, you read).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket

PORT = 5000
mode = input("(w)ait for a partner or (c)onnect? ")
nick = input("Your nickname: ") or "Amiga"
s = socket.socket()
try:
    if mode == "c":
        s.connect(socket.getaddrinfo(input("Partner address: "), PORT)[0][-1])
        c, turn = s, True
    else:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("0.0.0.0", PORT))
        s.listen(1)
        print("Waiting on port", PORT)
        c, addr = s.accept()
        turn = False
        print("Connected to", addr)
    print("An empty line ends the chat.")
    while True:
        if turn:
            msg = input(nick + "> ")
            if not msg:
                break
            c.send((nick + ": " + msg).encode())
        else:
            d = c.recv(512)
            if not d:
                print("Your partner has left.")
                break
            print(d.decode())
        turn = not turn
    c.close()
except (OSError, KeyboardInterrupt) as e:
    print("The end:", e)
finally:
    s.close()
