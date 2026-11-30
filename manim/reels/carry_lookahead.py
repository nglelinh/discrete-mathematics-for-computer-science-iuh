"""Reel 9:16 — Bộ cộng tính trước nhớ (carry lookahead), bài 13-07."""
from circuit_lib import *
from common import *


def gen(a, b):
    return a & b


def prop(a, b):
    return a ^ b


# A=1011, B=0110, LSB first
A = [1, 1, 0, 1]
B = [0, 1, 1, 0]
G = [gen(a, b) for a, b in zip(A, B)]
P = [prop(a, b) for a, b in zip(A, B)]
assert G == [0, 1, 0, 0]  # G0..G3
assert P == [1, 0, 1, 1]  # P0..P3
# lesson writes G=(0,0,1,0), P=(1,1,0,1) as MSB-first
assert (G[3], G[2], G[1], G[0]) == (0, 0, 1, 0)
assert (P[3], P[2], P[1], P[0]) == (1, 1, 0, 1)

C0 = 0
C1 = G[0] | (P[0] & C0)
C2 = G[1] | (P[1] & G[0]) | (P[1] & P[0] & C0)
C3 = G[2] | (P[2] & G[1]) | (P[2] & P[1] & G[0]) | (P[2] & P[1] & P[0] & C0)
C4 = (
    G[3]
    | (P[3] & G[2])
    | (P[3] & P[2] & G[1])
    | (P[3] & P[2] & P[1] & G[0])
    | (P[3] & P[2] & P[1] & P[0] & C0)
)
assert (C1, C2, C3, C4) == (0, 1, 1, 1)
S = [P[i] ^ [C0, C1, C2, C3][i] for i in range(4)]
assert S == [1, 0, 0, 0]  # 10001 with C4


