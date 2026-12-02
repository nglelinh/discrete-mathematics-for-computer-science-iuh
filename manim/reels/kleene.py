"""Reel 9:16 - Định lý Kleene: khử trạng thái biến DFA 'số bit 1 chẵn' thành (0+10*1)*, dựng Thompson, vòng tròn tương đương (18-08)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def arrow(a, b, col=DIM, tip=0.2, w=2.8):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


def blk(label, pos, col=SOFT, w=0.9, h=0.5, size=18):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=col, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, mono(label, size, INK).move_to(pos))


def tri_nodes():
    pos = {"re": np.array([0.0, 4.5, 0]), "nfa": np.array([-2.5, 2.2, 0]), "dfa": np.array([2.5, 2.2, 0])}
    lab = {"re": ("Regex", CYAN), "nfa": ("ε-NFA", PEACH), "dfa": ("DFA", LIME)}
    return pos, lab


P = {"S": np.array([-3.7, 3.4, 0]), "q0": np.array([-1.5, 3.4, 0]), "q1": np.array([1.8, 3.4, 0]), "F": np.array([-1.5, 1.5, 0])}
COL = {"S": SOFT, "q0": CYAN, "q1": PEACH, "F": LIME}
DY = 0.17
DX = float(np.sqrt(0.4 ** 2 - DY ** 2))


class Kleene(GlowReel):
    REEL_TITLE = "Định lý Kleene"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel định lý Kleene: khử trạng thái, dựng Thompson, vòng tròn tương đương (18-08)."

    def construct(self):
        self.setup_reel()
        # ---- đồ thị DFA / GNFA
        q0 = node("q0", P["q0"], CYAN, r=0.4)
        q1 = node("q1", P["q1"], PEACH, r=0.4)
        acc0 = Circle(radius=0.48, stroke_color=CYAN, stroke_width=2.4).move_to(P["q0"])
        start0 = arrow([-3.4, 3.4, 0], [-1.92, 3.4, 0], SOFT)
        e01 = arrow(P["q0"] + [DX, DY, 0], P["q1"] + [-DX, DY, 0], GOLD)
        e10 = arrow(P["q1"] + [-DX, -DY, 0], P["q0"] + [DX, -DY, 0], GOLD)
        l01 = mono("1", 22, GOLD).move_to([0.15, 3.85, 0])
        l10 = mono("1", 22, GOLD).move_to([0.15, 2.95, 0])

        def selfloop(k, col=GOLD):
            p = P[k]
            return CurvedArrow(p + np.array([-0.25, 0.4, 0]), p + np.array([0.25, 0.4, 0]), angle=-4.7, stroke_width=2.8, color=col, tip_length=0.2)
        lp0, lp1 = selfloop("q0"), selfloop("q1")
        ll0 = mono("0", 22, GOLD).move_to(P["q0"] + [0, 1.05, 0])
        ll1 = mono("0", 22, GOLD).move_to(P["q1"] + [0, 1.05, 0])
        nS = node("S", P["S"], SOFT, r=0.4)
        nF = node("F", P["F"], LIME, r=0.4)
        accF = Circle(radius=0.48, stroke_color=LIME, stroke_width=2.4).move_to(P["F"])
        eS0 = arrow(*ends(P["S"], P["q0"]), DIM)
        e0F = arrow(*ends(P["q0"], P["F"]), DIM)
        lS0 = mono("ε", 22, INK).move_to([-2.6, 3.8, 0])
        l0F = mono("ε", 22, INK).move_to([-1.2, 2.45, 0])

        # 1 ---- hook: tam giác tương đương
        tp, tl = tri_nodes()
        tn = {k: blk(tl[k][0], tp[k], tl[k][1], w=1.7, h=0.7, size=24) for k in tp}
        te = {(a, b): Line(*ends(tp[a], tp[b], 0.65), stroke_width=2.4, color=DIM) for a, b in (("re", "nfa"), ("nfa", "dfa"), ("dfa", "re"))}
        q = VGroup(txt("Ba cách viết, một lớp ngôn ngữ.", 23, INK),
                   txt("Làm sao đổi qua lại không sót gì?", 24, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        self.beat("hook", "Regex, NFA, DFA: ba tên của một lớp",
                  "Năm 1956, Kleene chứng minh một điều đẹp: biểu thức chính quy, NFA và DFA mô tả cùng một lớp ngôn ngữ. Nghĩa là ta đổi qua lại giữa ba dạng mà không mất gì. Hôm nay mình đi chiều khó nhất: từ ô-tô-mát trở về biểu thức, bằng cách xoá dần từng trạng thái.",
                  *[FadeIn(n) for n in tn.values()])
        self.adv(1.2, *[Create(e) for e in te.values()])
        self.pen([tp["re"] + [0, -0.65, 0], tp["nfa"] + [0.3, 0.65, 0], tp["dfa"] + [-0.3, 0.65, 0], tp["re"] + [0, -0.65, 0]], 3.5, GOLD, trail=0.7, pulse_end=True)
        self.adv(3.8)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.2)
        self.later(q, *tn.values(), *te.values())

        # 2 ---- DFA -> GNFA
        d2 = VGroup(txt("DFA 'số bit 1 chẵn': hai trạng thái q0 (đầu, cuối) và q1", 19, INK),
                    txt("thêm S ε→ q0 và q0 ε→ F: GNFA, cạnh mang nhãn regex", 19, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.3, 0])
        self.beat("gnfa", "Thêm S và F để chuẩn bị khử",
                  "Lấy ví dụ ô-tô-mát đọc chuỗi nhị phân và chấp nhận khi số bit một là chẵn. Có hai trạng thái q không và q một. Ta thêm trạng thái đầu S và trạng thái cuối F, nối bằng cung epsilon. Từ giờ nhãn trên mũi tên được phép là cả một biểu thức chính quy: ta có một GNFA.",
                  title="Từ DFA sang GNFA",
                  *[FadeIn(m) for m in (q0, q1, acc0, start0)])
        self.adv(1.4, *[Create(m) for m in (e01, e10, lp0, lp1)], *[FadeIn(m) for m in (l01, l10, ll0, ll1)])
        self.pen([P["q0"] + [DX, DY, 0], P["q1"] + [-DX, DY, 0]], 1.0, GOLD, lit=False, pulse_end=True, pulse_r=0.5)
        self.adv(1.6)
        self.adv(1.0, FadeIn(d2[0]))
        self.adv(1.0, FadeOut(start0), FadeOut(acc0), FadeIn(nS), FadeIn(nF), FadeIn(accF), Create(eS0), Create(e0F), FadeIn(lS0), FadeIn(l0F))
        self.pulse(P["S"], SOFT, r=0.7)
        self.pulse(P["F"], LIME, r=0.8, at=0.4)
        self.adv(1.6, FadeIn(d2[1]))
        self.pen(rect_points(d2[1], 0.2), 3.0, CYAN, trail=0.6)
        self.adv(3.0)
        self.later(d2)

        # 3 ---- chọn khử q1
        d3 = VGroup(mono("q0 -1→ q1 -0*→ q1 -1→ q0", 21, PEACH), txt("mọi đường đi qua q1 đều có dạng 1 · 0* · 1", 20, INK)).arrange(DOWN, buff=0.28).move_to([0, 0.4, 0])
        loop_pts = [P["q1"] + [0.25 * np.cos(a) * 0 + 0.6 * np.cos(a), 0.4 + 0.5 * np.sin(a), 0] for a in np.linspace(-PI / 2 - 0.7, 3 * PI / 2 - 0.7, 16)]
        self.beat("pick", "Khử q1: mọi đường qua q1 là 1·0*·1",
                  "Ta khử q một trước. Hãy xem mọi đường đi ngang qua q một: từ q không đọc một sang q một, ở lại q một đọc không hoặc nhiều số không, rồi đọc một quay về q không. Tức là các đường có dạng một, không sao, một.",
                  title="Chọn trạng thái để khử",
                  *[FadeIn(d3[0])])
        self.adv(0.4, q1[0].animate.set_fill(PEACH, 0.55))
        self.pen([P["q0"] + [DX, DY, 0], P["q1"] + [-DX, DY, 0]], 1.2, GOLD, lit=False, pulse_end=True, pulse_r=0.5)
        self.pen(loop_pts, 1.6, PEACH, lit=False, delay=1.2)
        self.pen([P["q1"] + [-DX, -DY, 0], P["q0"] + [DX, -DY, 0]], 1.2, GOLD, lit=False, pulse_end=True, pulse_r=0.5, delay=2.8)
        self.adv(4.2, FadeIn(d3[1]))
        self.orbit_box(d3[0], PEACH, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(d3)

        # 4 ---- công thức R00 mới
        fm = VGroup(mono("R00' = R00 + R01 · R11* · R10", 20, GOLD), mono("= 0 + 1 · 0* · 1", 22, CYAN)).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
        ll0b = mono("0 + 10*1", 22, CYAN).move_to(P["q0"] + [0, 1.35, 0])
        self.beat("formula", "R00 mới = R00 + R01 · R11* · R10",
                  "Xoá q một, nhưng phải giữ lại mọi khả năng. Trên q không, đã có vòng lặp nhãn không. Ta cộng thêm đường đi tắt qua q một: một, rồi không sao, rồi một. Nhãn mới của vòng lặp là không cộng một, không sao, một. Công thức tổng quát là R i j cộng R i k nhân R k k sao nhân R k j.",
                  FadeIn(fm[0]), title="Công thức khử trạng thái")
        self.adv(1.0)
        self.adv(1.2, *[FadeOut(m) for m in (q1, e01, e10, lp1, l01, l10, ll1)])
        self.adv(1.4, FadeIn(fm[1]))
        self.adv(1.2, FadeTransform(ll0, ll0b))
        self.pulse(P["q0"] + [0, 1.35, 0], CYAN, r=0.9, at=0.2)
        self.adv(4.0)
        self.later(fm)

        # 5 ---- khử q0
        n5 = VGroup(mono("S → F : ε · (0 + 10*1)* · ε", 21, GOLD), mono("= (0 + 10*1)*", 26, CYAN)).arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
        pS, pF = np.array([-3.0, 2.9, 0]), np.array([3.0, 2.9, 0])
        eSF = arrow(*ends(pS, pF), CYAN, w=3.4)
        lSF = mono("(0 + 10*1)*", 24, CYAN).move_to([0, 3.55, 0])
        self.beat("final", "Khử nốt q0: còn một cạnh S → F",
                  "Giờ khử nốt q không. Đường duy nhất từ S tới F là: epsilon, rồi lặp tuỳ ý vòng không cộng một, không sao, một, rồi epsilon. Trên mũi tên cuối cùng còn lại đúng một nhãn: không cộng một không sao một, toàn bộ trong ngoặc, lấy sao. Đó là biểu thức chính quy của ô-tô-mát ban đầu.",
                  FadeIn(n5[0]), title="Biểu thức cuối cùng")
        self.adv(1.2, *[FadeOut(m) for m in (q0, lp0, ll0b, eS0, e0F, lS0, l0F)])
        self.adv(1.2, nS.animate.move_to(pS), nF.animate.move_to(pF), accF.animate.move_to(pF))
        self.adv(1.2, Create(eSF), FadeIn(lSF))
        self.pen([pS + [0.4, 0, 0], pF - [0.4, 0, 0]], 2.0, CYAN, pulse_end=True, pulse_r=0.7)
        self.adv(2.0, FadeIn(n5[1]))
        self.orbit_box(n5[1], CYAN, pad=0.25, period=5.0)
        self.adv(4.0)
        self.later(n5, nS, nF, accF, eSF, lSF)

        # 6 ---- kiểm tra bằng mắt
        words = [("1001", [(0, 4, PEACH, "10*1")], "2 bit 1 ✓"),
                 ("0110", [(0, 1, CYAN, "0"), (1, 3, PEACH, "10*1"), (3, 4, CYAN, "0")], "2 bit 1 ✓"),
                 ("100", [], "1 bit 1: lẻ ✗")]
        rows = VGroup()
        brk = VGroup()
        for i, (w, bl, verdict) in enumerate(words):
            y = 4.4 - 1.35 * i
            cs = VGroup(*[cell(ch, [-3.2 + 0.7 * j, y, 0], w=0.62, h=0.62, color=SOFT, size=24) for j, ch in enumerate(w)])
            rows.add(cs)
            for (a, b, col, lb) in bl:
                x0 = -3.2 + 0.7 * a - 0.34
                x1 = -3.2 + 0.7 * (b - 1) + 0.34
                brk.add(Line([x0, y - 0.45, 0], [x1, y - 0.45, 0], color=col, stroke_width=4))
                brk.add(mono(lb, 15, col).move_to([(x0 + x1) / 2, y - 0.75, 0]))
            brk.add(txt(verdict, 20, WARN if "✗" in verdict else LIME).move_to([1.6, y, 0]))
        n6 = txt("regex (0+10*1)* khớp đúng các chuỗi có số bit 1 chẵn", 20, GOLD).move_to([0, 0.4, 0])
        self.beat("check", "Thử vài chuỗi: regex và DFA phải đồng ý",
                  "Kiểm tra bằng mắt. Chuỗi một không không một: một khối một, không sao, một, hai bit một, khớp. Chuỗi không một một không: tách thành không, một một, không, cũng khớp. Chuỗi một không không chỉ có một bit một, không tách được, và đúng là ô-tô-mát từ chối.",
                  title="Kiểm tra bằng ví dụ")
        for i in range(3):
            self.adv(0.6, *[FadeIn(c) for c in rows[i]])
        self.pen([[-3.5, 4.4, 0], [-0.7, 4.4, 0]], 1.4, PEACH, lit=False, pulse_end=True)
        self.adv(1.6, FadeIn(brk[0:3]))
        self.pen([[-3.5, 3.05, 0], [-0.7, 3.05, 0]], 1.4, CYAN, lit=False, pulse_end=True)
        self.adv(1.6, FadeIn(brk[3:10]))
        self.pen([[-3.5, 1.7, 0], [-1.2, 1.7, 0]], 1.4, WARN, lit=False, pulse_end=True)
        self.adv(1.6, FadeIn(brk[10:]))
        self.adv(1.0, FadeIn(n6))
        self.later(rows, brk, n6)

        # 7 ---- Thompson (chiều thuận)
        def mini(kind, y):
            g = VGroup()
            a = Circle(radius=0.2, stroke_color=SOFT, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to([-0.6, y, 0])
            if kind == "union":
                b1, b2 = blk("a", [0.9, y + 0.4, 0], CYAN, w=0.8, h=0.5, size=20), blk("b", [0.9, y - 0.4, 0], PEACH, w=0.8, h=0.5, size=20)
                z = Circle(radius=0.2, stroke_color=LIME, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to([2.4, y, 0])
                g.add(a, b1, b2, z, arrow(a.get_center() + [0.18, 0.08, 0], b1.get_left(), DIM, 0.15, 2.2), arrow(a.get_center() + [0.18, -0.08, 0], b2.get_left(), DIM, 0.15, 2.2),
                      arrow(b1.get_right(), z.get_center() + [-0.18, 0.08, 0], DIM, 0.15, 2.2), arrow(b2.get_right(), z.get_center() + [-0.18, -0.08, 0], DIM, 0.15, 2.2))
            elif kind == "concat":
                b1, b2 = blk("a", [0.5, y, 0], CYAN, w=0.8, h=0.5, size=20), blk("b", [1.7, y, 0], PEACH, w=0.8, h=0.5, size=20)
                z = Circle(radius=0.2, stroke_color=LIME, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to([2.8, y, 0])
                g.add(a, b1, b2, z, arrow(a.get_center() + [0.2, 0, 0], b1.get_left(), DIM, 0.15, 2.2), arrow(b1.get_right(), b2.get_left(), DIM, 0.15, 2.2),
                      arrow(b2.get_right(), z.get_center() + [-0.2, 0, 0], DIM, 0.15, 2.2))
            else:
                b1 = blk("a", [1.0, y, 0], CYAN, w=0.8, h=0.5, size=20)
                z = Circle(radius=0.2, stroke_color=LIME, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to([2.6, y, 0])
                back = ArcBetweenPoints(b1.get_top() + [0.1, 0, 0], b1.get_top() + [-0.1, 0, 0], angle=-PI * 0.95, stroke_width=2.2, color=GOLD).add_tip(tip_length=0.15)
                skip = ArcBetweenPoints(a.get_center() + [0, -0.2, 0], z.get_center() + [0, -0.2, 0], angle=PI * 0.55, stroke_width=2.2, color=GOLD).add_tip(tip_length=0.15)
                g.add(a, b1, z, arrow(a.get_center() + [0.2, 0, 0], b1.get_left(), DIM, 0.15, 2.2), arrow(b1.get_right(), z.get_center() + [-0.2, 0, 0], DIM, 0.15, 2.2), back, skip)
            return g
        m1, m2, m3 = mini("union", 4.4), mini("concat", 3.0), mini("star", 1.7)
        k1, k2, k3 = mono("a + b", 22, CYAN).move_to([-3.4, 4.4, 0]), mono("a · b", 22, PEACH).move_to([-3.4, 3.0, 0]), mono("a*", 22, GOLD).move_to([-3.4, 1.7, 0])
        n7 = txt("mỗi khối: đúng một cửa vào, một cửa ra, nối bằng cung ε", 19, INK).move_to([0, 0.2, 0])
        self.beat("thompson", "Chiều thuận: Thompson ghép khối bằng cung ε",
                  "Chiều ngược lại dễ hơn nhiều: dựng Thompson. Mỗi biểu thức con là một khối có đúng một cửa vào và một cửa ra. Phép cộng thì rẽ hai nhánh rồi nhập lại. Phép nối thì xếp hai khối liên tiếp. Phép sao thì thêm một đường quay lại và một đường nhảy qua. Chỉ cần cung epsilon là đủ ghép mọi thứ.",
                  title="Thompson: regex → ε-NFA")
        for m, k, c in ((m1, k1, CYAN), (m2, k2, PEACH), (m3, k3, GOLD)):
            self.adv(1.2, FadeIn(m), FadeIn(k))
            self.pen([m[0].get_center(), m[-1].get_center() if False else m[3].get_center()], 2.6, c, lit=False, pulse_end=True, pulse_r=0.5)
            self.adv(2.8)
        self.adv(1.0, FadeIn(n7))
        self.later(m1, m2, m3, k1, k2, k3, n7)

        # 8 ---- thứ tự khử
        bars = VGroup(Rectangle(width=9 * 0.33, height=0.5, stroke_width=0, fill_color=LIME, fill_opacity=0.85).move_to([-3.6, 4.0, 0], aligned_edge=LEFT),
                      Rectangle(width=18 * 0.33, height=0.5, stroke_width=0, fill_color=WARN, fill_opacity=0.85).move_to([-3.6, 2.4, 0], aligned_edge=LEFT))
        t1 = VGroup(txt("khử q1 trước", 19, LIME), mono("(0+10*1)*", 22, INK)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-3.6, 4.75, 0], aligned_edge=LEFT)
        t2 = VGroup(txt("khử q0 trước", 19, WARN), mono("0*+0*1(0+10*1)*10*", 19, INK)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-3.6, 3.15, 0], aligned_edge=LEFT)
        c1, c2 = mono("9 ký hiệu", 20, LIME).next_to(bars[0], RIGHT, buff=0.2), mono("18 ký hiệu", 20, WARN).next_to(bars[1], RIGHT, buff=0.2)
        n8 = VGroup(txt("hai biểu thức khác dạng nhưng cùng ngôn ngữ", 20, INK), txt("khử trạng thái ít cạnh trước thường cho regex gọn hơn", 19, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.5, 0])
        self.beat("order", "Thứ tự khử khác nhau: regex khác dạng",
                  "Thứ tự khử ảnh hưởng độ dài. Nếu khử q một trước, ta được biểu thức chín ký hiệu. Nếu khử q không trước, ta vẫn ra một biểu thức đúng, nhưng dài gấp đôi, mười tám ký hiệu. Hai biểu thức khác dạng nhưng cùng ngôn ngữ. Mẹo thực hành: khử trạng thái có ít mũi tên trước.",
                  title="Thứ tự khử")
        self.adv(1.0, FadeIn(t1))
        self.pen([bars[0].get_left(), bars[0].get_right()], 1.8, LIME, lit=False, pulse_end=True, pulse_r=0.3)
        self.adv(1.8, GrowFromEdge(bars[0], LEFT))
        self.adv(0.6, FadeIn(c1))
        self.adv(0.8, FadeIn(t2))
        self.pen([bars[1].get_left(), bars[1].get_right()], 3.2, WARN, lit=False, pulse_end=True, pulse_r=0.3)
        self.adv(3.2, GrowFromEdge(bars[1], LEFT))
        self.adv(0.6, FadeIn(c2))
        self.adv(1.0, FadeIn(n8))
        self.orbit_box(n8, GOLD, pad=0.2, period=6.0)
        self.adv(2.0)
        self.later(bars, t1, t2, c1, c2, n8)

        # 9 ---- vòng tròn khép kín
        tn2 = {k: blk(tl[k][0], tp[k], tl[k][1], w=1.7, h=0.7, size=24) for k in tp}
        arcs = [("re", "nfa", "Thompson", CYAN), ("nfa", "dfa", "Subset", PEACH), ("dfa", "re", "Khử trạng thái", LIME)]
        ar = []
        lbs = []
        for a, b, lb, col in arcs:
            s, e = ends(tp[a], tp[b], 0.65)
            ar.append(arrow(s, e, col, w=3.2))
            mid = (s + e) / 2
            off = {"Thompson": [-0.95, 0.3, 0], "Subset": [0, -0.45, 0], "Khử trạng thái": [1.15, 0.3, 0]}[lb]
            lbs.append(txt(lb, 18, col).move_to(mid + np.array(off)))
        n9 = txt("đi vòng một lượt: Regex → ε-NFA → DFA → Regex", 20, INK).move_to([0, 0.4, 0])
        self.beat("cycle", "Vòng tròn khép kín: ba dạng tương đương",
                  "Ghép lại thành vòng tròn. Từ biểu thức chính quy, Thompson cho ra ε-NFA. Từ ε-NFA, xây dựng tập con cho ra DFA. Từ DFA, khử trạng thái trả về biểu thức chính quy. Đi hết một vòng là xong chứng minh Kleene. Vì thế muốn chứng minh một ngôn ngữ chính quy, bạn cứ chọn dạng tiện nhất.",
                  title="Chứng minh Kleene khép vòng", *[FadeIn(n) for n in tn2.values()])
        pts = []
        for (a, b, lb, col), A, L in zip(arcs, ar, lbs):
            self.adv(0.8, Create(A), FadeIn(L))
            s, e = ends(tp[a], tp[b], 0.65)
            self.pen([s, e], 1.6, col, lit=True, pulse_end=True, pulse_r=0.6)
            self.adv(2.4)
        self.adv(1.0, FadeIn(n9))
        self.orbit_box(n9, GOLD, pad=0.2, period=6.0)
        self.adv(2.0)
        self.later(*tn2.values(), *ar, *lbs, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("regex = NFA = DFA: cùng một lớp ngôn ngữ chính quy", 20, CYAN),
                   txt("Thompson: ghép khối bằng cung ε", 20, LIME),
                   txt("Khử trạng thái: Rij + Rik · Rkk* · Rkj", 20, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Đổi trạng thái cuối thành q1:", 21, INK),
                    txt("DFA chấp nhận số bit 1 LẺ. Regex là gì?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: biểu thức chính quy, NFA và DFA là ba cách viết của cùng một lớp ngôn ngữ. Thompson đi từ biểu thức sang ô-tô-mát, khử trạng thái đi ngược lại. Đố bạn: nếu đổi trạng thái chấp nhận thành q một, ô-tô-mát nhận chuỗi có số bit một lẻ. Hãy khử trạng thái để tìm biểu thức chính quy.",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
