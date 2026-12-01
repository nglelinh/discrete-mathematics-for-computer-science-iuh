"""Reel 9:16 — Đa thức trọng số mã chẵn lẻ 3 bit, lỗi lọt lưới (bài 11-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5

# 3-bit words, row-major
WORDS = ["000", "001", "010", "011", "100", "101", "110", "111"]
EVEN = {0, 3, 5, 6}  # 000, 011, 101, 110
WTS = [0, 1, 1, 2, 1, 2, 2, 3]
XS = [-2.85, -0.95, 0.95, 2.85]
YS = [3.15, 1.75]


def card_pos(j):
    return [XS[j % 4], YS[j // 4], 0]


def word_card(bits, pos, color=SOFT, vcolor=INK):
    box = RoundedRectangle(
        width=1.70, height=1.10, corner_radius=0.12,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2,
    )
    box.move_to(pos)
    t = Text(bits, font=BODY_FONT, font_size=24, color=vcolor)
    t.move_to(pos)
    return box, t


class ParityWeight(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Lỗi lọt lưới?")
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

        send = word_card("000", [-2.15, 2.90, 0], color=GOLD, vcolor=GOLD)
        recv = word_card("011", [2.15, 2.90, 0], color=WARN, vcolor=WARN)
        sl = Text("gửi", font=BODY_FONT, font_size=16, color=DIM)
        sl.move_to([-2.15, 2.05, 0])
        rl = Text("nhận", font=BODY_FONT, font_size=16, color=DIM)
        rl.move_to([2.15, 2.05, 0])
        arr = Arrow(
            [-1.20, 2.90, 0], [1.20, 2.90, 0],
            buff=0.08, color=SOFT, stroke_width=3.0, max_tip_length_to_length_ratio=0.12,
        )
        say("Gửi 000, kênh lật hai bit, nhận 011. Máy thấy một từ mã hợp lệ. Lỗi nào đã lọt?",
            [FadeIn(send[0]), FadeIn(send[1]), FadeIn(recv[0]), FadeIn(recv[1]),
             FadeIn(sl), FadeIn(rl), FadeIn(arr)],
            hold=5.2, mark="hook")

        t2 = make_title("Tám chuỗi 3 bit")
        boxes, digits = [], []
        for j, w in enumerate(WORDS):
            b, d = word_card(w, card_pos(j))
            boxes.append(b)
            digits.append(d)
        say("Tám chuỗi 3 bit, từ 000 đến 111. Mỗi chuỗi một số bit 1 — trọng số Hamming.",
            [ReplacementTransform(title, t2),
             FadeOut(send[0]), FadeOut(send[1]), FadeOut(recv[0]), FadeOut(recv[1]),
             FadeOut(sl), FadeOut(rl), FadeOut(arr)]
            + [FadeIn(b) for b in boxes] + [FadeIn(d) for d in digits],
            hold=5.0, mark="eight")
        title = t2

        t3 = make_title("Chẵn được giữ")
        painted_b, painted_d = [], []
        paint_anims = []
        for j in range(8):
            if j in EVEN:
                nb, nd = word_card(WORDS[j], card_pos(j), color=GOLD, vcolor=GOLD)
            else:
                nb, nd = word_card(WORDS[j], card_pos(j), color=DIM, vcolor=DIM)
            painted_b.append(nb)
            painted_d.append(nd)
            paint_anims += [FadeTransform(boxes[j], nb), FadeTransform(digits[j], nd)]
        even_lab = Text("chẵn: giữ", font=BODY_FONT, font_size=18, color=GOLD)
        odd_lab = Text("lẻ: loại", font=BODY_FONT, font_size=18, color=DIM)
        even_lab.move_to([-2.85, 0.85, 0])
        odd_lab.move_to([2.85, 0.85, 0])
        say("Từ mã kiểm tra chẵn lẻ: giữ những chuỗi có số bit 1 chẵn. Bốn cái vàng, bốn cái lẻ bị loại.",
            [ReplacementTransform(title, t3)] + paint_anims + [FadeIn(even_lab), FadeIn(odd_lab)],
            hold=5.4, mark="even")
        title = t3
        boxes, digits = painted_b, painted_d

        # weights on even cards
        t4 = make_title("Trọng số")
        wt_line = Text("000:  wt 0        011, 101, 110:  wt 2", font=BODY_FONT, font_size=20, color=GOLD)
        if wt_line.width > 8.1:
            wt_line.scale_to_fit_width(8.1)
        wt_line.move_to([0, 0.70, 0])
        say("000 không có bit 1, trọng số 0. Ba từ kia mỗi từ hai bit 1, trọng số 2.",
            [ReplacementTransform(title, t4), FadeOut(even_lab), FadeOut(odd_lab), FadeIn(wt_line)],
            hold=5.2, mark="weights")
        title = t4

        t5 = make_title("Đa thức trọng số")
        poly = Text("W(x)  =  1  +  3x²", font=BODY_FONT, font_size=28, color=GOLD)
        if poly.width > 8.1:
            poly.scale_to_fit_width(8.1)
        poly.move_to([0, -0.15, 0])
        say("Đóng thành đa thức: một từ trọng số 0, ba từ trọng số 2. W(x) bằng 1 cộng 3x bình.",
            [ReplacementTransform(title, t5), FadeOut(wt_line), FadeIn(poly)],
            hold=5.2, mark="poly")
        title = t5

        t6 = make_title("Lật đúng hai bit")
        # clear odd cards so arrows do not cross their glyphs
        fade_odd = []
        for j in range(8):
            if j not in EVEN:
                fade_odd += [FadeOut(boxes[j]), FadeOut(digits[j])]
        arrows = []
        src = card_pos(0)
        # 000 → 011 horizontal through emptied mid cells
        arrows.append(Arrow(
            [src[0] + 0.95, src[1], 0],
            [card_pos(3)[0] - 0.95, card_pos(3)[1], 0],
            buff=0.06, color=WARN, stroke_width=2.6, max_tip_length_to_length_ratio=0.14,
        ))
        # 000 → 101 and 110, leaving from the bottom of 000
        for dst_j in (5, 6):
            dst = card_pos(dst_j)
            arrows.append(Arrow(
                [src[0] + 0.35, src[1] - 0.58, 0],
                [dst[0], dst[1] + 0.58, 0],
                buff=0.06, color=WARN, stroke_width=2.6, max_tip_length_to_length_ratio=0.16,
            ))
        say("Từ 000, lật đúng hai bit: đến 011, 101, hoặc 110. Cả ba vẫn là từ mã hợp lệ.",
            [ReplacementTransform(title, t6)] + fade_odd + [FadeIn(a) for a in arrows],
            hold=5.4, mark="flips")
        title = t6

        t7 = make_title("Một bit thì bị bắt")
        # mark the 3 odd neighbors of 000: 001, 010, 100
        caught_anims = [FadeOut(a) for a in arrows]
        for j in (1, 2, 4):
            nb, nd = word_card(WORDS[j], card_pos(j), color=WARN, vcolor=WARN)
            caught_anims += [FadeIn(nb), FadeIn(nd)]
            boxes[j], digits[j] = nb, nd
        det = Text("lật 1 bit  →  phát hiện", font=BODY_FONT, font_size=22, color=WARN)
        if det.width > 8.1:
            det.scale_to_fit_width(8.1)
        det.move_to([0, -1.05, 0])
        say("Lật đúng một bit ra chuỗi lẻ: máy phát hiện. Chỉ lật hai bit mới lọt, vì vẫn chẵn.",
            [ReplacementTransform(title, t7)] + caught_anims + [FadeIn(det)],
            hold=5.2, mark="detect")
        title = t7

        t8 = make_title("Xác suất lọt")
        calc = Text("3 p² (1−p)    p = 0,01", font=BODY_FONT, font_size=24, color=INK)
        if calc.width > 8.1:
            calc.scale_to_fit_width(8.1)
        calc.move_to([0, -0.15, 0])
        # poly is also at -0.15! Must fade poly or move calc.
        val = Text("=  0,000297   ≈   0,03%", font=BODY_FONT, font_size=26, color=GOLD)
        if val.width > 8.1:
            val.scale_to_fit_width(8.1)
        val.move_to([0, -1.00, 0])
        say("Xác suất lật đúng hai bit, bit còn lại đứng yên: 3 p bình (1 trừ p). Với p bằng 0,01 ra khoảng 0,03%.",
            [ReplacementTransform(title, t8), FadeOut(poly), FadeOut(det), FadeIn(calc), FadeIn(val)],
            hold=5.4, mark="calc")
        title = t8

        t9 = make_title("Đọc từ đa thức")
        form = Text("(1−p)³ [ W(p/(1−p)) − 1 ]", font=BODY_FONT, font_size=24, color=GOLD)
        if form.width > 8.1:
            form.scale_to_fit_width(8.1)
        form.move_to(calc)
        say("Cắm x bằng p trên (1 trừ p) vào W, trừ từ mã gốc, nhân (1 trừ p) mũ 3: ra đúng xác suất lọt lưới.",
            [ReplacementTransform(title, t9), FadeTransform(calc, form)],
            hold=5.4, mark="formula")
        title = t9

        t10 = make_title("Đếm lối lọt")
        moral = Text("Đa thức trọng số đếm đúng các lối lọt lưới.", font=BODY_FONT, font_size=22, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to(form)
        say("Không cần liệt kê từng lần khi mã dài. Đa thức trọng số gói mọi lối lọt vào vài hệ số.",
            [ReplacementTransform(title, t10), FadeTransform(form, moral), FadeOut(val)],
            hold=5.2, mark="moral")
        title = t10

        t11 = make_title("Đố bạn")
        q = Text("Mã lặp {000, 111}:  W(x) = ?   lật mấy bit thì lọt?", font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(moral)
        fade_grid = []
        for j in range(8):
            if boxes[j] is not None and j != 7:  # 111 already faded
                fade_grid += [FadeOut(boxes[j]), FadeOut(digits[j])]
        say("Đố bạn: mã lặp chỉ gồm 000 và 111, đa thức trọng số là gì? Lật bao nhiêu bit thì lỗi lọt lưới? Viết ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t11), FadeTransform(moral, q)] + fade_grid,
            hold=5.6, mark="puzzle")
        title = t11

        self.wait(0.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_parity_weight.txt")
