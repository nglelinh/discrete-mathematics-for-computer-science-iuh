"""Reel 9:16 — Bộ cộng đầy đủ (full adder), bài 13-07. Không tiếng; lời dẫn ở vo_scripts_full_adder.py."""
from circuit_lib import *
from common import *

def fa_sum(a, b, cin):
    return a ^ b ^ cin

def fa_cout(a, b, cin):
    return (a & b) | (a & cin) | (b & cin)

for i in range(8):
    a, b, cin = (i >> 2) & 1, (i >> 1) & 1, i & 1
    s, c = fa_sum(a, b, cin), fa_cout(a, b, cin)
    assert 2 * c + s == a + b + cin
    assert c == ((a & b) | ((a ^ b) & cin))


def ha_box(label="HA", w=1.7, h=1.35):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12,
                         color=WHITE, stroke_width=3, fill_color=CELL, fill_opacity=1)
    t = Text(label, font=FONT, font_size=26, color=GOLD)
    t.move_to(r.get_center() + UP * 0.28)
    sub = Text("XOR + AND", font=FONT, font_size=16, color=DIM)
    sub.move_to(r.get_center() + DOWN * 0.28)
    g = VGroup(r, t, sub)
    g.w, g.h = w, h
    return g


class FullAdder(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng đầy đủ", 48, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Full adder  ·  cộng ba bit A, B và nhớ vào", size=28, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(5.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Vì sao nửa bộ cộng chưa đủ?", 36, GOLD))
        m.add("why")
        q = para("Khi cộng hai số nhiều bit,\nmỗi cột phải cộng ba thứ:", size=32, color=WHITE, y=2.4)
        self.play(FadeIn(q), run_time=0.5)
        self.wait(2.2)
        items = VGroup(
            para("bit A của cột đó,", size=32, color=BLUE, y=1.1),
            para("bit B của cột đó,", size=32, color=BLUE, y=0.25),
            para("và bit nhớ Cin từ cột bên phải.", size=32, color=GOLD, y=-0.7),
        )
        for p in items:
            self.play(FadeIn(p, shift=UP * 0.1), run_time=0.45)
            self.wait(2.6)
        need = para("Khối làm việc đó gọi là full adder.", size=30, color=WHITE, y=-2.2)
        self.play(FadeIn(need), run_time=0.5)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Hệ thức số học", 44, GOLD))
        m.add("arith")
        eq = para("A + B + Cin  =  2·Cout  +  S", size=38, color=WHITE, y=2.0)
        self.play(FadeIn(eq), run_time=0.6)
        self.wait(5.0)
        note = para("S là bit tổng (modulo 2).\nCout là bit nhớ ra, bằng 1\nkhi có ít nhất hai bit đầu vào bằng 1.", size=30, color=DIM, y=-0.3)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(7.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bảng chân trị, 8 hàng", 42, GOLD))
        m.add("truth_table")
        headers = ["A", "B", "Cin", "Cout", "S", "Tổng"]
        data = []
        for i in range(8):
            a, b, cin = (i >> 2) & 1, (i >> 1) & 1, i & 1
            s, co = fa_sum(a, b, cin), fa_cout(a, b, cin)
            data.append([str(a), str(b), str(cin), str(co), str(s), str(a + b + cin)])
        tbl = truth_table(headers, data, col_w=0.95, row_h=0.48, font_size=24)
        tbl.move_to([0, 0.35, 0])
        self.play(FadeIn(tbl), run_time=0.7)
        self.wait(2.0)
        # highlight a few rows
        for idx, msg in (
            (0, "0 + 0 + 0 = 0"),
            (3, "0 + 1 + 1 = 2,  viết 10₂"),
            (7, "1 + 1 + 1 = 3,  viết 11₂"),
        ):
            hl = highlight_row(tbl, idx)
            lab = para(msg, size=30, color=GOLD, y=-3.15)
            self.play(FadeIn(hl), FadeIn(lab), run_time=0.45)
            self.wait(4.6)
            self.play(FadeOut(hl), FadeOut(lab), run_time=0.3)
        self.wait(4.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Biểu thức Boole", 46, GOLD))
        m.add("expr")
        e1 = bexpr("S = A ⊕ B ⊕ Cin", size=38, color=BLUE)
        e1.move_to([0, 2.3, 0])
        n1 = para("XOR ba ngõ: tổng theo modulo 2.", size=28, color=DIM, y=1.4)
        self.play(FadeIn(e1), FadeIn(n1), run_time=0.55)
        self.wait(6.5)
        e2 = bexpr("Cout = AB + A Cin + B Cin", size=34, color=GOLD)
        fitw(e2, 7.8)
        e2.move_to([0, 0.15, 0])
        n2 = para("Hàm đa số: Cout = 1 khi ít nhất hai bit bằng 1.", size=28, color=DIM, y=-0.75)
        self.play(FadeIn(e2), FadeIn(n2), run_time=0.55)
        self.wait(7.0)
        e3 = bexpr("Cout = AB + (A ⊕ B) Cin", size=34, color=WHITE)
        fitw(e3, 7.8)
        e3.move_to([0, -2.0, 0])
        n3 = para("Cách viết này thuận khi ghép từ hai half adder.", size=28, color=DIM, y=-2.9)
        self.play(FadeIn(e3), FadeIn(n3), run_time=0.55)
        self.wait(8.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ghép từ hai bộ nửa cộng", 38, GOLD))
        m.add("compose")
        steps = VGroup(
            para("Bước 1.  HA1 nhận A, B\n→  S1 = A ⊕ B,    C1 = AB.", size=30, color=WHITE, y=2.2),
            para("Bước 2.  HA2 nhận S1 và Cin\n→  S = S1 ⊕ Cin,    C2 = S1 · Cin.", size=30, color=WHITE, y=0.4),
            para("Bước 3.  Cout = C1 + C2\n(một cổng OR).", size=30, color=WHITE, y=-1.4),
        )
        for p in steps:
            self.play(FadeIn(p, shift=UP * 0.1), run_time=0.5)
            self.wait(5.0)
        self.wait(4.0)

        # Diagram
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ khối", 46, GOLD))
        m.add("diagram")
        ha1 = ha_box("HA1").move_to([-1.55, 1.55, 0])
        ha2 = ha_box("HA2").move_to([1.55, 1.55, 0])
        org = or_gate(h=1.05).move_to([0.15, -2.05, 0])
        or_tag = Text("OR", font=FONT, font_size=18, color=DIM).next_to(org, DOWN, buff=0.1)

        a_lab = Text("A", font=FONT, font_size=28, color=WHITE).move_to([-3.5, 2.05, 0])
        b_lab = Text("B", font=FONT, font_size=28, color=WHITE).move_to([-3.5, 1.05, 0])
        cin_lab = Text("Cin", font=FONT, font_size=26, color=WHITE).move_to([-3.5, -0.15, 0])
        s_lab = Text("S", font=FONT, font_size=30, color=BLUE).move_to([3.5, 1.85, 0])
        co_lab = Text("Cout", font=FONT, font_size=26, color=GOLD).move_to([3.5, -2.05, 0])

        # ports
        ha1_in_a = ha1.get_left() + UP * 0.35
        ha1_in_b = ha1.get_left() + DOWN * 0.35
        ha1_s = ha1.get_right() + UP * 0.28
        ha1_c = ha1.get_right() + DOWN * 0.28
        ha2_in_s = ha2.get_left() + UP * 0.28
        ha2_in_c = ha2.get_left() + DOWN * 0.28
        ha2_s = ha2.get_right() + UP * 0.28
        ha2_c = ha2.get_right() + DOWN * 0.28
        or_in1 = gate_in(org, 0)
        or_in2 = gate_in(org, 1)

        w_a = wire(a_lab.get_right() + RIGHT * 0.1, ha1_in_a)
        w_b = wire(b_lab.get_right() + RIGHT * 0.1, ha1_in_b)
        w_s1 = wire(ha1_s, ha2_in_s)
        # Cin goes to HA2 lower input, with a drop
        w_cin = elbow(cin_lab.get_right() + RIGHT * 0.1, ha2_in_c, mid_x=-0.15)
        w_s = wire(ha2_s, s_lab.get_left() - RIGHT * 0.1)
        w_c1 = elbow(ha1_c, or_in1, mid_x=-0.85)
        w_c2 = elbow(ha2_c, or_in2, mid_x=1.15)
        w_co = wire(gate_out(org), co_lab.get_left() - RIGHT * 0.1)
        s1_lab = Text("S1", font=FONT, font_size=18, color=DIM).next_to(w_s1, UP, buff=0.06)
        c1_lab = Text("C1", font=FONT, font_size=18, color=DIM).move_to([-1.05, -0.55, 0])
        c2_lab = Text("C2", font=FONT, font_size=18, color=DIM).move_to([1.35, -0.55, 0])

        self.play(FadeIn(a_lab), FadeIn(b_lab), FadeIn(ha1), Create(w_a), Create(w_b), run_time=0.8)
        self.wait(3.2)
        self.play(FadeIn(cin_lab), FadeIn(ha2), Create(w_s1), Create(w_cin), FadeIn(s1_lab), run_time=0.8)
        self.wait(3.5)
        self.play(Create(w_s), FadeIn(s_lab), run_time=0.5)
        self.wait(2.8)
        self.play(FadeIn(org), FadeIn(or_tag), Create(w_c1), Create(w_c2), Create(w_co),
                  FadeIn(c1_lab), FadeIn(c2_lab), FadeIn(co_lab), run_time=0.9)
        self.wait(8.0)

        def run_ex(av, bv, cv, hold=7.5, cap_text=None):
            s, co = fa_sum(av, bv, cv), fa_cout(av, bv, cv)
            s1, c1 = av ^ bv, av & bv
            c2 = s1 & cv
            labs = VGroup(
                bit_label(av, 24).next_to(a_lab, UP, buff=0.08),
                bit_label(bv, 24).next_to(b_lab, DOWN, buff=0.08),
                bit_label(cv, 24).next_to(cin_lab, DOWN, buff=0.08),
            )
            self.play(FadeIn(labs), run_time=0.4)
            self.play(
                w_a.animate.set_color(bit_color(av)),
                w_b.animate.set_color(bit_color(bv)),
                run_time=0.4,
            )
            self.play(w_s1.animate.set_color(bit_color(s1)), run_time=0.4)
            self.play(w_cin.animate.set_color(bit_color(cv)), run_time=0.35)
            sl = bit_label(s, 28).next_to(s_lab, UP, buff=0.08)
            self.play(w_s.animate.set_color(bit_color(s)), FadeIn(sl), run_time=0.4)
            self.play(
                w_c1.animate.set_color(bit_color(c1)),
                w_c2.animate.set_color(bit_color(c2)),
                run_time=0.4,
            )
            col = bit_label(co, 26).next_to(co_lab, DOWN, buff=0.08)
            self.play(w_co.animate.set_color(bit_color(co)), FadeIn(col), run_time=0.4)
            rec = para(f"Cout S  =  {co}{s}₂   (bằng {av + bv + cv})", size=30, color=GOLD, y=-3.55)
            self.play(FadeIn(rec), run_time=0.4)
            self.wait(hold)
            self.play(
                FadeOut(labs), FadeOut(sl), FadeOut(col), FadeOut(rec),
                w_a.animate.set_color(DIM), w_b.animate.set_color(DIM),
                w_s1.animate.set_color(DIM), w_cin.animate.set_color(DIM),
                w_s.animate.set_color(DIM), w_c1.animate.set_color(DIM),
                w_c2.animate.set_color(DIM), w_co.animate.set_color(DIM),
                run_time=0.4,
            )

        c = swap_cap(self, c, cap("Thử A = 1, B = 0, Cin = 1", 36, GOLD))
        m.add("ex_101")
        run_ex(1, 0, 1, hold=11.0)

        c = swap_cap(self, c, cap("Thử A = 1, B = 1, Cin = 1", 36, GOLD))
        m.add("ex_111")
        run_ex(1, 1, 1, hold=12.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        e1 = bexpr("S = A ⊕ B ⊕ Cin", size=36, color=BLUE).move_to([0, 2.0, 0])
        e2 = bexpr("Cout = AB + (A ⊕ B) Cin", size=32, color=GOLD)
        fitw(e2, 7.8)
        e2.move_to([0, 0.7, 0])
        end = para("Hai half adder và một cổng OR\ncho ra khối sẽ được mắc nối tiếp\ntrong bộ cộng lan truyền nhớ.", size=28, color=DIM, y=-1.3)
        self.play(FadeIn(e1), run_time=0.5)
        self.wait(4.0)
        self.play(FadeIn(e2), run_time=0.5)
        self.wait(5.0)
        self.play(FadeIn(end), run_time=0.5)
        self.wait(12.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_full_adder.txt")
