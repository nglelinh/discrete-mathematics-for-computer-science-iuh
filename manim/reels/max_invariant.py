"""Reel 9:16 — Bất biến vòng lặp chứng minh hàm max (bài 03-04)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.6
A = [4, 2, 7, 1]
N = len(A)
CW, GAP = 1.35, 0.22
SPAN = N * CW + (N - 1) * GAP
OX = -SPAN / 2 + CW / 2
AY = 2.70


def cell_x(j):
    return OX + j * (CW + GAP)


def arr_cell(val, pos, color=SOFT, vcolor=INK):
    box = RoundedRectangle(width=CW, height=1.20, corner_radius=0.12,
                           color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    box.move_to(pos)
    t = Text(str(val), font=BODY_FONT, font_size=32, color=vcolor)
    t.move_to(pos)
    return box, t


def mbox(val, pos, color=GOLD):
    box = RoundedRectangle(width=2.20, height=1.20, corner_radius=0.12,
                           color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    box.move_to(pos)
    lab = Text("m", font=BODY_FONT, font_size=16, color=DIM)
    lab.move_to([pos[0], pos[1] + 0.38, 0])
    t = Text(str(val), font=BODY_FONT, font_size=32, color=color)
    t.move_to([pos[0], pos[1] - 0.12, 0])
    return box, lab, t


def prefix_bar(lo, hi, y=AY - 0.92):
    x0 = cell_x(lo) - CW / 2
    x1 = cell_x(hi) + CW / 2
    bar = Line([x0, y, 0], [x1, y, 0], color=GOLD, stroke_width=3.0)
    tick_l = Line([x0, y + 0.10, 0], [x0, y, 0], color=GOLD, stroke_width=3.0)
    tick_r = Line([x1, y + 0.10, 0], [x1, y, 0], color=GOLD, stroke_width=3.0)
    return VGroup(bar, tick_l, tick_r)


class MaxInvariant(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Test đúng, đã chắc?")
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

        boxes, digits, idx = [], [], []
        for j, v in enumerate(A):
            b, d = arr_cell(v, [cell_x(j), AY, 0])
            boxes.append(b)
            digits.append(d)
            ix = Text(str(j), font=BODY_FONT, font_size=16, color=DIM)
            ix.move_to([cell_x(j), AY + 0.88, 0])
            idx.append(ix)

        say("Mảng bốn số. Viết hàm tìm max, chạy mười bộ test đều đúng. Đủ để tin luôn đúng?",
            [FadeIn(b) for b in boxes] + [FadeIn(d) for d in digits] + [FadeIn(i) for i in idx],
            hold=5.0, mark="hook")

        t2 = make_title("Khởi tạo")
        mb, ml, mv = mbox(4, [0, 0.85, 0])
        # highlight A[0]
        b0, d0 = arr_cell(4, [cell_x(0), AY, 0], color=GOLD, vcolor=GOLD)
        bar = prefix_bar(0, 0)
        inv0 = Text("m  =  max(A[0])  =  4", font=BODY_FONT, font_size=22, color=GOLD)
        if inv0.width > 8.1:
            inv0.scale_to_fit_width(8.1)
        inv0.move_to([0, -0.55, 0])
        say("Bắt đầu: m bằng A ở chỉ số 0, tức 4. Đó là max của đoạn chỉ có một phần tử.",
            [ReplacementTransform(title, t2), FadeTransform(boxes[0], b0),
             FadeTransform(digits[0], d0), FadeIn(mb), FadeIn(ml), FadeIn(mv),
             FadeIn(bar), FadeIn(inv0)],
            hold=5.2, mark="init")
        title = t2
        boxes[0], digits[0] = b0, d0

        t3 = make_title("Bất biến")
        inv1 = Text("I(i):  m  =  max(A[0 .. i−1])", font=BODY_FONT, font_size=24, color=GOLD)
        if inv1.width > 8.1:
            inv1.scale_to_fit_width(8.1)
        inv1.move_to(inv0)
        say("Bất biến I(i): sau khi xét đến i trừ 1, m luôn là max của đoạn đã đi qua. I(1) đang đúng.",
            [ReplacementTransform(title, t3), FadeTransform(inv0, inv1)],
            hold=5.4, mark="inv")
        title = t3
        inv0 = inv1

        # i = 1, A[1]=2
        t4 = make_title("i = 1")
        cur1, cd1 = arr_cell(2, [cell_x(1), AY, 0], color=GOLD, vcolor=GOLD)
        cmp1 = Text("2  >  4 ?   không", font=BODY_FONT, font_size=22, color=SOFT)
        if cmp1.width > 8.1:
            cmp1.scale_to_fit_width(8.1)
        cmp1.move_to([0, -1.25, 0])
        bar2 = prefix_bar(0, 1)
        inv2 = Text("m  =  max(A[0..1])  =  4", font=BODY_FONT, font_size=22, color=GOLD)
        if inv2.width > 8.1:
            inv2.scale_to_fit_width(8.1)
        inv2.move_to(inv0)
        say("Xét 2. Hai có lớn hơn m bằng 4 không? Không. m giữ 4, vẫn là max của đoạn 4, 2.",
            [ReplacementTransform(title, t4), FadeTransform(boxes[1], cur1),
             FadeTransform(digits[1], cd1), FadeIn(cmp1),
             FadeTransform(bar, bar2), FadeTransform(inv0, inv2)],
            hold=5.2, mark="i1")
        title = t4
        boxes[1], digits[1] = cur1, cd1
        bar, inv0 = bar2, inv2

        # dim cell 1 back to soft (already visited, not the max cell)
        dim1, dd1 = arr_cell(2, [cell_x(1), AY, 0], color=SOFT, vcolor=INK)

        # i = 2, A[2]=7 update
        t5 = make_title("i = 2")
        cur2, cd2 = arr_cell(7, [cell_x(2), AY, 0], color=GOLD, vcolor=GOLD)
        cmp2 = Text("7  >  4 ?   có  →  m = 7", font=BODY_FONT, font_size=22, color=GOLD)
        if cmp2.width > 8.1:
            cmp2.scale_to_fit_width(8.1)
        cmp2.move_to(cmp1)
        bar3 = prefix_bar(0, 2)
        inv3 = Text("m  =  max(A[0..2])  =  7", font=BODY_FONT, font_size=22, color=GOLD)
        if inv3.width > 8.1:
            inv3.scale_to_fit_width(8.1)
        inv3.move_to(inv0)
        mb2, ml2, mv2 = mbox(7, [0, 0.85, 0], color=GOLD)
        dim0, dd0 = arr_cell(4, [cell_x(0), AY, 0], color=SOFT, vcolor=INK)
        say("Xét 7. Bảy lớn hơn 4: cập nhật m bằng 7. Bất biến vẫn đúng: 7 là max của 4, 2, 7.",
            [ReplacementTransform(title, t5),
             FadeTransform(boxes[0], dim0), FadeTransform(digits[0], dd0),
             FadeTransform(boxes[1], dim1), FadeTransform(digits[1], dd1),
             FadeTransform(boxes[2], cur2), FadeTransform(digits[2], cd2),
             FadeTransform(cmp1, cmp2), FadeTransform(bar, bar3),
             FadeTransform(inv0, inv3),
             FadeTransform(mb, mb2), FadeTransform(ml, ml2), FadeTransform(mv, mv2)],
            hold=5.4, mark="i2")
        title = t5
        boxes[0], digits[0] = dim0, dd0
        boxes[1], digits[1] = dim1, dd1
        boxes[2], digits[2] = cur2, cd2
        bar, inv0 = bar3, inv3
        mb, ml, mv = mb2, ml2, mv2

        dim2, dd2 = arr_cell(7, [cell_x(2), AY, 0], color=GOLD, vcolor=GOLD)  # keep max highlighted

        # i = 3, A[3]=1
        t6 = make_title("i = 3")
        cur3, cd3 = arr_cell(1, [cell_x(3), AY, 0], color=GOLD, vcolor=GOLD)
        cmp3 = Text("1  >  7 ?   không", font=BODY_FONT, font_size=22, color=SOFT)
        if cmp3.width > 8.1:
            cmp3.scale_to_fit_width(8.1)
        cmp3.move_to(cmp2)
        bar4 = prefix_bar(0, 3)
        inv4 = Text("m  =  max(A[0..3])  =  7", font=BODY_FONT, font_size=22, color=GOLD)
        if inv4.width > 8.1:
            inv4.scale_to_fit_width(8.1)
        inv4.move_to(inv0)
        say("Xét 1. Một không lớn hơn 7. m giữ 7, là max của cả bốn phần tử.",
            [ReplacementTransform(title, t6),
             FadeTransform(boxes[3], cur3), FadeTransform(digits[3], cd3),
             FadeTransform(cmp2, cmp3), FadeTransform(bar, bar4),
             FadeTransform(inv0, inv4)],
            hold=5.2, mark="i3")
        title = t6
        boxes[3], digits[3] = cur3, cd3
        bar, inv0 = bar4, inv4

        dim3, dd3 = arr_cell(1, [cell_x(3), AY, 0], color=SOFT, vcolor=INK)

        t7 = make_title("Kết thúc")
        done = Text("i  =  n  =  4    →    m  =  max(A)", font=BODY_FONT, font_size=24, color=GOLD)
        if done.width > 8.1:
            done.scale_to_fit_width(8.1)
        done.move_to(cmp3)
        say("Vòng lặp dừng khi i bằng n. Bất biến I(n) nói ngay: m là max của cả mảng. Không cần đoán.",
            [ReplacementTransform(title, t7),
             FadeTransform(boxes[3], dim3), FadeTransform(digits[3], dd3),
             FadeTransform(cmp3, done)],
            hold=5.4, mark="done")
        title = t7

        t8 = make_title("Ba việc, một chứng minh")
        three = VGroup(
            Text("1.  Khởi tạo: I(1) đúng", font=BODY_FONT, font_size=22, color=INK),
            Text("2.  Bảo toàn: I(i)  ⇒  I(i+1)", font=BODY_FONT, font_size=22, color=INK),
            Text("3.  Kết thúc: I(n)  ⇒  m đúng", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        three.move_to([0, -1.15, 0])
        # check SAFE_BOTTOM: center -1.15, 3 lines ~0.5*3+0.44, half height ~0.97, bottom -2.12, safe.
        say("Ba việc: khởi tạo đúng, mỗi vòng bảo toàn bất biến, khi dừng suy ra kết quả. Đó là chứng minh cho mọi mảng.",
            [ReplacementTransform(title, t8), FadeOut(done), FadeOut(inv0), FadeIn(three)],
            hold=5.4, mark="three")
        title = t8

        t9 = make_title("Test không đủ")
        moral = Text("Test kiểm vài điểm.  Bất biến bao cả không gian.", font=BODY_FONT, font_size=22, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to([0, -1.15, 0])
        say("Mười bộ test chỉ là mười điểm. Bất biến lập luận cho mọi mảng độ dài n, kể cả những mảng ta chưa chạy.",
            [ReplacementTransform(title, t9), FadeOut(three), FadeIn(moral)],
            hold=5.2, mark="moral")
        title = t9

        t10 = make_title("Sai khởi tạo")
        mb0, ml0, mv0 = mbox(0, [0, 0.85, 0], color=WARN)
        trap = Text("m = 0  ≠  max(A[0]) = 4    —    I(1) gãy", font=BODY_FONT, font_size=22, color=WARN)
        if trap.width > 8.1:
            trap.scale_to_fit_width(8.1)
        trap.move_to(moral)
        say("Nếu đặt m bằng 0 từ đầu, trên mảng này I(1) đã sai: 0 không bằng 4. Test toàn số dương vẫn ra 7, nên lỗi bị che.",
            [ReplacementTransform(title, t10), FadeTransform(mb, mb0),
             FadeTransform(ml, ml0), FadeTransform(mv, mv0),
             FadeTransform(moral, trap)],
            hold=5.4, mark="trap")
        title = t10
        mb, ml, mv = mb0, ml0, mv0

        t11 = make_title("Đố bạn")
        q = Text("Nếu m = 0 lúc đầu, mảng nào làm hỏng kết quả?", font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(trap)
        say("Đố bạn: nếu khởi tạo m bằng 0 thay vì A[0], mảng nào làm ra kết quả sai? Viết một mảng ngắn ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t11), FadeTransform(trap, q)],
            hold=5.6, mark="puzzle")
        title = t11

        self.wait(0.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_max_invariant.txt")
