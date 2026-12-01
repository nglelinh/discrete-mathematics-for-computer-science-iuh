"""Reel 9:16 — Chữ ễ thành E1 BB 85, đọc nhầm ra á»… (bài 09-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5

# 0x1EC5 = 0001 1110 1100 0101
BITS = [0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1]
# split 4 + 6 + 6
SPLITS = [(0, 4), (4, 10), (10, 16)]
# UTF-8 bytes
B1 = [1, 1, 1, 0, 0, 0, 0, 1]  # E1
B2 = [1, 0, 1, 1, 1, 0, 1, 1]  # BB
B3 = [1, 0, 0, 0, 0, 1, 0, 1]  # 85
# prefix lengths (dim)
PREF = [4, 2, 2]

SIZE = 0.40
GAP = 0.055
GGAP = 0.20  # nibble group gap
BY = 2.55


def nibble_x(j):
    # 16 bits in 4 nibble groups
    g, k = divmod(j, 4)
    group_w = 4 * SIZE + 3 * GAP
    span = 4 * group_w + 3 * GGAP
    ox = -span / 2 + group_w / 2
    gx = ox + g * (group_w + GGAP)
    return gx + (k - 1.5) * (SIZE + GAP)


def split_x(j):
    # regroup as 4 + 6 + 6, ignoring hex nibble boundaries
    if j < 4:
        g, k, n = 0, j, 4
    elif j < 10:
        g, k, n = 1, j - 4, 6
    else:
        g, k, n = 2, j - 10, 6
    widths = [4 * SIZE + 3 * GAP, 6 * SIZE + 5 * GAP, 6 * SIZE + 5 * GAP]
    sgap = 0.32
    span = sum(widths) + 2 * sgap
    ox = -span / 2
    x0 = ox + sum(widths[i] + sgap for i in range(g)) + widths[g] / 2
    return x0 + (k - (n - 1) / 2) * (SIZE + GAP)


def bit_box(on, pos, size=SIZE, fs=22, oncol=GOLD):
    col = oncol if on else SOFT
    b = RoundedRectangle(
        width=size, height=size, corner_radius=0.08,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    b.move_to(pos)
    t = Text("1" if on else "0", font=BODY_FONT, font_size=fs,
             color=oncol if on else DIM)
    t.move_to(pos)
    return b, t


def name_card(text, color, pos, sub, subcol=DIM):
    box = RoundedRectangle(width=3.70, height=1.70, corner_radius=0.14,
                           color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    box.move_to(pos)
    lab = Text(text, font=BODY_FONT, font_size=32, color=color)
    if lab.width > 3.30:
        lab.scale_to_fit_width(3.30)
    lab.move_to([pos[0], pos[1] + 0.18, 0])
    s = Text(sub, font=BODY_FONT, font_size=16, color=subcol)
    if s.width > 3.30:
        s.scale_to_fit_width(3.30)
    s.move_to([pos[0], pos[1] - 0.48, 0])
    return VGroup(box, lab, s)


def utf_row(bits, pref, y, hx, hxcol=GOLD):
    """One UTF-8 byte as a horizontal row; hex sits to the right."""
    n = 8
    sz, gp = 0.42, 0.06
    span = n * sz + (n - 1) * gp
    cx = -0.85
    ox = cx - span / 2 + sz / 2
    boxes, digits = [], []
    for i, b in enumerate(bits):
        col = GOLD if i >= pref else SOFT
        pos = [ox + i * (sz + gp), y, 0]
        box, d = bit_box(b, pos, size=sz, fs=18, oncol=col)
        boxes.append(box)
        digits.append(d)
    frame = RoundedRectangle(width=span + 0.30, height=sz + 0.36, corner_radius=0.10,
                             color=SOFT, fill_opacity=0, stroke_width=1.6)
    frame.move_to([cx, y, 0])
    h = Text(hx, font=BODY_FONT, font_size=28, color=hxcol)
    h.move_to([3.15, y, 0])
    return boxes, digits, frame, h


class MojiNguyen(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Nguyễn thành Nguyá»…n?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + PAD)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        good = name_card("Nguyễn", GOLD, [-2.15, 3.15, 0], "đúng")
        bad = name_card("Nguyá»…n", WARN, [2.15, 3.15, 0], "hiện ra")
        say("Tên Nguyễn hiện ra Nguyá»…n. Byte nào bị mất?",
            [FadeIn(good), FadeIn(bad)], hold=5.0, mark="hook")

        t2 = make_title("Chữ ễ")
        ch = Text("ễ", font=BODY_FONT, font_size=96, color=GOLD)
        ch.move_to([0, 3.20, 0])
        cp = Text("U+1EC5", font=BODY_FONT, font_size=32, color=INK)
        cp.move_to([0, 1.70, 0])
        say("Thủ phạm là chữ ễ: mã Unicode U+1EC5. Cùng một mã số, nhiều cách ghi thành byte.",
            [ReplacementTransform(title, t2), FadeOut(good), FadeOut(bad),
             FadeIn(ch), FadeIn(cp)],
            hold=5.2, mark="letter")
        title = t2

        rng = Text("U+0800  đến  U+FFFF   →   3 byte", font=BODY_FONT, font_size=22, color=SOFT)
        if rng.width > 8.1:
            rng.scale_to_fit_width(8.1)
        rng.move_to([0, 0.55, 0])
        pat = Text("1110xxxx   10xxxxxx   10xxxxxx", font=BODY_FONT, font_size=24, color=GOLD)
        if pat.width > 8.1:
            pat.scale_to_fit_width(8.1)
        pat.move_to([0, -0.35, 0])
        say("Vì 1EC5 nằm từ 0800 đến FFFF, UTF-8 dùng mẫu ba byte: 1110, rồi hai byte bắt đầu bằng 10.",
            [FadeIn(rng), FadeIn(pat)], hold=5.4, mark="range")

        t3 = make_title("Mười sáu bit")
        boxes, digits, nibs = [], [], []
        for j in range(16):
            b, d = bit_box(BITS[j], [nibble_x(j), BY, 0])
            boxes.append(b)
            digits.append(d)
        for g, lab in enumerate("1EC5"):
            group_w = 4 * SIZE + 3 * GAP
            span = 4 * group_w + 3 * GGAP
            ox = -span / 2 + group_w / 2
            gx = ox + g * (group_w + GGAP)
            nb = Text(lab, font=BODY_FONT, font_size=20, color=SOFT)
            nb.move_to([gx, BY + 0.62, 0])
            nibs.append(nb)
        hx = Text("0x1EC5", font=BODY_FONT, font_size=26, color=GOLD)
        hx.move_to([0, 1.35, 0])
        say("Đổi 0x1EC5 sang nhị phân: mười sáu bit, bốn chữ số hex 1, E, C, 5.",
            [ReplacementTransform(title, t3), FadeOut(ch), FadeOut(cp),
             FadeOut(rng), FadeOut(pat),
             *[FadeIn(b) for b in boxes], *[FadeIn(d) for d in digits],
             *[FadeIn(n) for n in nibs], FadeIn(hx)],
            hold=5.2, mark="bits")
        title = t3

        # regroup 4+6+6, sliding bits off hex nibble boundaries
        def group_center(a, b):
            return (split_x(a) + split_x(b - 1)) / 2

        braces, blabs = [], []
        for (a, b), lab in zip(SPLITS, ["4 bit", "6 bit", "6 bit"]):
            bar = Line(
                [split_x(a) - SIZE / 2, BY - 0.48, 0],
                [split_x(b - 1) + SIZE / 2, BY - 0.48, 0],
                color=GOLD, stroke_width=2.4,
            )
            tick_l = Line(
                [split_x(a) - SIZE / 2, BY - 0.38, 0],
                [split_x(a) - SIZE / 2, BY - 0.48, 0],
                color=GOLD, stroke_width=2.4,
            )
            tick_r = Line(
                [split_x(b - 1) + SIZE / 2, BY - 0.38, 0],
                [split_x(b - 1) + SIZE / 2, BY - 0.48, 0],
                color=GOLD, stroke_width=2.4,
            )
            lb = Text(lab, font=BODY_FONT, font_size=16, color=GOLD)
            lb.move_to([group_center(a, b), BY - 0.82, 0])
            braces.append(VGroup(bar, tick_l, tick_r))
            blabs.append(lb)

        moves = []
        for j in range(16):
            pos = [split_x(j), BY, 0]
            moves.append(boxes[j].animate.move_to(pos))
            moves.append(digits[j].animate.move_to(pos))
        say("Không cắt theo chữ số hex. Cắt 4 bit, rồi 6, rồi 6 — vừa khít mẫu ba byte.",
            [FadeOut(n) for n in nibs] + [FadeOut(hx)] + moves
            + [FadeIn(br) for br in braces] + [FadeIn(lb) for lb in blabs],
            hold=5.2, mark="split")

        t4 = make_title("Điền vào mẫu UTF-8")
        ROW_Y = [2.90, 1.70, 0.50]
        all_bb, all_dd, frames, hexs = [], [], [], []
        for bits, pref, y, hxlab in zip((B1, B2, B3), PREF, ROW_Y, ("E1", "BB", "85")):
            bb, dd, fr, h = utf_row(bits, pref, y, hxlab)
            all_bb.append(bb)
            all_dd.append(dd)
            frames.append(fr)
            hexs.append(h)
        fill_in = []
        for bb, dd, fr in zip(all_bb, all_dd, frames):
            fill_in += [FadeIn(fr)] + [FadeIn(b) for b in bb] + [FadeIn(d) for d in dd]
        say("Byte một: 1110 rồi bốn bit 0001. Hai byte sau: 10 rồi sáu bit còn lại.",
            [ReplacementTransform(title, t4)]
            + [FadeOut(b) for b in boxes] + [FadeOut(d) for d in digits]
            + [FadeOut(br) for br in braces] + [FadeOut(lb) for lb in blabs]
            + fill_in,
            hold=5.4, mark="fill")
        title = t4

        say("Đổi sang hex: 11100001 là E1, 10111011 là BB, 10000101 là 85.",
            [FadeIn(h) for h in hexs], hold=5.2, mark="hex")

        t5 = make_title("Đọc nhầm Latin-1")
        cards = []
        for x, glyph, hxlab in zip([-2.60, 0.00, 2.60], ("á", "»", "…"), ("E1", "BB", "85")):
            box = RoundedRectangle(width=2.30, height=1.30, corner_radius=0.12,
                                   color=WARN, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
            box.move_to([x, -1.15, 0])
            g = Text(glyph, font=BODY_FONT, font_size=40, color=WARN)
            g.move_to([x, -0.98, 0])
            s = Text(hxlab + "  →  " + glyph, font=BODY_FONT, font_size=16, color=SOFT)
            if s.width > 2.10:
                s.scale_to_fit_width(2.10)
            s.move_to([x, -1.50, 0])
            cards.append(VGroup(box, g, s))
        say("Đọc nhầm Latin-1: mỗi byte một chữ. E1 là á, BB là », 85 là dấu chấm lửng.",
            [ReplacementTransform(title, t5)] + [FadeIn(c) for c in cards],
            hold=5.4, mark="latin")
        title = t5

        t6 = make_title("Không mất byte")
        dump_l = Text("4E 67 75 79", font=BODY_FONT, font_size=22, color=INK)
        dump_m = Text("E1 BB 85", font=BODY_FONT, font_size=22, color=GOLD)
        dump_r = Text("6E", font=BODY_FONT, font_size=22, color=INK)
        dump = VGroup(dump_l, dump_m, dump_r).arrange(RIGHT, buff=0.28)
        if dump.width > 8.1:
            dump.scale_to_fit_width(8.1)
        dump.move_to([0, 3.85, 0])
        good2 = name_card("Nguyễn", GOLD, [-2.15, 1.70, 0], "UTF-8 đúng")
        bad2 = name_card("Nguyá»…n", WARN, [2.15, 1.70, 0], "Latin-1 sai")
        fade_utf = []
        for bb, dd, fr, h in zip(all_bb, all_dd, frames, hexs):
            fade_utf += [FadeOut(fr)] + [FadeOut(b) for b in bb] + [FadeOut(d) for d in dd] + [FadeOut(h)]
        say("Cùng dãy E1 BB 85. Đọc đúng ra ễ, đọc sai thành á»…. Không mất byte, sai bảng tra.",
            [ReplacementTransform(title, t6), FadeIn(dump)]
            + [FadeOut(c) for c in cards] + fade_utf
            + [FadeIn(good2), FadeIn(bad2)],
            hold=5.4, mark="boom")
        title = t6

        t7 = make_title("Hai lớp, một bảng")
        moral = Text("Unicode là mã số.  UTF-8 là dãy byte.", font=BODY_FONT, font_size=24, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to([0, 2.20, 0])
        say("Unicode gán mã số cho từng chữ. UTF-8 ghi mã số thành byte. Hai đầu phải cùng một bảng.",
            [ReplacementTransform(title, t7), FadeOut(good2), FadeOut(bad2), FadeOut(dump), FadeIn(moral)],
            hold=5.2, mark="moral")
        title = t7

        t8 = make_title("Đố bạn")
        q = Text("é  =  U+00E9   →   UTF-8?   đọc nhầm?", font=BODY_FONT, font_size=24, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(moral)
        say("Đố bạn: chữ é, mã U+00E9, UTF-8 ra hai byte nào? Nếu đọc nhầm Latin-1 thì hiện chữ gì? Viết ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t8), FadeTransform(moral, q)],
            hold=5.6, mark="puzzle")
        title = t8

        self.wait(0.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_mojibake.txt")
