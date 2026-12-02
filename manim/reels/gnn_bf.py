"""Reel 9:16 - Một tầng GNN min-aggregation chính là một vòng relax Bellman-Ford, gợi ý CLRS và lỗi ngoài phân phối (17-04)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.38):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


class GnnBf(GlowReel):
    REEL_TITLE = "Mạng nơ-ron học thuật toán"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel GNN min-aggregation và Bellman-Ford, gợi ý CLRS (17-04)."

    def construct(self):
        self.setup_reel()
        P = {"S": np.array([-2.9, 2.9, 0]), "A": np.array([0, 4.7, 0]), "T": np.array([2.9, 2.9, 0])}
        E = [("S", "A", 2), ("A", "T", 3), ("S", "T", 8)]
        ns = {k: node(k, p, [CYAN, PEACH, LIME][i], r=0.38, size=24) for i, (k, p) in enumerate(P.items())}
        es = {}
        for u, v, w in E:
            a, b = ends(P[u], P[v])
            es[(u, v)] = Arrow(a, b, buff=0, stroke_width=2.6, color=DIM, tip_length=0.2, max_tip_length_to_length_ratio=0.2)
        wl_pos = {("S", "A"): [-1.85, 4.15, 0], ("A", "T"): [1.85, 4.15, 0], ("S", "T"): [0, 2.45, 0]}
        wl = {(u, v): mono(str(w), 20, GOLD).move_to(wl_pos[(u, v)]) for u, v, w in E}
        vpos = {"S": np.array([-2.9, 2.0, 0]), "A": np.array([0, 3.85, 0]), "T": np.array([2.9, 2.0, 0])}
        vals = {k: mono("", 22, INK) for k in P}
        graph = VGroup(*ns.values(), *es.values(), *wl.values())

        def setv(k, s, col=INK):
            return Transform(vals[k], mono(s, 24, col).move_to(vpos[k]))

        # 1 ---- hook
        q = VGroup(txt("Mạng nơ-ron có học được", 24, INK), txt("thuật toán đường đi ngắn nhất không?", 24, GOLD)
                   ).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        self.beat("hook", "Dạy mạng nơ-ron chạy thuật toán đồ thị",
                  "Câu hỏi của hướng nghiên cứu suy luận thuật toán bằng mạng nơ-ron: một mạng đồ thị có thể tự học để chạy đường đi ngắn nhất như Dijkstra hay Bellman–Ford không? Để trả lời, ta soi vào một tầng của mạng, trên một đồ thị chỉ có ba đỉnh.",
                  *[FadeIn(n) for n in ns.values()])
        self.adv(1.2, *[Create(e) for e in es.values()], *[FadeIn(l) for l in wl.values()])
        for k, (u, v, w) in enumerate(E):
            self.pen(list(ends(P[u], P[v])), 0.8, spectral_n(k, 3), lit=False, delay=0.3 * k)
        self.adv(1.8)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(q)

        # 2 ---- trạng thái ban đầu
        for k in P:
            vals[k].move_to(vpos[k])
        h0 = mono("h⁰ = (0, ∞, ∞)", 26, GOLD).move_to([0, 0.9, 0])
        n2 = txt("mỗi đỉnh giữ một con số: khoảng cách đã biết từ S", 20, SOFT).move_to([0, 0.1, 0])
        self.beat("init", "Mỗi đỉnh giữ một con số: khoảng cách từ S",
                  "Mỗi đỉnh giữ một con số, là khoảng cách tốt nhất đã biết từ đỉnh S. Lúc đầu S bằng không, vì đang đứng ở S, còn A và T chưa biết nên đặt bằng vô cùng. Đây là trạng thái ẩn của mạng ở tầng không.",
                  title="Trạng thái ban đầu")
        self.add(*vals.values())
        self.adv(0.8, setv("S", "0", CYAN))
        self.adv(0.8, setv("A", "∞", SOFT), setv("T", "∞", SOFT))
        self.pulse(P["S"], CYAN, r=0.8)
        self.adv(1.5, FadeIn(h0))
        self.adv(0.8, FadeIn(n2))
        self.later(h0, n2)

        # 3 ---- thông điệp
        m = VGroup(mono("S → A :  0 + 2 = 2", 22, CYAN), mono("S → T :  0 + 8 = 8", 22, PEACH),
                   mono("A → T :  ∞ + 3 = ∞", 22, SOFT)).arrange(DOWN, buff=0.24).move_to([0, 0.6, 0])
        self.beat("message", "Mỗi cạnh gửi thông điệp: h(u) + trọng số",
                  "Bước một: mỗi cạnh gửi đi một thông điệp. Thông điệp bằng giá trị ở đầu cạnh cộng trọng số của cạnh. Từ S sang A gửi hai, từ S sang T gửi tám, còn từ A sang T gửi vô cùng cộng ba, vẫn là vô cùng.",
                  title="Gửi thông điệp")
        self.adv(0.4)
        for k, (u, v, w) in enumerate(E[:1] + E[2:] + E[1:2]):
            self.pen(list(ends(P[u], P[v])), 1.0, [CYAN, PEACH, SOFT][k], lit=False, pulse_end=True, pulse_r=0.45)
            self.adv(1.4, FadeIn(m[k]))
        self.later(m)

        # 4 ---- tầng 1
        r1 = VGroup(mono("A: min(∞, 0+2) = 2", 22, CYAN), mono("T: min(∞, 0+8, ∞+3) = 8", 22, PEACH)
                    ).arrange(DOWN, buff=0.28).move_to([0, 0.7, 0])
        self.beat("layer1", "Tầng 1: mỗi đỉnh lấy min các thông điệp",
                  "Bước hai: mỗi đỉnh gom các thông điệp đến nó bằng phép lấy nhỏ nhất. A chỉ nhận một thông điệp là hai nên A bằng hai. T nhận tám và vô cùng nên T bằng tám. Đó là tầng thứ nhất.",
                  title="Tầng 1: gom bằng min")
        self.adv(0.8, FadeIn(r1[0]))
        self.pulse(P["A"], CYAN, r=0.7)
        self.adv(0.8, setv("A", "2", CYAN))
        self.adv(0.8, FadeIn(r1[1]))
        self.pulse(P["T"], PEACH, r=0.7)
        self.adv(0.8, setv("T", "8", PEACH))
        self.adv(1.0)
        self.later(r1)

        # 5 ---- tầng 2
        r2 = mono("T: min(8, 0+8, 2+3) = 5", 24, LIME).move_to([0, 0.9, 0])
        r2n = txt("đường S→A→T (5) thắng đường thẳng S→T (8)", 20, SOFT).move_to([0, 0.1, 0])
        self.beat("layer2", "Tầng 2: tin tốt từ A lan tới T",
                  "Sang tầng hai, A đã biết giá trị hai, nên thông điệp từ A đến T là hai cộng ba bằng năm. T lấy nhỏ nhất của tám và năm, được năm. Đường đi hai bước thắng đường thẳng, đúng kết quả của Bellman–Ford.",
                  title="Tầng 2: lan truyền")
        self.adv(0.6, FadeIn(r2))
        self.pen([P["S"], P["A"], P["T"]], 2.4, LIME, lit=True, pulse_end=True, pulse_r=0.7)
        self.adv(2.6, setv("T", "5", LIME))
        self.adv(0.8, FadeIn(r2n))
        self.adv(0.8, es[("S", "A")].animate.set_color(LIME), es[("A", "T")].animate.set_color(LIME))
        self.later(r2, r2n, graph, *vals.values())

        # 6 ---- công thức
        f = VGroup(mono("h(v) ← φ( h(v), ⊕ ψ(h(u), w) )", 21, INK),
                   mono("⊕ = min,  ψ = h(u) + w", 22, GOLD),
                   txt("= một vòng nới lỏng cạnh của Bellman–Ford", 22, LIME)).arrange(DOWN, buff=0.4).move_to([0, 3.2, 0])
        self.beat("formula", "Một tầng GNN = một vòng relax",
                  "Viết gọn lại: mỗi tầng mạng đồ thị cập nhật đỉnh bằng phép gom các thông điệp từ hàng xóm. Nếu chọn phép gom là lấy nhỏ nhất và thông điệp là giá trị cộng trọng số, thì một tầng chính là một vòng nới lỏng cạnh của Bellman–Ford.",
                  *[FadeIn(x, shift=UP * 0.2) for x in f], title="Công thức một tầng")
        self.adv(3.0)
        self.pen(rect_points(f[1], 0.2), 3.0, GOLD, trail=0.6)
        self.adv(3.2)
        self.orbit_box(f[2], LIME, pad=0.2, period=5.0)
        self.adv(1.0)
        self.later(f)

        # 7 ---- chọn phép gom
        rows = [("min", "đường đi ngắn nhất (Bellman–Ford)", CYAN), ("max / hoặc", "BFS: đỉnh nào đến được", LIME),
                ("tổng", "đếm số đường đi", PEACH)]
        rg = VGroup(*[VGroup(RoundedRectangle(width=2.4, height=0.8, corner_radius=0.15, color=c, stroke_width=2.2),
                             mono(a, 22, c)).move_to([-2.0, 4.3 - 1.4 * i, 0]) for i, (a, b, c) in enumerate(rows)])
        rt = VGroup(*[txt(b, 19, INK).move_to([1.7, 4.3 - 1.4 * i, 0]) for i, (a, b, c) in enumerate(rows)])
        self.beat("aggregator", "Phép gom phải khớp với thuật toán",
                  "Mỗi thuật toán cần một phép gom riêng. Đường đi ngắn nhất cần lấy nhỏ nhất. Duyệt theo chiều rộng chỉ cần biết có hay không, tức là lấy lớn nhất hoặc phép hoặc. Còn đếm số đường đi thì phải cộng. Chọn đúng phép gom là gợi ý cấu trúc cho mạng.",
                  title="Chọn phép gom")
        for k in range(3):
            self.adv(1.0, FadeIn(rg[k]))
            self.pen([rg[k].get_right() + RIGHT * 0.1, rt[k].get_left() + LEFT * 0.1], 0.8, rows[k][2], lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(1.2, FadeIn(rt[k]))
        self.adv(1.0)
        self.later(rg, rt)

        # 8 ---- hint
        hdr = ["tầng", "S", "A", "T"]
        data = [["0", "0", "∞", "∞"], ["1", "0", "2", "8"], ["2", "0", "2", "5"]]
        cx = [-2.4, -0.8, 0.8, 2.4]
        tb = VGroup()
        for j, h in enumerate(hdr):
            tb.add(cell(h, [cx[j], 4.7, 0], w=1.35, h=0.7, color=SOFT, size=22, label_color=GOLD))
        for i, row in enumerate(data):
            for j, v in enumerate(row):
                tb.add(cell(v, [cx[j], 3.7 - 0.9 * i, 0], w=1.35, h=0.7, color=[GOLD, CYAN, PEACH, LIME][j], size=22))
        n8 = txt("gợi ý (hint): mạng học khớp từng hàng của bảng chạy tay", 19, SOFT).move_to([0, 0.8, 0])
        self.beat("hints", "Gợi ý trung gian: học từng hàng của bảng",
                  "Bộ dữ liệu CLRS ba mươi không chỉ cho đáp án cuối. Nó còn cho các gợi ý trung gian, chính là từng hàng của bảng chạy tay này. Mạng được dạy khớp trạng thái ở mỗi tầng, nên học đúng các bước của thuật toán chứ không chỉ học thuộc đáp án.",
                  title="Gợi ý trung gian")
        for r in range(4):
            self.adv(1.0, *[FadeIn(tb[r * 4 + j]) for j in range(4)] if r == 0 else [FadeIn(tb[r * 4 + j]) for j in range(4)])
        self.pen(rect_points(VGroup(*tb[12:16]), 0.12), 2.5, LIME, trail=0.6)
        self.adv(2.6, FadeIn(n8))
        self.later(tb, n8)

        # 9 ---- ngoài phân phối
        bars = [("16 đỉnh (huấn luyện)", 3.0, LIME), ("64 đỉnh", 2.0, GOLD), ("128 đỉnh", 1.1, WARN)]
        bg = VGroup()
        for i, (lab, h, c) in enumerate(bars):
            x = -2.4 + 2.4 * i
            bg.add(VGroup(Rectangle(width=1.3, height=h, stroke_width=2, color=c, fill_color=c, fill_opacity=0.35
                                    ).move_to([x, 1.4 + h / 2, 0]), txt(lab, 17, c).move_to([x, 1.0, 0])))
        n9 = txt("minh họa xu hướng: đồ thị càng lớn, độ chính xác càng tụt", 19, WARN).move_to([0, 0.3, 0])
        self.beat("ood", "Đồ thị lớn hơn lúc huấn luyện: sai số bùng nổ",
                  "Thử thách khó nhất là ngoài phân phối. Huấn luyện trên đồ thị mười sáu đỉnh, rồi thử trên đồ thị sáu mươi bốn hay một trăm hai mươi tám đỉnh, độ chính xác thường tụt mạnh. Vì vậy chưa thể nói mạng đã thật sự học được thuật toán.",
                  title="Ngoài phân phối")
        for k in range(3):
            self.adv(1.2, FadeIn(bg[k]))
            self.pulse([-2.4 + 2.4 * k, 1.4 + bars[k][1], 0], bars[k][2], r=0.5)
        self.adv(0.8, FadeIn(n9))
        self.later(bg, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("tầng GNN với min  =  một vòng Bellman–Ford", 21, CYAN),
                   txt("gợi ý trung gian dạy từng bước của thuật toán", 21, LIME),
                   txt("tổng quát hóa sang đồ thị lớn mới là phép thử thật", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("S→A→B→T mỗi cạnh trọng số 1, và cạnh S→T trọng số 5.", 20, INK),
                    txt("Cần ít nhất mấy tầng để T ra đúng khoảng cách?", 20, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: một tầng mạng với phép lấy nhỏ nhất là một vòng Bellman–Ford, gợi ý trung gian dạy từng bước, và khả năng tổng quát hóa sang đồ thị lớn mới là phép thử thật. Đố bạn: đường S, A, B, T mỗi cạnh một, thêm cạnh thẳng S đến T nặng năm. Cần ít nhất mấy tầng để T đúng?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
