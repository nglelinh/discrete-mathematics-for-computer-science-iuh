"""Reel 9:16 — Giải truy hồi bằng hàm sinh (bài 11-02)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.2

# a(n) = 3^{n+1} - 2^{n+1}
SEQ = [1, 5, 19, 65]          # a0..a3
GEO3 = [3, 9, 27, 81]         # 3 * 3^n
GEO2 = [2, 4, 8, 16]          # 2 * 2^n
XS = [-2.55, -0.85, 0.85, 2.55]
Y_MAIN, Y_G3, Y_G2 = 2.55, 0.85, -0.35


def box_at(val, pos, color=INK, w=1.50, h=1.05):
    b = RoundedRectangle(
        width=w, height=h, corner_radius=0.12,
        color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.2,
    )
    b.move_to(pos)
    t = Text(str(val), font=BODY_FONT, font_size=26, color=color)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.22)
    t.move_to(pos)
    return b, t


def nlab(n, pos):
    t = Text(f"n={n}", font=BODY_FONT, font_size=16, color=DIM)
    t.move_to([pos[0], pos[1] + 0.72, 0])
    return t


class RecurrenceGF(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Tính mãi thế này?")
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

        rule = Text("a(n)  =  3 a(n-1)  +  2ⁿ,    a(0) = 1",
                    font=BODY_FONT, font_size=24, color=INK)
        if rule.width > 8.0:
            rule.scale_to_fit_width(8.0)
        rule.move_to([0, 4.40, 0])

        labels = [nlab(i, [XS[i], Y_MAIN, 0]) for i in range(4)]
        boxes, digits = [], []
        for i in range(4):
            b, d = box_at("?", [XS[i], Y_MAIN, 0], color=DIM)
            boxes.append(b)
            digits.append(d)

        say("Hệ thức: a(n) bằng 3 lần số trước, cộng 2 mũ n. a(0) bằng 1. Có công thức đóng không, hay phải tính mãi?",
            [FadeIn(rule)] + [FadeIn(x) for x in labels]
            + [FadeIn(b) for b in boxes] + [FadeIn(d) for d in digits],
            hold=5.4, mark="hook")

        def fill(i, val, extra=()):
            new = Text(str(val), font=BODY_FONT, font_size=26, color=GOLD)
            new.move_to(digits[i].get_center())
            anims = [FadeTransform(digits[i], new),
                     boxes[i].animate.set_stroke(GOLD, 2.2)]
            anims.extend(extra)
            digits[i] = new
            return anims

        # a0
        calc = Text("a(0) = 1", font=BODY_FONT, font_size=24, color=GOLD)
        calc.move_to([0, 1.15, 0])
        say("Số hạng đầu: a(0) bằng 1, cho sẵn.",
            fill(0, 1) + [FadeIn(calc)], hold=4.2, mark="a0")

        # a1 = 3*1 + 2
        calc2 = Text("3 × 1  +  2¹  =  5", font=BODY_FONT, font_size=24, color=GOLD)
        calc2.move_to(calc.get_center())
        say("a(1): ba nhân một, cộng hai mũ một, bằng 5.",
            fill(1, 5) + [FadeTransform(calc, calc2)], hold=4.8, mark="a1")
        calc = calc2

        calc3 = Text("3 × 5  +  2²  =  19", font=BODY_FONT, font_size=24, color=GOLD)
        calc3.move_to(calc.get_center())
        say("a(2): ba nhân năm, cộng bốn, bằng 19.",
            fill(2, 19) + [FadeTransform(calc, calc3)], hold=4.8, mark="a2")
        calc = calc3

        calc4 = Text("3 × 19  +  2³  =  65", font=BODY_FONT, font_size=24, color=GOLD)
        calc4.move_to(calc.get_center())
        say("a(3): ba nhân mười chín, cộng tám, bằng 65. Cứ thế thì mãi không xong.",
            fill(3, 65) + [FadeTransform(calc, calc4)], hold=5.0, mark="a3")
        calc = calc4

        t2 = make_title("Hàm sinh")
        gx = Text("G(x)  =  1 + 5x + 19x² + 65x³ + …", font=BODY_FONT, font_size=24, color=INK)
        if gx.width > 8.1:
            gx.scale_to_fit_width(8.1)
        gx.move_to(calc)
        say("Đóng cả dãy vào một hàm: G(x) bằng tổng a(n) x^n. Biến truy hồi thành phương trình đại số.",
            [ReplacementTransform(title, t2), FadeTransform(calc, gx)],
            hold=5.4, mark="pack")
        title = t2
        calc = gx

        t3 = make_title("Tách hai chuỗi")
        closed = Text("G(x)  =  3/(1-3x)  −  2/(1-2x)", font=BODY_FONT, font_size=24, color=GOLD)
        if closed.width > 8.1:
            closed.scale_to_fit_width(8.1)
        closed.move_to(calc)
        say("Giải ra G(x) bằng 3 trên (1 trừ 3x), trừ 2 trên (1 trừ 2x). Hai chuỗi hình học.",
            [ReplacementTransform(title, t3), FadeTransform(calc, closed)],
            hold=5.4, mark="split")
        title = t3

        # two geometric rows
        lab3 = Text("3·3ⁿ", font=BODY_FONT, font_size=16, color=GOLD)
        lab2 = Text("2·2ⁿ", font=BODY_FONT, font_size=16, color=WARN)
        lab3.move_to([-3.90, Y_G3, 0])
        lab2.move_to([-3.90, Y_G2, 0])
        if lab3.width > 1.15:
            lab3.scale_to_fit_width(1.15)
            lab3.move_to([-3.90, Y_G3, 0])
        if lab2.width > 1.15:
            lab2.scale_to_fit_width(1.15)
            lab2.move_to([-3.90, Y_G2, 0])
        row3, row2 = [], []
        appear = [FadeIn(lab3), FadeIn(lab2)]
        for i in range(4):
            b3, d3 = box_at(GEO3[i], [XS[i], Y_G3, 0], color=GOLD, h=0.88)
            b2, d2 = box_at(GEO2[i], [XS[i], Y_G2, 0], color=WARN, h=0.88)
            row3.append((b3, d3))
            row2.append((b2, d2))
            appear += [FadeIn(b3), FadeIn(d3), FadeIn(b2), FadeIn(d2)]
        say("Hàng trên: 3, 9, 27, 81 — tức 3 nhân 3 mũ n. Hàng dưới: 2, 4, 8, 16 — tức 2 nhân 2 mũ n.",
            appear + [FadeOut(closed)], hold=5.4, mark="geos")
        closed = None

        # subtract highlight: arrows or minus, then check match
        minus = Text("−", font=TITLE_FONT, font_size=28, color=DIM)
        minus.move_to([-3.90, (Y_G3 + Y_G2) / 2, 0])
        # gold rings around matching main cells already gold
        say("Trừ từng cột: 3 trừ 2 bằng 1, 9 trừ 4 bằng 5, 27 trừ 8 bằng 19, 81 trừ 16 bằng 65. Khớp đúng dãy vừa tính!",
            [FadeIn(minus)], hold=5.8, mark="match")

        t4 = make_title("Công thức đóng")
        form = Text("a(n)  =  3ⁿ⁺¹  −  2ⁿ⁺¹", font=BODY_FONT, font_size=30, color=GOLD)
        if form.width > 8.1:
            form.scale_to_fit_width(8.1)
        form.move_to([0, -1.72, 0])
        say("Vậy a(n) bằng 3 mũ n cộng 1, trừ 2 mũ n cộng 1. Không cần nhân từng bước nữa.",
            [ReplacementTransform(title, t4), FadeIn(form)],
            hold=5.2, mark="formula")
        title = t4

        t5 = make_title("Đố bạn")
        q = Text("a(4)  =  3⁵  −  2⁵  =  ?", font=BODY_FONT, font_size=28, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(form)
        say("Đố bạn: a(4) bằng 3 mũ 5 trừ 2 mũ 5. Ra bao nhiêu? Viết số ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t5), FadeTransform(form, q)],
            hold=5.6, mark="puzzle")
        title = t5

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_generating_functions.txt")
