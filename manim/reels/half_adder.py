"""Reel 9:16 — Bộ nửa cộng (half adder), mô phỏng tín hiệu trên mạch, bài 13-07."""
from circuit_lib import *
from common import *


def ha_sum(a, b):
    return a ^ b


def ha_carry(a, b):
    return a & b


for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
    s, c = ha_sum(a, b), ha_carry(a, b)
    assert 2 * c + s == a + b
assert ha_sum(1, 1) == 0 and ha_carry(1, 1) == 1


class HalfAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ nửa cộng", 48, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Half adder  ·  cộng hai bit, không có nhớ vào", size=28, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.45)
        hook = para("Hai công tắc A, B  ·  hai đèn S (tổng) và C (nhớ).\nMình bật từng trường hợp, xem tín hiệu chạy trên mạch.", size=24, color=DIM, y=5.45)
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(5.5)
        self.play(FadeOut(sub), FadeOut(hook), run_time=0.35)

        # ---- Vào mạch ngay, không chiếu công thức trước ----
        c = swap_cap(self, c, cap("Theo dõi tín hiệu trên mạch", 36, GOLD))
        m.add("sim")

        sw_a = Switch("A").move_to([-3.35, 2.35, 0])
        sw_b = Switch("B").move_to([-3.35, 0.20, 0])
        xor_g = xor_gate(h=1.15).move_to([0.70, 2.35, 0])
        and_g = and_gate(h=1.15).move_to([0.70, 0.20, 0])
        xor_tag = Text("XOR", font=FONT, font_size=18, color=DIM).next_to(xor_g, DOWN, buff=0.08)
        and_tag = Text("AND", font=FONT, font_size=18, color=DIM).next_to(and_g, DOWN, buff=0.08)
        lp_s = Lamp("S", name_side=RIGHT).move_to([3.15, 2.35, 0])
        # Lamp includes label to the right; body center should be left of 3.15
        # move_to moves the whole group; port() is body left. Shift so body is at x=3.0
        lp_s.shift(RIGHT * 0.15)
        lp_c = Lamp("C", name_side=RIGHT).move_to([3.15, 0.20, 0])
        lp_c.shift(RIGHT * 0.15)

        branch_x = -1.35
        split_a = np.array([branch_x, sw_a.body.get_y(), 0])
        split_b = np.array([branch_x, sw_b.body.get_y(), 0])
        wa1 = polyline(sw_a.port() + RIGHT * 0.05, split_a)
        wa_xor = polyline(split_a, gate_in(xor_g, 0, 2))
        wa_and = elbow(split_a, gate_in(and_g, 0, 2), mid_x=branch_x)
        wb1 = polyline(sw_b.port() + RIGHT * 0.05, split_b)
        wb_xor = elbow(split_b, gate_in(xor_g, 1, 2), mid_x=branch_x)
        wb_and = polyline(split_b, gate_in(and_g, 1, 2))
        ws = polyline(gate_out(xor_g) + RIGHT * 0.02, lp_s.port() - RIGHT * 0.04)
        wc = polyline(gate_out(and_g) + RIGHT * 0.02, lp_c.port() - RIGHT * 0.04)
        dots = VGroup(junction(split_a), junction(split_b))

        self.play(FadeIn(sw_a), FadeIn(sw_b), run_time=0.45)
        self.wait(0.8)
        self.play(FadeIn(xor_g), FadeIn(xor_tag), FadeIn(lp_s), run_time=0.5)
        self.play(Create(wa1), Create(wa_xor), Create(wb_xor), Create(ws), run_time=0.7)
        self.wait(1.2)
        self.play(FadeIn(and_g), FadeIn(and_tag), FadeIn(lp_c), run_time=0.5)
        self.play(Create(wa_and), Create(wb1), Create(wb_and), Create(wc), FadeIn(dots), run_time=0.7)
        self.wait(2.0)

        headers = ["A", "B", "S", "C"]
        data = [
            ["0", "0", "0", "0"],
            ["0", "1", "1", "0"],
            ["1", "0", "1", "0"],
            ["1", "1", "0", "1"],
        ]
        tbl = truth_table(headers, data, col_w=0.85, row_h=0.48, font_size=24)
        tbl.move_to([0, -2.55, 0])
        self.play(FadeIn(tbl), run_time=0.5)
        live = LiveTable(tbl)
        hint = para("Tín hiệu chạy từ trái sang phải, cổng nào tính xong thì dây ra sáng.", size=20, color=DIM, y=-4.35)
        self.play(FadeIn(hint), run_time=0.35)
        self.wait(3.0)
        self.play(FadeOut(hint), run_time=0.3)

        all_paths = [wa1, wa_xor, wa_and, wb1, wb_xor, wb_and, ws, wc]
        badges = {
            "a": [None], "b": [None], "s": [None], "c": [None],
        }
        result = [None]  # current result caption

        def clear_badges():
            mobs = [b[0] for b in badges.values() if b[0] is not None]
            if result[0] is not None:
                mobs.append(result[0])
                result[0] = None
            if mobs:
                self.play(*[FadeOut(x) for x in mobs], run_time=0.3)
            for b in badges.values():
                b[0] = None

        def simulate(a, b, hold=5.5):
            s_val, c_val = ha_sum(a, b), ha_carry(a, b)
            row = data.index([str(a), str(b), str(s_val), str(c_val)])
            live.select(self, row, rt=0.3)
            sw_a.set(self, a)
            sw_b.set(self, b)
            self.wait(1.2)
            # A đi vào, rồi rẽ XOR và AND
            travel(self, wa1, a, rt=0.85, badge=badges["a"], badge_at=0.32, badge_nudge=UP * 0.32)
            travel_many(self, [(wa_xor, a), (wa_and, a)], rt=0.85)
            # B đi vào, rồi rẽ
            travel(self, wb1, b, rt=0.85, badge=badges["b"], badge_at=0.32, badge_nudge=DOWN * 0.32)
            travel_many(self, [(wb_xor, b), (wb_and, b)], rt=0.85)
            # XOR tính S
            flash_gate(self, xor_g, GOLD if s_val else DIM)
            travel(self, ws, s_val, rt=0.85, badge=badges["s"], badge_at=0.5, badge_nudge=UP * 0.30)
            lp_s.set(self, s_val)
            self.wait(1.2)
            # AND tính C
            flash_gate(self, and_g, GOLD if c_val else DIM)
            travel(self, wc, c_val, rt=0.85, badge=badges["c"], badge_at=0.5, badge_nudge=DOWN * 0.30)
            lp_c.set(self, c_val)
            if (a, b) == (1, 1):
                l1, l2 = "1 + 1 = 2, viết 10₂.", "Hai bit giống nhau nên S tắt; cả hai là 1 nên đèn nhớ C sáng."
            elif a != b:
                l1, l2 = f"{a} + {b} = 1.", "Hai bit khác nhau → XOR cho đèn S sáng, AND không nhớ."
            else:
                l1, l2 = "0 + 0 = 0.", "Cả hai tắt, hai đèn S và C đều tắt."
            t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
            t2 = Text(l2, font=FONT, font_size=22, color=GOLD)
            if t2.width > 7.6:
                t2.scale_to_fit_width(7.6)
            msg = VGroup(t1, t2).arrange(DOWN, buff=0.16).move_to([0, -4.55, 0])
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg
            self.wait(hold)
            clear_badges()
            reset_paths(self, *all_paths, rt=0.3)
            # reset lamps to 0 visually if needed — next set() will update
            if lp_s.value != 0:
                lp_s.set(self, 0, rt=0.2)
            if lp_c.value != 0:
                lp_c.set(self, 0, rt=0.2)

        # Four combinations, slow enough to follow
        simulate(0, 0, hold=18.0)
        simulate(0, 1, hold=22.0)
        simulate(1, 0, hold=22.0)
        simulate(1, 1, hold=32.0)

        # Tóm tắt ngắn SAU khi đã xem mạch chạy
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem từng trường hợp trên mạch.", size=28, color=DIM, y=2.4)
        r1 = para("Hai bit khác nhau  →  đèn S sáng.\nCả hai là 1      →  đèn nhớ C sáng.", size=30, color=WHITE, y=1.0)
        r2 = para("Viết gọn:   S = A ⊕ B,    C = A · B.", size=30, color=GOLD, y=-0.5)
        r3 = para("Không có nhớ vào, nên gọi là «nửa» bộ cộng.\nCột sau cần thêm Cin — đó là full adder.", size=26, color=DIM, y=-2.1)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(4.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(5.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_half_adder.txt")
