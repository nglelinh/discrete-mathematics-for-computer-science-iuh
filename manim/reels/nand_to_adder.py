"""Reel 9:16 — Từ transistor/NAND đến half adder và bộ cộng 2-bit, bài 09-04."""
from circuit_lib import *
from common import *


def nand_gate(h=1.0, color=WHITE, stroke=GATE_W):
    """Cổng NAND: AND kèm bong bóng đảo ở ngõ ra."""
    base = and_gate(h=h, color=color, stroke=stroke)
    bubble_r = 0.11 * h + 0.05
    tip = np.array(base.get_right())
    bub = Circle(radius=bubble_r, color=color, stroke_width=stroke, fill_opacity=0)
    bub.move_to([tip[0] + bubble_r * 0.75, tip[1], 0])
    g = VGroup(base, bub)
    g.h, g.w = h, base.w + 1.6 * bubble_r
    g.in_y = base.in_y
    return g


def nand2(a, b):
    return 1 - (a & b)


assert nand2(0, 0) == 1 and nand2(0, 1) == 1 and nand2(1, 0) == 1 and nand2(1, 1) == 0


def ha_nand(a, b):
    n1 = nand2(a, b)
    n2 = nand2(a, n1)
    n3 = nand2(b, n1)
    s = nand2(n2, n3)
    c = nand2(n1, n1)
    return s, c, n1, n2, n3


for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
    s, c, *_ = ha_nand(a, b)
    assert s == (a ^ b) and c == (a & b)


class NandToAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Phép cộng thực chất là logic", 34, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        hook = para(
            "Transistor chỉ là công tắc 0/1. Ghép thành NAND,\n"
            "rồi NAND thành half adder, rồi thành bộ cộng 2-bit.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(hook), run_time=0.35)

        # ---------- 1. NAND như viên gạch ----------
        c = swap_cap(self, c, cap("Cổng NAND: viên gạch cơ bản", 34, GOLD))
        m.add("nand")

        sw_a = Switch("A").move_to([-3.35, 2.15, 0])
        sw_b = Switch("B").move_to([-3.35, 0.15, 0])
        ng = nand_gate(h=1.15).move_to([0.55, 1.15, 0])
        ntag = Text("NAND", font=FONT, font_size=16, color=DIM).next_to(ng, DOWN, buff=0.08)
        lp_y = Lamp("Y", name_side=RIGHT)
        lp_y.shift(np.array([3.15, 1.15, 0]) - lp_y.body.get_center())
        mid = -1.20
        w_a = elbow(sw_a.port() + RIGHT * 0.05, gate_in(ng, 0, 2), mid_x=mid)
        w_b = elbow(sw_b.port() + RIGHT * 0.05, gate_in(ng, 1, 2), mid_x=mid)
        w_y = polyline(gate_out(ng) + RIGHT * 0.02, lp_y.port() - RIGHT * 0.04)

        self.play(FadeIn(sw_a), FadeIn(sw_b), run_time=0.4)
        self.play(FadeIn(ng), FadeIn(ntag), FadeIn(lp_y), run_time=0.45)
        self.play(Create(w_a), Create(w_b), Create(w_y), run_time=0.55)
        hint = para("Transistor = công tắc. NAND tắt đúng khi cả hai đầu vào là 1.",
                    size=20, color=DIM, y=-1.85)
        self.play(FadeIn(hint), run_time=0.3)
        self.wait(2.2)
        self.play(FadeOut(hint), run_time=0.25)

        nand_paths = [w_a, w_b, w_y]
        result = [None]

        def clear_result():
            if result[0] is not None:
                self.play(FadeOut(result[0]), run_time=0.25)
                result[0] = None

        def show_cap(l1, l2, y=-2.55):
            clear_result()
            t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
            t2 = Text(l2, font=FONT, font_size=22, color=GOLD)
            for t in (t1, t2):
                if t.width > 7.6:
                    t.scale_to_fit_width(7.6)
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, y, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def sim_nand(a, b, lines, hold=8.0, key=None):
            y = nand2(a, b)
            sw_a.set(self, a)
            sw_b.set(self, b)
            if key:
                m.add(key)
            self.wait(0.6)
            travel_many(self, [(w_a, a), (w_b, b)], rt=0.7)
            flash_gate(self, ng, GOLD if y else DIM)
            travel(self, w_y, y, rt=0.65)
            lp_y.set(self, y)
            show_cap(*lines, y=-2.55)
            self.wait(hold)
            clear_result()
            reset_paths(self, *nand_paths, rt=0.25)
            if lp_y.value != 0:
                lp_y.set(self, 0, rt=0.15)

        sim_nand(0, 0,
                 ("A = 0, B = 0: chưa đủ hai tín hiệu 1.",
                  "NAND đảo tích: Y = 1, đèn sáng."),
                 hold=8.0, key="nand_00")
        sim_nand(1, 1,
                 ("A = 1, B = 1: cả hai vào đều 1.",
                  "NAND tắt, đèn Y tắt. Chỉ trường hợp này Y = 0."),
                 hold=10.0, key="nand_11")

        # ---------- 2. Five-NAND half adder ----------
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Half adder chỉ bằng NAND", 34, GOLD))
        m.add("ha")

        ha_a = Switch("A").move_to([-3.50, 2.40, 0])
        ha_b = Switch("B").move_to([-3.50, 0.00, 0])
        n1 = nand_gate(h=0.88).move_to([0.05, 1.20, 0])
        n2 = nand_gate(h=0.88).move_to([1.45, 2.50, 0])
        n3 = nand_gate(h=0.88).move_to([1.45, -0.10, 0])
        n4 = nand_gate(h=0.88).move_to([2.35, 1.20, 0])
        n5 = nand_gate(h=0.88).move_to([2.35, -1.50, 0])
        t1 = Text("N1", font=FONT, font_size=14, color=DIM).next_to(n1, DOWN, buff=0.04)
        t2 = Text("N2", font=FONT, font_size=14, color=DIM).next_to(n2, UP, buff=0.04)
        t3 = Text("N3", font=FONT, font_size=14, color=DIM).next_to(n3, DOWN, buff=0.04)
        lp_s = Lamp("S", name_side=RIGHT)
        lp_s.shift(np.array([3.85, 1.20, 0]) - lp_s.body.get_center())
        # 3.85 may clip; name RIGHT of lamp. Body at 3.50 better, name UP?
        lp_s = Lamp("S", name_side=UP)
        lp_s.shift(np.array([3.60, 1.20, 0]) - lp_s.body.get_center())
        lp_c = Lamp("C", name_side=DOWN)
        lp_c.shift(np.array([3.60, -1.50, 0]) - lp_c.body.get_center())

        a_bus, b_bus = -2.85, -2.35
        mid = -0.85
        a_j = np.array([a_bus, ha_a.body.get_y(), 0])
        b_j = np.array([b_bus, ha_b.body.get_y(), 0])
        a_n1_j = np.array([a_bus, gate_in(n1, 0, 2)[1], 0])
        b_n1_j = np.array([b_bus, gate_in(n1, 1, 2)[1], 0])

        wa_h = polyline(ha_a.port() + RIGHT * 0.05, a_j)
        wa_n2 = elbow(a_j, gate_in(n2, 0, 2), mid_x=mid)
        wa_dn = polyline(a_j, a_n1_j)
        wa_n1 = elbow(a_n1_j, gate_in(n1, 0, 2), mid_x=mid)

        wb_h = polyline(ha_b.port() + RIGHT * 0.05, b_j)
        wb_n3 = elbow(b_j, gate_in(n3, 0, 2), mid_x=mid)
        wb_up = polyline(b_j, b_n1_j)
        wb_n1 = elbow(b_n1_j, gate_in(n1, 1, 2), mid_x=mid)

        n1_out = gate_out(n1)
        n1_split = np.array([n1_out[0] + 0.22, n1.get_center()[1], 0])
        wn1_h = polyline(n1_out, n1_split)
        wn1_n2 = elbow(n1_split, gate_in(n2, 1, 2), mid_x=n1_split[0])
        wn1_n3 = elbow(n1_split, gate_in(n3, 1, 2), mid_x=n1_split[0])
        # N5: both inputs from N1 (NAND used as NOT)
        wn1_n5 = polyline(
            n1_split,
            [n1_split[0], n5.get_center()[1], 0],
            [gate_in(n5, 0, 2)[0] - 0.15, n5.get_center()[1], 0],
        )
        # second input of N5: short fork
        n5_in0, n5_in1 = gate_in(n5, 0, 2), gate_in(n5, 1, 2)
        fork = np.array([n5_in0[0] - 0.15, n5.get_center()[1], 0])
        wn5a = polyline(fork, n5_in0)
        wn5b = polyline(fork, n5_in1)
        # actually wn1_n5 already ends at fork. Good.

        wn2_n4 = elbow(gate_out(n2) + RIGHT * 0.02, gate_in(n4, 0, 2), mid_x=1.95)
        wn3_n4 = elbow(gate_out(n3) + RIGHT * 0.02, gate_in(n4, 1, 2), mid_x=1.95)
        ws = polyline(gate_out(n4) + RIGHT * 0.02, lp_s.port() - RIGHT * 0.04)
        wc = polyline(gate_out(n5) + RIGHT * 0.02, lp_c.port() - RIGHT * 0.04)

        dots = VGroup(
            junction(a_j), junction(a_n1_j), junction(b_j), junction(b_n1_j),
            junction(n1_split), junction(fork),
        )

        self.play(FadeIn(ha_a), FadeIn(ha_b), run_time=0.35)
        self.play(
            FadeIn(n1), FadeIn(n2), FadeIn(n3), FadeIn(n4), FadeIn(n5),
            FadeIn(t1), FadeIn(t2), FadeIn(t3),
            FadeIn(lp_s), FadeIn(lp_c),
            run_time=0.6,
        )
        self.play(
            Create(wa_h), Create(wa_n2), Create(wa_dn), Create(wa_n1),
            Create(wb_h), Create(wb_n3), Create(wb_up), Create(wb_n1),
            Create(wn1_h), Create(wn1_n2), Create(wn1_n3), Create(wn1_n5),
            Create(wn5a), Create(wn5b),
            Create(wn2_n4), Create(wn3_n4), Create(ws), Create(wc),
            FadeIn(dots),
            run_time=1.0,
        )
        ha_hint = para("N1 = A NAND B. N2, N3, N4 tạo XOR cho S. N5 đảo N1 thành C = A·B.",
                       size=18, color=DIM, y=-3.15)
        self.play(FadeIn(ha_hint), run_time=0.3)
        self.wait(2.8)
        self.play(FadeOut(ha_hint), run_time=0.25)

        ha_paths = [
            wa_h, wa_n2, wa_dn, wa_n1, wb_h, wb_n3, wb_up, wb_n1,
            wn1_h, wn1_n2, wn1_n3, wn1_n5, wn5a, wn5b, wn2_n4, wn3_n4, ws, wc,
        ]

        def sim_ha(a, b, lines, hold=12.0, key=None):
            s, c, v1, v2, v3 = ha_nand(a, b)
            ha_a.set(self, a)
            ha_b.set(self, b)
            if key:
                m.add(key)
            self.wait(0.6)
            travel(self, wa_h, a, rt=0.4)
            travel_many(self, [(wa_n2, a), (wa_dn, a)], rt=0.5)
            travel(self, wa_n1, a, rt=0.4)
            travel(self, wb_h, b, rt=0.4)
            travel_many(self, [(wb_n3, b), (wb_up, b)], rt=0.5)
            travel(self, wb_n1, b, rt=0.4)
            flash_gate(self, n1, GOLD if v1 else DIM, rt=0.28)
            travel(self, wn1_h, v1, rt=0.35)
            travel_many(self, [(wn1_n2, v1), (wn1_n3, v1), (wn1_n5, v1)], rt=0.6)
            travel_many(self, [(wn5a, v1), (wn5b, v1)], rt=0.35)
            flash_gate(self, n2, GOLD if v2 else DIM, rt=0.28)
            flash_gate(self, n3, GOLD if v3 else DIM, rt=0.28)
            travel_many(self, [(wn2_n4, v2), (wn3_n4, v3)], rt=0.55)
            flash_gate(self, n4, GOLD if s else DIM)
            travel(self, ws, s, rt=0.5)
            lp_s.set(self, s)
            flash_gate(self, n5, GOLD if c else DIM)
            travel(self, wc, c, rt=0.5)
            lp_c.set(self, c)
            show_cap(*lines, y=-3.85)
            self.wait(hold)
            clear_result()
            reset_paths(self, *ha_paths, rt=0.25)
            for lp in (lp_s, lp_c):
                if lp.value != 0:
                    lp.set(self, 0, rt=0.15)

        sim_ha(1, 0,
               ("1 + 0: bốn NAND N2–N4 cho S = 1.",
                "N1 = 1, đảo ở N5 cho C = 0. Tổng là 01₂."),
               hold=12.0, key="ha_10")
        sim_ha(1, 1,
               ("1 + 1: S tắt, C sáng — viết 10₂.",
                "Cũng chính mạch đó, chỉ bằng cổng NAND."),
               hold=14.0, key="ha_11")

        # ---------- 3. 2-bit adder: 3+2=5 ----------
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Chạy tay 3 + 2 trên bộ cộng 2-bit", 32, GOLD))
        m.add("add2")

        def fa_box(label, pos):
            box = RoundedRectangle(
                width=3.4, height=1.35, corner_radius=0.12,
                color=WHITE, stroke_width=2.4, fill_opacity=0,
            ).move_to(pos)
            tag = Text(label, font=FONT, font_size=20, color=WHITE).move_to(pos)
            g = VGroup(box, tag)
            g.box = box
            return g

        # LSB at bottom
        box0 = fa_box("HA  (bit 0)", [0.15, -0.55, 0])
        box1 = fa_box("FA  (bit 1)", [0.15, 1.85, 0])
        a0 = Switch("A0").move_to([-3.45, -0.35, 0])
        b0 = Switch("B0").move_to([-3.45, -1.25, 0])
        a1 = Switch("A1").move_to([-3.45, 2.05, 0])
        b1 = Switch("B1").move_to([-3.45, 1.15, 0])
        lp_s0 = Lamp("S0", name_side=RIGHT)
        lp_s0.shift(np.array([3.25, -0.55, 0]) - lp_s0.body.get_center())
        lp_s1 = Lamp("S1", name_side=RIGHT)
        lp_s1.shift(np.array([3.25, 1.85, 0]) - lp_s1.body.get_center())
        lp_c2 = Lamp("C2", name_side=UP)
        lp_c2.shift(np.array([0.15, 3.55, 0]) - lp_c2.body.get_center())
        # C1 climbs from box0 top to box1 bottom
        c1_bot = box0.box.get_top() + DOWN * 0.02
        c1_top = box1.box.get_bottom() + UP * 0.02
        w_c1 = polyline(c1_bot, c1_top)
        c1_tag = Text("C1", font=FONT, font_size=16, color=DIM).next_to(w_c1, RIGHT, buff=0.10)
        # inputs into boxes
        def in_wire(sw, box, yoff=0):
            tgt = np.array([box.box.get_left()[0], sw.body.get_y() + yoff, 0])
            return polyline(sw.port() + RIGHT * 0.05, tgt)

        w_a0 = in_wire(a0, box0)
        w_b0 = in_wire(b0, box0)
        w_a1 = in_wire(a1, box1)
        w_b1 = in_wire(b1, box1)
        w_s0 = polyline(box0.box.get_right() + RIGHT * 0.02, lp_s0.port() - RIGHT * 0.04)
        w_s1 = polyline(box1.box.get_right() + RIGHT * 0.02, lp_s1.port() - RIGHT * 0.04)
        w_c2 = polyline(box1.box.get_top() + UP * 0.02, lp_c2.port() + DOWN * 0.02)

        setup = para("A = 11₂ = 3,   B = 10₂ = 2.  Cộng từ bit thấp.",
                     size=22, color=DIM, y=-2.85)
        self.play(
            FadeIn(box0), FadeIn(box1),
            FadeIn(a0), FadeIn(b0), FadeIn(a1), FadeIn(b1),
            FadeIn(lp_s0), FadeIn(lp_s1), FadeIn(lp_c2),
            run_time=0.7,
        )
        self.play(
            Create(w_a0), Create(w_b0), Create(w_a1), Create(w_b1),
            Create(w_c1), FadeIn(c1_tag), Create(w_s0), Create(w_s1), Create(w_c2),
            run_time=0.8,
        )
        self.play(FadeIn(setup), run_time=0.3)
        self.wait(2.5)
        self.play(FadeOut(setup), run_time=0.25)
        m.add("ex_3plus2")

        # Set 11 + 10
        a0.set(self, 1)
        b0.set(self, 0)
        a1.set(self, 1)
        b1.set(self, 1)
        self.wait(0.8)
        # Bit 0
        travel_many(self, [(w_a0, 1), (w_b0, 0)], rt=0.8)
        flash_gate(self, box0.box, GOLD)
        travel(self, w_s0, 1, rt=0.7)
        lp_s0.set(self, 1)
        show_cap("Bit 0 (HA):  1 ⊕ 0  =  S0 = 1.",
                 "Nhớ C1 = 1 · 0 = 0 — chưa có nhớ lên bit 1.", y=-3.85)
        self.wait(8.0)
        clear_result()
        travel(self, w_c1, 0, rt=1.2)
        show_cap("C1 = 0 đi lên full adder. Chậm một nhịp — nhớ lan.",
                 "", y=-3.85)
        self.wait(5.0)
        clear_result()
        # Bit 1
        travel_many(self, [(w_a1, 1), (w_b1, 1)], rt=0.8)
        flash_gate(self, box1.box, GOLD)
        travel(self, w_s1, 0, rt=0.7)
        lp_s1.set(self, 0)
        travel(self, w_c2, 1, rt=0.8)
        lp_c2.set(self, 1)
        show_cap("Bit 1 (FA):  1 ⊕ 1 ⊕ 0  =  S1 = 0,  C2 = 1.",
                 "Ghép C2 S1 S0 = 101₂ = 5. Đúng 3 + 2.", y=-3.85)
        self.wait(14.0)
        clear_result()

        # ---------- 4. 8-bit chain ----------
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Mở rộng: chuỗi 8 bit", 36, GOLD))
        m.add("bit8")
        boxes = []
        ys = np.linspace(-3.05, 3.35, 8)
        # LSB at bottom: index 0 at bottom
        for i, y in enumerate(ys):
            b = RoundedRectangle(
                width=2.2, height=0.62, corner_radius=0.08,
                color=WHITE, stroke_width=2.0, fill_opacity=0,
            ).move_to([0, y, 0])
            lab = Text(f"FA{i}", font=FONT, font_size=16, color=DIM).move_to(b)
            boxes.append(VGroup(b, lab))
        # carry chain through the boxes
        carry_pts = []
        for i, y in enumerate(ys):
            carry_pts.append([0, y - 0.31, 0] if i == 0 else [0, (ys[i - 1] + y) / 2, 0])
        carry_pts.append([0, ys[-1] + 0.45, 0])
        # Better: a single vertical wire to the left of boxes
        w_chain = polyline(
            [1.40, ys[0] - 0.15, 0],
            [1.40, ys[-1] + 0.35, 0],
        )
        # ticks into each box
        ticks = VGroup()
        tick_paths = []
        for y in ys:
            p = polyline([0.0, y, 0] if False else [1.10, y, 0], [1.40, y, 0])
            # from box right to chain
            p = polyline([1.10, y, 0], [1.40, y, 0])
            ticks.add(p)
            tick_paths.append(p)
        lp_c8 = Lamp("C8", name_side=UP)
        lp_c8.shift(np.array([1.40, ys[-1] + 1.05, 0]) - lp_c8.body.get_center())
        w_c8 = polyline([1.40, ys[-1] + 0.35, 0], lp_c8.port() + DOWN * 0.02)
        self.play(*[FadeIn(b) for b in boxes], run_time=0.7)
        self.play(Create(w_chain), FadeIn(ticks), FadeIn(lp_c8), Create(w_c8), run_time=0.6)
        self.wait(1.0)
        # A carry 1 climbs
        travel(self, w_chain, 1, rt=3.6)
        travel(self, w_c8, 1, rt=0.6)
        lp_c8.set(self, 1)
        show_cap("Nhớ phải đi hết 8 tầng, từ FA0 lên FA7.",
                 "Số bit càng lớn, chuỗi nhớ càng chậm.", y=-4.55)
        self.wait(10.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Transistor là công tắc. NAND là viên gạch.", size=28, color=DIM, y=2.5)
        r1 = para("AND và XOR — tức half adder —\nđều dựng được chỉ từ cổng NAND.", size=28, color=WHITE, y=1.15)
        r2 = para("3 + 2 trên bộ cộng 2-bit:  11₂ + 10₂ = 101₂ = 5.", size=28, color=GOLD, y=-0.25)
        r3 = para("Ghép thêm tầng thì được 8-bit, 64-bit…\nNhớ lan từng bậc, nên số bit lớn thì chậm hơn.",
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
        m.dump("/tmp/circuit_reels/marks_nand_to_adder.txt")
