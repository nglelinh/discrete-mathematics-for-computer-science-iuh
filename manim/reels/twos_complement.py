"""Reel 9:16 — Bù hai 4-bit: vòng số, tràn 0111 → 1000, lấy số đối, 6 − 5 bằng mạch cộng (bài 09-03)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *

W = 4
WEIGHTS = [-8, 4, 2, 1]
WC = np.array([0, 0.55, 0])   # wheel center
WR = 2.05                      # wheel radius


def signed(bits):
    return sum(b * w for b, w in zip(bits, WEIGHTS))


def to_bits(k):
    k %= 16
    return [(k >> (3 - i)) & 1 for i in range(4)]


def ang(k):
    return PI / 2 - 2 * PI * k / 16


def wpos(k, r=WR):
    a = ang(k)
    return WC + r * np.array([np.cos(a), np.sin(a), 0])


assert signed([0, 1, 1, 1]) == 7 and signed([1, 0, 0, 0]) == -8
assert signed([1, 0, 1, 1]) == -5 and signed([1, 0, 1, 0]) == -6
assert (0b0110 + 0b1011) == 0b10001
assert all(signed(to_bits(k)) == (k if k < 8 else k - 16) for k in range(16))


class TwosComplement(Scene):
    def construct(self):
        m = Marks(self)
        title = cap("Bù hai: số âm trong 4 bit", 36, GOLD)
        self.play(FadeIn(title), run_time=0.55)
        m.add("title")
        hook = para(
            "Thanh ghi 4 bit chỉ có 16 mẫu.\n"
            "Xếp chúng thành một vòng như đồng hồ, rồi đếm thử.",
            size=24, color=DIM, y=5.35,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.4)
        self.play(FadeOut(hook), run_time=0.3)

        # ---- register ----
        reg_y = 4.55
        cells, bit_t, w_t = VGroup(), [], []
        for i in range(W):
            sq = Square(0.86, color=WHITE, stroke_width=3, fill_color=CELL, fill_opacity=1)
            sq.move_to([-2.25 + i * 0.98, reg_y, 0])
            cells.add(sq)
            bt = Text("0", font=FONT, font_size=40, color=DIM, weight=BOLD).move_to(sq)
            bit_t.append(bt)
            wt = Text(str(WEIGHTS[i]), font=FONT, font_size=20, color=RED if i == 0 else DIM)
            wt.next_to(sq, UP, buff=0.10)
            w_t.append(wt)
        readout = Text("= 0", font=FONT, font_size=40, color=WHITE).move_to([2.55, reg_y, 0])
        wcap = Text("trọng số", font=FONT, font_size=16, color=DIM).next_to(VGroup(*w_t), LEFT, buff=0.25)
        self.play(FadeIn(cells), *[FadeIn(b) for b in bit_t], run_time=0.45)
        self.play(*[FadeIn(w) for w in w_t], FadeIn(wcap), FadeIn(readout), run_time=0.45)

        bits = [0, 0, 0, 0]
        cap_m = [None]

        def show_cap(text, color=GOLD, y=-3.30, size=23):
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None
            msg = para(text, size=size, color=color, y=y)
            self.play(FadeIn(msg), run_time=0.25)
            cap_m[0] = msg

        def clear_cap():
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None

        def set_bit(i, v, rt=0.28, flash=True):
            bits[i] = v
            new = Text(str(v), font=FONT, font_size=40, color=GOLD if v else DIM, weight=BOLD).move_to(cells[i])
            anims = [Transform(bit_t[i], new)]
            if flash:
                anims.append(Indicate(cells[i], color=GOLD, scale_factor=1.08))
            self.play(*anims, run_time=rt)

        def set_readout(val=None, rt=0.28):
            val = signed(bits) if val is None else val
            col = RED if val < 0 else WHITE
            new = Text(f"= {val}", font=FONT, font_size=40, color=col).move_to([2.55, reg_y, 0])
            self.play(Transform(readout, new), run_time=rt)

        def set_all(newbits, rt=0.3):
            anims = []
            for i, v in enumerate(newbits):
                bits[i] = v
                new = Text(str(v), font=FONT, font_size=40, color=GOLD if v else DIM, weight=BOLD).move_to(cells[i])
                anims.append(Transform(bit_t[i], new))
            self.play(*anims, run_time=rt)

        # ---- wheel ----
        ring = Circle(radius=WR, color=DIM, stroke_width=3).move_to(WC)
        ticks, labs = VGroup(), {}
        for k in range(16):
            ticks.add(Dot(wpos(k), radius=0.06, color=DIM))
            v = k if k < 8 else k - 16
            t = Text(str(v), font=FONT, font_size=22, color=RED if v < 0 else WHITE)
            t.move_to(wpos(k, WR + 0.48))
            labs[k] = t
        wall_a = wpos(7.5, WR - 0.30)
        wall_b = wpos(7.5, WR + 0.30)
        wall = Line(wall_a, wall_b, color=RED, stroke_width=5)
        self.play(Create(ring), FadeIn(ticks), run_time=0.6)
        self.play(*[FadeIn(labs[k]) for k in range(16)], run_time=0.6)
        k_tr = ValueTracker(0)
        pointer = always_redraw(lambda: Dot(wpos(k_tr.get_value()), radius=0.16, color=GOLD))
        pat = always_redraw(lambda: Text(
            "".join(map(str, to_bits(int(round(k_tr.get_value()))))), font=FONT, font_size=26, color=GOLD
        ).move_to(WC))
        self.add(pointer, pat)
        show_cap("Bên phải: 0 đến 7.  Bên trái: −8 đến −1.\nGiữa tâm là mẫu bit đang trỏ.", color=WHITE)
        self.wait(4.6)
        show_cap("Bit đầu có trọng số −8: bật lên là số âm.", color=GOLD)
        self.play(Indicate(w_t[0], color=RED, scale_factor=1.3), run_time=0.6)
        self.wait(3.4)

        # ---- count 0..7 ----
        title = swap_cap(self, title, cap("Đếm lên từng bước +1", 36, GOLD))
        m.add("count")
        for k in range(1, 8):
            nb = to_bits(k)
            show_cap(f"+1  →  {''.join(map(str, nb))} = {k}", color=WHITE)
            for i in range(W - 1, -1, -1):
                if nb[i] != bits[i]:
                    set_bit(i, nb[i], rt=0.22)
            self.play(k_tr.animate.set_value(k), run_time=0.45)
            set_readout(rt=0.2)
            self.wait(2.05)

        # ---- overflow ----
        title = swap_cap(self, title, cap("Cực đại + 1", 40, GOLD))
        m.add("overflow")
        show_cap("0111 = 7 là số dương lớn nhất 4 bit.", color=GOLD)
        self.play(Indicate(labs[7], color=GOLD, scale_factor=1.5), run_time=0.6)
        self.wait(4.2)
        show_cap("Cộng 1: nhớ lan từ phải sang trái.", color=WHITE)
        for i in (3, 2, 1):
            set_bit(i, 0, rt=0.35)
            cd = Text("nhớ 1", font=FONT, font_size=16, color=GOLD).next_to(cells[i - 1], DOWN, buff=0.08)
            self.play(FadeIn(cd), run_time=0.2)
            self.wait(0.9)
            self.play(FadeOut(cd), run_time=0.2)
        set_bit(0, 1, rt=0.4)
        self.play(Create(wall), run_time=0.3)
        self.play(k_tr.animate.set_value(8), run_time=0.9)
        set_readout(rt=0.35)
        self.play(Indicate(labs[8], color=RED, scale_factor=1.6), run_time=0.6)
        show_cap("1000: bit dấu bật lên. Đọc là −8, không phải 8!\nHai số xa nhau nhất lại kề nhau trên vòng.", color=RED)
        self.wait(7.2)
        show_cap(
            "Y2038 giống hệt, chỉ là 32 bit:\n"
            "2³¹ − 1 giây (19/01/2038) + 1 → −2³¹ → năm 1901.",
            color=GOLD,
        )
        m.add("y2038")
        self.wait(8.6)
        self.play(FadeOut(wall), run_time=0.25)

        # ---- negation of 5 ----
        title = swap_cap(self, title, cap("Lấy số đối: −5", 40, GOLD))
        m.add("negate")
        set_all([0, 1, 0, 1], rt=0.35)
        self.play(k_tr.animate.set_value(5), run_time=0.9)
        set_readout(rt=0.25)
        show_cap("Bắt đầu từ 5 = 0101.", color=WHITE)
        self.wait(3.6)
        show_cap("Bước 1: đảo từng bit.", color=GOLD)
        self.wait(1.2)
        for i in range(W):
            set_bit(i, 1 - bits[i], rt=0.35)
            self.wait(0.9)
        self.play(k_tr.animate.set_value(10), run_time=0.9)
        set_readout(rt=0.25)
        show_cap("1010 = −6: mới là bù một, lệch 1 bước.", color=WHITE)
        self.wait(5.0)
        show_cap("Bước 2: cộng thêm 1.", color=GOLD)
        self.wait(1.0)
        set_bit(3, 1, rt=0.4)
        self.play(k_tr.animate.set_value(11), run_time=0.6)
        set_readout(rt=0.25)
        self.wait(1.2)
        # weighted check
        terms = VGroup()
        tx = []
        for i, part in enumerate(["−8", "+ 0", "+ 2", "+ 1"]):
            t = Text(part, font=FONT, font_size=26, color=RED if i == 0 else WHITE)
            tx.append(t)
        eq = VGroup(*tx, Text("= −5", font=FONT, font_size=26, color=RED)).arrange(RIGHT, buff=0.22)
        eq.move_to([0, -4.45, 0])
        show_cap("Kiểm tra bằng trọng số:", color=WHITE)
        for i in range(W):
            self.play(Indicate(cells[i], color=GOLD, scale_factor=1.08), FadeIn(tx[i]), run_time=0.45)
            self.wait(0.6)
        self.play(FadeIn(eq[-1]), run_time=0.35)
        self.wait(2.0)
        show_cap("1011 = −5: đối xứng với 5 qua đỉnh 0 trên vòng.", color=GREEN)
        self.play(Indicate(labs[5], color=GOLD, scale_factor=1.5), Indicate(labs[11], color=RED, scale_factor=1.5), run_time=0.8)
        self.wait(5.6)
        self.play(FadeOut(eq), run_time=0.3)

        # ---- 6 - 5 with an adder ----
        clear_cap()
        title = swap_cap(self, title, cap("6 − 5 chỉ bằng phép cộng", 36, GOLD))
        m.add("subtract")
        self.play(*[FadeOut(x) for x in (ring, ticks, pointer, pat, *labs.values())], run_time=0.5)
        self.remove(pointer, pat)
        self.play(*[FadeOut(x) for x in (cells, *bit_t, *w_t, wcap, readout)], run_time=0.4)

        xs = [-0.90 + i * 0.95 for i in range(W)]
        cx_out = -0.90 - 0.95
        y_c, y_a, y_b, y_s = 3.05, 2.05, 1.05, -0.35
        A = [0, 1, 1, 0]
        B = [1, 0, 1, 1]

        def digit(v, x, y, col=WHITE, size=46):
            return Text(str(v), font=FONT, font_size=size, color=col, weight=BOLD).move_to([x, y, 0])

        row_a = VGroup(*[digit(v, xs[i], y_a) for i, v in enumerate(A)])
        row_b = VGroup(*[digit(v, xs[i], y_b) for i, v in enumerate(B)])
        lab_a = Text("6", font=FONT, font_size=28, color=DIM).move_to([3.25, y_a, 0])
        lab_b = Text("−5", font=FONT, font_size=28, color=RED).move_to([3.25, y_b, 0])
        plus = Text("+", font=FONT, font_size=40, color=WHITE).move_to([cx_out - 0.2, y_b, 0])
        bar = Line([cx_out - 0.55, 0.40, 0], [xs[-1] + 0.45, 0.40, 0], color=WHITE, stroke_width=3)
        box = SurroundingRectangle(VGroup(*[Square(0.8).move_to([x, y_s, 0]) for x in xs]), color=DIM, buff=0.12)
        box_tag = Text("thanh ghi 4 bit", font=FONT, font_size=16, color=DIM).next_to(box, DOWN, buff=0.10)
        self.play(FadeIn(row_a), FadeIn(lab_a), run_time=0.4)
        self.play(FadeIn(row_b), FadeIn(lab_b), FadeIn(plus), run_time=0.4)
        self.play(Create(bar), Create(box), FadeIn(box_tag), run_time=0.45)
        show_cap("6 = 0110, −5 = 1011. Cộng như số thường, từ phải sang trái.", color=WHITE)
        self.wait(4.8)

        carry = 0
        carries = []
        res = [None] * W
        for i in range(W - 1, -1, -1):
            col = SurroundingRectangle(VGroup(row_a[i], row_b[i]), color=GOLD, buff=0.12)
            self.play(Create(col), run_time=0.25)
            s = A[i] + B[i] + carry
            bit, carry = s % 2, s // 2
            expr = f"{A[i]} + {B[i]}" + (f" + 1" if (i < W - 1 and carries and carries[-1]) else "")
            show_cap(f"Cột {W - 1 - i}: {expr} = {s}  →  viết {bit}" + (", nhớ 1" if carry else ""), color=WHITE)
            d = digit(bit, xs[i], y_s, col=GOLD if bit else DIM)
            res[i] = d
            self.play(FadeIn(d, shift=DOWN * 0.2), run_time=0.35)
            if carry:
                tgt_x = xs[i - 1] if i > 0 else cx_out
                c_m = Text("1", font=FONT, font_size=24, color=GOLD).move_to([tgt_x, y_c, 0])
                self.play(FadeIn(c_m, shift=UP * 0.2), run_time=0.3)
                carries.append(c_m)
            else:
                carries.append(None)
            self.wait(3.3)
            self.play(FadeOut(col), run_time=0.2)

        # carry out falls off the register
        c_out = digit(1, cx_out, y_s, col=RED)
        self.play(FadeIn(c_out), run_time=0.35)
        show_cap("Bit nhớ thứ 5 tràn ra ngoài thanh ghi: bỏ đi.", color=RED)
        self.wait(2.2)
        cross = Cross(c_out, stroke_color=RED, stroke_width=5)
        self.play(Create(cross), run_time=0.35)
        self.play(VGroup(c_out, cross).animate.set_opacity(0.35), run_time=0.3)
        self.wait(1.6)
        ans = Text("0001 = 1", font=FONT, font_size=40, color=GREEN).move_to([0, -1.75, 0])
        self.play(FadeIn(ans), run_time=0.4)
        show_cap("Kết quả 0001 = 1. Đúng 6 − 5 = 1, không cần mạch trừ riêng.", color=GREEN)
        m.add("result")
        self.wait(8.2)

        # ---- recap ----
        clear_cap()
        fade = [row_a, row_b, lab_a, lab_b, plus, bar, box, box_tag, c_out, cross, ans]
        fade += [r for r in res if r is not None] + [c for c in carries if c is not None]
        self.play(*[FadeOut(x) for x in fade], run_time=0.45)
        title = swap_cap(self, title, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Bù hai = 16 mẫu bit xếp thành một vòng.", size=26, color=DIM, y=3.55)
        lines = [
            ("Bit đầu", "trọng số âm: −2^(w−1)"),
            ("4 bit", "từ −8 đến +7"),
            ("Số đối", "đảo bit rồi cộng 1"),
            ("Trừ", "a − b = a + (−b), bỏ bit nhớ tràn"),
            ("Cực đại + 1", "nhảy về cực tiểu âm"),
            ("32 bit", "2³¹ − 1 + 1 → −2³¹: Y2038"),
        ]
        col_n = VGroup(*[Text(a, font=FONT, font_size=22, color=GOLD) for a, _ in lines])
        col_d = VGroup(*[Text(b, font=FONT, font_size=21, color=WHITE) for _, b in lines])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        for a, b in zip(col_n, col_d):
            b.set_y(a.get_y())
        col_n.set_x(-3.45, direction=LEFT)
        col_d.set_x(-1.05, direction=LEFT)
        packed = VGroup(col_n, col_d).move_to([0, 0.45, 0])
        r3 = para("giá trị = −b₃·8 + b₂·4 + b₁·2 + b₀·1", size=26, color=GOLD, y=-3.55)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(1.6)
        self.play(FadeIn(packed), run_time=0.65)
        self.wait(8.4)
        self.play(FadeIn(r3), run_time=0.35)
        self.wait(5.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_twos_complement.txt")
