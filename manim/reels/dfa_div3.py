"""Reel 9:16 - Thiết kế DFA bằng bất biến: số nhị phân chia hết cho 3, bảng chuyển (2r+b) mod 3, chứng minh bằng quy nạp (18-02)."""
from glow_reel import *  # noqa: F401,F403

XS = {0: -3.0, 1: 0.0, 2: 3.0}
Y = 3.6
TRANS = {(0, 0): 0, (0, 1): 1, (1, 0): 2, (1, 1): 0, (2, 0): 1, (2, 1): 2}


class DfaDiv3(GlowReel):
    REEL_TITLE = "Thiết kế DFA bằng bất biến"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel DFA nhận số nhị phân chia hết cho 3 và chứng minh quy nạp (18-02)."

    def build(self):
        self.nd = {r: node(f"q{r}", [XS[r], Y, 0], [CYAN, PEACH, LIME][r], r=0.4, size=24) for r in range(3)}
        self.ar, self.lb = {}, {}

        def arc(a, b, ang, up):
            return CurvedArrow(a, b, angle=ang, stroke_width=2.6, color=DIM, tip_length=0.2)

        up, dn = 0.32, -0.32
        spec = {(0, 1): ((XS[0] + 0.3, Y + up), (XS[1] - 0.3, Y + up), -0.9, [-1.5, 4.5]),
                (1, 1): ((XS[1] - 0.3, Y + dn), (XS[0] + 0.3, Y + dn), -0.9, [-1.5, 2.7]),
                (1, 0): ((XS[1] + 0.3, Y + up), (XS[2] - 0.3, Y + up), -0.9, [1.5, 4.5]),
                (2, 0): ((XS[2] - 0.3, Y + dn), (XS[1] + 0.3, Y + dn), -0.9, [1.5, 2.7]),
                (0, 0): ((XS[0] - 0.25, Y + 0.38), (XS[0] + 0.25, Y + 0.38), -4.7, [XS[0], 4.95]),
                (2, 1): ((XS[2] - 0.25, Y + 0.38), (XS[2] + 0.25, Y + 0.38), -4.7, [XS[2], 4.95])}
        for k, (a, b, ang, lp) in spec.items():
            self.ar[k] = arc([a[0], a[1], 0], [b[0], b[1], 0], ang, True)
            self.lb[k] = mono(str(k[1]), 22, GOLD).move_to([lp[0], lp[1], 0])
        self.start = Arrow([-4.2, Y, 0], [XS[0] - 0.42, Y, 0], buff=0, stroke_width=2.6, color=SOFT, tip_length=0.2)
        self.acc = Circle(radius=0.5, stroke_color=CYAN, stroke_width=2.4).move_to([XS[0], Y, 0])

    def edge_pts(self, k, n=12):
        a = self.ar[k]
        return [a.point_from_proportion(t) for t in np.linspace(0, 1, n)]

    def run(self, word, col):
        bits = VGroup(*[cell(b, [-0.9 * (len(word) - 1) / 2 + 0.9 * i - 0.0, 1.9, 0], w=0.7, h=0.7, color=SOFT, size=26)
                        for i, b in enumerate(word)])
        self.adv(0.6, FadeIn(bits))
        r = 0
        path = ["q0"]
        stat = mono("q0", 24, INK).move_to([0, 0.9, 0])
        self.adv(0.4, FadeIn(stat))
        for i, ch in enumerate(word):
            b = int(ch)
            self.adv(0.4, bits[i][0].animate.set_stroke(GOLD, 3.4))
            self.pen(self.edge_pts((r, b)), 1.0, col, lit=False, pulse_end=True, pulse_r=0.5)
            r2 = TRANS[(r, b)]
            path.append(f"q{r2}")
            self.adv(1.1, Transform(stat, mono(" → ".join(path), 24, INK).move_to([0, 0.9, 0])))
            r = r2
        return bits, stat, r

    def construct(self):
        self.setup_reel()
        self.build()
        graph = VGroup(*self.nd.values(), *self.ar.values(), *self.lb.values(), self.start, self.acc)

        # 1 ---- hook
        ex = VGroup(mono("110 = 6    ✓ chia hết cho 3", 21, LIME), mono("101 = 5    ✗ dư 2", 21, WARN),
                    mono("1001 = 9   ✓ chia hết cho 3", 21, LIME)).arrange(DOWN, buff=0.28).move_to([0, 3.9, 0])
        q = txt("Máy chỉ có 3 ô nhớ, đọc từng bit. Nhớ gì?", 24, GOLD).move_to([0, 1.2, 0])
        self.beat("hook", "Số nhị phân nào chia hết cho 3?",
                  "Bài toán: đọc một số nhị phân từng bit từ trái sang phải và quyết định số đó có chia hết cho ba không. Một trăm mười là sáu, được. Một không một là năm, dư hai, không được. Máy không thể nhớ cả chuỗi dài. Vậy tối thiểu phải nhớ điều gì?",
                  *[FadeIn(x, shift=UP * 0.2) for x in ex])
        for k, c in enumerate([LIME, WARN, LIME]):
            self.pulse(ex[k].get_left(), c, r=0.5, at=0.4 * k)
        self.adv(2.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(ex, q)

        # 2 ---- trạng thái = tóm tắt
        meaning = VGroup(mono("q0 : dư 0", 22, CYAN), mono("q1 : dư 1", 22, PEACH), mono("q2 : dư 2", 22, LIME)
                         ).arrange(DOWN, buff=0.3).move_to([0, 0.9, 0])
        self.beat("states", "Trạng thái = tóm tắt tối thiểu của quá khứ",
                  "Điều cần nhớ chỉ là số dư khi chia ba của phần đã đọc. Có ba khả năng: dư không, dư một, dư hai. Mỗi khả năng là một trạng thái. Đây là cách nghĩ khi thiết kế DFA: trạng thái là bản tóm tắt nhỏ nhất của quá khứ đủ để quyết định tương lai.",
                  title="Chọn bất biến")
        for r in range(3):
            self.adv(1.0, FadeIn(self.nd[r]), FadeIn(meaning[r]))
            self.pulse([XS[r], Y, 0], [CYAN, PEACH, LIME][r], r=0.7)
        self.adv(1.0, FadeIn(self.start), FadeIn(self.acc))
        self.adv(2.0)
        self.later(meaning)

        # 3 ---- quy tắc chuyển
        f = VGroup(mono("đã đọc w, giá trị N, dư r", 21, INK), mono("đọc thêm bit b  →  2N + b", 24, GOLD),
                   mono("δ(q_r, b) = q_((2r + b) mod 3)", 23, LIME)).arrange(DOWN, buff=0.4).move_to([0, 0.6, 0])
        self.beat("rule", "Thêm một bit: N thành 2N + b",
                  "Khi đọc thêm một bit b vào bên phải, giá trị số thành hai lần giá trị cũ cộng b. Vậy nếu số dư cũ là r thì số dư mới là hai r cộng b, lấy dư cho ba. Bảng chuyển trạng thái suy ra từ phép tính này, không cần đoán.",
                  title="Suy ra hàm chuyển")
        for k in range(3):
            self.adv(1.2, FadeIn(f[k], shift=UP * 0.2))
        self.pen(rect_points(f[2], 0.2), 3.0, LIME, trail=0.6)
        self.adv(3.5)
        self.later(f)

        # 4 ---- điền 6 mũi tên
        calc = {(0, 0): "2·0+0=0", (0, 1): "2·0+1=1", (1, 0): "2·1+0=2", (1, 1): "2·1+1=3≡0", (2, 0): "2·2+0=4≡1", (2, 1): "2·2+1=5≡2"}
        tl = mono("", 20, INK).move_to([0, 1.2, 0])
        self.beat("fill", "Điền đủ sáu mũi tên",
                  "Giờ điền đủ sáu mũi tên. Từ dư không: đọc không vẫn dư không, đọc một sang dư một. Từ dư một: đọc không thành hai, đọc một thành ba, tức dư không. Từ dư hai: đọc không thành bốn, dư một; đọc một thành năm, dư hai.",
                  *[FadeIn(self.nd[r]) for r in range(3)], FadeIn(self.start), title="Bảng chuyển")
        self.add(tl)
        for k in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]:
            cur = mono(f"δ(q{k[0]}, {k[1]}):  {calc[k]}  →  q{TRANS[k]}", 21, INK).move_to([0, 1.2, 0])
            self.pen(self.edge_pts(k), 0.8, GOLD, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.0, Create(self.ar[k]), FadeIn(self.lb[k]), Transform(tl, cur))
            self.adv(1.0)
        self.adv(0.6, FadeIn(self.acc))
        self.later(tl)

        # 5 ---- trạng thái chấp nhận
        n5 = VGroup(txt("trạng thái đầu: q0 (chưa đọc gì, giá trị 0)", 20, CYAN),
                    txt("trạng thái chấp nhận: F = {q0} (dư 0)", 20, LIME),
                    txt("chuỗi rỗng ε cũng được nhận, vì 0 chia hết cho 3", 20, SOFT)).arrange(DOWN, buff=0.3).move_to([0, 1.1, 0])
        self.beat("accept", "Trạng thái đầu và trạng thái chấp nhận",
                  "Máy đã đầy đủ. Trạng thái đầu là dư không, vì chưa đọc gì thì giá trị là không. Trạng thái chấp nhận cũng là dư không, nên vòng tròn đôi nằm ở q không. Kiểm tra biên: chuỗi rỗng được nhận, vì không chia hết cho ba.",
                  title="Đầu và cuối")
        self.pen(ring_points([XS[0], Y, 0], 0.62, 0.62), 2.0, CYAN, closed=True, trail=0.6)
        for k in range(3):
            self.adv(1.2, FadeIn(n5[k]))
        self.adv(1.5)
        self.later(n5)

        # 6 ---- chạy 110
        self.beat("run110", "Chạy thử 110 (số 6)",
                  "Chạy thử với một trăm mười. Bắt đầu ở q không. Đọc một, sang q một. Đọc một nữa, quay về q không. Đọc không, vẫn ở q không. Dừng ở trạng thái chấp nhận, đúng vì sáu chia hết cho ba.",
                  title="Chạy 110")
        bits, stat, r = self.run("110", LIME)
        ok = txt("q0 ∈ F  →  nhận  (6 = 3·2)", 22, LIME).move_to([0, 0.1, 0])
        self.pulse([XS[r], Y, 0], LIME, r=0.9)
        self.adv(1.0, FadeIn(ok))
        self.later(bits, stat, ok)

        # 7 ---- chạy 101
        self.beat("run101", "Chạy thử 101 (số 5)",
                  "Thử một không một. Đọc một, sang q một. Đọc không, sang q hai. Đọc một, ở lại q hai. Kết thúc ở q hai, không phải trạng thái chấp nhận, nên bị loại. Đúng như năm chia ba dư hai.",
                  title="Chạy 101")
        bits, stat, r = self.run("101", WARN)
        no = txt("q2 ∉ F  →  loại  (5 = 3·1 + 2)", 22, WARN).move_to([0, 0.1, 0])
        self.pulse([XS[r], Y, 0], WARN, r=0.9)
        self.adv(1.0, FadeIn(no))
        self.later(bits, stat, no, graph)

        # 8 ---- bẫy + tích
        p = VGroup(txt("trạng thái bẫy: khi đã vi phạm vĩnh viễn, tự lặp mãi", 20, WARN),
                   txt("ở đây không cần: mọi (q, bit) đều có mũi tên", 20, SOFT),
                   txt("hai điều kiện cùng lúc → ô-tô-mát tích Q1 × Q2", 20, GOLD),
                   txt("ví dụ: chia hết cho 3 VÀ số bit 1 chẵn → 6 trạng thái", 20, LIME)).arrange(DOWN, buff=0.34).move_to([0, 1.3, 0])
        self.beat("patterns", "Bốn mẫu thiết kế DFA",
                  "Ngoài đếm theo modulo, còn ba mẫu quen thuộc. Khớp chuỗi con thì trạng thái là số ký tự đã khớp. Trạng thái bẫy giữ lại các chuỗi đã sai vĩnh viễn, ở máy này không cần vì mọi mũi tên đều đủ. Hai điều kiện cùng lúc thì ghép thành ô-tô-mát tích, số trạng thái nhân lên.",
                  title="Các mẫu thiết kế")
        for k in range(4):
            self.adv(1.4, FadeIn(p[k], shift=UP * 0.2))
        self.orbit_box(p[2], GOLD, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(p)

        # 9 ---- chứng minh quy nạp
        pr = VGroup(mono("P(w): δ̂(q0, w) = q_(val(w) mod 3)", 20, GOLD),
                    txt("cơ sở: |w| = 0, val = 0, δ̂(q0, ε) = q0 ✓", 20, INK),
                    txt("bước: giả sử đúng với w, xét wb", 20, INK),
                    mono("val(wb) = 2·val(w) + b", 21, CYAN),
                    txt("chính là bảng chuyển δ  ⇒  P(wb) ✓", 20, LIME)).arrange(DOWN, buff=0.34).move_to([0, 3.4, 0])
        self.beat("proof", "Chứng minh đúng bằng quy nạp theo độ dài",
                  "Còn chứng minh máy đúng. Phát biểu bất biến: đọc xong w thì máy đang ở trạng thái ứng với số dư của giá trị w. Cơ sở: chuỗi rỗng ở q không. Bước quy nạp: giá trị của w nối b bằng hai lần giá trị w cộng b, và bảng chuyển được xây đúng từ công thức này, nên bất biến vẫn đúng.",
                  title="Chứng minh tính đúng")
        for k in range(5):
            self.adv(1.5, FadeIn(pr[k], shift=UP * 0.15))
        self.pen(rect_points(pr[4], 0.2), 2.5, LIME, trail=0.6)
        self.adv(2.5)
        self.later(pr)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("trạng thái = bản tóm tắt tối thiểu của quá khứ", 21, CYAN),
                   txt("hàm chuyển suy ra từ bất biến, rồi chứng minh bằng quy nạp", 21, LIME),
                   txt("kiểm tra biên: ε, độ dài 1, trạng thái bẫy", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Làm tương tự cho số nhị phân chia hết cho 5.", 21, INK),
                    txt("Hàm chuyển δ(q3, 1) = ?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: chọn trạng thái là bản tóm tắt tối thiểu của quá khứ, suy ra hàm chuyển từ bất biến, rồi chứng minh bằng quy nạp. Đố bạn: làm tương tự cho số nhị phân chia hết cho năm. Từ trạng thái q ba, đọc bit một thì sang trạng thái nào?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
