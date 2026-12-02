"""Reel 9:16 - Walk, trail, path, cycle, liên thông và kiểm tra DAG bằng Kahn trên 5 tác vụ (12-03)."""
from glow_reel import *  # noqa: F401,F403

P = {"A": np.array([-2.7, 3.8, 0]), "B": np.array([-0.9, 4.8, 0]), "C": np.array([-0.9, 2.8, 0]),
     "D": np.array([0.9, 3.8, 0]), "E": np.array([2.7, 3.8, 0])}
E = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]


def ends(u, v, r=0.38):
    pa, pb = P[u], P[v]
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def route(seq):
    pts = []
    for u, v in zip(seq, seq[1:]):
        a, b = ends(u, v)
        pts += [a, b]
    return pts


class PathsDag(GlowReel):
    REEL_TITLE = "Đi lòng vòng hay đi thẳng?"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel walk, trail, path, liên thông và DAG (12-03)."

    def indeg_labels(self, deg, col=SOFT):
        return VGroup(*[mono(str(deg[k]), 20, LIME if deg[k] == 0 else col).move_to(P[k] + UP * 0.5 + RIGHT * 0.45)
                        for k in P])

    def construct(self):
        self.setup_reel()
        nodes = {k: node(k, p, CYAN, r=0.36, size=24) for k, p in P.items()}
        ng = VGroup(*nodes.values())
        lines = {e: Line(*ends(*e), color=SOFT, stroke_width=2.5) for e in E}
        lg = VGroup(*lines.values())

        # 1 ---- hook
        q = VGroup(txt("5 tác vụ build, cạnh = phụ thuộc", 24, INK),
                   txt("Chạy theo thứ tự nào? Có bị kẹt vòng không?", 24, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("hook", "5 tác vụ phần mềm và các phụ thuộc",
                  "Năm tác vụ trong một dự án phần mềm: A, B, C, D, E. Mũi tên nghĩa là phải làm xong cái này mới làm được cái kia. Câu hỏi: chạy build theo thứ tự nào, và liệu có bị kẹt trong một vòng phụ thuộc không?",
                  FadeIn(ng, lag_ratio=0.2))
        for k, e in enumerate(E):
            self.pen(list(ends(*e)), 0.8, spectral_n(k, 5), lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(0.9, Create(lines[e]))
        self.adv(0.7, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.later(q)

        # 2 ---- walk
        s2 = mono("A–B–D–C–A–B", 28, PEACH).move_to([0, 1.2, 0])
        n2 = txt("lặp lại cạnh A–B → chỉ là walk", 24, WARN).move_to([0, 0.3, 0])
        self.beat("walk", "Walk: đi tự do, được lặp cả đỉnh lẫn cạnh",
                  "Tạm quên chiều mũi tên. Đi A, B, D, C, quay về A rồi lại sang B. Hành trình này đi lại cạnh A B hai lần. Đi lặp cạnh vẫn được phép, nhưng nó chỉ là một walk, tức một cuộc dạo chơi tự do.",
                  FadeIn(s2), title="Walk")
        self.pen(route("ABDCAB"), 6.0, PEACH, trail=0.8, width=3.6)
        self.adv(6.2)
        self.pulse((P["A"] + P["B"]) / 2, WARN, r=0.7)
        self.adv(0.4, lines[("A", "B")].animate.set_color(WARN))
        self.adv(0.6, FadeIn(n2))
        self.later(s2, n2)

        # 3 ---- cycle
        s3 = mono("A–B–D–C–A", 28, LIME).move_to([0, 1.2, 0])
        n3 = txt("không lặp cạnh, về lại điểm đầu → chu trình", 24, LIME).move_to([0, 0.3, 0])
        self.beat("cycle", "Trail không lặp cạnh; khép kín thành chu trình",
                  "Bỏ bước cuối: A, B, D, C rồi về A. Không cạnh nào bị đi hai lần, nên đây là một trail. Và vì quay lại đúng điểm xuất phát mà không lặp đỉnh nào khác, ta gọi nó là một chu trình độ dài bốn.",
                  FadeIn(s3), lines[("A", "B")].animate.set_color(SOFT), title="Trail và chu trình")
        self.pen(route("ABDCA"), 5.0, LIME, trail=0.8, width=3.6, pulse_end=True)
        self.adv(5.4)
        self.adv(0.6, FadeIn(n3))
        self.orbit(route("ABDCA"), 5.0, LIME)
        self.later(s3, n3)

        # 4 ---- path
        s4 = mono("A–B–D–E", 28, GOLD).move_to([0, 1.2, 0])
        boxes = VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=0.2, color=c, stroke_width=2.5)
                         for w, h, c in [(6.6, 2.2, PEACH), (4.6, 1.5, LIME), (2.6, 0.8, GOLD)]])
        for b, h in zip(boxes, (2.5, 1.65, 0.7)):
            b.stretch_to_fit_height(h).move_to([0, -0.8, 0])
        bl = VGroup(txt("walk", 20, PEACH).move_to([0, boxes[0].get_top()[1] - 0.22, 0]),
                    txt("trail", 20, LIME).move_to([0, boxes[1].get_top()[1] - 0.22, 0]),
                    txt("path", 20, GOLD).move_to(boxes[2].get_center()))
        self.beat("path", "Path: không lặp đỉnh nào",
                  "Còn A, B, D, E thì không đi qua đỉnh nào hai lần. Đó là một path, đường đi đơn, độ dài ba. Mỗi path là một trail, mỗi trail là một walk, nhưng chiều ngược lại thì không đúng.",
                  FadeIn(s4), title="Path")
        self.pen(route("ABDE"), 3.6, GOLD, trail=0.8, width=3.6, pulse_end=True)
        self.adv(3.8)
        for k in range(3):
            self.adv(0.7, Create(boxes[k]), FadeIn(bl[k]))
        self.later(s4, boxes, bl)

        # 5 ---- liên thông
        n5 = txt("1 thành phần liên thông", 24, LIME).move_to([0, 1.0, 0])
        n5b = txt("xóa cạnh D–E → E bị cô lập: 2 thành phần", 24, WARN).move_to([0, 1.0, 0])
        self.beat("conn", "Liên thông: từ đỉnh nào cũng đi tới mọi đỉnh",
                  "Đồ thị liên thông khi từ một đỉnh ta loang ra tới được mọi đỉnh. Loang từ A: B và C, rồi D, rồi E. Tất cả cùng một màu, một thành phần liên thông. Xóa cạnh D E, đỉnh E bị tách riêng: hai thành phần.",
                  title="Liên thông")
        for wave in [["A"], ["B", "C"], ["D"], ["E"]]:
            for k in wave:
                self.pulse(P[k], LIME, r=0.7)
            self.adv(0.9, *[nodes[k][0].animate.set_stroke(LIME) for k in wave])
        self.adv(0.5, FadeIn(n5))
        self.adv(1.5)
        self.pulse((P["D"] + P["E"]) / 2, WARN, r=0.7)
        self.adv(0.8, lines[("D", "E")].animate.set_opacity(0.15), nodes["E"][0].animate.set_stroke(WARN),
                 FadeTransform(n5, n5b))
        self.adv(3.0)
        self.adv(0.8, lines[("D", "E")].animate.set_opacity(1), nodes["E"][0].animate.set_stroke(LIME))
        self.later(n5b)

        # 6 ---- có hướng, bậc vào
        arrows = {e: Arrow(*ends(*e), buff=0, color=SOFT, stroke_width=3, max_tip_length_to_length_ratio=0.14) for e in E}
        ag = VGroup(*arrows.values())
        deg = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 1}
        dl = self.indeg_labels(deg)
        n6 = txt("số nhỏ = bậc vào (số việc phải chờ)", 22, SOFT).move_to([0, 1.0, 0])
        self.beat("indeg", "Có hướng: đếm bậc vào của mỗi tác vụ",
                  "Giờ trả lại chiều mũi tên. Với mỗi tác vụ, đếm số mũi tên đi vào nó, gọi là bậc vào: số việc nó phải chờ. A bằng 0, B và C bằng 1, D bằng 2, E bằng 1. Ai có bậc vào bằng 0 thì chạy được ngay.",
                  ReplacementTransform(lg, ag), *[nodes[k][0].animate.set_stroke(CYAN) for k in P], title="Bậc vào")
        for k in P:
            ins = [e for e in E if e[1] == k]
            for e in ins:
                self.pen(list(ends(*e)), 0.6, PEACH, lit=False)
            self.adv(0.8)
            self.pulse(P[k], LIME if deg[k] == 0 else PEACH, r=0.55)
            self.adv(0.5, FadeIn(dl[list(P).index(k)], scale=0.6))
        self.adv(0.6, FadeIn(n6))
        self.later(n6)

        # 7-8 ---- Kahn
        order = []
        outrow = VGroup()
        cur = dict(deg)

        def take(k, beat_col):
            nonlocal dl
            self.pulse(P[k], beat_col, r=0.8)
            self.adv(0.6, nodes[k][0].animate.set_fill(beat_col, 0.35))
            outs = [e for e in E if e[0] == k]
            for e in outs:
                self.pen(list(ends(*e)), 0.7, beat_col, lit=False, pulse_end=True, pulse_r=0.4)
                cur[e[1]] -= 1
            self.adv(0.9, *[arrows[e].animate.set_opacity(0.15) for e in outs])
            nd = self.indeg_labels(cur)
            self.adv(0.5, Transform(dl, nd))
            c = cell(k, [-2.4 + 1.2 * len(order), 0.6, 0], w=0.8, h=0.7, color=beat_col, size=26)
            order.append(k)
            outrow.add(c)
            self.adv(0.6, FadeIn(c, shift=DOWN * 0.3))

        lab7 = txt("thứ tự build:", 22, SOFT).move_to([0, 1.5, 0])
        self.beat("kahn1", "Thuật toán Kahn: lấy dần đỉnh có bậc vào 0",
                  "Thuật toán Kahn: lấy một đỉnh có bậc vào bằng 0, đưa ra hàng chờ build, rồi xóa các mũi tên đi ra từ nó. Lấy A, bậc vào của B và C tụt về 0. Lấy tiếp B, rồi C, bậc vào của D giảm từ 2 xuống 0.",
                  FadeIn(lab7), title="Thuật toán Kahn")
        for k in "ABC":
            take(k, GOLD)
            self.adv(0.6)
        self.later()

        n8 = txt("5/5 đỉnh được xếp → không có chu trình: DAG", 24, LIME).move_to([0, -0.6, 0])
        self.beat("kahn2", "Xếp được 5/5 đỉnh: đồ thị là DAG",
                  "Lấy D, bậc vào của E về 0, cuối cùng lấy E. Cả năm đỉnh đều được xếp: A, B, C, D, E. Xếp hết được nghĩa là không có chu trình có hướng nào. Đồ thị là một DAG và build chạy được trơn tru.",
                  title="Thuật toán Kahn")
        for k in "DE":
            take(k, GOLD)
            self.adv(0.8)
        self.pen(rect_points(outrow, 0.2), 3.0, LIME, trail=0.6)
        self.adv(3.2, FadeIn(n8))
        self.later(n8, outrow, lab7, dl)

        # 9 ---- cạnh ngược E -> B
        back = CurvedArrow(P["E"] + UP * 0.38, P["B"] + RIGHT * 0.38, angle=PI / 3, color=WARN, stroke_width=3)
        cur = dict(deg)
        cur["B"] = 2
        dl9 = self.indeg_labels(cur)
        scc = Ellipse(width=4.6, height=2.4, color=WARN, stroke_width=2.5).move_to((P["B"] + P["D"] + P["E"]) / 3 + UP * 0.2)
        n9 = VGroup(txt("Kahn lấy A, C rồi kẹt: B, D, E đều còn phải chờ", 22, WARN),
                    txt("{B, D, E} = thành phần liên thông mạnh", 22, INK)).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        self.beat("cycle_dir", "Thêm cạnh E → B: vòng phụ thuộc, build kẹt",
                  "Giờ thêm đúng một mũi tên ngược, từ E về B. Xuất hiện vòng B sang D sang E rồi về B. Kahn lấy được A và C, sau đó kẹt: B, D, E đều đang chờ nhau. Ba đỉnh này gộp thành một thành phần liên thông mạnh.",
                  *[arrows[e].animate.set_opacity(1) for e in E], *[nodes[k][0].animate.set_fill(CELL, 1) for k in P],
                  FadeIn(dl9), title="Một cạnh phá hỏng tất cả")
        self.adv(0.8, Create(back))
        arc = ArcBetweenPoints(P["E"] + UP * 0.38, P["B"] + RIGHT * 0.38, angle=PI / 3)
        cyc = route("BDE") + [arc.point_from_proportion(u) for u in np.linspace(0, 1, 24)]
        self.pen(cyc, 3.0, WARN, trail=0.8)
        self.adv(3.2)
        self.orbit(cyc, 3.5, WARN)
        self.adv(0.8, Create(scc))
        self.adv(0.7, FadeIn(n9))
        self.later(n9, scc, back, dl9, ag, ng)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("path ⊂ trail ⊂ walk", 26, GOLD),
                   txt("Kahn xếp được hết V đỉnh ⇔ DAG", 26, LIME),
                   txt("chu trình có hướng ⇒ SCC, không có thứ tự build", 22, WARN)).arrange(DOWN, buff=0.3).move_to([0, 4.0, 0])
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Bỏ cạnh E → B, thêm cạnh D → A.", 24, INK),
                   txt("Còn là DAG không? SCC gồm những đỉnh nào?", 24, INK)).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: path nằm trong trail, trail nằm trong walk; và Kahn xếp được hết các đỉnh khi và chỉ khi đồ thị là DAG. Đố bạn: bỏ cạnh E về B, thêm cạnh D về A. Đồ thị còn là DAG không, và thành phần liên thông mạnh gồm những đỉnh nào?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(q))
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
