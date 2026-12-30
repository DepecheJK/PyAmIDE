# IIoT dashboard: MQTT data as charts in a window (Grafana style).
# Message: a number (topic = panel name) or JSON {"temp": 21.5, "press": 1002}.
# Menu Source: broker and topic, or demo data.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import json, math, select, socket, struct, time
from amigaui import Window, gfx, ask, message
from amigalite import peek_l

HISTORY = 120
panels = {}  # name -> list of samples
order = []
sock, poll, buf = None, None, b""
demo, step = True, 0
broker, topic = "test.mosquitto.org", "amiga/iiot/#"
info = "DEMO"

w = Window("IIoT dashboard", 600, 200, ticks=True)
cm = peek_l(w.scr + 48)


def pen(r, g, b):
    return gfx.ObtainBestPenA(cm, r * 0x1010101, g * 0x1010101, b * 0x1010101, 0)


BG, PANEL, GRID, TXT = pen(17, 18, 23), pen(34, 37, 43), pen(60, 64, 72), pen(216, 217, 218)
LINES = [pen(115, 191, 105), pen(242, 204, 12), pen(87, 148, 242), pen(255, 120, 10), pen(242, 73, 92), pen(184, 119, 217)]
PENS = [BG, PANEL, GRID, TXT] + LINES


def add(name, value):
    if name not in panels:
        if len(order) >= 6:
            return
        order.append(name)
        panels[name] = []
    data = panels[name]
    data.append(value)
    if len(data) > HISTORY:
        data.pop(0)


def geometry(i):
    W, H = w.size()
    cols = 1 if len(order) < 2 else 2 if len(order) < 5 else 3
    rows = max(1, (len(order) + cols - 1) // cols)
    pw, ph = W // cols, (H - 11) // rows
    return i % cols * pw + 2, i // cols * ph + 2, pw - 4, ph - 4


def draw_panel(i):
    name = order[i]
    data = panels[name]
    x, y, pw, ph = geometry(i)
    color = LINES[i % len(LINES)]
    w.rect(x, y, pw, ph, PANEL)
    w.text(x + 4, y + 3, name[-(pw // 8 - 10):], TXT, PANEL)
    value = "%.1f" % data[-1]
    w.text(x + pw - 8 * len(value) - 4, y + 3, value, color, PANEL)
    lo, hi = min(data), max(data)
    if hi - lo < 1:
        lo, hi = lo - 0.5, hi + 0.5
    gx, gy, gw, gh = x + 4, y + 14, pw - 8, ph - 26
    if gh < 8 or gw < 16:
        return
    for k in range(3):
        w.line(gx, gy + gh * k // 2, gx + gw, gy + gh * k // 2, GRID)
    prev = None
    for k, v in enumerate(data):
        p = (gx + gw * (HISTORY - len(data) + k) // (HISTORY - 1), gy + gh - int((v - lo) * gh / (hi - lo)))
        if prev:
            w.line(prev[0], prev[1], p[0], p[1], color)
        prev = p
    w.text(x + 4, y + ph - 10, ("min %.1f  max %.1f" % (min(data), max(data)))[:pw // 8 - 1], TXT, PANEL)


def status():
    W, H = w.size()
    w.rect(0, H - 10, W, 10, BG)
    w.text(4, H - 9, info[:W // 8 - 1], TXT, BG)


def draw():
    w.clear(BG)
    for i in range(len(order)):
        draw_panel(i)
    status()


def packet(kind, body):
    out, n = bytearray([kind]), len(body)
    while True:
        b, n = n % 128, n // 128
        out.append(b | (128 if n else 0))
        if not n:
            return bytes(out) + body


def mstr(s):
    b = s.encode()
    return struct.pack(">H", len(b)) + b


def disconnect():
    global sock, buf
    if sock:
        sock.close()
    sock, buf = None, b""


def connect():
    global sock, poll, demo, info
    disconnect()
    try:
        s = socket.socket()
        s.connect(socket.getaddrinfo(broker, 1883)[0][-1])
        s.send(packet(0x10, mstr("MQTT") + bytes((4, 2, 0, 0)) + mstr("amiga-iiot-%d" % (time.ticks_ms() & 0xFFFF))))
        s.send(packet(0x82, b"\x00\x01" + mstr(topic) + b"\x00"))
        poll = select.poll()
        poll.register(s, select.POLLIN)
        sock, demo = s, False
        panels.clear()
        del order[:]
        info = "MQTT %s  %s" % (broker, topic)
    except OSError as e:
        message("Connection error: %s" % e)


def handle(kind, body):
    if kind & 0xF0 != 0x30:
        return False
    n = struct.unpack(">H", body[:2])[0]
    name, payload = body[2:2 + n].decode(), body[2 + n:]
    try:
        v = json.loads(payload.decode())
        if isinstance(v, dict):
            for k in v:
                if isinstance(v[k], (int, float)):
                    add(k, v[k])
        else:
            add(name.split("/")[-1], float(v))
        return True
    except (ValueError, TypeError, UnicodeError):
        return False


def receive():
    global buf, info
    changed = False
    while sock and poll.poll(0):
        d = sock.recv(512)
        if not d:
            disconnect()
            info = "The broker closed the connection"
            return True
        buf += d
        if len(buf) > 8192:
            buf = b""
        while len(buf) >= 2:
            n, mul, i = 0, 1, 1
            while i < len(buf):
                n += (buf[i] & 127) * mul
                mul *= 128
                i += 1
                if not buf[i - 1] & 128:
                    break
            if buf[i - 1] & 128 or len(buf) < i + n:
                break
            changed = handle(buf[0], buf[i:i + n]) or changed
            buf = buf[i + n:]
    return changed


def set_demo():
    global demo, info
    disconnect()
    panels.clear()
    del order[:]
    demo, info = True, "DEMO"


def set_broker():
    global broker, topic
    b = ask("Broker MQTT", broker)
    if b:
        t = ask("Topic (# = all)", topic)
        if t:
            broker, topic = b, t
            connect()


quit_now = False


def stop():
    global quit_now
    quit_now = True


w.menu([("Source", [("Broker MQTT...", "B", set_broker), ("Demo data", "D", set_demo), None, ("Quit", "Q", stop)])])
draw()
ticks = 0
try:
    for kind, a, b in w.events():
        if kind == "menu":
            a()
            draw()
        elif kind == "resize":
            draw()
        elif kind == "tick":
            ticks += 1
            if demo and ticks % 10 == 0:
                step += 1
                add("temperature C", 22 + 3 * math.sin(step / 9) + math.sin(step / 2) * 0.4)
                add("pressure hPa", 1008 + 6 * math.sin(step / 23))
                add("humidity %", 48 + 10 * math.cos(step / 15))
                add("speed rpm", 1450 + 60 * math.sin(step / 5))
                draw() if len(panels["temperature C"]) == 1 else [draw_panel(i) for i in range(len(order))]
            elif not demo:
                try:
                    n = len(order)
                    if receive():
                        draw() if len(order) != n else [draw_panel(i) for i in range(len(order))]
                        status()
                except OSError as e:
                    disconnect()
                    info = "Network error: %s" % e
                    status()
        if kind == "close" or quit_now:
            break
finally:
    disconnect()
    for p in PENS:
        gfx.ReleasePen(cm, p)
    w.close()
