"""Reel 9:16 - 8 hay 7 phép nhân: Strassen, AlphaTensor 47, AlphaDev sort3 và vai trò của hằng số (14-05)."""
from itertools import permutations
from math import log
from glow_reel import *  # noqa: F401,F403


class LearnedAlgo(GlowReel):
    REEL_TITLE = "Bớt một phép nhân"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Strassen, AlphaTensor và AlphaDev (14-05)."

    def mat(self, names, c, col):
        g = VGroup(*[cell(n, c + np.array([0.7 * (k % 2), -0.7 * (k // 2), 0]), w=0.62, h=0.62, color=col, size=22, font=BODY_FONT)
                     for k, n in enumerate(names)])
        return g

    def tree(self, b, depth, top, w, col):
        lines = VGroup()
        level = [top]
        for d in range(depth):
            nxt = []
            span = w / (b ** d)
            for p in level:
                for k in range(b):
                    q = p + np.array([(k - (b - 1) / 2) * span / b, -1.1, 0])
                    lines.add(Line(p, q, color=col, stroke_width=2.2 / (d + 1), stroke_opacity=0.85))
                    nxt.append(q)
            level = nxt
        return lines, level

    def construct(self):
        self.setup_reel()
        A = self.mat(["a", "b", "c", "d"], np.array([-3.0, 4.6, 0]), CYAN)
        B = self.mat(["e", "f", "g", "h"], np.array([-0.6, 4.6, 0]), PEACH)
        dot = txt("×", 30, INK).move_to([-1.3, 4.25, 0])
        eq = txt("=", 30, INK).move_to([1.1, 4.25, 0])
        Cn = ["ae+bg", "af+bh", "ce+dg", "cf+dh"]
        Cm = VGroup(*[cell(n, np.array([2.1 + 1.25 * (k % 2), 4.6 - 0.7 * (k // 2), 0]), w=1.15, h=0.62, color=LIME, size=18, font=BODY_FONT)
                      for k, n in enumerate(Cn)])

        # 1-2 ---- 8 phép nhân
        q = txt("Nhân hai ma trận 2×2 cần bao nhiêu phép nhân?", 24, GOLD).move_to([0, 2.4, 0])
        self.beat("hook", "Nhân hai ma trận 2 × 2",
                  "Nhân hai ma trận hai nhân hai, cách học ở trường. Mỗi ô kết quả là một hàng nhân một cột: hai phép nhân, một phép cộng. Bốn ô, vậy tổng cộng bao nhiêu phép nhân? Và liệu có thể bớt đi một phép không?",
                  FadeIn(A), FadeIn(B), FadeIn(dot), FadeIn(eq))
        self.adv(0.8, FadeIn(q))
        cnt = ValueTracker(0)
        num = always_redraw(lambda: mono(f"phép nhân: {int(round(cnt.get_value()))}", 26, GOLD).move_to([0, 1.4, 0]))
        self.add(num)
        k = 0
        for r in range(2):
            for c in range(2):
                for m in range(2):
                    self.pen([A[2 * r + m].get_center(), B[2 * m + c].get_center()], 0.6, spectral_n(2 * r + c, 4), lit=False, pulse_end=True, pulse_r=0.35)
                    k += 1
                    self.adv(0.65, cnt.animate.set_value(k))
                self.adv(0.4, FadeIn(Cm[2 * r + c], scale=0.7))
        self.adv(0.5)
        self.later(q)

        f2 = mono("8 phép nhân, 4 phép cộng", 26, INK).move_to([0, 2.4, 0])
        s7 = VGroup(*[mono(s, 17, INK) for s in ["M1=(a+d)(e+h)", "M2=(c+d)e", "M3=a(f−h)", "M4=d(g−e)",
                                                  "M5=(a+b)h", "M6=(c−a)(e+f)", "M7=(b−d)(g+h)"]])
        s7.arrange_in_grid(rows=4, cols=2, buff=(0.4, 0.14), flow_order="dr").move_to([0, 0.3, 0])
        self.beat("strassen", "Strassen 1969: chỉ cần 7 phép nhân",
                  "Cách thường cần tám phép nhân. Năm 1969, Volker Strassen tìm ra một mẹo: tính bảy tích M1 tới M7 có vẻ kỳ quặc, rồi cộng trừ chúng lại là ra đủ bốn ô. Bảy phép nhân, đổi lại nhiều phép cộng hơn.",
                  FadeIn(f2), title="Mẹo của Strassen")
        for i in range(7):
            self.pulse(s7[i].get_center(), spectral_n(i, 7), r=0.4)
            self.adv(0.9, FadeIn(s7[i], shift=UP * 0.2), cnt.animate.set_value(8 - (1 if i == 6 else 0)) if i == 6 else Wait(0))
        self.pulse(num.get_center(), LIME, r=0.9)
        self.adv(0.6)
        self.later(f2, s7, num, A, B, dot, eq, Cm)

        # 3 ---- cây đệ quy
        t8, l8 = self.tree(8, 2, np.array([-1.9, 5.0, 0]), 3.4, SOFT)
        t7, l7 = self.tree(7, 2, np.array([1.9, 5.0, 0]), 3.4, LIME)
        lab = VGroup(txt("8 nhánh", 20, SOFT).move_to([-1.9, 5.3, 0]), txt("7 nhánh", 20, LIME).move_to([1.9, 5.3, 0]))
        tab = VGroup(mono("n = 1024 (10 tầng):", 22, INK), mono("8¹⁰ ≈ 1,07 tỷ  vs  7¹⁰ ≈ 282 triệu", 22, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 1.0, 0])
        self.beat("tree", "Bớt 1 nhánh ở mỗi tầng: cây nhỏ đi rất nhiều",
                  "Vì sao bớt một phép nhân lại quan trọng? Chia ma trận lớn thành bốn khối rồi đệ quy. Mỗi tầng, cách thường tách ra tám nhánh, Strassen tách bảy. Sau mười tầng, với n bằng 1024, tám mũ mười là hơn một tỷ, bảy mũ mười chỉ gần ba trăm triệu.",
                  FadeIn(lab), title="Cây đệ quy")
        self.adv(2.5, Create(t8, lag_ratio=0.02))
        self.adv(2.5, Create(t7, lag_ratio=0.02))
        for p in l7[::6]:
            self.pulse(p, LIME, r=0.25)
        self.adv(0.8)
        self.adv(0.7, FadeIn(tab))
        self.later(t8, t7, lab, tab)

        # 4 ---- số mũ
        ax = Axes(x_range=[0, 12, 2], y_range=[0, 36, 6], x_length=6.2, y_length=3.8, tips=False,
                  axis_config={"color": DIM, "stroke_width": 2}).move_to([0.2, 3.0, 0])
        xl = txt("log₂ n", 18, SOFT).next_to(ax.x_axis, DOWN, buff=0.12)
        yl = txt("log₂(số phép nhân)", 18, SOFT).next_to(ax.y_axis, UP, buff=0.08)
        l3 = ax.plot(lambda x: 3 * x, x_range=[0, 12], color=SOFT, stroke_width=3)
        l27 = ax.plot(lambda x: log(7, 2) * x, x_range=[0, 12], color=LIME, stroke_width=3)
        f4 = VGroup(mono("T(n) = 8T(n/2) + O(n²) → Θ(n³)", 20, SOFT),
                    mono("T(n) = 7T(n/2) + O(n²) → Θ(n^2,807)", 20, LIME)).arrange(DOWN, buff=0.16).move_to([0, 0.1, 0])
        self.beat("exponent", "Số mũ: log₂8 = 3 thành log₂7 ≈ 2,807",
                  "Trên thang log, số phép nhân là một đường thẳng, độ dốc chính là số mũ. Tám nhánh cho độ dốc 3, tức n mũ ba. Bảy nhánh cho độ dốc log hai của bảy, khoảng 2,807. Bớt một phép nhân nhỏ đã đổi cả bậc tiệm cận.",
                  FadeIn(ax), FadeIn(xl), FadeIn(yl), title="Đổi cả số mũ")
        self.pen([ax.c2p(x, 3 * x) for x in np.linspace(0, 12, 20)], 2.5, SOFT, lit=False)
        self.adv(2.5, Create(l3, rate_func=linear))
        self.pen([ax.c2p(x, log(7, 2) * x) for x in np.linspace(0, 12, 20)], 2.5, LIME, lit=False)
        self.adv(2.5, Create(l27, rate_func=linear))
        self.adv(0.8, FadeIn(f4))
        self.later(ax, xl, yl, l3, l27, f4)

        # 5 ---- AlphaTensor
        cubes = VGroup()
        for x in range(4):
            for y in range(4):
                for z in range(4):
                    p = np.array([-1.0 + 0.5 * x - 0.28 * z, 2.6 + 0.5 * y - 0.18 * z + 0.0, 0]) + np.array([0, 0.9, 0])
                    cubes.add(Square(0.42, stroke_color=CYAN, stroke_width=1.2, fill_color=spectral((x + y + z) / 9), fill_opacity=0.55).move_to(p))
        mv = ValueTracker(0)
        num5 = always_redraw(lambda: mono(f"nước đi: {int(round(mv.get_value()))}", 24, GOLD).move_to([0, 1.0, 0]))
        n5 = VGroup(mono("4×4 trong GF(2): 49 → 47 phép nhân", 20, LIME), mono("số mũ: log₄49 ≈ 2,807 → log₄47 ≈ 2,777", 20, INK)).arrange(DOWN, buff=0.15).move_to([0, -0.1, 0])
        self.beat("alphatensor", "AlphaTensor 2022: biến nhân ma trận thành trò chơi",
                  "Năm 2022, AlphaTensor của DeepMind biến việc này thành trò chơi. Mỗi nước đi gỡ bớt một mảnh của khối tensor, mỗi mảnh là một phép nhân. Với ma trận bốn nhân bốn trong số học mod 2, nó dọn sạch khối trong 47 nước, phá kỷ lục 49.",
                  FadeIn(cubes, lag_ratio=0.01), title="AlphaTensor")
        self.add(num5)
        rng = np.random.default_rng(7)
        order = rng.permutation(64)
        chunks = np.array_split(order, 47)
        for i in range(47):
            self.adv(0.17, *[cubes[j].animate.set_opacity(0.05) for j in chunks[i]], mv.animate.set_value(i + 1))
        self.pulse(num5.get_center(), GOLD, r=0.9)
        self.adv(0.6, FadeIn(n5))
        self.later(cubes, num5, n5)

        # 6 ---- AlphaDev sort3
        ys = [4.4, 3.5, 2.6]
        wires = VGroup(*[Line([-3.2, y, 0], [3.2, y, 0], color=DIM, stroke_width=2) for y in ys])
        comps = [(0, 1, -1.8), (1, 2, 0.0), (0, 1, 1.8)]
        cg = VGroup(*[VGroup(Line([x, ys[a], 0], [x, ys[b], 0], color=GOLD, stroke_width=3),
                             Dot([x, ys[a], 0], radius=0.08, color=GOLD), Dot([x, ys[b], 0], radius=0.08, color=GOLD)) for a, b, x in comps])
        vals = [7, 2, 5]
        vm = [node(v, [-3.0, ys[i], 0], CYAN, r=0.26, size=20) for i, v in enumerate(vals)]
        n6 = VGroup(txt("AlphaDev 2023: tìm chuỗi lệnh hợp ngữ ngắn hơn cho sort3, sort4, sort5", 18, INK),
                    txt("đã đưa vào thư viện chuẩn LLVM libc++", 18, LIME)).arrange(DOWN, buff=0.15).move_to([0, 1.1, 0])
        self.beat("sort3", "AlphaDev 2023: sắp xếp 3 số bằng ít lệnh hơn",
                  "Năm 2023, AlphaDev chơi trò tương tự với các lệnh hợp ngữ. Mục tiêu: sắp xếp ba số bằng ít lệnh nhất. Ba số chạy qua ba bộ so sánh, chỗ nào sai thứ tự thì đổi chỗ. AlphaDev tìm được chuỗi lệnh ngắn hơn của con người, và nó đã vào thư viện chuẩn của C++.",
                  FadeIn(wires), FadeIn(cg), *[FadeIn(m) for m in vm], title="AlphaDev")
        cur = list(vals)
        pos = {i: i for i in range(3)}
        for a, b, x in comps:
            self.adv(1.0, *[m.animate.move_to([x - 0.5, m.get_y(), 0]) for m in vm])
            self.pulse([x, (ys[a] + ys[b]) / 2, 0], GOLD, r=0.5)
            ia = [i for i in range(3) if pos[i] == a][0]
            ib = [i for i in range(3) if pos[i] == b][0]
            if cur[ia] > cur[ib]:
                pos[ia], pos[ib] = b, a
                self.adv(0.8, vm[ia].animate.move_to([x + 0.5, ys[b], 0]), vm[ib].animate.move_to([x + 0.5, ys[a], 0]))
            else:
                self.adv(0.8, vm[ia].animate.shift(RIGHT), vm[ib].animate.shift(RIGHT))
        self.adv(1.0, *[m.animate.move_to([3.0, m.get_y(), 0]) for m in vm])
        self.adv(0.6, FadeIn(n6))
        self.later(wires, cg, n6, *vm)

        # 7 ---- vì sao vẫn quan trọng
        tl, leaves = self.tree(2, 4, np.array([0, 5.3, 0]), 6.0, SOFT)
        lf = VGroup(*[cell("s3", p + DOWN * 0.3, w=0.36, h=0.36, color=LIME, size=12) for p in leaves])
        n7 = VGroup(txt("sort3 vẫn là Θ(1): Big-O không đổi", 22, INK),
                    txt("nhưng nó chạy ở mọi lá, hàng nghìn tỷ lần mỗi ngày", 22, GOLD)).arrange(DOWN, buff=0.2).move_to([0, -0.9, 0])
        self.beat("leaves", "Big-O không đổi, nhưng hằng số ở lá được gọi hàng nghìn tỷ lần",
                  "Sắp xếp ba số vẫn là Theta của 1, Big O không hề thay đổi. Nhưng khi quicksort chia nhỏ một mảng lớn, các đoạn ngắn ở tầng lá được sắp bằng những hàm nhỏ như vậy. Hàm này được gọi hàng nghìn tỷ lần mỗi ngày, nên bớt một lệnh cũng đáng tiền.",
                  title="Hằng số cũng quan trọng")
        self.adv(3.0, Create(tl, lag_ratio=0.03))
        self.adv(1.2, FadeIn(lf, lag_ratio=0.05))
        for k in range(0, 16, 3):
            self.pulse(lf[k].get_center(), LIME, r=0.3)
            self.adv(0.3)
        self.adv(0.7, FadeIn(n7))
        self.later(tl, lf, n7)

        # 8 ---- kiểm chứng
        perms = list(permutations([1, 2, 3]))
        rows = VGroup(*[mono(f"{list(p)}  →  [1, 2, 3]", 22, INK).move_to([-0.3, 4.6 - 0.62 * k, 0]) for k, p in enumerate(perms)])
        ticks = VGroup(*[txt("✓", 26, LIME).move_to([2.6, 4.6 - 0.62 * k, 0]) for k in range(6)])
        n8 = txt("thuật toán do AI tìm ra phải được kiểm chứng 100%", 22, GOLD).move_to([0, 0.2, 0])
        self.beat("verify", "Kiểm chứng: thử hết 3! = 6 thứ tự đầu vào",
                  "Thuật toán do AI tìm ra có thể trông rất lạ, nên phải kiểm chứng tuyệt đối trước khi dùng. Với sort3, chỉ cần thử hết ba giai thừa, tức sáu thứ tự đầu vào. Cả sáu đều ra 1, 2, 3. Với nhân ma trận, kiểm bằng đại số tensor.",
                  title="Kiểm chứng tuyệt đối")
        for k in range(6):
            self.adv(0.5, FadeIn(rows[k]))
            self.pen([rows[k].get_right() + RIGHT * 0.1, ticks[k].get_left()], 0.5, LIME, lit=False)
            self.adv(0.6, FadeIn(ticks[k], scale=0.5))
        self.adv(0.6, FadeIn(n8))
        self.orbit_box(n8, GOLD, period=5.0)
        self.later(rows, ticks, n8)

        # 9 ---- 4 bước
        steps = ["1. mã hoá bài toán thành trò chơi rời rạc", "2. học tăng cường + tìm kiếm cây (MCTS)",
                 "3. kiểm chứng đúng 100%", "4. hiểu đúng: hằng số hay số mũ?"]
        sb = VGroup(*[VGroup(RoundedRectangle(width=7.2, height=0.7, corner_radius=0.15, color=spectral_n(k, 4), stroke_width=2),
                             txt(s, 21, INK)) for k, s in enumerate(steps)]).arrange(DOWN, buff=0.35).move_to([0, 3.0, 0])
        self.beat("recipe", "Công thức: AI tìm, toán học kiểm",
                  "Gom lại thành bốn bước. Một, mã hoá bài toán thành trò chơi có nước đi rời rạc. Hai, dùng học tăng cường và tìm kiếm cây để tìm chuỗi nước ngắn. Ba, kiểm chứng đúng tuyệt đối. Bốn, hiểu rõ mình cải thiện hằng số hay số mũ.",
                  title="AI + thuật toán cổ điển")
        for k in range(4):
            self.adv(0.7, FadeIn(sb[k], shift=UP * 0.2))
            self.pen(rect_points(sb[k][0], 0.0), 1.6, spectral_n(k, 4), lit=False, trail=0.5)
            self.adv(1.6)
        self.later(sb)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("8 → 7 phép nhân: Θ(n³) → Θ(n^2,807)", 22, LIME),
                   txt("AlphaTensor: 4×4 mod 2 bằng 47 phép nhân", 22, CYAN),
                   txt("AlphaDev: Big-O giữ nguyên, hằng số nhỏ đi", 22, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Laderman (1976): nhân 3×3 bằng 23 phép nhân.", 21, INK),
                    txt("Đệ quy theo khối 3×3: số mũ bằng bao nhiêu?", 21, INK), txt("Có thắng Strassen không?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: bớt một phép nhân trong khối nhỏ có thể đổi cả số mũ, còn bớt một lệnh trong hàm nhỏ thì đổi hằng số. Đố bạn: năm 1976, Laderman nhân ma trận ba nhân ba bằng 23 phép nhân. Đệ quy theo khối ba nhân ba thì số mũ là bao nhiêu, và có thắng Strassen không?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
