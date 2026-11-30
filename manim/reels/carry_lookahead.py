"""Reel 9:16 — Bộ cộng tính trước nhớ (carry lookahead), mô phỏng, bài 13-07."""
from circuit_lib import *
from common import *


def gen(a, b):
    return a & b


def prop(a, b):
    return a ^ b


# A=1011, B=0110, LSB first — cùng ví dụ 11+6 như ripple-carry
A_BITS = [1, 1, 0, 1]
B_BITS = [0, 1, 1, 0]
G_BITS = [gen(a, b) for a, b in zip(A_BITS, B_BITS)]
P_BITS = [prop(a, b) for a, b in zip(A_BITS, B_BITS)]
assert G_BITS == [0, 1, 0, 0]
assert P_BITS == [1, 0, 1, 1]
assert (G_BITS[3], G_BITS[2], G_BITS[1], G_BITS[0]) == (0, 0, 1, 0)
assert (P_BITS[3], P_BITS[2], P_BITS[1], P_BITS[0]) == (1, 1, 0, 1)

C0 = 0
C1 = G_BITS[0] | (P_BITS[0] & C0)
C2 = G_BITS[1] | (P_BITS[1] & G_BITS[0]) | (P_BITS[1] & P_BITS[0] & C0)
C3 = (
    G_BITS[2]
    | (P_BITS[2] & G_BITS[1])
    | (P_BITS[2] & P_BITS[1] & G_BITS[0])
    | (P_BITS[2] & P_BITS[1] & P_BITS[0] & C0)
)
C4 = (
    G_BITS[3]
    | (P_BITS[3] & G_BITS[2])
    | (P_BITS[3] & P_BITS[2] & G_BITS[1])
    | (P_BITS[3] & P_BITS[2] & P_BITS[1] & G_BITS[0])
    | (P_BITS[3] & P_BITS[2] & P_BITS[1] & P_BITS[0] & C0)
)
CARRIES = [C0, C1, C2, C3, C4]
assert CARRIES == [0, 0, 1, 1, 1]
S_BITS = [P_BITS[i] ^ CARRIES[i] for i in range(4)]
assert S_BITS == [1, 0, 0, 0]


def _cap(l1, l2, y=-4.70):
    t1 = Text(l1, font=FONT, font_size=23, color=GOLD)
    t2 = Text(l2, font=FONT, font_size=20, color=GOLD)
    if t2.width > 7.6:
        t2.scale_to_fit_width(7.6)
    if t1.width > 7.6:
        t1.scale_to_fit_width(7.6)
    return VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, y, 0])


def flash_many(scene, gates, colors, rt=0.4):
    scene.play(
        *[
            g.animate.set_stroke(col, width=GATE_W + 1.6).set_fill(col, 0.28)
            for g, col in zip(gates, colors)
        ],
        run_time=rt,
    )
    scene.play(
        *[
            g.animate.set_stroke(WHITE, width=GATE_W).set_fill(col, 0.0)
            for g, col in zip(gates, colors)
        ],
        run_time=rt * 0.65,
    )


