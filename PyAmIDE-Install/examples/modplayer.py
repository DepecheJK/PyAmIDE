# MOD module player (4 channels) - plays directly through the Paula chip.
# Close other programs that play sound.
# Needs the PyAmIDE libraries (amigaui, amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import time
from amigalite import alloc_vec, free_vec, poke_w, poke_l, poke_bytes, MEMF_CHIP, MEMF_CLEAR
from amigaui import Window, message, choose_file

AUD, DMACON = 0xDFF0A0, 0xDFF096


class Mod:
    def __init__(self, path):
        with open(path, "rb") as f:
            head = f.read(1084)
            if head[1080:1084] not in (b"M.K.", b"M!K!", b"4CHN", b"FLT4"):
                raise ValueError("this is not a 4-channel MOD")
            self.name = "".join(chr(c) for c in head[:20] if 32 <= c < 127)
            self.length = head[950]
            self.order = head[952:952 + 128]
            self.patterns = [f.read(1024) for _ in range(max(self.order) + 1)]
            info = []
            for i in range(31):
                p = 20 + i * 30 + 22
                ln = (head[p] << 8 | head[p + 1]) * 2
                vol = min(64, head[p + 3])
                rs = (head[p + 4] << 8 | head[p + 5]) * 2
                rl = (head[p + 6] << 8 | head[p + 7]) * 2
                info.append((ln, vol, rs, rl))
            total = sum(i[0] for i in info) + 4
            self.chip = alloc_vec(total, MEMF_CHIP | MEMF_CLEAR)
            if not self.chip:
                raise MemoryError("not enough Chip memory (%d KB)" % (total // 1024))
            self.samples = [None]
            addr = self.chip + 4  # the first 4 bytes are silence
            for ln, vol, rs, rl in info:
                left, a = ln, addr
                while left:
                    d = f.read(min(left, 4096))
                    if not d:
                        break
                    poke_bytes(a, d)
                    a += len(d)
                    left -= len(d)
                self.samples.append((addr, ln, vol, rs, rl))
                addr += ln

    def free(self):
        free_vec(self.chip)


class Player:
    def __init__(self, mod):
        self.m = mod
        self.speed, self.tempo, self.tick = 6, 125, 0
        self.pos, self.row = 0, 0
        self.ch = [dict(s=0, per=0, vol=0, fx=0, arg=0, target=0, porta=0) for _ in range(4)]

    def trigger(self, n, c, offset=0):
        addr, ln, vol, rs, rl = self.m.samples[c["s"]]
        if ln <= offset:
            return
        r = AUD + n * 16
        poke_w(DMACON, 1 << n)
        poke_l(r, addr + offset)
        poke_w(r + 4, (ln - offset) // 2)
        poke_w(r + 6, c["per"])
        time.sleep_ms(1)
        poke_w(DMACON, 0x8200 | 1 << n)
        time.sleep_ms(1)
        if rl > 2:  # loop
            poke_l(r, addr + rs)
            poke_w(r + 4, rl // 2)
        else:
            poke_l(r, self.m.chip)
            poke_w(r + 4, 1)

    def step_row(self):
        data = self.m.patterns[self.m.order[self.pos]]
        base = self.row * 16
        jump = None
        for n in range(4):
            a, b, c2, d = data[base + n * 4: base + n * 4 + 4]
            smp = (a & 0xF0) | (c2 >> 4)
            per = (a & 15) << 8 | b
            fx, arg = c2 & 15, d
            c = self.ch[n]
            c["fx"], c["arg"] = fx, arg
            if 0 < smp < 32:
                c["s"] = smp
                c["vol"] = self.m.samples[smp][2]
            if per:
                if fx == 3:
                    c["target"] = per
                else:
                    c["per"] = per
                    if c["s"]:
                        self.trigger(n, c, arg * 256 if fx == 9 else 0)
            if fx == 3 and arg:
                c["porta"] = arg
            elif fx == 12:
                c["vol"] = min(64, arg)
            elif fx == 15 and arg:
                if arg < 32:
                    self.speed = arg
                else:
                    self.tempo = arg
            elif fx == 11:
                jump = (arg, 0)
            elif fx == 13:
                jump = (self.pos + 1, (arg >> 4) * 10 + (arg & 15))
        self.row += 1
        if jump:
            self.pos, self.row = jump
        elif self.row >= 64:
            self.pos, self.row = self.pos + 1, 0
        if self.pos >= self.m.length:
            self.pos = 0
        if self.row >= 64:
            self.row = 0

    def step(self):
        if self.tick == 0:
            self.step_row()
        else:
            for c in self.ch:
                fx, arg = c["fx"], c["arg"]
                if fx == 10:
                    c["vol"] = max(0, min(64, c["vol"] + (arg >> 4) - (arg & 15)))
                elif fx == 1:
                    c["per"] = max(113, c["per"] - arg)
                elif fx == 2:
                    c["per"] = min(856, c["per"] + arg)
                elif fx == 3 and c["target"]:
                    p, t = c["per"], c["target"]
                    c["per"] = max(t, p - c["porta"]) if p > t else min(t, p + c["porta"])
        for n, c in enumerate(self.ch):
            if c["per"]:
                poke_w(AUD + n * 16 + 6, c["per"])
            poke_w(AUD + n * 16 + 8, c["vol"])
        self.tick = (self.tick + 1) % self.speed

    def silence(self):
        poke_w(DMACON, 15)
        for n in range(4):
            poke_w(AUD + n * 16 + 8, 0)


path = choose_file("Choose a MOD module")
if path:
    try:
        mod = Mod(path)
    except (OSError, ValueError, MemoryError) as e:
        message("Error: %s" % e)
    else:
        w = Window("MOD player", 360, 70, ticks=False)
        p = Player(mod)
        w.text(8, 8, mod.name or path[-40:])
        w.text(8, 22, "Space - pause, arrows - position")
        playing, shown = True, -1
        port_events = None
        try:
            from amigalite import peek_l, peek_b, peek_w
            from amigaui import gt
            port = peek_l(w.win + 86)
            due = time.ticks_ms()
            while True:
                msg = gt.GT_GetIMsg(port)
                if msg:
                    cls, code = peek_l(msg + 20), peek_w(msg + 24)
                    gt.GT_ReplyIMsg(msg)
                    if cls == 0x200 or (cls == 0x200000 and code == 27):
                        break
                    if cls == 0x200000 and code == 32:
                        playing = not playing
                        if not playing:
                            p.silence()
                    if cls == 0x400 and code in (0x4E, 0x4F):
                        p.pos = (p.pos + (1 if code == 0x4E else -1)) % mod.length
                        p.row = 0
                if playing and time.ticks_diff(time.ticks_ms(), due) >= 0:
                    due = time.ticks_add(due, 2500 // p.tempo)
                    if time.ticks_diff(time.ticks_ms(), due) > 200:
                        due = time.ticks_ms()
                    p.step()
                    if p.pos != shown:
                        shown = p.pos
                        w.text(8, 40, "Position %3d / %3d  " % (p.pos + 1, mod.length))
                else:
                    time.sleep_ms(2)
                    if not playing:
                        due = time.ticks_ms()
        finally:
            p.silence()
            mod.free()
            w.close()
