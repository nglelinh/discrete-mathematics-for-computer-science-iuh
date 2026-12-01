"""Reel 9:16 — Pairwise: 8 cấu hình xuống 4 ca, đủ 12 cặp (bài 09-06)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5

# pair groups: (name, 4 cells in 2x2 row-major, labels)
# (B,O): CM CW / SM SW
# (B,N): CF CL / SF SL
# (O,N): MF ML / WF WL
GROUPS = [
    ("(B, O)", ["CM", "CW", "SM", "SW"]),
    ("(B, N)", ["CF", "CL", "SF", "SL"]),
    ("(O, N)", ["MF", "ML", "WF", "WL"]),
]
# tests and which pair keys they cover (index in each group)
# T1 C M F → CM, CF, MF  (group0[0], group1[0], group2[0])
# T2 C W L → CW, CL, WL  (0[1], 1[1], 2[3])
# T3 S M L → SM, SL, ML  (0[2], 1[3], 2[1])
# T4 S W F → SW, SF, WF  (0[3], 1[2], 2[2])
TESTS = [
    ("T1  C  M  F", [(0, 0), (1, 0), (2, 0)]),
    ("T2  C  W  L", [(0, 1), (1, 1), (2, 3)]),
    ("T3  S  M  L", [(0, 2), (1, 3), (2, 1)]),
    ("T4  S  W  F", [(0, 3), (1, 2), (2, 2)]),
]

GX = [-2.70, 0.00, 2.70]
GY = 0.15  # center of each 2x2
CELL_W, CELL_H, GAP = 0.95, 0.70, 0.10


def cell_pos(g, i):
    r, c = divmod(i, 2)
    x = GX[g] + (c - 0.5) * (CELL_W + GAP)
    y = GY + (0.5 - r) * (CELL_H + GAP)
    return [x, y, 0]


def pair_cell(lab, pos, on=False):
    col = GOLD if on else SOFT
    vcol = GOLD if on else DIM
    box = RoundedRectangle(
        width=CELL_W, height=CELL_H, corner_radius=0.10,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to(pos)
    t = Text(lab, font=BODY_FONT, font_size=16, color=vcol)
    t.move_to(pos)
    return box, t


class PairwisePay(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Tám ca, hay bốn?")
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

        fac = VGroup(
            Text("B:  C / S", font=BODY_FONT, font_size=22, color=INK),
            Text("O:  M / W", font=BODY_FONT, font_size=22, color=INK),
            Text("N:  F / L", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fac.move_to([0, 2.70, 0])
        say("Ba công tắc, mỗi cái hai giá trị: trình duyệt, hệ điều hành, mạng. Có cần chạy cả tám cấu hình?",
            [FadeIn(fac)], hold=5.2, mark="hook")

        t2 = make_title("Vét cạn")
        eight = Text("2  ×  2  ×  2  =  8  ca", font=BODY_FONT, font_size=30, color=GOLD)
        if eight.width > 8.1:
            eight.scale_to_fit_width(8.1)
        eight.move_to([0, 0.55, 0])
        say("Quy tắc nhân: hai nhân hai nhân hai bằng tám ca. Thêm một tham số nữa là nhân đôi ngay.",
            [ReplacementTransform(title, t2), FadeIn(eight)], hold=5.2, mark="eight")
        title = t2

        t3 = make_title("Mười hai cặp")
        # show three empty 2x2 + titles
        gtitles, boxes, digits = [], [], []
        build = [FadeOut(eight)]
        for g, (name, labs) in enumerate(GROUPS):
            gt = Text(name, font=BODY_FONT, font_size=16, color=SOFT)
            gt.move_to([GX[g], GY + 1.05, 0])
            gtitles.append(gt)
            build.append(FadeIn(gt))
            bb, dd = [], []
            for i, lab in enumerate(labs):
                b, d = pair_cell(lab, cell_pos(g, i), on=False)
                bb.append(b)
                dd.append(d)
                build += [FadeIn(b), FadeIn(d)]
            boxes.append(bb)
            digits.append(dd)
        # GY+1.05=1.20, fac is at 2.70 with 3 lines ~ height 1.1 so bottom ~2.15. Gap ok.
        # bottom of grids: GY-0.5*(CELL_H+GAP)-CELL_H/2 = 0.15-0.40-0.35=-0.60. Safe.
        need = Text("12 cặp cần phủ", font=BODY_FONT, font_size=22, color=GOLD)
        need.move_to([0, -1.55, 0])
        say("Pairwise không cần đủ 8 bộ ba. Chỉ cần mọi cặp hai tham số xuất hiện ít nhất một lần: 12 cặp.",
            [ReplacementTransform(title, t3)] + build + [FadeIn(need)],
            hold=5.4, mark="pairs")
        title = t3

        t4 = make_title("Cận dưới 4")
        bound = Text("mỗi ca phủ 3 cặp   →   12 / 3 = 4", font=BODY_FONT, font_size=22, color=GOLD)
        if bound.width > 8.1:
            bound.scale_to_fit_width(8.1)
        bound.move_to(need)
        say("Mỗi ca kiểm thử chứa đúng 3 cặp. Mười hai chia 3: cận dưới là 4 ca. Có đạt được không?",
            [ReplacementTransform(title, t4), FadeTransform(need, bound)],
            hold=5.2, mark="bound")
        title = t4
        need = bound

        # test list on the left? or under factors. Replace fac with a growing test list at y=3.15 area.
        # fac at 2.70 may overlap a test list. Fade fac, put tests in a row under take.
        t5 = make_title("Dựng 4 ca")
        test_mobs = []
        test_anims_base = [ReplacementTransform(title, t5), FadeOut(fac)]
        # we'll add tests one by one at y=3.20, stacked or in a 2x2 of labels
        # 4 test labels in a row at y=3.25
        TX = [-3.15, -1.05, 1.05, 3.15]

        def test_label(text, x, on=False):
            col = GOLD if on else SOFT
            t = Text(text, font=BODY_FONT, font_size=16, color=col)
            if t.width > 2.00:
                t.scale_to_fit_width(2.00)
            t.move_to([x, 3.20, 0])
            return t

        # first just change title and fade fac, then T1
        # do T1 in this same say? Separate says for T1-T4.

        # Prepare all test labels off until each beat
        # After fading fac, show T1 and light 3 cells
        tl1 = test_label(TESTS[0][0], TX[0], on=True)
        light1 = []
        new_b1, new_d1 = [], []
        for g, i in TESTS[0][1]:
            nb, nd = pair_cell(GROUPS[g][1][i], cell_pos(g, i), on=True)
            light1 += [FadeTransform(boxes[g][i], nb), FadeTransform(digits[g][i], nd)]
            new_b1.append((g, i, nb, nd))
        say("Ca một: Chrome, macOS, mạng nhanh. Phủ CM, CF, MF.",
            test_anims_base + [FadeIn(tl1)] + light1, hold=5.0, mark="t1")
        title = t5
        for g, i, nb, nd in new_b1:
            boxes[g][i], digits[g][i] = nb, nd
        test_mobs.append(tl1)

        def play_test(idx, spoken, mark, hold=5.0):
            nonlocal title
            tl = test_label(TESTS[idx][0], TX[idx], on=True)
            lights = []
            saved = []
            for g, i in TESTS[idx][1]:
                nb, nd = pair_cell(GROUPS[g][1][i], cell_pos(g, i), on=True)
                lights += [FadeTransform(boxes[g][i], nb), FadeTransform(digits[g][i], nd)]
                saved.append((g, i, nb, nd))
            say(spoken, [FadeIn(tl)] + lights, hold=hold, mark=mark)
            for g, i, nb, nd in saved:
                boxes[g][i], digits[g][i] = nb, nd
            test_mobs.append(tl)

        play_test(1, "Ca hai: Chrome, Windows, mạng chậm. Phủ CW, CL, WL.", "t2")
        play_test(2, "Ca ba: Safari, macOS, mạng chậm. Phủ SM, SL, ML.", "t3")
        play_test(3, "Ca bốn: Safari, Windows, mạng nhanh. Phủ SW, SF, WF. Đủ cả mười hai cặp.", "t4", hold=5.4)

        t6 = make_title("12/12, không thiếu")
        done = Text("8 ca  →  4 ca     12/12 cặp", font=BODY_FONT, font_size=26, color=GOLD)
        if done.width > 8.1:
            done.scale_to_fit_width(8.1)
        done.move_to(need)
        say("Bốn ca, mười hai cặp, mỗi cặp đúng một lần. Giảm một nửa, không sót cặp nào.",
            [ReplacementTransform(title, t6), FadeTransform(need, done)],
            hold=5.2, mark="boom")
        title = t6

        t7 = make_title("Một dòng, ba cặp")
        moral = Text("Một ca phủ 3 cặp.  Pairwise đánh bại phép nhân.", font=BODY_FONT, font_size=22, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to(done)
        say("Một dòng cấu hình phủ cùng lúc ba cặp. Khi số tham số tăng, vét cạn nhân lên, pairwise chỉ tăng chậm.",
            [ReplacementTransform(title, t7), FadeTransform(done, moral)],
            hold=5.4, mark="moral")
        title = t7

        t8 = make_title("Đố bạn")
        q = Text("Bỏ T4, ba cặp nào bị thiếu?", font=BODY_FONT, font_size=24, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(moral)
        say("Đố bạn: nếu bỏ ca T4, ba cặp nào sẽ không còn được phủ? Viết ba cặp ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t8), FadeTransform(moral, q)],
            hold=5.6, mark="puzzle")
        title = t8

        self.wait(0.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_pairwise.txt")
