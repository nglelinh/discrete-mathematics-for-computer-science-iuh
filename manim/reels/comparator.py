"""Reel 9:16 — Bộ so sánh 1-bit, mô phỏng tín hiệu trên mạch, bài 13-07."""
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
        hook = para(
            "Hai công tắc A, B. Ba đèn: EQ (bằng), GT (A lớn hơn), LT (A nhỏ hơn).\n"
            "Mình thử cả bốn cặp bit, xem đúng một đèn sáng.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Theo dõi ba ngõ so sánh", 36, GOLD))
        m.add("sim")

        sw_a = Switch("A").move_to([-3.50, 1.45, 0])
        sw_b = Switch("B").move_to([-3.50, -0.45, 0])

        xor = xor_gate(h=1.0).move_to([0.40, 2.85, 0])
        nt_eq = not_gate(h=0.68).move_to([2.15, 2.85, 0])
        lp_eq = Lamp("EQ", name_side=RIGHT)
        lp_eq.shift(np.array([3.40, 2.85, 0]) - lp_eq.body.get_center())

        nt_b = not_gate(h=0.62).move_to([-1.15, 0.65, 0])
        and_gt = and_gate(h=0.95).move_to([1.40, 0.65, 0])
        lp_gt = Lamp("GT", name_side=RIGHT)
        lp_gt.shift(np.array([3.40, 0.65, 0]) - lp_gt.body.get_center())
        lb = Text("B'", font=FONT, font_size=16, color=DIM).next_to(nt_b, UP, buff=0.05)
        gt_tag = Text("A·B'", font=FONT, font_size=15, color=DIM).next_to(and_gt, DOWN, buff=0.05)

        nt_a = not_gate(h=0.62).move_to([-1.15, -1.40, 0])
        and_lt = and_gate(h=0.95).move_to([1.40, -1.40, 0])
        lp_lt = Lamp("LT", name_side=RIGHT)
        lp_lt.shift(np.array([3.40, -1.40, 0]) - lp_lt.body.get_center())
        la = Text("A'", font=FONT, font_size=16, color=DIM).next_to(nt_a, DOWN, buff=0.05)
        lt_tag = Text("A'·B", font=FONT, font_size=15, color=DIM).next_to(and_lt, DOWN, buff=0.05)

        a_bus, b_bus = -2.85, -2.30
        mid = -0.15  # right of the two NOT-A/B (x = -1.15)

        a_j = np.array([a_bus, sw_a.body.get_y(), 0])
        b_j = np.array([b_bus, sw_b.body.get_y(), 0])
        a_xor_j = np.array([a_bus, gate_in(xor, 0, 2)[1], 0])
        b_xor_j = np.array([b_bus, gate_in(xor, 1, 2)[1], 0])
        a_gt_j = np.array([a_bus, gate_in(and_gt, 0, 2)[1], 0])
        a_na_j = np.array([a_bus, nt_a.get_center()[1], 0])
        b_nb_j = np.array([b_bus, nt_b.get_center()[1], 0])
        b_lt_j = np.array([b_bus, gate_in(and_lt, 1, 2)[1], 0])

        # A: right to bus, up to XOR, down to GT and NOT A
        w_a_h = polyline(sw_a.port() + RIGHT * 0.05, a_j)
        w_a_up = polyline(a_j, a_xor_j)
        w_a_xor = polyline(a_xor_j, gate_in(xor, 0, 2))
        w_a_dn = polyline(a_j, a_gt_j)
        w_a_gt = elbow(a_gt_j, gate_in(and_gt, 0, 2), mid_x=mid)
        w_a_to_na = polyline(a_gt_j, a_na_j)
        w_a_na = polyline(a_na_j, gate_in(nt_a, 0, 1))

        # B: right to bus, up to XOR, also to NOT B and down to LT
        w_b_h = polyline(sw_b.port() + RIGHT * 0.05, b_j)
        w_b_up = polyline(b_j, b_xor_j)
        w_b_xor = polyline(b_xor_j, gate_in(xor, 1, 2))
        w_b_to_nb = polyline(b_j, b_nb_j)  # may go up or down depending on y
        # B switch at -0.75, NOT B at 0.35 → w_b_to_nb goes UP from b_j, but w_b_up also goes up to XOR.
        # Better: from b_j go up past nb to xor, with a branch at nb.
        # Redefine:
        # w_b_h: port -> b_j (B at -0.75)
        # If nb is at 0.35 (above B) and xor in is at ~2.3, then:
        # w_b_to_nb: b_j -> b_nb_j (up)
        # w_b_nb: b_nb_j -> NOT B
        # w_b_to_xor: b_nb_j -> b_xor_j (continue up)
        # w_b_xor: b_xor_j -> XOR
        # w_b_dn: b_j -> b_lt_j (down to LT row)
        # w_b_lt: b_lt_j -> AND_LT in 1

        w_b_to_nb = polyline(b_j, b_nb_j)
        w_b_nb = polyline(b_nb_j, gate_in(nt_b, 0, 1))
        w_b_to_xor = polyline(b_nb_j, b_xor_j)
        w_b_dn = polyline(b_j, b_lt_j)
        w_b_lt = elbow(b_lt_j, gate_in(and_lt, 1, 2), mid_x=mid)

        w_xor_n = polyline(gate_out(xor) + RIGHT * 0.02, gate_in(nt_eq, 0, 1))
        w_eq = polyline(gate_out(nt_eq) + RIGHT * 0.02, lp_eq.port() - RIGHT * 0.04)
        w_nb_gt = elbow(gate_out(nt_b) + RIGHT * 0.02, gate_in(and_gt, 1, 2), mid_x=0.20)
        w_gt = polyline(gate_out(and_gt) + RIGHT * 0.02, lp_gt.port() - RIGHT * 0.04)
        w_na_lt = elbow(gate_out(nt_a) + RIGHT * 0.02, gate_in(and_lt, 0, 2), mid_x=0.20)
        w_lt = polyline(gate_out(and_lt) + RIGHT * 0.02, lp_lt.port() - RIGHT * 0.04)

        dots = VGroup(
            junction(a_j), junction(a_xor_j), junction(a_gt_j), junction(a_na_j),
            junction(b_j), junction(b_nb_j), junction(b_xor_j), junction(b_lt_j),
        )

        self.play(FadeIn(sw_a), FadeIn(sw_b), run_time=0.45)
        self.wait(0.5)
        self.play(FadeIn(xor), FadeIn(nt_eq), FadeIn(lp_eq), run_time=0.45)
        self.play(
            FadeIn(nt_b), FadeIn(and_gt), FadeIn(lp_gt), FadeIn(lb), FadeIn(gt_tag),
            FadeIn(nt_a), FadeIn(and_lt), FadeIn(lp_lt), FadeIn(la), FadeIn(lt_tag),
            run_time=0.6,
        )
        self.play(
            Create(w_a_h), Create(w_a_up), Create(w_a_xor), Create(w_a_dn),
            Create(w_a_gt), Create(w_a_to_na), Create(w_a_na),
            Create(w_b_h), Create(w_b_to_nb), Create(w_b_nb), Create(w_b_to_xor),
            Create(w_b_xor), Create(w_b_dn), Create(w_b_lt),
            Create(w_xor_n), Create(w_eq), Create(w_nb_gt), Create(w_gt),
            Create(w_na_lt), Create(w_lt),
            FadeIn(dots),
            run_time=1.0,
        )
        self.wait(1.2)

        headers = ["A", "B", "EQ", "GT", "LT"]
        data = [
            ["0", "0", "1", "0", "0"],
            ["0", "1", "0", "0", "1"],
            ["1", "0", "0", "1", "0"],
            ["1", "1", "1", "0", "0"],
        ]
        tbl = truth_table(headers, data, col_w=0.72, row_h=0.36, font_size=20)
        tbl.move_to([0, -3.50, 0])
        self.play(FadeIn(tbl), run_time=0.4)
        live = LiveTable(tbl)
        hint = para("XOR rồi đảo cho EQ.  GT = A · B'.  LT = A' · B.",
                    size=20, color=DIM, y=-4.60)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(2.8)
        self.play(FadeOut(hint), run_time=0.25)

        all_paths = [
            w_a_h, w_a_up, w_a_xor, w_a_dn, w_a_gt, w_a_to_na, w_a_na,
            w_b_h, w_b_to_nb, w_b_nb, w_b_to_xor, w_b_xor, w_b_dn, w_b_lt,
            w_xor_n, w_eq, w_nb_gt, w_gt, w_na_lt, w_lt,
        ]
        # remove unused w_b_up if I redefined — I still assigned w_b_up earlier then overwrote flow.
        # w_b_up is still created but not in the scene if I didn't Create it. Good, not in all_paths.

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
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, -4.90, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def simulate(a, b, lines, hold=16.0, key=None):
            eq, gt, lt = cmp1(a, b)
            axb = a ^ b
            nb, na = 1 - b, 1 - a
            row = data.index([str(a), str(b), str(eq), str(gt), str(lt)])
            live.select(self, row, rt=0.3)
            sw_a.set(self, a)
            sw_b.set(self, b)
            if key:
                m.add(key)
            self.wait(0.9)
            travel(self, w_a_h, a, rt=0.5)
            travel_many(self, [(w_a_up, a), (w_a_dn, a)], rt=0.55)
            travel_many(self, [(w_a_xor, a), (w_a_gt, a), (w_a_to_na, a)], rt=0.6)
            travel(self, w_a_na, a, rt=0.45)
            travel(self, w_b_h, b, rt=0.5)
            travel_many(self, [(w_b_to_nb, b), (w_b_dn, b)], rt=0.55)
            travel_many(self, [(w_b_nb, b), (w_b_to_xor, b), (w_b_lt, b)], rt=0.6)
            travel(self, w_b_xor, b, rt=0.45)
            # EQ path
            flash_gate(self, xor, GOLD if axb else DIM)
            travel(self, w_xor_n, axb, rt=0.6)
            flash_gate(self, nt_eq, GOLD if eq else DIM)
            travel(self, w_eq, eq, rt=0.55)
            lp_eq.set(self, eq)
            # GT path
            flash_gate(self, nt_b, GOLD if nb else DIM)
            travel(self, w_nb_gt, nb, rt=0.55)
            flash_gate(self, and_gt, GOLD if gt else DIM)
            travel(self, w_gt, gt, rt=0.55)
            lp_gt.set(self, gt)
            # LT path
            flash_gate(self, nt_a, GOLD if na else DIM)
            travel(self, w_na_lt, na, rt=0.55)
            flash_gate(self, and_lt, GOLD if lt else DIM)
            travel(self, w_lt, lt, rt=0.55)
            lp_lt.set(self, lt)
            show_cap(*lines)
            self.wait(hold)
            clear_result()
            reset_paths(self, *all_paths, rt=0.3)
            for lp in (lp_eq, lp_gt, lp_lt):
                if lp.value != 0:
                    lp.set(self, 0, rt=0.15)

        simulate(0, 0,
                 ("A = 0, B = 0: hai bit bằng nhau.",
                  "A ⊕ B = 0, đảo lại EQ sáng. GT và LT tắt."),
                 hold=20.0, key="ex_00")
        simulate(0, 1,
                 ("A = 0, B = 1: A nhỏ hơn B.",
                  "LT = A' · B = 1. EQ và GT tắt."),
                 hold=20.0, key="ex_01")
        simulate(1, 0,
                 ("A = 1, B = 0: A lớn hơn B.",
                  "GT = A · B' = 1. Một lớn hơn không."),
                 hold=20.0, key="ex_10")
        simulate(1, 1,
                 ("A = 1, B = 1: lại bằng nhau, EQ sáng.",
                  "Đúng một trong ba đèn sáng ở mọi trường hợp."),
                 hold=22.0, key="ex_11")

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem cả bốn cặp bit trên mạch.", size=28, color=DIM, y=2.5)
        r1 = para("EQ = (A ⊕ B)',   GT = A · B',   LT = A' · B.", size=28, color=GOLD, y=1.15)
        r2 = para("Đúng một trong ba ngõ bằng 1.\nMạch tổ hợp, không giữ trạng thái.", size=28, color=WHITE, y=-0.25)
        r3 = para("Số n bit: so từ bit cao nhất trở xuống.\nBit đầu tiên khác nhau quyết định lớn hơn hay nhỏ hơn.",
                  size=26, color=DIM, y=-1.95)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(5.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_comparator.txt")
