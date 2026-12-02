"""Reel 9:16 - Quan hệ hay hàm? Domain, codomain, range và đếm m^n hàm (06-01)."""
from glow_reel import *  # noqa: F401,F403

AP = {1: np.array([-1.7, 4.2, 0]), 2: np.array([-1.7, 2.8, 0]), 3: np.array([-1.7, 1.4, 0])}
BP = {"a": np.array([1.7, 3.5, 0]), "b": np.array([1.7, 2.1, 0])}
R1 = [(1, "a"), (2, "b"), (3, "a")]
R2 = [(1, "a"), (1, "b"), (2, "a"), (3, "b")]
R3 = [(1, "a"), (2, "a")]


def ends(pa, pb, r=0.42):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def outdeg(R):
    return [sum(1 for x, _ in R if x == k) for k in (1, 2, 3)]


class FuncCheck(GlowReel):
    REEL_TITLE = "Mỗi đầu vào, đúng một đầu ra"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel quan hệ hay hàm, domain, codomain, range và đếm số hàm (06-01)."

    def draw_rel(self, R, col, bad_col=None):
        arrows = VGroup()
        deg = outdeg(R)
        for x, y in R:
            c = bad_col if (bad_col and deg[x - 1] != 1) else col
            s, e = ends(AP[x], BP[y])
            self.pen([s, e], 0.8, c, lit=False, pulse_end=True, pulse_r=0.45)
            ar = Arrow(s, e, buff=0, color=c, stroke_width=3, max_tip_length_to_length_ratio=0.1)
            arrows.add(ar)
            self.adv(0.85, GrowArrow(ar))
        return arrows

    def counts(self, R):
        deg = outdeg(R)
        g = VGroup()
        for k, d in zip((1, 2, 3), deg):
            col = LIME if d == 1 else WARN
            g.add(mono(str(d), 26, col).move_to(AP[k] + LEFT * 1.05))
        return g

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        ea = Ellipse(width=1.6, height=4.2, color=CYAN, stroke_width=2).move_to([-1.7, 2.8, 0])
        eb = Ellipse(width=1.6, height=3.2, color=PEACH, stroke_width=2).move_to([1.7, 2.8, 0])
        na = VGroup(*[node(k, p, CYAN, r=0.38, size=24) for k, p in AP.items()])
        nb = VGroup(*[node(k, p, PEACH, r=0.38, size=24) for k, p in BP.items()])
        la = txt("A = {1, 2, 3}", 22, CYAN).next_to(ea, DOWN, buff=0.2)
        lb = txt("B = {a, b}", 22, PEACH).move_to([1.7, la.get_y(), 0])
        code = mono("def f(x): return ...", 22, SOFT).move_to([0, -0.6, 0])
        self.beat("hook", "Hàm = mỗi đầu vào có đúng một đầu ra",
                  "Một hàm số giống một hàm trong code: đưa vào một giá trị, nhận về đúng một kết quả. Ta lấy hai tập nhỏ, A gồm 1, 2, 3 và B gồm a, b, rồi kiểm tra ba quan hệ xem cái nào thật sự là hàm.",
                  FadeIn(ea), FadeIn(eb))
        self.adv(1.2, FadeIn(na, lag_ratio=0.3), FadeIn(nb, lag_ratio=0.3))
        self.adv(0.6, FadeIn(la), FadeIn(lb))
        self.orbit(ring_points(ea.get_center(), 0.8, 2.1), 6.0, CYAN)
        self.orbit(ring_points(eb.get_center(), 0.8, 1.6), 6.0, PEACH)
        self.adv(0.6, FadeIn(code))
        for k in (1, 2, 3):
            self.pulse(AP[k], CYAN, r=0.6)
            self.adv(0.7)
        self.later(code)

        # 2 ---- R1
        pairs1 = mono("R1 = {(1,a), (2,b), (3,a)}", 24, LIME).move_to([0, -0.4, 0])
        self.beat("r1", "R1: mỗi phần tử A ra đúng 1 mũi tên",
                  "Quan hệ R1 gồm các cặp 1 tới a, 2 tới b, 3 tới a. Đếm số mũi tên đi ra từ mỗi phần tử của A: một, một, một. Hai đầu vào 1 và 3 cùng trỏ về a là hoàn toàn được phép. R1 là một hàm.",
                  FadeIn(pairs1), title="Kiểm tra R1")
        a1 = self.draw_rel(R1, LIME)
        c1 = self.counts(R1)
        for k in range(3):
            self.pulse(c1[k].get_center(), LIME, r=0.45)
            self.adv(0.5, FadeIn(c1[k], scale=0.6))
        v1 = txt("✓ R1 là hàm", 28, LIME).move_to([0, -1.3, 0])
        self.adv(0.6, FadeIn(v1))
        self.orbit_box(v1, LIME, period=5.0)
        self.later(a1, c1, pairs1, v1)

        # 3 ---- R2
        pairs2 = mono("R2 = {(1,a), (1,b), (2,a), (3,b)}", 24, INK).move_to([0, -0.4, 0])
        self.beat("r2", "R2: đầu vào 1 bắn ra hai đầu ra",
                  "Quan hệ R2 có thêm cặp 1 tới b. Giờ đầu vào 1 có hai mũi tên, một tới a và một tới b. Gọi f của 1 thì máy không biết trả về a hay b. Chỉ một vi phạm là đủ: R2 không phải hàm.",
                  FadeIn(pairs2), title="Kiểm tra R2")
        a2 = self.draw_rel(R2, SKY, bad_col=WARN)
        c2 = self.counts(R2)
        self.adv(0.6, FadeIn(c2))
        self.pulse(AP[1], WARN, r=0.9)
        self.pulse(c2[0].get_center(), WARN, r=0.5, at=0.4)
        v2 = txt("✗ 1 có hai ảnh → không phải hàm", 26, WARN).move_to([0, -1.3, 0])
        self.adv(0.8, FadeIn(v2))
        self.later(a2, c2, pairs2, v2)

        # 4 ---- R3
        pairs3 = mono("R3 = {(1,a), (2,a)}", 24, INK).move_to([0, -0.4, 0])
        self.beat("r3", "R3: phần tử 3 không có ảnh",
                  "Quan hệ R3 chỉ có hai cặp, 1 tới a và 2 tới a. Phần tử 3 bị bỏ rơi, không có mũi tên nào. R3 không phải hàm toàn phần trên A; nó là hàm bộ phận, giống hàm một chia x không xác định tại 0.",
                  FadeIn(pairs3), title="Kiểm tra R3")
        a3 = self.draw_rel(R3, SKY)
        c3 = self.counts(R3)
        self.adv(0.6, FadeIn(c3))
        ring = Circle(radius=0.55, color=WARN, stroke_width=3).move_to(AP[3])
        self.pulse(AP[3], WARN, r=0.9)
        self.adv(0.6, Create(ring))
        v3 = txt("✗ 3 không có ảnh → hàm bộ phận", 26, WARN).move_to([0, -1.3, 0])
        self.adv(0.8, FadeIn(v3))
        self.later(a3, c3, pairs3, v3, ring)

        # 5 ---- quy tắc
        rows = VGroup(
            mono("R1  bậc ra [1,1,1]  ✓ hàm", 24, LIME),
            mono("R2  bậc ra [2,1,1]  ✗", 24, WARN),
            mono("R3  bậc ra [1,1,0]  ✗", 24, WARN)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rows.move_to([0, -1.25, 0])
        self.beat("rule", "Hàm ⇔ mọi bậc ra đều bằng 1",
                  "Gom lại thành một quy tắc máy cũng kiểm được: đếm bậc ra của từng phần tử trong A. Quan hệ là hàm toàn phần khi và chỉ khi mọi bậc ra đều đúng bằng 1. Lớn hơn 1 là mơ hồ, bằng 0 là thiếu.",
                  title="Một quy tắc kiểm tra")
        for k in range(3):
            self.pen([rows[k].get_left() + LEFT * 0.2, rows[k].get_right() + RIGHT * 0.2], 0.9,
                     [LIME, WARN, WARN][k], lit=False, trail=0.5)
            self.adv(1.0, FadeIn(rows[k]))
        aa = self.draw_rel(R1, LIME)
        self.orbit_box(rows[0], LIME, period=5.0)
        self.later(rows, aa, ea, eb, na, nb, la, lb)

        # 6 ---- codomain vs range
        xs = [-3, -2, -1, 0, 1, 2, 3]
        xp = {x: np.array([-2.0, 4.6 - 0.62 * i, 0]) for i, x in enumerate(xs)}
        yp = {y: np.array([2.0, 4.75 - 0.47 * y, 0]) for y in range(10)}
        cx = VGroup(*[cell(x, xp[x], w=0.8, h=0.5, color=CYAN, size=20) for x in xs])
        cy = VGroup(*[cell(y, yp[y], w=0.7, h=0.4, color=DIM, size=18, label_color=SOFT) for y in range(10)])
        hx = txt("Domain", 20, CYAN).next_to(cx, UP, buff=0.18)
        hy = txt("Codomain", 20, PEACH).next_to(cy, UP, buff=0.12)
        self.beat("range", "f(x) = x²: Range nhỏ hơn Codomain",
                  "Phân biệt hai tập hay bị lẫn. Với f bằng x bình phương, xét đầu vào từ trừ 3 đến 3, tập đích khai báo là các số nguyên. Nhưng ảnh thật sự chỉ rơi vào 0, 1, 4, 9: đó là Range, nhỏ hơn hẳn Codomain.",
                  FadeIn(cx), FadeIn(cy), FadeIn(hx), FadeIn(hy), title="Codomain và Range")
        hit = set()
        for i, x in enumerate(xs):
            y = x * x
            s = xp[x] + RIGHT * 0.45
            e = yp[y] + LEFT * 0.4
            self.pen([s, e], 0.7, spectral_n(i, 7), lit=True, lit_width=2, lit_opacity=0.5,
                     pulse_end=True, pulse_r=0.4)
            anims = []
            if y not in hit:
                hit.add(y)
                anims = [cy[y][0].animate.set_stroke(GOLD, 3), cy[y][1].animate.set_color(GOLD)]
            self.adv(0.8, *anims)
        rg = txt("Range = {0, 1, 4, 9} ⊊ Codomain", 26, GOLD).move_to([0, -0.4, 0])
        self.adv(0.6, FadeIn(rg))
        self.orbit_box(rg, GOLD, period=5.0)
        self.later(cx, cy, hx, hy, rg)

        # 7 ---- đếm A -> B
        slots = VGroup(*[mono(f"f({k}) ∈ {{a,b}}", 22, CYAN) for k in (1, 2, 3)]).arrange(RIGHT, buff=0.35)
        slots.move_to([0, 4.7, 0])
        fs = ["".join(t) for t in [(p, q, r) for p in "ab" for q in "ab" for r in "ab"]]
        grid = VGroup(*[cell(" ".join(s), [-3.15 + 2.1 * (i % 4), 3.4 - 1.05 * (i // 4), 0], w=1.8, h=0.75,
                             color=DIM, size=22, label_color=SOFT) for i, s in enumerate(fs)])
        eq7 = mono("2 × 2 × 2 = 2³ = 8", 30, GOLD).move_to([0, 0.6, 0])
        sub7 = txt("chuỗi f(1) f(2) f(3)", 20, SOFT).move_to([0, 1.45, 0])
        self.beat("count_ab", "A → B: 2 × 2 × 2 = 8 hàm",
                  "Bây giờ đếm. Một hàm từ A sang B được xác định hoàn toàn bởi ba lựa chọn: f của 1, f của 2, f của 3, mỗi cái có hai cách, a hoặc b. Liệt kê đủ cả tám chuỗi, đúng hai nhân hai nhân hai bằng 8 hàm.",
                  FadeIn(slots), FadeIn(grid), FadeIn(sub7), title="Đếm số hàm A → B")
        for i in range(8):
            c = grid[i]
            self.pen(rect_points(c, 0.06), 0.7, spectral_n(i, 8), lit=False, trail=0.5)
            self.adv(0.75, c[0].animate.set_stroke(spectral_n(i, 8), 2.6), c[1].animate.set_color(INK))
        self.adv(0.6, FadeIn(eq7))
        self.pulse(eq7.get_center(), GOLD, r=1.2)
        self.orbit_box(eq7, GOLD, period=5.0)
        self.later(slots, grid, eq7, sub7)

        # 8 ---- đếm B -> A
        slots8 = VGroup(*[mono(f"f({k}) ∈ {{1,2,3}}", 22, PEACH) for k in "ab"]).arrange(RIGHT, buff=0.5)
        slots8.move_to([0, 4.7, 0])
        gs = [f"{p} {q}" for p in "123" for q in "123"]
        grid8 = VGroup(*[cell(s, [-2.1 + 2.1 * (i % 3), 3.6 - 0.95 * (i // 3), 0], w=1.6, h=0.7, color=DIM,
                              size=22, label_color=SOFT) for i, s in enumerate(gs)])
        eq8 = mono("3 × 3 = 3² = 9", 30, GOLD).move_to([0, 0.15, 0])
        self.beat("count_ba", "B → A: 3 × 3 = 9 hàm",
                  "Đảo chiều, từ B sang A. Giờ chỉ có hai phần tử a và b cần chọn ảnh, nhưng mỗi phần tử có ba lựa chọn 1, 2 hoặc 3. Lưới ba nhân ba cho đúng 9 hàm, nhiều hơn 8 dù hai tập vẫn như cũ.",
                  FadeIn(slots8), FadeIn(grid8), title="Đếm số hàm B → A")
        for i in range(9):
            c = grid8[i]
            self.pen(rect_points(c, 0.06), 0.65, spectral_n(i, 9), lit=False, trail=0.5)
            self.adv(0.7, c[0].animate.set_stroke(spectral_n(i, 9), 2.6), c[1].animate.set_color(INK))
        self.adv(0.6, FadeIn(eq8))
        self.pulse(eq8.get_center(), GOLD, r=1.2)
        self.orbit_box(eq8, GOLD, period=5.0)
        self.later(slots8, grid8, eq8)

        # 9 ---- |đích|^|nguồn|
        big = mono("|B|^|A| = m^n", 40, GOLD).move_to([0, 4.3, 0])
        ex = VGroup(
            mono("A→B:  2^3 = 8", 26, CYAN),
            mono("B→A:  3^2 = 9", 26, PEACH),
            mono("{0,1}^2 → {0,1}:  2^4 = 16", 24, LIME),
            mono("{0,1}^3 → {0,1}:  2^8 = 256", 24, LIME)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        ex.move_to([0, 1.6, 0])
        self.beat("power", "Cơ số = |Đích|, số mũ = |Nguồn|",
                  "Quy tắc chung: số hàm bằng kích thước tập đích mũ kích thước tập nguồn. Cơ số là số lựa chọn, số mũ là số lần chọn. Hàm Boolean hai biến có 4 đầu vào nên có 2 mũ 4 bằng 16 hàm; ba biến đã là 256.",
                  FadeIn(big), title="Đích mũ Nguồn")
        self.pulse(big.get_center(), GOLD, r=1.4)
        for k in range(4):
            self.pen([ex[k].get_left() + LEFT * 0.2, ex[k].get_right() + RIGHT * 0.2], 0.9,
                     [CYAN, PEACH, LIME, LIME][k], lit=False, trail=0.5)
            self.adv(1.1, FadeIn(ex[k]))
        self.orbit_box(big, GOLD, period=5.0)
        self.later(big, ex)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("A = {1, 2, 3, 4},  B = {0, 1}", 24, INK),
                   txt("Có bao nhiêu hàm A → B?", 24, INK),
                   txt("Và bao nhiêu hàm từ A vào chính A?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: A có bốn phần tử 1, 2, 3, 4, còn B gồm 0 và 1. Có bao nhiêu hàm từ A sang B? Và có bao nhiêu hàm từ A vào chính nó? Nhớ thứ tự: đích mũ nguồn. Viết đáp án ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
