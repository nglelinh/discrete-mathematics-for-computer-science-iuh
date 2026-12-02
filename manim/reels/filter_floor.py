"""Reel 9:16 - Chứng minh chuồng bồ câu cho sàn log2(1/ε) bit/khóa của bộ lọc xấp xỉ (08-04)."""
from itertools import combinations
from math import comb, log2

from glow_reel import *  # noqa: F401,F403

U, N = 16, 2
S = (3, 9)
A = (3, 9, 0, 6, 13)          # tập chấp nhận: S + 3 dương tính giả


def fitw(g, w=7.6):
    for m in (g if isinstance(g, VGroup) else [g]):
        if m.width > w:
            m.scale_to_fit_width(w)
    return g


def upos(k):
    return np.array([(k % 4 - 1.5) * 0.95, 4.45 - (k // 4) * 0.95, 0])


class FilterFloor(GlowReel):
    REEL_TITLE = "Sàn bộ nhớ của bộ lọc"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel chứng minh sàn log2(1/epsilon) bit mỗi khóa bằng chuồng bồ câu (08-04)."

    def universe(self):
        return VGroup(*[cell(k, upos(k), w=0.8, h=0.8, color=DIM, size=22, label_color=SOFT).set_z_index(8)
                        for k in range(U)])

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        h1 = VGroup(mono("ε = 1/256", 30, PEACH), mono("≥ log₂(1/ε) = 8 bit / khóa", 28, GOLD)).arrange(DOWN, buff=0.35)
        h1.move_to([0, 3.9, 0])
        h2 = txt("Vì sao không bộ lọc nào xuống dưới được?", 24, INK).move_to([0, 2.2, 0])
        h3 = txt("chứng minh bằng chuồng bồ câu, trên ví dụ 16 khóa", 22, SOFT).move_to([0, 1.5, 0])
        self.beat("hook", "Mọi bộ lọc: ≥ log₂(1/ε) bit mỗi khóa",
                  "Bộ lọc Bloom, xor hay binary fuse đều cho phép một tỷ lệ dương tính giả epsilon. Với epsilon bằng 1 phần 256, không bộ lọc nào dùng được ít hơn 8 bit mỗi khóa. Ta sẽ chứng minh điều đó chỉ bằng phép đếm chuồng bồ câu.",
                  FadeIn(h1[0]))
        self.pen(rect_points(h1[0], 0.2), 1.6, PEACH, trail=0.6)
        self.adv(1.8)
        self.adv(0.7, FadeIn(h1[1]))
        self.pulse(h1[1].get_center(), GOLD, r=1.3)
        self.adv(0.7, FadeIn(h2))
        self.adv(0.6, FadeIn(h3))
        self.orbit_box(h1[1], GOLD, period=5.0)
        self.later(h1, h2, h3)

        # 2 ---- vũ trụ 16 khóa, tập S
        uni = self.universe()
        l2 = fitw(mono("U = 16 khóa,  lưu tập S gồm n = 2 khóa", 21, SOFT)).move_to([0, 0.95, 0])
        c2 = mono("số tập có thể: C(16, 2) = 120", 24, GOLD).move_to([0, 0.3, 0])
        self.beat("setup", "16 khóa, chọn 2: C(16,2) = 120 tập",
                  "Thu nhỏ bài toán: vũ trụ có 16 khóa, và ta cần lưu một tập S gồm 2 khóa, ví dụ 3 và 9. Có tổ hợp 16 chập 2, bằng 120 tập S khác nhau có thể xảy ra. Đó là 120 con bồ câu.",
                  FadeIn(uni, lag_ratio=0.05), title="120 con bồ câu")
        self.adv(0.6, FadeIn(l2))
        for k in S:
            self.pulse(upos(k), GOLD, r=0.7)
            self.adv(0.6, uni[k][0].animate.set_stroke(GOLD, 3.5), uni[k][1].animate.set_color(GOLD))
        self.pen([upos(S[0]), upos(S[1])], 1.0, GOLD, lit=True, lit_width=3, lit_opacity=0.7, pulse_end=True)
        self.adv(1.1)
        self.adv(0.7, FadeIn(c2))
        self.later(l2, c2)

        # 3 ---- lưu chính xác
        e3 = VGroup(mono("lưu chính xác: mỗi tập một trạng thái", 21, INK),
                    mono("2^m ≥ 120  ⇒  m ≥ 7 bit", 28, CYAN),
                    txt("ít trạng thái hơn → hai tập chung chuồng → nhầm", 21, WARN)).arrange(DOWN, buff=0.28)
        fitw(e3).arrange(DOWN, buff=0.28).move_to([0, 0.35, 0])
        self.beat("exact", "Lưu chính xác: 2^m ≥ 120 ⇒ 7 bit",
                  "Một cấu trúc m bit chỉ có 2 mũ m trạng thái, đó là các chuồng. Muốn trả lời chính xác tuyệt đối, mỗi tập S phải có trạng thái riêng, nên 2 mũ m ít nhất 120, tức cần 7 bit. Ít hơn, hai tập buộc phải chung một trạng thái.",
                  title="Không sai: 7 bit")
        for k in range(3):
            self.adv(0.8, FadeIn(e3[k]))
        self.pen(rect_points(e3[1], 0.15), 1.6, CYAN, trail=0.6)
        self.adv(1.8)
        self.later(e3)

        # 4 ---- cho phép ε = 1/4
        e4 = VGroup(mono("ε = 1/4: được nhận nhầm ≤ 14/4 = 3,5 khóa", 21, PEACH),
                    mono("tập chấp nhận A ⊇ S,  |A| ≤ 2 + 3 = 5", 24, CYAN)).arrange(DOWN, buff=0.25)
        fitw(e4).arrange(DOWN, buff=0.25).move_to([0, 0.3, 0])
        self.beat("accept", "ε = 1/4: mỗi trạng thái nhận ≤ 5 khóa",
                  "Bây giờ cho phép sai: epsilon bằng 1 phần 4. Trong 14 khóa không thuộc S, bộ lọc được nói có nhầm với tối đa 3 phẩy 5, tức 3 khóa. Vậy mỗi trạng thái của bộ lọc tương ứng một tập chấp nhận A chứa S, có nhiều nhất 5 khóa.",
                  title="Cho phép dương tính giả")
        self.adv(0.7, FadeIn(e4[0]))
        for k in A[2:]:
            self.pen([upos(S[0]), upos(k)], 0.7, PEACH, lit=False, pulse_end=True, pulse_r=0.5)
            self.adv(0.75, uni[k][0].animate.set_stroke(PEACH, 3.5), uni[k][1].animate.set_color(PEACH))
        self.adv(0.7, FadeIn(e4[1]))
        boxA = VGroup(*[uni[k] for k in A])
        self.orbit_box(e4[1], CYAN, period=5.0)
        self.later(e4)

        # 5 ---- một chuồng chứa ≤ C(5,2) = 10 tập
        edges = VGroup()
        e5 = fitw(mono("một trạng thái phục vụ ≤ C(5, 2) = 10 tập S", 22, GOLD)).move_to([0, 0.4, 0])
        self.beat("cover", "Một chuồng chứa ≤ C(5,2) = 10 bồ câu",
                  "Cùng một trạng thái đó trả lời đúng cho mọi tập S hai khóa nằm gọn trong A. Đếm các cặp trong 5 khóa: 5 chập 2 bằng 10. Mỗi cạnh sáng là một tập S. Vậy mỗi chuồng chứa tối đa 10 con bồ câu.",
                  title="Sức chứa một chuồng")
        for i, (a, b) in enumerate(combinations(A, 2)):
            col = spectral_n(i, 10)
            self.pen([upos(a), upos(b)], 0.7, col, lit=True, lit_width=2.6, lit_opacity=0.65, pulse_end=True,
                     pulse_r=0.4)
            self.adv(0.85)
        self.adv(0.6, FadeIn(e5))
        self.later(uni, e5)

        # 6 ---- 120 / 10 = 12 chuồng
        boxes = VGroup()
        dots = VGroup()
        for b in range(12):
            cx, cy = (b % 4 - 1.5) * 2.0, 4.2 - (b // 4) * 1.35
            r = RoundedRectangle(width=1.7, height=1.05, corner_radius=0.1, stroke_color=DIM, stroke_width=2)
            r.move_to([cx, cy, 0])
            boxes.add(r)
            for d in range(10):
                dots.add(Dot([cx + (d % 5 - 2) * 0.28, cy + (0.18 if d < 5 else -0.18), 0], radius=0.07, color=CYAN))
        e6 = VGroup(mono("số trạng thái ≥ 120 / 10 = 12", 24, INK),
                    mono("m ≥ log₂ 12 ≈ 3,58  ⇒  4 bit", 28, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.35, 0])
        self.beat("count", "≥ 120/10 = 12 trạng thái ⇒ 4 bit",
                  "Giờ là nguyên lý chuồng bồ câu: 120 con bồ câu, mỗi chuồng chứa nhiều nhất 10, nên cần ít nhất 12 chuồng. 2 mũ m phải lớn hơn hoặc bằng 12, tức m ít nhất log 2 của 12, khoảng 3 phẩy 58, làm tròn lên 4 bit.",
                  FadeIn(boxes), title="Đếm chuồng")
        for b in range(12):
            self.adv(0.55, FadeIn(dots[10 * b:10 * b + 10], lag_ratio=0.1), boxes[b].animate.set_stroke(CYAN, 2.4))
        self.adv(0.6, FadeIn(e6[0]))
        self.adv(0.6, FadeIn(e6[1]))
        self.pulse(e6[1].get_center(), GOLD, r=1.2)
        self.later(boxes, dots, e6)

        # 7 ---- công thức tổng quát
        g7 = VGroup(mono("2^m · C(n + ε(u−n), n) ≥ C(u, n)", 22, INK),
                    mono("u ≫ n:  2^m ≳ (1/ε)^n", 24, CYAN),
                    mono("m ≥ n · log₂(1/ε)", 32, GOLD),
                    mono("ví dụ: 2 · log₂ 4 = 4 bit ✓", 22, LIME))
        fitw(g7).arrange(DOWN, buff=0.4).move_to([0, 3.0, 0])
        self.beat("general", "Tổng quát: m ≥ n · log₂(1/ε)",
                  "Tổng quát hóa: số chuồng nhân sức chứa mỗi chuồng phải phủ hết số tập. Khi vũ trụ lớn hơn rất nhiều so với n, tỷ số đó xấp xỉ 1 chia epsilon mũ n. Lấy log: m ít nhất n nhân log 2 của 1 chia epsilon. Với ví dụ, 2 nhân 2 bằng đúng 4 bit.",
                  title="Sàn tổng quát")
        for k in range(4):
            self.pen([g7[k].get_left() + LEFT * 0.15, g7[k].get_right() + RIGHT * 0.15], 0.9,
                     [INK, CYAN, GOLD, LIME][k], lit=False, trail=0.5)
            self.adv(1.1, FadeIn(g7[k]))
        self.orbit_box(g7[2], GOLD, period=5.0)
        self.later(g7)

        # 8 ---- đồ thị bit/khóa theo ε
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 15, 5], x_length=6.4, y_length=4.0,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False}).move_to([0.2, 2.7, 0])
        xt = VGroup(*[txt(s, 16, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.12)
                      for v, s in [(1, "1/2"), (4, "1/16"), (8, "1/256"), (10, "1/1024")]])
        yt = VGroup(*[txt(str(v), 16, SOFT).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (5, 10)])
        xl = txt("ε", 20, SOFT).next_to(ax.c2p(10, 0), RIGHT, buff=0.15)
        yl = txt("bit / khóa", 18, SOFT).next_to(ax.c2p(0, 15), UP, buff=0.12)
        floor = ax.plot(lambda x: x, x_range=[0, 10], color=GOLD, stroke_width=3.5)
        bloom = ax.plot(lambda x: 1.44 * x, x_range=[0, 10], color=PEACH, stroke_width=3)
        lf = txt("sàn log₂(1/ε)", 18, GOLD).move_to(ax.c2p(8.3, 6.0))
        lb = txt("Bloom 1,44×", 18, PEACH).next_to(ax.c2p(8.0, 11.5), UL, buff=0.05)
        gap = txt("vùng không thể", 20, WARN).move_to(ax.c2p(7.0, 2.3))
        self.beat("chart", "Giảm ε một nửa: thêm đúng 1 bit/khóa",
                  "Vẽ sàn đó theo epsilon: mỗi lần giảm epsilon một nửa, sàn tăng đúng 1 bit mỗi khóa. Bloom filter cổ điển nằm trên sàn 44 phần trăm. Mọi thiết kế mới chỉ có thể tiến sát đường vàng, còn vùng dưới nó là bất khả theo nguyên lý chuồng bồ câu.",
                  FadeIn(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), title="Sàn theo ε")
        self.pen([ax.c2p(x, x) for x in np.linspace(0, 10, 30)], 1.8, GOLD, lit=False)
        self.adv(1.9, Create(floor))
        self.adv(0.4, FadeIn(lf))
        self.pen([ax.c2p(x, 1.44 * x) for x in np.linspace(0, 10, 30)], 1.6, PEACH, lit=False)
        self.adv(1.7, Create(bloom))
        self.adv(0.4, FadeIn(lb))
        under = Polygon(ax.c2p(0, 0), ax.c2p(10, 10), ax.c2p(10, 0), stroke_width=0, fill_color=WARN,
                        fill_opacity=0.15)
        self.adv(0.8, FadeIn(under), FadeIn(gap))
        for v in (4, 8):
            self.pulse(ax.c2p(v, v), GOLD, r=0.5, at=0.3 * (v // 4))
        self.adv(0.8)
        self.later(ax, xt, yt, xl, yl, floor, bloom, lf, lb, under, gap)

        # 9 ---- ε → 0
        rows = VGroup(*[mono(f"ε = 1/{2 ** k:<5} ≥ {k * N} bit cho n = 2", 21, spectral_n(k, 9)) for k in (1, 2, 4, 8)],
                      mono(f"ε = 0        ≥ log₂ C(16,2) ≈ {log2(comb(16, 2)):.1f} bit".replace(".", ","), 21, CYAN))
        fitw(rows).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, 3.2, 0])
        n9 = txt("ε = 0: quay về lưu chính xác", 22, SOFT).move_to([0, 0.9, 0])
        self.beat("limit", "ε → 0: sàn tăng mãi, về lưu chính xác",
                  "Đẩy epsilon về 0 thì sàn tăng không ngừng, và tại epsilon bằng 0 ta quay về bài toán lưu chính xác: mỗi tập một chuồng, 120 chuồng, gần 7 bit. Dương tính giả không phải lỗi thiết kế, mà là cái giá để có ít chuồng hơn bồ câu.",
                  title="Khi ε tiến về 0")
        for k in range(5):
            self.adv(0.8, FadeIn(rows[k]))
        self.pulse(rows[4].get_center(), CYAN, r=1.0)
        self.adv(0.7, FadeIn(n9))
        self.later(rows, n9)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Vẫn 16 khóa, n = 2, nhưng ε = 1/8.", 24, INK),
                   txt("Mỗi trạng thái phục vụ tối đa bao nhiêu tập?", 24, INK),
                   txt("Cần ít nhất bao nhiêu trạng thái và bao nhiêu bit?", 22, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: vẫn vũ trụ 16 khóa và tập 2 khóa, nhưng giờ epsilon bằng 1 phần 8. Mỗi trạng thái phục vụ được tối đa bao nhiêu tập S? Cần ít nhất bao nhiêu trạng thái, và bao nhiêu bit? Viết phép đếm của bạn ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
