# AMBER: a falling stones puzzle on its own 320x256 screen in 16 colours.
# 4 or more stones of one colour touching by their sides vanish. Cascades score more.
# The spark (white stone) removes all stones of the colour it lands on.
# Arrows: left/right, up = rotate, down = faster. Space: drop. P: pause. Enter: restart. Esc: quit.
# Joystick in port 2: left, right, down, Fire = rotate.   M: music on/off.
# Runs on a 2 MB A1200. Close other programs that play sound.
# Needs the PyAmIDE libraries (amigalite): they are not part of MicroPython.
# MicroPython: 1.29 (Simon Dick) - required.
import micropython
import random
import time
import _amiga
import amigalite as amiga
from amigalite import alloc_vec, free_vec, peek_b, peek_w, peek_l, poke_w, poke_l, poke_bytes, taglist, \
    MEMF_CHIP, MEMF_CLEAR, MEMF_PUBLIC

gfx = amiga.library("graphics.library", 39)
intu = amiga.library("intuition.library", 39)
gt = amiga.library("gadtools.library", 39)
# direct calls (library function offsets): over ten times faster than through the wrapper
CALL, GFX, GT = _amiga.lib_call, gfx.base, gt.base

W, H, C = 9, 14, 16              # board and cell size
LEFT, TOP = 24, 24               # top left corner of the board on screen
# background, black, white, then three shades (light, medium, dark) of four colours, and grey
PALETTE = (0x112, 0x000, 0xFFF, 0xFD6, 0xE90, 0x850, 0xF88, 0xD23, 0x712, 0x7E9, 0x2A5, 0x152, 0x8CF, 0x26D, 0x137, 0x667)
SPARK = 5
SHAPES = (((0, 0), (1, 0), (2, 0)), ((0, 0), (1, 0), (1, 1)), ((0, 0), (1, 0)))

scr = win = 0
memory, bitmaps = [], []


def rnd(n):
    return random.getrandbits(16) % n


def box(rp, x, y, w, h, pen):
    CALL(GFX, -342, a1=rp, d0=pen)                                       # SetAPen
    CALL(GFX, -306, a1=rp, d0=x, d1=y, d2=x + w - 1, d3=y + h - 1)       # RectFill


def wait_frame():
    CALL(GFX, -270)                                                      # WaitTOF


def copper_sky():
    # the copper changes the background (colour 0) every 8 lines: a free gradient
    ucl = alloc_vec(12, MEMF_PUBLIC | MEMF_CLEAR)                        # CloseScreen frees it
    gfx.UCopperListInit(ucl, 96)
    for i in range(32):
        r = 1 + (i * i) // 160
        g = 0 if i < 20 else (i - 20) // 4
        b = 2 + (i * 6) // 31 if i < 22 else 6 - (i - 22) // 4
        gfx.CWait(ucl, i * 8, 0)
        gfx.CBump(ucl)
        gfx.CMove(ucl, 0xDFF180, r << 8 | g << 4 | b)
        gfx.CBump(ucl)
    gfx.CWait(ucl, 10000, 255)
    gfx.CBump(ucl)
    poke_l(scr + 44 + 20, ucl)                                           # ViewPort.UCopIns
    intu.RethinkDisplay()


