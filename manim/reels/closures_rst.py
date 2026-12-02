"""Reel 9:16 - Bài thi mẫu: 4 tính chất và ba bao đóng r(R), s(R), t(R) (05-05)."""
from glow_reel import *  # noqa: F401,F403

R0 = {(1, 1), (1, 2), (2, 3), (3, 3)}
PN = {1: np.array([-2.4, 3.7, 0]), 2: np.array([0.2, 3.7, 0]), 3: np.array([-1.1, 1.55, 0])}
LD = {1: np.array([-0.5, 0.35, 0]), 2: np.array([0.5, 0.35, 0]), 3: np.array([0, -0.6, 0])}
NC = {1: SKY, 2: MINT, 3: PEACH}
MX, MY, MS = 2.75, 2.6, 0.72


def mp(i, j):
    return np.array([MX + (j - 2) * MS, MY - (i - 2) * MS, 0])


def seg(a, b, off=0.0):
    d = (PN[b] - PN[a]) / np.linalg.norm(PN[b] - PN[a])
    n = np.array([-d[1], d[0], 0]) * off
    return PN[a] + d * 0.42 + n, PN[b] - d * 0.42 + n


def loop_center(v):
    return PN[v] + LD[v] * 1.0


class ClosuresRst(GlowReel):
    REEL_TITLE = "Bài thi mẫu: quan hệ R"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel 4 tính chất và ba bao đóng của R (05-05)."

    def arc(self, a, b, col, off=0.0, dashed=False):
        if a == b:
            c = Circle(radius=0.26, color=col, stroke_width=2.6).move_to(loop_center(a))
            return DashedVMobject(c, num_dashes=14) if dashed else c
        s, e = seg(a, b, off)
        ar = Arrow(s, e, buff=0, color=col, stroke_width=3, max_tip_length_to_length_ratio=0.12)
        return ar

    def setcell(self, i, j, col):
        c = self.cells[(i, j)]
        lab = mono("1", 28, col).move_to(c)
        self.pulse(c.get_center(), col, r=0.5)
        self.adv(0.4, Transform(c[1], lab), c[0].animate.set_stroke(col))

    def construct(self):
        self.setup_reel()
        nodes = VGroup(*[node(str(v), PN[v], NC[v], r=0.4, size=28) for v in (1, 2, 3)])
        offs = {(1, 2): 0.13, (2, 1): 0.13, (2, 3): 0.13, (3, 2): 0.13}
        arcs = VGroup(*[self.arc(a, b, SOFT, offs.get((a, b), 0)) for a, b in sorted(R0)])
        rdef = mono("R = {(1,1), (1,2), (2,3), (3,3)}", 22, GOLD).move_to([0, 0.15, 0])

        # 1 ---- hook
        self.beat("hook", "Cho R trên {1, 2, 3}: giải trọn vẹn",
                  "Bài thi mẫu: cho tập 1, 2, 3 và quan hệ R gồm 1 với 1, 1 với 2, 2 với 3, 3 với 3. Yêu cầu: xác định bốn tính chất, rồi tìm ba bao đóng phản xạ, đối xứng và bắc cầu.",
                  FadeIn(nodes), FadeIn(rdef))
        for (a, b), ar in zip(sorted(R0), arcs):
            if a == b:
                self.pen(ring_points(loop_center(a), 0.26, 0.26, n=30), 0.9, NC[a], lit=False)
            else:
                s, e = seg(a, b, offs.get((a, b), 0))
                self.pen([s, e], 0.9, NC[a], lit=False)
            self.adv(0.9, Create(ar))
        self.adv(0.5)

        # 2 ---- ma trận
        self.cells = {}
        mat = VGroup()
        for i in (1, 2, 3):
            for j in (1, 2, 3):
                v = 1 if (i, j) in R0 else 0
                c = cell(str(v), mp(i, j), w=MS - 0.08, h=MS - 0.08, color=NC[i] if v else DIM, size=28,
                         label_color=NC[i] if v else DIM)
                self.cells[(i, j)] = c
                mat.add(c)
        ml = VGroup(*[txt(str(k), 20, NC[k]).move_to(mp(k, 1) + LEFT * 0.62) for k in (1, 2, 3)],
                    *[txt(str(k), 20, NC[k]).move_to(mp(1, k) + UP * 0.6) for k in (1, 2, 3)])
        self.beat("matrix", "Bước 1: viết ma trận M_R",
                  "Bước một: viết ma trận. Hàng 1 có số 1 ở cột 1 và cột 2. Hàng 2 chỉ có cột 3. Hàng 3 chỉ có cột 3. Mỗi mũi tên trên đồ thị là đúng một số 1 trong ma trận.",
                  FadeIn(ml), title="Bước 1: ma trận")
        for i in (1, 2, 3):
            for j in (1, 2, 3):
                if (i, j) in R0:
                    src = loop_center(i) if i == j else (seg(i, j)[0] + seg(i, j)[1]) / 2
                    self.pen([src, mp(i, j)], 0.8, NC[i], lit=False, pulse_end=True, pulse_r=0.4)
                    self.adv(0.5)
                self.adv(0.25, FadeIn(self.cells[(i, j)]))
        self.adv(0.6)

        # 3 ---- phản xạ
        v1 = txt("Phản xạ: KHÔNG, vì (2, 2) ∉ R", 26, WARN).move_to([0, -0.5, 0])
        self.beat("refl", "Phản xạ? Không: ô m22 = 0",
                  "Kiểm tra phản xạ: đường chéo phải toàn số 1. Ô hàng 2 cột 2 bằng 0, tức đỉnh 2 không có khuyên. Phản ví dụ: cặp 2, 2 không thuộc R. Vậy R không phản xạ.",
                  FadeOut(rdef), title="Bước 2: bốn tính chất")
        self.pen([mp(1, 1) + np.array([-0.4, 0.4, 0]), mp(3, 3) + np.array([0.4, -0.4, 0])], 1.8, GOLD, width=4)
        self.adv(1.0)
        self.pulse(mp(2, 2), WARN, r=0.6)
        self.adv(0.8)
        self.pen(ring_points(loop_center(2), 0.26, 0.26, n=30), 1.0, WARN, lit=False)
        self.adv(1.0)
        self.pulse(loop_center(2), WARN, r=0.5)
        self.adv(0.5, FadeIn(v1))

        # 4 ---- đối xứng
        v2 = txt("Đối xứng: KHÔNG, (1, 2) có mà (2, 1) không", 24, WARN).move_to([0, -1.05, 0])
        self.beat("sym", "Đối xứng? Không: thiếu (2, 1)",
                  "Đối xứng: lật ma trận qua đường chéo phải được chính nó. Ô 1, 2 bằng 1 nhưng ô 2, 1 bằng 0. Phản ví dụ: có 1 đến 2 nhưng không có đường về 2 đến 1.",
                  title="Đối xứng")
        self.pen([mp(1, 2), mp(2, 1)], 1.2, WARN, trail=0.5, pulse_end=True)
        self.adv(1.4)
        s, e = seg(2, 1, 0.13)
        self.pen([s, e], 1.0, WARN, lit=False)
        self.adv(1.0)
        self.adv(0.5, FadeIn(v2))

        # 5 ---- phản đối xứng & bắc cầu
        v3 = txt("Phản đối xứng: CÓ", 24, MINT).move_to([0, -1.6, 0])
        v4 = txt("Bắc cầu: KHÔNG, 1→2→3 mà (1, 3) ∉ R", 24, WARN).move_to([0, -2.15, 0])
        self.beat("anti", "Phản đối xứng: có.  Bắc cầu: không",
                  "Phản đối xứng: không có cặp i khác j nào mà cả hai ô i, j và j, i cùng bằng 1, nên Có. Bắc cầu: có 1 đến 2 và 2 đến 3, nhưng ô 1, 3 bằng 0. Thiếu cung tắt, nên Không.",
                  title="Hai tính chất còn lại")
        for (i, j) in [(1, 2), (1, 3), (2, 3)]:
            self.pen([mp(i, j), mp(j, i)], 0.7, SOFT, lit=False, trail=0.4)
            self.adv(0.75)
        self.adv(0.4, FadeIn(v3))
        self.pen([PN[1] + RIGHT * 0.42, PN[2] + LEFT * 0.42, PN[2] + DOWN * 0.35, PN[3] + UP * 0.4], 2.0, LIME,
                 width=4, lit_width=3)
        self.adv(2.0)
        self.pulse(mp(1, 3), WARN, r=0.6)
        self.adv(0.5, FadeIn(v4))
        self.later(v1, v2, v3, v4)

        # 6 ---- r(R)
        f6 = txt("r(R) = R ∪ {(2, 2)}", 30, GOLD).move_to([0, -0.8, 0])
        n6 = txt("thêm đúng một khuyên còn thiếu", 22, SOFT).move_to([0, -1.5, 0])
        self.beat("rclos", "Bao đóng phản xạ: thêm (2, 2)",
                  "Bước ba: bao đóng phản xạ nhỏ nhất. Chỉ cần thêm những khuyên còn thiếu, ở đây đúng một cặp 2, 2. r của R gồm 5 cặp.",
                  title="Bao đóng phản xạ")
        lp = self.arc(2, 2, GOLD)
        self.pen(ring_points(loop_center(2), 0.26, 0.26, n=30), 1.2, GOLD, lit=False)
        self.adv(1.2, Create(lp))
        self.setcell(2, 2, GOLD)
        self.adv(0.4, FadeIn(f6))
        self.adv(0.4, FadeIn(n6))
        self.orbit_box(f6, GOLD, period=5.0)
        self.later(f6, n6)

        # 7 ---- s(R)
        f7 = txt("s(R) = R ∪ {(2, 1), (3, 2)}", 30, PINK).move_to([0, -0.8, 0])
        n7 = txt("thêm chiều về cho mọi mũi tên một chiều", 22, SOFT).move_to([0, -1.5, 0])
        self.beat("sclos", "Bao đóng đối xứng: thêm (2, 1), (3, 2)",
                  "Bao đóng đối xứng: mỗi mũi tên một chiều cần thêm chiều về. 1 đến 2 cần 2 đến 1, 2 đến 3 cần 3 đến 2. Thêm đúng hai cặp, s của R có 6 cặp. Bản ma trận: lấy M hợp M chuyển vị.",
                  FadeOut(lp), title="Bao đóng đối xứng")
        self.cells[(2, 2)][1].become(mono("0", 28, DIM).move_to(self.cells[(2, 2)]))
        self.cells[(2, 2)][0].set_stroke(DIM)
        back = VGroup()
        for a, b in [(2, 1), (3, 2)]:
            s, e = seg(a, b, 0.13)
            ar = self.arc(a, b, PINK, 0.13)
            back.add(ar)
            self.pen([s, e], 1.0, PINK, lit=False, pulse_end=True)
            self.adv(1.0, Create(ar))
            self.setcell(a, b, PINK)
            self.adv(0.4)
        self.adv(0.4, FadeIn(f7))
        self.adv(0.4, FadeIn(n7))
        self.orbit_box(f7, PINK, period=5.0)
        self.later(f7, n7, back)

        # 8 ---- t(R)
        f8 = txt("t(R) = R ∪ {(1, 3)}", 30, LIME).move_to([0, -0.8, 0])
        self.beat("tclos", "Bao đóng bắc cầu: thêm (1, 3)",
                  "Bao đóng bắc cầu: tìm mọi đường đi chưa có cung tắt. Ở đây chỉ có 1 đến 2 đến 3, nên thêm đúng cặp 1, 3. t của R có 5 cặp.",
                  title="Bao đóng bắc cầu")
        for a, b in [(2, 1), (3, 2)]:
            self.cells[(a, b)][1].become(mono("0", 28, DIM).move_to(self.cells[(a, b)]))
            self.cells[(a, b)][0].set_stroke(DIM)
        self.pen([PN[1] + RIGHT * 0.42, PN[2] + LEFT * 0.42, PN[2] + DOWN * 0.35, PN[3] + UP * 0.4], 2.0, LIME,
                 width=4, lit_width=3)
        self.adv(2.0)
        sc = self.arc(1, 3, LIME)
        s, e = seg(1, 3)
        self.pen([s, e], 1.0, GOLD, lit=False, pulse_end=True)
        self.adv(1.0, Create(sc))
        self.setcell(1, 3, LIME)
        self.adv(0.4, FadeIn(f8))
        self.orbit_box(f8, LIME, period=5.0)
        self.later(f8)

        # 9 ---- kiểm tra t(R)
        T = R0 | {(1, 3)}
        paths = [(a, b, d) for a, b in sorted(T) for c, d in sorted(T) if b == c]
        f9 = txt(f"{len(paths)} đường 2 bước, tất cả đã có cung tắt", 24, MINT).move_to([0, -0.8, 0])
        self.beat("check", "Mọi đường 2 bước đều có cung tắt",
                  f"Kiểm tra lại t của R: liệt kê mọi đường đi hai bước, như 1 đến 1 đến 3, 1 đến 2 đến 3, 1 đến 3 đến 3. Có {len(paths)} đường, và với mỗi đường, ô đầu cuối trong ma trận đều đã bằng 1. Hoàn tất.",
                  title="Kiểm tra t(R)")
        lab = None
        for k, (a, b, d) in enumerate(paths):
            pts = []
            for u, v in [(a, b), (b, d)]:
                if u == v:
                    pts += [PN[u], loop_center(u) + LD[u] * 0.5, PN[u]]
                else:
                    pts += list(seg(u, v))
            self.pen(pts, 1.0, spectral_n(k, len(paths)), lit=False, trail=0.4)
            nl = mono(f"{a}→{b}→{d}  ⇒  ({a},{d}) ✓", 24, spectral_n(k, len(paths))).move_to([0, -1.6, 0])
            self.adv(0.3, FadeIn(nl) if lab is None else FadeTransform(lab, nl))
            lab = nl
            self.adv(0.7)
            self.pulse(mp(a, d), MINT, r=0.45)
            self.adv(0.4)
        self.adv(0.4, FadeIn(f9))
        self.later(f9, lab, nodes, arcs, sc, mat, ml)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Q = {(1, 2), (2, 3), (3, 1)} trên {1, 2, 3}", 24, INK),
                   txt("Bao đóng bắc cầu t(Q) có bao nhiêu cặp?", 24, INK),
                   txt("Có cần thêm cả khuyên không?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: Q gồm 1 đến 2, 2 đến 3, 3 đến 1, một vòng tròn. Bao đóng bắc cầu của Q có bao nhiêu cặp? Có phải thêm cả khuyên không? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        tri = {1: np.array([0, 0.6, 0]), 2: np.array([1.2, -1.2, 0]), 3: np.array([-1.2, -1.2, 0])}
        cyc = VGroup(*[node(str(v), tri[v], NC[v], r=0.32, size=22) for v in (1, 2, 3)])
        self.adv(0.5, FadeIn(cyc))
        for rep in range(3):
            self.pen([tri[1], tri[2], tri[3], tri[1]], 2.4, spectral_n(rep, 3), trail=0.7, lit_opacity=0.4)
            self.adv(2.6)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
