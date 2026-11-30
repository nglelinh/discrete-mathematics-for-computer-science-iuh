"""Reel 9:16 — Hàm đa số và bit nhớ full adder, bài 13-06."""
from circuit_lib import *
from common import *


def majority(x, y, z):
    return (x & y) | (x & z) | (y & z)


for x, y, z in ((a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)):
    assert majority(x, y, z) == (1 if x + y + z >= 2 else 0)


class MajorityAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Hàm đa số: bỏ phiếu ba người", 34, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        hook = para(
            "Ba công tắc X, Y, Z — như ba phiếu.\n"
            "Đèn sáng khi có ít nhất hai phiếu bằng 1.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Theo dõi phiếu trên mạch", 36, GOLD))
        m.add("sim")

        sw_x = Switch("X").move_to([-3.50, 2.55, 0])
        sw_y = Switch("Y").move_to([-3.50, 0.55, 0])
        sw_z = Switch("Z").move_to([-3.50, -1.45, 0])

        and_xy = and_gate(h=0.92).move_to([0.55, 2.55, 0])
        and_xz = and_gate(h=0.92).move_to([0.55, 0.55, 0])
        and_yz = and_gate(h=0.92).move_to([0.55, -1.45, 0])
        tag_xy = Text("X·Y", font=FONT, font_size=15, color=DIM).next_to(and_xy, DOWN, buff=0.04)
        tag_xz = Text("X·Z", font=FONT, font_size=15, color=DIM).next_to(and_xz, DOWN, buff=0.04)
        tag_yz = Text("Y·Z", font=FONT, font_size=15, color=DIM).next_to(and_yz, DOWN, buff=0.04)

        or1 = or_gate(h=1.05).move_to([2.25, 1.55, 0])   # XY + XZ
        or2 = or_gate(h=1.05).move_to([2.45, -0.35, 0])  # (XY+XZ) + YZ
        lp = Lamp("M", name_side=DOWN)
        lp.shift(np.array([3.25, -0.35, 0]) - lp.body.get_center())

        x_bus, y_bus, z_bus = -2.90, -2.45, -2.00
        mid = -0.40
        mid_or = 1.45

        x_j = np.array([x_bus, sw_x.body.get_y(), 0])
        x_xz_j = np.array([x_bus, gate_in(and_xz, 0, 2)[1], 0])
        w_x_h = polyline(sw_x.port() + RIGHT * 0.05, x_j)
        w_x_xy = elbow(x_j, gate_in(and_xy, 0, 2), mid_x=mid)
        w_x_dn = polyline(x_j, x_xz_j)
        w_x_xz = elbow(x_xz_j, gate_in(and_xz, 0, 2), mid_x=mid)

        y_j = np.array([y_bus, sw_y.body.get_y(), 0])
        y_xy_j = np.array([y_bus, gate_in(and_xy, 1, 2)[1], 0])
        y_yz_j = np.array([y_bus, gate_in(and_yz, 0, 2)[1], 0])
        w_y_h = polyline(sw_y.port() + RIGHT * 0.05, y_j)
        w_y_up = polyline(y_j, y_xy_j)
        w_y_xy = elbow(y_xy_j, gate_in(and_xy, 1, 2), mid_x=mid)
        w_y_dn = polyline(y_j, y_yz_j)
        w_y_yz = elbow(y_yz_j, gate_in(and_yz, 0, 2), mid_x=mid)

        z_j = np.array([z_bus, sw_z.body.get_y(), 0])
        z_xz_j = np.array([z_bus, gate_in(and_xz, 1, 2)[1], 0])
        z_yz_j = np.array([z_bus, gate_in(and_yz, 1, 2)[1], 0])
        w_z_h = polyline(sw_z.port() + RIGHT * 0.05, z_j)
        w_z_up = polyline(z_j, z_xz_j)
        w_z_xz = elbow(z_xz_j, gate_in(and_xz, 1, 2), mid_x=mid)
        w_z_yz = elbow(z_yz_j, gate_in(and_yz, 1, 2), mid_x=mid)
        # z_yz_j is at YZ AND in1, which is at y ≈ -1.45-0.23; z_j is at -1.45.
        # elbow from z_j or from a junction at same row is enough; add a short stub if needed.
        # Actually Z to YZ is almost same row — use elbow from z_j? z_yz should come from z_j
        # I defined z_yz_j but w_z_yz starts at z_yz_j without connecting z_j to z_yz_j
        # if they're nearly the same y, connect z_j to z_yz_j or start w_z_yz from z_j.
        # I'll add w_z_to_yz = polyline(z_j, z_yz_j) if different y.

        w_xy = elbow(gate_out(and_xy) + RIGHT * 0.02, gate_in(or1, 0, 2), mid_x=mid_or)
        w_xz = elbow(gate_out(and_xz) + RIGHT * 0.02, gate_in(or1, 1, 2), mid_x=mid_or)
        or1_out = gate_out(or1) + RIGHT * 0.02
        or2_in0 = gate_in(or2, 0, 2)
        hook_x = or1_out[0] + 0.16
        w_or1 = polyline(or1_out, [hook_x, or1_out[1], 0], [hook_x, or2_in0[1], 0], or2_in0)

        w_yz = elbow(gate_out(and_yz) + RIGHT * 0.02, gate_in(or2, 1, 2), mid_x=mid_or)
        w_out = polyline(gate_out(or2) + RIGHT * 0.02, lp.port() - RIGHT * 0.04)

        dots = VGroup(
            junction(x_j), junction(x_xz_j),
            junction(y_j), junction(y_xy_j), junction(y_yz_j),
            junction(z_j), junction(z_xz_j),
        )
        if abs(z_j[1] - z_yz_j[1]) > 0.04:
            w_z_to_yz = polyline(z_j, z_yz_j)
            dots.add(junction(z_yz_j))
        else:
            w_z_to_yz = None
            w_z_yz = elbow(z_j, gate_in(and_yz, 1, 2), mid_x=mid)

        self.play(FadeIn(sw_x), FadeIn(sw_y), FadeIn(sw_z), run_time=0.5)
        self.wait(0.5)
        self.play(
            FadeIn(and_xy), FadeIn(and_xz), FadeIn(and_yz),
            FadeIn(tag_xy), FadeIn(tag_xz), FadeIn(tag_yz),
            run_time=0.55,
        )
        z_wires = [w_z_h, w_z_up, w_z_xz, w_z_yz]
        if w_z_to_yz is not None:
            z_wires.insert(1, w_z_to_yz)
        self.play(
            Create(w_x_h), Create(w_x_xy), Create(w_x_dn), Create(w_x_xz),
            Create(w_y_h), Create(w_y_up), Create(w_y_xy), Create(w_y_dn), Create(w_y_yz),
            *[Create(w) for w in z_wires],
            FadeIn(dots),
            run_time=1.0,
        )
        self.play(FadeIn(or1), FadeIn(or2), FadeIn(lp), run_time=0.45)
        self.play(Create(w_xy), Create(w_xz), Create(w_or1), Create(w_yz), Create(w_out), run_time=0.7)
        self.wait(1.2)

        headers = ["X", "Y", "Z", "M"]
        data = [
            ["0", "0", "0", "0"],
            ["1", "0", "0", "0"],
            ["1", "1", "0", "1"],
            ["1", "0", "1", "1"],
            ["1", "1", "1", "1"],
        ]
        tbl = truth_table(headers, data, col_w=0.70, row_h=0.36, font_size=20)
        tbl.move_to([0, -3.35, 0])
        self.play(FadeIn(tbl), run_time=0.4)
        live = LiveTable(tbl)
        hint = para("Ba cổng AND: từng cặp phiếu. Hai cổng OR gom lại. Đèn sáng khi ≥ 2 phiếu.",
                    size=18, color=DIM, y=-4.55)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(3.0)
        self.play(FadeOut(hint), run_time=0.25)

        all_paths = [
            w_x_h, w_x_xy, w_x_dn, w_x_xz,
            w_y_h, w_y_up, w_y_xy, w_y_dn, w_y_yz,
            *z_wires,
            w_xy, w_xz, w_or1, w_yz, w_out,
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
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, -4.85, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def simulate(x, y, z, lines, hold=16.0, key=None, reset=True):
            mv = majority(x, y, z)
            xy, xz, yz = x & y, x & z, y & z
            or1v = xy | xz
            row = data.index([str(x), str(y), str(z), str(mv)])
            live.select(self, row, rt=0.3)
            sw_x.set(self, x)
            sw_y.set(self, y)
            sw_z.set(self, z)
            if key:
                m.add(key)
            self.wait(0.8)
            travel(self, w_x_h, x, rt=0.45)
            travel_many(self, [(w_x_xy, x), (w_x_dn, x)], rt=0.55)
            travel(self, w_x_xz, x, rt=0.5)
            travel(self, w_y_h, y, rt=0.45)
            travel_many(self, [(w_y_up, y), (w_y_dn, y)], rt=0.55)
            travel_many(self, [(w_y_xy, y), (w_y_yz, y)], rt=0.55)
            travel(self, w_z_h, z, rt=0.45)
            z_pairs = [(w_z_up, z), (w_z_xz, z)]
            if w_z_to_yz is not None:
                travel_many(self, [(w_z_up, z), (w_z_to_yz, z)], rt=0.5)
                travel_many(self, [(w_z_xz, z), (w_z_yz, z)], rt=0.55)
            else:
                travel(self, w_z_up, z, rt=0.45)
                travel_many(self, [(w_z_xz, z), (w_z_yz, z)], rt=0.55)
            flash_gate(self, and_xy, GOLD if xy else DIM, rt=0.28)
            flash_gate(self, and_xz, GOLD if xz else DIM, rt=0.28)
            flash_gate(self, and_yz, GOLD if yz else DIM, rt=0.28)
            travel_many(self, [(w_xy, xy), (w_xz, xz), (w_yz, yz)], rt=0.7)
            flash_gate(self, or1, GOLD if or1v else DIM)
            travel(self, w_or1, or1v, rt=0.65)
            flash_gate(self, or2, GOLD if mv else DIM)
            travel(self, w_out, mv, rt=0.55)
            lp.set(self, mv)
            show_cap(*lines)
            self.wait(hold)
            if reset:
                clear_result()
                reset_paths(self, *all_paths, rt=0.3)
                if lp.value != 0:
                    lp.set(self, 0, rt=0.2)

        simulate(0, 0, 0,
                 ("Không ai phiếu 1. Cả ba AND tắt.",
                  "Đèn đa số tắt."),
                 hold=8.0, key="ex_000")
        simulate(1, 0, 0,
                 ("Chỉ X phiếu 1. Một phiếu chưa đủ.",
                  "Không cặp nào cùng 1, đèn vẫn tắt."),
                 hold=8.0, key="ex_100")
        simulate(1, 1, 0,
                 ("X và Y cùng 1: cặp X·Y sáng.",
                  "Đủ hai phiếu, đèn đa số sáng."),
                 hold=12.0, key="ex_110")
        simulate(1, 0, 1,
                 ("X và Z cùng 1: lần này cặp X·Z sáng.",
                  "Vẫn đủ hai phiếu, đèn sáng."),
                 hold=10.0, key="ex_101")
        simulate(1, 1, 1,
                 ("Cả ba phiếu 1: cả ba cặp đều sáng.",
                  "Đèn vẫn sáng — đa số, không cần đủ cả ba."),
                 hold=10.0, key="ex_111", reset=False)

        # Reveal: this lamp is Cout of the full adder
        c = swap_cap(self, c, cap("Chính là bit nhớ của full adder", 32, GOLD))
        m.add("reveal")
        # Relabel switches and lamp
        def relabel(sw, new_name):
            nxt = Text(new_name, font=FONT, font_size=24, color=WHITE)
            nxt.move_to(sw.label)
            self.play(ReplacementTransform(sw.label, nxt), run_time=0.4)
            sw.remove(sw.label)
            sw.label = nxt
            sw.add(sw.label)

        relabel(sw_x, "A")
        relabel(sw_y, "B")
        relabel(sw_z, "Cin")
        nxt_lp = Text("Cout", font=FONT, font_size=22, color=WHITE)
        nxt_lp.move_to(lp.label)
        self.play(ReplacementTransform(lp.label, nxt_lp), run_time=0.4)
        lp.remove(lp.label)
        lp.label = nxt_lp
        lp.add(lp.label)
        # Also retag AND labels
        for old, txt in ((tag_xy, "A·B"), (tag_xz, "A·Cin"), (tag_yz, "B·Cin")):
            nxt = Text(txt, font=FONT, font_size=15, color=DIM)
            nxt.move_to(old)
            self.play(ReplacementTransform(old, nxt), run_time=0.25)
        clear_result()
        if live.hl is not None:
            self.play(FadeOut(tbl), FadeOut(live.hl), run_time=0.35)
        else:
            self.play(FadeOut(tbl), run_time=0.35)
        reveal_cap = para(
            "Đổi tên thành A, B, Cin: đèn chính là Cout.\n"
            "Cả ba bằng 1 thì nhớ ra bằng 1. Trước đó 1+1+0 cũng cho Cout = 1.",
            size=22, color=GOLD, y=-3.55,
        )
        self.play(FadeIn(reveal_cap), run_time=0.35)
        result[0] = reveal_cap
        self.wait(8.0)
        clear_result()

        # Brief half adder, after wiping circuit
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Còn half adder thì sao?", 36, GOLD))
        m.add("ha")
        ha_note = para("Hai bit, không có Cin. Tổng là XOR, nhớ là AND.",
                       size=24, color=DIM, y=4.0)
        self.play(FadeIn(ha_note), run_time=0.35)

        sw_hx = Switch("X").move_to([-3.20, 1.70, 0])
        sw_hy = Switch("Y").move_to([-3.20, -0.20, 0])
        xor_h = xor_gate(h=1.05).move_to([0.55, 1.70, 0])
        and_h = and_gate(h=1.05).move_to([0.55, -0.20, 0])
        tag_xor = Text("XOR", font=FONT, font_size=16, color=DIM).next_to(xor_h, DOWN, buff=0.05)
        tag_and = Text("AND", font=FONT, font_size=16, color=DIM).next_to(and_h, DOWN, buff=0.05)
        lp_s = Lamp("s", name_side=RIGHT)
        lp_s.shift(np.array([2.85, 1.70, 0]) - lp_s.body.get_center())
        lp_c = Lamp("c", name_side=RIGHT)
        lp_c.shift(np.array([2.85, -0.20, 0]) - lp_c.body.get_center())
        hx = -1.40
        hx_j = np.array([hx, sw_hx.body.get_y(), 0])
        hy_j = np.array([hx, sw_hy.body.get_y(), 0])
        whx = polyline(sw_hx.port() + RIGHT * 0.05, hx_j)
        why = polyline(sw_hy.port() + RIGHT * 0.05, hy_j)
        whx_x = polyline(hx_j, gate_in(xor_h, 0, 2))
        whx_a = elbow(hx_j, gate_in(and_h, 0, 2), mid_x=hx)
        why_x = elbow(hy_j, gate_in(xor_h, 1, 2), mid_x=hx)
        why_a = polyline(hy_j, gate_in(and_h, 1, 2))
        ws = polyline(gate_out(xor_h) + RIGHT * 0.02, lp_s.port() - RIGHT * 0.04)
        wc = polyline(gate_out(and_h) + RIGHT * 0.02, lp_c.port() - RIGHT * 0.04)
        hdots = VGroup(junction(hx_j), junction(hy_j))
        self.play(FadeIn(sw_hx), FadeIn(sw_hy), FadeIn(xor_h), FadeIn(and_h),
                  FadeIn(tag_xor), FadeIn(tag_and), FadeIn(lp_s), FadeIn(lp_c),
                  run_time=0.5)
        self.play(Create(whx), Create(why), Create(whx_x), Create(whx_a),
                  Create(why_x), Create(why_a), Create(ws), Create(wc), FadeIn(hdots),
                  run_time=0.6)
        # One example only: 1+1
        sw_hx.set(self, 1)
        sw_hy.set(self, 1)
        travel_many(self, [(whx, 1), (why, 1)], rt=0.55)
        travel_many(self, [(whx_x, 1), (whx_a, 1), (why_x, 1), (why_a, 1)], rt=0.7)
        flash_gate(self, xor_h, DIM)
        travel(self, ws, 0, rt=0.55)
        lp_s.set(self, 0)
        flash_gate(self, and_h, GOLD)
        travel(self, wc, 1, rt=0.55)
        lp_c.set(self, 1)
        ha_cap = para("1 + 1: đèn s tắt, đèn nhớ c sáng. Viết 10₂.",
                      size=24, color=GOLD, y=-2.55)
        self.play(FadeIn(ha_cap), run_time=0.3)
        self.wait(7.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Ba phiếu: đèn sáng khi ít nhất hai phiếu 1.", size=28, color=DIM, y=2.5)
        r1 = para("Hàm đa số:  f  =  XY + XZ + YZ.", size=30, color=GOLD, y=1.2)
        r2 = para("Đúng bằng Cout của full adder,\nkhi X, Y, Z là A, B và Cin.", size=28, color=WHITE, y=-0.15)
        r3 = para("Half adder không có Cin:  s = X ⊕ Y,  c = XY.\nFull adder lấy thêm majority làm bit nhớ ra.",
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
        m.dump("/tmp/circuit_reels/marks_majority_adder.txt")