class Sound:
    AUD, DMACON = 0xDFF0A0, 0xDFF096
    NOTES = {"C": 424, "D": 378, "E": 336, "G": 283, "A": 252, "c": 212, "d": 189, "e": 168, ".": 0}
    MELODY = "E.G.A.c.A.G.E.D.E.G.A.d.c.A.G...C.E.G.A.G.E.D.C.D.E.G.E.D.C.A..."
    BASS = "C...G...A...E...C...G...D...G...A...E...G...C...D...G...C...C..."

    def __init__(self):
        self.chip = alloc_vec(32 + 32 + 512, MEMF_CHIP | MEMF_CLEAR)
        if not self.chip:
            raise MemoryError("out of Chip memory")
        memory.append(self.chip)
        square = bytes((60 if i < 12 else 196) for i in range(32))
        soft = bytes(((i * 8 if i < 16 else (31 - i) * 8) - 64) & 255 for i in range(32))
        noise = bytes(random.getrandbits(8) for i in range(512))
        poke_bytes(self.chip, soft + square + noise)
        for n, (start, size) in enumerate(((0, 32), (0, 32), (32, 32), (64, 512))):
            r = self.AUD + n * 16
            poke_l(r, self.chip + start)
            poke_w(r + 4, size // 2)
            poke_w(r + 6, 400)
            poke_w(r + 8, 0)
        poke_w(self.DMACON, 0x800F)
        self.music = True
        self.step, self.due = 0, time.ticks_ms()
        self.effect = []          # [(period, volume, ms)] on channel 2
        self.until = self.noise_until = 0

    def voice(self, n, period, volume):
        if period:
            poke_w(self.AUD + n * 16 + 6, period)
        poke_w(self.AUD + n * 16 + 8, volume if period else 0)

    def play(self, *periods, ms=60, volume=40):
        self.effect = [(p, volume, ms) for p in periods]
        self.until = time.ticks_ms()

    def thud(self):
        self.voice(3, 700, 36)
        self.noise_until = time.ticks_add(time.ticks_ms(), 70)

    def tick(self):
        now = time.ticks_ms()
        if time.ticks_diff(now, self.until) >= 0:
            if self.effect:
                period, volume, ms = self.effect.pop(0)
                self.voice(2, period, volume)
                self.until = time.ticks_add(now, ms)
            else:
                poke_w(self.AUD + 40, 0)
        if time.ticks_diff(now, self.noise_until) >= 0:
            poke_w(self.AUD + 56, 0)
        if time.ticks_diff(now, self.due) >= 0:
            self.due = time.ticks_add(now, 170)
            i = self.step % len(self.MELODY)
            self.voice(0, self.NOTES[self.MELODY[i]], 22 if self.music else 0)
            low = self.NOTES[self.BASS[i % len(self.BASS)]]
            if low:
                self.voice(1, low * 4, 26 if self.music else 0)
            self.step += 1

    def silence(self):
        poke_w(self.DMACON, 0x000F)
        for n in range(4):
            poke_w(self.AUD + n * 16 + 8, 0)


def open_screen():
    global scr, win
    tags = taglist(SA_Width=320, SA_Height=256, SA_Depth=4, SA_Quiet=1, SA_ShowTitle=0, SA_Type=15)
    scr = intu.OpenScreenTagList(0, tags)
    tags.close()
    if not scr:
        raise RuntimeError("cannot open the screen")
    table = alloc_vec(32, MEMF_CLEAR)
    memory.append(table)
    for i, rgb in enumerate(PALETTE):
        poke_w(table + 2 * i, rgb)
    gfx.LoadRGB4(scr + 44, table, 16)
    tags = taglist(WA_CustomScreen=scr, WA_Left=0, WA_Top=0, WA_Width=320, WA_Height=256, WA_Backdrop=1,
                   WA_Borderless=1, WA_Activate=1, WA_RMBTrap=1, WA_IDCMP=0x400)
    win = intu.OpenWindowTagList(0, tags)
    tags.close()
    if not win:
        raise RuntimeError("cannot open the window")
    blank = alloc_vec(16, MEMF_CHIP | MEMF_CLEAR)            # empty mouse pointer
    memory.append(blank)
    CALL(intu.base, -270, a0=win, a1=blank, d0=1, d1=16, d2=0, d3=0)     # SetPointer


def make_tiles():
    # stones are drawn once into memory; afterwards the blitter only copies them
    bm = gfx.AllocBitMap(7 * C, C, 4, 3, 0)
    if not bm:
        raise MemoryError("out of Chip memory")
    bitmaps.append(bm)
    rp = alloc_vec(120, MEMF_CLEAR)
    memory.append(rp)
    gfx.InitRastPort(rp)
    poke_l(rp + 4, bm)
    box(rp, 7, 7, 2, 2, 15)                                  # 0: empty cell with a dot
    for n in range(1, 5):
        x, light = n * C, 3 * n
        box(rp, x + 2, 1, 12, 14, light + 1)
        box(rp, x + 1, 2, 14, 12, light + 1)
        box(rp, x + 3, 1, 10, 2, light)                      # light top and left edge
        box(rp, x + 1, 3, 2, 10, light)
        box(rp, x + 3, 13, 10, 2, light + 2)                 # dark bottom and right edge
        box(rp, x + 13, 3, 2, 10, light + 2)
        box(rp, x + 4, 4, 3, 2, 2)                           # glint
        box(rp, x + 4, 6, 1, 1, 2)
    x = SPARK * C
    for k in range(7):                                        # spark: a white star with a gold rim
        box(rp, x + 7 - k, 1 + k, 2 + 2 * k, 1, 2 if k > 2 else 3)
        box(rp, x + 7 - k, 14 - k, 2 + 2 * k, 1, 2 if k > 2 else 3)
    box(rp, 6 * C + 1, 1, 14, 14, 2)                          # 6: flash when vanishing
    return bm


class Game:
    def __init__(self):
        self.rp = peek_l(win + 50)
        self.port = peek_l(win + 86)
        self.tiles = make_tiles()
        self.sound = Sound()
        self.buf = alloc_vec(64, MEMF_CLEAR)
        memory.append(self.buf)
        self.best = 0
        self.joy = 0
        self.quit = False
        self.background()
        self.reset()

    def tile(self, n, px, py):
        CALL(GFX, -606, a0=self.tiles, d0=n * C, d1=0, a1=self.rp, d2=px, d3=py, d4=C, d5=C, d6=0xC0)

    def text(self, x, y, s, pen=2, back=0):
        raw = s.encode()[:40]
        poke_bytes(self.buf, raw)
        gfx.SetAPen(self.rp, pen)
        gfx.SetBPen(self.rp, back)
        gfx.SetDrMd(self.rp, 1)
        gfx.Move(self.rp, x, y)
        gfx.Text(self.rp, self.buf, len(raw))

    def background(self):
        rp = self.rp
        box(rp, 0, 0, 320, 256, 0)
        for i, pen in enumerate((5, 4, 3)):                   # amber frame of the board
            d = 6 - 2 * i
            box(rp, LEFT - d, TOP - d, W * C + 2 * d, H * C + 2 * d, pen)
        box(rp, LEFT, TOP, W * C, H * C, 0)
        x = 190
        self.text(x, 36, "AMBER", 3)
        box(rp, x, 40, 64, 2, 4)
        for y, label in ((64, "SCORE"), (96, "BEST"), (128, "LEVEL"), (160, "NEXT")):
            self.text(x, y, label, 15)
        for y, s in ((206, "arrows move"), (216, "up rotate"), (226, "space drop"), (236, "P pause"), (246, "M music Esc")):
            self.text(x, y, s, 15)

    def reset(self):
        self.board = bytearray(W * H)
        self.shown = bytearray([255] * (W * H))
        self.score, self.cleared, self.count = 0, 0, 0
        self.over, self.paused = False, False
        self.next = self.new_piece()
        self.spawn()
        self.panel()
        self.refresh()

    def new_piece(self):
        self.count += 1
        if self.count % 14 == 0:
            return [[0, 0, SPARK]]
        colours = 4 if self.cleared >= 24 else 3
        return [[x, y, 1 + rnd(colours)] for x, y in SHAPES[rnd(len(SHAPES))]]

    def spawn(self):
        self.piece, self.next = self.next, self.new_piece()
        self.px, self.py = 3, 0
        self.last = time.ticks_ms()
        if not self.fits(self.piece, self.px, self.py):
            self.over = True

    @micropython.native
    def fits(self, piece, px, py):
        board = self.board
        for x, y, _ in piece:
            x, y = x + px, y + py
            if x < 0 or x >= W or y >= H or (y >= 0 and board[y * W + x]):
                return False
        return True

    def move(self, dx, dy):
        if self.fits(self.piece, self.px + dx, self.py + dy):
            self.px += dx
            self.py += dy
            return True
        return False

    def rotate(self):
        turned = [[-y, x, c] for x, y, c in self.piece]
        mx, my = min(p[0] for p in turned), min(p[1] for p in turned)
        turned = [[x - mx, y - my, c] for x, y, c in turned]
        for kick in (0, -1, 1, -2):
            if self.fits(turned, self.px + kick, self.py):
                self.piece, self.px = turned, self.px + kick
                return

    @micropython.native
    def refresh(self):
        # only the cells that changed are drawn: nothing flickers
        want = bytearray(self.board)
        if not self.over:
            for x, y, c in self.piece:
                y += self.py
                if 0 <= y < H:
                    want[y * W + x + self.px] = c
        shown = self.shown
        changed = []
        for i in range(W * H):
            if want[i] != shown[i]:
                changed.append(i)
        if changed:
            wait_frame()
            for i in changed:
                self.tile(want[i], LEFT + i % W * C, TOP + i // W * C)
            self.shown = want

    def panel(self):
        self.best = max(self.best, self.score)
        x = 190
        self.text(x, 76, "%-8d" % self.score)
        self.text(x, 108, "%-8d" % self.best)
        self.text(x, 140, "%-8d" % (1 + self.cleared // 20))
        cells = dict(((px, py), c) for px, py, c in self.next)
        for y in range(2):
            for px in range(3):
                c = cells.get((px, y), 0)
                if c:
                    self.tile(c, x + px * C, 166 + y * C)
                else:
                    box(self.rp, x + px * C, 166 + y * C, C, C, 0)

    @micropython.native
    def groups(self):
        board = self.board
        seen = bytearray(W * H)
        gone = []
        for start in range(W * H):
            colour = board[start]
            if not colour or seen[start]:
                continue
            seen[start] = 1
            group, todo = [], [start]
            while todo:
                i = todo.pop()
                group.append(i)
                x = i % W
                for n in (i + 1 if x < W - 1 else -1, i - 1 if x else -1, i + W, i - W):
                    if 0 <= n < W * H and not seen[n] and board[n] == colour:
                        seen[n] = 1
                        todo.append(n)
            if len(group) >= 4:
                gone += group
        return gone

    def fall(self):
        board = self.board
        for x in range(W):
            column = [board[i] for i in range(x, W * H, W) if board[i]]
            column = [0] * (H - len(column)) + column
            for y in range(H):
                board[y * W + x] = column[y]

    def pause_frames(self, n):
        for _ in range(n):
            self.sound.tick()
            wait_frame()

    def vanish(self, gone, chain=1):
        high = max(70, 250 - 40 * chain)
        self.sound.play(high + 90, high + 50, high + 20, high, ms=50)
        wait_frame()
        for flash in (6, 0, 6):
            for i in gone:
                self.tile(flash, LEFT + i % W * C, TOP + i // W * C)
            self.pause_frames(4)
        for i in gone:
            self.shown[i] = 6
            self.board[i] = 0
        self.refresh_board()
        self.pause_frames(5)
        self.fall()
        self.refresh_board()

    def refresh_board(self):
        piece, self.piece = self.piece, []
        self.refresh()
        self.piece = piece

    def land(self):
        spark = None
        for x, y, c in self.piece:
            x, y = x + self.px, y + self.py
            if c == SPARK:
                spark = (x, y)
            elif y >= 0:
                self.board[y * W + x] = c
        self.piece = []
        self.sound.thud()
        if spark:
            x, y = spark
            under = self.board[(y + 1) * W + x] if y + 1 < H else 0
            if under:
                gone = [i for i in range(W * H) if self.board[i] == under]
                self.sound.play(400, 300, 220, 160, 120, 90, ms=45, volume=50)
                self.score += 5 * len(gone)
                self.cleared += len(gone)
                self.vanish(gone)
        chain = 1
        gone = self.groups()
        while gone:
            self.score += 10 * len(gone) * chain
            self.cleared += len(gone)
            self.vanish(gone, chain)
            chain += 1
            gone = self.groups()
        self.score += 1
        self.spawn()
        self.panel()
        if self.over:
            self.sound.play(250, 300, 360, 430, 520, ms=140, volume=50)

    def drop(self):
        while self.move(0, 1):
            self.score += 1
        self.refresh()
        self.land()

    def message(self, line):
        y = TOP + 96
        box(self.rp, LEFT + 8, y, W * C - 16, 32, 1)
        self.text(LEFT + (W * C - 8 * len(line)) // 2, y + 19, line, 3, 1)

    def key(self, code):
        if code == 0x45:
            self.quit = True
        elif code == 0x37:                                   # M
            self.sound.music = not self.sound.music
        elif code == 0x44 and self.over:
            self.reset()
        elif code == 0x19 and not self.over:
            self.paused = not self.paused
            if self.paused:
                self.message("PAUSE")
            else:
                self.shown = bytearray([255] * (W * H))
                self.last = time.ticks_ms()
                self.refresh()
        elif not (self.over or self.paused):
            if code == 0x4F or code == 0x4E:
                if self.move(-1 if code == 0x4F else 1, 0):
                    self.sound.play(200, ms=25, volume=24)
            elif code == 0x4C:
                self.rotate()
                self.sound.play(160, 130, ms=30, volume=28)
            elif code == 0x4D:
                if self.move(0, 1):
                    self.score += 1
            elif code == 0x40:
                self.drop()
                if self.over:
                    self.message("GAME OVER Enter")
                return
            self.refresh()

    def read_input(self):
        while True:
            msg = CALL(GT, -72, a0=self.port)                # GT_GetIMsg
            if not msg:
                break
            code = peek_w(msg + 24)
            CALL(GT, -78, a1=msg)                            # GT_ReplyIMsg
            if not code & 0x80:
                self.key(code)
        joy = peek_w(0xDFF00C)
        state = (1 if joy & 0x200 else 0) | (2 if joy & 2 else 0) | (4 if (joy ^ (joy >> 1)) & 1 else 0) \
            | (8 if not peek_b(0xBFE001) & 0x80 else 0)
        new, self.joy = state & ~self.joy, state
        for bit, code in ((1, 0x4F), (2, 0x4E), (4, 0x4D), (8, 0x4C)):
            if new & bit:
                self.key(code)

    def run(self):
        while not self.quit:
            self.read_input()
            wait = max(120, 800 - 70 * (self.cleared // 20))
            if not (self.over or self.paused) and time.ticks_diff(time.ticks_ms(), self.last) >= wait:
                self.last = time.ticks_ms()
                if not self.move(0, 1):
                    self.land()
                    if self.over:
                        self.message("GAME OVER Enter")
                self.refresh()
            self.sound.tick()
            wait_frame()


def main():
    global scr, win
    try:
        open_screen()
        copper_sky()
        game = Game()
        game.run()
    finally:
        poke_w(0xDFF096, 0x000F)                             # silence
        for n in range(4):
            poke_w(0xDFF0A8 + n * 16, 0)
        if win:
            intu.CloseWindow(win)
        if scr:
            intu.CloseScreen(scr)
        CALL(GFX, -228)                                      # WaitBlit
        for bm in bitmaps:
            gfx.FreeBitMap(bm)
        for block in memory:
            free_vec(block)
        del memory[:], bitmaps[:]
        win = scr = 0


main()
