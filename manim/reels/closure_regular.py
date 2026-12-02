"""Reel 9:16 - Tính đóng của ngôn ngữ chính quy: ô-tô-mát tích 2x3 chạy chuỗi 11010, giao, hợp, bù, {0ⁿ1ⁿ} không chính quy (18-10)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def arrow(a, b, col=DIM, tip=0.2, w=2.6):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


def ring(pos, col, r=0.49):
    return Circle(radius=r, stroke_color=col, stroke_width=2.6).move_to(pos)


XS = [-2.4, 0.0, 2.4]
YS = [4.3, 2.6]
G = {(p, r): np.array([XS[r], YS[p], 0]) for p in range(2) for r in range(3)}
WORD = "11010"
PATH = [(0, 0), (0, 1), (0, 2), (1, 2), (1, 0), (0, 0)]


class ClosureRegular(GlowReel):
    REEL_TITLE = "Tính đóng của ngôn ngữ chính quy"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel tính đóng của ngôn ngữ chính quy và ô-tô-mát tích (18-10)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        cs = VGroup(txt("Muốn chuỗi thoả HAI điều kiện cùng lúc:", 21, INK),
                    txt("A: số bit 0 chẵn", 24, CYAN), txt("B: số bit 1 chia hết cho 3", 24, PEACH),
                    txt("Hai máy riêng đã có. Ghép chúng thế nào?", 21, GOLD)).arrange(DOWN, buff=0.3).move_to([0, 3.4, 0])
        self.beat("hook", "Hai điều kiện cùng lúc: ghép hai DFA",
                  "Giả sử ta đã có hai ô-tô-mát. Máy A nhận các chuỗi nhị phân có số bit không chẵn. Máy B nhận các chuỗi có số bit một chia hết cho ba. Bây giờ cần một máy nhận chuỗi thoả cả hai điều kiện. Câu hỏi của bài hôm nay: lớp ngôn ngữ chính quy có đóng kín dưới các phép giao, hợp, bù hay không?",
                  FadeIn(cs, lag_ratio=0.3))
        self.pen(rect_points(cs, 0.3), 4.0, GOLD, trail=0.6)
        self.adv(5.0)
        self.orbit_box(cs, GOLD, pad=0.3, period=6.0)
        self.adv(2.0)
        self.later(cs)

        # 2 ---- hai máy chạy song song
        A = [node("p0", [-1.2, 4.5, 0], CYAN, r=0.4, size=20), node("p1", [1.2, 4.5, 0], CYAN, r=0.4, size=20)]
        B = [node(f"r{k}", [-2.4 + 2.4 * k, 2.9, 0], PEACH, r=0.4, size=20) for k in range(3)]
        accA = ring([-1.2, 4.5, 0], CYAN)
        accB = ring([-2.4, 2.9, 0], PEACH)
        aA = VGroup(arrow(*ends(A[0].get_center(), A[1].get_center()), GOLD), arrow(*ends(A[1].get_center(), A[0].get_center()), GOLD))
        aA[0].shift(UP * 0.12); aA[1].shift(DOWN * 0.12)
        aB = VGroup(*[arrow(*ends(B[k].get_center(), B[(k + 1) % 3].get_center()), GOLD) for k in range(2)])
        wrap = ArcBetweenPoints(B[2].get_bottom() + [0, -0.05, 0], B[0].get_bottom() + [0, -0.05, 0], angle=-PI * 0.55, stroke_width=2.6, color=GOLD).add_tip(tip_length=0.2)
        lA, lB = txt("đọc 0: đổi p", 18, CYAN).move_to([0, 5.15, 0]), txt("đọc 1: r tăng 1 (mod 3)", 18, PEACH).move_to([0, 1.7, 0])
        wc = VGroup(*[cell(ch, [-1.4 + 0.7 * j, 0.7, 0], w=0.62, h=0.62, color=SOFT, size=24) for j, ch in enumerate(WORD)])
        self.beat("two", "Hai máy đọc chung một chuỗi",
                  "Hãy cho cả hai máy đọc cùng một chuỗi, một một không một không. Máy A chỉ đếm số bit không theo chẵn lẻ. Máy B chỉ đếm số bit một theo dư ba. Mỗi ký tự làm cả hai máy nhích một bước. Để ý: ở mỗi thời điểm, chỉ cần nhớ hai thứ, trạng thái của A và trạng thái của B.",
                  *[FadeIn(m) for m in A], *[FadeIn(m) for m in B], FadeIn(accA), FadeIn(accB), title="Chạy hai máy cùng lúc")
        self.adv(1.0, *[Create(m) for m in aA], *[Create(m) for m in aB], Create(wrap), FadeIn(lA), FadeIn(lB), FadeIn(wc))
        pa = [0, 0, 0, 1, 1, 0]
        pb = [0, 1, 2, 2, 0, 0]
        for i in range(5):
            self.pulse(wc[i].get_center(), GOLD, r=0.5)
            if pa[i] != pa[i + 1]:
                self.pen([A[pa[i]].get_center(), A[pa[i + 1]].get_center()], 0.9, CYAN, lit=False, pulse_end=True, pulse_r=0.4)
            else:
                self.pulse(A[pa[i]].get_center(), CYAN, r=0.5, at=0.4)
            if pb[i] != pb[i + 1]:
                self.pen([B[pb[i]].get_center(), B[pb[i + 1]].get_center()], 0.9, PEACH, lit=False, pulse_end=True, pulse_r=0.4)
            else:
                self.pulse(B[pb[i]].get_center(), PEACH, r=0.5, at=0.4)
            self.adv(2.4, wc[i][0].animate.set_fill(GOLD, 0.35))
        self.adv(1.0)
        self.later(*A, *B, accA, accB, aA, aB, wrap, lA, lB, wc)

        # 3 ---- lưới tích 2x3
        nodes = {k: node(f"{k[0]},{k[1]}", G[k], SOFT, r=0.4, size=18) for k in G}
        start = arrow([-3.9, 4.3, 0], [-2.82, 4.3, 0], SOFT)
        hz = []
        for p in range(2):
            for r in range(2):
                hz.append(arrow(*ends(G[(p, r)], G[(p, r + 1)]), GOLD))
        wr0 = ArcBetweenPoints(G[(0, 2)] + [0, 0.42, 0], G[(0, 0)] + [0, 0.42, 0], angle=PI * 0.55, stroke_width=2.6, color=GOLD).add_tip(tip_length=0.2)
        wr1 = ArcBetweenPoints(G[(1, 2)] + [0, -0.42, 0], G[(1, 0)] + [0, -0.42, 0], angle=-PI * 0.55, stroke_width=2.6, color=GOLD).add_tip(tip_length=0.2)
        vt = [DoubleArrow(G[(0, r)] + [0, -0.4, 0], G[(1, r)] + [0, 0.4, 0], buff=0, stroke_width=2.6, color=CYAN, tip_length=0.18) for r in range(3)]
        vl = [mono("0", 18, CYAN).move_to(G[(0, r)] + [0.3, -0.85, 0]) for r in range(3)]
        hl = mono("1", 18, GOLD).move_to([-1.2, 4.55, 0])
        n3 = VGroup(txt("trạng thái mới = cặp (trạng thái A, trạng thái B)", 19, INK), mono("|Q| = 2 × 3 = 6", 24, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 0.5, 0])
        self.beat("grid", "Ô-tô-mát tích: trạng thái là một cặp",
                  "Gộp hai máy thành một: trạng thái mới là một cặp. Hai nhân ba bằng sáu trạng thái. Đọc ký tự không thì chỉ thành phần đầu đổi, đi dọc. Đọc ký tự một thì thành phần sau tăng một, đi ngang và vòng lại. Hàm chuyển cặp là hàm chuyển của từng máy, áp dụng song song.",
                  title="Dựng ô-tô-mát tích", *[FadeIn(m) for m in nodes.values()])
        self.adv(1.2, FadeIn(start), *[Create(m) for m in hz], Create(wr0), Create(wr1))
        self.adv(1.4, *[Create(m) for m in vt], *[FadeIn(m) for m in vl], FadeIn(hl))
        for r in range(3):
            self.pen([G[(0, r)] + [0, -0.4, 0], G[(1, r)] + [0, 0.4, 0]], 0.9, CYAN, lit=False, pulse_end=True, pulse_r=0.4, delay=0.5 * r)
        self.adv(2.2)
        self.adv(1.0, FadeIn(n3))
        self.orbit_box(n3[1], GOLD, pad=0.2, period=5.0)
        self.adv(3.0)
        self.later(n3)

        # 4 ---- chạy chuỗi trên lưới
        pts = [G[k] for k in PATH]
        n4 = VGroup(mono("w = 1 1 0 1 0", 22, GOLD), mono("(0,0)→(0,1)→(0,2)→(1,2)→(1,0)→(0,0)", 15, INK)).arrange(DOWN, buff=0.25).move_to([0, 0.6, 0])
        self.beat("run", "Chạy chuỗi 11010 trên ô-tô-mát tích",
                  "Chạy lại chuỗi một một không một không trên máy tích. Xuất phát ở không không. Đọc một, sang không một. Đọc một, sang không hai. Đọc không, đi xuống một hai. Đọc một, vòng sang một không. Đọc không, trở về không không. Kết thúc đúng ở trạng thái mà cả hai điều kiện cùng thoả.",
                  FadeIn(n4[0]), title="Chạy chuỗi trên máy tích")
        self.pen(pts, 9.0, GOLD, lit=True, pulse_end=True, pulse_r=0.9, trail=0.8)
        for i, k in enumerate(PATH[:5]):
            self.adv(1.8, nodes[PATH[i]][0].animate.set_fill(GOLD, 0.4))
        self.adv(0.8, FadeIn(n4[1]))
        self.adv(2.0)
        self.later(n4)

        # 5 ---- tập chấp nhận: giao và hợp
        rI = ring(G[(0, 0)], LIME)
        rU = [ring(G[k], PEACH, r=0.54) for k in ((0, 1), (0, 2), (1, 0))]
        n5 = VGroup(mono("giao:  F = F1 × F2 = {(0,0)}", 20, LIME), mono("hợp:  F = (F1×Q2) ∪ (Q1×F2): 4 trạng thái", 17, PEACH)).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
        self.beat("accept", "Giao: F1 × F2. Hợp: một trong hai",
                  "Cùng một máy tích, ta chỉ đổi tập trạng thái chấp nhận. Muốn giao, cả hai thành phần phải chấp nhận: chỉ còn một trạng thái không không. Muốn hợp, chỉ cần một thành phần chấp nhận: bốn trạng thái. Vậy giao và hợp của hai ngôn ngữ chính quy vẫn là ngôn ngữ chính quy.",
                  title="Giao và hợp", *[nodes[k][0].animate.set_fill(CELL, 1) for k in PATH[:5]])
        self.adv(0.8, FadeIn(rI))
        self.pulse(G[(0, 0)], LIME, r=0.9)
        self.adv(1.2, FadeIn(n5[0]))
        self.adv(3.0)
        self.pen(ring_points(G[(0, 0)], 0.62, 0.62), 2.0, LIME, closed=True, trail=0.6)
        self.adv(1.5, *[FadeIn(m) for m in rU])
        for m in rU:
            self.pulse(m.get_center(), PEACH, r=0.8)
        self.adv(1.2, FadeIn(n5[1]))
        self.adv(3.0)
        self.later(n5, rI, *rU)

        # 6 ---- phần bù
        rC = [ring(G[k], WARN, r=0.49) for k in G if k != (0, 0)]
        n6 = VGroup(mono("bù:  F' = Q \\ F", 24, WARN), txt("chỉ đúng với DFA ĐẦY ĐỦ (có trạng thái bẫy)", 19, INK),
                    txt("trên NFA: không đảo F được", 19, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 0.5, 0])
        self.beat("comp", "Phần bù: đảo tập chấp nhận của DFA",
                  "Phần bù còn dễ hơn: lấy một DFA đầy đủ rồi đảo tập chấp nhận, trạng thái nào chấp nhận thì thành không, và ngược lại. Ở đây năm trạng thái còn lại thành trạng thái chấp nhận. Cảnh báo: chiêu này chỉ đúng cho DFA đầy đủ. Với NFA thì không, vì một chuỗi có thể vừa có nhánh chấp nhận vừa có nhánh bị từ chối.",
                  title="Phần bù")
        self.adv(1.5, *[FadeIn(m) for m in rC])
        for m in rC:
            self.pulse(m.get_center(), WARN, r=0.6)
        self.adv(1.2, FadeIn(n6[0]))
        self.adv(1.5, FadeIn(n6[1]))
        self.adv(1.5, FadeIn(n6[2]))
        self.pen(rect_points(n6[1], 0.2), 3.0, WARN, trail=0.6)
        self.adv(3.5)
        self.later(n6, *rC, *nodes.values(), start, *hz, wr0, wr1, *vt, *vl, hl)

        # 7 ---- chứng minh không chính quy bằng giao
        hdr = [("chuỗi", -2.5, 1.9), ("∈ L", -0.7, 1.1), ("∈ 0*1*", 0.8, 1.6), ("∈ giao", 2.7, 1.6)]
        rowsd = [("0011", True, True), ("0101", True, False), ("0001", False, True), ("000111", True, True)]
        tb = VGroup()
        for t, x, w in hdr:
            tb.add(cell(t, [x, 4.7, 0], w=w, h=0.6, color=SOFT, size=18, label_color=GOLD, font=BODY_FONT))
        rws = []
        for i, (wd, a, b) in enumerate(rowsd):
            y = 3.8 - 0.8 * i
            row = VGroup(cell(wd, [-2.5, y, 0], w=1.9, h=0.6, color=SOFT, size=20),
                         cell("✓" if a else "✗", [-0.7, y, 0], w=1.1, h=0.6, color=LIME if a else WARN, size=20, label_color=LIME if a else WARN, font=BODY_FONT),
                         cell("✓" if b else "✗", [0.8, y, 0], w=1.6, h=0.6, color=LIME if b else WARN, size=20, label_color=LIME if b else WARN, font=BODY_FONT),
                         cell("✓" if a and b else "✗", [2.7, y, 0], w=1.6, h=0.6, color=LIME if a and b else WARN, size=20, label_color=LIME if a and b else WARN, font=BODY_FONT))
            rws.append(row)
        n7 = VGroup(mono("L = {#0 = #1}", 20, GOLD), mono("L ∩ 0*1* = {0ⁿ1ⁿ}  không chính quy", 19, CYAN),
                    txt("⇒ nếu L chính quy thì giao cũng chính quy: mâu thuẫn", 18, INK)).arrange(DOWN, buff=0.26).move_to([0, 0.3, 0])
        self.beat("nonreg", "Dùng tính đóng để chứng minh KHÔNG chính quy",
                  "Tính đóng còn là vũ khí chứng minh ngôn ngữ không chính quy. Xét L gồm các chuỗi có số bit không bằng số bit một. Giao L với không sao một sao, tức mọi bit không đứng trước bit một. Chỉ các chuỗi không mũ n một mũ n sống sót. Ngôn ngữ đó không chính quy, vậy L cũng không, vì nếu có thì giao sẽ chính quy.",
                  FadeIn(tb), title="Chứng minh bằng phép giao")
        for row in rws:
            self.adv(1.0, FadeIn(row))
        self.adv(0.4, *[rws[i][3][0].animate.set_fill(LIME, 0.45) for i in (0, 3)])
        for i in (0, 3):
            self.pulse(rws[i][3].get_center(), LIME, r=0.7)
        self.adv(1.4, FadeIn(n7[0]))
        self.adv(1.4, FadeIn(n7[1]))
        self.adv(1.4, FadeIn(n7[2]))
        self.pen(rect_points(n7[1], 0.2), 3.0, CYAN, trail=0.6)
        self.adv(3.0)
        self.later(tb, *rws, n7)

        # 8 ---- bảng tính đóng
        ops = [("∪", "tích hoặc ghép Thompson", CYAN), ("∩", "ô-tô-mát tích F1 × F2", LIME), ("bù", "đảo F trên DFA đầy đủ", WARN),
               ("nối · và sao *", "ghép Thompson bằng cung ε", PEACH), ("đảo ngược", "lật mũi tên, đổi đầu và cuối", GOLD)]
        tb8 = VGroup()
        for i, (o, c, col) in enumerate(ops):
            y = 4.5 - 0.9 * i
            tb8.add(VGroup(cell(o, [-2.4, y, 0], w=2.4, h=0.7, color=col, size=19, label_color=col, font=BODY_FONT),
                           cell(c, [1.3, y, 0], w=4.6, h=0.7, color=SOFT, size=17, font=BODY_FONT), txt("✓", 26, LIME).move_to([3.9, y, 0])))
        n8 = txt("Lớp ngôn ngữ chính quy đóng dưới mọi phép toán trên", 20, GOLD).move_to([0, 0.0, 0])
        self.beat("table", "Bảng tính đóng: mỗi phép là một cách dựng máy",
                  "Tóm tắt các phép toán. Hợp và giao dùng ô-tô-mát tích. Phần bù đảo tập chấp nhận trên DFA đầy đủ. Phép nối và phép sao dùng dựng Thompson. Phép đảo ngược lật hết mũi tên. Mỗi chứng minh là một phép dựng, và phép dựng chính là một thuật toán chạy được.",
                  title="Bảng tính đóng")
        for i, r in enumerate(tb8):
            self.pen([r[0].get_left() + LEFT * 0.1, r[1].get_right() + RIGHT * 0.1], 1.2, ops[i][2], lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(2.0, FadeIn(r))
        self.adv(1.0, FadeIn(n8))
        self.orbit_box(n8, GOLD, pad=0.2, period=6.0)
        self.adv(1.5)
        self.later(tb8, n8)

        # 9 ---- đảo ngược
        def chain(y, labs, order):
            ns = [node(f"q{order[k]}", [-2.4 + 2.4 * k, y, 0], SOFT, r=0.38, size=20) for k in range(3)]
            es = [arrow(*ends(ns[k][0].get_center(), ns[k + 1][0].get_center(), 0.38), GOLD) for k in range(2)]
            ls = [mono(labs[k], 20, GOLD).move_to([-1.2 + 2.4 * k, y + 0.4, 0]) for k in range(2)]
            return ns, es, ls
        n1, e1, l1 = chain(4.3, "ab", [0, 1, 2])
        n2, e2, l2 = chain(2.3, "ba", [2, 1, 0])
        st1 = arrow([-3.8, 4.3, 0], [-2.8, 4.3, 0], SOFT)
        ac1 = ring([2.4, 4.3, 0], LIME, 0.46)
        st2 = arrow([-3.8, 2.3, 0], [-2.8, 2.3, 0], SOFT)
        ac2 = ring([2.4, 2.3, 0], LIME, 0.46)
        t1, t2 = mono("L = {ab}", 19, CYAN).move_to([0, 5.15, 0]), mono("Lᴿ = {ba}", 19, PEACH).move_to([0, 3.15, 0])
        n9 = txt("lật mọi mũi tên, đầu thành cuối, cuối thành đầu", 20, INK).move_to([0, 0.8, 0])
        self.beat("reverse", "Đảo ngược: lật mũi tên, đổi đầu và cuối",
                  "Còn phép đảo ngược. Lấy ô-tô-mát nhận chuỗi a b. Lật chiều mọi mũi tên, biến trạng thái cuối cũ thành trạng thái đầu, trạng thái đầu cũ thành trạng thái cuối. Nếu có nhiều trạng thái cuối thì thêm một trạng thái đầu mới nối epsilon tới tất cả. Máy mới nhận đúng chuỗi b a.",
                  title="Đảo ngược chuỗi", *[FadeIn(m[0]) for m in n1], *[FadeIn(m) for m in (st1, ac1, t1)])
        self.adv(1.2, *[Create(m) for m in e1], *[FadeIn(m) for m in l1])
        self.pen([n1[0][0].get_center(), n1[1][0].get_center(), n1[2][0].get_center()], 2.4, GOLD, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(2.8)
        self.adv(1.2, *[FadeIn(m[0]) for m in n2], *[FadeIn(m) for m in (st2, ac2, t2)])
        self.adv(1.2, *[Create(m) for m in e2], *[FadeIn(m) for m in l2])
        self.pen([n2[0][0].get_center(), n2[1][0].get_center(), n2[2][0].get_center()], 2.4, PEACH, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(2.8)
        self.adv(1.0, FadeIn(n9))
        self.adv(2.0)
        self.later(*[m[0] for m in n1], *[m[0] for m in n2], *e1, *e2, *l1, *l2, st1, st2, ac1, ac2, t1, t2, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("giao, hợp: ô-tô-mát tích (tích Descartes các trạng thái)", 19, CYAN),
                   txt("bù: đảo F trên DFA đầy đủ", 19, LIME),
                   txt("không chính quy: giao với ngôn ngữ chính quy quen thuộc", 19, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("NFA đoán đúng chuỗi 'a'. Đảo F của nó", 21, INK),
                    txt("có cho ra phần bù không? Tìm phản ví dụ.", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: giao và hợp dùng ô-tô-mát tích, phần bù đảo tập chấp nhận trên DFA đầy đủ, và ta có thể dùng tính đóng để chứng minh một ngôn ngữ không chính quy. Đố bạn: đảo tập chấp nhận trên một NFA có cho ra phần bù không? Hãy tìm một phản ví dụ.",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
