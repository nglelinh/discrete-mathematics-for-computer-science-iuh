"""Reel 9:16 — Bộ cộng đầy đủ (full adder), mô phỏng tín hiệu trên mạch, bài 13-07."""
from circuit_lib import *
from common import *


def fa_parts(a, b, cin):
    s1 = a ^ b
    c1 = a & b
    s = s1 ^ cin
    c2 = s1 & cin
    co = c1 | c2
    return s1, c1, c2, s, co


for a in (0, 1):
    for b in (0, 1):
        for cin in (0, 1):
            s1, c1, c2, s, co = fa_parts(a, b, cin)
            assert 2 * co + s == a + b + cin
assert fa_parts(1, 1, 1)[3:] == (1, 1)
assert fa_parts(1, 0, 1)[3:] == (0, 1)
assert fa_parts(1, 1, 0)[3:] == (0, 1)


def _cap(l1, l2, y=-4.85):
    t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
    t2 = Text(l2, font=FONT, font_size=21, color=GOLD)
    if t2.width > 7.6:
        t2.scale_to_fit_width(7.6)
    return VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to([0, y, 0])


class FullAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng đầy đủ", 48, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Full adder  ·  cộng hai bit và nhớ vào Cin", size=28, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.4)
        hook = para(
            "Ba công tắc A, B, Cin. Hai đèn S (tổng) và Cout (nhớ ra).\n"
            "Mạch gồm hai half adder và một cổng OR. Mình bật từng trường hợp.",
            size=24, color=DIM, y=5.40,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.2)
        self.play(FadeOut(sub), FadeOut(hook), run_time=0.35)

        c = swap_cap(self, c, cap("Theo dõi tín hiệu trên mạch", 36, GOLD))
        m.add("sim")

        gh = 0.95
        sw_a = Switch("A").move_to([-3.40, 3.65, 0])
        sw_b = Switch("B").move_to([-3.40, 2.05, 0])
        sw_cin = Switch("Cin").move_to([-3.40, -0.55, 0])

        xor1 = xor_gate(h=gh).move_to([0.05, 3.65, 0])
        and1 = and_gate(h=gh).move_to([0.05, 2.05, 0])
        xor2 = xor_gate(h=gh).move_to([1.65, 3.65, 0])
        and2 = and_gate(h=gh).move_to([1.65, -0.55, 0])
        or_g = or_gate(h=gh).move_to([2.65, 0.85, 0])

        t_xor1 = Text("XOR", font=FONT, font_size=16, color=DIM).next_to(xor1, DOWN, buff=0.06)
        t_and1 = Text("AND", font=FONT, font_size=16, color=DIM).next_to(and1, DOWN, buff=0.06)
        t_xor2 = Text("XOR", font=FONT, font_size=16, color=DIM).next_to(xor2, DOWN, buff=0.06)
        t_and2 = Text("AND", font=FONT, font_size=16, color=DIM).next_to(and2, DOWN, buff=0.06)
        t_ha1 = Text("HA 1", font=FONT, font_size=18, color=DIM).next_to(xor1, UP, buff=0.08)
        t_ha2 = Text("HA 2", font=FONT, font_size=18, color=DIM).next_to(xor2, UP, buff=0.08)
        t_or = Text("OR", font=FONT, font_size=16, color=DIM)
        t_or.move_to([or_g.get_x() + 0.20, or_g.get_bottom()[1] - 0.20, 0])

        lp_s = Lamp("S", name_side=RIGHT)
        lp_s.shift(np.array([3.50, 3.65, 0.0]) - lp_s.body.get_center())
        lp_co = Lamp("Cout", name_side=UP, font_size=22, r=0.30)
        lp_co.shift(np.array([3.62, 0.85, 0.0]) - lp_co.body.get_center())

        branch = -1.50
        s1_x = 1.02
        cin_x = 1.24

        split_a = np.array([branch, sw_a.body.get_y(), 0.0])
        split_b = np.array([branch, sw_b.body.get_y(), 0.0])
        split_cin_l = np.array([branch, sw_cin.body.get_y(), 0.0])
        split_s1 = np.array([s1_x, xor1.get_y(), 0.0])
        split_cin = np.array([cin_x, sw_cin.body.get_y(), 0.0])

        wa1 = polyline(sw_a.port() + RIGHT * 0.05, split_a)
        wa_xor1 = polyline(split_a, gate_in(xor1, 0, 2))
        wa_and1 = elbow(split_a, gate_in(and1, 0, 2), mid_x=branch)
        wb1 = polyline(sw_b.port() + RIGHT * 0.05, split_b)
        wb_xor1 = elbow(split_b, gate_in(xor1, 1, 2), mid_x=branch)
        wb_and1 = polyline(split_b, gate_in(and1, 1, 2))

        ws1 = polyline(gate_out(xor1) + RIGHT * 0.02, split_s1)
        ws1_xor2 = polyline(split_s1, gate_in(xor2, 0, 2))
        ws1_and2 = elbow(split_s1, gate_in(and2, 0, 2), mid_x=s1_x)

        wcin1 = polyline(sw_cin.port() + RIGHT * 0.05, split_cin_l, split_cin)
        wcin_and2 = polyline(split_cin, gate_in(and2, 1, 2))
        # Cin đi lên bus riêng, vào ngõ dưới XOR2
        wcin_xor2 = polyline(
            split_cin,
            np.array([cin_x, gate_in(xor2, 1, 2)[1], 0.0]),
            gate_in(xor2, 1, 2),
        )

        wc1 = elbow(gate_out(and1) + RIGHT * 0.02, gate_in(or_g, 0, 2), mid_x=1.15)
        # C2 đi lên cạnh phải AND2, vào ngõ dưới OR (OR đặt lệch phải)
        and2_out = gate_out(and2) + RIGHT * 0.02
        or_in1 = gate_in(or_g, 1, 2)
        c2_x = max(and2_out[0] + 0.18, or_in1[0] + 0.08)
        wc2 = polyline(
            and2_out,
            np.array([c2_x, and2_out[1], 0.0]),
            np.array([c2_x, or_in1[1], 0.0]),
            or_in1,
        )
        ws = polyline(gate_out(xor2) + RIGHT * 0.02, lp_s.port() - RIGHT * 0.04)
        wco = polyline(gate_out(or_g) + RIGHT * 0.02, lp_co.port() - RIGHT * 0.04)

        dots = VGroup(
            junction(split_a), junction(split_b), junction(split_s1),
            junction(split_cin),
        )

        # Dựng HA1 trước
        self.play(FadeIn(sw_a), FadeIn(sw_b), run_time=0.45)
        self.play(FadeIn(xor1), FadeIn(and1), FadeIn(t_ha1), FadeIn(t_xor1), FadeIn(t_and1), run_time=0.55)
        self.play(
            Create(wa1), Create(wa_xor1), Create(wa_and1),
            Create(wb1), Create(wb_xor1), Create(wb_and1),
            FadeIn(dots[0]), FadeIn(dots[1]),
            run_time=0.75,
        )
        self.wait(1.6)
        # HA2 + Cin
        self.play(FadeIn(sw_cin), FadeIn(xor2), FadeIn(and2), FadeIn(t_ha2), FadeIn(t_xor2), FadeIn(t_and2), FadeIn(lp_s), run_time=0.6)
        self.play(
            Create(ws1), Create(ws1_xor2), Create(ws1_and2),
            Create(wcin1), Create(wcin_and2), Create(wcin_xor2),
            Create(ws), FadeIn(dots[2]), FadeIn(dots[3]),
            run_time=0.85,
        )
        self.wait(1.6)
        # OR + Cout
        self.play(FadeIn(or_g), FadeIn(t_or), FadeIn(lp_co), run_time=0.5)
        self.play(Create(wc1), Create(wc2), Create(wco), run_time=0.7)
        self.wait(1.8)

        headers = ["A", "B", "Cin", "S", "Cout"]
        data = [
            ["0", "0", "0", "0", "0"],
            ["1", "0", "0", "1", "0"],
            ["1", "0", "1", "0", "1"],
            ["1", "1", "0", "0", "1"],
            ["1", "1", "1", "1", "1"],
        ]
        tbl = truth_table(headers, data, col_w=0.78, row_h=0.40, font_size=22)
        tbl.move_to([0, -2.85, 0])
        self.play(FadeIn(tbl), run_time=0.45)
        live = LiveTable(tbl)
        hint = para(
            "HA 1 cộng A với B. HA 2 cộng thêm Cin. Hai nhớ gặp nhau ở OR.",
            size=20, color=DIM, y=-4.85,
        )
        self.play(FadeIn(hint), run_time=0.35)
        self.wait(3.2)
        self.play(FadeOut(hint), run_time=0.3)

        all_paths = [
            wa1, wa_xor1, wa_and1, wb1, wb_xor1, wb_and1,
            ws1, ws1_xor2, ws1_and2,
            wcin1, wcin_and2, wcin_xor2,
            wc1, wc2, ws, wco,
        ]
        badges = {k: [None] for k in ("a", "b", "cin", "s1", "s", "co")}
        result = [None]

        def clear_badges():
            mobs = [b[0] for b in badges.values() if b[0] is not None]
            if result[0] is not None:
                mobs.append(result[0])
                result[0] = None
            if mobs:
                self.play(*[FadeOut(x) for x in mobs], run_time=0.28)
            for b in badges.values():
                b[0] = None

        def simulate(a, b, cin, hold=12.0, key=None):
            s1, c1, c2, s, co = fa_parts(a, b, cin)
            row = data.index([str(a), str(b), str(cin), str(s), str(co)])
            if key:
                m.add(key)
            live.select(self, row, rt=0.3)
            sw_a.set(self, a)
            sw_b.set(self, b)
            sw_cin.set(self, cin)
            self.wait(0.9)
            # A, B vào HA 1
            travel(self, wa1, a, rt=0.7, badge=badges["a"], badge_at=0.35, badge_nudge=UP * 0.30)
            travel_many(self, [(wa_xor1, a), (wa_and1, a)], rt=0.7)
            travel(self, wb1, b, rt=0.7, badge=badges["b"], badge_at=0.35, badge_nudge=DOWN * 0.28)
            travel_many(self, [(wb_xor1, b), (wb_and1, b)], rt=0.7)
            flash_gate(self, xor1, GOLD if s1 else DIM)
            travel(self, ws1, s1, rt=0.7, badge=badges["s1"], badge_at=0.55, badge_nudge=UP * 0.30)
            travel_many(self, [(ws1_xor2, s1), (ws1_and2, s1)], rt=0.7)
            flash_gate(self, and1, GOLD if c1 else DIM)
            travel(self, wc1, c1, rt=0.75)
            self.wait(0.35)
            # Cin vào HA 2
            travel(self, wcin1, cin, rt=0.75, badge=badges["cin"], badge_at=0.28, badge_nudge=DOWN * 0.30)
            travel_many(self, [(wcin_and2, cin), (wcin_xor2, cin)], rt=0.8)
            flash_gate(self, xor2, GOLD if s else DIM)
            travel(self, ws, s, rt=0.7, badge=badges["s"], badge_at=0.5, badge_nudge=UP * 0.28)
            lp_s.set(self, s)
            self.wait(0.7)
            flash_gate(self, and2, GOLD if c2 else DIM)
            travel(self, wc2, c2, rt=0.85)
            self.wait(0.3)
            flash_gate(self, or_g, GOLD if co else DIM)
            travel(self, wco, co, rt=0.7, badge=badges["co"], badge_at=0.5, badge_nudge=DOWN * 0.26)
            lp_co.set(self, co)
            total = a + b + cin
            bits = f"{co}{s}"
            if (a, b, cin) == (1, 1, 1):
                l1, l2 = "1 + 1 + 1 = 3, viết 11₂.", "HA 1 nhớ C1; HA 2 cho S sáng. OR bật đèn Cout."
            elif (a, b, cin) == (1, 1, 0):
                l1, l2 = "1 + 1 + 0 = 2, viết 10₂.", "HA 1 đã nhớ. Cin = 0 nên Cout lấy nhớ từ HA 1."
            elif (a, b, cin) == (1, 0, 1):
                l1, l2 = "1 + 0 + 1 = 2, viết 10₂.", "HA 1 không nhớ; HA 2 nhớ vì S1 và Cin cùng là 1."
            elif total == 1:
                l1, l2 = f"{a} + {b} + {cin} = 1, viết 01₂.", "Chỉ một bit bằng 1, đèn S sáng, Cout tắt."
            else:
                l1, l2 = "0 + 0 + 0 = 0.", "Mọi tín hiệu là 0, hai đèn đều tắt."
            msg = _cap(l1, l2)
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg
            self.wait(hold)
            clear_badges()
            reset_paths(self, *all_paths, rt=0.28)
            if lp_s.value != 0:
                lp_s.set(self, 0, rt=0.2)
            if lp_co.value != 0:
                lp_co.set(self, 0, rt=0.2)

        simulate(0, 0, 0, hold=6.0, key="ex_000")
        simulate(1, 0, 0, hold=8.0, key="ex_100")
        simulate(1, 0, 1, hold=11.0, key="ex_101")
        simulate(1, 1, 0, hold=11.0, key="ex_110")
        simulate(1, 1, 1, hold=16.0, key="ex_111")

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem tín hiệu chạy qua hai half adder.", size=26, color=DIM, y=2.55)
        r1 = para(
            "HA 1 cộng A với B, ra tổng tạm và nhớ C1.\n"
            "HA 2 cộng thêm Cin, ra đèn S.\n"
            "Hai nhớ gặp nhau ở OR, ra đèn Cout.",
            size=28, color=WHITE, y=0.85,
        )
        r2 = para("Viết gọn:  S = A ⊕ B ⊕ Cin,\nCout = A·B + (A ⊕ B)·Cin.", size=30, color=GOLD, y=-1.25)
        r3 = para("Nối nhiều khối này thành bộ cộng lan truyền nhớ.", size=26, color=DIM, y=-2.85)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(3.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_full_adder.txt")
