"""Reel 9:16 - Ma trận kề, danh sách kề, A^2 đếm đường đi và CSR trên đồ thị 4 đỉnh (12-02)."""
from glow_reel import *  # noqa: F401,F403

P = {0: np.array([-3.2, 4.5, 0]), 1: np.array([-3.2, 2.5, 0]), 2: np.array([-1.9, 3.5, 0]),
     3: np.array([-0.6, 3.5, 0])}
E = [(0, 1), (0, 2), (1, 2), (2, 3)]
A = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
ADJ = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}


def mpos(i, j):
    return np.array([1.0 + 0.7 * j, 4.55 - 0.7 * i, 0])


def ends(u, v, r=0.36):
    pa, pb = P[u], P[v]
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


class GraphRepr(GlowReel):
    REEL_TITLE = "Lưu một đồ thị vào RAM"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel ma trận kề, danh sách kề và A bình phương (12-02)."

    def mcell(self, i, j, v, col=None):
        c = col or (GOLD if v else DIM)
        return cell(v, mpos(i, j), w=0.6, h=0.6, color=c, size=22, label_color=c if v else DIM)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        nodes = VGroup(*[node(k, p, CYAN, r=0.34, size=24) for k, p in P.items()])
        lines = VGroup(*[Line(*ends(u, v), color=SOFT, stroke_width=2.5) for u, v in E])
        q = txt("4 đỉnh, 4 cạnh: lưu vào RAM thế nào?", 26, GOLD).move_to([0, 1.0, 0])
        self.beat("hook", "Cùng một đồ thị, hai cách lưu",
                  "Đây là một đồ thị nhỏ: bốn đỉnh 0, 1, 2, 3 và bốn cạnh. Máy tính không nhìn thấy hình vẽ, nó chỉ có những ô nhớ. Vậy ta cất đồ thị này vào RAM như thế nào cho gọn và tra cho nhanh?",
                  FadeIn(nodes, lag_ratio=0.2))
        for k, (u, v) in enumerate(E):
            self.pen(list(ends(u, v)), 0.9, spectral_n(k, 4), lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.0, Create(lines[k]))
        self.adv(0.6, FadeIn(q))
        self.orbit_box(q, GOLD, period=5.0)
        self.later(q)

        # 2 ---- ma trận kề
        cells = {(i, j): self.mcell(i, j, 0) for i in range(4) for j in range(4)}
        grid = VGroup(*cells.values())
        rl = VGroup(*[mono(str(i), 20, CYAN).move_to(mpos(i, 0) + LEFT * 0.65) for i in range(4)])
        cl = VGroup(*[mono(str(j), 20, CYAN).move_to(mpos(0, j) + UP * 0.6) for j in range(4)])
        lab = txt("A[u][v] = 1 nếu có cạnh u–v", 24, INK).move_to([0, 1.0, 0])
        self.beat("matrix", "Ma trận kề: bảng 4 × 4 = 16 ô",
                  "Cách thứ nhất là ma trận kề: một bảng bốn nhân bốn, mười sáu ô, ban đầu toàn số không. Mỗi cạnh u nối v bật hai ô thành một, ô hàng u cột v và ô hàng v cột u, vì đồ thị vô hướng nên bảng đối xứng.",
                  FadeIn(grid), FadeIn(rl), FadeIn(cl), title="Ma trận kề")
        self.adv(0.5, FadeIn(lab))
        for k, (u, v) in enumerate(E):
            col = spectral_n(k, 4)
            self.pen(list(ends(u, v)), 0.8, col, lit=False)
            self.pen([P[v], mpos(u, v)], 0.9, col, lit=False, delay=0.8, pulse_end=True, pulse_r=0.4)
            self.adv(1.7)
            n1, n2 = self.mcell(u, v, 1), self.mcell(v, u, 1)
            self.adv(0.6, Transform(cells[(u, v)], n1), Transform(cells[(v, u)], n2))
        self.later(lab)

        # 3 ---- tra cứu O(1)
        t1 = mono("A[1][3] = 0  → không có cạnh", 24, WARN).move_to([0, 1.0, 0])
        t2 = mono("hàng 2: 1+1+0+1 = 3 = deg(2)", 24, LIME).move_to([0, 0.2, 0])
        self.beat("lookup", "Hỏi có cạnh không: nhảy thẳng tới 1 ô",
                  "Muốn biết đỉnh 1 và đỉnh 3 có nối nhau không? Nhảy thẳng tới hàng 1 cột 3, đọc ra số không. Một phép đọc, độ phức tạp O của 1. Cộng cả hàng 2 lại được 3, đúng bằng bậc của đỉnh 2.",
                  title="Tra cạnh trong O(1)")
        self.pen([mpos(1, 0) + LEFT * 0.65, mpos(1, 3)], 1.0, WARN, lit=False, pulse_end=True)
        self.adv(1.3)
        self.adv(0.6, FadeIn(t1))
        self.adv(1.5)
        self.pen([mpos(2, 0) + LEFT * 0.4, mpos(2, 3) + RIGHT * 0.4], 2.4, LIME, trail=0.7)
        for j in range(4):
            self.pulse(mpos(2, j), LIME if A[2][j] else DIM, r=0.45, at=0.3 + 0.55 * j)
        self.adv(2.8)
        self.pulse(P[2], LIME, r=0.8)
        self.adv(0.6, FadeIn(t2))
        self.later(t1, t2)

        # 4 ---- danh sách kề
        heads = VGroup(*[mono(f"{u}:", 24, CYAN).move_to([-2.9, 1.1 - 0.75 * u, 0]) for u in range(4)])
        slots = {}
        for u in range(4):
            for k, v in enumerate(ADJ[u]):
                slots[(u, v)] = cell(v, [-2.1 + 0.75 * k, 1.1 - 0.75 * u, 0], w=0.6, h=0.6, color=PEACH, size=22)
        cnt = mono("8 phần tử = 2|E|", 24, PEACH).move_to([0, -1.95, 0])
        self.beat("list", "Danh sách kề: mỗi đỉnh giữ danh sách hàng xóm",
                  "Cách thứ hai là danh sách kề: mỗi đỉnh chỉ giữ danh sách hàng xóm của mình. Đi qua từng cạnh, ta thêm v vào danh sách của u và thêm u vào danh sách của v. Tổng cộng tám phần tử, đúng bằng hai lần số cạnh.",
                  FadeIn(heads), title="Danh sách kề")
        shown = VGroup()
        for k, (u, v) in enumerate(E):
            col = spectral_n(k, 4)
            self.pen(list(ends(u, v)), 0.8, col, lit=False, pulse_end=True, pulse_r=0.35)
            self.adv(0.9)
            self.adv(0.7, FadeIn(slots[(u, v)], shift=LEFT * 0.3), FadeIn(slots[(v, u)], shift=LEFT * 0.3))
            shown.add(slots[(u, v)], slots[(v, u)])
        self.adv(0.6, FadeIn(cnt))
        self.orbit_box(cnt, PEACH, period=5.0)
        self.later(cnt)

        # 5 ---- duyệt hàng xóm
        cmp = VGroup(mono("ma trận: quét 4 ô", 22, GOLD), mono("danh sách: đọc 1 ô", 22, PEACH)).arrange(DOWN, buff=0.2)
        cmp.move_to([0, -1.95, 0])
        self.beat("scan", "Duyệt hàng xóm: O(V) so với O(deg)",
                  "Giờ hỏi ngược lại: đỉnh 3 có những hàng xóm nào? Với ma trận, ta phải quét hết cả hàng, bốn ô, dù chỉ một ô là số một. Với danh sách kề, ta đọc đúng một phần tử. Đồ thị càng thưa, danh sách càng thắng.",
                  title="Duyệt hàng xóm")
        self.pen([mpos(3, 0) + LEFT * 0.4, mpos(3, 3) + RIGHT * 0.4], 3.2, GOLD, trail=0.7)
        for j in range(4):
            self.pulse(mpos(3, j), GOLD if A[3][j] else DIM, r=0.45, at=0.4 + 0.75 * j)
        self.adv(3.4)
        self.pen([heads[3].get_center(), slots[(3, 2)].get_center()], 0.8, PEACH, lit=False, pulse_end=True)
        self.adv(1.0)
        self.adv(0.6, FadeIn(cmp))
        self.later(cmp)

        # 6 ---- (A^2)_{2,2}
        self.freeze(*shown, heads)
        hrow = SurroundingRectangle(VGroup(*[cells[(2, j)] for j in range(4)]), color=LIME, buff=0.05)
        hcol = SurroundingRectangle(VGroup(*[cells[(i, 2)] for i in range(4)]), color=SKY, buff=0.05)
        f6 = mono("(A²)₂,₂ = 1·1 + 1·1 + 0·0 + 1·1 = 3", 23, LIME).move_to([0, 1.0, 0])
        self.beat("a2diag", "Nhân A với A: ô (2,2) đếm đường đi dài 2",
                  "Phép màu của ma trận: nhân A với chính nó. Ô hàng 2 cột 2 của A bình phương lấy hàng 2 nhân với cột 2, được 3. Số 3 này đếm số đường đi dài hai bước từ 2 quay về 2: qua 0, qua 1, hoặc qua 3.",
                  FadeOut(shown), FadeOut(heads), Create(hrow), Create(hcol), title="A² đếm đường đi")
        self.adv(0.6, FadeIn(f6))
        for k, m in enumerate([0, 1, 3]):
            a, b = ends(2, m)
            self.pen([a, b, a], 2.0, spectral_n(k, 3), lit=False, trail=0.6, pulse_end=True, pulse_r=0.45)
            self.adv(2.4)
        self.pulse(P[2], LIME, r=0.9)
        self.adv(0.6)
        self.later(hrow, hcol, f6)

        # 7 ---- (A^2)_{0,3}
        hr0 = SurroundingRectangle(VGroup(*[cells[(0, j)] for j in range(4)]), color=LIME, buff=0.05)
        hc3 = SurroundingRectangle(VGroup(*[cells[(i, 3)] for i in range(4)]), color=SKY, buff=0.05)
        f7 = mono("(A²)₀,₃ = 0·0 + 1·0 + 1·1 + 0·0 = 1", 23, LIME).move_to([0, 1.0, 0])
        w7 = mono("0 → 2 → 3", 26, GOLD).move_to([0, 0.1, 0])
        self.beat("a2off", "Ô (0,3) = 1: đúng một đường đi 0 → 2 → 3",
                  "Thử ô hàng 0 cột 3. Hàng 0 nhân cột 3 chỉ có một tích khác không, ở vị trí đỉnh 2. Kết quả bằng 1: có đúng một đường đi dài hai bước từ 0 tới 3, đó là 0 sang 2 rồi sang 3.",
                  Create(hr0), Create(hc3), title="A² đếm đường đi")
        self.adv(0.6, FadeIn(f7))
        for j in range(4):
            self.pulse(mpos(0, j), LIME if A[0][j] * A[j][3] else DIM, r=0.4, at=0.6 * j)
            self.pulse(mpos(j, 3), SKY if A[0][j] * A[j][3] else DIM, r=0.4, at=0.6 * j)
        self.adv(2.6)
        a, b = ends(0, 2)
        c, d = ends(2, 3)
        self.pen([a, b, c, d], 2.4, GOLD, trail=0.7, pulse_end=True)
        self.adv(2.6)
        self.adv(0.6, FadeIn(w7))
        self.later(hr0, hc3, f7, w7, grid, rl, cl, nodes, lines)

        # 8 ---- quy mô thật
        dots = VGroup(*[Dot([-3.2 + 0.32 * (k % 21), 4.6 - 0.32 * (k // 21), 0], radius=0.05, color=DIM)
                        for k in range(21 * 9)])
        rng = np.random.default_rng(3)
        hot = rng.choice(len(dots), 3, replace=False)
        b1 = Rectangle(width=0.01, height=0.5, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_to([-3.4, 0.9, 0], aligned_edge=LEFT)
        b2 = Rectangle(width=0.01, height=0.5, fill_color=PEACH, fill_opacity=0.9, stroke_width=0).move_to([-3.4, -0.6, 0], aligned_edge=LEFT)
        l1 = txt("Ma trận: 100.000² ô ≈ 10 GB", 22, GOLD).move_to([0, 1.55, 0])
        l2 = txt("Danh sách: 2·500.000·4 byte = 4 MB", 22, PEACH).move_to([0, 0.05, 0])
        sc = txt("thang log: mỗi vạch = ×10", 18, SOFT).move_to([0, -1.4, 0])
        self.beat("scale", "100.000 đỉnh: 10 GB so với 4 MB",
                  "Phóng lên quy mô thật: một trăm nghìn đỉnh, mỗi đỉnh khoảng mười hàng xóm. Ma trận cần mười tỷ ô, khoảng mười gigabyte, và gần như toàn số không. Danh sách kề chỉ cần bốn megabyte, nhỏ hơn hai nghìn năm trăm lần.",
                  FadeIn(dots, lag_ratio=0.002), title="Quy mô thật")
        for k in hot:
            self.pulse(dots[k].get_center(), GOLD, r=0.3)
            self.adv(0.5, dots[k].animate.set_color(GOLD))
        self.adv(0.6, FadeIn(l1), FadeIn(l2), FadeIn(sc))
        ticks = VGroup(*[Line([-3.4 + 0.7 * d, -1.0, 0], [-3.4 + 0.7 * d, -0.9, 0], color=DIM) for d in range(11)])
        self.adv(0.5, FadeIn(ticks))
        self.adv(2.5, b1.animate.stretch_to_fit_width(0.7 * 10).move_to([-3.4, 0.9, 0], aligned_edge=LEFT),
                 b2.animate.stretch_to_fit_width(0.7 * 6.6).move_to([-3.4, -0.6, 0], aligned_edge=LEFT))
        self.pulse(b2.get_right(), PEACH, r=0.5)
        self.adv(0.6)
        self.later(dots, b1, b2, l1, l2, sc, ticks)

        # 9 ---- CSR
        off = [0, 2, 4, 7, 8]
        tgt = [1, 2, 0, 2, 0, 1, 3, 2]
        oc = VGroup(*[cell(v, [-2.4 + 0.8 * k, 3.9, 0], w=0.66, h=0.62, color=CYAN, size=22) for k, v in enumerate(off)])
        tc = VGroup(*[cell(v, [-2.8 + 0.8 * k, 1.9, 0], w=0.66, h=0.62, color=PEACH, size=22) for k, v in enumerate(tgt)])
        ol = txt("offset", 20, CYAN).next_to(oc, UP, buff=0.2)
        tl = txt("hàng xóm (liền nhau trong RAM)", 20, PEACH).next_to(tc, DOWN, buff=0.2)
        n9 = mono("đỉnh 2: tgt[4 … 7) = 0, 1, 3", 24, GOLD).move_to([0, -0.3, 0])
        self.beat("csr", "CSR: ép danh sách kề thành 2 mảng phẳng",
                  "Đồ thị khổng lồ như đồ thị web còn được ép gọn hơn nữa, gọi là CSR. Hai mảng phẳng: mảng offset cho biết danh sách của mỗi đỉnh bắt đầu ở đâu, mảng hàng xóm nằm liền nhau trong RAM. Hàng xóm của đỉnh 2 là đoạn từ vị trí 4 tới 7.",
                  FadeIn(oc, lag_ratio=0.15), FadeIn(ol), title="Nén CSR")
        self.adv(1.2, FadeIn(tc, lag_ratio=0.1), FadeIn(tl))
        for u in range(4):
            s, e = off[u], off[u + 1]
            br = SurroundingRectangle(VGroup(*tc[s:e]), color=spectral_n(u, 4), buff=0.06)
            self.pen([oc[u].get_bottom(), tc[s].get_top()], 0.8, spectral_n(u, 4), lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(0.9)
            self.adv(0.6, Create(br))
            self.adv(0.4, FadeOut(br))
        self.adv(0.6, FadeIn(n9))
        self.later(oc, tc, ol, tl, n9)

        # 10 ---- tóm tắt + đố
        s1 = txt("Ma trận kề: Θ(V²) RAM, tra cạnh O(1)", 24, GOLD)
        s2 = txt("Danh sách kề: Θ(V+E) RAM, duyệt kề O(deg)", 24, PEACH)
        s3 = txt("(Aᵏ)ᵤ,ᵥ = số đường đi dài k từ u tới v", 24, LIME)
        summ = VGroup(s1, s2, s3).arrange(DOWN, buff=0.3).move_to([0, 4.0, 0])
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Trên đồ thị 4 đỉnh vừa rồi, (A²)₀,₁ = ?", 24, INK),
                   txt("Đó là những đường đi nào?", 24, INK)).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: ma trận kề tốn bình phương số đỉnh ô nhớ nhưng tra cạnh tức thì; danh sách kề tốn tỉ lệ với số đỉnh cộng số cạnh. Đố bạn: trên đồ thị vừa rồi, ô hàng 0 cột 1 của A bình phương bằng bao nhiêu, và đó là những đường đi nào?",
                  FadeIn(summ, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(q))
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
