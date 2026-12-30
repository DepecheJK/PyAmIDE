# Control of smart plugs and relays running Tasmota, over HTTP.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import json, socket


def path_for(command):
    return "/cm?cmnd=" + command.replace(" ", "%20")


def get(host, path):
    s = socket.socket()
    try:
        s.connect(socket.getaddrinfo(host, 80)[0][-1])
        s.send(("GET %s HTTP/1.0\r\nHost: %s\r\n\r\n" % (path, host)).encode())
        data = b""
        while len(data) < 8000:
            part = s.recv(1024)
            if not part:
                break
            data += part
    finally:
        s.close()
    head, _, body = data.partition(b"\r\n\r\n")
    if b" 200 " not in head.split(b"\r\n")[0] + b" ":
        raise OSError("bad reply from the device")
    return json.loads(body.decode())


def main():
    host = input("Plug address: ")
    if not host:
        return
    menu = {"1": "Power On", "2": "Power Off", "3": "Power Toggle", "4": "Power", "5": "Status 8"}
    while True:
        choice = input("1 on, 2 off, 3 toggle, 4 state, 5 readings, empty = quit: ")
        if choice not in menu:
            break
        try:
            print(json.dumps(get(host, path_for(menu[choice]))))
        except (OSError, ValueError) as e:
            print("Error:", e)


main()
