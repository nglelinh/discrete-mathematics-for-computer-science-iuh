"""Reel 9:16 - Quan hệ chia hết trên {1, 2, 3, 4} theo 4 cách biểu diễn (05-01)."""
from glow_reel import *  # noqa: F401,F403

A = [1, 2, 3, 4]
R = [(a, b) for a in A for b in A if b % a == 0]
NC = [SKY, MINT, PEACH, PINK]


def mpos(i, j, s=0.9, c=(0.25, 2.3)):
    return np.array([c[0] + (j - 1.5) * s, c[1] - (i - 1.5) * s, 0])


class DividesRel(GlowReel):
    REEL_TITLE = "Quan hệ chia hết"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel quan hệ chia hết trên {1, 2, 3, 4} theo 4 cách (05-01)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        nodes = VGroup(*[node(str(v), [-2.7 + 1.8 * k, 3.4, 0], NC[k], r=0.45, size=30) for k, v in enumerate(A)])
        q = txt("a  |  b  ?", 44, GOLD).move_to([0, 1.5, 0])
        sub = txt("a là ước của b", 24, SOFT).move_to([0, 0.7, 0])
        self.beat("hook", "a R b  ⇔  a chia hết b",
                  "Trên tập A gồm 1, 2, 3, 4, xét quan hệ R: a quan hệ với b khi a là ước của b. Cùng một quan hệ có thể viết theo bốn cách. Ta đi qua cả bốn và kiểm tra chúng khớp nhau.",
                  FadeIn(nodes))
        for k in range(4):
            self.pulse(nodes[k].get_center(), NC[k], r=0.8)
            self.adv(0.6)
        self.adv(0.5, FadeIn(q))
        self.adv(0.4, FadeIn(sub))
        self.pen([nodes[1].get_bottom(), [0.9, 2.6, 0], nodes[3].get_bottom()], 1.5, GOLD, trail=0.5,
                 pulse_end=True)
        self.adv(1.6)
        self.orbit_box(q, GOLD, period=5.0)
        self.later(q, sub)

        # 2 ---- cách 1: tính chất
        f1 = txt("R = { (a, b) ∈ A × A  |  b mod a = 0 }", 26, GOLD).move_to([0, 1.9, 0])
        t1 = mono("4 mod 2 = 0   →  (2, 4) ∈ R", 24, MINT).move_to([0, 0.8, 0])
        t2 = mono("3 mod 2 = 1   →  (2, 3) ∉ R", 24, WARN).move_to([0, 0.05, 0])
        self.beat("rule", "Cách 1: mô tả bằng tính chất",
                  "Cách một: mô tả bằng tính chất. R là tập các cặp a, b trong A nhân A sao cho b chia a dư 0. Thử: 4 chia 2 dư 0 nên cặp 2, 4 thuộc R. 3 chia 2 dư 1 nên cặp 2, 3 không thuộc.",
                  FadeIn(f1), title="Cách 1: tính chất")
        self.adv(0.8)
        self.pen([nodes[1].get_bottom(), [1.8, 2.6, 0], nodes[3].get_bottom()], 1.4, MINT, pulse_end=True)
        self.adv(1.4)
        self.adv(0.5, FadeIn(t1))
        self.adv(0.6)
        self.pen([nodes[1].get_bottom(), [0, 2.65, 0], nodes[2].get_bottom()], 1.2, WARN, lit=False)
        self.adv(1.2)
        self.pulse(nodes[2].get_center(), WARN, r=0.8)
        self.adv(0.5, FadeIn(t2))
        self.later(f1, t1, t2)

        # 3 ---- cách 2: liệt kê theo hàng
        rows = VGroup()
        self.beat("list", "Cách 2: liệt kê, duyệt từng hàng a",
                  "Cách hai: liệt kê từng cặp có thứ tự, duyệt a bằng 1, 2, 3, 4. Số 1 chia hết mọi số: 4 cặp. Số 2 chia hết 2 và 4: 2 cặp. Số 3 và số 4 chỉ chia hết chính nó. Tổng cộng 8 cặp.",
                  title="Cách 2: liệt kê")
        for ia, a in enumerate(A):
            y = 2.0 - 0.75 * ia
            head = txt(f"a = {a}:", 24, NC[ia]).move_to([-3.2, y, 0])
            self.adv(0.3, FadeIn(head))
            row = VGroup(head)
            x = -2.1
            for ib, b in enumerate(A):
                ok = b % a == 0
                self.pen([nodes[ia].get_bottom(), nodes[ib].get_bottom() + DOWN * 0.05], 0.5,
                         MINT if ok else DIM, lit=False, trail=0.35, radius=0.035, halo=0.14)
                self.adv(0.4)
                if ok:
                    p = mono(f"({a},{b})", 22, INK).move_to([x + 0.6, y, 0])
                    x += 1.3
                    self.pulse(nodes[ib].get_center(), NC[ia], r=0.55)
                    self.add(p)
                    row.add(p)
            rows.add(row)
        tot = txt("|R| = 4 + 2 + 1 + 1 = 8", 30, GOLD).move_to([0, -1.25, 0])
        self.adv(0.5, FadeIn(tot))
        self.later(rows, tot)

        # 4 ---- 8 / 16
        g16 = VGroup()
        lit = []
        for i, a in enumerate(A):
            for j, b in enumerate(A):
                p = mpos(i, j, 0.95, (0.0, 1.4))
                d = Dot(p, radius=0.13, color=DIM)
                g16.add(d)
                if b % a == 0:
                    lit.append((d, i))
        cap = txt("8 / 16 cặp của A × A", 30, GOLD).move_to([0, -0.9, 0])
        self.beat("grid", "R ⊆ A × A: 8 trên 16 cặp",
                  "Quan hệ là một tập con của tích Descartes. A nhân A có 4 nhân 4 bằng 16 cặp, và quan hệ chia hết chọn ra đúng 8 cặp trong số đó.",
                  FadeIn(g16), title="Tập con của A × A")
        order = [g16[k] for k in range(16)]
        self.pen([d.get_center() for d in order], 4.0, SOFT, lit=False, trail=0.8)
        self.adv(0.6)
        for d, i in lit:
            self.adv(0.42, d.animate.set_color(NC[i]).scale(1.4))
            self.pulse(d.get_center(), NC[i], r=0.45)
        self.adv(0.6, FadeIn(cap))
        self.orbit_box(cap, GOLD, period=5.0)
        self.later(g16, cap, nodes)

        # 5 ---- cách 3: ma trận
        cells = {}
        mat = VGroup()
        for i, a in enumerate(A):
            for j, b in enumerate(A):
                c = cell("", mpos(i, j), w=0.8, h=0.8, color=DIM, size=30)
                cells[(i, j)] = c
                mat.add(c)
        rl = VGroup(*[txt(str(a), 24, NC[i]).move_to(mpos(i, 0) + LEFT * 0.9) for i, a in enumerate(A)])
        cl = VGroup(*[txt(str(b), 24, NC[j]).move_to(mpos(0, j) + UP * 0.85) for j, b in enumerate(A)])
        la = txt("a", 22, SOFT).move_to(mpos(3, 0) + LEFT * 0.9 + DOWN * 0.75)
        lb = txt("b", 22, SOFT).move_to(mpos(0, 3) + UP * 0.85 + RIGHT * 0.75)
        self.beat("matrix", "Cách 3: ma trận M_R (hàng a, cột b)",
                  "Cách ba: ma trận quan hệ 4 nhân 4. Hàng là a, cột là b. Ô ghi 1 nếu a chia hết b, ngược lại ghi 0. Quét từng hàng, ma trận tự điền.",
                  FadeIn(mat), FadeIn(rl), FadeIn(cl), FadeIn(la), FadeIn(lb), title="Cách 3: ma trận")
        for i, a in enumerate(A):
            self.pen([mpos(i, 0) + LEFT * 0.45, mpos(i, 3) + RIGHT * 0.45], 2.0, NC[i], lit=False, trail=0.5)
            for j, b in enumerate(A):
                self.adv(0.5)
                v = 1 if b % a == 0 else 0
                lab = mono(str(v), 30, NC[i] if v else DIM).move_to(cells[(i, j)])
                cells[(i, j)].add(lab)
                self.add(lab)
                if v:
                    self.pulse(cells[(i, j)].get_center(), NC[i], r=0.5)
                    cells[(i, j)][0].set_stroke(NC[i])
        self.adv(0.6)

        # 6 ---- đọc nhanh
        self.beat("read", "Chéo toàn 1, nửa dưới toàn 0",
                  "Mẹo đọc nhanh: đường chéo chính toàn số 1, vì mọi số đều chia hết chính nó. Nửa dưới đường chéo toàn số 0, vì số lớn không chia hết số nhỏ hơn nó trong các số dương.",
                  title="Đọc ma trận")
        self.pen([mpos(0, 0) + np.array([-0.5, 0.5, 0]), mpos(3, 3) + np.array([0.5, -0.5, 0])], 2.2, GOLD,
                 width=4.5, lit_width=4, pulse_end=True)
        self.adv(2.4)
        dg = txt("chéo: a | a", 24, GOLD).move_to([3.4, 2.3, 0])
        self.adv(0.4, FadeIn(dg))
        low = [mpos(1, 0), mpos(2, 0), mpos(2, 1), mpos(3, 0), mpos(3, 1), mpos(3, 2)]
        self.pen([mpos(1, 0) + LEFT * 0.3, mpos(2, 1), mpos(3, 2) + RIGHT * 0.3, mpos(3, 0) + LEFT * 0.3,
                  mpos(1, 0) + LEFT * 0.3], 2.6, WARN, trail=0.6, lit_opacity=0.6)
        self.adv(2.6)
        for p in low:
            self.pulse(p, WARN, r=0.4)
        lw = txt("dưới chéo: toàn 0", 24, WARN).move_to([0.25, -1.1, 0])
        self.adv(0.5, FadeIn(lw))
        self.later(dg, lw)

        # 7 ---- cách 4: đồ thị có hướng
        small = VGroup(mat, rl, cl, la, lb)
        P = {1: np.array([-1.6, 4.1, 0]), 2: np.array([1.6, 4.1, 0]), 3: np.array([-1.6, 1.7, 0]),
             4: np.array([1.6, 1.7, 0])}
        gn = VGroup(*[node(str(v), P[v], NC[v - 1], r=0.4, size=28) for v in A])
        arcs = [(1, 2), (1, 3), (1, 4), (2, 4)]
        arrows = VGroup()
        for a, b in arcs:
            d = (P[b] - P[a]) / np.linalg.norm(P[b] - P[a])
            arrows.add(Arrow(P[a] + d * 0.45, P[b] - d * 0.45, buff=0, color=DIM, stroke_width=3,
                             max_tip_length_to_length_ratio=0.12))
        loopc = {1: P[1] + np.array([-0.62, 0.0, 0]), 2: P[2] + np.array([0.62, 0.0, 0]),
                 3: P[3] + np.array([-0.62, 0.0, 0]), 4: P[4] + np.array([0.62, 0.0, 0])}
        loops = VGroup(*[Circle(radius=0.3, color=DIM, stroke_width=2.5).move_to(loopc[v]) for v in A])
        self.beat("digraph", "Cách 4: đồ thị có hướng",
                  "Cách bốn: đồ thị có hướng. Mỗi số là một đỉnh, mỗi cặp a, b là một mũi tên từ a đến b. Bốn khuyên tại chính mỗi đỉnh, và bốn mũi tên: 1 đến 2, 1 đến 3, 1 đến 4, 2 đến 4.",
                  small.animate.scale(0.62).move_to([0.25, -1.05, 0]), FadeIn(gn), FadeIn(arrows), FadeIn(loops),
                  title="Cách 4: đồ thị")
        for v in A:
            self.pen(ring_points(loopc[v], 0.3, 0.3, n=30, start=0 if v in (1, 3) else PI), 0.9, NC[v - 1],
                     lit_width=3, trail=0.4)
            self.adv(0.75)
        for k, (a, b) in enumerate(arcs):
            d = (P[b] - P[a]) / np.linalg.norm(P[b] - P[a])
            self.pen([P[a] + d * 0.45, P[b] - d * 0.45], 0.9, NC[a - 1], lit_width=3.4, pulse_end=True, pulse_r=0.5)
            self.adv(0.9)
        self.adv(0.4)

        # 8 ---- đếm khớp
        self.beat("match", "4 khuyên + 4 cung = 8 = số ô 1",
                  "Đếm lại: 4 khuyên cộng 4 mũi tên bằng 8 cung, đúng bằng số ô 1 trong ma trận và số cặp đã liệt kê. Bốn cách viết, cùng một tập 8 cặp.",
                  title="Bốn cách, một tập")
        for k, (a, b) in enumerate(R):
            i, j = a - 1, b - 1
            src = loopc[a] if a == b else (P[a] + P[b]) / 2
            dst = cells[(i, j)].get_center()
            self.pen([src, dst], 0.8, NC[a - 1], lit=False, trail=0.45, pulse_end=True, pulse_r=0.4)
            self.adv(0.55)
        self.adv(0.6)
        eight = txt("8", 60, GOLD).move_to([-3.3, -1.0, 0])
        self.adv(0.5, FadeIn(eight, scale=0.6))
        self.orbit(ring_points(eight.get_center(), 0.6, 0.6, n=40), 3.0, GOLD)
        self.later(eight)

        # 9 ---- bắc cầu
        self.beat("trans", "1 → 2 → 4 và có cung tắt 1 → 4",
                  "Đồ thị còn cho thấy tính bắc cầu: đi 1 đến 2 rồi 2 đến 4, luôn có sẵn cung tắt 1 đến 4. Vì nếu a chia hết b và b chia hết c thì a chia hết c.",
                  title="Bắc cầu")
        for rep in range(2):
            self.pen([P[1] + RIGHT * 0.45, P[2] + LEFT * 0.45, P[2] + DOWN * 0.45, P[4] + UP * 0.45], 2.0, LIME,
                     width=4, lit_width=3.4, lit_opacity=0.8)
            self.adv(2.0)
            d = (P[4] - P[1]) / np.linalg.norm(P[4] - P[1])
            self.pen([P[1] + d * 0.45, P[4] - d * 0.45], 1.2, GOLD, width=4.5, lit_width=4, pulse_end=True)
            self.adv(1.6)
            self.sweep(dur=0.3)
        rule = txt("a | b  và  b | c   ⇒   a | c", 24, GOLD).move_to([0, 0.9, 0])
        self.adv(0.5, FadeIn(rule))
        self.orbit_box(rule, GOLD, period=5.0)
        self.later(rule, gn, arrows, loops, small)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Quan hệ chia hết trên {1, 2, 3, 4, 5, 6}", 24, INK),
                   txt("có bao nhiêu cặp?", 24, INK),
                   txt("Ma trận của nó có bao nhiêu số 0?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 2.5, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: quan hệ chia hết trên tập 1 đến 6 có bao nhiêu cặp? Ma trận 6 nhân 6 của nó có bao nhiêu số 0? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        hint = txt("Gợi ý: duyệt từng hàng a như cách 2", 22, SOFT).move_to([0, 0.4, 0])
        self.adv(0.5, FadeIn(hint))
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
