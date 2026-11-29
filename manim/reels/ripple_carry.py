"""Reel 9:16 — Bộ cộng lan truyền nhớ (ripple-carry) và phép trừ bù 2, bài 13-07."""
from circuit_lib import *
from common import *

def fa_sum(a, b, cin):
    return a ^ b ^ cin

def fa_cout(a, b, cin):
    return (a & b) | ((a ^ b) & cin)

def rca(a_bits, b_bits, c0=0):
    """a_bits, b_bits: LSB first. Trả (s_bits LSB first, carries including c0..cn)."""
    n = len(a_bits)
    s, carries = [], [c0]
    c = c0
    for i in range(n):
        si = fa_sum(a_bits[i], b_bits[i], c)
        c = fa_cout(a_bits[i], b_bits[i], c)
        s.append(si)
        carries.append(c)
    return s, carries

# 0101 + 0011 = 1000 (LSB first: 1010 + 1100)
s, c = rca([1, 0, 1, 0], [1, 1, 0, 0], 0)
assert s == [0, 0, 0, 1] and c == [0, 1, 1, 1, 0]
# 1011 + 0110 = 10001
s, c = rca([1, 1, 0, 1], [0, 1, 1, 0], 0)
assert s == [1, 0, 0, 0] and c[-1] == 1
# 5 - 3 via two's complement: 0101 + ~0011 + 1
s, c = rca([1, 0, 1, 0], [0, 0, 1, 1], 1)  # ~0011 LSB first = 0011? B=0011 LSB=[1,1,0,0], ~B=[0,0,1,1]
assert s == [0, 1, 0, 0] and c[-1] == 1  # 0010, C4=1


def fa_box(label="FA", w=2.35, h=0.95):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.10,
                         color=WHITE, stroke_width=2.8, fill_color=CELL, fill_opacity=1)
    t = Text(label, font=FONT, font_size=22, color=GOLD).move_to(r.get_center())
    g = VGroup(r, t)
    g.w, g.h = w, h
    return g


def bits_str(bits_msb):
    return "".join(str(b) for b in bits_msb)


