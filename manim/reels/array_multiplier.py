"""Reel 9:16 — Mạch nhân mảng 2×2 (array multiplier), bài 13-07."""
from circuit_lib import *
from common import *


def mul2x2(a0, a1, b0, b1):
    pp00 = a0 & b0
    pp10 = a1 & b0
    pp01 = a0 & b1
    pp11 = a1 & b1
    p0 = pp00
    p1 = pp10 ^ pp01
    c1 = pp10 & pp01
    p2 = pp11 ^ c1
    p3 = pp11 & c1
    return (p0, p1, p2, p3), (pp00, pp10, pp01, pp11), c1


bits, pps, c1 = mul2x2(1, 1, 1, 1)
assert bits == (1, 0, 0, 1) and pps == (1, 1, 1, 1) and c1 == 1
bits, _, _ = mul2x2(1, 0, 1, 1)  # 01 * 11 = 0011
assert bits == (1, 1, 0, 0)


def and_cell(label, pos):
    box = RoundedRectangle(width=1.55, height=0.72, corner_radius=0.08,
                           color=WHITE, stroke_width=2.4, fill_color=CELL, fill_opacity=1)
    t = Text(label, font=FONT, font_size=22, color=GOLD).move_to(box)
    g = VGroup(box, t).move_to(pos)
    return g


def ha_cell(label, pos):
    box = RoundedRectangle(width=1.7, height=0.8, corner_radius=0.10,
                           color=WHITE, stroke_width=2.6, fill_color=CELL, fill_opacity=1)
    t = Text(label, font=FONT, font_size=22, color=GOLD).move_to(box)
    g = VGroup(box, t).move_to(pos)
    return g


