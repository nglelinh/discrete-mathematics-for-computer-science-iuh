"""Reel 9:16 — Bộ nửa cộng (half adder), bài 13-07. Không tiếng; lời dẫn ở vo_scripts_half_adder.py."""
from circuit_lib import *
from common import *

# Kiểm tra mọi hàng trong bảng chân trị
def ha_sum(a, b):
    return a ^ b

def ha_carry(a, b):
    return a & b

for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
    s, c = ha_sum(a, b), ha_carry(a, b)
    assert 2 * c + s == a + b
    assert s == (a + b) % 2 and c == (a + b) // 2
assert ha_sum(1, 1) == 0 and ha_carry(1, 1) == 1


class HalfAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ nửa cộng", 48, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Half adder  ·  cộng hai bit, không có nhớ vào", size=28, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(3.6)

        # Hook: 1 + 1 = 10₂
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Một phép cộng hai bit", 42, GOLD))
        m.add("hook")
        eq1 = para("1  +  1  =  2", size=52, color=WHITE, y=2.4)
        self.play(FadeIn(eq1), run_time=0.6)
        self.wait(2.8)
        eq2 = para("2 viết bằng nhị phân là  10", size=36, color=GOLD, y=1.2)
        self.play(FadeIn(eq2), run_time=0.5)
        self.wait(3.6)
        note = para("Cần hai bit kết quả:\nbit tổng S  và  bit nhớ C.", size=32, color=WHITE, y=-0.5)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(4.0)
        why = para("Mạch không nhớ trạng thái.\nĐầu ra chỉ phụ thuộc đầu vào lúc đó.", size=28, color=DIM, y=-2.4)
        self.play(FadeIn(why), run_time=0.5)
        self.wait(4.2)

        # Definition
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Định nghĩa", 46, GOLD))
        m.add("definition")
        defn = para("A + B  =  2·C  +  S", size=44, color=WHITE, y=2.6)
        self.play(FadeIn(defn), run_time=0.6)
        self.wait(3.2)
        bits = VGroup(
            para("S  —  bit tổng  (sum)", size=32, color=BLUE, y=1.2),
            para("C  —  bit nhớ  (carry)", size=32, color=GOLD, y=0.3),
            para("A, B  ∈  {0, 1},  không có nhớ vào.", size=30, color=DIM, y=-0.8),
        )
        for p in bits:
            self.play(FadeIn(p, shift=UP * 0.1), run_time=0.45)
            self.wait(2.0)
        self.wait(3.0)

        # Truth table
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bảng chân trị", 46, GOLD))
        m.add("truth_table")
        headers = ["A", "B", "S", "C", "A+B"]
        data = [
            ["0", "0", "0", "0", "0"],
            ["0", "1", "1", "0", "1"],
            ["1", "0", "1", "0", "1"],
            ["1", "1", "0", "1", "10₂"],
        ]
        tbl = truth_table(headers, data, col_w=1.15, row_h=0.62, font_size=28)
        tbl.move_to([0, 0.6, 0])
        # show header first, then rows
        self.play(FadeIn(tbl[0]), FadeIn(VGroup(*tbl[1][:5])), run_time=0.6)
        self.wait(1.0)
        meanings = [
            "0 + 0 = 0",
            "0 + 1 = 1",
            "1 + 0 = 1",
            "1 + 1 = 2, viết 10₂",
        ]
        mean_t = para("", size=30, color=DIM, y=-2.6)
        for i, msg in enumerate(meanings):
            row_mobs = VGroup(*tbl[1][5 + i * 5: 10 + i * 5])
            hl = highlight_row(tbl, i)
            new_mean = para(msg, size=32, color=GOLD, y=-2.6)
            self.play(FadeIn(row_mobs), FadeIn(hl), ReplacementTransform(mean_t, new_mean), run_time=0.55)
            mean_t = new_mean
            self.wait(2.7)
            self.play(FadeOut(hl), run_time=0.3)
        self.wait(3.4)

        # Boolean S
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bit tổng S", 46, GOLD))
        m.add("expr_s")
        tbl = truth_table(headers, data, col_w=1.15, row_h=0.62, font_size=28).move_to([0, 1.7, 0])
        self.play(FadeIn(tbl), run_time=0.5)
        h1 = highlight_row(tbl, 1)
        h2 = highlight_row(tbl, 2)
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.45)
        msg = para("S = 1 khi A và B khác nhau.", size=32, color=WHITE, y=-0.7)
        self.play(FadeIn(msg), run_time=0.45)
        self.wait(3.6)
        expr = bexpr("S = A ⊕ B = ~A B + A ~B", size=36, color=GOLD)
        fitw(expr, 7.8)
        expr.move_to([0, -1.9, 0])
        xor_name = para("Đó chính là cổng XOR.", size=30, color=BLUE, y=-3.05)
        self.play(FadeIn(expr), FadeIn(xor_name), run_time=0.6)
        self.wait(8.0)

        # Boolean C
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bit nhớ C", 46, GOLD))
        m.add("expr_c")
        tbl = truth_table(headers, data, col_w=1.15, row_h=0.62, font_size=28).move_to([0, 1.7, 0])
        self.play(FadeIn(tbl), run_time=0.5)
        h = highlight_row(tbl, 3)
        self.play(FadeIn(h), run_time=0.45)
        msg = para("C = 1 chỉ khi cả hai bit bằng 1.", size=32, color=WHITE, y=-0.7)
        self.play(FadeIn(msg), run_time=0.45)
        self.wait(3.6)
        expr = bexpr("C = A · B", size=40, color=GOLD).move_to([0, -1.9, 0])
        and_name = para("Đó chính là cổng AND.", size=30, color=BLUE, y=-3.05)
        self.play(FadeIn(expr), FadeIn(and_name), run_time=0.6)
        self.wait(8.0)

        # Build diagram
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ cổng, dựng từng bước", 38, GOLD))
        m.add("diagram")
        xor_g = xor_gate(h=1.25).move_to([1.15, 1.35, 0])
        and_g = and_gate(h=1.25).move_to([1.15, -1.45, 0])
        xor_tag = Text("XOR", font=FONT, font_size=20, color=DIM).next_to(xor_g, DOWN, buff=0.12)
        and_tag = Text("AND", font=FONT, font_size=20, color=DIM).next_to(and_g, DOWN, buff=0.12)

        a_lab = Text("A", font=FONT, font_size=34, color=WHITE).move_to([-3.35, 1.35, 0])
        b_lab = Text("B", font=FONT, font_size=34, color=WHITE).move_to([-3.35, -1.45, 0])
        s_lab = Text("S", font=FONT, font_size=34, color=BLUE).move_to([3.45, 1.35, 0])
        c_lab = Text("C", font=FONT, font_size=34, color=GOLD).move_to([3.45, -1.45, 0])

        xor_in_a = gate_in(xor_g, 0)
        xor_in_b = gate_in(xor_g, 1)
        and_in_a = gate_in(and_g, 0)
        and_in_b = gate_in(and_g, 1)

        # split points on the left vertical bus
        branch_x = -1.20
        split_a = np.array([branch_x, 1.35, 0])
        split_b = np.array([branch_x, -1.45, 0])
        wa1 = wire(a_lab.get_right() + RIGHT * 0.15, split_a)
        wa_xor = elbow(split_a, xor_in_a, mid_x=branch_x)
        wa_and = elbow(split_a, and_in_a, mid_x=branch_x)
        wb1 = wire(b_lab.get_right() + RIGHT * 0.15, split_b)
        wb_xor = elbow(split_b, xor_in_b, mid_x=branch_x)
        wb_and = elbow(split_b, and_in_b, mid_x=branch_x)
        ws = wire(gate_out(xor_g) + RIGHT * 0.02, s_lab.get_left() - RIGHT * 0.15)
        wc = wire(gate_out(and_g) + RIGHT * 0.02, c_lab.get_left() - RIGHT * 0.15)
        dots = VGroup(
            Dot(split_a, radius=0.06, color=WHITE),
            Dot(split_b, radius=0.06, color=WHITE),
        )

        self.play(FadeIn(a_lab), FadeIn(b_lab), run_time=0.5)
        self.wait(2.0)
        self.play(Create(wa1), Create(wb1), run_time=0.6)
        self.wait(1.2)
        self.play(FadeIn(xor_g), FadeIn(xor_tag), run_time=0.6)
        self.play(Create(wa_xor), Create(wb_xor), Create(ws), FadeIn(s_lab), run_time=0.7)
        self.wait(3.2)
        self.play(FadeIn(and_g), FadeIn(and_tag), run_time=0.6)
        self.play(Create(wa_and), Create(wb_and), Create(wc), FadeIn(c_lab), FadeIn(dots), run_time=0.7)
        self.wait(4.0)
        recap = para("XOR cho S,  AND cho C.", size=30, color=DIM, y=-3.35)
        self.play(FadeIn(recap), run_time=0.4)
        self.wait(3.8)

        diagram = VGroup(
            xor_g, and_g, xor_tag, and_tag,
            a_lab, b_lab, s_lab, c_lab,
            wa1, wa_xor, wa_and, wb1, wb_xor, wb_and, ws, wc, dots, recap,
        )

        def run_example(a_val, b_val, hold=4.0, title_text=None):
            s_val, c_val = ha_sum(a_val, b_val), ha_carry(a_val, b_val)
            av = bit_label(a_val, 28).next_to(a_lab, UP, buff=0.12)
            bv = bit_label(b_val, 28).next_to(b_lab, DOWN, buff=0.12)
            self.play(FadeIn(av), FadeIn(bv), run_time=0.4)
            # color input wires
            self.play(
                wa1.animate.set_color(bit_color(a_val)),
                wa_xor.animate.set_color(bit_color(a_val)),
                wa_and.animate.set_color(bit_color(a_val)),
                wb1.animate.set_color(bit_color(b_val)),
                wb_xor.animate.set_color(bit_color(b_val)),
                wb_and.animate.set_color(bit_color(b_val)),
                run_time=0.5,
            )
            if a_val:
                pulse(self, wa_xor, rt=0.55)
            if b_val:
                pulse(self, wb_xor, rt=0.55)
            sv = bit_label(s_val, 32).next_to(s_lab, UP, buff=0.12)
            self.play(ws.animate.set_color(bit_color(s_val)), FadeIn(sv), run_time=0.45)
            if a_val:
                pulse(self, wa_and, rt=0.45)
            if b_val:
                pulse(self, wb_and, rt=0.45)
            cv = bit_label(c_val, 32).next_to(c_lab, DOWN, buff=0.12)
            self.play(wc.animate.set_color(bit_color(c_val)), FadeIn(cv), run_time=0.45)
            cs = para(f"CS  =  {c_val}{s_val}₂   (bằng {a_val + b_val})", size=32, color=GOLD, y=-4.15)
            self.play(FadeIn(cs), run_time=0.4)
            self.wait(hold)
            self.play(
                FadeOut(av), FadeOut(bv), FadeOut(sv), FadeOut(cv), FadeOut(cs),
                wa1.animate.set_color(DIM), wa_xor.animate.set_color(DIM), wa_and.animate.set_color(DIM),
                wb1.animate.set_color(DIM), wb_xor.animate.set_color(DIM), wb_and.animate.set_color(DIM),
                ws.animate.set_color(DIM), wc.animate.set_color(DIM),
                run_time=0.45,
            )
            return s_val, c_val

        # Example 0+1
        c = swap_cap(self, c, cap("Thử A = 0, B = 1", 42, GOLD))
        m.add("ex_01")
        run_example(0, 1, hold=8.5)

        # Example 1+1
        c = swap_cap(self, c, cap("Thử A = 1, B = 1", 42, GOLD))
        m.add("ex_11")
        run_example(1, 1, hold=9.5)

        # Why "half"
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Vì sao gọi là «nửa» bộ cộng?", 36, GOLD))
        m.add("why_half")
        pts = VGroup(
            para("Không có ngõ nhớ vào  Cin.", size=32, color=WHITE, y=2.2),
            para("Đủ để cộng hai bit độc lập,\nhoặc cột bit thấp nhất (Cin = 0).", size=30, color=WHITE, y=0.6),
            para("Chưa đủ cho các cột giữa\nkhi cộng hai số nhiều bit.", size=30, color=WHITE, y=-1.1),
            para("Các cột đó cần thêm bit nhớ\ntừ cột bên phải — đó là full adder.", size=30, color=GOLD, y=-2.8),
        )
        for p in pts:
            self.play(FadeIn(p, shift=UP * 0.1), run_time=0.5)
            self.wait(3.3)
        self.wait(5.5)

        # Recap
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        e1 = bexpr("S = A ⊕ B", size=42, color=BLUE)
        e2 = bexpr("C = A · B", size=42, color=GOLD)
        e1.move_to([0, 1.6, 0])
        e2.move_to([0, 0.3, 0])
        end = para("Bảng chân trị  →  biểu thức Boole  →  sơ đồ cổng.\nĐó là lối đi chung của mọi mạch tổ hợp trong bài này.", size=28, color=DIM, y=-1.6)
        self.play(FadeIn(e1), run_time=0.5)
        self.wait(2.8)
        self.play(FadeIn(e2), run_time=0.5)
        self.wait(3.5)
        self.play(FadeIn(end), run_time=0.5)
        self.wait(11.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_half_adder.txt")
