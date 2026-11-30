"""Reel 9:16 — Bit tổng half adder từ bảng chân trị và minterm SOP, bài 13-02."""
from circuit_lib import *
from common import *


def sop_sum(a, b):
    return ((1 - a) & b) | (a & (1 - b))


for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
    assert sop_sum(a, b) == (a ^ b)


class HalfAdderSumSOP(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bit tổng từ bảng chân trị", 36, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        hook = para(
            "Bit tổng S của half adder bằng 1 khi nào?\n"
            "Mình đọc bảng chân trị, viết minterm, rồi xem mạch SOP chạy.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Hai minterm của bit tổng", 34, GOLD))
        m.add("sim")

        sw_a = Switch("A").move_to([-3.45, 2.50, 0])
        sw_b = Switch("B").move_to([-3.45, 0.25, 0])

        nt_a = not_gate(h=0.70).move_to([-1.50, sw_a.body.get_y(), 0])
        nt_b = not_gate(h=0.70).move_to([-1.50, sw_b.body.get_y(), 0])
        tag_na = Text("A'", font=FONT, font_size=18, color=DIM).next_to(nt_a, UP, buff=0.06)
        tag_nb = Text("B'", font=FONT, font_size=18, color=DIM).next_to(nt_b, DOWN, buff=0.06)

        and1 = and_gate(h=1.0).move_to([0.70, sw_a.body.get_y(), 0])  # A' · B  (m1)
        and2 = and_gate(h=1.0).move_to([0.70, sw_b.body.get_y(), 0])  # A  · B' (m2)
        tag_m1 = Text("A'·B  (m1)", font=FONT, font_size=15, color=DIM).next_to(and1, DOWN, buff=0.05)
        tag_m2 = Text("A·B'  (m2)", font=FONT, font_size=15, color=DIM).next_to(and2, DOWN, buff=0.05)

        org = or_gate(h=1.15).move_to([2.50, 1.38, 0])
        lp_s = Lamp("S", name_side=RIGHT)
        lp_s.shift(np.array([3.42, 1.38, 0]) - lp_s.body.get_center())

        a_bus, b_bus = -2.90, -2.40
        mid = -0.40  # right of NOTs (x ≈ -1.50), not equal to a NOT x
        mid_or = 1.65

        # A splits: into NOT A, and down/across to AND2 (A · B')
        a_j = np.array([a_bus, sw_a.body.get_y(), 0])
        a_and2_j = np.array([a_bus, gate_in(and2, 0, 2)[1], 0])
        w_a_h = polyline(sw_a.port() + RIGHT * 0.05, a_j)
        w_a_not = polyline(a_j, gate_in(nt_a, 0, 1))
        w_a_dn = polyline(a_j, a_and2_j)
        w_a_and2 = elbow(a_and2_j, gate_in(and2, 0, 2), mid_x=mid)

        # B splits: into NOT B, and up/across to AND1 (A' · B)
        b_j = np.array([b_bus, sw_b.body.get_y(), 0])
        b_and1_j = np.array([b_bus, gate_in(and1, 1, 2)[1], 0])
        w_b_h = polyline(sw_b.port() + RIGHT * 0.05, b_j)
        w_b_not = polyline(b_j, gate_in(nt_b, 0, 1))
        w_b_up = polyline(b_j, b_and1_j)
        w_b_and1 = elbow(b_and1_j, gate_in(and1, 1, 2), mid_x=mid)

        w_ap = elbow(gate_out(nt_a), gate_in(and1, 0, 2), mid_x=mid)
        w_bp = elbow(gate_out(nt_b), gate_in(and2, 1, 2), mid_x=mid)

        w_m1 = elbow(gate_out(and1) + RIGHT * 0.02, gate_in(org, 0, 2), mid_x=mid_or)
        w_m2 = elbow(gate_out(and2) + RIGHT * 0.02, gate_in(org, 1, 2), mid_x=mid_or)
        w_s = polyline(gate_out(org) + RIGHT * 0.02, lp_s.port() - RIGHT * 0.04)

        dots = VGroup(junction(a_j), junction(a_and2_j), junction(b_j), junction(b_and1_j))

        self.play(FadeIn(sw_a), FadeIn(sw_b), run_time=0.45)
        self.wait(0.5)
        self.play(FadeIn(nt_a), FadeIn(nt_b), FadeIn(tag_na), FadeIn(tag_nb), run_time=0.45)
        self.play(
            Create(w_a_h), Create(w_a_not), Create(w_a_dn), Create(w_a_and2),
            Create(w_b_h), Create(w_b_not), Create(w_b_up), Create(w_b_and1),
            FadeIn(dots),
            run_time=0.8,
        )
        self.wait(0.6)
        self.play(FadeIn(and1), FadeIn(and2), FadeIn(tag_m1), FadeIn(tag_m2), run_time=0.5)
        self.play(Create(w_ap), Create(w_bp), run_time=0.55)
        self.play(FadeIn(org), FadeIn(lp_s), run_time=0.4)
        self.play(Create(w_m1), Create(w_m2), Create(w_s), run_time=0.55)
        self.wait(1.2)

        headers = ["A", "B", "S"]
        data = [
            ["0", "0", "0"],
            ["0", "1", "1"],
            ["1", "0", "1"],
            ["1", "1", "0"],
        ]
        tbl = truth_table(headers, data, col_w=0.80, row_h=0.40, font_size=22)
        tbl.move_to([0, -2.95, 0])
        self.play(FadeIn(tbl), run_time=0.4)
        live = LiveTable(tbl)
        hint = para("S = 1 ở đúng hai hàng 01 và 10. Mỗi hàng một minterm, OR lại thành S.",
                    size=20, color=DIM, y=-4.35)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(3.2)
        self.play(FadeOut(hint), run_time=0.25)

        all_paths = [
            w_a_h, w_a_not, w_a_dn, w_a_and2,
            w_b_h, w_b_not, w_b_up, w_b_and1,
            w_ap, w_bp, w_m1, w_m2, w_s,
        ]
        result = [None]

        def clear_result():
            if result[0] is not None:
                self.play(FadeOut(result[0]), run_time=0.25)
                result[0] = None

        def show_cap(l1, l2):
            clear_result()
            t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
            t2 = Text(l2, font=FONT, font_size=22, color=GOLD)
            if t1.width > 7.6:
                t1.scale_to_fit_width(7.6)
            if t2.width > 7.6:
                t2.scale_to_fit_width(7.6)
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, -4.70, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def simulate(a, b, lines, hold=20.0, key=None):
            s = sop_sum(a, b)
            na, nb = 1 - a, 1 - b
            m1, m2v = na & b, a & nb
            row = data.index([str(a), str(b), str(s)])
            live.select(self, row, rt=0.3)
            sw_a.set(self, a)
            sw_b.set(self, b)
            if key:
                m.add(key)
            self.wait(0.9)
            travel(self, w_a_h, a, rt=0.55)
            travel_many(self, [(w_a_not, a), (w_a_dn, a)], rt=0.6)
            travel(self, w_a_and2, a, rt=0.55)
            travel(self, w_b_h, b, rt=0.55)
            travel_many(self, [(w_b_not, b), (w_b_up, b)], rt=0.6)
            travel(self, w_b_and1, b, rt=0.55)
            flash_gate(self, nt_a, GOLD if na else DIM)
            flash_gate(self, nt_b, GOLD if nb else DIM)
            travel(self, w_ap, na, rt=0.7)
            travel(self, w_bp, nb, rt=0.7)
            flash_gate(self, and1, GOLD if m1 else DIM)
            travel(self, w_m1, m1, rt=0.7)
            flash_gate(self, and2, GOLD if m2v else DIM)
            travel(self, w_m2, m2v, rt=0.7)
            flash_gate(self, org, GOLD if s else DIM)
            travel(self, w_s, s, rt=0.65)
            lp_s.set(self, s)
            show_cap(*lines)
            self.wait(hold)
            clear_result()
            reset_paths(self, *all_paths, rt=0.3)
            if lp_s.value != 0:
                lp_s.set(self, 0, rt=0.2)

        simulate(
            0, 0,
            ("Hàng 00: A' = 1 nhưng B = 0; A = 0 nên A·B' cũng tắt.",
             "Cả hai minterm tắt. Đèn S tắt."),
            hold=20.0, key="ex_00",
        )
        simulate(
            0, 1,
            ("Hàng 01: A' và B cùng bằng 1 — đúng minterm m1.",
             "Cổng A'·B sáng, OR đưa ra S = 1."),
            hold=22.0, key="ex_01",
        )
        simulate(
            1, 0,
            ("Hàng 10: A và B' cùng bằng 1 — đúng minterm m2.",
             "Lần này cổng A·B' sáng. S vẫn bằng 1."),
            hold=22.0, key="ex_10",
        )
        simulate(
            1, 1,
            ("Hàng 11: hai bit giống nhau, không minterm nào khớp.",
             "Cả hai AND tắt, đèn S tắt — khác 01 và 10."),
            hold=22.0, key="ex_11",
        )

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem cả bốn hàng trên mạch SOP.", size=28, color=DIM, y=2.5)
        r1 = para("S = 1 đúng khi hai bit khác nhau,\nở hai hàng 01 và 10.", size=28, color=WHITE, y=1.15)
        r2 = para("Hai minterm:  S  =  A' B  +  A B'.", size=30, color=GOLD, y=-0.25)
        r3 = para("Đó chính là phép XOR:  S = A ⊕ B.\nCổng XOR chỉ là cách viết gọn mạch SOP này.",
                  size=26, color=DIM, y=-1.85)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(5.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_half_adder_sum_sop.txt")
