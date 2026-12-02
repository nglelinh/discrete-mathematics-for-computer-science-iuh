"""Reel 9:16 - Tích Descartes, cặp có thứ tự và bẫy CROSS JOIN trong SQL (04-04)."""
from glow_reel import *  # noqa: F401,F403

SIZES = ["M", "L"]
COLORS = ["Đen", "Trắng", "Xanh"]
SCOL = [CYAN, PINK]
CCOL = [MINT, LIME, PEACH]
GX = [-1.2, 0.85, 2.9]
GY = [2.9, 1.55]


def vn(n):
    return f"{n:,}".replace(",", ".")


def chip(label, pos, color, w=1.3, h=0.8, size=24):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.4,
                         fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, txt(label, size, color).move_to(pos))


class CrossJoin(GlowReel):
    REEL_TITLE = "Áo thun: cỡ và màu"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Tích Descartes và CROSS JOIN (04-04)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        sch = VGroup(*[chip(s, [-3.3, GY[i], 0], SCOL[i]) for i, s in enumerate(SIZES)])
        cch = VGroup(*[chip(c, [GX[j], 4.25, 0], CCOL[j], w=1.6) for j, c in enumerate(COLORS)])
        ls = txt("S = cỡ", 22, SOFT).move_to([-3.3, 4.25, 0])
        q = txt("bao nhiêu mã SKU?", 34, GOLD).move_to([0.8, 0.0, 0])
        self.beat("hook", "2 cỡ, 3 màu: bao nhiêu mã hàng?",
                  "Một cửa hàng áo thun có 2 cỡ, M và L, và 3 màu: đen, trắng, xanh. Mỗi mẫu áo cần một mã SKU riêng. Cần bao nhiêu mã, và làm sao liệt kê đủ?",
                  FadeIn(sch), FadeIn(cch), FadeIn(ls))
        for i in range(2):
            self.pulse(sch[i].get_center(), SCOL[i], r=0.8)
            self.adv(0.7)
        for j in range(3):
            self.pulse(cch[j].get_center(), CCOL[j], r=0.9)
            self.adv(0.7)
        self.adv(0.6, FadeIn(q, shift=UP * 0.2))
        self.orbit_box(q, GOLD, period=5.0)
        self.later(q)

        # 2 ---- ghép cặp
        cells = {}
        self.beat("pairs", "Cặp có thứ tự (cỡ, màu)",
                  "Ghép mỗi cỡ với mỗi màu thành một cặp có thứ tự: cỡ đứng trước, màu đứng sau. Đi theo hàng của M và cột của Đen, ta được cặp M, Đen. Cứ thế điền đủ bảng.",
                  title="Tích Descartes S × C")
        for i in range(2):
            for j in range(3):
                p = np.array([GX[j], GY[i], 0])
                self.pen([sch[i].get_right(), p + LEFT * 0.75], 0.7, SCOL[i], lit_opacity=0.35, lit_width=1.6)
                self.pen([cch[j].get_bottom(), p + UP * 0.42], 0.7, CCOL[j], lit_opacity=0.35, lit_width=1.6)
                self.adv(0.7)
                c = chip(f"({SIZES[i]}, {COLORS[j]})", p, GOLD, w=1.9, h=0.85, size=20)
                cells[(i, j)] = c
                self.pulse(p, GOLD, r=0.7)
                self.adv(0.5, FadeIn(c, scale=0.7))
                self.sweep(dur=0.25)
        grid = VGroup(*cells.values())

        # 3 ---- đếm
        snake = [cells[(0, 0)], cells[(0, 1)], cells[(0, 2)], cells[(1, 2)], cells[(1, 1)], cells[(1, 0)]]
        cnt = txt("|S × C| = |S| · |C| = 2 · 3 = 6", 30, GOLD).move_to([0, 0.1, 0])
        self.beat("count", "|S × C| = 2 · 3 = 6 mã",
                  "Đếm lại: mỗi hàng có 3 ô, có 2 hàng, nên có 2 nhân 3 bằng 6 cặp. Tổng quát, số phần tử của tích Descartes bằng tích số phần tử của từng tập.",
                  title="Đếm số cặp")
        self.pen([c.get_center() for c in snake], 4.0, LIME, width=4, lit_width=3, lit_opacity=0.7)
        num = None
        for k, c in enumerate(snake):
            self.adv(0.4 if k == 0 else 0.75)
            n = txt(str(k + 1), 26, LIME).move_to(c.get_corner(UR) + np.array([-0.12, -0.12, 0]))
            self.add(n)
            num = n if num is None else VGroup(num, n)
        self.adv(0.4)
        self.adv(0.6, FadeIn(cnt, shift=UP * 0.2))
        self.orbit_box(cnt, GOLD, period=6.0)
        self.later(num, cnt)

        # 4 ---- không giao hoán
        tgx = [-0.6, 2.2]
        tgy = [3.0, 1.75, 0.5]
        self.beat("order", "(M, Đen) ≠ (Đen, M):  S × C ≠ C × S",
                  "Thứ tự trong cặp rất quan trọng. Đổi chỗ, ta có tích C nhân S, phần tử đầu là màu. Cặp M, Đen thuộc S nhân C, nhưng không thuộc C nhân S. Hai tập có cùng 6 phần tử nhưng khác nhau.",
                  title="Không giao hoán")
        swaps = []
        newcells = {}
        for (i, j), c in cells.items():
            p = np.array([tgx[i], tgy[j], 0])
            nc = chip(f"({COLORS[j]}, {SIZES[i]})", p, PEACH, w=2.3, h=0.85, size=20)
            newcells[(i, j)] = nc
            swaps.append(Transform(c, nc))
        ncch = VGroup(*[chip(c, [-3.0, tgy[j], 0], CCOL[j], w=1.6) for j, c in enumerate(COLORS)])
        nsch = VGroup(*[chip(s, [tgx[i], 4.25, 0], SCOL[i]) for i, s in enumerate(SIZES)])
        self.adv(1.6, *swaps, Transform(sch, nsch), Transform(cch, ncch), FadeOut(ls))
        self.pen(ring_points(cells[(0, 0)].get_center(), 1.35, 0.6, n=40), 1.6, PEACH)
        self.adv(1.6)
        s1 = txt("(Đen, M) ∈ C × S", 28, PEACH).move_to([0, -0.6, 0])
        s2 = txt("(M, Đen) ∉ C × S", 28, WARN).move_to([0, -1.35, 0])
        self.adv(0.5, FadeIn(s1))
        self.adv(0.8)
        self.pulse(s2.get_center(), WARN, r=1.0)
        self.adv(0.6, FadeIn(s2))
        self.later(grid, sch, cch, s1, s2)

        # 5 ---- SQL: FROM Users, Orders
        U = [node(f"U{k + 1}", [-2.3, 3.6 - 1.1 * k, 0], CYAN, r=0.42, size=22) for k in range(3)]
        O = [node(f"O{k + 1}", [2.3, 3.95 - 1.0 * k, 0], PINK, r=0.42, size=22) for k in range(4)]
        ug, og = VGroup(*U), VGroup(*O)
        hu = txt("Users", 24, CYAN).move_to([-2.3, 4.7, 0])
        ho = txt("Orders", 24, PINK).move_to([2.3, 4.7, 0])
        sql = mono("SELECT * FROM Users, Orders", 24, GOLD).move_to([0, -0.4, 0])
        self.beat("sql", "FROM Users, Orders = tích Descartes",
                  "Trong SQL, viết FROM Users, Orders mà không có điều kiện, cơ sở dữ liệu ghép mọi người dùng với mọi đơn hàng. Ba người dùng, bốn đơn: 12 dòng, đúng bằng 3 nhân 4.",
                  FadeIn(ug), FadeIn(og), FadeIn(hu), FadeIn(ho), FadeIn(sql), title="CROSS JOIN trong SQL")
        self.adv(0.4)
        k = 0
        for a in range(3):
            for b in range(4):
                self.pen([U[a].get_right(), O[b].get_left()], 0.7, spectral_n(k, 12), lit_opacity=0.55,
                         lit_width=1.6, trail=0.4)
                self.adv(0.42)
                k += 1
        self.adv(0.4)
        c12 = txt("12 dòng  =  3 × 4", 32, GOLD).move_to([0, -1.3, 0])
        self.adv(0.6, FadeIn(c12, shift=UP * 0.2))
        self.later(c12)

        # 6 ---- bùng nổ
        dots = VGroup()
        for r in range(20):
            for c in range(25):
                dots.add(Dot([-3.6 + 0.3 * c, 4.6 - 0.25 * r, 0], radius=0.05, color=WARN).set_opacity(0.12))
        n_users = txt("10.000 users", 24, CYAN).move_to([-2.0, -1.75, 0])
        n_ord = txt("50.000 orders", 24, PINK).move_to([2.0, -1.75, 0])
        big = txt("0 dòng", 34, WARN).move_to([0, -0.95, 0])
        self.beat("blowup", "Quên WHERE: 10.000 × 50.000 dòng",
                  "Với bảng thật, 10 nghìn người dùng và 50 nghìn đơn hàng, quên điều kiện WHERE là cơ sở dữ liệu phải sinh ra 500 triệu dòng. Mỗi chấm ở đây là một triệu dòng. Máy chủ có thể treo.",
                  FadeOut(ug), FadeOut(og), FadeOut(hu), FadeOut(ho), FadeOut(sql), FadeIn(dots), FadeIn(n_users),
                  FadeIn(n_ord), title="Bùng nổ số dòng")
        self.later(*self.live)  # bút cũ
        t0 = self.now()
        D = 9.0

        def light(m):
            f = min(max((self.t.get_value() - t0) / D, 0), 1)
            kk = int(f * 500)
            for i, d in enumerate(m):
                d.set_opacity(0.95 if i < kk else 0.12)
        dots.add_updater(light)

        def cnt_upd(m):
            f = min(max((self.t.get_value() - t0) / D, 0), 1)
            m.become(txt(f"{vn(int(round(f * 500))) + '.000.000' if f > 0.002 else '0'} dòng", 34, WARN)
                     .move_to([0, -0.95, 0]))
        big.add_updater(cnt_upd)
        self.add(big)
        self.pen([[-3.75, 4.75, 0], [3.75, 4.75, 0], [3.75, -0.3, 0], [-3.75, -0.3, 0], [-3.75, 4.75, 0]],
                 D, WARN, trail=0.8, lit_width=2, lit_opacity=0.6)
        self.adv(D)
        self.freeze(dots, big)
        self.pulse(big.get_center(), WARN, r=1.4)
        self.adv(1.0)
        self.later(dots, big, n_users, n_ord)

        # 7 ---- WHERE: chỉ giữ cặp khớp
        match = [(0, 0), (0, 1), (1, 2), (2, 3)]
        lines = VGroup(*[Line(U[a].get_right(), O[b].get_left(), color=DIM, stroke_width=1.2, stroke_opacity=0.35)
                         for a in range(3) for b in range(4)])
        uid = VGroup(*[txt(f"user_id={a + 1}", 15, SOFT).next_to(O[b], RIGHT, buff=0.12) for a, b in match])
        sqlw = VGroup(mono("... FROM Users, Orders", 22, GOLD),
                      mono("WHERE Users.id = Orders.user_id", 22, LIME)).arrange(DOWN, buff=0.15).move_to([0, -0.6, 0])
        self.beat("where", "WHERE id = user_id: chỉ giữ cặp khớp",
                  "Thêm điều kiện Users.id bằng Orders.user_id. Trong 12 cặp, chỉ giữ cặp mà đơn hàng thật sự thuộc người dùng đó. Mỗi đơn có đúng một chủ, nên còn 4 dòng.",
                  FadeIn(ug), FadeIn(og), FadeIn(hu), FadeIn(ho), FadeIn(lines), FadeIn(uid), FadeIn(sqlw),
                  title="Thêm điều kiện nối")
        self.adv(0.5)
        for k, (a, b) in enumerate(match):
            self.pen([U[a].get_right(), O[b].get_left()], 1.0, LIME, width=4, lit_width=3.2, pulse_end=True,
                     pulse_r=0.6)
            self.adv(1.3)
        c4 = txt("4 dòng  (thay vì 12)", 30, LIME).move_to([0, -1.75, 0])
        self.adv(0.6, FadeIn(c4))
        self.later(lines, uid, sqlw, c4)

        # 8 ---- JOIN là tập con của tích
        gx = [-1.35, 0.15, 1.65, 3.15]
        gy = [3.3, 2.3, 1.3]
        gcells = VGroup()
        hit = {}
        for a in range(3):
            for b in range(4):
                c = RoundedRectangle(width=1.3, height=0.8, corner_radius=0.08, stroke_color=DIM, stroke_width=1.6,
                                     fill_color=CELL, fill_opacity=1).move_to([gx[b], gy[a], 0])
                gcells.add(c)
                hit[(a, b)] = c
        rl = VGroup(*[txt(f"U{a + 1}", 22, CYAN).move_to([-2.75, gy[a], 0]) for a in range(3)])
        cl = VGroup(*[txt(f"O{b + 1}", 22, PINK).move_to([gx[b], 4.1, 0]) for b in range(4)])
        f8 = txt("JOIN  ⊆  Users × Orders", 30, GOLD).move_to([0, 0.0, 0])
        f9 = txt("|JOIN|  ≤  |Users| · |Orders|", 28, SOFT).move_to([0, -0.8, 0])
        self.beat("subset", "Kết quả JOIN là tập con của tích",
                  "Nhìn dưới dạng bảng 3 nhân 4: mọi phép nối chỉ chọn ra một tập con các ô của tích Descartes. Vì vậy số dòng của JOIN không bao giờ vượt quá tích hai kích thước.",
                  FadeOut(ug), FadeOut(og), FadeOut(hu), FadeOut(ho), FadeIn(gcells), FadeIn(rl), FadeIn(cl),
                  title="JOIN = tập con")
        self.pen([hit[(0, 0)].get_center(), hit[(0, 3)].get_center(), hit[(1, 3)].get_center(),
                  hit[(1, 0)].get_center(), hit[(2, 0)].get_center(), hit[(2, 3)].get_center()], 4.0, SOFT,
                 lit_opacity=0.4, lit_width=1.4, trail=0.6)
        self.adv(4.0)
        for (a, b) in match:
            self.pulse(hit[(a, b)].get_center(), LIME, r=0.7)
            self.adv(0.5, hit[(a, b)].animate.set_fill(LIME, opacity=0.45).set_stroke(LIME, 2.4))
        self.adv(0.6, FadeIn(f8))
        self.adv(0.6, FadeIn(f9))
        self.orbit_box(f8, GOLD, period=5.0)
        self.later(gcells, rl, cl, f8, f9)

        # 9 ---- tích nhiều tập
        MAT = ["cotton", "poly"]

        def tp(level, idx):
            n = [1, 2, 6, 12][level]
            return np.array([(idx + 0.5) * (8.0 / n) - 4, 4.4 - 1.65 * level, 0])
        tdots = VGroup(*[Dot(tp(L, i), radius=0.09 if L < 3 else 0.11, color=SOFT)
                         for L in range(4) for i in range([1, 2, 6, 12][L])])
        tl = VGroup(*[txt(SIZES[i], 20, SCOL[i]).next_to(tp(1, i), LEFT, buff=0.15) for i in range(2)],
                    *[txt(COLORS[j % 3], 15, CCOL[j % 3]).next_to(tp(2, j), LEFT, buff=0.08) for j in range(6)])
        leafl = VGroup(*[txt(["c", "p"][i % 2], 15, SOFT).next_to(tp(3, i), DOWN, buff=0.12) for i in range(12)])
        f10 = txt("|S × C × V| = 2 · 3 · 2 = 12", 30, GOLD).move_to([0, -1.7, 0])
        self.beat("triple", "Thêm chất liệu: 2 · 3 · 2 = 12",
                  "Thêm tập thứ ba là chất liệu: cotton hoặc poly. Mỗi đường đi từ gốc xuống lá là một bộ ba cỡ, màu, chất liệu. Có 2 nhân 3 nhân 2 bằng 12 bộ, đúng quy tắc nhân.",
                  FadeIn(tdots), FadeIn(tl), FadeIn(leafl), title="Tích của ba tập")
        for i in range(12):
            pts = [tp(0, 0), tp(1, i // 6), tp(2, i // 2), tp(3, i)]
            self.pen(pts, 1.6, spectral_n(i, 12), trail=0.4, lit_width=1.8, lit_opacity=0.6, pulse_end=True,
                     pulse_r=0.4)
            self.adv(0.75)
        self.adv(1.2)
        self.adv(0.6, FadeIn(f10))
        self.orbit_box(f10, GOLD, period=6.0)
        self.later(tdots, tl, leafl, f10)

        # 10 ---- đố
        q1 = VGroup(txt("Đố bạn", 28, GOLD),
                    txt("Bảng A 4 dòng, B 3 dòng, C 5 dòng.", 24, INK),
                    mono("SELECT * FROM A, B, C", 24, PINK),
                    txt("trả về bao nhiêu dòng?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 2.9, 0])
        q2 = txt("(2, x) ∈ A × B  thì  (2, x) ∈ B × A ?", 24, SOFT).move_to([0, 0.3, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: bảng A có 4 dòng, B có 3 dòng, C có 5 dòng. Câu lệnh chọn tất cả từ A, B, C không có điều kiện trả về bao nhiêu dòng? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q1), title="Đố bạn")
        self.pen(rect_points(q1, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.4)
        self.adv(0.6, FadeIn(q2))
        self.orbit_box(q1, GOLD, pad=0.3, period=7.0)
        self.end()
