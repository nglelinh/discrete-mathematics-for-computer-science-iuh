"""Reel 9:16 — Hàm sinh đếm 7 cách chọn 4 viên kẹo (bài 11-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.4
# colors
DAU = "#e85d75"
CAM = "#f0a14a"
CHANH = "#e6d056"
COMBOS = [
    (0, 0, 4),
    (0, 2, 2),
    (0, 4, 0),
    (1, 0, 3),
    (1, 2, 1),
    (2, 0, 2),
    (2, 2, 0),
]


def dots(d, o, c, pos, scale=1.0):
    """A row of 4 candy dots in order D, O, C."""
    seq = [DAU] * d + [CAM] * o + [CHANH] * c
    assert len(seq) == 4
    group = []
    for i, col in enumerate(seq):
        p = [pos[0] + (i - 1.5) * 0.38 * scale, pos[1], 0]
        circ = Dot(point=p, radius=0.14 * scale, color=col, fill_opacity=1)
        circ.set_stroke(width=0)
        group.append(circ)
    return group


class CandyGF(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Bốn viên kẹo?")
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

        # constraint cards
        def jar(name, rule, pos, color):
            box = RoundedRectangle(width=2.55, height=1.35, corner_radius=0.12,
                                   color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
            box.move_to(pos)
            lab = Text(name, font=BODY_FONT, font_size=20, color=color)
            lab.move_to([pos[0], pos[1] + 0.32, 0])
            r = Text(rule, font=BODY_FONT, font_size=16, color=INK)
            if r.width > 2.3:
                r.scale_to_fit_width(2.3)
            r.move_to([pos[0], pos[1] - 0.28, 0])
            return box, lab, r

        j1 = jar("Dâu", "tối đa 2", [-2.70, 3.85, 0], DAU)
        j2 = jar("Cam", "số chẵn", [0, 3.85, 0], CAM)
        j3 = jar("Chanh", "tùy ý", [2.70, 3.85, 0], CHANH)
        say("Bốn viên kẹo, ba loại. Dâu tối đa hai, cam phải chẵn, chanh tùy. Có bao nhiêu cách?",
            [FadeIn(m) for g in (j1, j2, j3) for m in g],
            hold=5.2, mark="hook")

        t2 = make_title("Liệt kê từng cách")
        # 7 slots, two columns? vertical list y from 2.55 down
        ys = [2.55 - i * 0.48 for i in range(7)]
        # but 2.55 - 6*0.48 = 2.55-2.88 = -0.33, then banner lower. SAFE_BOTTOM -2.45.
        # 7 rows * 0.48 is tight under jars at 3.85 (bottom ~3.17). Start at 2.70.
        ys = [2.65 - i * 0.46 for i in range(7)]  # last at 2.65-2.76=-0.11
        rows = []
        chips = []
        nums = []
        for i, (d, o, c) in enumerate(COMBOS):
            n = Text(str(i + 1) + ".", font=BODY_FONT, font_size=16, color=DIM)
            n.move_to([-3.30, ys[i], 0])
            lab = Text(f"({d}, {o}, {c})", font=BODY_FONT, font_size=16, color=INK)
            lab.move_to([-1.70, ys[i], 0])
            ds = dots(d, o, c, [0.85, ys[i], 0])
            rows.append((n, lab, ds))
            nums.append(n)
            chips.append((n, lab, ds))

        say("Đừng đoán. Mình xếp từng bộ bốn viên, ghi (dâu, cam, chanh).",
            [ReplacementTransform(title, t2)],
            hold=4.6, mark="plan")
        title = t2

        # first three: no strawberry
        def fade_row(i):
            n, lab, ds = rows[i]
            return [FadeIn(n), FadeIn(lab)] + [FadeIn(d) for d in ds]

        say("Không lấy dâu: bốn chanh; hai cam hai chanh; bốn cam.",
            fade_row(0) + fade_row(1) + fade_row(2),
            hold=5.2, mark="r012")

        say("Một dâu: ba chanh; hoặc hai cam một chanh.",
            fade_row(3) + fade_row(4),
            hold=4.8, mark="r34")

        say("Hai dâu: hai chanh; hoặc hai cam.",
            fade_row(5) + fade_row(6),
            hold=4.8, mark="r56")

        seven = Text("7 cách", font=BODY_FONT, font_size=28, color=GOLD)
        seven.move_to([0, -1.20, 0])
        say("Đếm lại: bảy bộ, không thiếu, không trùng.",
            [FadeIn(seven)], hold=4.6, mark="seven")

        t3 = make_title("Đóng thành hàm sinh")
        # shrink list? or fade and show factors. Keep list, add formulas under jars? Jars occupy 3.85.
        # Put factors in a banner area y=-1.15
        f1 = Text("Dâu:  1 + x + x²", font=BODY_FONT, font_size=20, color=DAU)
        f2 = Text("Cam:  1 + x² + x⁴", font=BODY_FONT, font_size=20, color=CAM)
        f3 = Text("Chanh:  1 + x + x² + ⋯", font=BODY_FONT, font_size=20, color=CHANH)
        for f in (f1, f2, f3):
            if f.width > 8.1:
                f.scale_to_fit_width(8.1)
        f1.move_to([0, -1.00, 0])
        f2.move_to([0, -1.48, 0])
        f3.move_to([0, -1.96, 0])
        say("Mỗi loại một nhân tử: mũ là số viên, hệ số là được chọn hay không.",
            [ReplacementTransform(title, t3), FadeOut(seven), FadeIn(f1), FadeIn(f2), FadeIn(f3)],
            hold=5.4, mark="factors")
        title = t3

        mid = Text("(1+x+x²)(1+x²+x⁴) = 1+x+2x²+x³+2x⁴", font=BODY_FONT, font_size=20, color=INK)
        if mid.width > 8.1:
            mid.scale_to_fit_width(8.1)
        mid.move_to([0, -1.48, 0])
        say("Nhân hai nhân tử đầu, giữ đến mũ 4: 1 cộng x cộng 2x² cộng x³ cộng 2x⁴.",
            [FadeOut(f1), FadeOut(f2), FadeOut(f3), FadeIn(mid)],
            hold=5.2, mark="mid")

        t4 = make_title("Hệ số của x⁴")
        prod = Text("[x⁴] (1+x+2x²+x³+2x⁴)(1+x+⋯) = 7", font=BODY_FONT, font_size=20, color=GOLD)
        if prod.width > 8.1:
            prod.scale_to_fit_width(8.1)
        prod.move_to(mid)
        say("Nhân tiếp với chanh, lấy hệ số của x mũ 4: ra đúng 7, khớp bảy bộ vừa liệt kê.",
            [ReplacementTransform(title, t4), FadeTransform(mid, prod)],
            hold=5.4, mark="coeff")
        title = t4

        t5 = make_title("Mũ cộng, hệ số đếm")
        moral = Text("xᵃ · xᵇ = xᵃ⁺ᵇ  tự cộng số viên.", font=BODY_FONT, font_size=22, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to(prod)
        say("Mũ cộng thành tổng số viên. Hệ số cộng thành số cách. Đó là sức mạnh của hàm sinh.",
            [ReplacementTransform(title, t5), FadeTransform(prod, moral)],
            hold=5.2, mark="moral")
        title = t5
        prod = moral

        t6 = make_title("Đố bạn")
        q = Text("Nếu dâu tối đa 1 viên, còn mấy cách?", font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(prod)
        # dim last two rows (dâu=2)
        dim_anims = []
        for i in (5, 6):
            n, lab, ds = rows[i]
            dim_anims += [n.animate.set_opacity(0.25), lab.animate.set_opacity(0.25)]
            dim_anims += [d.animate.set_opacity(0.25) for d in ds]
        r1b = Text("tối đa 1?", font=BODY_FONT, font_size=16, color=WARN)
        if r1b.width > 2.3:
            r1b.scale_to_fit_width(2.3)
        r1b.move_to(j1[2])
        say("Đố bạn: nếu dâu chỉ được tối đa một viên, còn lại bao nhiêu cách? Viết số ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t6), FadeTransform(prod, q),
             FadeTransform(j1[2], r1b)] + dim_anims,
            hold=5.6, mark="puzzle")
        title = t6

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_gf_intro.txt")
