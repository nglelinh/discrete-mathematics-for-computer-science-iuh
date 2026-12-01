"""Reel 9:16 — Cùng một byte, ba cách đọc (bài 09-00)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5
BITS = [0, 1, 0, 0, 0, 0, 0, 1]  # 0x41 = 65
WTS = [128, 64, 32, 16, 8, 4, 2, 1]
N = 8
SIZE = 0.78
GAP = 0.12
SPAN = N * SIZE + (N - 1) * GAP
OX = -SPAN / 2 + SIZE / 2
BY = 2.55


def bit_pos(j):
    return [OX + j * (SIZE + GAP), BY, 0]


def bit_box(on, pos):
    col = GOLD if on else SOFT
    b = RoundedRectangle(
        width=SIZE, height=SIZE, corner_radius=0.10,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.2,
    )
    b.move_to(pos)
    t = Text("1" if on else "0", font=BODY_FONT, font_size=26,
             color=GOLD if on else DIM)
    t.move_to(pos)
    return b, t


class SameByteThreeViews(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Cùng một byte?")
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

        boxes, digits, weights = [], [], []
        for j in range(N):
            b, d = bit_box(False, bit_pos(j))
            boxes.append(b)
            digits.append(d)
            w = Text(str(WTS[j]), font=BODY_FONT, font_size=16, color=DIM)
            w.move_to([bit_pos(j)[0], BY + 0.72, 0])
            weights.append(w)

        msb = Text("MSB", font=BODY_FONT, font_size=14, color=DIM)
        lsb = Text("LSB", font=BODY_FONT, font_size=14, color=DIM)
        msb.move_to([bit_pos(0)[0], BY - 0.70, 0])
        lsb.move_to([bit_pos(7)[0], BY - 0.70, 0])

        say("Tám công tắc, tám bit. Đây là chữ A, số 65, hay một kênh màu đỏ?",
            [FadeIn(boxes[j]) for j in range(N)]
            + [FadeIn(digits[j]) for j in range(N)]
            + [FadeIn(msb), FadeIn(lsb)],
            hold=5.0, mark="hook")

        t2 = make_title("Trọng số từng bit")
        say("Mỗi vị trí mang một lũy thừa của 2. Từ trái sang: 128, 64, 32, 16, 8, 4, 2, 1.",
            [ReplacementTransform(title, t2)] + [FadeIn(w) for w in weights],
            hold=5.0, mark="weights")
        title = t2

        # turn on bit 1 (value 64), index 1
        nb1, nd1 = bit_box(True, bit_pos(1))
        sumt = Text("64", font=BODY_FONT, font_size=28, color=GOLD)
        sumt.move_to([0, 1.15, 0])
        say("Bật bit 64. Cộng vào tổng: 64.",
            [FadeTransform(boxes[1], nb1), FadeTransform(digits[1], nd1), FadeIn(sumt)],
            hold=4.6, mark="b64")
        boxes[1], digits[1] = nb1, nd1

        nb7, nd7 = bit_box(True, bit_pos(7))
        sum2 = Text("64 + 1  =  65", font=BODY_FONT, font_size=28, color=GOLD)
        if sum2.width > 8.1:
            sum2.scale_to_fit_width(8.1)
        sum2.move_to(sumt)
        say("Bật bit 1. Tổng 64 cộng 1 bằng 65. Đó là số nguyên không dấu của byte này.",
            [FadeTransform(boxes[7], nb7), FadeTransform(digits[7], nd7),
             FadeTransform(sumt, sum2)],
            hold=5.2, mark="b1")
        boxes[7], digits[7] = nb7, nd7
        sumt = sum2

        t3 = make_title("Viết gọn bằng hex")
        left_br = RoundedRectangle(
            width=4 * SIZE + 3 * GAP + 0.08, height=SIZE + 0.22, corner_radius=0.10,
            color=GOLD, fill_opacity=0, stroke_width=2.0,
        )
        right_br = left_br.copy()
        left_br.move_to([(bit_pos(0)[0] + bit_pos(3)[0]) / 2, BY, 0])
        right_br.move_to([(bit_pos(4)[0] + bit_pos(7)[0]) / 2, BY, 0])
        nL = Text("4", font=BODY_FONT, font_size=22, color=GOLD)
        nR = Text("1", font=BODY_FONT, font_size=22, color=GOLD)
        nL.move_to([left_br.get_center()[0], BY - 0.88, 0])
        nR.move_to([right_br.get_center()[0], BY - 0.88, 0])
        say("Gom bốn bit trái: 0100, tức 4. Một chữ hex cho một nibble.",
            [ReplacementTransform(title, t3), FadeIn(left_br), FadeIn(nL),
             FadeOut(msb), FadeOut(lsb)],
            hold=4.8, mark="nibL")
        title = t3

        hx = Text("0x41", font=BODY_FONT, font_size=28, color=GOLD)
        hx.move_to([0, 0.72, 0])
        say("Bốn bit phải: 0001, tức 1. Ghép lại được 0x41. Hai chữ hex đúng một byte.",
            [FadeIn(right_br), FadeIn(nR), FadeTransform(sumt, hx)],
            hold=5.2, mark="hex")
        sumt = hx

        # three interpretation cards
        t4 = make_title("Ba cách đọc")
        def card(label, value, pos, vcolor=INK):
            box = RoundedRectangle(width=2.55, height=1.70, corner_radius=0.12,
                                   color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
            box.move_to(pos)
            lab = Text(label, font=BODY_FONT, font_size=16, color=DIM)
            lab.move_to([pos[0], pos[1] + 0.52, 0])
            val = Text(value, font=BODY_FONT, font_size=32, color=vcolor)
            if val.width > 2.25:
                val.scale_to_fit_width(2.25)
            val.move_to([pos[0], pos[1] - 0.18, 0])
            return box, lab, val

        c1b, c1l, c1v = card("uint8", "65", [-2.70, -0.95, 0], GOLD)
        # first card only this scene; others later. But -0.55 might collide with nibble labels at BY-1.05=1.50? BY=2.55, -1.05=1.50. Cards at -0.55 are below hex at 1.15 and nibbles at 1.50. Wait nibble labels are at 1.50, sumt/hex at 1.15 — OVERLAP with each other!
        # I need to fix: hex was at 1.15, nibble labels at BY-1.05=1.50. Close! And cards at -0.55 are ok below hex.
        # Nibble labels at 1.50 and hex at 1.15 may be tight (0.35 gap). Might overlap visually. I'll fade nibble labels when showing cards, or move hex down later.
        say("Cách đọc một: số nguyên không dấu. Byte này là 65.",
            [ReplacementTransform(title, t4), FadeIn(c1b), FadeIn(c1l), FadeIn(c1v)],
            hold=4.8, mark="num")
        title = t4

        c2b, c2l, c2v = card("ASCII", "A", [0, -0.95, 0], GOLD)
        say("Cách đọc hai: bảng mã ASCII. Cùng byte 0x41, ra chữ A.",
            [FadeIn(c2b), FadeIn(c2l), FadeIn(c2v)],
            hold=4.8, mark="ascii")

        # red card: a red swatch
        c3b = RoundedRectangle(width=2.55, height=1.70, corner_radius=0.12,
                               color="#c44", fill_color="#7a1f1f", fill_opacity=1, stroke_width=2.2)
        c3b.move_to([2.70, -0.95, 0])
        c3l = Text("kênh đỏ", font=BODY_FONT, font_size=16, color=DIM)
        c3l.move_to([2.70, -0.43, 0])
        c3v = Text("65 / 255", font=BODY_FONT, font_size=22, color="#ffb3b3")
        if c3v.width > 2.25:
            c3v.scale_to_fit_width(2.25)
        c3v.move_to([2.70, -1.13, 0])
        say("Cách đọc ba: kênh màu đỏ. 65 trên 255, khoảng một phần tư độ sáng.",
            [FadeIn(c3b), FadeIn(c3l), FadeIn(c3v)],
            hold=5.0, mark="red")

        t5 = make_title("Bit không đổi")
        ban = Text("Cùng mẫu bit, khác kiểu — khác nghĩa.", font=BODY_FONT, font_size=22, color=GOLD)
        if ban.width > 8.1:
            ban.scale_to_fit_width(8.1)
        ban.move_to(sumt)
        say("Tám bit không thay đổi. Đổi cách diễn giải thì ra số, ra chữ, hay ra màu.",
            [ReplacementTransform(title, t5), FadeTransform(sumt, ban),
             FadeOut(nL), FadeOut(nR)],
            hold=5.2, mark="moral")
        title = t5
        sumt = ban

        t6 = make_title("Đố bạn")
        q = Text("Byte 0x48, đọc ASCII, ra chữ nào?", font=BODY_FONT, font_size=24, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(sumt)
        say("Đố bạn: byte 0x48, đọc theo ASCII, ra chữ nào? Viết chữ ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t6), FadeTransform(sumt, q)],
            hold=5.6, mark="puzzle")
        title = t6

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_binary_byte.txt")