class ArrayMultiplier(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Mạch nhân mảng 2×2", 42, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Array multiplier  ·  tích riêng phần rồi cộng cột", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(7.2)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ý tưởng: nhân đặt tính", 36, GOLD))
        m.add("idea")
        t1 = para("Nhân hai số không dấu n bit\ngiống phép nhân đặt tính bằng tay.", size=28, color=WHITE, y=2.5)
        self.play(FadeIn(t1), run_time=0.5)
        self.wait(5.5)
        eq = para("A × B  =  Σ  (A_i · B_j)  ·  2^(i+j)", size=30, color=GOLD, y=0.85)
        self.play(FadeIn(eq), run_time=0.55)
        self.wait(6.5)
        t2 = para("Mỗi tích bit A_i B_j do một cổng AND.\nGọi đó là tích riêng phần.\nCùng trọng số 2^k thì cộng lại\nbằng half adder và full adder.", size=28, color=WHITE, y=-1.4)
        self.play(FadeIn(t2), run_time=0.55)
        self.wait(9.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Đặt tính 2×2", 44, GOLD))
        m.add("longhand")
        #   a1 a0
        # × b1 b0
        MONO = "Menlo"
        xs = [-2.35, -0.85, 0.65, 2.15]  # p3 p2 p1 p0

        def cell(txt, col, y, size=30, color=WHITE):
            m = Text(txt, font=MONO, font_size=size, color=color)
            m.move_to([xs[col], y, 0])
            return m

        def bar(y):
            return Line([xs[0] - 0.7, y, 0], [xs[3] + 0.7, y, 0], color=DIM, stroke_width=2)

        rows = VGroup(
            cell("a1", 2, 2.55), cell("a0", 3, 2.55),
            Text("×", font=MONO, font_size=30, color=WHITE).move_to([xs[1], 1.85, 0]),
            cell("b1", 2, 1.85), cell("b0", 3, 1.85),
            bar(1.35),
            cell("a1b0", 2, 0.75, 26, GOLD), cell("a0b0", 3, 0.75, 26, GOLD),
            cell("a1b1", 1, -0.05, 26, BLUE), cell("a0b1", 2, -0.05, 26, BLUE),
            bar(-0.65),
            cell("p3", 0, -1.25), cell("p2", 1, -1.25),
            cell("p1", 2, -1.25), cell("p0", 3, -1.25),
        )
        self.play(FadeIn(rows), run_time=0.8)
        self.wait(6.0)
        note = para("Hàng b0 ở phải.  Hàng b1 dịch trái một cột\nvì nhân với 2¹.", size=24, color=DIM, y=-2.35)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(7.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Công thức từng bit", 38, GOLD))
        m.add("exprs")
        e0 = para("p0  =  a0 b0", size=32, color=GOLD, y=2.5)
        self.play(FadeIn(e0), run_time=0.45)
        self.wait(4.5)
        e1 = para("p1  =  a1b0  ⊕  a0b1\nnhớ c1  =  a1b0  ·  a0b1", size=30, color=WHITE, y=0.85)
        self.play(FadeIn(e1), run_time=0.5)
        self.wait(6.5)
        e2 = para("p2, p3  lấy từ nửa bộ cộng:\n(p2, p3)  =  HA(a1b1,  c1)", size=30, color=WHITE, y=-1.15)
        self.play(FadeIn(e2), run_time=0.5)
        self.wait(7.0)
        e3 = para("Bốn cổng AND và hai half adder là đủ.", size=26, color=DIM, y=-2.7)
        self.play(FadeIn(e3), run_time=0.4)
        self.wait(5.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ mạch 2×2", 40, GOLD))
        m.add("diagram")
        # 4 AND cells in a 2x2-ish row, then 2 HA
        ands = [
            and_cell("a0·b0", [-2.05, 2.55, 0]),
            and_cell("a1·b0", [0.55, 2.55, 0]),
            and_cell("a0·b1", [-2.05, 1.15, 0]),
            and_cell("a1·b1", [0.55, 1.15, 0]),
        ]
        p0l = Text("p0", font=FONT, font_size=26, color=BLUE).next_to(ands[0], LEFT, buff=0.22)
        ha1 = ha_cell("HA  (p1, c1)", [0.55, -0.55, 0])
        ha2 = ha_cell("HA  (p2, p3)", [0.55, -2.25, 0])
        labs = VGroup(
            Text("p1", font=FONT, font_size=24, color=BLUE).next_to(ha1, RIGHT, buff=0.22),
            Text("c1", font=FONT, font_size=22, color=DIM).next_to(ha1, DOWN, buff=0.18),
            Text("p2", font=FONT, font_size=24, color=BLUE).next_to(ha2, LEFT, buff=0.22),
            Text("p3", font=FONT, font_size=24, color=BLUE).next_to(ha2, RIGHT, buff=0.22),
        )
        self.play(*[FadeIn(a) for a in ands], FadeIn(p0l), run_time=0.7)
        self.wait(5.5)
        self.play(FadeIn(ha1), FadeIn(labs[0]), FadeIn(labs[1]), run_time=0.55)
        self.wait(5.0)
        self.play(FadeIn(ha2), FadeIn(labs[2]), FadeIn(labs[3]), run_time=0.55)
        self.wait(7.0)
        foot = para("AND tạo tích riêng phần.\nHA cộng các bit cùng cột.", size=24, color=DIM, y=-3.75)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ví dụ: 11₂ × 11₂  (3 × 3)", 34, GOLD))
        m.add("example")
        ex1 = para("A = 11₂,  B = 11₂.  Mọi tích riêng phần bằng 1.", size=26, color=WHITE, y=3.35)
        self.play(FadeIn(ex1), run_time=0.45)
        self.wait(5.0)
        MONO = "Menlo"
        xs = [-2.35, -0.85, 0.65, 2.15]

        def cell(txt, col, y, size=32, color=WHITE):
            m = Text(txt, font=MONO, font_size=size, color=color)
            m.move_to([xs[col], y, 0])
            return m

        def bar(y):
            return Line([xs[0] - 0.7, y, 0], [xs[3] + 0.7, y, 0], color=DIM, stroke_width=2)

        grid = VGroup(
            cell("1", 2, 2.45), cell("1", 3, 2.45),
            Text("×", font=MONO, font_size=32, color=WHITE).move_to([xs[1], 1.8, 0]),
            cell("1", 2, 1.8), cell("1", 3, 1.8),
            bar(1.35),
            cell("1", 2, 0.85, 32, GOLD), cell("1", 3, 0.85, 32, GOLD),
            cell("1", 1, 0.15, 32, BLUE), cell("1", 2, 0.15, 32, BLUE),
            bar(-0.4),
            cell("1", 0, -1.0, 34, GOLD), cell("0", 1, -1.0, 34, GOLD),
            cell("0", 2, -1.0, 34, GOLD), cell("1", 3, -1.0, 34, GOLD),
        )
        self.play(FadeIn(grid), run_time=0.7)
        self.wait(9.0)
        walk = para("p0 = 1.   p1 = 1 ⊕ 1 = 0,  c1 = 1.\nHA(1, 1) cho p2 = 0, p3 = 1.", size=26, color=WHITE, y=-2.35)
        self.play(FadeIn(walk), run_time=0.5)
        self.wait(6.5)
        res = para("1001₂  =  9.   Đúng 3 × 3.", size=32, color=GOLD, y=-3.7)
        self.play(FadeIn(res), run_time=0.45)
        self.wait(7.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Độ phức tạp", 44, GOLD))
        m.add("complexity")
        k1 = para("Số cổng AND:  n².\nMỗi cặp bit một cổng.", size=30, color=WHITE, y=2.15)
        k2 = para("Số bộ cộng: bậc Θ(n²)\ntrong mạch mảng cổ điển.", size=30, color=WHITE, y=0.25)
        k3 = para("Độ rộng kết quả:  2n bit\n(với số nguyên không dấu).", size=30, color=GOLD, y=-1.7)
        self.play(FadeIn(k1), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(k2), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(k3), run_time=0.5)
        self.wait(8.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("Tích riêng phần A_i B_j do cổng AND.\nCộng theo cột giống nhân đặt tính.", size=28, color=WHITE, y=1.9)
        r2 = para("2×2: p0 = a0b0,  p1 và c1 từ một HA,\np2 và p3 từ HA thứ hai.", size=28, color=WHITE, y=0.0)
        r3 = para("11₂ × 11₂ = 1001₂ = 9.\nTổng quát: n² AND, kết quả 2n bit.", size=28, color=GOLD, y=-2.0)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(9.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_array_multiplier.txt")
