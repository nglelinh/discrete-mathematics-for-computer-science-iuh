"""Reel 9:16 — Bộ giải mã 2-to-4, mô phỏng tín hiệu trên mạch, bài 13-07."""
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
        hook = para(
            "Hai bit địa chỉ A1 A0 bật đúng một trong bốn đèn Y0–Y3.\n"
            "Mình lần lượt đặt 00, 01, 10, 11 và xem đèn nào sáng.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Theo dõi mã one-hot", 36, GOLD))
        m.add("sim")

        ys = [2.80, 1.30, -0.20, -1.70]
        sw_a1 = Switch("A1").move_to([-3.55, ys[0], 0])
        sw_a0 = Switch("A0").move_to([-3.55, ys[3], 0])

        n1 = not_gate(h=0.62).move_to([-1.55, 1.95, 0])
        n0 = not_gate(h=0.62).move_to([-1.55, -0.45, 0])
        ln1 = Text("A1'", font=FONT, font_size=16, color=DIM).next_to(n1, UP, buff=0.06)
        ln0 = Text("A0'", font=FONT, font_size=16, color=DIM).next_to(n0, DOWN, buff=0.06)

        gates = [and_gate(h=0.90).move_to([1.20, y, 0]) for y in ys]
        tags = [
            Text(lab, font=FONT, font_size=14, color=DIM).next_to(gates[i], DOWN, buff=0.04)
            for i, lab in enumerate(["A1'·A0'", "A1'·A0", "A1·A0'", "A1·A0"])
        ]
        lamps = []
        for i, y in enumerate(ys):
            lp = Lamp(f"Y{i}", name_side=RIGHT)
            lp.shift(np.array([3.35, y, 0]) - lp.body.get_center())
            lamps.append(lp)

        a1_bus, a0_bus = -2.85, -2.30
        mid = -0.35  # right of NOTs (NOT x = -1.55), not equal to a NOT x

        a1_j = np.array([a1_bus, sw_a1.body.get_y(), 0])
        n1_j = np.array([a1_bus, n1.get_center()[1], 0])
        y2_j = np.array([a1_bus, ys[2], 0])
        y3_a1 = np.array([a1_bus, ys[3], 0])

        w_a1_h = polyline(sw_a1.port() + RIGHT * 0.05, a1_j)
        w_a1_to_n1 = polyline(a1_j, n1_j)
        w_a1_n1 = polyline(n1_j, gate_in(n1, 0, 1))
        w_a1_to_y2 = polyline(n1_j, y2_j)
        w_a1_y2 = elbow(y2_j, gate_in(gates[2], 0, 2), mid_x=mid)
        w_a1_to_y3 = polyline(y2_j, y3_a1)
        w_a1_y3 = elbow(y3_a1, gate_in(gates[3], 0, 2), mid_x=mid)

        n1_out = gate_out(n1)
        n1_split = np.array([n1_out[0] + 0.28, n1.get_center()[1], 0])
        w_na1_h = polyline(n1_out, n1_split)
        w_na1_y0 = elbow(n1_split, gate_in(gates[0], 0, 2), mid_x=mid)
        w_na1_y1 = elbow(n1_split, gate_in(gates[1], 0, 2), mid_x=mid)

        a0_j = np.array([a0_bus, sw_a0.body.get_y(), 0])
        n0_j = np.array([a0_bus, n0.get_center()[1], 0])
        y1_j = np.array([a0_bus, ys[1], 0])
        y3_a0 = np.array([a0_bus, ys[3], 0])

        w_a0_h = polyline(sw_a0.port() + RIGHT * 0.05, a0_j)
        # A0 at Y3 row: branch to Y3 AND and up to N0 then Y1
        w_a0_y3 = elbow(a0_j, gate_in(gates[3], 1, 2), mid_x=mid)
        w_a0_to_n0 = polyline(a0_j, n0_j)
        w_a0_n0 = polyline(n0_j, gate_in(n0, 0, 1))
        w_a0_to_y1 = polyline(n0_j, y1_j)
        w_a0_y1 = elbow(y1_j, gate_in(gates[1], 1, 2), mid_x=mid)

        n0_out = gate_out(n0)
        n0_split = np.array([n0_out[0] + 0.28, n0.get_center()[1], 0])
        w_na0_h = polyline(n0_out, n0_split)
        w_na0_y0 = elbow(n0_split, gate_in(gates[0], 1, 2), mid_x=mid)
        w_na0_y2 = elbow(n0_split, gate_in(gates[2], 1, 2), mid_x=mid)

        wy = [
            polyline(gate_out(gates[i]) + RIGHT * 0.02, lamps[i].port() - RIGHT * 0.04)
            for i in range(4)
        ]

        dots = VGroup(
            junction(a1_j), junction(n1_j), junction(y2_j), junction(y3_a1),
            junction(n1_split),
            junction(a0_j), junction(n0_j), junction(y1_j),
            junction(n0_split),
        )

        self.play(FadeIn(sw_a1), FadeIn(sw_a0), run_time=0.45)
        self.wait(0.5)
        self.play(FadeIn(n1), FadeIn(n0), FadeIn(ln1), FadeIn(ln0), run_time=0.45)
        self.play(
            Create(w_a1_h), Create(w_a1_to_n1), Create(w_a1_n1),
            Create(w_a1_to_y2), Create(w_a1_y2), Create(w_a1_to_y3), Create(w_a1_y3),
            Create(w_a0_h), Create(w_a0_y3), Create(w_a0_to_n0), Create(w_a0_n0),
            Create(w_a0_to_y1), Create(w_a0_y1),
            FadeIn(dots),
            run_time=0.9,
        )
        self.wait(0.6)
        self.play(*[FadeIn(g) for g in gates], *[FadeIn(t) for t in tags], run_time=0.5)
        self.play(
            Create(w_na1_h), Create(w_na1_y0), Create(w_na1_y1),
            Create(w_na0_h), Create(w_na0_y0), Create(w_na0_y2),
            run_time=0.7,
        )
        self.play(*[FadeIn(lp) for lp in lamps], run_time=0.4)
        self.play(*[Create(w) for w in wy], run_time=0.5)
        self.wait(1.2)

        headers = ["A1", "A0", "Y0", "Y1", "Y2", "Y3"]
        data = [
            ["0", "0", "1", "0", "0", "0"],
            ["0", "1", "0", "1", "0", "0"],
            ["1", "0", "0", "0", "1", "0"],
            ["1", "1", "0", "0", "0", "1"],
        ]
        tbl = truth_table(headers, data, col_w=0.70, row_h=0.36, font_size=18)
        tbl.move_to([0, -3.55, 0])
        self.play(FadeIn(tbl), run_time=0.4)
        live = LiveTable(tbl)
        hint = para("Mỗi đèn Y là một minterm. Luôn chỉ một đèn sáng.",
                    size=20, color=DIM, y=-4.60)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(2.8)
        self.play(FadeOut(hint), run_time=0.25)

        all_paths = [
            w_a1_h, w_a1_to_n1, w_a1_n1, w_a1_to_y2, w_a1_y2, w_a1_to_y3, w_a1_y3,
            w_na1_h, w_na1_y0, w_na1_y1,
            w_a0_h, w_a0_y3, w_a0_to_n0, w_a0_n0, w_a0_to_y1, w_a0_y1,
            w_na0_h, w_na0_y0, w_na0_y2,
            *wy,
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
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, -4.95, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def simulate(a1, a0, lines, hold=16.0, key=None):
            outs = dec2(a1, a0)
            na1, na0 = 1 - a1, 1 - a0
            row = data.index([str(a1), str(a0), *[str(v) for v in outs]])
            live.select(self, row, rt=0.3)
            sw_a1.set(self, a1)
            sw_a0.set(self, a0)
            if key:
                m.add(key)
            self.wait(0.9)
            travel(self, w_a1_h, a1, rt=0.5)
            travel(self, w_a1_to_n1, a1, rt=0.5)
            travel_many(self, [(w_a1_n1, a1), (w_a1_to_y2, a1)], rt=0.6)
            travel_many(self, [(w_a1_y2, a1), (w_a1_to_y3, a1)], rt=0.55)
            travel(self, w_a1_y3, a1, rt=0.5)
            travel(self, w_a0_h, a0, rt=0.5)
            travel_many(self, [(w_a0_y3, a0), (w_a0_to_n0, a0)], rt=0.55)
            travel_many(self, [(w_a0_n0, a0), (w_a0_to_y1, a0)], rt=0.55)
            travel(self, w_a0_y1, a0, rt=0.5)
            flash_gate(self, n1, GOLD if na1 else DIM)
            flash_gate(self, n0, GOLD if na0 else DIM)
            travel(self, w_na1_h, na1, rt=0.45)
            travel_many(self, [(w_na1_y0, na1), (w_na1_y1, na1)], rt=0.65)
            travel(self, w_na0_h, na0, rt=0.45)
            travel_many(self, [(w_na0_y0, na0), (w_na0_y2, na0)], rt=0.65)
            # flash all four ANDs, winner first visually by flashing in parallel then lamps
            for i, g in enumerate(gates):
                flash_gate(self, g, GOLD if outs[i] else DIM, rt=0.28)
            travel_many(self, list(zip(wy, outs)), rt=0.7)
            for i, lp in enumerate(lamps):
                lp.set(self, outs[i], rt=0.2)
            show_cap(*lines)
            self.wait(hold)
            clear_result()
            reset_paths(self, *all_paths, rt=0.3)
            for lp in lamps:
                if lp.value != 0:
                    lp.set(self, 0, rt=0.15)

        simulate(0, 0,
                 ("A = 00₂: chỉ AND của Y0 nhận đủ hai tín hiệu đảo.",
                  "Đèn Y0 sáng, ba đèn kia tắt — mã one-hot."),
                 hold=20.0, key="ex_00")
        simulate(0, 1,
                 ("A = 01₂: A1' và A0 cùng bằng 1, chỉ Y1 đủ điều kiện.",
                  "Đèn nhảy sang Y1. Vẫn đúng một đèn sáng."),
                 hold=20.0, key="ex_01")
        simulate(1, 0,
                 ("A = 10₂: A1 và A0' cùng bằng 1, chỉ Y2 sáng.",
                  "Hai bit địa chỉ 2, đúng ngõ số 2 được chọn."),
                 hold=20.0, key="ex_10")
        simulate(1, 1,
                 ("A = 11₂: A1 và A0 đều 1, chỉ Y3 sáng.",
                  "Bốn trường hợp, bốn đèn, không bao giờ sáng hai đèn cùng lúc."),
                 hold=22.0, key="ex_11")

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem cả bốn tổ hợp trên mạch.", size=28, color=DIM, y=2.5)
        r1 = para("Hai bit vào, bốn ngõ ra one-hot.\nY_i = 1 đúng khi (A1 A0)₂ = i.", size=28, color=WHITE, y=1.15)
        r2 = para("Y0 = A1' A0',  Y1 = A1' A0,\nY2 = A1 A0',   Y3 = A1 A0.", size=28, color=GOLD, y=-0.35)
        r3 = para("Dùng để chọn thanh ghi, giải mã opcode,\nhoặc làm ROM nhỏ — mỗi minterm một dòng.",
                  size=26, color=DIM, y=-2.05)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(5.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_decoder.txt")
