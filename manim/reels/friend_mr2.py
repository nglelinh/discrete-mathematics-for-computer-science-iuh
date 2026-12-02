"""Reel 9:16 - "Bạn có thể biết" bằng bình phương ma trận quan hệ M_R^2 (05-06)."""
from glow_reel import *  # noqa: F401,F403

PPL = ["An", "Bình", "Chi", "Dũng"]
PC = [SKY, MINT, PEACH, PINK]
E = [(0, 1), (0, 2), (1, 3), (2, 3)]
M = np.zeros((4, 4), dtype=int)
for a, b in E:
    M[a, b] = M[b, a] = 1
M2 = M @ M
GP = [np.array(p) for p in ([-3.0, 4.2, 0], [-0.9, 4.2, 0], [-3.0, 2.0, 0], [-0.9, 2.0, 0])]


def mpos(c, i, j, s=0.62):
    return np.array([c[0] + (j - 1.5) * s, c[1] - (i - 1.5) * s, 0])


class FriendMr2(GlowReel):
    REEL_TITLE = "Bạn có thể biết?"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel gợi ý kết bạn bằng M_R bình phương (05-06)."

    def matrix(self, A, c, col, label, s=0.62):
        cells = {}
        g = VGroup()
        for i in range(4):
            for j in range(4):
                v = int(A[i, j])
                cc = cell(str(v), mpos(c, i, j, s), w=s - 0.07, h=s - 0.07, color=col if v else DIM, size=22,
                          label_color=col if v else DIM)
                cells[(i, j)] = cc
                g.add(cc)
        lab = txt(label, 22, col).move_to(np.array([c[0], c[1], 0]) + UP * (2 * s + 0.62))
        heads = VGroup(*[txt(PPL[k][0], 16, PC[k]).move_to(mpos(c, k, 0, s) + LEFT * (s * 0.85)) for k in range(4)],
                       *[txt(PPL[k][0], 16, PC[k]).move_to(mpos(c, 0, k, s) + UP * (s * 0.8)) for k in range(4)])
        return g, cells, VGroup(lab, heads)

    def edge_pts(self, a, b):
        d = (GP[b] - GP[a]) / np.linalg.norm(GP[b] - GP[a])
        return GP[a] + d * 0.5, GP[b] - d * 0.5

    def construct(self):
        self.setup_reel()
        people = VGroup(*[node(PPL[k], GP[k], PC[k], r=0.48, size=18) for k in range(4)])
        edges = VGroup(*[Line(*self.edge_pts(a, b), color=SOFT, stroke_width=2.6) for a, b in E])

        # 1 ---- hook
        miss = DashedLine(*self.edge_pts(0, 3), color=WARN, stroke_width=2.4, dash_length=0.1)
        q = txt("An – Dũng: chưa là bạn", 26, WARN).move_to([-1.95, 0.6, 0])
        self.beat("hook", "4 người, 4 cặp bạn: gợi ý ai cho An?",
                  "Mạng xã hội nhỏ có bốn người: An, Bình, Chi, Dũng. Bốn cặp bạn: An với Bình, An với Chi, Bình với Dũng, Chi với Dũng. An và Dũng chưa kết bạn. Hệ thống nên gợi ý ai cho An?",
                  FadeIn(people))
        for k, (a, b) in enumerate(E):
            self.pen(list(self.edge_pts(a, b)), 0.8, PC[a], lit=False)
            self.adv(0.8, Create(edges[k]))
        self.adv(0.5)
        self.pen(list(self.edge_pts(0, 3)), 1.0, WARN, lit=False)
        self.adv(1.0, Create(miss))
        self.adv(0.5, FadeIn(q))
        self.later(q)

        # 2 ---- ma trận kề
        MC = (2.35, 3.0)
        mg, mc, ml = self.matrix(M, MC, GOLD, "M_R")
        self.beat("adj", "Ma trận kề đối xứng M_R",
                  "Viết quan hệ bạn bè thành ma trận kề 4 nhân 4. Ô i, j bằng 1 khi i và j là bạn. Vì tình bạn hai chiều, ma trận đối xứng qua đường chéo.",
                  FadeIn(ml), title="Ma trận kề")
        for i in range(4):
            for j in range(4):
                if M[i, j]:
                    a, b = (i, j)
                    p, r = self.edge_pts(a, b)
                    self.pen([(p + r) / 2, mc[(i, j)].get_center()], 0.6, PC[i], lit=False, trail=0.35)
                    self.adv(0.3)
                self.adv(0.15, FadeIn(mc[(i, j)]))
        self.pen([mpos(MC, 0, 0) + np.array([-0.3, 0.3, 0]), mpos(MC, 3, 3) + np.array([0.3, -0.3, 0])], 1.4, GOLD,
                 lit_opacity=0.5)
        self.adv(1.6)

        # 3 ---- bạn chung = đường 2 bước
        c3 = txt("An → Bình → Dũng,   An → Chi → Dũng", 22, LIME).move_to([0, 0.6, 0])
        c3b = txt("2 đường độ dài 2  =  2 bạn chung", 26, GOLD).move_to([0, -0.1, 0])
        self.beat("paths", "Bạn chung = đường đi độ dài 2",
                  "Một người bạn chung chính là một đường đi hai bước. Từ An qua Bình đến Dũng, và từ An qua Chi đến Dũng. Có đúng 2 đường, nghĩa là An và Dũng có 2 bạn chung.",
                  title="Đường đi 2 bước")
        for rep in range(2):
            self.pen([GP[0] + RIGHT * 0.5, GP[1] + LEFT * 0.5, GP[1] + DOWN * 0.5, GP[3] + UP * 0.5], 2.0, LIME,
                     width=4, lit_width=3, pulse_end=True)
            self.adv(2.0)
            self.pen([GP[0] + DOWN * 0.5, GP[2] + UP * 0.5, GP[2] + RIGHT * 0.5, GP[3] + LEFT * 0.5], 2.0, CYAN,
                     width=4, lit_width=3, pulse_end=True)
            self.adv(2.0)
            if rep == 0:
                self.adv(0.5, FadeIn(c3))
        self.adv(0.5, FadeIn(c3b))
        self.later(c3, c3b)

        # 4 ---- tính ô (1, 4)
        def dot_cell(i, j, y):
            terms = [f"{M[i, k]}·{M[k, j]}" for k in range(4)]
            row = VGroup()
            for k in range(4):
                self.pen([mc[(i, k)].get_center(), mc[(k, j)].get_center()], 0.6,
                         LIME if M[i, k] * M[k, j] else DIM, lit=False, trail=0.35)
                t = mono(terms[k], 24, LIME if M[i, k] * M[k, j] else DIM)
                row.add(t)
                if k < 3:
                    row.add(mono("+", 24, SOFT))
                self.adv(0.7)
            row.add(mono(f"= {M2[i, j]}", 26, GOLD))
            row.arrange(RIGHT, buff=0.15).move_to([0, y, 0])
            self.adv(0.8, FadeIn(row, lag_ratio=0.1))
            return row

        rowhl = SurroundingRectangle(VGroup(*[mc[(0, k)] for k in range(4)]), color=SKY, buff=0.04, stroke_width=2.4)
        colhl = SurroundingRectangle(VGroup(*[mc[(k, 3)] for k in range(4)]), color=PINK, buff=0.04, stroke_width=2.4)
        self.beat("cell14", "Ô (An, Dũng) của M² = 2",
                  "Phép nhân ma trận thường làm đúng việc đếm đó. Ô An, Dũng của M bình phương là hàng An nhân cột Dũng: 0 nhân 0, cộng 1 nhân 1, cộng 1 nhân 1, cộng 0 nhân 0, bằng 2. Mỗi tích bằng 1 là một bạn chung.",
                  Create(rowhl), Create(colhl), title="Hàng × cột")
        r14 = dot_cell(0, 3, 0.4)
        self.pulse(r14[-1].get_center(), GOLD, r=0.7)
        self.adv(0.4)
        n14 = txt("Bình và Chi", 22, MINT).move_to([0, -0.3, 0])
        self.adv(0.5, FadeIn(n14))
        self.later(rowhl, colhl, r14, n14)

        # 5 ---- tính ô (2, 3)
        rowhl = SurroundingRectangle(VGroup(*[mc[(1, k)] for k in range(4)]), color=MINT, buff=0.04, stroke_width=2.4)
        colhl = SurroundingRectangle(VGroup(*[mc[(k, 2)] for k in range(4)]), color=PEACH, buff=0.04, stroke_width=2.4)
        self.beat("cell23", "Ô (Bình, Chi) = 2: bạn chung An và Dũng",
                  "Tương tự, ô Bình, Chi bằng 1 nhân 1 cộng 0 cộng 0 cộng 1 nhân 1, bằng 2. Hai bạn chung là An và Dũng. Bình và Chi cũng là một cặp nên được gợi ý.",
                  Create(rowhl), Create(colhl), title="Thêm một ô")
        r23 = dot_cell(1, 2, 0.4)
        self.pulse(r23[-1].get_center(), GOLD, r=0.7)
        self.pen([GP[1] + LEFT * 0.5, GP[0] + RIGHT * 0.5, GP[0] + DOWN * 0.5, GP[2] + UP * 0.5], 1.6, MINT,
                 width=3.5, lit_opacity=0.6)
        self.adv(1.6)
        self.pen([GP[1] + DOWN * 0.5, GP[3] + UP * 0.5, GP[3] + LEFT * 0.5, GP[2] + RIGHT * 0.5], 1.6, PEACH,
                 width=3.5, lit_opacity=0.6)
        self.adv(1.6)
        self.later(rowhl, colhl, r23)

        # 6 ---- toàn bộ M²
        M2C = (0.0, -0.45)
        m2g, m2c, m2l = self.matrix(M2, M2C, LIME, "M_R² = M_R × M_R", s=0.62)
        self.beat("full", "Toàn bộ M²: đếm mọi đường 2 bước",
                  "Tính hết 16 ô, ta được M bình phương. Đường chéo toàn số 2, còn các số 2 ngoài đường chéo nằm đúng ở hai cặp chưa là bạn: An với Dũng, Bình với Chi.",
                  FadeIn(m2l), title="Ma trận M²")
        for i in range(4):
            for j in range(4):
                if M2[i, j]:
                    self.pen([mc[(i, 0)].get_left(), m2c[(i, j)].get_center()], 0.45, PC[i], lit=False, trail=0.3,
                             radius=0.03, halo=0.12)
                self.adv(0.3, FadeIn(m2c[(i, j)]))
        for (i, j) in [(0, 3), (3, 0), (1, 2), (2, 1)]:
            self.pulse(m2c[(i, j)].get_center(), GOLD, r=0.45)
            self.adv(0.4, m2c[(i, j)][0].animate.set_stroke(GOLD, 3))

        # 7 ---- đường chéo = bậc
        self.beat("diag", "Đường chéo M² = số bạn hiện có",
                  "Vì sao đường chéo bằng 2? Ô An, An đếm đường đi hai bước từ An quay về An: An qua Bình rồi về, An qua Chi rồi về. Đó chính là bậc của An, tức số bạn An đang có.",
                  title="Đường chéo = bậc")
        for rep in range(2):
            self.pen([GP[0] + RIGHT * 0.5, GP[1] + LEFT * 0.5, GP[0] + RIGHT * 0.5 + UP * 0.12], 1.4, SKY,
                     lit=False, trail=0.5)
            self.adv(1.5)
            self.pen([GP[0] + DOWN * 0.5, GP[2] + UP * 0.5, GP[0] + DOWN * 0.5 + RIGHT * 0.12], 1.4, SKY,
                     lit=False, trail=0.5)
            self.adv(1.5)
        for k in range(4):
            self.pulse(m2c[(k, k)].get_center(), PC[k], r=0.45)
            self.adv(0.45)
        dg = txt("chéo: bậc = 2 với mọi người", 22, SKY).move_to([3.0, -0.45, 0])
        self.adv(0.4, FadeIn(dg.scale(0.85)))
        self.later(dg)

        # 8 ---- gợi ý cho An
        self.beat("suggest", "Gợi ý cho An: Dũng, 2 bạn chung",
                  "Đọc hàng An của M bình phương. Bỏ ô đường chéo, vì đó là bậc. Bỏ những người đã là bạn, Bình và Chi. Còn lại Dũng với điểm 2 bạn chung: ứng viên sáng giá nhất.",
                  title="Đọc hàng An")
        self.pen([m2c[(0, 0)].get_left() + LEFT * 0.1, m2c[(0, 3)].get_right() + RIGHT * 0.1], 1.6, SKY, lit=False)
        self.adv(1.0)
        for j, why in [(0, "bậc"), (1, "đã là bạn"), (2, "đã là bạn")]:
            self.pulse(m2c[(0, j)].get_center(), DIM, r=0.4)
            self.adv(0.5, m2c[(0, j)].animate.set_opacity(0.3))
        self.pulse(m2c[(0, 3)].get_center(), GOLD, r=0.8)
        self.adv(0.6, Indicate(m2c[(0, 3)], color=GOLD))
        self.pen([m2c[(0, 3)].get_center(), GP[3] + DOWN * 0.5], 1.4, GOLD, pulse_end=True)
        self.adv(1.4)
        sug = txt("Gợi ý: An  +  Dũng   (điểm 2)", 26, GOLD).move_to([0, -2.1, 0])
        self.adv(0.5, FadeIn(sug))
        self.adv(0.8, Create(Line(*self.edge_pts(0, 3), color=GOLD, stroke_width=3.2)))
        self.later(sug, m2g, m2l, miss)

        # 9 ---- Boolean vs số học
        B = (M2 > 0).astype(int)
        bg_, bc_, bl_ = self.matrix(B, (-1.9, -0.45), SOFT, "M ⊙ M (Boolean)", s=0.55)
        ag_, ac_, al_ = self.matrix(M2, (1.9, -0.45), LIME, "M × M (số học)", s=0.55)
        self.beat("bool", "Boolean: có/không.  Số học: đếm điểm",
                  "Đây là phép hợp thành quan hệ R hợp R. Nhân Boolean chỉ trả lời có đường hai bước hay không. Nhân số học còn đếm số đường, nên cho điểm xếp hạng gợi ý. Mạng xã hội thật dùng chính ý tưởng này ở quy mô lớn.",
                  FadeIn(bg_), FadeIn(bl_), FadeIn(ag_), FadeIn(al_), title="Hợp thành R ∘ R")
        for (i, j) in [(0, 3), (1, 2)]:
            self.pen([bc_[(i, j)].get_center(), ac_[(i, j)].get_center()], 1.2, GOLD, lit=False, pulse_end=True)
            self.adv(1.4)
        t9 = VGroup(txt("1 = có bạn chung", 20, SOFT), txt("2 = có 2 bạn chung", 20, LIME)).arrange(RIGHT, buff=0.8)
        t9.move_to([0, -2.1, 0])
        self.adv(0.5, FadeIn(t9))
        self.orbit_box(ag_, LIME, pad=0.15, period=6.0)
        self.later(bg_, bl_, ag_, al_, t9, mg, ml, people, edges)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Thêm Em, bạn của Bình và Dũng.", 24, INK),
                   txt("Hệ thống gợi ý ai cho Em,", 24, INK),
                   txt("và mỗi người bao nhiêu bạn chung?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 3.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: thêm người thứ năm là Em, bạn của Bình và Dũng. Tính hàng Em của M bình phương: hệ thống gợi ý ai cho Em, và mỗi người có bao nhiêu bạn chung? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        P5 = [np.array(p) for p in ([-1.6, 0.7, 0], [0.4, 0.7, 0], [-1.6, -1.2, 0], [0.4, -1.2, 0], [2.6, -0.25, 0])]
        nm = PPL + ["Em"]
        cl = PC + [GOLD]
        g5 = VGroup(*[node(nm[k], P5[k], cl[k], r=0.42, size=16) for k in range(5)])
        e5 = VGroup(*[Line(P5[a], P5[b], color=SOFT, stroke_width=2).set_z_index(-1) for a, b in E + [(1, 4), (3, 4)]])
        self.adv(0.6, FadeIn(g5), FadeIn(e5))
        self.pen([P5[4], P5[1]], 1.2, GOLD, trail=0.6, lit_opacity=0.5, pulse_end=True)
        self.adv(1.4)
        self.pen([P5[4], P5[3]], 1.2, GOLD, trail=0.6, lit_opacity=0.5, pulse_end=True)
        self.adv(1.4)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
