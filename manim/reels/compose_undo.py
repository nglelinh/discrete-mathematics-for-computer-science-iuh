"""Reel 9:16 - Hàm hợp không giao hoán, hoàn tác theo thứ tự ngược (g∘f)^-1 = f^-1∘g^-1 (06-03)."""
from glow_reel import *  # noqa: F401,F403

XS = [-3.45, -1.75, 0.0, 1.75, 3.45]


class ComposeUndo(GlowReel):
    REEL_TITLE = "Mang tất rồi mới mang giày"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel hàm hợp và nghịch đảo của hàm hợp (06-03)."

    def machine(self, name, formula, x, y, col):
        box = RoundedRectangle(width=1.45, height=0.85, corner_radius=0.14, stroke_color=col, stroke_width=2.6,
                               fill_color=CELL, fill_opacity=1).move_to([x, y, 0])
        lab = txt(name, 26, col).move_to(box)
        fm = mono(formula, 17, SOFT).next_to(box, DOWN, buff=0.12)
        return VGroup(box, lab, fm).set_z_index(8)

    def chain(self, y, vals, fns, cols, vcol=INK, bad=False):
        """vals: 3 giá trị (vào, giữa, ra); fns: 2 (tên, công thức). Chạy bút qua từng máy."""
        g = VGroup()
        cells = []
        ms = []
        for k in range(3):
            c = cell(vals[k], [XS[2 * k], y, 0], w=1.05, h=0.7, color=vcol if not (bad and k == 2) else WARN,
                     size=24, label_color=INK if not (bad and k == 2) else WARN).set_z_index(8)
            cells.append(c)
        for k in range(2):
            ms.append(self.machine(fns[k][0], fns[k][1], XS[2 * k + 1], y, cols[k]))
        self.adv(0.5, FadeIn(cells[0]), FadeIn(ms[0]), FadeIn(ms[1]))
        g.add(cells[0], *ms)
        for k in range(2):
            p0 = np.array([XS[2 * k] + 0.55, y, 0])
            p1 = np.array([XS[2 * k + 2] - 0.55, y, 0])
            self.pen([p0, p1], 1.1, cols[k], lit=True, lit_width=2.4, lit_opacity=0.55, pulse_end=True,
                     pulse_r=0.5)
            self.adv(0.55)
            self.pulse(ms[k][0].get_center(), cols[k], r=0.75)
            self.adv(0.65, FadeIn(cells[k + 1], scale=0.7))
            g.add(cells[k + 1])
        return g

    def chain1(self, y, a, b, name, formula, col):
        ca = cell(a, [-2.4, y, 0], w=1.05, h=0.7, color=INK, size=24).set_z_index(8)
        cb = cell(b, [2.4, y, 0], w=1.05, h=0.7, color=LIME, size=24).set_z_index(8)
        m = self.machine(name, formula, 0.0, y, col)
        self.adv(0.5, FadeIn(ca), FadeIn(m))
        self.pen([np.array([-1.85, y, 0]), np.array([1.85, y, 0])], 1.3, col, lit=True, lit_width=2.4,
                 lit_opacity=0.55, pulse_end=True, pulse_r=0.5)
        self.adv(0.65)
        self.pulse(m[0].get_center(), col, r=0.75)
        self.adv(0.7, FadeIn(cb, scale=0.7))
        return VGroup(ca, m, cb)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: tất & giày
        on = VGroup(txt("Mang vào", 22, CYAN), mono("chân → tất → giày", 24, INK)).arrange(DOWN, buff=0.2)
        off = VGroup(txt("Tháo ra", 22, PEACH), mono("giày → tất → chân", 24, INK)).arrange(DOWN, buff=0.2)
        on.move_to([0, 4.0, 0])
        off.move_to([0, 2.1, 0])
        q1 = txt("Hoàn tác phải đi theo thứ tự ngược", 24, GOLD).move_to([0, 0.5, 0])
        self.beat("hook", "Mang tất trước, tháo giày trước",
                  "Sáng nay bạn mang tất rồi mới mang giày. Tối về, bạn phải tháo giày trước rồi mới tháo tất. Làm ngược thứ tự là không được. Hàm hợp và hàm ngược của nó vận hành đúng như vậy.",
                  FadeIn(on))
        self.pen([on[1].get_left() + LEFT * 0.2, on[1].get_right() + RIGHT * 0.2], 1.6, CYAN, lit=False)
        self.adv(2.0)
        self.adv(0.6, FadeIn(off))
        self.pen([off[1].get_left() + LEFT * 0.2, off[1].get_right() + RIGHT * 0.2], 1.6, PEACH, lit=False)
        self.adv(2.0)
        self.adv(0.6, FadeIn(q1))
        self.orbit_box(q1, GOLD, period=5.0)
        self.later(on, off, q1)

        # 2 ---- g∘f tại 4
        self.beat("gf", "g∘f: 4 → f → 11 → g → 6",
                  "Hai máy: f nhân đôi rồi cộng 3, g trừ 5. Hàm hợp g tròn f nghĩa là chạy f trước, g sau. Thả số 4 vào: f cho 11, rồi g cho 6.",
                  title="Chạy f trước, g sau")
        c1 = self.chain(3.9, [4, 11, 6], [("f", "2x+3"), ("g", "x−5")], [CYAN, PEACH])
        lab1 = txt("(g∘f)(4) = 6", 26, GOLD).move_to([0, 2.6, 0])
        self.adv(0.6, FadeIn(lab1))

        # 3 ---- công thức g∘f
        f3 = VGroup(mono("g(f(x)) = (2x+3) − 5", 24, INK), mono("= 2x − 2", 26, GOLD)).arrange(
            DOWN, buff=0.22).move_to([0, 1.3, 0])
        chk = mono("2·4 − 2 = 6 ✓", 24, LIME).move_to([0, 0.1, 0])
        self.beat("gf_formula", "g∘f(x) = 2x − 2",
                  "Viết thành công thức: g của f của x bằng 2x cộng 3, trừ 5, tức 2x trừ 2. Thử lại tại 4: hai nhân bốn trừ hai bằng 6, khớp với lần chạy máy.",
                  title="Công thức g∘f")
        for k in range(2):
            self.pen([f3[k].get_left() + LEFT * 0.2, f3[k].get_right() + RIGHT * 0.2], 1.0, GOLD, lit=False)
            self.adv(1.1, FadeIn(f3[k]))
        self.adv(0.6, FadeIn(chk))
        self.pulse(chk.get_center(), LIME, r=0.9)
        self.later(f3, chk)

        # 4 ---- f∘g tại 4
        self.beat("fg", "f∘g: 4 → g → −1 → f → 1",
                  "Giờ đổi thứ tự: f tròn g, chạy g trước. Số 4 qua g thành trừ 1, rồi qua f thành 2 nhân trừ 1 cộng 3, bằng 1. Công thức là 2x trừ 7.",
                  title="Đổi thứ tự: g trước")
        c2 = self.chain(1.3, [4, -1, 1], [("g", "x−5"), ("f", "2x+3")], [PEACH, CYAN])
        lab2 = txt("(f∘g)(4) = 1     f∘g(x) = 2x − 7", 24, SKY).move_to([0, 0.0, 0])
        self.adv(0.6, FadeIn(lab2))
        self.later(c1, c2, lab1, lab2)

        # 5 ---- 6 ≠ 1: hai đường song song
        ax = Axes(x_range=[0, 6, 1], y_range=[-8, 12, 4], x_length=6.4, y_length=4.6,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False}).move_to([0, 2.6, 0])
        l1 = ax.plot(lambda x: 2 * x - 2, color=GOLD, stroke_width=3)
        l2 = ax.plot(lambda x: 2 * x - 7, color=SKY, stroke_width=3)
        t1 = txt("g∘f = 2x − 2", 20, GOLD).next_to(ax.c2p(2.6, 3.2), UL, buff=0.1)
        t2 = txt("f∘g = 2x − 7", 20, SKY).next_to(ax.c2p(3.6, 0.2), DR, buff=0.1)
        v5 = txt("g∘f ≠ f∘g : hàm hợp không giao hoán", 24, WARN).move_to([0, -0.4, 0])
        self.beat("neq", "6 ≠ 1: thứ tự hợp quan trọng",
                  "Đặt hai công thức lên cùng một đồ thị: hai đường song song, cách nhau đúng 5 đơn vị, không bao giờ gặp nhau. Tại x bằng 4, một bên là 6, một bên là 1. Hàm hợp không có tính giao hoán.",
                  FadeIn(ax), title="Hai thứ tự, hai hàm")
        pts1 = [ax.c2p(x, 2 * x - 2) for x in np.linspace(0, 6, 30)]
        pts2 = [ax.c2p(x, 2 * x - 7) for x in np.linspace(0.5, 6, 30)]
        self.pen(pts1, 1.8, GOLD, lit=False)
        self.adv(1.9, Create(l1))
        self.pen(pts2, 1.8, SKY, lit=False)
        self.adv(1.9, Create(l2))
        self.adv(0.5, FadeIn(t1), FadeIn(t2))
        d1 = Dot(ax.c2p(4, 6), color=GOLD, radius=0.09)
        d2 = Dot(ax.c2p(4, 1), color=SKY, radius=0.09)
        vl = DashedLine(ax.c2p(4, 1), ax.c2p(4, 6), color=WARN, stroke_width=3)
        self.pulse(d1.get_center(), GOLD, r=0.6)
        self.pulse(d2.get_center(), SKY, r=0.6, at=0.3)
        self.adv(0.8, FadeIn(d1), FadeIn(d2), Create(vl))
        self.adv(0.6, FadeIn(v5))
        self.later(ax, l1, l2, t1, t2, d1, d2, vl, v5)

        # 6 ---- nghịch đảo từng máy
        inv = VGroup(mono("y = 2x + 3  ⇒  f⁻¹(y) = (y − 3)/2", 22, CYAN),
                     mono("y = x − 5   ⇒  g⁻¹(y) = y + 5", 22, PEACH)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        inv.move_to([0, 4.2, 0])
        self.beat("inverses", "f⁻¹(y) = (y−3)/2,  g⁻¹(y) = y+5",
                  "Mỗi máy đều là song ánh nên có máy ngược. Giải y bằng 2x cộng 3 theo x: f ngược của y bằng y trừ 3, chia 2. Giải y bằng x trừ 5: g ngược của y bằng y cộng 5. Máy ngược trả mỗi đầu ra về đúng đầu vào.",
                  title="Máy ngược")
        for k in range(2):
            self.pen([inv[k].get_left() + LEFT * 0.2, inv[k].get_right() + RIGHT * 0.2], 1.0,
                     [CYAN, PEACH][k], lit=False)
            self.adv(1.1, FadeIn(inv[k]))
        c6 = self.chain1(2.1, 11, 4, "f⁻¹", "(y−3)/2", CYAN)
        c6b = self.chain1(0.4, 6, 11, "g⁻¹", "y+5", PEACH)
        self.later(inv, c6, c6b)

        # 7 ---- đảo trực tiếp h
        f7 = VGroup(mono("h(x) = 2x − 2", 26, GOLD), mono("y = 2x − 2  ⇒  x = (y + 2)/2", 24, INK),
                    mono("h⁻¹(y) = (y + 2)/2", 28, GOLD)).arrange(DOWN, buff=0.35)
        f7.move_to([0, 3.3, 0])
        chk7 = mono("h⁻¹(6) = (6 + 2)/2 = 4 ✓", 24, LIME).move_to([0, 0.9, 0])
        self.beat("direct", "(g∘f)⁻¹(y) = (y + 2)/2",
                  "Cách thứ nhất: đảo thẳng hàm hợp h bằng 2x trừ 2. Giải theo x, được h ngược của y bằng y cộng 2, chia 2. Thử với 6: 6 cộng 2 chia 2 bằng 4, đúng số ta đã thả vào lúc đầu.",
                  title="Cách 1: đảo thẳng")
        for k in range(3):
            self.pen([f7[k].get_left() + LEFT * 0.2, f7[k].get_right() + RIGHT * 0.2], 0.9, GOLD, lit=False)
            self.adv(1.0, FadeIn(f7[k]))
        self.adv(0.6, FadeIn(chk7))
        self.pulse(chk7.get_center(), LIME, r=0.9)
        self.orbit_box(f7[2], GOLD, period=5.0)
        self.later(f7, chk7)

        # 8 ---- thứ tự ngược đúng
        self.beat("undo", "f⁻¹∘g⁻¹: tháo g trước, rồi f",
                  "Cách thứ hai: tháo từng máy theo thứ tự ngược. Máy chạy sau cùng là g, nên tháo g trước: 6 thành 11. Rồi tháo f: 11 trừ 3 chia 2 bằng 4. Quay về đúng điểm xuất phát.",
                  title="Cách 2: tháo ngược")
        c8 = self.chain(3.9, [6, 11, 4], [("g⁻¹", "y+5"), ("f⁻¹", "(y−3)/2")], [PEACH, CYAN], vcol=LIME)
        f8 = mono("f⁻¹(g⁻¹(y)) = ((y+5) − 3)/2 = (y+2)/2", 21, GOLD).move_to([0, 2.55, 0])
        self.adv(0.6, FadeIn(f8))
        self.pulse(c8[-1].get_center(), LIME, r=0.9)
        self.orbit_box(f8, GOLD, period=5.0)

        # 9 ---- sai thứ tự
        self.beat("wrong", "Sai thứ tự: 6 → 1,5 → 6,5 ≠ 4",
                  "Còn nếu tháo sai thứ tự, f ngược trước rồi g ngược sau: 6 thành 1 phẩy 5, rồi thành 6 phẩy 5. Không quay về 4. Giống như cố tháo tất khi vẫn đang mang giày.",
                  title="Tháo sai thứ tự")
        c9 = self.chain(1.1, [6, "1,5", "6,5"], [("f⁻¹", "(y−3)/2"), ("g⁻¹", "y+5")], [CYAN, PEACH], bad=True)
        v9 = txt("(g∘f)⁻¹ = f⁻¹∘g⁻¹  ≠  g⁻¹∘f⁻¹", 24, GOLD).move_to([0, -0.3, 0])
        self.pulse(c9[-1].get_center(), WARN, r=0.9)
        self.adv(0.6, FadeIn(v9))
        self.later(c8, f8, c9, v9)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("f(x) = 3x + 1,   g(x) = x + 4", 24, INK),
                   txt("(g∘f)⁻¹(20) bằng bao nhiêu?", 24, INK),
                   txt("Còn g⁻¹(f⁻¹(20)) thì sao?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: f bằng 3x cộng 1, g bằng x cộng 4. Hàm ngược của g tròn f tại 20 bằng bao nhiêu? Và nếu tháo sai thứ tự, g ngược của f ngược của 20, bạn được số nào? Viết cả hai ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
