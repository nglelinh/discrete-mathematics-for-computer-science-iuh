"""Reel 9:16 — Bộ chọn kênh MUX 2-to-1, mô phỏng tín hiệu trên mạch, bài 13-07."""
from circuit_lib import *
from common import *


def mux2(i0, i1, s):
    return (i0 & (1 - s)) | (i1 & s)


for i0, i1, s, y in (
    (0, 0, 0, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 1, 0, 1),
    (0, 0, 1, 0), (0, 1, 1, 1), (1, 0, 1, 0), (1, 1, 1, 1),
):
    assert mux2(i0, i1, s) == y


class Mux(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ chọn kênh 2-to-1", 44, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        hook = para(
            "S chọn một trong hai ngõ I0, I1 đưa ra đèn Y.\n"
            "Giữ I0 = 0, I1 = 1, rồi bật tắt S — xem đường nào sáng.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Theo dõi đường tín hiệu", 36, GOLD))
        m.add("sim")

        sw_i0 = Switch("I0").move_to([-3.45, 2.55, 0])
        sw_i1 = Switch("I1").move_to([-3.45, 0.35, 0])
        sw_s = Switch("S").move_to([-3.45, -1.55, 0])

        nt = not_gate(h=0.72).move_to([-1.55, 1.55, 0])
        nt_tag = Text("S'", font=FONT, font_size=18, color=DIM).next_to(nt, UP, buff=0.08)

        and0 = and_gate(h=1.0).move_to([0.55, 2.55, 0])
        and1 = and_gate(h=1.0).move_to([0.55, 0.05, 0])
        and0_tag = Text("I0·S'", font=FONT, font_size=16, color=DIM).next_to(and0, DOWN, buff=0.06)
        and1_tag = Text("I1·S", font=FONT, font_size=16, color=DIM).next_to(and1, DOWN, buff=0.06)

        org = or_gate(h=1.15).move_to([2.45, 1.30, 0])
        lp_y = Lamp("Y", name_side=RIGHT)
        lp_y.shift(np.array([3.40, 1.30, 0]) - lp_y.body.get_center())

        # S-bus sits left of the NOT (do not reuse the NOT's x as mid_x).
        s_bus = -2.55
        mid_and = -0.45
        mid_or = 1.55

        s_split = np.array([s_bus, sw_s.body.get_y(), 0])
        s_not_j = np.array([s_bus, nt.get_center()[1], 0])
        s_and1_j = np.array([s_bus, gate_in(and1, 1, 2)[1], 0])

        w_s_h = polyline(sw_s.port() + RIGHT * 0.05, s_split)
        w_s_to_and1 = polyline(s_split, s_and1_j)
        w_s_to_not = polyline(s_and1_j, s_not_j)
        w_s_not = polyline(s_not_j, gate_in(nt, 0, 1))
        w_s_and1 = polyline(s_and1_j, gate_in(and1, 1, 2))

        w_i0 = elbow(sw_i0.port() + RIGHT * 0.05, gate_in(and0, 0, 2), mid_x=mid_and)
        w_i1 = elbow(sw_i1.port() + RIGHT * 0.05, gate_in(and1, 0, 2), mid_x=mid_and)
        w_sp = elbow(gate_out(nt), gate_in(and0, 1, 2), mid_x=mid_and)

        w_a0 = elbow(gate_out(and0) + RIGHT * 0.02, gate_in(org, 0, 2), mid_x=mid_or)
        w_a1 = elbow(gate_out(and1) + RIGHT * 0.02, gate_in(org, 1, 2), mid_x=mid_or)
        w_y = polyline(gate_out(org) + RIGHT * 0.02, lp_y.port() - RIGHT * 0.04)

        dots = VGroup(junction(s_split), junction(s_and1_j), junction(s_not_j))

        self.play(FadeIn(sw_i0), FadeIn(sw_i1), FadeIn(sw_s), run_time=0.5)
        self.wait(0.6)
        self.play(FadeIn(nt), FadeIn(nt_tag), run_time=0.4)
        self.play(Create(w_s_h), Create(w_s_to_and1), Create(w_s_to_not),
                  Create(w_s_not), Create(w_s_and1), FadeIn(dots), run_time=0.7)
        self.wait(0.8)
        self.play(FadeIn(and0), FadeIn(and0_tag), FadeIn(and1), FadeIn(and1_tag), run_time=0.5)
        self.play(Create(w_i0), Create(w_i1), Create(w_sp), run_time=0.7)
        self.wait(0.8)
        self.play(FadeIn(org), FadeIn(lp_y), run_time=0.45)
        self.play(Create(w_a0), Create(w_a1), Create(w_y), run_time=0.6)
        self.wait(1.5)

        headers = ["I0", "I1", "S", "Y"]
        data = [
            ["0", "1", "0", "0"],
            ["0", "1", "1", "1"],
            ["1", "0", "0", "1"],
            ["1", "0", "1", "0"],
        ]
        tbl = truth_table(headers, data, col_w=0.80, row_h=0.44, font_size=22)
        tbl.move_to([0, -3.05, 0])
        self.play(FadeIn(tbl), run_time=0.45)
        live = LiveTable(tbl)
        hint = para("AND trên: I0 và không S.  AND dưới: I1 và S.  OR cho ra Y.",
                    size=20, color=DIM, y=-4.35)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(3.0)
        self.play(FadeOut(hint), run_time=0.3)

        all_paths = [
            w_s_h, w_s_to_and1, w_s_to_not, w_s_not, w_s_and1,
            w_i0, w_i1, w_sp, w_a0, w_a1, w_y,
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
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to([0, -4.55, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def simulate(i0, i1, s, lines, hold=18.0, key=None):
            y = mux2(i0, i1, s)
            nsp = 1 - s
            a0 = i0 & nsp
            a1v = i1 & s
            row = data.index([str(i0), str(i1), str(s), str(y)])
            live.select(self, row, rt=0.3)
            sw_i0.set(self, i0)
            sw_i1.set(self, i1)
            sw_s.set(self, s)
            if key:
                m.add(key)
            self.wait(1.0)
            travel_many(self, [(w_i0, i0), (w_i1, i1)], rt=0.85)
            travel(self, w_s_h, s, rt=0.55)
            travel(self, w_s_to_and1, s, rt=0.55)
            travel_many(self, [(w_s_and1, s), (w_s_to_not, s)], rt=0.7)
            travel(self, w_s_not, s, rt=0.55)
            flash_gate(self, nt, GOLD if nsp else DIM)
            travel(self, w_sp, nsp, rt=0.75)
            flash_gate(self, and0, GOLD if a0 else DIM)
            travel(self, w_a0, a0, rt=0.75)
            flash_gate(self, and1, GOLD if a1v else DIM)
            travel(self, w_a1, a1v, rt=0.75)
            flash_gate(self, org, GOLD if y else DIM)
            travel(self, w_y, y, rt=0.7)
            lp_y.set(self, y)
            show_cap(*lines)
            self.wait(hold)
            clear_result()
            reset_paths(self, *all_paths, rt=0.3)
            if lp_y.value != 0:
                lp_y.set(self, 0, rt=0.2)

        simulate(
            0, 1, 0,
            ("S = 0 chọn I0. I0 = 0 nên đèn Y tắt.",
             "AND trên nhận I0 và S' = 1, nhưng I0 = 0."),
            hold=22.0, key="ex_s0",
        )
        simulate(
            0, 1, 1,
            ("S = 1 chọn I1. I1 = 1 nên đèn Y sáng.",
             "AND dưới nhận I1 và S, cả hai là 1."),
            hold=25.0, key="ex_s1",
        )
        simulate(
            1, 0, 0,
            ("S = 0 lại chọn I0. Lần này I0 = 1, đèn Y sáng.",
             "AND trên đủ 1, AND dưới tắt vì S = 0."),
            hold=22.0, key="ex_i0",
        )
        simulate(
            1, 0, 1,
            ("S = 1 chọn I1. I1 = 0, đèn Y tắt.",
             "Cùng mạch, chỉ đổi S là đổi ngõ được đưa ra Y."),
            hold=23.0, key="ex_i1",
        )

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem S chọn đường nào tới đèn Y.", size=28, color=DIM, y=2.4)
        r1 = para("S = 0  lấy I0.\nS = 1  lấy I1.", size=32, color=WHITE, y=1.05)
        r2 = para("Viết gọn:   Y  =  I0 · S'  +  I1 · S.", size=30, color=GOLD, y=-0.35)
        r3 = para("Đúng vai trò if–else ở phần cứng.\nTrong ALU, opcode chính là bit chọn của MUX.",
                  size=26, color=DIM, y=-2.0)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(5.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_mux.txt")