class RippleCarry(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng lan truyền nhớ", 42, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Ripple-carry adder  ·  cộng n bit, nhớ chạy tuần tự", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(7.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ý tưởng", 48, GOLD))
        m.add("idea")
        t1 = para("Mỗi cột i làm đúng một phép\ncộng ba bit bằng một full adder:", size=30, color=WHITE, y=2.4)
        self.play(FadeIn(t1), run_time=0.5)
        self.wait(4.2)
        eq = para("(Si ,  C(i+1))  =  FA(Ai, Bi, Ci)", size=32, color=GOLD, y=0.9)
        self.play(FadeIn(eq), run_time=0.55)
        self.wait(6.5)
        t2 = para("C0 = 0 khi cộng không dấu.\nKết quả là n bit tổng S,\ncộng bit nhớ ra Cn.", size=30, color=DIM, y=-1.0)
        self.play(FadeIn(t2), run_time=0.5)
        self.wait(7.5)

        # 4-bit chain, LSB at bottom
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bốn full adder mắc nối tiếp", 36, GOLD))
        m.add("chain")
        boxes, a_labs, b_labs, s_labs, c_labs = [], [], [], [], []
        ys = [-2.55, -0.85, 0.85, 2.55]  # i = 0,1,2,3
        wires_c = []
        for i, y in enumerate(ys):
            box = fa_box(f"FA{i}").move_to([0.15, y, 0])
            al = Text(f"A{i}", font=FONT, font_size=22, color=WHITE).move_to([-3.35, y + 0.22, 0])
            bl = Text(f"B{i}", font=FONT, font_size=22, color=WHITE).move_to([-3.35, y - 0.22, 0])
            sl = Text(f"S{i}", font=FONT, font_size=22, color=BLUE).move_to([3.35, y, 0])
            boxes.append(box); a_labs.append(al); b_labs.append(bl); s_labs.append(sl)
        c0l = Text("C0 = 0", font=FONT, font_size=20, color=DIM).move_to([0.15, -3.45, 0])
        c4l = Text("C4", font=FONT, font_size=22, color=GOLD).move_to([0.15, 3.45, 0])
        # vertical carry wires
        carry_w = []
        carry_w.append(wire(c0l.get_top() + UP * 0.05, boxes[0].get_bottom() + DOWN * 0.02))
        for i in range(3):
            carry_w.append(wire(boxes[i].get_top() + UP * 0.02, boxes[i + 1].get_bottom() + DOWN * 0.02))
        carry_w.append(wire(boxes[3].get_top() + UP * 0.02, c4l.get_bottom() + DOWN * 0.05))
        in_w, out_w = [], []
        for i, y in enumerate(ys):
            in_w.append(wire(a_labs[i].get_right() + RIGHT * 0.08, boxes[i].get_left() + LEFT * 0.0 + UP * 0.22))
            in_w.append(wire(b_labs[i].get_right() + RIGHT * 0.08, boxes[i].get_left() + LEFT * 0.0 + DOWN * 0.22))
            out_w.append(wire(boxes[i].get_right(), s_labs[i].get_left() - RIGHT * 0.08))

        note_lsb = para("Bit thấp ở dưới. Nhớ đi từ dưới lên.", size=24, color=DIM, y=-4.25)
        # reveal bottom-up
        self.play(FadeIn(c0l), FadeIn(note_lsb), run_time=0.5)
        self.wait(2.0)
        for i in range(4):
            mobs = [boxes[i], a_labs[i], b_labs[i], s_labs[i], in_w[2 * i], in_w[2 * i + 1], out_w[i], carry_w[i]]
            self.play(*[FadeIn(x) if not isinstance(x, (Line, VMobject)) or True else Create(x) for x in [boxes[i], a_labs[i], b_labs[i], s_labs[i]]],
                      Create(in_w[2 * i]), Create(in_w[2 * i + 1]), Create(out_w[i]), Create(carry_w[i]),
                      run_time=0.7)
            self.wait(1.8)
        self.play(Create(carry_w[4]), FadeIn(c4l), run_time=0.5)
        self.wait(8.0)
        chain = VGroup(*boxes, *a_labs, *b_labs, *s_labs, *in_w, *out_w, *carry_w, c0l, c4l, note_lsb)

        # Walk 1011 + 0110
        A, B = [1, 1, 0, 1], [0, 1, 1, 0]  # LSB first; 1011 and 0110
        s_bits, carries = rca(A, B, 0)
        c = swap_cap(self, c, cap("Cộng 1011₂ + 0110₂  (11 + 6)", 34, GOLD))
        m.add("ex_add")
        hint = para("11 + 6 = 17  =  10001₂", size=28, color=GOLD, y=-4.25)
        self.play(ReplacementTransform(note_lsb, hint), run_time=0.4)
        # show A,B values
        aval, bval = [], []
        for i in range(4):
            av = bit_label(A[i], 20).next_to(a_labs[i], UP, buff=0.06)
            bv = bit_label(B[i], 20).next_to(b_labs[i], DOWN, buff=0.06)
            aval.append(av); bval.append(bv)
        self.play(*[FadeIn(x) for x in aval + bval], run_time=0.5)
        self.wait(4.0)
        sval, cval = [None] * 4, []
        # C0
        self.play(carry_w[0].animate.set_color(bit_color(0)), run_time=0.4)
        cval.append(VGroup())  # C0 already written on the label
        for i in range(4):
            self.play(
                in_w[2 * i].animate.set_color(bit_color(A[i])),
                in_w[2 * i + 1].animate.set_color(bit_color(B[i])),
                run_time=0.35,
            )
            sv = bit_label(s_bits[i], 24).next_to(s_labs[i], UP, buff=0.08)
            self.play(out_w[i].animate.set_color(bit_color(s_bits[i])), FadeIn(sv), run_time=0.4)
            sval[i] = sv
            # next carry
            self.play(carry_w[i + 1].animate.set_color(bit_color(carries[i + 1])), run_time=0.4)
            if i < 3:
                cv = Text(f"C{i+1}={carries[i+1]}", font=FONT, font_size=16, color=bit_color(carries[i + 1]))
                cv.next_to(carry_w[i + 1], RIGHT, buff=0.08)
            else:
                cv = bit_label(carries[4], 22).next_to(c4l, RIGHT, buff=0.18)
            self.play(FadeIn(cv), run_time=0.3)
            cval.append(cv)
            self.wait(4.0)
        res = para(f"C4 S3 S2 S1 S0  =  {carries[4]}{s_bits[3]}{s_bits[2]}{s_bits[1]}{s_bits[0]}₂  =  17", size=26, color=GOLD, y=-4.25)
        self.play(ReplacementTransform(hint, res), run_time=0.45)
        self.wait(9.0)

        # Delay
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Độ trễ: nhớ phải «chạy bộ»", 36, GOLD))
        m.add("delay")
        d1 = para("Bit nhớ đi tuần tự qua từng tầng.\nTầng i phải chờ Ci từ tầng i − 1.", size=30, color=WHITE, y=2.2)
        self.play(FadeIn(d1), run_time=0.5)
        self.wait(6.0)
        d2 = para("t_RCA  ≈  n  ·  t_FA", size=40, color=GOLD, y=0.6)
        self.play(FadeIn(d2), run_time=0.55)
        self.wait(6.5)
        d3 = para("Với n = 64, độ trễ trở nên đáng kể.\nĐó là lý do có carry lookahead:\ntính trước các bit nhớ, không chờ lan từng bậc.", size=28, color=DIM, y=-1.3)
        self.play(FadeIn(d3), run_time=0.5)
        self.wait(9.5)

        # Subtraction
        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Phép trừ nhờ số bù 2", 40, GOLD))
        m.add("sub")
        s1 = para("Muốn tính A − B, không cần mạch trừ riêng.", size=30, color=WHITE, y=2.6)
        self.play(FadeIn(s1), run_time=0.5)
        self.wait(5.0)
        s2 = para("A − B  =  A  +  ~B  +  1", size=36, color=GOLD, y=1.4)
        self.play(FadeIn(s2), run_time=0.55)
        self.wait(6.0)
        s3 = para("Đảo từng bit của B (cổng NOT, hoặc XOR với 1)\nvà đặt C0 = 1. Cùng một bộ cộng.", size=28, color=WHITE, y=0.1)
        self.play(FadeIn(s3), run_time=0.5)
        self.wait(7.0)

        # 5 - 3
        s4 = para("Ví dụ:  5 − 3.    A = 0101₂,  B = 0011₂.", size=28, color=DIM, y=-1.3)
        self.play(FadeIn(s4), run_time=0.45)
        self.wait(4.5)
        s5 = para("~B = 1100₂,  C0 = 1.", size=30, color=BLUE, y=-2.15)
        self.play(FadeIn(s5), run_time=0.45)
        self.wait(5.0)
        # show addition result
        s_sub, c_sub = rca([1, 0, 1, 0], [0, 0, 1, 1], 1)
        s6 = para(f"0101 + 1100 + 1  =  {c_sub[4]}{s_sub[3]}{s_sub[2]}{s_sub[1]}{s_sub[0]}₂.\nLấy 4 bit thấp: 0010₂ = 2.  Đúng 5 − 3.", size=28, color=GOLD, y=-3.35)
        self.play(FadeIn(s6), run_time=0.5)
        self.wait(10.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("n full adder mắc nối tiếp.\nNhớ lan từ bit thấp đến bit cao, độ trễ tỉ lệ n.", size=28, color=WHITE, y=1.6)
        r2 = para("Cột 0 có thể dùng half adder vì C0 = 0.\nMuốn trừ: đảo B, đặt C0 = 1 — cùng bộ cộng.", size=28, color=WHITE, y=-0.3)
        r3 = para("Để nhanh hơn khi n lớn, ta tính trước nhớ\nbằng carry lookahead.", size=28, color=GOLD, y=-2.2)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(6.5)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(7.0)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(12.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_ripple_carry.txt")