class CarryLookahead(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng tính trước nhớ", 40, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Carry lookahead  ·  G_i, P_i  ·  nhớ song song", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(7.2)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Nút thắt của ripple-carry", 34, GOLD))
        m.add("bottleneck")
        t1 = para("Trong bộ cộng lan truyền nhớ,\nC4 phải chờ C1, rồi C2, rồi C3.", size=30, color=WHITE, y=2.3)
        self.play(FadeIn(t1), run_time=0.5)
        self.wait(5.5)
        t2 = para("t_RCA  ≈  n  ·  t_FA    —    độ trễ tỉ lệ n.", size=30, color=GOLD, y=0.7)
        self.play(FadeIn(t2), run_time=0.5)
        self.wait(5.5)
        t3 = para("Làm sao tính nhớ mà không chờ\nlan từng bậc?", size=30, color=DIM, y=-0.9)
        self.play(FadeIn(t3), run_time=0.5)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Hai câu hỏi tại mỗi bit", 36, GOLD))
        m.add("gp")
        q = para("Tại cột i, không nhìn Cin, hỏi hai việc:", size=28, color=WHITE, y=3.15)
        self.play(FadeIn(q), run_time=0.45)
        self.wait(3.8)
        g_eq = para("G_i  =  A_i  ·  B_i", size=38, color=GOLD, y=1.85)
        g_ex = para("Sinh nhớ: cả hai bit đều 1,\nthì chắc chắn có nhớ ra,\nkhông cần biết Cin.", size=26, color=WHITE, y=0.45)
        self.play(FadeIn(g_eq), run_time=0.5)
        self.play(FadeIn(g_ex), run_time=0.45)
        self.wait(7.0)
        p_eq = para("P_i  =  A_i  ⊕  B_i", size=38, color=BLUE, y=-1.35)
        p_ex = para("Truyền nhớ: đúng một trong hai bit\nbằng 1, thì nhớ vào sẽ đi xuyên qua.", size=26, color=WHITE, y=-2.7)
        self.play(FadeIn(p_eq), run_time=0.5)
        self.play(FadeIn(p_ex), run_time=0.45)
        self.wait(7.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Công thức nhớ", 44, GOLD))
        m.add("recurrence")
        r0 = para("Nhớ ra cột i luôn là:", size=28, color=WHITE, y=3.2)
        self.play(FadeIn(r0), run_time=0.4)
        rec = para("C(i+1)  =  G_i  +  P_i  C_i", size=36, color=GOLD, y=2.15)
        self.play(FadeIn(rec), run_time=0.55)
        self.wait(6.0)
        r1 = para("Mở ra vài bước, C1 rồi C2, rồi C4\ntoàn bằng G, P và C0 — không cần chờ.", size=26, color=DIM, y=0.7)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(5.0)
        c4 = para(
            "C4  =  G3\n"
            "     +  P3 G2\n"
            "     +  P3 P2 G1\n"
            "     +  P3 P2 P1 G0\n"
            "     +  P3 P2 P1 P0 C0",
            size=28, color=WHITE, y=-2.15,
        )
        self.play(FadeIn(c4), run_time=0.7)
        self.wait(10.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ví dụ: 1011₂ + 0110₂", 36, GOLD))
        m.add("example_gp")
        hint = para("Cùng phép cộng 11 + 6 = 17.  C0 = 0.", size=26, color=DIM, y=5.45)
        self.play(FadeIn(hint), run_time=0.4)
        headers = ["i", "A_i", "B_i", "G_i", "P_i"]
        rows = [
            ["0", "1", "0", "0", "1"],
            ["1", "1", "1", "1", "0"],
            ["2", "0", "1", "0", "1"],
            ["3", "1", "0", "0", "1"],
        ]
        tbl = truth_table(headers, rows, col_w=1.05, row_h=0.58, font_size=28)
        tbl.move_to([0, 1.35, 0])
        self.play(FadeIn(tbl), run_time=0.7)
        self.wait(8.0)
        # highlight generate at i=1
        hl = highlight_row(tbl, 1, GOLD)
        self.play(Create(hl), run_time=0.45)
        note_g = para("Cột 1: A và B cùng 1  →  G1 = 1, P1 = 0.", size=26, color=GOLD, y=-1.55)
        self.play(FadeIn(note_g), run_time=0.45)
        self.wait(5.5)
        vec = para("G = (G3 G2 G1 G0) = (0 0 1 0)\nP = (P3 P2 P1 P0) = (1 1 0 1)", size=28, color=WHITE, y=-3.15)
        self.play(FadeIn(vec), run_time=0.55)
        self.wait(8.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Thay vào C4 — không chờ lan", 34, GOLD))
        m.add("plug_c4")
        terms = [
            ("G3", "0", False),
            ("P3 G2", "1 · 0 = 0", False),
            ("P3 P2 G1", "1 · 1 · 1 = 1", True),
            ("P3 P2 P1 G0", "1 · 1 · 0 · 0 = 0", False),
            ("P3 P2 P1 P0 C0", "… · 0 = 0", False),
        ]
        lines = VGroup()
        y0 = 3.15
        for k, (name, val, hot) in enumerate(terms):
            left = Text(name, font=FONT, font_size=24, color=GOLD if hot else WHITE)
            right = Text(val, font=FONT, font_size=24, color=GOLD if hot else DIM)
            left.move_to([-3.55, y0 - 0.85 * k, 0], aligned_edge=LEFT)
            right.move_to([0.45, y0 - 0.85 * k, 0], aligned_edge=LEFT)
            lines.add(VGroup(left, right))
        for grp in lines:
            self.play(FadeIn(grp), run_time=0.4)
            self.wait(1.6)
        self.wait(2.0)
        res = para("C4 = 1,  nhờ đúng một số hạng:  P3 P2 G1.", size=28, color=GOLD, y=-2.55)
        self.play(FadeIn(res), run_time=0.5)
        self.wait(4.5)
        speed = para("Hai tầng cổng (AND rồi OR),\nkhông phải bốn lần chờ t_FA.", size=26, color=WHITE, y=-3.85)
        self.play(FadeIn(speed), run_time=0.45)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tổng: S_i = P_i ⊕ C_i", 36, GOLD))
        m.add("sums")
        s0 = para("Đã có mọi Ci cùng lúc. Bit tổng là XOR quen thuộc.", size=26, color=DIM, y=3.2)
        self.play(FadeIn(s0), run_time=0.45)
        self.wait(4.0)
        carries = [0, 0, 1, 1, 1]  # C0..C4
        rows2 = [
            ["0", "1", "0", "1"],
            ["1", "0", "0", "0"],
            ["2", "1", "1", "0"],
            ["3", "1", "1", "0"],
        ]
        tbl2 = truth_table(["i", "P_i", "C_i", "S_i"], rows2, col_w=1.05, row_h=0.58, font_size=28)
        tbl2.move_to([0, 0.55, 0])
        self.play(FadeIn(tbl2), run_time=0.65)
        self.wait(7.5)
        final = para("C4 S3 S2 S1 S0  =  10001₂  =  17.", size=30, color=GOLD, y=-2.35)
        self.play(FadeIn(final), run_time=0.5)
        self.wait(7.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Độ trễ", 48, GOLD))
        m.add("delay")
        d1 = para("G_i và P_i tính song song,\nchỉ một tầng AND hoặc XOR.", size=28, color=WHITE, y=2.2)
        self.play(FadeIn(d1), run_time=0.5)
        self.wait(5.5)
        d2 = para("Mọi bit nhớ ra từ G, P, C0\nqua vài tầng AND–OR, không chờ lan.", size=28, color=WHITE, y=0.4)
        self.play(FadeIn(d2), run_time=0.5)
        self.wait(6.0)
        d3 = para("4 bit: C4 ổn định sau khoảng 2 tầng cổng.\nTổng quát, cây CLA cho độ trễ O(log n).", size=26, color=GOLD, y=-1.55)
        self.play(FadeIn(d3), run_time=0.5)
        self.wait(7.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("G_i = A_i B_i sinh nhớ.\nP_i = A_i ⊕ B_i truyền nhớ.", size=28, color=WHITE, y=2.15)
        r2 = para("C(i+1) = G_i + P_i C_i, mở hết ra\nthành biểu thức của G, P và C0.", size=28, color=WHITE, y=0.15)
        r3 = para("Cùng ví dụ 11 + 6, C4 = P3 P2 G1 = 1\nchỉ sau hai tầng cổng — không ripple.", size=28, color=GOLD, y=-1.95)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(5.0)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(8.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_carry_lookahead.txt")
