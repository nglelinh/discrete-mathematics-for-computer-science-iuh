"""Reel 9:16 — Bộ chọn kênh MUX 2-to-1, bài 13-07."""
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
        c = cap("Bộ chọn kênh 2-to-1", 42, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Multiplexer  ·  Y = I0 S̄ + I1 S", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(8.2)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Ý tưởng", 48, GOLD))
        m.add("idea")
        t1 = para("MUX 2-to-1 chọn một trong hai\ntín hiệu I0, I1, đưa ra ngõ Y.", size=30, color=WHITE, y=2.3)
        self.play(FadeIn(t1), run_time=0.5)
        self.wait(7.0)
        t2 = para("Bit điều khiển S quyết định đường nào được chọn.", size=28, color=GOLD, y=0.6)
        self.play(FadeIn(t2), run_time=0.5)
        self.wait(5.5)
        t3 = para("S = 0  →  Y = I0\nS = 1  →  Y = I1", size=34, color=WHITE, y=-1.15)
        self.play(FadeIn(t3), run_time=0.55)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Biểu thức Boole", 40, GOLD))
        m.add("expr")
        e = para("Y  =  I0 · S̄  +  I1 · S", size=36, color=GOLD, y=2.4)
        self.play(FadeIn(e), run_time=0.55)
        self.wait(7.0)
        e2 = para("Khi S = 0, S̄ = 1: chỉ số hạng I0 còn lại.\nKhi S = 1, S̄ = 0: chỉ số hạng I1 còn lại.", size=28, color=WHITE, y=0.6)
        self.play(FadeIn(e2), run_time=0.5)
        self.wait(8.5)
        e3 = para("Đó chính là câu if–else ở mức phần cứng:\nY = S ? I1 : I0.", size=28, color=DIM, y=-1.4)
        self.play(FadeIn(e3), run_time=0.5)
        self.wait(8.0)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Bảng chân trị", 42, GOLD))
        m.add("truth")
        tbl = truth_table(
            ["S", "Y"],
            [["0", "I0"], ["1", "I1"]],
            col_w=1.3, row_h=0.7, font_size=32,
        )
        tbl.move_to([0, 1.4, 0])
        self.play(FadeIn(tbl), run_time=0.6)
        self.wait(4.0)
        h0 = highlight_row(tbl, 0, GOLD)
        n0 = para("S = 0: ngõ ra sao chép I0.", size=28, color=GOLD, y=-0.85)
        self.play(Create(h0), FadeIn(n0), run_time=0.5)
        self.wait(5.0)
        self.play(FadeOut(h0), FadeOut(n0), run_time=0.35)
        h1 = highlight_row(tbl, 1, GOLD)
        n1 = para("S = 1: ngõ ra sao chép I1.", size=28, color=GOLD, y=-0.85)
        self.play(Create(h1), FadeIn(n1), run_time=0.5)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Sơ đồ cổng", 44, GOLD))
        m.add("diagram")
        # I0 -- AND0 --\
        #  ~S --/        OR -- Y
        # I1 -- AND1 --/
        #  S  --/
        and0 = and_gate(h=1.05).move_to([0.15, 1.95, 0])
        and1 = and_gate(h=1.05).move_to([0.15, -0.55, 0])
        org = or_gate(h=1.2).move_to([2.35, 0.70, 0])
        nt = not_gate(h=0.72).move_to([-1.85, 1.45, 0])
        i0 = io_pin("I0", 28).move_to([-3.7, 2.35, 0])
        i1 = io_pin("I1", 28).move_to([-3.7, -0.15, 0])
        sl = io_pin("S", 28).move_to([-3.7, -1.95, 0])
        yl = io_pin("Y", 30, BLUE).move_to([3.7, 0.70, 0])
        s_bus_x = -2.85
        s_split = [s_bus_x, sl.get_y(), 0]
        w_s_h = wire(sl.get_right(), s_split)
        w_s_up = wire(s_split, [s_bus_x, nt.get_y(), 0])
        w_s_not = wire([s_bus_x, nt.get_y(), 0], gate_in(nt, 0, 1))
        w_not_and = elbow(gate_out(nt), gate_in(and0, 1, 2), mid_x=-0.85)
        w_s_and1 = elbow(s_split, gate_in(and1, 1, 2), mid_x=-0.85)
        w_i0 = elbow(i0.get_right(), gate_in(and0, 0, 2), mid_x=-0.85)
        w_i1 = elbow(i1.get_right(), gate_in(and1, 0, 2), mid_x=-0.85)
        w_a0 = elbow(gate_out(and0), gate_in(org, 0, 2), mid_x=1.35)
        w_a1 = elbow(gate_out(and1), gate_in(org, 1, 2), mid_x=1.35)
        w_y = wire(gate_out(org), yl.get_left())
        jdot = Dot(s_split, radius=0.07, color=WHITE)
        self.play(FadeIn(i0), FadeIn(i1), FadeIn(sl), FadeIn(yl), run_time=0.5)
        self.play(FadeIn(nt), FadeIn(and0), FadeIn(and1), FadeIn(org), run_time=0.6)
        self.play(
            FadeIn(VGroup(w_s_h, w_s_up, w_s_not, w_not_and,
                          w_s_and1, w_i0, w_i1, w_a0, w_a1, w_y, jdot)),
            run_time=0.8,
        )
        self.wait(12.0)
        capd = para("AND trên: I0 và không S.\nAND dưới: I1 và S.  OR cho ra Y.", size=24, color=DIM, y=-3.35)
        self.play(FadeIn(capd), run_time=0.4)
        self.wait(8.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Thử I0 = 0, I1 = 1", 36, GOLD))
        m.add("example")
        ex = para("Giữ I0 = 0, I1 = 1, chỉ đổi S.", size=28, color=WHITE, y=2.7)
        self.play(FadeIn(ex), run_time=0.45)
        self.wait(4.0)
        s0 = para("S = 0  →  Y = I0 = 0", size=34, color=GOLD, y=1.15)
        self.play(FadeIn(s0), run_time=0.5)
        self.wait(5.5)
        s1 = para("S = 1  →  Y = I1 = 1", size=34, color=GOLD, y=-0.15)
        self.play(FadeIn(s1), run_time=0.5)
        self.wait(5.5)
        s2 = para("Đầu ra bám đúng ngõ được chọn.\nKhông lưu trạng thái — mạch tổ hợp.", size=28, color=DIM, y=-1.8)
        self.play(FadeIn(s2), run_time=0.45)
        self.wait(6.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Vai trò trong ALU", 40, GOLD))
        m.add("alu")
        a1 = para("Trong ALU, nhiều phép toán chạy song song:\ncộng, AND, OR…", size=28, color=WHITE, y=2.2)
        self.play(FadeIn(a1), run_time=0.5)
        self.wait(5.5)
        a2 = para("MUX chọn kết quả nào được đưa ra,\ntheo mã lệnh — các bit chọn chính là opcode.", size=28, color=WHITE, y=0.35)
        self.play(FadeIn(a2), run_time=0.5)
        self.wait(7.0)
        a3 = para("Tổng quát: MUX 2^k-to-1 dùng k bit chọn.\nMột MUX 2^n-to-1 còn cài được\nbất kỳ hàm Boole n biến — ý tưởng LUT của FPGA.", size=26, color=GOLD, y=-1.7)
        self.play(FadeIn(a3), run_time=0.55)
        self.wait(10.5)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r1 = para("Y = I0 S̄ + I1 S.\nS = 0 lấy I0, S = 1 lấy I1.", size=28, color=WHITE, y=1.9)
        r2 = para("Hai AND, một NOT, một OR.\nĐúng vai trò if–else ở phần cứng.", size=28, color=WHITE, y=0.1)
        r3 = para("Trong ALU, opcode chính là bit chọn của MUX.", size=28, color=GOLD, y=-1.7)
        self.play(FadeIn(r1), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r2), run_time=0.5)
        self.wait(5.5)
        self.play(FadeIn(r3), run_time=0.5)
        self.wait(9.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_mux.txt")