class CarryLookahead(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng tính trước nhớ", 40, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Carry lookahead  ·  cùng phép 11 + 6, nhưng nhớ không lan từng bậc", size=24, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.4)
        hook = para(
            "Mỗi cột tự tính G (sinh nhớ) và P (truyền nhớ).\n"
            "Rồi mọi bit nhớ sáng cùng lúc — không chờ FA0 rồi FA1.",
            size=24, color=DIM, y=5.38,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.2)
        self.play(FadeOut(sub), FadeOut(hook), run_time=0.3)

        c = swap_cap(self, c, cap("Theo dõi tín hiệu — nhớ song song", 32, GOLD))
        m.add("sim")

        gh = 0.68
        ys = [0.35, 1.50, 2.65, 3.80]  # i = 0..3, LSB dưới
        sw_a, sw_b, ands, xors, lp_g, lp_p = [], [], [], [], [], []
        wa, wb, wg, wp = [], [], [], []

        for i, y in enumerate(ys):
            a = Switch(f"A{i}", font_size=16, box=0.46).move_to([-3.55, y, 0])
            b = Switch(f"B{i}", font_size=16, box=0.46).move_to([-2.45, y, 0])
            ag = and_gate(h=gh).move_to([-0.85, y, 0])
            xg = xor_gate(h=gh).move_to([1.55, y, 0])
            g = Lamp(f"G{i}", name_side=UP, font_size=15, r=0.18)
            g.shift(np.array([0.40, y, 0.0]) - g.body.get_center())
            p = Lamp(f"P{i}", name_side=UP, font_size=16, r=0.20)
            p.shift(np.array([2.85, y, 0.0]) - p.body.get_center())
            sw_a.append(a); sw_b.append(b)
            ands.append(ag); xors.append(xg)
            lp_g.append(g); lp_p.append(p)
            # A,B rẽ vào cả AND và XOR
            split_a = np.array([-1.70, y + 0.14, 0.0])
            split_b = np.array([-1.70, y - 0.14, 0.0])
            wa.append((
                polyline(a.port() + RIGHT * 0.03, np.array([-1.70, a.body.get_y(), 0.0]), split_a),
                polyline(split_a, gate_in(ag, 0, 2)),
                polyline(split_a, np.array([0.40, y + 0.30, 0.0]), np.array([1.05, y + 0.30, 0.0]), gate_in(xg, 0, 2)),
            ))
            wb.append((
                polyline(b.port() + RIGHT * 0.03, np.array([-1.70, b.body.get_y(), 0.0]), split_b),
                polyline(split_b, gate_in(ag, 1, 2)),
                polyline(split_b, np.array([0.40, y - 0.30, 0.0]), np.array([1.05, y - 0.30, 0.0]), gate_in(xg, 1, 2)),
            ))
            wg.append(polyline(gate_out(ag) + RIGHT * 0.02, g.port() - RIGHT * 0.03))
            wp.append(polyline(gate_out(xg) + RIGHT * 0.02, p.port() - RIGHT * 0.03))

        sw_c0 = Switch("C0", font_size=16, box=0.46).move_to([-3.00, -0.80, 0])
        t_and = Text("AND  →  G", font=FONT, font_size=14, color=DIM).move_to([-0.85, 4.22, 0])
        t_xor = Text("XOR  →  P", font=FONT, font_size=14, color=DIM).move_to([1.55, 4.22, 0])

        # Khối CLA
        cla = RoundedRectangle(
            width=7.4, height=1.15, corner_radius=0.12,
            color=WHITE, stroke_width=2.6, fill_color=CELL, fill_opacity=1,
        ).move_to([0, -2.05, 0])
        cla_tag = Text("Khối tính nhớ  (mọi Ci cùng lúc)", font=FONT, font_size=18, color=GOLD)
        cla_tag.next_to(cla, UP, buff=0.10)
        lp_c = []
        for i, name in enumerate(["C1", "C2", "C3", "C4"]):
            lp = Lamp(name, name_side=UP, font_size=16, r=0.24)
            lp.shift(np.array([-2.25 + i * 1.50, -2.12, 0.0]) - lp.body.get_center())
            lp_c.append(lp)

        # Hàng kết quả: C4 S3 S2 S1 S0
        lp_s = []
        lp_c4s = Lamp("C4", name_side=UP, font_size=16, r=0.24)
        lp_c4s.shift(np.array([-2.60, -3.50, 0.0]) - lp_c4s.body.get_center())
        for i, name in enumerate(["S3", "S2", "S1", "S0"]):
            lp = Lamp(name, name_side=UP, font_size=16, r=0.24)
            lp.shift(np.array([-1.15 + i * 1.20, -3.50, 0.0]) - lp.body.get_center())
            lp_s.append(lp)
        # lp_s stored MSB first; S_BITS is LSB first

        # Build: slices then CLA then S
        self.play(FadeIn(t_and), FadeIn(t_xor), FadeIn(sw_c0), run_time=0.4)
        for i in range(4):
            self.play(
                FadeIn(sw_a[i]), FadeIn(sw_b[i]),
                FadeIn(ands[i]), FadeIn(xors[i]),
                FadeIn(lp_g[i]), FadeIn(lp_p[i]),
                Create(wa[i][0]), Create(wa[i][1]), Create(wa[i][2]),
                Create(wb[i][0]), Create(wb[i][1]), Create(wb[i][2]),
                Create(wg[i]), Create(wp[i]),
                run_time=0.40,
            )
        self.wait(1.2)
        self.play(FadeIn(cla), FadeIn(cla_tag), *[FadeIn(x) for x in lp_c], run_time=0.55)
        self.wait(1.0)
        self.play(FadeIn(lp_c4s), *[FadeIn(x) for x in lp_s], run_time=0.5)
        hint = _cap(
            "Bốn cột tính G và P độc lập, cùng lúc.",
            "G = A·B (sinh nhớ).  P = A ⊕ B (truyền nhớ).",
        )
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(6.0)
        self.play(FadeOut(hint), run_time=0.25)

        m.add("ex_gp")
        # Set inputs
        for i in range(4):
            sw_a[i].set(self, A_BITS[i], rt=0.15)
            sw_b[i].set(self, B_BITS[i], rt=0.15)
        sw_c0.set(self, 0, rt=0.2)
        self.wait(1.0)

        # Mọi A, B chạy SONG SONG
        pairs = []
        for i in range(4):
            pairs += [(wa[i][0], A_BITS[i]), (wb[i][0], B_BITS[i])]
        travel_many(self, pairs, rt=0.85)
        pairs2 = []
        for i in range(4):
            pairs2 += [
                (wa[i][1], A_BITS[i]), (wa[i][2], A_BITS[i]),
                (wb[i][1], B_BITS[i]), (wb[i][2], B_BITS[i]),
            ]
        travel_many(self, pairs2, rt=0.85)
        self.wait(0.4)
        flash_many(
            self,
            ands + xors,
            [GOLD if G_BITS[i] else DIM for i in range(4)]
            + [GOLD if P_BITS[i] else DIM for i in range(4)],
            rt=0.45,
        )
        travel_many(self, list(zip(wg, G_BITS)) + list(zip(wp, P_BITS)), rt=0.8)
        for i in range(4):
            lp_g[i].set(self, G_BITS[i], rt=0.15)
            lp_p[i].set(self, P_BITS[i], rt=0.15)
        msg = _cap(
            "G = (G3 G2 G1 G0) = (0 0 1 0),   P = (1 1 0 1).",
            "Mọi cột xong cùng lúc. Cột 1 sinh nhớ vì A1 = B1 = 1.",
        )
        self.play(FadeIn(msg), run_time=0.3)
        self.wait(24.0)
        self.play(FadeOut(msg), run_time=0.25)

        # Highlight G1
        ring = Circle(radius=0.38, color=GOLD, stroke_width=3.0).move_to(lp_g[1].body.get_center())
        self.play(Create(ring), run_time=0.35)
        note = _cap(
            "G1 = 1: không cần biết Cin, cột 1 chắc chắn nhớ ra.",
            "P1 = 0: cột này không truyền nhớ từ dưới lên.",
        )
        self.play(FadeIn(note), run_time=0.3)
        self.wait(16.0)
        self.play(FadeOut(note), FadeOut(ring), run_time=0.3)

        m.add("ex_carry")
        # Flash CLA box two beats (AND layer, OR layer), then all C lamps together
        pulse1 = para("Tầng AND trong khối tính nhớ…", size=22, color=DIM, y=-4.70)
        self.play(FadeIn(pulse1), run_time=0.25)
        self.play(
            cla.animate.set_stroke(GOLD, 4.0).set_fill(GOLD, 0.18),
            run_time=0.55,
        )
        self.wait(1.6)
        pulse2 = para("…rồi tầng OR. Mọi Ci ra cùng lúc.", size=22, color=DIM, y=-4.70)
        self.play(FadeOut(pulse1), FadeIn(pulse2), run_time=0.3)
        self.play(
            cla.animate.set_stroke(GOLD, 5.0).set_fill(GOLD, 0.30),
            run_time=0.55,
        )
        self.wait(0.8)
        # All carries together: C1..C4 and copy C4 to result row
        for i, val in enumerate([C1, C2, C3, C4]):
            lp_c[i].set(self, val, rt=0.12)
        lp_c4s.set(self, C4, rt=0.12)
        self.play(cla.animate.set_stroke(WHITE, 2.6).set_fill(CELL, 1), run_time=0.4)
        self.play(FadeOut(pulse2), run_time=0.2)
        msg = _cap(
            "C4 C3 C2 C1 C0  =  1 1 1 0 0.",
            "C4 = P3·P2·G1 = 1. Không chờ C1 rồi C2 rồi C3.",
        )
        self.play(FadeIn(msg), run_time=0.3)
        self.wait(44.0)
        self.play(FadeOut(msg), run_time=0.25)

        m.add("ex_sum")
        # S lamps in parallel (S3..S0 visually left to right)
        # S_BITS is LSB first: S0,S1,S2,S3
        s_msbf = [S_BITS[3], S_BITS[2], S_BITS[1], S_BITS[0]]
        for lp, val in zip(lp_s, s_msbf):
            lp.set(self, val, rt=0.15)
        msg = _cap(
            "S3 S2 S1 S0 = 0 0 0 1,  ghép C4 →  10001₂  =  17.",
            "Cùng kết quả với ripple-carry, nhưng nhớ không phải «chạy bộ».",
        )
        self.play(FadeIn(msg), run_time=0.3)
        self.wait(42.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem mọi cột tính G, P cùng lúc, rồi mọi nhớ sáng cùng lúc.", size=24, color=DIM, y=2.55)
        r1 = para(
            "G_i = A_i · B_i   — sinh nhớ.\n"
            "P_i = A_i ⊕ B_i  — truyền nhớ.",
            size=28, color=WHITE, y=1.15,
        )
        r2 = para("C(i+1) = G_i + P_i·C_i, mở ra chỉ còn G, P, C0.", size=28, color=GOLD, y=-0.35)
        r3 = para(
            "4 bit: khoảng 2 tầng cổng, không phải n · t_FA.\n"
            "Tổng quát, cây CLA cho độ trễ O(log n).",
            size=26, color=DIM, y=-1.85,
        )
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.2)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(4.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_carry_lookahead.txt")
