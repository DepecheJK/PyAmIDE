# Network device monitor: checks TCP ports now and then and records state changes.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, time


def alive(host, port):
    s = socket.socket()
    try:
        if hasattr(s, "settimeout"):
            s.settimeout(3)
        s.connect(socket.getaddrinfo(host, port)[0][-1])
        return True
    except OSError:
        return False
    finally:
        s.close()


def parse(spec):
    out = []
    for item in spec.split(","):
        host, _, port = item.strip().partition(":")
        if host:
            out.append((host, int(port or 80)))
    return out


def main():
    targets = parse(input("Devices host:port, comma separated [127.0.0.1:80]: ") or "127.0.0.1:80")
    every = int(input("Interval in seconds [30]: ") or 30)
    last = {}
    print("Monitoring %d devices (Ctrl-C quits)" % len(targets))
    try:
        while True:
            for target in targets:
                up = alive(*target)
                if last.get(target) != up:
                    t = time.localtime()
                    print("%02d:%02d:%02d %s:%d %s" % (t[3], t[4], t[5], target[0], target[1],
                                                      "UP" if up else "NOT RESPONDING"))
                    last[target] = up
            time.sleep(every)
    except KeyboardInterrupt:
        print("Done.")


main()
