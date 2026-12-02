"""Reel 9:16 - Chẩn đoán 4 tính chất trên 3 quan hệ 3 x 3 (05-02)."""
from glow_reel import *  # noqa: F401,F403

RELS = {
    "R1": {(1, 1), (2, 2), (3, 3), (1, 2)},
    "R2": {(1, 1), (2, 2), (3, 3)},
    "R3": {(1, 2), (2, 3)},
}
NAMES = ["R1", "R2", "R3"]
GXS = [-2.9, 0.0, 2.9]
GY = 3.05
OFF = {1: np.array([0, 0.72, 0]), 2: np.array([-0.78, -0.5, 0]), 3: np.array([0.78, -0.5, 0])}
LOOPDIR = {1: UP, 2: LEFT, 3: RIGHT}
RC = [CYAN, MINT, PINK]


def P(g, v):
    return np.array([GXS[g], GY, 0]) + OFF[v]


def refl(R):
    return all((a, a) in R for a in (1, 2, 3))


def sym(R):
    return all((b, a) in R for a, b in R)


def antisym(R):
    return all(not ((b, a) in R and a != b) for a, b in R)


def trans(R):
    return all((a, d) in R for a, b in R for c, d in R if b == c)


class RelationProps(GlowReel):
    REEL_TITLE = "Bốn tính chất của quan hệ"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel chẩn đoán 4 tính chất quan hệ (05-02)."

    def graph(self, g):
        R = RELS[NAMES[g]]
        col = RC[g]
        nodes = VGroup(*[node(str(v), P(g, v), col, r=0.27, size=20) for v in (1, 2, 3)])
        arcs = VGroup()
        for a, b in sorted(R):
            if a == b:
                c = Circle(radius=0.17, color=col, stroke_width=2.2).move_to(P(g, a) + LOOPDIR[a] * 0.42)
                arcs.add(c)
            else:
                d = (P(g, b) - P(g, a)) / np.linalg.norm(P(g, b) - P(g, a))
                arcs.add(Arrow(P(g, a) + d * 0.3, P(g, b) - d * 0.3, buff=0, color=col, stroke_width=2.6,
                               max_tip_length_to_length_ratio=0.2))
        name = txt(NAMES[g], 24, col).move_to([GXS[g], GY + 1.4, 0])
        return VGroup(arcs, nodes, name)

    def verdicts(self, fn):
        out = VGroup()
        for g in range(3):
            ok = fn(RELS[NAMES[g]])
            out.add(txt("Đúng" if ok else "Sai", 26, MINT if ok else WARN).move_to([GXS[g], 1.55, 0]))
        return out

    def construct(self):
        self.setup_reel()
        graphs = VGroup(*[self.graph(g) for g in range(3)])

        # 1 ---- hook
        defs = VGroup(*[mono(f"{n} = " + "{" + ", ".join(f"({a},{b})" for a, b in sorted(RELS[n])) + "}", 18,
                             RC[i]) for i, n in enumerate(NAMES)]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        defs.move_to([0, 0.4, 0])
        self.beat("hook", "3 quan hệ trên {1, 2, 3}, 4 phép thử",
                  "Trên tập 1, 2, 3, xét ba quan hệ. R1 gồm ba khuyên và cặp 1, 2. R2 chỉ có ba khuyên, là quan hệ đồng nhất. R3 gồm 1 đến 2 và 2 đến 3. Ta chẩn đoán bốn tính chất, mỗi kết luận Sai phải có phản ví dụ.",
                  FadeIn(graphs), FadeIn(defs))
        for g in range(3):
            self.pulse(graphs[g][2].get_center(), RC[g], r=0.7)
            self.adv(0.7)
        for g in range(3):
            self.pen(ring_points([GXS[g], GY - 0.05], 1.3, 1.15, n=40), 2.0, RC[g], trail=0.6, lit_opacity=0.35)
            self.adv(0.8)
        self.adv(1.2)
        self.later(defs)

        # 2 ---- phản xạ
        rule = txt("mọi a: (a, a) ∈ R  (đủ khuyên)", 24, SOFT).move_to([0, 0.5, 0])
        self.beat("refl", "Phản xạ: đỉnh nào cũng có khuyên",
                  "Phản xạ: mọi đỉnh phải có khuyên. R1 và R2 đủ ba khuyên nên Đúng. R3 không có khuyên nào, phản ví dụ: thiếu cặp 1, 1. Vậy R3 Sai.",
                  FadeIn(rule), title="Phản xạ")
        for g in range(3):
            R = RELS[NAMES[g]]
            for v in (1, 2, 3):
                p = P(g, v) + LOOPDIR[v] * 0.42
                self.pen([P(g, v), p], 0.35, GOLD, lit=False, trail=0.25, radius=0.03, halo=0.12)
                self.adv(0.35)
                self.pulse(p, MINT if (v, v) in R else WARN, r=0.35)
            self.adv(0.2)
        v2 = self.verdicts(refl)
        self.adv(0.6, FadeIn(v2))
        ce = txt("R3: thiếu (1, 1)", 24, WARN).move_to([0, -0.3, 0])
        self.adv(0.5, FadeIn(ce))
        self.later(rule, v2, ce)

        # 3 ---- đối xứng
        rule = txt("(a, b) ∈ R  ⇒  (b, a) ∈ R", 24, SOFT).move_to([0, 0.5, 0])
        self.beat("sym", "Đối xứng: mũi tên nào cũng có chiều về",
                  "Đối xứng: có mũi tên a đến b thì phải có mũi tên ngược b về a. R1 có 1 đến 2 nhưng thiếu 2 về 1, Sai. R2 chỉ có khuyên, khuyên tự đối xứng, Đúng. R3 có 1 đến 2, thiếu chiều về, Sai.",
                  FadeIn(rule), title="Đối xứng")
        ghosts = VGroup()
        for g in range(3):
            R = RELS[NAMES[g]]
            for a, b in sorted(R):
                if a == b:
                    continue
                d = (P(g, b) - P(g, a)) / np.linalg.norm(P(g, b) - P(g, a))
                self.pen([P(g, a) + d * 0.3, P(g, b) - d * 0.3], 0.6, RC[g], lit=False)
                self.adv(0.6)
                if (b, a) not in R:
                    gh = DashedLine(P(g, b) - d * 0.3 + np.array([d[1], -d[0], 0]) * 0.15,
                                     P(g, a) + d * 0.3 + np.array([d[1], -d[0], 0]) * 0.15, color=WARN,
                                     stroke_width=2.4, dash_length=0.08)
                    ghosts.add(gh)
                    self.pen([gh.get_start(), gh.get_end()], 0.6, WARN, lit=False)
                    self.adv(0.6, FadeIn(gh))
                    self.pulse(gh.get_center(), WARN, r=0.45)
                    self.adv(0.3)
        v3 = self.verdicts(sym)
        self.adv(0.6, FadeIn(v3))
        ce = txt("có (1, 2) nhưng thiếu (2, 1)", 24, WARN).move_to([0, -0.3, 0])
        self.adv(0.5, FadeIn(ce))
        self.later(rule, v3, ce, ghosts)

        # 4 ---- phản đối xứng
        rule = txt("a ≠ b: không có cả (a, b) lẫn (b, a)", 24, SOFT).move_to([0, 0.5, 0])
        self.beat("anti", "Phản đối xứng: không cặp nào đi hai chiều",
                  "Phản đối xứng: với hai đỉnh khác nhau, không được có mũi tên cả hai chiều. Soi cả ba quan hệ, không có cặp nào đi hai chiều. Cả ba đều Đúng, kể cả R2.",
                  FadeIn(rule), title="Phản đối xứng")
        for g in range(3):
            pts = [P(g, 1), P(g, 2), P(g, 3), P(g, 1)]
            self.pen(pts, 2.4, RC[g], trail=0.6, lit_opacity=0.4)
            self.adv(2.6)
        v4 = self.verdicts(antisym)
        for g in range(3):
            self.pulse(v4[g].get_center(), MINT, r=0.6)
        self.adv(0.6, FadeIn(v4))
        self.later(rule, v4)

        # 5 ---- bắc cầu
        rule = txt("(a, b), (b, c) ∈ R  ⇒  (a, c) ∈ R", 24, SOFT).move_to([0, 0.5, 0])
        self.beat("trans", "Bắc cầu: đi 2 bước phải có cung tắt",
                  "Bắc cầu: cứ đi được hai bước a đến b đến c thì phải có cung tắt a đến c. R1: các đường hai bước đều kết thúc ở cặp đã có. R2 hiển nhiên Đúng. R3 đi 1 đến 2 đến 3 nhưng thiếu 1 đến 3, Sai.",
                  FadeIn(rule), title="Bắc cầu")
        self.pen([P(0, 1) + UP * 0.25, P(0, 1) + UP * 0.6, P(0, 1) + UP * 0.25, P(0, 2)], 1.6, CYAN, trail=0.5)
        self.adv(1.8)
        self.pulse(P(0, 2), MINT, r=0.45)
        self.adv(0.4)
        self.pen([P(1, 1), P(1, 1) + UP * 0.6, P(1, 1)], 1.0, MINT, lit=False)
        self.adv(1.2)
        self.pen([P(2, 1), P(2, 2), P(2, 3)], 1.8, PINK, trail=0.5, lit_width=3)
        self.adv(1.8)
        gh = DashedLine(P(2, 1) + RIGHT * 0.2 + DOWN * 0.15, P(2, 3) + UP * 0.25, color=WARN, stroke_width=2.4,
                         dash_length=0.08)
        self.pen([gh.get_start(), gh.get_end()], 0.7, WARN, lit=False)
        self.adv(0.7, FadeIn(gh))
        self.pulse(gh.get_center(), WARN, r=0.6)
        v5 = self.verdicts(trans)
        self.adv(0.6, FadeIn(v5))
        ce = txt("R3: có 1→2→3 nhưng thiếu (1, 3)", 24, WARN).move_to([0, -0.3, 0])
        self.adv(0.5, FadeIn(ce))
        self.later(rule, v5, ce, gh)

        # 6 ---- bảng
        cols = ["PX", "ĐX", "PĐX", "BC"]
        fns = [refl, sym, antisym, trans]
        cx = [-1.2, 0.3, 1.8, 3.3]
        ry = [0.6, -0.35, -1.3]
        hdr = VGroup(*[txt(c, 22, GOLD).move_to([cx[k], 1.45, 0]) for k, c in enumerate(cols)])
        rl = VGroup(*[txt(n, 24, RC[i]).move_to([-3.0, ry[i], 0]) for i, n in enumerate(NAMES)])
        self.beat("table", "Bảng chẩn đoán: 3 quan hệ × 4 tính chất",
                  "Gom lại thành bảng. R1: phản xạ, phản đối xứng, bắc cầu, nhưng không đối xứng. R2 đúng cả bốn. R3 chỉ phản đối xứng. Mỗi ô Sai đều đã có một phản ví dụ cụ thể.",
                  FadeIn(hdr), FadeIn(rl), title="Bảng kết quả")
        marks = VGroup()
        for i in range(3):
            self.pen([[-2.5, ry[i], 0], [3.8, ry[i], 0]], 2.4, RC[i], lit=False, trail=0.6)
            for k in range(4):
                self.adv(0.55)
                ok = fns[k](RELS[NAMES[i]])
                m = txt("✓" if ok else "✗", 32, MINT if ok else WARN).move_to([cx[k], ry[i], 0])
                marks.add(m)
                self.add(m)
                self.pulse(m.get_center(), MINT if ok else WARN, r=0.4)
            self.adv(0.4)
        self.later(hdr, rl, marks, graphs)

        # 7 ---- R2 vừa đối xứng vừa phản đối xứng
        def mat(R, cx0, cy0, col, s=0.8):
            g = VGroup()
            cells = {}
            for i in range(3):
                for j in range(3):
                    v = 1 if (i + 1, j + 1) in R else 0
                    c = cell(str(v), [cx0 + (j - 1) * s, cy0 - (i - 1) * s, 0], w=s - 0.08, h=s - 0.08,
                             color=col if v else DIM, size=26, label_color=col if v else DIM)
                    g.add(c)
                    cells[(i, j)] = c
            return g, cells
        m2, c2 = mat(RELS["R2"], -1.8, 2.6, MINT)
        m2t, _ = mat(RELS["R2"], 1.8, 2.6, MINT)
        l2 = txt("M_R2", 22, MINT).move_to([-1.8, 4.0, 0])
        l2t = txt("(M_R2)ᵀ", 22, MINT).move_to([1.8, 4.0, 0])
        eq = txt("=", 36, GOLD).move_to([0, 2.6, 0])
        self.beat("both", "R2: vừa đối xứng vừa phản đối xứng",
                  "Điểm đáng nhớ: R2 vừa đối xứng vừa phản đối xứng. Ma trận của nó là ma trận đơn vị, lật qua đường chéo vẫn y nguyên. Các cặp trên đường chéo không bao giờ vi phạm phản đối xứng.",
                  FadeIn(m2), FadeIn(l2), title="Không mâu thuẫn")
        self.pen([c2[(0, 0)].get_center() + np.array([-0.45, 0.45, 0]),
                  c2[(2, 2)].get_center() + np.array([0.45, -0.45, 0])], 1.6, GOLD, width=4, lit_width=3.4)
        self.adv(1.6)
        self.adv(1.4, TransformFromCopy(m2, m2t), FadeIn(l2t), FadeIn(eq))
        self.pulse(eq.get_center(), GOLD, r=0.8)
        self.adv(0.6)
        t7 = VGroup(txt("đối xứng:  M = Mᵀ", 24, MINT), txt("phản đối xứng: ngoài chéo không có cặp 1 đối nhau", 22, MINT)
                    ).arrange(DOWN, buff=0.2).move_to([0, 0.4, 0])
        self.adv(0.6, FadeIn(t7))
        self.orbit_box(t7, MINT, period=6.0)
        self.later(m2, m2t, l2, l2t, eq, t7)

        # 8 ---- R1: M ≠ Mᵀ
        m1, c1 = mat(RELS["R1"], -1.8, 2.6, CYAN)
        R1T = {(b, a) for a, b in RELS["R1"]}
        m1t, c1t = mat(R1T, 1.8, 2.6, CYAN)
        l1 = txt("M_R1", 22, CYAN).move_to([-1.8, 4.0, 0])
        l1t = txt("(M_R1)ᵀ", 22, CYAN).move_to([1.8, 4.0, 0])
        neq = txt("≠", 36, WARN).move_to([0, 2.6, 0])
        self.beat("mt", "Đối xứng ⇔ M = Mᵀ:  R1 trượt",
                  "Kiểm tra đối xứng bằng ma trận: lật qua đường chéo rồi so. Với R1, số 1 ở hàng 1 cột 2 lật xuống hàng 2 cột 1, nơi ma trận gốc là 0. M khác M chuyển vị, nên R1 không đối xứng.",
                  FadeIn(m1), FadeIn(l1), title="Đối xứng bằng ma trận")
        self.adv(0.6)
        self.adv(1.4, TransformFromCopy(m1, m1t), FadeIn(l1t))
        self.pen([c1[(0, 1)].get_center(), c1t[(1, 0)].get_center()], 1.4, WARN, trail=0.5, pulse_end=True)
        self.adv(1.4)
        self.pen([c1t[(1, 0)].get_center(), [0, 3.6, 0], c1[(1, 0)].get_center()], 1.4, WARN, trail=0.5,
                 pulse_end=True, lit_opacity=0.5)
        self.adv(1.4)
        self.adv(0.5, FadeIn(neq))
        t8 = txt("ô (2, 1): 0 trong M, 1 trong Mᵀ", 24, WARN).move_to([0, 0.5, 0])
        self.adv(0.5, FadeIn(t8))
        self.later(m1, m1t, l1, l1t, neq, t8)

        # 9 ---- R3: M² có ô mà M không có
        m3, c3 = mat(RELS["R3"], -1.8, 2.6, PINK)
        R3 = RELS["R3"]
        R3sq = {(a, d) for a, b in R3 for c, d in R3 if b == c}
        m3s, c3s = mat(R3sq, 1.8, 2.6, GOLD)
        l3 = txt("M_R3", 22, PINK).move_to([-1.8, 4.0, 0])
        l3s = txt("M_R3 ⊙ M_R3", 22, GOLD).move_to([1.8, 4.0, 0])
        self.beat("msq", "Bắc cầu ⇔ M² ≤ M:  R3 trượt",
                  "Bắc cầu cũng kiểm tra được bằng ma trận: tích Boolean M nhân M ghi lại mọi đường đi hai bước. R3 bình phương có số 1 ở hàng 1 cột 3, nhưng M gốc là 0 ở đó. Thiếu đúng cặp 1, 3.",
                  FadeIn(m3), FadeIn(l3), title="Bắc cầu bằng ma trận")
        self.adv(0.4)
        self.pen([c3[(0, 0)].get_center(), c3[(0, 1)].get_center(), c3[(0, 2)].get_center()], 1.2, PINK, lit=False)
        self.pen([c3[(0, 2)].get_center() + RIGHT * 0.5, c3[(1, 2)].get_center() + RIGHT * 0.5,
                  c3[(2, 2)].get_center() + RIGHT * 0.5], 1.2, CYAN, lit=False, delay=1.2)
        self.adv(2.6)
        self.adv(1.0, FadeIn(m3s), FadeIn(l3s))
        self.pulse(c3s[(0, 2)].get_center(), GOLD, r=0.6)
        self.adv(0.4)
        self.pen([c3s[(0, 2)].get_center(), [0, 3.7, 0], c3[(0, 2)].get_center()], 1.4, WARN, pulse_end=True,
                 lit_opacity=0.5)
        self.adv(1.4)
        self.pulse(c3[(0, 2)].get_center(), WARN, r=0.7)
        t9 = txt("1 → 2 → 3 có, nhưng (1, 3) ∉ R3", 24, WARN).move_to([0, 0.5, 0])
        self.adv(0.5, FadeIn(t9))
        self.later(m3, m3s, l3, l3s, t9)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Thêm ít nhất bao nhiêu cặp", 24, INK),
                   txt("để R3 trở thành bắc cầu?", 24, INK),
                   txt("Và để R3 vừa phản xạ vừa đối xứng?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 2.5, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: cần thêm ít nhất bao nhiêu cặp để R3 trở thành bắc cầu? Và cần thêm bao nhiêu cặp để R3 vừa phản xạ vừa đối xứng? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
