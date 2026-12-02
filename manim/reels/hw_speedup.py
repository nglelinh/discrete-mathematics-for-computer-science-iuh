"""Reel 9:16 - Máy nhanh gấp 1000 lần giúp gì cho O(n), O(n^2), O(2^n); thuật toán thắng phần cứng (14-04)."""
from math import log10
from glow_reel import *  # noqa: F401,F403

OLD, NEW = 8, 11


class HwSpeedup(GlowReel):
    REEL_TITLE = "Mua máy nhanh gấp 1000 lần?"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel phần cứng nhanh 1000 lần và độ phức tạp (14-04)."

    def logaxes(self, xr, xlab):
        ax = Axes(x_range=xr, y_range=[0, 12, 2], x_length=6.2, y_length=4.2, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2}).move_to([0.2, 2.75, 0])
        yl = VGroup(*[mono(f"10^{k}", 14, DIM).next_to(ax.c2p(xr[0], k), LEFT, buff=0.1) for k in range(0, 13, 4)])
        xl = txt(xlab, 18, SOFT).next_to(ax.x_axis, DOWN, buff=0.15)
        bl = VGroup(DashedLine(ax.c2p(xr[0], OLD), ax.c2p(xr[1], OLD), color=SOFT, stroke_width=2),
                    DashedLine(ax.c2p(xr[0], NEW), ax.c2p(xr[1], NEW), color=GOLD, stroke_width=2))
        bt = VGroup(txt("máy cũ: 10⁸ phép/giây", 16, SOFT).next_to(bl[0], DOWN, buff=0.06).align_to(bl[0], RIGHT),
                    txt("máy mới: 10¹¹ phép/giây", 16, GOLD).next_to(bl[1], UP, buff=0.06).align_to(bl[1], RIGHT))
        return ax, VGroup(yl, xl), bl, bt

    def run_curve(self, ax, f, x0, x1, xo, xn, col):
        pts = [ax.c2p(x, f(x)) for x in np.linspace(x0, x1, 60)]
        cur = VMobject(stroke_color=col, stroke_width=3).set_points_as_corners(pts)
        po, pn = ax.c2p(xo, OLD), ax.c2p(xn, NEW)
        self.pen([ax.c2p(x, f(x)) for x in np.linspace(x0, xo, 30)], 2.0, col, trail=0.6, lit=False, pulse_end=True)
        seg = VMobject().set_points_as_corners([ax.c2p(x, f(x)) for x in np.linspace(x0, xo, 30)]).set_stroke(col, 3)
        self.adv(2.0, Create(seg))
        d1 = DashedLine(po, ax.c2p(xo, 0), color=SOFT, stroke_width=2)
        self.adv(0.6, Create(d1))
        self.pen([ax.c2p(x, f(x)) for x in np.linspace(xo, xn, 30)], 1.8, GOLD, trail=0.6, lit=False, pulse_end=True)
        self.adv(1.8, Create(cur))
        d2 = DashedLine(pn, ax.c2p(xn, 0), color=GOLD, stroke_width=2)
        self.adv(0.6, Create(d2))
        return VGroup(seg, cur, d1, d2)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        m1 = VGroup(RoundedRectangle(width=2.2, height=1.4, corner_radius=0.15, color=SOFT), txt("máy cũ", 22, SOFT),
                    ).move_to([-1.9, 3.8, 0])
        m2 = VGroup(RoundedRectangle(width=2.8, height=1.4, corner_radius=0.15, color=GOLD), txt("máy mới ×1000", 22, GOLD)).move_to([1.9, 3.8, 0])
        m1[1].move_to(m1[0]); m2[1].move_to(m2[0])
        q = VGroup(txt("Trong 1 giây giải được bài to gấp bao nhiêu?", 24, INK),
                   txt("Câu trả lời tuỳ vào thuật toán.", 24, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 1.6, 0])
        self.beat("hook", "Máy nhanh gấp nghìn lần thì bài to gấp mấy?",
                  "Máy cũ của bạn chạy một trăm triệu phép tính mỗi giây. Bạn mua một siêu máy nhanh gấp một nghìn lần. Trong cùng một giây, bạn giải được bài toán to hơn bao nhiêu? Câu trả lời phụ thuộc hoàn toàn vào thuật toán.",
                  FadeIn(m1))
        self.adv(1.0, FadeIn(m2, shift=LEFT * 0.4))
        for k in range(3):
            self.pen([m1.get_right() + RIGHT * 0.1, m2.get_left() + LEFT * 0.1], 0.7, GOLD, lit=False, delay=0.25 * k)
        self.adv(1.6)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(m2, GOLD, period=4.0)
        self.later(m1, m2, q)

        # 2 ---- O(n)
        ax, lab, bl, bt = self.logaxes([0, 12, 2], "kích thước n (thang log: 10⁰ … 10¹²)")
        xt = VGroup(*[mono(f"10^{k}", 14, DIM).next_to(ax.c2p(k, 0), DOWN, buff=0.08) for k in range(0, 13, 4)])
        f2 = mono("O(n): n_max 10⁸ → 10¹¹  (×1000)", 24, CYAN).move_to([0, -0.5, 0])
        self.beat("lin", "O(n): bài to gấp đúng 1000 lần",
                  "Vẽ số phép tính theo kích thước n, cả hai trục đều thang log. Thuật toán tuyến tính là đường chéo. Đi lên tới vạch máy cũ: n bằng một trăm triệu. Máy mới đẩy vạch lên gấp nghìn: n tăng đúng một nghìn lần. Tuyệt vời.",
                  FadeIn(ax), FadeIn(lab), FadeIn(xt), FadeIn(bl), FadeIn(bt), title="Thuật toán O(n)")
        c1 = self.run_curve(ax, lambda x: x, 0, NEW, OLD, NEW, CYAN)
        self.adv(0.6, FadeIn(f2))
        self.later(c1, f2)

        # 3 ---- O(n^2)
        f3 = mono("O(n²): n_max 10⁴ → 3,16·10⁵  (×31,6)", 24, PEACH).move_to([0, -0.5, 0])
        self.beat("quad", "O(n²): chỉ to gấp √1000 ≈ 31,6 lần",
                  "Thuật toán bình phương dốc gấp đôi. Nó chạm vạch máy cũ ở n bằng mười nghìn. Lên máy mới, n chỉ tăng căn bậc hai của một nghìn, khoảng ba mươi mốt lần. Tiền tăng nghìn lần, bài toán chỉ to thêm ba mươi lần.",
                  title="Thuật toán O(n²)")
        c2 = self.run_curve(ax, lambda x: 2 * x, 0, NEW / 2, OLD / 2, NEW / 2, PEACH)
        self.adv(0.6, FadeIn(f3))
        self.later(c2, f3, ax, lab, xt, bl, bt)

        # 4 ---- O(2^n)
        ax4, lab4, bl4, bt4 = self.logaxes([0, 40, 10], "kích thước n (thang thường)")
        xt4 = VGroup(*[mono(str(k), 14, DIM).next_to(ax4.c2p(k, 0), DOWN, buff=0.08) for k in range(0, 41, 10)])
        no, nn = OLD / log10(2), NEW / log10(2)
        f4 = mono(f"O(2ⁿ): n_max {no:.1f} → {nn:.1f}  (+10)".replace(".", ","), 24, WARN).move_to([0, -0.5, 0])
        self.beat("expo", "O(2ⁿ): máy nghìn lần chỉ cho thêm ~10 phần tử",
                  "Còn thuật toán hàm mũ, hai mũ n? Nó vọt lên vạch máy cũ chỉ ở n khoảng hai mươi sáu. Máy nhanh gấp nghìn lần chỉ cho thêm log hai của một nghìn, khoảng mười phần tử. Hai mươi sáu thành ba mươi sáu. Hết.",
                  FadeIn(ax4), FadeIn(lab4), FadeIn(xt4), FadeIn(bl4), FadeIn(bt4), title="Thuật toán O(2ⁿ)")
        c4 = self.run_curve(ax4, lambda x: x * log10(2), 0, nn, no, nn, WARN)
        self.adv(0.6, FadeIn(f4))
        self.orbit_box(f4, WARN, period=5.0)
        self.later(c4, f4, ax4, lab4, xt4, bl4, bt4)

        # 5 ---- trần n thực tế
        rows = [("O(2ⁿ)", 26, WARN), ("O(n²)", 1e4, PEACH), ("O(n log n)", 4.5e6, LIME), ("O(n)", 1e8, CYAN)]
        bars, labs = VGroup(), VGroup()
        for k, (nm, n, c) in enumerate(rows):
            y = 4.5 - 0.95 * k
            w = 0.55 * log10(n)
            bars.add(Rectangle(width=w, height=0.45, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([-1.9, y, 0], aligned_edge=LEFT))
            labs.add(VGroup(mono(nm, 18, c).move_to([-2.95, y, 0]),
                            mono({26: "26", 1e4: "10.000", 4.5e6: "≈ 4,5 triệu", 1e8: "100 triệu"}[n], 18, INK).next_to(bars[-1], RIGHT, buff=0.15)))
        n5 = txt("n lớn nhất chạy được trong 1 giây (10⁸ phép)", 20, SOFT).move_to([0, 0.5, 0])
        self.beat("ceiling", "Trần n trong 1 giây: chọn thuật toán trước khi code",
                  "Bài học một: luôn kiểm tra trần n thực tế. Với một trăm triệu phép mỗi giây, hai mũ n chỉ chạy nổi n khoảng hai mươi sáu. n bình phương: mười nghìn. n log n: khoảng bốn triệu rưỡi. Tuyến tính: một trăm triệu.",
                  FadeIn(n5), title="Trần n thực tế")
        for k in range(4):
            self.adv(0.4, FadeIn(labs[k][0]))
            self.pen([bars[k].get_left(), bars[k].get_right()], 1.0, rows[k][2], lit=False, pulse_end=True, pulse_r=0.35)
            self.adv(1.0, GrowFromEdge(bars[k], LEFT))
            self.adv(0.4, FadeIn(labs[k][1]))
        self.later(bars, labs, n5)

        # 6 ---- thuật toán thắng phần cứng: fib
        def fib_tree(n, x, y, dx, out, edges, par=None):
            idx = len(out)
            out.append((n, x, y))
            if par is not None:
                edges.append((par, idx))
            if n >= 2:
                fib_tree(n - 1, x - dx, y - 0.75, dx / 2, out, edges, idx)
                fib_tree(n - 2, x + dx, y - 0.75, dx / 2, out, edges, idx)
        nodes_, edges_ = [], []
        fib_tree(5, 0, 5.0, 1.75, nodes_, edges_)
        tn = VGroup(*[node(f"f{n}", [x, y, 0], WARN if n <= 3 else CYAN, r=0.24, size=14) for n, x, y in nodes_])
        te = VGroup(*[Line(tn[a].get_center(), tn[b].get_center(), color=DIM, stroke_width=1.5).set_z_index(-1) for a, b in edges_])
        cnt = ValueTracker(0)
        num6 = always_redraw(lambda: mono(f"số lời gọi: {int(round(cnt.get_value()))}", 22, WARN).move_to([0, 0.9, 0]))
        n6 = mono("nhớ kết quả (memo): chỉ 9 lời gọi, O(n)", 22, LIME).move_to([0, 0.1, 0])
        self.beat("memo", "Đổi bộ nhớ lấy thời gian: nhớ kết quả cũ",
                  "Bài học hai: thuật toán tốt thắng phần cứng. Tính Fibonacci của 5 bằng đệ quy ngây thơ phải gọi mười lăm lần, f3 bị tính lại hai lần, f2 ba lần, và con số này tăng theo hàm mũ. Chỉ cần nhớ kết quả cũ, ta còn chín lời gọi, tuyến tính.",
                  FadeIn(te), title="Thuật toán thắng phần cứng")
        self.add(num6)
        for k in range(len(nodes_)):
            self.adv(0.35, FadeIn(tn[k], scale=0.5), cnt.animate.set_value(k + 1))
        for k, (n, x, y) in enumerate(nodes_):
            if n == 3:
                self.pulse([x, y, 0], WARN, r=0.45)
        self.adv(1.0)
        self.adv(0.6, FadeIn(n6))
        self.later(tn, te, num6, n6)

        # 7 ---- NP-khó: TSP
        R = 1.6
        C = np.array([0, 3.6, 0])
        pts = [C + R * np.array([np.cos(PI / 2 + 2 * PI * k / 5), np.sin(PI / 2 + 2 * PI * k / 5), 0]) for k in range(5)]
        cities = VGroup(*[Dot(p, radius=0.11, color=GOLD) for p in pts])
        tours = [[0, 1, 2, 3, 4], [0, 2, 4, 1, 3], [0, 1, 3, 2, 4], [0, 2, 1, 4, 3]]
        tab = VGroup(mono("5 thành phố: 12 hành trình", 20, INK), mono("10 thành phố: 181.440", 20, INK),
                     mono("20 thành phố: ≈ 6·10¹⁶", 20, WARN)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0, 0.9, 0])
        n7 = txt("NP-khó → dùng heuristic, nhánh cận, xấp xỉ", 22, LIME).move_to([0, -0.4, 0])
        self.beat("tsp", "Nhận ra bài NP-khó sớm: người du lịch",
                  "Bài học ba: nhận ra sớm bài toán NP khó. Người du lịch phải đi qua mọi thành phố một lần rồi về nhà. Năm thành phố có mười hai hành trình khác nhau. Mười thành phố: gần hai trăm nghìn. Hai mươi thành phố: sáu chục triệu tỷ. Đừng thử hết, hãy dùng heuristic hay xấp xỉ.",
                  FadeIn(cities), title="Bài toán NP-khó")
        for k, tr in enumerate(tours):
            self.pen([pts[i] for i in tr + [tr[0]]], 1.6, spectral_n(k, 4), trail=0.7, lit=False)
            self.adv(1.7)
        for k in range(3):
            self.adv(0.6, FadeIn(tab[k]))
        self.adv(0.6, FadeIn(n7))
        self.later(cities, tab, n7)

        # 8 ---- lịch sử
        tl = Line([-3.3, 3.4, 0], [3.3, 3.4, 0], color=DIM, stroke_width=2)
        evs = [(-2.4, "~825", "al-Khwārizmī\nviết về phép tính\nvới số Ấn Độ", CYAN), (0.0, "thế kỷ 12", "dịch Latin:\nalgorismus", PEACH),
               (2.4, "1968", "Knuth: The Art of\nComputer Programming", LIME)]
        evg = VGroup()
        for k, (x, yr, s, c) in enumerate(evs):
            evg.add(VGroup(Dot([x, 3.4, 0], radius=0.09, color=c), mono(yr, 18, c).move_to([x, 3.85, 0]),
                           Text(s, font=BODY_FONT, font_size=17, color=INK, line_spacing=0.8).move_to([x, 2.5, 0])))
        n8 = txt("algorithm ← tên một nhà toán học", 22, GOLD).move_to([0, 0.9, 0])
        self.beat("history", "Chữ algorithm đến từ tên al-Khwārizmī",
                  "Một chút lịch sử. Khoảng năm 825, nhà toán học al Khwarizmi ở Baghdad viết về cách tính với hệ số Ấn Độ. Bản dịch Latin gọi các quy trình đó là algorismus, và từ đó ra chữ algorithm. Năm 1968, Knuth biến thuật toán thành một ngành khoa học.",
                  FadeIn(tl), title="Từ al-Khwārizmī đến Knuth")
        for k in range(3):
            self.pen([[evs[k - 1][0] if k else -3.3, 3.4, 0], [evs[k][0], 3.4, 0]], 1.0, evs[k][3], lit=True)
            self.adv(1.0)
            self.adv(0.8, FadeIn(evg[k]))
        self.adv(0.6, FadeIn(n8))
        self.later(tl, evg, n8)

        # 9 ---- quy mô toàn cầu: MapReduce
        W = 8
        lanes = VGroup(*[Rectangle(width=0.55, height=2.4, color=DIM, stroke_width=1.5).move_to([-3.0 + 0.85 * k, 3.6, 0]) for k in range(W)])
        fills = VGroup(*[Rectangle(width=0.5, height=0.01, stroke_width=0, fill_color=spectral_n(k, W), fill_opacity=0.85)
                         .move_to([-3.0 + 0.85 * k, 2.42, 0], aligned_edge=DOWN) for k in range(W)])
        red = VGroup(RoundedRectangle(width=2.6, height=0.7, corner_radius=0.15, color=GOLD), txt("reduce: cộng lại", 20, GOLD)).move_to([0, 1.2, 0])
        n9 = txt("8 máy song song: nhanh gần 8 lần, cộng thêm phí gom kết quả", 20, SOFT).move_to([0, 0.2, 0])
        self.beat("scale", "Quy mô toàn cầu: chia việc cho nhiều máy",
                  "Bài học bốn: ở quy mô toàn cầu, chạy đúng trên laptop là chưa đủ. Đếm từ trên cả internet? Chia dữ liệu thành tám phần, tám máy cùng đếm một lúc, đó là bước map. Rồi gom các con số lại, đó là bước reduce.",
                  FadeIn(lanes), title="Quy mô toàn cầu")
        self.add(fills)
        self.adv(4.0, *[f.animate(rate_func=linear).stretch_to_fit_height(2.3).move_to([f.get_x(), 2.42, 0], aligned_edge=DOWN) for f in fills])
        for k in range(W):
            self.pen([[-3.0 + 0.85 * k, 2.4, 0], red.get_top()], 0.9, spectral_n(k, W), lit=False, delay=0.08 * k)
        self.adv(1.6, FadeIn(red))
        self.pulse(red.get_center(), GOLD, r=0.9)
        self.adv(0.7, FadeIn(n9))
        self.later(lanes, fills, red, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("Máy ×1000: O(n) → n ×1000;  O(n²) → ×31,6", 22, CYAN),
                   txt("O(2ⁿ) → chỉ thêm ≈ 10 phần tử", 22, WARN),
                   txt("Đột phá thuật toán ≫ mua phần cứng", 24, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Máy nhanh gấp 1 triệu lần.", 22, INK),
                    txt("O(n³) giải được n to gấp mấy? O(2ⁿ) thêm bao nhiêu?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: máy nhanh gấp nghìn lần cho thuật toán tuyến tính bài to gấp nghìn, bình phương gấp ba mươi mốt, còn hàm mũ chỉ thêm mười phần tử. Đố bạn: máy nhanh gấp một triệu lần. Thuật toán n mũ ba giải được bài to gấp mấy, và hai mũ n thêm được bao nhiêu phần tử?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.35, period=7.0)
        self.end()
