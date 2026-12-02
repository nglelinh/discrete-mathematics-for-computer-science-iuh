"""Reel 9:16 - Quyết định được, RE và bài toán dừng: đường chéo hoá Cantor trên bảng máy × đầu vào, máy nghịch lý D (18-13)."""
from glow_reel import *  # noqa: F401,F403


def box(label, pos, col=SOFT, w=2.2, h=0.7, size=20, font=BODY_FONT):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=col, stroke_width=2.4, fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, Text(label, font=font, font_size=size, color=INK).move_to(pos))


def arrow(a, b, col=DIM, tip=0.2, w=2.6):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


M = [["A", "R", "A", "∞", "R"], ["R", "R", "A", "A", "∞"], ["∞", "A", "A", "R", "R"], ["A", "∞", "R", "R", "A"], ["R", "A", "∞", "A", "A"]]
VC = {"A": LIME, "R": WARN, "∞": GOLD}
X0, DX = -1.4, 0.95
Y0, DY = 4.1, 0.72


def pos(i, j):
    return np.array([X0 + DX * j, Y0 - DY * i, 0])


class HaltingDiag(GlowReel):
    REEL_TITLE = "Bài toán dừng"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel quyết định được, RE và bài toán dừng bằng đường chéo hoá (18-13)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: bộ soi mã hoàn hảo
        hb = box("H: bộ soi mã", [0, 3.6, 0], CYAN, w=3.0, h=1.0, size=24)
        inp = arrow([-3.6, 3.6, 0], [-1.55, 3.6, 0], SOFT)
        li = txt("chương trình P, đầu vào w", 17, SOFT).move_to([-2.6, 4.15, 0])
        o1, o2 = arrow([1.55, 3.8, 0], [3.4, 4.4, 0], LIME), arrow([1.55, 3.4, 0], [3.4, 2.8, 0], WARN)
        t1, t2 = txt("dừng", 18, LIME).move_to([3.3, 4.8, 0]), txt("lặp mãi", 18, WARN).move_to([3.2, 2.4, 0])
        q = VGroup(txt("Có tồn tại H luôn trả lời đúng, mọi P, mọi w?", 21, INK), txt("Turing 1936: KHÔNG, và chứng minh được.", 22, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 0.9, 0])
        self.beat("hook", "Bộ soi mã hoàn hảo có tồn tại không?",
                  "Mọi lập trình viên đều mơ một công cụ hoàn hảo: nạp vào chương trình P và đầu vào w, nó báo ngay P có chạy mãi không. Năm 1936 Turing chứng minh giấc mơ đó là bất khả thi, không phải vì máy còn chậm, mà vì chính logic tự quy chiếu. Hôm nay ta xem tận mắt phép chứng minh.",
                  FadeIn(hb))
        self.adv(1.0, FadeIn(inp), FadeIn(li), Create(o1), Create(o2), FadeIn(t1), FadeIn(t2))
        self.pen([[-3.5, 3.6, 0], [-1.5, 3.6, 0]], 1.4, CYAN, lit=True, pulse_end=True, pulse_r=0.7)
        self.pen([[1.5, 3.8, 0], [3.3, 4.4, 0]], 1.0, LIME, lit=False, delay=1.6)
        self.adv(3.0)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(3.0)
        self.later(hb, inp, li, o1, o2, t1, t2, q)

        # 2 ---- quyết định được vs RE
        lab = [("quyết định được: luôn dừng", CYAN, 4.4), ("RE, w ∈ L: dừng và chấp nhận", LIME, 3.0), ("RE, w ∉ L: có thể chạy mãi", WARN, 1.6)]
        trk = VGroup()
        for t, c, y in lab:
            trk.add(txt(t, 18, c).move_to([0, y + 0.45, 0]), Line([-3.4, y, 0], [3.4, y, 0], color=DIM, stroke_width=3))
        v1, v2 = txt("✓ hoặc ✗", 22, CYAN).move_to([2.2, 3.85, 0]), txt("✓", 26, LIME).move_to([0.0, 2.45, 0])
        inf = txt("∞", 34, WARN).move_to([3.1, 1.0, 0])
        n2 = txt("decidable ⊊ RE ⊊ mọi ngôn ngữ", 21, GOLD).move_to([0, 0.0, 0])
        self.beat("classes", "Quyết định được: luôn dừng. RE: có thể treo",
                  "Hai lớp cần phân biệt. Ngôn ngữ quyết định được nếu có máy Turing luôn dừng và trả lời đúng sai. Ngôn ngữ đệ quy liệt kê, gọi tắt RE, chỉ cần dừng và chấp nhận khi chuỗi thuộc ngôn ngữ; nếu không thuộc thì máy có quyền chạy mãi. Mọi ngôn ngữ quyết định được đều RE, nhưng chiều ngược lại không đúng.",
                  FadeIn(trk, lag_ratio=0.1), title="Decidable và RE")
        self.pen([[-3.4, 4.4, 0], [2.2, 4.4, 0]], 2.4, CYAN, lit=True, pulse_end=True, pulse_r=0.5)
        self.adv(2.6, FadeIn(v1))
        self.pen([[-3.4, 3.0, 0], [0.0, 3.0, 0]], 2.4, LIME, lit=True, pulse_end=True, pulse_r=0.5)
        self.adv(2.6, FadeIn(v2))
        self.pen([[-3.4, 1.6, 0], [3.4, 1.6, 0]], 4.0, WARN, lit=True, pulse_end=False, linger=3.0)
        self.adv(4.2, FadeIn(inf))
        self.pulse([3.1, 1.0, 0], WARN, r=0.9)
        self.adv(1.0, FadeIn(n2))
        self.orbit_box(n2, GOLD, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(trk, v1, v2, inf, n2)

        # 3 ---- định lý bù: chạy song song
        ya, yb = 4.2, 2.8
        ta = VGroup(txt("máy nhận L", 19, CYAN).move_to([-2.7, ya + 0.45, 0]), Line([-3.4, ya, 0], [3.4, ya, 0], color=DIM, stroke_width=3))
        tb = VGroup(txt("máy nhận phần bù L̄", 19, PEACH).move_to([-2.2, yb + 0.45, 0]), Line([-3.4, yb, 0], [3.4, yb, 0], color=DIM, stroke_width=3))
        stp = txt("dừng!", 24, LIME).move_to([0.6, yb - 0.55, 0])
        n3 = VGroup(txt("chạy luân phiên từng bước: chắc chắn một máy dừng", 19, INK), txt("L và L̄ cùng RE ⇒ L quyết định được", 21, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.6, 0])
        self.beat("comp", "L và phần bù cùng RE ⇒ quyết định được",
                  "Một định lý đẹp: nếu cả ngôn ngữ L và phần bù của nó đều là RE thì L quyết định được. Lý do: chạy hai máy nhận dạng luân phiên từng bước. Chuỗi w hoặc thuộc L, hoặc thuộc phần bù, nên chắc chắn một trong hai máy sẽ dừng. Ai dừng trước thì ta có câu trả lời. Hãy nhớ định lý này, lát nữa ta sẽ dùng.",
                  FadeIn(ta), FadeIn(tb), title="Chạy song song hai máy")
        self.pen([[-3.4, ya, 0], [3.4, ya, 0]], 5.5, CYAN, lit=True, linger=1.0)
        self.pen([[-3.4, yb, 0], [0.6, yb, 0]], 3.4, PEACH, lit=True, pulse_end=True, pulse_r=0.7)
        self.adv(3.6, FadeIn(stp))
        self.pulse([0.6, ya, 0], LIME, r=0.8)
        self.adv(2.0, FadeIn(n3[0]))
        self.adv(1.5, FadeIn(n3[1]))
        self.orbit_box(n3[1], GOLD, pad=0.2, period=5.0)
        self.adv(3.0)
        self.later(ta, tb, stp, n3)

        # 4 ---- bảng máy x đầu vào
        cellm = {}
        for i in range(5):
            for j in range(5):
                cellm[(i, j)] = cell(M[i][j], pos(i, j), w=0.8, h=0.62, color=SOFT, size=22, label_color=VC[M[i][j]], font=BODY_FONT)
        rl = VGroup(*[mono(f"M{i + 1}", 18, GOLD).move_to([X0 - 1.05, Y0 - DY * i, 0]) for i in range(5)])
        cl = VGroup(*[mono(f"⟨M{j + 1}⟩", 15, GOLD).move_to([X0 + DX * j, Y0 + 0.62, 0]) for j in range(5)])
        n4 = VGroup(txt("A = chấp nhận, R = từ chối, ∞ = chạy mãi", 19, INK), txt("hàng i, cột j: máy Mi chạy trên mã của Mj", 18, SOFT)).arrange(DOWN, buff=0.2).move_to([0, 0.0, 0])
        self.beat("table", "Bảng: mỗi máy chạy trên mã của mọi máy",
                  "Giả sử bộ soi H tồn tại. Lập một bảng vô hạn: mỗi hàng là một máy Turing, mỗi cột là mã của một máy, và ô giao là kết quả máy hàng chạy trên mã của máy cột: chấp nhận, từ chối, hoặc chạy mãi. Nhờ H, mọi ô trong bảng đều tra ra được. Ở đây ta chỉ vẽ góc năm nhân năm.",
                  FadeIn(rl), FadeIn(cl), title="Bảng máy và đầu vào")
        for i in range(5):
            self.adv(1.4, *[FadeIn(cellm[(i, j)]) for j in range(5)])
        self.adv(1.0, FadeIn(n4[0]))
        self.adv(1.5, FadeIn(n4[1]))
        self.adv(3.0)
        self.later(n4)

        # 5 ---- đường chéo
        diag = [pos(i, i) for i in range(5)]
        n5 = VGroup(txt("đường chéo: Mi chạy trên chính mã của mình", 20, INK), mono("A  R  A  R  A", 22, CYAN)).arrange(DOWN, buff=0.25).move_to([0, 0.0, 0])
        self.beat("diag", "Đường chéo: mỗi máy chạy trên chính mã của nó",
                  "Chú ý đường chéo của bảng: ô hàng i cột i cho biết máy i làm gì khi nhận chính mã của nó. Đây là phép tự quy chiếu. Đọc dọc đường chéo ta được dãy chấp nhận, từ chối, chấp nhận, từ chối, chấp nhận. Cantor đã dùng đúng ý tưởng này để chứng minh có nhiều số thực hơn số tự nhiên.",
                  FadeIn(n5[0]), title="Đường chéo hoá")
        self.pen([diag[0] + [-0.5, 0.4, 0]] + diag + [diag[4] + [0.5, -0.4, 0]], 5.0, CYAN, lit=True, pulse_end=True, pulse_r=0.7, trail=0.7)
        for i in range(5):
            self.adv(1.0, cellm[(i, i)][0].animate.set_fill(CYAN, 0.4).set_stroke(CYAN))
        self.adv(1.0, FadeIn(n5[1]))
        self.adv(3.0)
        self.later(n5)

        # 6 ---- máy D làm ngược
        flip = {"A": "R", "R": "A"}
        drow = [cell(flip[M[i][i]], pos(5, i) + [0, -0.15, 0], w=0.8, h=0.62, color=PEACH, size=22, label_color=VC[flip[M[i][i]]], font=BODY_FONT) for i in range(5)]
        dl = mono("D", 18, PEACH).move_to([X0 - 1.05, Y0 - DY * 5 - 0.15, 0])
        n6 = VGroup(txt("D: lấy đường chéo rồi làm NGƯỢC lại", 20, PEACH), txt("D khác Mi tại cột i ⇒ D khác mọi hàng của bảng", 18, INK)).arrange(DOWN, buff=0.22).move_to([0, -0.4, 0])
        self.beat("flip", "Máy D: đảo ngược đường chéo",
                  "Bây giờ dựng máy D. Với đầu vào là mã của máy M, D hỏi H xem M có chấp nhận chính mã của nó không, rồi cố tình làm ngược lại: H nói chấp nhận thì D từ chối, H nói từ chối thì D chấp nhận. Hàng của D là đường chéo bị lật. Nó khác hàng một ở cột một, khác hàng hai ở cột hai, và cứ thế, nên không trùng hàng nào.",
                  FadeIn(dl), FadeIn(n6[0]), title="Máy nghịch lý D")
        for i in range(5):
            self.pen([diag[i], pos(5, i) + [0, -0.15, 0]], 0.9, PEACH, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.5, FadeIn(drow[i]))
        self.adv(1.2, FadeIn(n6[1]))
        self.orbit_box(n6[1], PEACH, pad=0.2, period=6.0)
        self.adv(3.0)
        self.later(n6, dl, *drow, *cellm.values(), rl, cl)

        # 7 ---- mâu thuẫn
        c1 = VGroup(mono("D(⟨D⟩) = A", 22, LIME), txt("⇒ H báo A ⇒ D làm ngược: R", 19, INK), txt("mâu thuẫn!", 22, WARN)).arrange(DOWN, buff=0.2).move_to([-1.7, 3.6, 0])
        c2 = VGroup(mono("D(⟨D⟩) = R", 22, WARN), txt("⇒ H báo R ⇒ D làm ngược: A", 19, INK), txt("mâu thuẫn!", 22, WARN)).arrange(DOWN, buff=0.2).move_to([-1.7, 1.6, 0])
        loop = ArcBetweenPoints([2.2, 3.2, 0], [2.2, 2.0, 0], angle=-PI * 1.2, stroke_width=3, color=GOLD).add_tip(tip_length=0.2)
        n7 = txt("D cũng là một máy ⇒ D phải có hàng trong bảng!", 20, GOLD).move_to([0, 0.2, 0])
        self.beat("paradox", "D chạy trên chính mã của D: mâu thuẫn",
                  "Khoảnh khắc sụp đổ: D cũng là một máy, nên cũng phải có một hàng trong bảng. Cho D chạy trên mã của chính nó. Nếu D chấp nhận, thì H đã báo chấp nhận, và D làm ngược nên phải từ chối. Nếu D từ chối, thì H báo từ chối, và D lại chấp nhận. Cả hai nhánh đều mâu thuẫn.",
                  FadeIn(c1), title="Khoảnh khắc mâu thuẫn")
        self.pen(rect_points(c1, 0.2), 3.0, LIME, trail=0.6)
        self.adv(3.6, FadeIn(c2))
        self.pen(rect_points(c2, 0.2), 3.0, WARN, trail=0.6)
        self.adv(1.0, Create(loop))
        self.pen([[2.2, 3.2, 0]] + [loop.point_from_proportion(t) for t in np.linspace(0, 1, 12)], 2.5, GOLD, lit=False)
        self.adv(2.6, FadeIn(n7))
        self.orbit_box(n7, GOLD, pad=0.2, period=6.0)
        self.adv(2.5)
        self.later(c1, c2, loop, n7)

        # 8 ---- bản đồ lớp ngôn ngữ
        eo = Ellipse(width=7.6, height=4.2, stroke_color=SOFT, stroke_width=2.4, fill_color=CELL, fill_opacity=0.5).move_to([0, 3.0, 0])
        er = Ellipse(width=5.6, height=3.1, stroke_color=PEACH, stroke_width=2.4, fill_color=CELL, fill_opacity=0.6).move_to([-0.3, 2.9, 0])
        ed = Ellipse(width=3.0, height=1.7, stroke_color=CYAN, stroke_width=2.4, fill_color=CELL, fill_opacity=0.7).move_to([-1.2, 2.7, 0])
        lo, lr, ld = txt("mọi ngôn ngữ", 17, SOFT).move_to([-2.2, 4.75, 0]), txt("RE", 20, PEACH).move_to([0.3, 4.1, 0]), txt("quyết định được", 17, CYAN).move_to([-1.2, 2.7, 0])
        pa = VGroup(glow_dot([1.3, 2.9, 0], GOLD, 0.07, 0.25), txt("A_TM", 17, GOLD).move_to([1.3, 3.25, 0]))
        pc = VGroup(glow_dot([3.3, 2.9, 0], WARN, 0.07, 0.25), txt("A_TM", 17, WARN).move_to([3.3, 3.25, 0]), Line([3.0, 3.55, 0], [3.6, 3.55, 0], color=WARN, stroke_width=2).shift([0, 0.0, 0]))
        n8 = VGroup(txt("A_TM ∈ RE nhưng không quyết định được", 19, GOLD), txt("phần bù của A_TM không là RE (nếu RE ⇒ quyết định được)", 17, WARN)).arrange(DOWN, buff=0.22).move_to([0, 0.0, 0])
        self.beat("map", "A_TM: nhận dạng được nhưng không quyết định được",
                  "Hệ quả: bài toán chấp nhận A T M, tức máy M có chấp nhận w không, nằm trong RE vì máy Turing phổ dụng chỉ việc mô phỏng. Nhưng nó không quyết định được, vì bằng chứng chéo hoá ở trên. Và phần bù của nó không thể là RE, nếu không theo định lý bù thì A T M đã quyết định được. Vậy hai bao hàm trong dãy đều chặt.",
                  title="Bản đồ các lớp", *[FadeIn(m) for m in (eo, lo)])
        self.adv(1.2, FadeIn(er), FadeIn(lr))
        self.adv(1.2, FadeIn(ed), FadeIn(ld))
        self.adv(1.2, FadeIn(pa))
        self.pen(ring_points([1.3, 2.9, 0], 0.5, 0.4), 2.0, GOLD, closed=True, trail=0.6, pulse_end=True)
        self.adv(2.2, FadeIn(pc))
        self.pulse([3.3, 2.9, 0], WARN, r=0.8)
        self.adv(1.2, FadeIn(n8[0]))
        self.adv(1.5, FadeIn(n8[1]))
        self.adv(4.0)
        self.later(eo, er, ed, lo, lr, ld, pa, pc, n8)

        # 9 ---- quy giảm
        b1, b2, b3 = box("A_TM", [-2.6, 4.4, 0], GOLD, w=1.8), box("HALT", [0.2, 4.4, 0], PEACH, w=1.8), box("không giải được", [2.9, 4.4, 0], WARN, w=2.2, size=15)
        r1, r2 = arrow([-1.65, 4.4, 0], [-0.8, 4.4, 0], DIM), arrow([1.15, 4.4, 0], [1.75, 4.4, 0], DIM)
        bad = VGroup(*[txt(t, 19, INK).move_to([-0.5, 3.0 - 0.75 * k, 0]) for k, t in enumerate(["hai chương trình có làm cùng việc không?", "chương trình này có chứa mã độc không?", "hàm này có bao giờ in ra số 42 không?"])])
        xs = VGroup(*[txt("✗", 26, WARN).move_to([3.7, 3.0 - 0.75 * k, 0]) for k in range(3)])
        n9 = txt("phép quy giảm: giải được bài mới ⇒ giải được A_TM", 18, GOLD).move_to([0, 0.2, 0])
        self.beat("reduce", "Quy giảm: kéo theo cả loạt bài toán bất khả",
                  "Từ A T M, dùng phép quy giảm để chứng minh hàng loạt bài toán khác cũng bất khả quyết định. Nếu giải được bài toán dừng thì giải được A T M, mà điều đó không thể. Cùng một lập luận cho thấy không có công cụ tổng quát nào kiểm tra hai chương trình có tương đương không, hay một chương trình có mã độc không.",
                  title="Quy giảm", *[FadeIn(m) for m in (b1, b2, b3)])
        self.adv(1.2, GrowArrow(r1), GrowArrow(r2))
        self.pen([[-2.6, 4.4, 0], [0.2, 4.4, 0], [2.9, 4.4, 0]], 2.5, GOLD, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(2.8, FadeIn(n9))
        for k in range(3):
            self.adv(1.4, FadeIn(bad[k]))
            self.pulse([3.7, 3.0 - 0.75 * k, 0], WARN, r=0.5, at=0.2)
            self.adv(0.6, FadeIn(xs[k]))
        self.adv(2.5)
        self.later(b1, b2, b3, r1, r2, bad, xs, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("quyết định được ⊊ RE ⊊ mọi ngôn ngữ", 20, CYAN),
                   txt("chéo hoá: D làm ngược đường chéo ⇒ mâu thuẫn", 20, LIME),
                   txt("bài toán dừng: không thuật toán nào giải mọi (P, w)", 20, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("P tìm số chẵn >2 không là tổng hai số nguyên tố.", 19, INK),
                    txt("Nếu H tồn tại, H(P) giải được bài gì?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: quyết định được thật sự nhỏ hơn RE, và bằng phép chéo hoá, bài toán dừng không có thuật toán nào giải được cho mọi chương trình. Đố bạn: viết chương trình P đi tìm số chẵn lớn hơn hai mà không phải tổng của hai số nguyên tố, và dừng khi tìm thấy. Nếu bộ soi H tồn tại thì H áp dụng cho P sẽ giải được bài toán nổi tiếng nào?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
