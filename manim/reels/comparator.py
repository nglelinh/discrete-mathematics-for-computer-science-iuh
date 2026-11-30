"""Reel 9:16 — Bộ so sánh 1-bit (comparator), bài 13-07."""
from circuit_lib import *
from common import *


def cmp1(a, b):
    eq = 1 - (a ^ b)
    gt = a & (1 - b)
    lt = (1 - a) & b
    return eq, gt, lt


assert cmp1(0, 0) == (1, 0, 0)
assert cmp1(0, 1) == (0, 0, 1)
assert cmp1(1, 0) == (0, 1, 0)
assert cmp1(1, 1) == (1, 0, 0)


class Comparator(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ so sánh 1-bit", 44, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Comparator  ·  bằng, lớn hơn, nhỏ hơn", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(8.2)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ba câu hỏi", 48, GOLD))
        m.add("idea")
        t1 = para("Cho hai bit A và B, mạch tổ hợp\ntrả lời cùng lúc ba việc:", size=30, color=WHITE, y=2.3)
        self.play(FadeIn(t1), run_time=0.5)
        self.wait(6.5)
        t2 = para("A = B,    A > B,    A < B.", size=36, color=GOLD, y=0.7)
        self.play(FadeIn(t2), run_time=0.55)
        self.wait(6.0)
        t3 = para("Đúng một trong ba tín hiệu bằng 1,\nvì hai bit chỉ có thể bằng, lớn hơn, hoặc nhỏ hơn.", size=26, color=DIM, y=-0.9)
        self.play(FadeIn(t3), run_time=0.5)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Biểu thức", 48, GOLD))
        m.add("expr")
        e1 = para("EQ   (A = B)   =   (A ⊕ B)'", size=32, color=GOLD, y=2.35)
        e1b = para("cũng viết  A B  +  A' B'", size=26, color=DIM, y=1.55)
        self.play(FadeIn(e1), FadeIn(e1b), run_time=0.55)
        self.wait(7.5)
        e2 = para("GT   (A > B)   =   A · B'", size=32, color=WHITE, y=0.35)
        e2b = para("A bằng 1 và B bằng 0.", size=26, color=DIM, y=-0.4)
        self.play(FadeIn(e2), FadeIn(e2b), run_time=0.5)
        self.wait(5.5)
        e3 = para("LT   (A < B)   =   A' · B", size=32, color=WHITE, y=-1.5)
        e3b = para("A bằng 0 và B bằng 1.", size=26, color=DIM, y=-2.25)
        self.play(FadeIn(e3), FadeIn(e3b), run_time=0.5)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bảng chân trị", 42, GOLD))
        m.add("truth")
        tbl = truth_table(
            ["A", "B", "EQ", "GT", "LT"],
            [
                ["0", "0", "1", "0", "0"],
                ["0", "1", "0", "0", "1"],
                ["1", "0", "0", "1", "0"],
                ["1", "1", "1", "0", "0"],
            ],
            col_w=0.95, row_h=0.58, font_size=28,
        )
        tbl.move_to([0, 1.2, 0])
        self.play(FadeIn(tbl), run_time=0.7)
        self.wait(5.0)
        for i, msg in enumerate([
            "0 và 0: bằng nhau, EQ = 1.",
            "0 < 1: LT = 1.",
            "1 > 0: GT = 1.",
            "1 và 1: lại bằng nhau, EQ = 1.",
        ]):
            h = highlight_row(tbl, i, GOLD)
            n = para(msg, size=28, color=GOLD, y=-2.15)
            self.play(Create(h), FadeIn(n), run_time=0.4)
            self.wait(4.4)
            self.play(FadeOut(h), FadeOut(n), run_time=0.3)
        self.wait(2.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ cổng", 44, GOLD))
        m.add("diagram")
        # A, B left
        # XOR then NOT → EQ
        # NOT B, AND with A → GT
        # NOT A, AND with B → LT
        xor = xor_gate(h=1.0).move_to([0.35, 2.35, 0])
        nt_eq = not_gate(h=0.7).move_to([2.25, 2.35, 0])
        nt_b = not_gate(h=0.62).move_to([-1.15, 0.25, 0])
        and_gt = and_gate(h=0.95).move_to([1.40, 0.25, 0])
        nt_a = not_gate(h=0.62).move_to([-1.15, -1.85, 0])
        and_lt = and_gate(h=0.95).move_to([1.40, -1.85, 0])
        a = io_pin("A", 28).move_to([-3.65, 1.20, 0])
        b = io_pin("B", 28).move_to([-3.65, -0.70, 0])
        eq = io_pin("EQ", 26, BLUE).move_to([3.60, 2.35, 0])
        gt = io_pin("GT", 26, BLUE).move_to([3.60, 0.25, 0])
        lt = io_pin("LT", 26, BLUE).move_to([3.60, -1.85, 0])
        lb = Text("B'", font=FONT, font_size=16, color=DIM).next_to(nt_b, UP, buff=0.06)
        la = Text("A'", font=FONT, font_size=16, color=DIM).next_to(nt_a, DOWN, buff=0.06)

        def jdot(pt):
            return Dot(pt, radius=0.06, color=WHITE)

        a_bus, b_bus = -2.95, -2.35
        a_j = [a_bus, a.get_y(), 0]
        b_j = [b_bus, b.get_y(), 0]
        a_xor = [a_bus, gate_in(xor, 0, 2)[1], 0]
        b_xor = [b_bus, gate_in(xor, 1, 2)[1], 0]
        a_gt = [a_bus, gate_in(and_gt, 0, 2)[1], 0]
        a_na = [a_bus, nt_a.get_y(), 0]
        b_nb = [b_bus, nt_b.get_y(), 0]
        b_lt = [b_bus, gate_in(and_lt, 1, 2)[1], 0]

        w = VGroup(
            wire(a.get_right(), a_j),
            wire(a_j, a_xor),
            wire(a_xor, a_na),
            elbow(a_xor, gate_in(xor, 0, 2), mid_x=a_bus),
            elbow(a_gt, gate_in(and_gt, 0, 2), mid_x=-0.15),
            wire(a_na, gate_in(nt_a, 0, 1)),
            jdot(a_j), jdot(a_xor), jdot(a_gt), jdot(a_na),
            wire(b.get_right(), b_j),
            wire(b_xor, b_lt),
            elbow(b_xor, gate_in(xor, 1, 2), mid_x=b_bus),
            wire(b_nb, gate_in(nt_b, 0, 1)),
            elbow(b_lt, gate_in(and_lt, 1, 2), mid_x=-0.15),
            jdot(b_j), jdot(b_xor), jdot(b_nb), jdot(b_lt),
            wire(gate_out(xor), gate_in(nt_eq, 0, 1)),
            wire(gate_out(nt_eq), eq.get_left()),
            wire(gate_out(nt_b), gate_in(and_gt, 1, 2)),
            wire(gate_out(and_gt), gt.get_left()),
            wire(gate_out(nt_a), gate_in(and_lt, 0, 2)),
            wire(gate_out(and_lt), lt.get_left()),
        )
        self.play(FadeIn(a), FadeIn(b), run_time=0.4)
        self.play(
            FadeIn(xor), FadeIn(nt_eq), FadeIn(eq),
            FadeIn(nt_b), FadeIn(and_gt), FadeIn(gt), FadeIn(lb),
            FadeIn(nt_a), FadeIn(and_lt), FadeIn(lt), FadeIn(la),
            run_time=0.7,
        )
        self.play(FadeIn(w), run_time=0.85)
        foot = para("XOR rồi đảo cho EQ.  GT = A · B'.  LT = A' · B.", size=22, color=DIM, y=-3.35)
        self.play(FadeIn(foot), run_time=0.4)
        self.wait(12.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Hai ví dụ", 44, GOLD))
        m.add("examples")
        x1 = para("A = 1,  B = 0.", size=30, color=WHITE, y=2.5)
        self.play(FadeIn(x1), run_time=0.4)
        self.wait(3.5)
        x1b = para("EQ = 0,   GT = 1 · 0' = 1,   LT = 0.\nMột lớn hơn không.", size=28, color=GOLD, y=1.2)
        self.play(FadeIn(x1b), run_time=0.5)
        self.wait(7.5)
        x2 = para("A = 1,  B = 1.", size=30, color=WHITE, y=-0.35)
        self.play(FadeIn(x2), run_time=0.4)
        self.wait(3.5)
        x2b = para("A ⊕ B = 0, đảo lại EQ = 1.\nGT = LT = 0.  Hai bit bằng nhau.", size=28, color=GOLD, y=-1.7)
        self.play(FadeIn(x2b), run_time=0.5)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("So sánh n bit", 42, GOLD))
        m.add("nbit")
        n1 = para("Muốn so sánh hai số n bit,\nđi từ bit cao nhất (MSB) xuống.", size=30, color=WHITE, y=2.2)
        self.play(FadeIn(n1), run_time=0.5)
        self.wait(6.0)
        n2 = para("Tại bit cao nhất khác nhau:\nA_i = 1, B_i = 0  →  A > B;\nngược lại  A < B.  Dừng ngay.", size=28, color=WHITE, y=0.2)
        self.play(FadeIn(n2), run_time=0.55)
        self.wait(8.0)
        n3 = para("Nếu bằng nhau, chuyển xuống bit kế.\nMọi bit bằng thì hai số bằng nhau.", size=28, color=GOLD, y=-1.85)
        self.play(FadeIn(n3), run_time=0.5)
        self.wait(9.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("EQ = (A ⊕ B)',   GT = A B',   LT = A' B.", size=28, color=WHITE, y=1.9)
        r2 = para("Đúng một trong ba ngõ bằng 1.\nMạch tổ hợp, không giữ trạng thái.", size=28, color=WHITE, y=0.25)
        r3 = para("Số n bit: ghép tầng từ MSB xuống thấp dần.", size=28, color=GOLD, y=-1.5)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(10.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_comparator.txt")
