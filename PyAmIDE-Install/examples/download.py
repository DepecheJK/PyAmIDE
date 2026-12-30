# Download a file from the internet (http, and https with AmiSSL).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket


def fetch(url, out, depth=0):
    tls = url.startswith("https://")
    host, _, path = url.split("://", 1)[1].partition("/")
    host, _, port = host.partition(":")
    s = socket.socket()
    s.connect(socket.getaddrinfo(host, int(port or (443 if tls else 80)))[0][-1])
    try:
        if tls:
            import ssl
            s = ssl.wrap_socket(s, server_hostname=host)
        s.write(("GET /%s HTTP/1.0\r\nHost: %s\r\nUser-Agent: AmigaPy\r\n\r\n" % (path, host)).encode())
        status = s.readline().split()
        headers = {}
        while True:
            line = s.readline().strip()
            if not line:
                break
            k, _, v = line.decode().partition(":")
            headers[k.lower()] = v.strip()
        code = int(status[1])
        if code in (301, 302, 307, 308) and depth < 4:
            return fetch(headers["location"], out, depth + 1)
        if code != 200:
            raise OSError("response %d" % code)
        total, done = int(headers.get("content-length", 0)), 0
        with open(out, "wb") as f:
            while True:
                d = s.read(4096)
                if not d:
                    break
                f.write(d)
                done += len(d)
                print("\r%d KB %s" % (done // 1024, "%d%%" % (done * 100 // total) if total else ""), end="")
        print("\nSaved", out)
    finally:
        s.close()


url = input("Address (http://...): ")
if "://" in url:
    name = input("Save as [%s]: " % (url.rstrip("/").split("/")[-1])) or url.rstrip("/").split("/")[-1]
    try:
        fetch(url, name)
    except (OSError, ImportError, IndexError, KeyError, ValueError) as e:
        print("Error:", e)
