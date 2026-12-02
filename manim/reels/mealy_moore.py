"""Reel 9:16 - Máy Mealy và Moore: bộ phát hiện chuỗi con 01 trên 0101, độ dài đầu ra n và n+1, chuyển đổi hai chiều (18-06)."""
from glow_reel import *  # noqa: F401,F403

Y = 3.8
MEALY = {(0, "0"): (1, "0"), (0, "1"): (0, "0"), (1, "0"): (1, "0"), (1, "1"): (0, "1")}
MOORE_OUT = {0: "0", 1: "0", 2: "1"}
MOORE = {(0, "0"): 1, (0, "1"): 0, (1, "0"): 1, (1, "1"): 2, (2, "0"): 1, (2, "1"): 0}


def arc(a, b, ang):
    return CurvedArrow(np.array([a[0], a[1], 0.0]), np.array([b[0], b[1], 0.0]), angle=ang, stroke_width=2.6, color=DIM, tip_length=0.18)


def pts(a, n=12):
    return [a.point_from_proportion(t) for t in np.linspace(0, 1, n)]


class MealyMoore(GlowReel):
    REEL_TITLE = "Máy Mealy và máy Moore"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel máy Mealy, máy Moore và bộ phát hiện chuỗi con 01 (18-06)."

    def mealy(self):
        X = {0: -1.8, 1: 1.8}
        nd = {i: node(f"q{i}", [X[i], Y, 0], [CYAN, PEACH][i], r=0.4, size=24) for i in X}
        ar = {(0, "0"): arc((X[0] + 0.3, Y + 0.32), (X[1] - 0.3, Y + 0.32), -0.7),
              (1, "1"): arc((X[1] - 0.3, Y - 0.32), (X[0] + 0.3, Y - 0.32), -0.7),
              (0, "1"): arc((X[0] - 0.25, Y + 0.38), (X[0] + 0.25, Y + 0.38), -4.7),
              (1, "0"): arc((X[1] - 0.25, Y + 0.38), (X[1] + 0.25, Y + 0.38), -4.7)}
        lp = {(0, "0"): (0, 4.85), (1, "1"): (0, 2.75), (0, "1"): (X[0], 5.05), (1, "0"): (X[1], 5.05)}
        lb = {k: mono(f"{k[1]}/{MEALY[k][1]}", 22, GOLD).move_to([lp[k][0], lp[k][1], 0]) for k in ar}
        st = Arrow([-4.0, Y, 0], [X[0] - 0.42, Y, 0], buff=0, stroke_width=2.6, color=SOFT, tip_length=0.18)
        return nd, ar, lb, st

    def moore(self):
        X = {0: -3.0, 1: 0.0, 2: 3.0}
        nd = {i: node(f"q{i}", [X[i], Y, 0], [CYAN, PEACH, LIME][i], r=0.4, size=24) for i in X}
        tg = {i: mono(f"đầu ra {MOORE_OUT[i]}", 16, [CYAN, PEACH, LIME][i]).move_to([X[i], Y - 0.75, 0]) for i in X}
        ar = {(0, "0"): arc((X[0] + 0.3, Y + 0.32), (X[1] - 0.3, Y + 0.32), -0.8),
              (1, "1"): arc((X[1] + 0.3, Y + 0.32), (X[2] - 0.3, Y + 0.32), -0.8),
              (2, "0"): arc((X[2] - 0.3, Y - 0.32), (X[1] + 0.3, Y - 0.32), -0.8),
              (2, "1"): arc((X[2] + 0.1, Y - 0.4), (X[0] - 0.1, Y - 0.4), -1.3),
              (0, "1"): arc((X[0] - 0.25, Y + 0.38), (X[0] + 0.25, Y + 0.38), -4.7),
              (1, "0"): arc((X[1] - 0.25, Y + 0.38), (X[1] + 0.25, Y + 0.38), -4.7)}
        lp = {(0, "0"): (-1.5, 4.8), (1, "1"): (1.5, 4.8), (2, "0"): (1.5, 2.85), (2, "1"): (0, 2.0),
              (0, "1"): (X[0], 5.05), (1, "0"): (X[1], 5.05)}
        lb = {k: mono(k[1], 22, GOLD).move_to([lp[k][0], lp[k][1], 0]) for k in ar}
        st = Arrow([-4.2, Y, 0], [X[0] - 0.42, Y, 0], buff=0, stroke_width=2.6, color=SOFT, tip_length=0.18)
        return nd, ar, lb, tg, st

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        io = VGroup(VGroup(mono("vào :", 22, SOFT), *[cell(c, [0, 0, 0], w=0.6, h=0.6, color=CYAN, size=24) for c in "0101"]).arrange(RIGHT, buff=0.2),
                    VGroup(mono("ra  :", 22, SOFT), *[cell("?", [0, 0, 0], w=0.6, h=0.6, color=GOLD, size=24) for _ in "0101"]).arrange(RIGHT, buff=0.2)
                    ).arrange(DOWN, buff=0.4).move_to([0, 3.8, 0])
        q = VGroup(txt("Phát ra 1 ngay khi vừa nhận xong \"01\", còn lại phát ra 0.", 20, INK),
                   txt("Máy không chỉ gật đầu hay lắc đầu: nó nói.", 24, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 1.5, 0])
        self.beat("hook", "Ô-tô-mát có đầu ra: Moore và Mealy",
                  "Đến giờ ô-tô-mát chỉ trả lời nhận hay không nhận. Máy Moore và máy Mealy thì có đầu ra ở mỗi bước. Ví dụ bộ phát hiện: đọc chuỗi nhị phân, phát ra một ngay khi vừa nhận xong chuỗi không một, còn lại phát ra không. Hai kiểu máy cùng làm việc này, nhưng khác nhau ở chỗ đầu ra gắn vào đâu.",
                  FadeIn(io, lag_ratio=0.3))
        self.adv(2.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.5)
        self.later(io, q)

        # 2 ---- Mealy
        nd, ar, lb, st = self.mealy()
        mnote = txt("Mealy: đầu ra gắn trên cạnh,  nhãn  vào / ra", 20, INK).move_to([0, 1.8, 0])
        self.beat("mealy", "Mealy: đầu ra gắn trên cạnh (vào/ra)",
                  "Máy Mealy ghi đầu ra ngay trên cạnh, theo dạng vào gạch chéo ra. Bộ phát hiện chỉ cần hai trạng thái. Ở q không, đọc không thì sang q một, đọc một thì ở lại. Ở q một, đọc không thì ở lại, còn đọc một thì phát ra một và quay về q không.",
                  *[FadeIn(n) for n in nd.values()], FadeIn(st), title="Máy Mealy")
        for k in [(0, "0"), (0, "1"), (1, "0"), (1, "1")]:
            self.pen(pts(ar[k]), 0.8, GOLD, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.0, Create(ar[k]), FadeIn(lb[k]))
            self.adv(0.8)
        self.adv(1.0, FadeIn(mnote))
        self.pulse([1.8 - 0.0, Y - 0.32, 0], LIME, r=0.7)
        self.adv(1.5)
        mealy_graph = VGroup(*nd.values(), *ar.values(), *lb.values(), st)
        self.later(mnote)

        # 3 ---- chạy Mealy
        bits = VGroup(*[cell(c, [-1.35 + 0.9 * i, 1.9, 0], w=0.7, h=0.7, color=CYAN, size=26) for i, c in enumerate("0101")])
        outs = VGroup(*[cell("", [-1.35 + 0.9 * i, 0.95, 0], w=0.7, h=0.7, color=GOLD, size=26) for i in range(4)])
        lab_in, lab_out = mono("vào", 16, SOFT).move_to([-2.6, 1.9, 0]), mono("ra", 16, SOFT).move_to([-2.6, 0.95, 0])
        self.beat("runmealy", "Chạy Mealy trên 0101: đầu ra 0101",
                  "Chạy máy Mealy trên không một không một. Bắt đầu ở q không. Đọc không, ra không. Đọc một, ra một, về q không. Đọc không, ra không. Đọc một, ra một. Đầu ra là không một không một, dài đúng bốn, bằng độ dài đầu vào.",
                  FadeIn(bits), FadeIn(outs), FadeIn(lab_in), FadeIn(lab_out), title="Chạy Mealy")
        s = 0
        for i, c in enumerate("0101"):
            ns_, o = MEALY[(s, c)]
            self.adv(0.4, bits[i][0].animate.set_stroke(GOLD, 3.4))
            self.pen(pts(ar[(s, c)]), 1.0, LIME if o == "1" else CYAN, lit=False, pulse_end=True, pulse_r=0.45)
            self.adv(1.1, Transform(outs[i], cell(o, [-1.35 + 0.9 * i, 0.95, 0], w=0.7, h=0.7, color=LIME if o == "1" else GOLD, size=26)))
            s = ns_
        self.adv(1.2)
        self.later(mealy_graph, bits, outs, lab_in, lab_out)

        # 4 ---- Moore
        nd, ar, lb, tg, st = self.moore()
        self.beat("moore", "Moore: đầu ra gắn trên trạng thái",
                  "Máy Moore gắn đầu ra vào trạng thái, không vào cạnh. Cùng bài toán đó, bây giờ cần ba trạng thái. Q không và q một phát ra không. Riêng q hai chuyên phát ra một: đến được q hai nghĩa là vừa nhận xong không một.",
                  *[FadeIn(n) for n in nd.values()], FadeIn(st), title="Máy Moore")
        for i in range(3):
            self.adv(0.8, FadeIn(tg[i]))
        for k in [(0, "0"), (0, "1"), (1, "0"), (1, "1"), (2, "0"), (2, "1")]:
            self.pen(pts(ar[k]), 0.6, GOLD, lit=False)
            self.adv(0.9, Create(ar[k]), FadeIn(lb[k]))
        self.pulse([3.0, Y, 0], LIME, r=0.8)
        self.adv(1.0)
        moore_graph = VGroup(*nd.values(), *ar.values(), *lb.values(), *tg.values(), st)

        # 5 ---- chạy Moore
        mo = [MOORE_OUT[0]]
        bits = VGroup(*[cell(c, [-1.8 + 0.9 * (i + 1), 1.0, 0], w=0.7, h=0.7, color=CYAN, size=26) for i, c in enumerate("0101")])
        outs = VGroup(*[cell("", [-1.8 + 0.9 * i, 0.1, 0], w=0.7, h=0.7, color=GOLD, size=26) for i in range(5)])
        self.beat("runmoore", "Chạy Moore trên 0101: đầu ra 00101",
                  "Chạy máy Moore trên cùng đầu vào. Ngay khi chưa đọc gì, ở q không, máy đã phát ra một số không. Rồi lần lượt q một phát không, q hai phát một, q một phát không, q hai phát một. Đầu ra là không không một không một, dài năm: nhiều hơn đầu vào đúng một ký tự.",
                  FadeIn(bits), FadeIn(outs), title="Chạy Moore")
        self.adv(0.8, Transform(outs[0], cell("0", [-1.8, 0.1, 0], w=0.7, h=0.7, color=GOLD, size=26)))
        s = 0
        for i, c in enumerate("0101"):
            s = MOORE[(s, c)]
            o = MOORE_OUT[s]
            self.adv(0.4, bits[i][0].animate.set_stroke(GOLD, 3.4))
            self.pulse([[-3.0, 0.0, 3.0][s], Y, 0], LIME if o == "1" else CYAN, r=0.7)
            self.adv(1.2, Transform(outs[i + 1], cell(o, [-1.8 + 0.9 * (i + 1), 0.1, 0], w=0.7, h=0.7, color=LIME if o == "1" else GOLD, size=26)))
        self.adv(1.2)
        self.later(moore_graph, bits, outs)

        # 6 ---- so sánh
        cmp_ = VGroup(mono("Mealy: 2 trạng thái, đầu ra dài n", 21, CYAN), mono("Moore: 3 trạng thái, đầu ra dài n + 1", 21, PEACH),
                      txt("Mealy phản ứng ngay trong cùng chu kỳ", 20, LIME), txt("Moore trễ 1 chu kỳ nhưng đầu ra sạch nhiễu", 20, LIME)
                      ).arrange(DOWN, buff=0.4).move_to([0, 3.4, 0])
        self.beat("compare", "So sánh số trạng thái và độ trễ",
                  "So sánh hai máy. Mealy cần ít trạng thái hơn, ở đây hai so với ba, và đầu ra dài bằng đầu vào. Mealy phản ứng ngay trong cùng chu kỳ, vì đầu ra phụ thuộc cả đầu vào hiện tại. Moore chậm hơn một chu kỳ, nhưng đầu ra chỉ phụ thuộc trạng thái nên ổn định, ít nhiễu.",
                  title="Moore và Mealy")
        for k in range(4):
            self.adv(1.6, FadeIn(cmp_[k], shift=UP * 0.15))
            self.pulse(cmp_[k].get_left(), [CYAN, PEACH, LIME, LIME][k], r=0.5)
        self.orbit_box(cmp_[0], CYAN, pad=0.2, period=5.0)
        self.adv(3.5)
        self.later(cmp_)

        # 7 ---- Moore -> Mealy
        m2m = VGroup(txt("Giữ nguyên trạng thái. Trên mọi cạnh p —a→ q,", 20, INK), txt("gắn đầu ra = đầu ra của trạng thái đích q.", 20, GOLD),
                     mono("q1 —1→ q2[1]   ⇒   1 / 1", 21, LIME), mono("q2 —0→ q1[0]   ⇒   0 / 0", 21, CYAN),
                     txt("(bỏ qua ký tự khởi đầu λ(q0))", 18, SOFT)).arrange(DOWN, buff=0.4).move_to([0, 3.3, 0])
        self.beat("m2m", "Moore → Mealy: nhãn cạnh = đầu ra của đích",
                  "Đổi Moore sang Mealy rất dễ. Giữ nguyên các trạng thái. Trên mỗi cạnh từ p sang q, gắn đầu ra bằng đầu ra của trạng thái đích q. Ví dụ cạnh từ q một sang q hai, đích q hai phát một, nên cạnh mang nhãn một gạch chéo một. Ký tự khởi đầu của Moore thì bỏ qua.",
                  title="Moore sang Mealy")
        for k in range(5):
            self.adv(1.4, FadeIn(m2m[k], shift=UP * 0.15))
        self.pen(rect_points(m2m[2], 0.2), 2.0, LIME, trail=0.6)
        self.adv(2.5)
        self.later(m2m)

        # 8 ---- Mealy -> Moore
        n0 = node("q0", [-2.9, 4.0, 0], CYAN, r=0.4, size=22)
        tgs = VGroup(node("q0⁰", [-2.6, 4.2, 0], CYAN, r=0.45, size=20), node("q0¹", [0.0, 4.2, 0], LIME, r=0.45, size=20),
                     node("q1", [2.6, 4.2, 0], PEACH, r=0.45, size=22))
        info = VGroup(txt("q0 nhận cả cạnh ra 0 (1/0) lẫn cạnh ra 1 (1/1)", 19, INK), txt("⇒ tách q0 thành q0⁰ (phát 0) và q0¹ (phát 1)", 19, GOLD),
                      txt("q1 chỉ nhận cạnh ra 0 ⇒ giữ nguyên", 19, INK),
                      txt("tối đa |Q| · |Γ| trạng thái; ở đây ra 3", 19, SOFT)).arrange(DOWN, buff=0.35).move_to([0, 1.8, 0])
        self.beat("mealy2moore", "Mealy → Moore: tách trạng thái theo đầu ra đi vào",
                  "Chiều ngược lại cần tách trạng thái. Nếu một trạng thái của Mealy nhận vào cả cạnh ra không lẫn cạnh ra một, ta nhân đôi nó: một bản phát không, một bản phát một. Ở đây q không bị tách đôi, q một chỉ nhận cạnh ra không nên giữ nguyên. Tổng cộng ba trạng thái, đúng như máy Moore.",
                  title="Mealy sang Moore")
        self.adv(1.5, FadeIn(tgs, lag_ratio=0.4))
        self.pulse([-2.6, 4.2, 0], CYAN, r=0.8)
        self.pulse([0.0, 4.2, 0], LIME, r=0.8, at=0.4)
        for k in range(4):
            self.adv(1.4, FadeIn(info[k], shift=UP * 0.15))
        self.adv(2.0)
        self.later(tgs, info)

        # 9 ---- phần cứng
        hw = VGroup(txt("Moore: tín hiệu điều khiển nhạy với nhiễu xung", 20, CYAN), txt("→ đầu ra đồng bộ hoàn toàn theo clock", 19, SOFT),
                    txt("Mealy: cần độ trễ 0 chu kỳ, bớt flip-flop", 20, PEACH), txt("→ nhưng đầu vào nhiễu có thể lọt ra đầu ra", 19, SOFT),
                    txt("Verilog / FPGA: chọn theo bài toán", 21, GOLD)).arrange(DOWN, buff=0.38).move_to([0, 3.3, 0])
        self.beat("hardware", "Đánh đổi khi thiết kế mạch số",
                  "Trong thiết kế mạch số bằng Verilog hay FPGA, chọn Moore khi tín hiệu điều khiển nhạy với nhiễu, vì đầu ra đồng bộ hẳn theo xung đồng hồ. Chọn Mealy khi cần phản ứng ngay không trễ và muốn dùng ít flip-flop hơn, nhưng phải chú ý nhiễu từ đầu vào có thể lọt ra đầu ra.",
                  title="Chọn kiểu máy")
        for k in range(5):
            self.adv(1.4, FadeIn(hw[k], shift=UP * 0.15))
        self.pen(rect_points(hw[4], 0.2), 2.5, GOLD, trail=0.6)
        self.adv(3.5)
        self.later(hw)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("Mealy: đầu ra trên cạnh, dài n, ít trạng thái", 20, CYAN),
                   txt("Moore: đầu ra trên trạng thái, dài n + 1", 20, PEACH),
                   txt("hai kiểu máy chuyển đổi được cho nhau", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Máy Mealy phát hiện \"01\" ở trên, đầu vào 01101.", 20, INK),
                    txt("Đầu ra là chuỗi nào?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: Mealy gắn đầu ra trên cạnh, dài bằng đầu vào và ít trạng thái; Moore gắn đầu ra trên trạng thái và dài hơn một ký tự; hai kiểu chuyển đổi được cho nhau. Đố bạn: cho máy Mealy phát hiện không một ở trên chạy với đầu vào không một một không một. Đầu ra là chuỗi nào?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
