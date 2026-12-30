# Web server: shares the files of a drawer with browsers on the network.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import os, socket

root = input("Drawer to share [current]: ") or os.getcwd()
port = int(input("Port [8080]: ") or 8080)
TYPES = {"html": "text/html", "htm": "text/html", "txt": "text/plain", "py": "text/plain",
         "png": "image/png", "jpg": "image/jpeg", "gif": "image/gif"}


def join(d, n):
    return d + n if not n or d.endswith(":") or d.endswith("/") else d + "/" + n


def head(c, code, kind):
    c.send(("HTTP/1.0 %s\r\nContent-Type: %s\r\nConnection: close\r\n\r\n" % (code, kind)).encode())


def serve(c):
    req = c.recv(1024).decode().split(" ")
    if len(req) < 2:
        return
    path = req[1].split("?")[0].strip("/").replace("%20", " ")
    print("GET /" + path)
    if ".." in path or ":" in path:
        head(c, "403 Forbidden", "text/plain")
        return
    full = join(root, path)
    try:
        if not path or os.stat(full)[0] & 0x4000:
            head(c, "200 OK", "text/html")
            c.send(b"<h1>Amiga</h1><ul>")
            for n in sorted(os.listdir(full)):
                href = (path + "/" + n) if path else n
                c.send(('<li><a href="/%s">%s</a>' % (href, n)).encode())
            c.send(b"</ul>")
        else:
            with open(full, "rb") as f:
                head(c, "200 OK", TYPES.get(path.split(".")[-1].lower(), "application/octet-stream"))
                while True:
                    d = f.read(2048)
                    if not d:
                        break
                    c.send(d)
    except OSError:
        head(c, "404 Not Found", "text/plain")
        c.send(b"No such file")


s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", port))
s.listen(2)
print("Server running on port %d (Ctrl-C quits)" % port)
try:
    while True:
        c, addr = s.accept()
        try:
            serve(c)
        except OSError as e:
            print("Error:", e)
        finally:
            c.close()
except KeyboardInterrupt:
    print("Done.")
finally:
    s.close()
