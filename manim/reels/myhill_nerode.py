"""Reel 9:16 - Myhill–Nerode và tối tiểu hóa DFA bằng bảng điền (table-filling): 5 trạng thái thu về 3, chuỗi {0ⁿ1ⁿ} (18-11)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def arrow(a, b, col=DIM, tip=0.2, w=2.6):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


def sq(pos, w=0.8, h=0.62, col=SOFT):
    return RoundedRectangle(width=w, height=h, corner_radius=0.07, stroke_color=col, stroke_width=2.0, fill_color=CELL, fill_opacity=1).move_to(pos)


def tri(names, x0, y0, dx, dy, size=18):
    """Bảng tam giác dưới: hàng i=1..n-1, cột j=0..i-1. Trả về ô, nhãn hàng và nhãn cột."""
    n = len(names)
    cells, rl, cl = {}, VGroup(), VGroup()
    for i in range(1, n):
        rl.add(mono(names[i], size, GOLD).move_to([x0 - 0.85, y0 - dy * (i - 1), 0]))
        for j in range(i):
            cells[(i, j)] = sq([x0 + dx * j, y0 - dy * (i - 1), 0], w=dx - 0.12, h=dy - 0.14)
    for j in range(n - 1):
        cl.add(mono(names[j], size, GOLD).move_to([x0 + dx * j, y0 - dy * (n - 1) + 0.02, 0]))
    return cells, rl, cl


def mark(cell_, s, col=WARN, size=20):
    return txt(s, size, col).move_to(cell_.get_center())


S = ["p0", "p1", "p2", "p3", "p4"]
T = {0: ("p2", "p1"), 1: ("p3", "p0"), 2: ("p3", "p4"), 3: ("p2", "p4"), 4: ("p2", "p1")}
GRP = {0: CYAN, 1: CYAN, 2: PEACH, 3: PEACH, 4: LIME}


class MyhillNerode(GlowReel):
    REEL_TITLE = "Myhill–Nerode và tối tiểu hóa DFA"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Myhill–Nerode, bảng điền và tối tiểu hóa DFA (18-11)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: bảng chuyển 5 trạng thái
        cx = [-2.4, -0.7, 0.9, 2.5]
        wd = [1.3, 1.3, 1.3, 1.4]
        tb = VGroup()
        for j, h in enumerate(["q", "đọc 0", "đọc 1", "cuối?"]):
            tb.add(cell(h, [cx[j], 4.8, 0], w=wd[j], h=0.62, color=SOFT, size=17, label_color=GOLD, font=BODY_FONT))
        for i in range(5):
            y = 4.0 - 0.75 * i
            row = [S[i], T[i][0], T[i][1], "✓" if i == 4 else ""]
            for j, v in enumerate(row):
                c = cell(v if v else " ", [cx[j], y, 0], w=wd[j], h=0.62, color=GRP[i] if j == 0 else SOFT, size=20,
                         label_color=LIME if j == 3 else INK, font=BODY_FONT if j == 3 else MONO)
                tb.add(c)
        q = VGroup(txt("DFA nhận chuỗi nhị phân kết thúc bằng 01.", 20, INK), txt("5 trạng thái: có trạng thái nào thừa không?", 22, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.1, 0])
        self.beat("hook", "Năm trạng thái: có thu gọn được không?",
                  "Đây là một ô-tô-mát năm trạng thái nhận các chuỗi nhị phân kết thúc bằng không một. Nhìn bảng chuyển, bạn có linh cảm là có trạng thái thừa, nhưng làm sao chắc chắn? Cần một tiêu chuẩn chính xác để biết hai trạng thái có thật sự làm cùng một việc hay không. Đó là định lý Myhill và Nerode.",
                  FadeIn(tb, lag_ratio=0.04))
        self.pen([[-3.1, 4.0, 0], [3.2, 4.0, 0], [3.2, 0.25, 0], [-3.1, 0.25, 0], [-3.1, 4.0, 0]], 5.0, GOLD, closed=False, trail=0.7)
        self.adv(5.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.5)
        self.later(tb, q)

        # 2 ---- phân biệt bằng hậu tố
        rows = [("ε  vs  0", "z = 1", "1 ∉ L", "01 ∈ L"), ("0  vs  01", "z = ε", "0 ∉ L", "01 ∈ L"), ("ε  vs  01", "z = ε", "ε ∉ L", "01 ∈ L")]
        ls = VGroup()
        for i, (a, b, c, d) in enumerate(rows):
            y = 4.3 - 1.0 * i
            ls.add(VGroup(mono(a, 20, INK).move_to([-2.6, y, 0]), mono(b, 20, GOLD).move_to([-0.6, y, 0]),
                          mono(c, 19, WARN).move_to([1.2, y + 0.25, 0]), mono(d, 19, LIME).move_to([1.2, y - 0.25, 0]),
                          txt("khác lớp", 18, CYAN).move_to([3.3, y, 0])))
        n2 = VGroup(txt("x ≡ y  ⇔  với mọi z: xz ∈ L ⇔ yz ∈ L", 20, GOLD), txt("một hậu tố z phân cách được ⇒ phải ở hai trạng thái khác nhau", 18, INK),
                    txt("3 lớp ⇒ DFA cần ít nhất 3 trạng thái", 21, CYAN)).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("suffix", "Hậu tố z phân biệt hai chuỗi",
                  "Hai chuỗi được coi là giống nhau nếu với mọi hậu tố z, ghép x với z và ghép y với z cùng thuộc hoặc cùng không thuộc ngôn ngữ. Chỉ cần một hậu tố làm chúng khác nhau là hai chuỗi phải rơi vào hai trạng thái khác nhau. Ví dụ rỗng, không, không một đôi một phân biệt được, nên cần ít nhất ba trạng thái.",
                  title="Phân biệt bằng hậu tố")
        for r in ls:
            self.pen([r[0].get_left() + LEFT * 0.1, [3.9, r[0].get_center()[1], 0]], 1.2, GOLD, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(2.2, FadeIn(r))
        self.adv(1.0, FadeIn(n2[0]))
        self.adv(1.2, FadeIn(n2[1]))
        self.adv(1.2, FadeIn(n2[2]))
        self.orbit_box(n2[2], CYAN, pad=0.2, period=5.0)
        self.adv(1.5)
        self.later(ls, n2)

        # 3 ---- bảng tam giác trống
        cells, rl, cl = tri(S, -1.5, 4.5, 1.05, 0.85)
        n3 = VGroup(txt("mỗi ô = một cặp trạng thái (10 cặp)", 20, INK), txt("ô trống = chưa phân biệt được", 19, SOFT)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
        self.beat("table", "Bảng điền: mọi cặp trạng thái, chưa đánh dấu",
                  "Thuật toán bảng điền bắt đầu bằng một bảng tam giác chứa mọi cặp trạng thái. Năm trạng thái cho mười cặp. Ban đầu mọi ô đều trống, nghĩa là chưa có bằng chứng nào phân biệt. Ta sẽ đánh dấu dần các cặp mà ta chứng minh được là khác nhau. Cặp nào đến cuối vẫn trống thì gộp được.",
                  title="Thuật toán bảng điền")
        self.adv(1.6, *[FadeIn(c) for c in cells.values()], FadeIn(rl), FadeIn(cl))
        self.pen([[-2.5, 4.5, 0], [-2.5, 1.9, 0]], 1.8, GOLD, lit=False)
        self.adv(2.0, FadeIn(n3[0]))
        self.adv(1.5, FadeIn(n3[1]))
        self.adv(4.0)
        self.later(n3)

        # 4 ---- vòng 1: cuối vs không cuối
        mk = []
        n4 = VGroup(txt("vòng 1: một trạng thái cuối, một không cuối", 20, GOLD), txt("hậu tố z = ε phân biệt ngay (p4 ∈ F)", 19, INK)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
        self.beat("round1", "Vòng 1: cặp cuối / không cuối bị đánh dấu",
                  "Vòng một: nếu một trạng thái chấp nhận còn trạng thái kia thì không, hậu tố rỗng đã phân biệt chúng. Trạng thái p bốn là trạng thái cuối duy nhất, nên bốn cặp có p bốn đều bị đánh dấu. Sáu cặp còn lại vẫn trống.",
                  FadeIn(n4[0]), title="Vòng 1")
        self.pen([cells[(4, 0)].get_left() + LEFT * 0.1, cells[(4, 3)].get_right() + RIGHT * 0.1], 2.0, WARN, lit=False)
        for j in range(4):
            mk.append(mark(cells[(4, j)], "ε"))
            self.adv(1.2, FadeIn(mk[-1]))
            self.pulse(cells[(4, j)].get_center(), WARN, r=0.5)
        self.adv(1.2, FadeIn(n4[1]))
        self.adv(3.5)
        self.later(n4)

        # 5 ---- vòng 2
        pairs2 = [(2, 0), (2, 1), (3, 0), (3, 1)]
        n5 = VGroup(mono("(p2, p0): đọc 1 → (p4, p1)", 19, GOLD), txt("cặp đích đã đánh dấu ⇒ đánh dấu (p2, p0), hậu tố z = 1", 17, INK)).arrange(DOWN, buff=0.22).move_to([0, 0.5, 0])
        self.beat("round2", "Vòng 2: nếu đi tới cặp đã đánh dấu thì đánh dấu",
                  "Vòng hai: xét cặp p hai và p không. Cùng đọc ký tự một, p hai đi tới p bốn còn p không đi tới p một. Cặp p bốn, p một đã bị đánh dấu, nghĩa là hậu tố một phân biệt được p hai và p không. Cứ thế, bốn cặp giữa nhóm p không, p một và nhóm p hai, p ba đều bị đánh dấu.",
                  FadeIn(n5[0]), title="Vòng 2")
        self.pen([cells[(2, 0)].get_center(), cells[(4, 1)].get_center()], 2.0, GOLD, lit=False, pulse_end=True, pulse_r=0.6)
        self.adv(2.2, FadeIn(n5[1]))
        for k in pairs2:
            mk.append(mark(cells[k], "1", PEACH))
            self.adv(1.2, FadeIn(mk[-1]))
            self.pulse(cells[k].get_center(), PEACH, r=0.5)
        self.adv(3.0)
        self.later(n5)

        # 6 ---- vòng 3: không đổi, dừng
        n6 = VGroup(txt("vòng 3: (p1,p0) và (p3,p2) không đi tới ô nào đã đánh dấu", 17, INK),
                    txt("không có dấu mới ⇒ dừng", 21, GOLD), mono("p0 ≡ p1     p2 ≡ p3", 24, LIME)).arrange(DOWN, buff=0.28).move_to([0, 0.4, 0])
        self.beat("stop", "Hết dấu mới: các ô trống là các cặp tương đương",
                  "Vòng ba: cặp p một, p không đọc không đi tới p ba, p hai, còn đọc một đi tới p không, p một. Cả hai đều là cặp trống. Cặp p ba, p hai cũng vậy. Không có dấu mới nào nữa, thuật toán dừng. Hai ô còn trống nói rằng p không tương đương p một, và p hai tương đương p ba.",
                  FadeIn(n6[0]), title="Vòng 3: dừng")
        self.adv(1.5, FadeIn(n6[1]))
        for k in ((1, 0), (3, 2)):
            self.pen(ring_points(cells[k].get_center(), 0.55, 0.45), 1.6, LIME, closed=True, trail=0.6, pulse_end=True)
            self.adv(1.8, cells[k].animate.set_fill(LIME, 0.35))
        self.adv(1.2, FadeIn(n6[2]))
        self.orbit_box(n6[2], LIME, pad=0.2, period=5.0)
        self.adv(3.0)
        self.later(n6, *cells.values(), rl, cl, *mk)

        # 7 ---- gộp thành lớp
        bx = [("p0, p1", CYAN, -2.2), ("p2, p3", PEACH, 0.2), ("p4", LIME, 2.4)]
        gp = VGroup()
        for i, (t, col, x) in enumerate(bx):
            r = RoundedRectangle(width=2.0 if i < 2 else 1.2, height=0.9, corner_radius=0.15, stroke_color=col, stroke_width=2.6, fill_color=CELL, fill_opacity=1).move_to([x, 3.8, 0])
            gp.add(VGroup(r, mono(t, 22, col).move_to([x, 3.8, 0])))
        nm = VGroup(mono("[ε]", 20, CYAN).move_to([-2.2, 2.9, 0]), mono("[0]", 20, PEACH).move_to([0.2, 2.9, 0]), mono("[01]", 20, LIME).move_to([2.4, 2.9, 0]))
        n7 = VGroup(txt("mỗi lớp tương đương thành MỘT trạng thái", 21, INK), txt("3 lớp = đúng 3 chuỗi đại diện ε, 0, 01", 20, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 1.2, 0])
        self.beat("merge", "Gộp mỗi lớp tương đương thành một trạng thái",
                  "Gộp các trạng thái tương đương lại. Ta được ba lớp: p không cùng p một, p hai cùng p ba, và p bốn đứng một mình. Ba lớp này chính là ba chuỗi đại diện rỗng, không, và không một mà ta đã chứng minh đôi một phân biệt. Số lớp đúng bằng số trạng thái của ô-tô-mát tối tiểu.",
                  title="Gộp các lớp")
        for g, m in zip(gp, nm):
            self.adv(1.6, FadeIn(g), FadeIn(m))
            self.pulse(g.get_center(), g[0].get_stroke_color(), r=0.8)
        self.adv(1.0, FadeIn(n7[0]))
        self.adv(1.4, FadeIn(n7[1]))
        self.pen(rect_points(n7[1], 0.2), 3.0, GOLD, trail=0.6)
        self.adv(3.0)
        self.later(gp, nm, n7)

        # 8 ---- DFA tối tiểu
        PS = {0: np.array([-2.5, 3.9, 0]), 1: np.array([0.2, 3.9, 0]), 2: np.array([2.8, 3.9, 0])}
        cl3 = {0: CYAN, 1: PEACH, 2: LIME}
        nd = {k: node(f"S{k}", PS[k], cl3[k], r=0.42, size=22) for k in PS}
        acc = Circle(radius=0.5, stroke_color=LIME, stroke_width=2.4).move_to(PS[2])
        st = arrow([-3.9, 3.9, 0], [-2.94, 3.9, 0], SOFT)
        e01 = arrow(*ends(PS[0], PS[1], 0.42), GOLD)
        e12 = arrow(*ends(PS[1], PS[2], 0.42), GOLD)
        e21 = arrow(*ends(PS[2] + [0, -0.18, 0], PS[1] + [0, -0.18, 0], 0.42), GOLD)
        e20 = ArcBetweenPoints(PS[2] + [0, -0.45, 0], PS[0] + [0, -0.45, 0], angle=-PI * 0.45, stroke_width=2.6, color=GOLD).add_tip(tip_length=0.2)
        lp0 = CurvedArrow(PS[0] + [-0.25, 0.42, 0], PS[0] + [0.25, 0.42, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lp1 = CurvedArrow(PS[1] + [-0.25, 0.42, 0], PS[1] + [0.25, 0.42, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lb = [mono("1", 20, GOLD).move_to(PS[0] + [0, 1.1, 0]), mono("0", 20, GOLD).move_to(PS[1] + [0, 1.1, 0]),
              mono("0", 20, GOLD).move_to([-1.15, 4.2, 0]), mono("1", 20, GOLD).move_to([1.5, 4.2, 0]),
              mono("0", 20, GOLD).move_to([1.5, 3.35, 0]), mono("1", 20, GOLD).move_to([0.2, 2.2, 0])]
        n8 = VGroup(txt("DFA tối tiểu duy nhất: 3 trạng thái", 22, GOLD), txt("hai DFA tương đương ⇔ tối tiểu hoá rồi so sánh đẳng cấu", 18, INK)).arrange(DOWN, buff=0.25).move_to([0, 0.8, 0])
        self.beat("min", "DFA tối tiểu: 3 trạng thái, duy nhất",
                  "Vẽ lại ô-tô-mát sau khi gộp. Ba trạng thái, mỗi trạng thái là một lớp. Đây là ô-tô-mát tối tiểu của ngôn ngữ, và nó là duy nhất, chỉ khác tên trạng thái. Nhờ đó muốn biết hai ô-tô-mát có nhận cùng ngôn ngữ không, ta tối tiểu hoá cả hai rồi so sánh xem chúng có giống nhau hay không.",
                  title="DFA tối tiểu", *[FadeIn(m) for m in nd.values()])
        self.adv(1.4, FadeIn(acc), FadeIn(st), *[Create(m) for m in (e01, e12, e21, e20, lp0, lp1)], *[FadeIn(m) for m in lb])
        self.pen([PS[0], PS[1], PS[2], PS[0] + [0, -0.5, 0]], 4.0, GOLD, lit=True, pulse_end=True, pulse_r=0.7)
        self.adv(4.5)
        self.adv(1.0, FadeIn(n8))
        self.orbit_box(n8[0], GOLD, pad=0.2, period=5.0)
        self.adv(3.5)
        self.later(*nd.values(), acc, st, e01, e12, e21, e20, lp0, lp1, *lb, n8)

        # 9 ---- {0^n 1^n}: vô hạn lớp
        names = ["ε", "0", "00", "000", "0000"]
        c9, r9, k9 = tri(names, -1.5, 4.5, 1.05, 0.85, size=15)
        n9 = VGroup(txt("0ⁱ và 0ʲ (i ≠ j): hậu tố z = 1ⁱ phân biệt", 19, INK), txt("0ⁱ1ⁱ ∈ L nhưng 0ʲ1ⁱ ∉ L", 19, GOLD),
                    txt("mọi ô đều bị đánh dấu, vô hạn lớp ⇒ không chính quy", 18, CYAN)).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        self.beat("nonreg", "{0ⁿ1ⁿ}: bảng không bao giờ còn ô trống",
                  "Dùng chính ý tưởng này cho ngôn ngữ không mũ n một mũ n. Với hai chuỗi không mũ i và không mũ j khác nhau, hậu tố một mũ i phân biệt được chúng: không mũ i một mũ i thuộc ngôn ngữ, còn không mũ j một mũ i thì không. Bảng điền sẽ không còn ô trống nào, dù mở rộng đến đâu. Vô hạn lớp, nên ngôn ngữ không chính quy.",
                  title="{0ⁿ1ⁿ} không chính quy")
        self.adv(1.2, *[FadeIn(c) for c in c9.values()], FadeIn(r9), FadeIn(k9))
        z9 = [mark(c, "z", WARN, 18) for c in c9.values()]
        m9 = [FadeIn(m) for m in z9]
        self.pen([c9[(1, 0)].get_left() + LEFT * 0.1, c9[(4, 3)].get_right() + RIGHT * 0.1], 4.0, WARN, lit=False)
        for k in range(0, 10, 2):
            self.adv(0.8, *m9[k:k + 2])
        self.adv(1.0, FadeIn(n9[0]))
        self.adv(1.2, FadeIn(n9[1]))
        self.adv(1.2, FadeIn(n9[2]))
        self.pen(rect_points(n9[2], 0.2), 3.0, CYAN, trail=0.6)
        self.adv(2.0)
        self.later(n9, *c9.values(), r9, k9, *z9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("hai chuỗi khác lớp ⇔ có hậu tố z phân biệt", 20, CYAN),
                   txt("bảng điền: đánh dấu cặp phân biệt, gộp cặp còn trống", 20, LIME),
                   txt("số lớp = số trạng thái DFA tối tiểu; vô hạn lớp ⇒ không chính quy", 19, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("L = chuỗi nhị phân có số bit 1 chẵn.", 21, INK),
                    txt("Có bao nhiêu lớp tương đương?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: hai chuỗi thuộc hai lớp khác nhau khi có một hậu tố phân biệt chúng. Bảng điền đánh dấu các cặp phân biệt được rồi gộp các cặp còn trống. Số lớp bằng số trạng thái của ô-tô-mát tối tiểu, và vô hạn lớp nghĩa là không chính quy. Đố bạn: ngôn ngữ các chuỗi nhị phân có số bit một chẵn có bao nhiêu lớp tương đương?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
