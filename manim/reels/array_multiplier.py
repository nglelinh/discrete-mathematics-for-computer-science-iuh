"""Reel 9:16 — Mạch nhân mảng 2×2, mô phỏng tích riêng phần rồi cộng, bài 13-07."""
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
bits, _, _ = mul2x2(1, 0, 1, 1)
assert bits == (1, 1, 0, 0)


def ha_box(label, pos, w=2.35, h=0.95):
    r = RoundedRectangle(
        width=w, height=h, corner_radius=0.10,
        color=WHITE, stroke_width=2.6, fill_color=CELL, fill_opacity=1,
    )
    t = Text(label, font=FONT, font_size=20, color=GOLD).move_to(r)
    g = VGroup(r, t).move_to(pos)
    g.body = r
    return g


def _cap(l1, l2, y=-4.70):
    t1 = Text(l1, font=FONT, font_size=23, color=GOLD)
    t2 = Text(l2, font=FONT, font_size=20, color=GOLD)
    if t1.width > 7.6:
        t1.scale_to_fit_width(7.6)
    if t2.width > 7.6:
        t2.scale_to_fit_width(7.6)
    return VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, y, 0])


class ArrayMultiplier(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Mạch nhân mảng 2×2", 42, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Array multiplier  ·  bốn cổng AND, rồi hai half adder", size=24, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.4)
        hook = para(
            "Giống nhân đặt tính: từng tích bit do một AND,\n"
            "rồi cộng các cột. Mình thử 11₂ × 11₂.",
            size=24, color=DIM, y=5.38,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.0)
        self.play(FadeOut(sub), FadeOut(hook), run_time=0.3)

        c = swap_cap(self, c, cap("Theo dõi tích riêng phần rồi cộng", 30, GOLD))
        m.add("sim")

        gh = 0.85
        sw_a1 = Switch("A1", font_size=18, box=0.50).move_to([-3.45, 2.45, 0])
        sw_a0 = Switch("A0", font_size=18, box=0.50).move_to([-3.45, 0.85, 0])
        sw_b1 = Switch("B1", font_size=18, box=0.50).move_to([-0.55, 4.05, 0])
        sw_b0 = Switch("B0", font_size=18, box=0.50).move_to([1.65, 4.05, 0])

        and11 = and_gate(h=gh).move_to([-0.55, 2.45, 0])
        and01 = and_gate(h=gh).move_to([1.65, 2.45, 0])
        and10 = and_gate(h=gh).move_to([-0.55, 0.85, 0])
        and00 = and_gate(h=gh).move_to([1.65, 0.85, 0])
        t11 = Text("A1·B1", font=FONT, font_size=14, color=DIM).next_to(and11, DOWN, buff=0.05)
        t01 = Text("A0·B1", font=FONT, font_size=14, color=DIM).next_to(and01, DOWN, buff=0.05)
        t10 = Text("A1·B0", font=FONT, font_size=14, color=DIM).next_to(and10, DOWN, buff=0.05)
        t00 = Text("A0·B0", font=FONT, font_size=14, color=DIM).next_to(and00, DOWN, buff=0.05)

        ha1 = ha_box("HA  (p1, c1)", [0.55, -0.85, 0])
        ha2 = ha_box("HA  (p2, p3)", [0.55, -2.30, 0])

        lp_p0 = Lamp("p0", name_side=RIGHT, font_size=18, r=0.26)
        lp_p0.shift(np.array([3.30, 0.85, 0.0]) - lp_p0.body.get_center())
        lp_p1 = Lamp("p1", name_side=RIGHT, font_size=18, r=0.26)
        lp_p1.shift(np.array([3.30, -0.85, 0.0]) - lp_p1.body.get_center())
        lp_p2 = Lamp("p2", name_side=LEFT, font_size=18, r=0.26)
        lp_p2.shift(np.array([-1.55, -2.30, 0.0]) - lp_p2.body.get_center())
        lp_p3 = Lamp("p3", name_side=RIGHT, font_size=18, r=0.26)
        lp_p3.shift(np.array([3.30, -2.30, 0.0]) - lp_p3.body.get_center())

        # Wires: A buses, B buses
        # A1 to AND11 and AND10
        a1_split = np.array([-2.15, sw_a1.body.get_y(), 0.0])
        wa1 = polyline(sw_a1.port() + RIGHT * 0.04, a1_split)
        wa1_11 = polyline(a1_split, gate_in(and11, 0, 2))
        wa1_10 = elbow(a1_split, gate_in(and10, 0, 2), mid_x=-2.15)
        a0_split = np.array([-2.15, sw_a0.body.get_y(), 0.0])
        wa0 = polyline(sw_a0.port() + RIGHT * 0.04, a0_split)
        wa0_01 = elbow(a0_split, gate_in(and01, 0, 2), mid_x=-2.15)
        wa0_00 = polyline(a0_split, np.array([-2.15, gate_in(and00, 0, 2)[1], 0.0]), gate_in(and00, 0, 2))

        b1_split = np.array([sw_b1.body.get_x(), 3.25, 0.0])
        wb1 = polyline(sw_b1.body.get_bottom() + DOWN * 0.04, b1_split)
        wb1_11 = polyline(b1_split, gate_in(and11, 1, 2))
        wb1_01 = elbow(b1_split, gate_in(and01, 1, 2), mid_x=b1_split[0])
        # B1 to AND01: go right at y=3.25 then down. mid_x of elbow from b1_split to and01 in1
        # elbow uses mid_x vertical. From (b1x, 3.25) to and01 in which is left of and01 at y=2.45-0.2
        # Actually AND01 is to the right of B1. elbow mid_x=b1x would go down first then... 
        # Better polyline: b1_split → (and01_x, 3.25) → and01 in1 (from above? in is left)
        wb1_01 = polyline(
            b1_split,
            np.array([and01.get_x(), 3.25, 0.0]),
            np.array([and01.get_x(), gate_in(and01, 1, 2)[1], 0.0]),
            gate_in(and01, 1, 2),
        )

        b0_split = np.array([sw_b0.body.get_x(), 3.25, 0.0])
        wb0 = polyline(sw_b0.body.get_bottom() + DOWN * 0.04, b0_split)
        wb0_01 = polyline(b0_split, np.array([sw_b0.body.get_x(), gate_in(and01, 1, 2)[1], 0.0]), gate_in(and01, 1, 2))
        # B0 should go to AND01? No: B0 goes to AND00 and AND10 (row b0)
        wb0_00 = polyline(b0_split, gate_in(and00, 1, 2))  # down into AND00 top-ish, in is left
        # and00 in1 is left side. B0 is above and00 (same x). Vertical down to a point then left? 
        # gate_in is left of gate. From above (1.65, 3.25) down to (1.65, in_y) is through the gate body.
        # Route: down to y=1.55 (between rows), then left? AND00 is at 0.85. 
        # Better: B0 down the right of AND01/AND00, into left inputs via a side bus.
        # Simpler: B0 down to y just above AND00, then to left input:
        wb0_00 = polyline(
            b0_split,
            np.array([and00.get_right()[0] + 0.25, 3.25, 0.0]),
            np.array([and00.get_right()[0] + 0.25, gate_in(and00, 1, 2)[1], 0.0]),
            gate_in(and00, 1, 2),
        )
        wb0_10 = polyline(
            b0_split,
            np.array([and00.get_right()[0] + 0.25, 3.25, 0.0]),
            np.array([and00.get_right()[0] + 0.25, 1.55, 0.0]),
            np.array([-1.40, 1.55, 0.0]),
            np.array([-1.40, gate_in(and10, 1, 2)[1], 0.0]),
            gate_in(and10, 1, 2),
        )
        # That's a long messy B0-to-AND10. Alternative: B0 also has a left bus.
        # I'll use a B0 horizontal bus at y=1.55 between the two AND rows... AND01 is at 2.45, AND00 at 0.85, mid 1.65 - tags are there.
        # Let me use y=1.70 for a B0 row-bus from the right column going left to AND10.

        # AND outputs
        wp00 = polyline(gate_out(and00) + RIGHT * 0.02, lp_p0.port() - RIGHT * 0.04)
        # AND10 and AND01 to HA1
        w10_ha = polyline(
            gate_out(and10) + RIGHT * 0.02,
            np.array([gate_out(and10)[0] + 0.15, gate_out(and10)[1], 0.0]),
            np.array([gate_out(and10)[0] + 0.15, ha1.get_top()[1], 0.0]),
            ha1.get_top() + UP * 0.0 + LEFT * 0.35,
        )
        w01_ha = polyline(
            gate_out(and01) + RIGHT * 0.02,
            np.array([2.55, gate_out(and01)[1], 0.0]),
            np.array([2.55, ha1.get_y(), 0.0]),
            ha1.get_right() + RIGHT * 0.0,
        )
        # wait HA1 right is toward p1. Input should be top/left.
        # Redo: both into HA1 top
        w01_ha = polyline(
            gate_out(and01) + RIGHT * 0.02,
            np.array([2.55, gate_out(and01)[1], 0.0]),
            np.array([2.55, 0.15, 0.0]),
            np.array([0.85, 0.15, 0.0]),
            ha1.get_top() + RIGHT * 0.25,
        )
        wp1 = polyline(ha1.get_right() + RIGHT * 0.02, lp_p1.port() - RIGHT * 0.04)
        wc1 = polyline(ha1.get_bottom() + DOWN * 0.02, ha2.get_top() + UP * 0.02)
        w11_ha = polyline(
            gate_out(and11) + RIGHT * 0.02,
            np.array([gate_out(and11)[0] + 0.20, gate_out(and11)[1], 0.0]),
            np.array([gate_out(and11)[0] + 0.20, -1.55, 0.0]),
            np.array([-0.85, -1.55, 0.0]),
            np.array([-0.85, ha2.get_y(), 0.0]),
            ha2.get_left(),
        )
        wp2 = polyline(ha2.get_left() + LEFT * 0.02, lp_p2.port() + LEFT * 0.0)
        # p2 lamp is to the left, port is left of lamp body... Lamp.port() is left edge. 
        # Wire should go to the right of p2 lamp if HA is to the right of p2.
        # lp_p2 name_side=LEFT, body at -1.55, port=left. HA2 at 0.55. 
        # Connect HA2 left to lamp RIGHT (body right).
        wp2 = polyline(ha2.get_left() + LEFT * 0.02, lp_p2.body.get_right() + RIGHT * 0.02)
        wp3 = polyline(ha2.get_right() + RIGHT * 0.02, lp_p3.port() - RIGHT * 0.04)

        dots = VGroup(junction(a1_split), junction(a0_split), junction(b1_split), junction(b0_split))

        # Build
        self.play(FadeIn(sw_a1), FadeIn(sw_a0), FadeIn(sw_b1), FadeIn(sw_b0), run_time=0.45)
        self.play(
            FadeIn(and11), FadeIn(and01), FadeIn(and10), FadeIn(and00),
            FadeIn(t11), FadeIn(t01), FadeIn(t10), FadeIn(t00),
            run_time=0.55,
        )
        self.play(
            Create(wa1), Create(wa1_11), Create(wa1_10),
            Create(wa0), Create(wa0_01), Create(wa0_00),
            Create(wb1), Create(wb1_11), Create(wb1_01),
            Create(wb0), Create(wb0_00), Create(wb0_10),
            FadeIn(dots),
            run_time=0.9,
        )
        self.play(Create(wp00), FadeIn(lp_p0), run_time=0.4)
        self.wait(1.0)
        self.play(FadeIn(ha1), Create(w10_ha), Create(w01_ha), Create(wp1), FadeIn(lp_p1), run_time=0.6)
        self.wait(0.8)
        self.play(
            FadeIn(ha2), Create(wc1), Create(w11_ha), Create(wp2), Create(wp3),
            FadeIn(lp_p2), FadeIn(lp_p3),
            run_time=0.7,
        )
        hint = _cap("Hàng B0 ở dưới, hàng B1 ở trên (dịch một cột khi cộng).", "AND làm tích riêng phần. Hai HA cộng theo cột.")
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(5.5)
        self.play(FadeOut(hint), run_time=0.25)

        all_in = [wa1, wa1_11, wa1_10, wa0, wa0_01, wa0_00, wb1, wb1_11, wb1_01, wb0, wb0_00, wb0_10]
        all_out = [wp00, w10_ha, w01_ha, wp1, wc1, w11_ha, wp2, wp3]
        all_paths = all_in + all_out
        lamps = [lp_p0, lp_p1, lp_p2, lp_p3]
        result = [None]

        def clear_msg():
            if result[0] is not None:
                self.play(FadeOut(result[0]), run_time=0.25)
                result[0] = None

        def reset_all():
            reset_paths(self, *all_paths, rt=0.28)
            for lp in lamps:
                if lp.value != 0:
                    lp.set(self, 0, rt=0.15)

        def simulate(a0, a1, b0, b1, lines, hold=10.0, key=None):
            (p0, p1, p2, p3), (pp00, pp10, pp01, pp11), c1v = mul2x2(a0, a1, b0, b1)
            if key:
                m.add(key)
            sw_a0.set(self, a0, rt=0.18)
            sw_a1.set(self, a1, rt=0.18)
            sw_b0.set(self, b0, rt=0.18)
            sw_b1.set(self, b1, rt=0.18)
            self.wait(0.8)
            # A and B travel in parallel to all ANDs
            travel_many(self, [(wa1, a1), (wa0, a0), (wb1, b1), (wb0, b0)], rt=0.8)
            travel_many(
                self,
                [
                    (wa1_11, a1), (wa1_10, a1),
                    (wa0_01, a0), (wa0_00, a0),
                    (wb1_11, b1), (wb1_01, b1),
                    (wb0_00, b0), (wb0_10, b0),
                ],
                rt=0.85,
            )
            flash_gate(self, and00, GOLD if pp00 else DIM)
            flash_gate(self, and10, GOLD if pp10 else DIM)
            flash_gate(self, and01, GOLD if pp01 else DIM)
            flash_gate(self, and11, GOLD if pp11 else DIM)
            travel(self, wp00, pp00, rt=0.7)
            lp_p0.set(self, p0, rt=0.2)
            msg = _cap(*lines[0])
            self.play(FadeIn(msg), run_time=0.25)
            result[0] = msg
            self.wait(hold)
            clear_msg()
            # HA1
            travel_many(self, [(w10_ha, pp10), (w01_ha, pp01)], rt=0.85)
            flash_gate(self, ha1, GOLD if (p1 or c1v) else DIM)
            travel(self, wp1, p1, rt=0.7)
            lp_p1.set(self, p1, rt=0.2)
            travel(self, wc1, c1v, rt=1.0)
            msg = _cap(*lines[1])
            self.play(FadeIn(msg), run_time=0.25)
            result[0] = msg
            self.wait(hold)
            clear_msg()
            # HA2
            travel(self, w11_ha, pp11, rt=0.9)
            flash_gate(self, ha2, GOLD if (p2 or p3) else DIM)
            travel(self, wp2, p2, rt=0.7)
            lp_p2.set(self, p2, rt=0.2)
            travel(self, wp3, p3, rt=0.7)
            lp_p3.set(self, p3, rt=0.2)
            msg = _cap(*lines[2])
            self.play(FadeIn(msg), run_time=0.25)
            result[0] = msg
            self.wait(hold + 10.0)

        lines11 = [
            ("A0·B0 = 1  →  đèn p0 sáng.", "Ba tích còn lại cũng là 1, sắp cộng theo cột."),
            ("Cột kế (trọng số 2):  1 + 1  →  p1 = 0, nhớ c1 = 1.", "Giống 1 + 1 ở half adder."),
            ("HA thứ hai:  1 + c1=1  →  p2 = 0, p3 = 1.", "11₂ × 11₂ = 1001₂  =  9.  Đúng 3 × 3."),
        ]
        simulate(1, 1, 1, 1, lines11, hold=18.0, key="ex_11")

        clear_msg()
        reset_all()
        lines01 = [
            ("A = 01₂, B = 11₂.  A1 = 0 nên A1·B0 và A1·B1 tắt.", "Chỉ A0·B0 và A0·B1 sáng. p0 = 1."),
            ("Cột kế (trọng số 2):  0 + 1  →  p1 = 1, nhớ c1 = 0.", "Không nhớ lên cột sau."),
            ("A1·B1 = 0, c1 = 0  →  p2 = 0, p3 = 0.", "01₂ × 11₂ = 0011₂  =  3.  Đúng 1 × 3."),
        ]
        simulate(1, 0, 1, 1, lines01, hold=14.0, key="ex_01")

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem AND tạo tích riêng phần, rồi HA cộng theo cột.", size=24, color=DIM, y=2.55)
        r1 = para(
            "Mỗi cặp bit A_i, B_j qua một cổng AND.\n"
            "Các bit cùng trọng số 2^k được cộng giống nhân đặt tính.",
            size=26, color=WHITE, y=1.15,
        )
        r2 = para("2×2: bốn AND và hai half adder.  11₂ × 11₂ = 1001₂ = 9.", size=28, color=GOLD, y=-0.35)
        r3 = para("Tổng quát: n² cổng AND, kết quả rộng 2n bit.", size=26, color=DIM, y=-1.75)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.2)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(4.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_array_multiplier.txt")
