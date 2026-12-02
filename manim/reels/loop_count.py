"""Reel 9:16 - Đếm bước hai vòng lặp lồng nhau: nhân đôi ra Θ(n), kiểu sàng ra Θ(n log n); bộ nhớ stack (14-03)."""
from math import log
from glow_reel import *  # noqa: F401,F403

C1 = ["i = 1", "while i <= n:", "    for j in 1..i: bước++", "    i = 2*i"]
C2 = ["for i in 1..n:", "    for j = i, 2i, 3i, … <= n:", "        bước++"]


def codebox(lines, col):
    g = VGroup(*[mono(s, 18, INK) for s in lines]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    return VGroup(SurroundingRectangle(g, color=col, buff=0.18, corner_radius=0.1, stroke_width=2), g)


def T2(n):
    return sum(n // i for i in range(1, n + 1))


class LoopCount(GlowReel):
    REEL_TITLE = "Đếm bước, đừng đoán"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel đếm bước hai vòng lặp lồng nhau (14-03)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        k1 = codebox(C1, CYAN).move_to([0, 4.2, 0])
        k2 = codebox(C2, PEACH).move_to([0, 2.2, 0])
        q = txt("Vòng nào chạy nhiều bước hơn? Đoán thử!", 24, GOLD).move_to([0, 0.6, 0])
        self.beat("hook", "Hai đoạn code, hai vòng lặp lồng nhau",
                  "Hai đoạn code, mỗi đoạn có hai vòng lặp lồng nhau. Đoạn trên nhân đôi i mỗi lần, đoạn dưới cho j nhảy cóc theo bước i. Nhìn qua thì đoạn trên giống n log n. Bạn đoán xem, đoạn nào chạy nhiều bước hơn?",
                  FadeIn(k1), FadeIn(k2))
        self.pen(rect_points(k1, 0.2), 2.5, CYAN, trail=0.6, lit=False)
        self.adv(2.6)
        self.pen(rect_points(k2, 0.2), 2.5, PEACH, trail=0.6, lit=False)
        self.adv(2.6, FadeIn(q))
        self.orbit_box(q, GOLD, period=5.0)
        self.later(k1, k2, q)

        # 2 ---- vòng 1 với n = 16
        rows = [1, 2, 4, 8, 16]
        sq = 0.36
        blocks = VGroup()
        tot = ValueTracker(0)
        num = always_redraw(lambda: mono(f"tổng = {int(round(tot.get_value()))} bước", 26, CYAN).move_to([0, -0.6, 0]))
        rl = VGroup(*[mono(f"i={r}", 18, SOFT).move_to([-3.55, 4.6 - 0.6 * k, 0]) for k, r in enumerate(rows)])
        self.beat("loop1", "Vòng 1, n = 16: i = 1, 2, 4, 8, 16",
                  "Chạy thử đoạn trên với n bằng 16. i lần lượt là 1, 2, 4, 8, 16, và mỗi lần vòng trong chạy đúng i bước. Mỗi ô vuông là một bước. Đếm hết: một cộng hai cộng bốn cộng tám cộng mười sáu, bằng 31.",
                  FadeIn(rl), title="Vòng 1: i nhân đôi")
        self.add(num)
        s = 0
        for k, r in enumerate(rows):
            y = 4.6 - 0.6 * k
            row = VGroup(*[Square(sq * 0.9, stroke_width=0, fill_color=spectral_n(k, 5), fill_opacity=0.85)
                           .move_to([-3.0 + sq * m, y, 0]) for m in range(r)])
            blocks.add(row)
            self.pen([[-3.0, y, 0], [-3.0 + sq * (r - 1), y, 0]], 0.3 + 0.08 * r, spectral_n(k, 5), lit=False, trail=0.4)
            s += r
            self.adv(0.4 + 0.08 * r, FadeIn(row, lag_ratio=0.5), tot.animate.set_value(s))
            self.adv(0.4)
        f2 = mono("1 + 2 + 4 + 8 + 16 = 31 = 2n − 1", 24, LIME).move_to([0, -1.4, 0])
        self.adv(0.7, FadeIn(f2))
        self.later(f2, num, rl)

        # 3 ---- lần cuối chiếm hơn nửa
        last = blocks[-1]
        rest = VGroup(*blocks[:-1])
        f3 = VGroup(txt("hàng cuối: 16 ô", 24, PINK), txt("tất cả hàng trước cộng lại: 15 ô", 24, SOFT)).arrange(DOWN, buff=0.2).move_to([0, 0.4, 0])
        n3 = txt("→ Θ(n), không phải n log n", 26, GOLD).move_to([0, -1.0, 0])
        self.beat("dominant", "Hàng cuối cùng lớn hơn tất cả hàng trước cộng lại",
                  "Bí mật nằm ở hàng cuối. Hàng 16 có mười sáu ô, còn tất cả các hàng trước cộng lại chỉ có mười lăm. Với cấp số nhân, số hạng cuối luôn chiếm hơn một nửa tổng. Nên tổng chỉ cỡ 2n, tức Theta của n.",
                  title="Cấp số nhân")
        self.adv(1.2, rest.animate.arrange(RIGHT, buff=0.02).move_to([0, 3.0, 0]),
                 last.animate.arrange(RIGHT, buff=0.02).move_to([0, 2.2, 0]))
        b1 = Brace(last, DOWN, color=PINK)
        self.adv(0.6, FadeIn(b1))
        self.adv(0.6, FadeIn(f3))
        self.pen([last.get_left(), last.get_right()], 1.6, PINK, lit=False, trail=0.6)
        self.adv(1.8)
        self.adv(0.6, FadeIn(n3))
        self.orbit_box(n3, GOLD, period=5.0)
        self.later(blocks, b1, f3, n3)

        # 4 ---- vòng 2, n = 12
        N = 12
        xs = [-3.3 + 0.6 * (j - 1) for j in range(1, N + 1)]
        axis = VGroup(*[mono(str(j), 16, DIM).move_to([xs[j - 1], 5.1, 0]) for j in range(1, N + 1)])
        dots = VGroup()
        tot2 = ValueTracker(0)
        num2 = always_redraw(lambda: mono(f"tổng = {int(round(tot2.get_value()))} bước", 26, PEACH).move_to([0, -1.0, 0]))
        self.beat("loop2", "Vòng 2, n = 12: j nhảy cóc theo bước i",
                  "Giờ đoạn dưới với n bằng 12. i bằng 1, j đi qua cả mười hai số. i bằng 2, j nhảy 2, 4, 6, tới 12: sáu bước. i bằng 3: bốn bước. Càng về sau, j nhảy càng xa, chỉ chạm được vài số. Tổng cộng 35 bước.",
                  FadeIn(axis), title="Vòng 2: kiểu sàng")
        self.add(num2)
        s = 0
        for i in range(1, N + 1):
            y = 4.6 - 0.42 * (i - 1)
            js = list(range(i, N + 1, i))
            row = VGroup(*[Dot([xs[j - 1], y, 0], radius=0.09, color=spectral(i / N)) for j in js])
            dots.add(row)
            s += len(js)
            dur = 0.9 if i <= 4 else 0.45
            if len(js) > 1:
                self.pen([[xs[j - 1], y, 0] for j in js], dur, spectral(i / N), lit=False, trail=0.4)
            self.adv(dur, FadeIn(row, lag_ratio=0.4), tot2.animate.set_value(s))
        self.adv(0.4)
        self.later(num2)

        # 5 ---- điều hòa
        hb = VGroup(*[Rectangle(width=0.5, height=0.28 * (N // i), stroke_width=0, fill_color=spectral(i / N), fill_opacity=0.8)
                      .move_to([xs[i - 1], -0.6, 0], aligned_edge=DOWN) for i in range(1, N + 1)])
        curve = VMobject(stroke_color=GOLD, stroke_width=3).set_points_smoothly(
            [[xs[0] + 0.6 * (x - 1), -0.6 + 0.28 * N / x, 0] for x in np.linspace(1, N, 40)])
        f5 = mono("n/1 + n/2 + … + n/n = n·H(n) ≈ n ln n", 22, GOLD).move_to([0, -1.4, 0])
        self.beat("harmonic", "Số bước mỗi hàng: n/1, n/2, n/3, … là chuỗi điều hòa",
                  "Đếm theo hàng: hàng i có khoảng n chia i chấm. Dựng thành cột, các cột tạo đúng hình đường cong một chia x. Tổng là n nhân chuỗi điều hòa, một cộng một nửa cộng một phần ba, và chuỗi này lớn cỡ log n. Vậy đoạn dưới là n log n.",
                  title="Chuỗi điều hòa")
        for i in range(N):
            self.adv(0.3, ReplacementTransform(dots[i].copy(), hb[i]))
        self.adv(1.2, Create(curve))
        self.pen(curve.get_anchors()[::2], 2.0, GOLD, lit=False, trail=0.6)
        self.adv(2.2, FadeIn(f5))
        self.later(dots, axis, hb, curve, f5)

        # 6 ---- so sánh tăng trưởng
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 8, 2], x_length=6.4, y_length=3.6, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2}).move_to([0, 2.9, 0])
        xl = txt("log₂ n", 18, SOFT).next_to(ax.x_axis, DOWN, buff=0.15)
        yl = txt("số bước / n", 18, SOFT).next_to(ax.y_axis, UP, buff=0.1)
        p1 = [ax.c2p(k, (2 ** (k + 1) - 1) / 2 ** k) for k in range(0, 11)]
        p2 = [ax.c2p(k, T2(2 ** k) / 2 ** k) for k in range(0, 11)]
        l1 = VMobject(stroke_color=CYAN, stroke_width=3).set_points_as_corners(p1)
        l2 = VMobject(stroke_color=PEACH, stroke_width=3).set_points_as_corners(p2)
        lg = VGroup(txt("vòng 1: → 2 (đứng yên)", 20, CYAN), txt("vòng 2: tăng mãi như ln n", 20, PEACH)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0, -0.2, 0])
        n6 = mono(f"n = 1024: vòng 1 = 2047, vòng 2 = {T2(1024)}", 20, INK).move_to([0, -0.7, 0])
        self.beat("growth", "Chia số bước cho n: một đường nằm yên, một đường leo dốc",
                  "Đếm thật bằng máy cho n từ 1 tới 1024 rồi chia cho n. Vòng một dừng ở mức 2, đúng là Theta của n. Vòng hai cứ leo mãi theo log n. Với n bằng 1024, vòng một chạy khoảng hai nghìn bước, vòng hai hơn bảy nghìn.",
                  FadeIn(ax), FadeIn(xl), FadeIn(yl), title="Đếm bằng máy")
        self.pen(p1, 3.0, CYAN, lit=False, trail=0.6)
        self.adv(3.0, Create(l1, rate_func=linear))
        self.pen(p2, 3.0, PEACH, lit=False, trail=0.6)
        self.adv(3.0, Create(l2, rate_func=linear))
        self.adv(0.6, FadeIn(lg))
        self.adv(0.6, FadeIn(n6))
        self.later(ax, xl, yl, l1, l2, lg, n6)

        # 7 ---- quy trình 4 bước
        steps = ["1. chọn phép toán cơ bản", "2. vòng lặp → dấu tổng Σ", "3. tính gọn tổng / giải truy hồi", "4. đừng quên bộ nhớ"]
        sb = VGroup(*[VGroup(RoundedRectangle(width=6.0, height=0.7, corner_radius=0.15, color=spectral_n(k, 4), stroke_width=2),
                             txt(s, 22, INK)) for k, s in enumerate(steps)]).arrange(DOWN, buff=0.35).move_to([0, 2.9, 0])
        rules = VGroup(txt("cấp số cộng → Θ(n²)", 20, SOFT), txt("cấp số nhân → Θ(số hạng lớn nhất)", 20, SOFT),
                       txt("điều hòa → Θ(log n)", 20, SOFT)).arrange(DOWN, buff=0.12).move_to([0, -0.3, 0])
        self.beat("recipe", "Quy trình 4 bước cho mọi đoạn code",
                  "Gom lại thành quy trình bốn bước. Một, chọn phép toán cơ bản ở vòng sâu nhất. Hai, viết vòng lặp thành dấu tổng. Ba, tính gọn tổng bằng ba công thức bỏ túi: cấp số cộng, cấp số nhân, điều hòa. Bốn, đừng quên bộ nhớ.",
                  title="Quy trình 4 bước")
        for k in range(4):
            self.adv(0.7, FadeIn(sb[k], shift=UP * 0.2))
            self.pen(rect_points(sb[k][0], 0.0), 1.4, spectral_n(k, 4), lit=False, trail=0.5)
            self.adv(1.3)
        self.adv(0.7, FadeIn(rules))
        self.later(sb, rules)

        # 8 ---- bộ nhớ: stack
        frames = VGroup()
        lab8 = txt("merge sort n = 16: ngăn xếp đệ quy", 22, CYAN).move_to([0, 5.1, 0])
        self.beat("stack", "Bộ nhớ: mỗi lời gọi đệ quy chiếm một tầng ngăn xếp",
                  "Bước bốn: bộ nhớ. Mỗi lời gọi đệ quy đặt thêm một tầng lên ngăn xếp. Merge sort với 16 phần tử chia đôi bốn lần, nên ngăn xếp cao năm tầng, cỡ log n. Nhưng nó còn cần thêm một mảng phụ dài n để trộn.",
                  FadeIn(lab8), title="Đừng quên bộ nhớ")
        for d, n in enumerate([16, 8, 4, 2, 1]):
            f = VGroup(Rectangle(width=0.25 * n + 0.6, height=0.5, color=spectral_n(d, 5), fill_color=CELL, fill_opacity=1, stroke_width=2),
                       mono(f"sort({n})", 18, INK)).move_to([0, 4.3 - 0.6 * d, 0])
            frames.add(f)
            self.pulse(f.get_center(), spectral_n(d, 5), r=0.5)
            self.adv(0.8, FadeIn(f, shift=DOWN * 0.3))
        aux = VGroup(*[Square(0.34, stroke_color=PEACH, stroke_width=1.5, fill_color=CELL, fill_opacity=1) for _ in range(16)]).arrange(RIGHT, buff=0.04).move_to([0, 0.9, 0])
        al = txt("mảng phụ để trộn: n ô → O(n)", 20, PEACH).next_to(aux, DOWN, buff=0.2)
        sl = txt("ngăn xếp: log₂16 + 1 = 5 tầng → O(log n)", 20, CYAN).move_to([0, -0.5, 0])
        self.adv(0.8, FadeIn(sl))
        self.adv(1.0, FadeIn(aux, lag_ratio=0.1), FadeIn(al))
        self.adv(0.4, *[fr.animate.set_opacity(0.5) for fr in frames[1:]])
        self.later(frames, lab8, aux, al, sl)

        # 9 ---- vì sao quan trọng
        ns = [10 ** 3, 10 ** 6, 10 ** 9]
        rows9 = [("n", "Θ(n)", "Θ(n log n)"), ("10³", "10³", "≈ 10⁴"), ("10⁶", "10⁶", "≈ 2·10⁷"), ("10⁹", "10⁹", "≈ 3·10¹⁰")]
        tab = VGroup(*[VGroup(*[mono(c, 22, SOFT if r == 0 else INK).move_to([x, 4.4 - 0.6 * r, 0])
                                for c, x in zip(row, (-2.4, 0, 2.4))]) for r, row in enumerate(rows9)])
        n9 = txt("n = 10⁹: chênh nhau khoảng 30 lần", 24, GOLD).move_to([0, 1.6, 0])
        self.beat("scale", "Ở n = 10⁹, log n ≈ 30: chênh 30 lần",
                  "Chênh nhau một thừa số log n có đáng lo không? Với một nghìn phần tử thì gấp khoảng mười lần. Với một tỷ phần tử thì log n khoảng ba mươi: một bên chạy một giây, bên kia chạy nửa phút.",
                  FadeIn(tab[0]), title="Một thừa số log")
        for k in range(1, 4):
            self.pen([tab[k].get_left(), tab[k].get_right()], 1.2, spectral_n(k, 4), lit=False, trail=0.5)
            self.adv(1.4, FadeIn(tab[k]))
        self.adv(0.7, FadeIn(n9))
        self.orbit_box(n9, GOLD, period=5.0)
        self.later(tab, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("i nhân đôi: 1 + 2 + 4 + … + n = 2n − 1 = Θ(n)", 22, CYAN),
                   txt("j bước i: Σ ⌊n/i⌋ ≈ n·H(n) = Θ(n log n)", 22, PEACH)).arrange(DOWN, buff=0.28).move_to([0, 4.3, 0])
        k3 = codebox(["i = 1", "while i <= n:", "    for j in 1..i: bước++", "    i = 3*i"], GOLD).move_to([0, 2.3, 0])
        qz = VGroup(txt("Đố bạn: n = 81 thì chạy bao nhiêu bước?", 22, GOLD), txt("Và độ phức tạp là gì?", 22, INK)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: i nhân đôi cho tổng cấp số nhân, chỉ Theta của n; j nhảy theo bước i cho chuỗi điều hòa, Theta của n log n. Đố bạn: thay nhân đôi bằng nhân ba. Với n bằng 81, đoạn code chạy bao nhiêu bước, và độ phức tạp là gì?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(1.5, FadeIn(k3))
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(VGroup(k3, qz), 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
