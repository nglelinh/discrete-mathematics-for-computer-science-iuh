"""Reel 9:16 — Bộ giải mã 2-to-4 (decoder), bài 13-07."""
from circuit_lib import *
from common import *


def dec2(a1, a0):
    return (
        (1 - a1) & (1 - a0),
        (1 - a1) & a0,
        a1 & (1 - a0),
        a1 & a0,
    )


assert dec2(0, 0) == (1, 0, 0, 0)
assert dec2(0, 1) == (0, 1, 0, 0)
assert dec2(1, 0) == (0, 0, 1, 0)
assert dec2(1, 1) == (0, 0, 0, 1)


class Decoder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ giải mã 2-to-4", 44, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Decoder  ·  hai bit địa chỉ, bốn ngõ one-hot", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ý tưởng", 48, GOLD))
        m.add("idea")
        t1 = para("Hai bit địa chỉ A1 A0\nkích hoạt đúng một trong bốn ngõ ra\nY0, Y1, Y2, Y3.", size=30, color=WHITE, y=2.15)
        self.play(FadeIn(t1), run_time=0.55)
        self.wait(8.5)
        t2 = para("Y_i = 1  khi và chỉ khi  (A1 A0)₂ = i.", size=30, color=GOLD, y=0.15)
        self.play(FadeIn(t2), run_time=0.5)
        self.wait(7.5)
        t3 = para("Tại mỗi thời điểm chỉ một ngõ bằng 1,\nba ngõ kia bằng 0 — mã one-hot.", size=28, color=DIM, y=-1.5)
        self.play(FadeIn(t3), run_time=0.5)
        self.wait(9.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Mỗi ngõ ra là một minterm", 34, GOLD))
        m.add("minterms")
        eqs = [
            ("Y0  =  A1'  A0'    (m0)", GOLD),
            ("Y1  =  A1'  A0     (m1)", WHITE),
            ("Y2  =  A1   A0'    (m2)", WHITE),
            ("Y3  =  A1   A0     (m3)", WHITE),
        ]
        y0 = 2.5
        mobs = []
        for k, (txt, col) in enumerate(eqs):
            p = para(txt, size=32, color=col, y=y0 - 1.05 * k)
            mobs.append(p)
            self.play(FadeIn(p), run_time=0.4)
            self.wait(3.2)
        self.wait(4.0)
        note = para("Bốn minterm của hai biến, không thiếu không thừa.", size=24, color=DIM, y=-2.85)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(7.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bảng chân trị", 42, GOLD))
        m.add("truth")
        tbl = truth_table(
            ["A1", "A0", "Y0", "Y1", "Y2", "Y3"],
            [
                ["0", "0", "1", "0", "0", "0"],
                ["0", "1", "0", "1", "0", "0"],
                ["1", "0", "0", "0", "1", "0"],
                ["1", "1", "0", "0", "0", "1"],
            ],
            col_w=0.85, row_h=0.58, font_size=26,
        )
        tbl.move_to([0, 1.15, 0])
        self.play(FadeIn(tbl), run_time=0.7)
        self.wait(6.5)
        for i, msg in enumerate([
            "A = 00₂  →  chỉ Y0 bật.",
            "A = 01₂  →  chỉ Y1 bật.",
            "A = 10₂  →  chỉ Y2 bật.",
            "A = 11₂  →  chỉ Y3 bật.",
        ]):
            h = highlight_row(tbl, i, GOLD)
            n = para(msg, size=28, color=GOLD, y=-2.15)
            self.play(Create(h), FadeIn(n), run_time=0.4)
            self.wait(5.0)
            self.play(FadeOut(h), FadeOut(n), run_time=0.3)
        self.wait(3.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ: bốn cổng AND", 36, GOLD))
        m.add("diagram")
        ys = [2.55, 1.05, -0.45, -1.95]  # Y0..Y3
        gates = [and_gate(h=0.95).move_to([1.05, y, 0]) for y in ys]
        ylabs = [io_pin(f"Y{i}", 26, BLUE).move_to([3.55, ys[i], 0]) for i in range(4)]
        a1 = io_pin("A1", 28).move_to([-3.65, 2.55, 0])
        a0 = io_pin("A0", 28).move_to([-3.65, -1.85, 0])
        n1 = not_gate(h=0.62).move_to([-1.70, 1.70, 0])
        n0 = not_gate(h=0.62).move_to([-1.70, -0.70, 0])
        ln1 = Text("A1'", font=FONT, font_size=18, color=DIM).next_to(n1, UP, buff=0.08)
        ln0 = Text("A0'", font=FONT, font_size=18, color=DIM).next_to(n0, DOWN, buff=0.08)
        a1_bus = -2.95
        a0_bus = -2.40
        mid = -0.45

        def jdot(pt):
            return Dot(pt, radius=0.06, color=WHITE)

        # A1 bus
        a1_j = [a1_bus, a1.get_y(), 0]
        n1_j = [a1_bus, n1.get_y(), 0]
        y2_j = [a1_bus, ys[2], 0]
        y3_a1 = [a1_bus, ys[3], 0]
        w_a1 = VGroup(
            wire(a1.get_right(), a1_j),
            wire(a1_j, y3_a1),
            wire(n1_j, gate_in(n1, 0, 1)),
            elbow(y2_j, gate_in(gates[2], 0, 2), mid_x=mid),
            elbow(y3_a1, gate_in(gates[3], 0, 2), mid_x=mid),
            jdot(a1_j), jdot(n1_j), jdot(y2_j), jdot(y3_a1),
        )
        # ~A1 to Y0, Y1
        n1_out = gate_out(n1)
        n1_split = [n1_out[0] + 0.35, n1.get_y(), 0]
        w_na1 = VGroup(
            wire(n1_out, n1_split),
            elbow(n1_split, gate_in(gates[0], 0, 2), mid_x=mid),
            elbow(n1_split, gate_in(gates[1], 0, 2), mid_x=mid),
            jdot(n1_split),
        )
        # A0 bus
        a0_j = [a0_bus, a0.get_y(), 0]
        n0_j = [a0_bus, n0.get_y(), 0]
        y1_j = [a0_bus, ys[1], 0]
        y3_a0 = [a0_bus, ys[3], 0]
        w_a0 = VGroup(
            wire(a0.get_right(), a0_j),
            wire([a0_bus, ys[1], 0], [a0_bus, ys[3], 0]),
            wire(n0_j, gate_in(n0, 0, 1)),
            elbow(y1_j, gate_in(gates[1], 1, 2), mid_x=mid),
            elbow(y3_a0, gate_in(gates[3], 1, 2), mid_x=mid),
            jdot(a0_j), jdot(n0_j), jdot(y1_j), jdot(y3_a0),
        )
        # ~A0 to Y0, Y2
        n0_out = gate_out(n0)
        n0_split = [n0_out[0] + 0.35, n0.get_y(), 0]
        w_na0 = VGroup(
            wire(n0_out, n0_split),
            elbow(n0_split, gate_in(gates[0], 1, 2), mid_x=mid),
            elbow(n0_split, gate_in(gates[2], 1, 2), mid_x=mid),
            jdot(n0_split),
        )
        wy = VGroup(*[wire(gate_out(gates[i]), ylabs[i].get_left()) for i in range(4)])

        self.play(FadeIn(a1), FadeIn(a0), FadeIn(n1), FadeIn(n0), FadeIn(ln1), FadeIn(ln0), run_time=0.55)
        self.play(*[FadeIn(g) for g in gates], *[FadeIn(l) for l in ylabs], run_time=0.6)
        self.play(FadeIn(w_a1), FadeIn(w_a0), FadeIn(w_na1), FadeIn(w_na0), FadeIn(wy), run_time=0.9)
        self.wait(7.0)
        demo = para("Ví dụ A1 A0 = 10₂: chỉ AND của Y2 nhận đủ 1.", size=24, color=GOLD, y=-3.35)
        self.play(FadeIn(demo), run_time=0.45)
        self.wait(6.5)
        self.play(gates[2][0].animate.set_stroke(GOLD, 4), ylabs[2].animate.set_color(GOLD), run_time=0.5)
        on = para("Y2 = 1,    Y0 = Y1 = Y3 = 0.", size=28, color=GOLD, y=-4.20)
        self.play(FadeIn(on), run_time=0.45)
        self.wait(9.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Để làm gì?", 44, GOLD))
        m.add("apps")
        a1t = para("Chọn một thanh ghi trong tập thanh ghi:\nđịa chỉ A1 A0 bật đúng một đường enable.", size=28, color=WHITE, y=2.15)
        a2t = para("Giải mã mã lệnh (opcode):\nmỗi tổ hợp bit chọn đúng một phép toán.", size=28, color=WHITE, y=0.25)
        a3t = para("Xây bộ nhớ ROM đơn giản:\nmỗi minterm là một dòng nhớ.", size=28, color=GOLD, y=-1.7)
        self.play(FadeIn(a1t), run_time=0.5)
        self.wait(8.0)
        self.play(FadeIn(a2t), run_time=0.5)
        self.wait(8.0)
        self.play(FadeIn(a3t), run_time=0.5)
        self.wait(9.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("2-to-4: hai bit vào, bốn ngõ ra one-hot.\nY_i = 1 đúng khi (A1 A0)₂ = i.", size=28, color=WHITE, y=1.9)
        r2 = para("Mỗi Y_i là một minterm.\nSơ đồ: đảo A1, A0 rồi bốn cổng AND.", size=28, color=WHITE, y=0.1)
        r3 = para("Dùng để chọn thanh ghi, giải mã opcode,\nhoặc làm ROM nhỏ.", size=28, color=GOLD, y=-1.8)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(7.0)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(7.0)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(10.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_decoder.txt")
