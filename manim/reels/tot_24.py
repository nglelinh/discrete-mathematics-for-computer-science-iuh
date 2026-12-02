"""Reel 9:16 - Tree-of-Thoughts trên Game of 24 (4, 9, 10, 13): sinh nhánh, cắt tỉa, BFS beam, DFS quay lui (16-05)."""
from glow_reel import *  # noqa: F401,F403


def box(label, pos, col=SOFT, w=2.1, size=20):
    r = RoundedRectangle(width=w, height=0.62, corner_radius=0.12, stroke_color=col, stroke_width=2.2, fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, mono(label, size, INK).move_to(pos))


class Tot24(GlowReel):
    REEL_TITLE = "Suy nghĩ theo hình cây"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Tree-of-Thoughts và Game of 24 (16-05)."

    def construct(self):
        self.setup_reel()
        R = np.array([0, 4.9, 0])
        PA, PB, PC = np.array([-2.5, 3.6, 0]), np.array([0, 3.6, 0]), np.array([2.5, 3.6, 0])
        root = box("4  9  10  13", R, GOLD, w=2.6, size=22)
        rc = root.copy().move_to([0, 4.9, 0])

        # 1 ---- hook
        cards = VGroup(*[cell(v, [-1.8 + 1.2 * i, 3.4, 0], w=0.95, h=1.2, color=GOLD, size=32) for i, v in enumerate([4, 9, 10, 13])])
        q = VGroup(txt("Dùng + − × ÷ và mỗi số đúng một lần,", 23, INK), txt("làm sao ra 24?", 26, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 1.4, 0])
        self.beat("hook", "Game of 24: bốn số, bốn phép tính",
                  "Trò chơi 24: cho bốn số 4, 9, 10, 13. Dùng cộng, trừ, nhân, chia, mỗi số đúng một lần, sao cho kết quả bằng 24. Bạn thử nghĩ vài giây đi. Rồi xem một mô hình ngôn ngữ giải bài này thế nào.",
                  FadeIn(cards, lag_ratio=0.2))
        for k in range(4):
            self.pulse(cards[k].get_center(), GOLD, r=0.7, at=0.3 * k)
        self.adv(1.6, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(2.0)
        self.later(q)

        # 2 ---- chuỗi suy nghĩ
        chain = VGroup(box("13 × 10 = 130", [0, 3.8, 0], SOFT), box("130 − 9 = 121", [0, 2.7, 0], SOFT), box("121 ÷ 4 = 30,25", [0, 1.6, 0], WARN))
        arr = VGroup(*[Arrow(chain[k].get_bottom(), chain[k + 1].get_top(), buff=0.05, color=DIM, stroke_width=2.5) for k in range(2)])
        n2 = txt("chuỗi suy nghĩ thẳng một mạch: sai từ bước đầu là hỏng cả bài", 21, WARN).move_to([0, 0.5, 0])
        self.beat("cot", "Chuỗi suy nghĩ: đi một mạch, không quay đầu",
                  "Cách thường gặp là chuỗi suy nghĩ: viết từng bước một mạch từ trên xuống. 13 nhân 10 bằng 130, trừ 9 được 121, chia 4 ra ba mươi phẩy hai lăm. Sai rồi, nhưng mô hình không có cách quay lại. Bước đầu đã đi lạc thì cả bài hỏng.",
                  ReplacementTransform(cards, rc), title="Chuỗi suy nghĩ")
        for k in range(3):
            if k:
                self.adv(0.5, GrowArrow(arr[k - 1]))
            self.pen([chain[k].get_left() + LEFT * 0.1, chain[k].get_right() + RIGHT * 0.1], 0.9, WARN if k == 2 else SOFT, lit=False)
            self.adv(1.2, FadeIn(chain[k], shift=DOWN * 0.2))
        self.pulse(chain[2].get_center(), WARN, r=1.0)
        self.adv(0.7, FadeIn(n2))
        self.later(chain, arr, n2)

        # 3 ---- sinh nhánh
        A = box("13−9=4 → 4 4 10", PA, LIME, w=2.4, size=18)
        B = box("4×9=36 → 10 13 36", PB, GOLD, w=2.4, size=18)
        C = box("13×10 → 4 9 130", PC, WARN, w=2.4, size=18)
        A[0].stretch_to_fit_width(2.3); B[0].stretch_to_fit_width(2.3); C[0].stretch_to_fit_width(2.3)
        for g, p in ((A, PA), (B, PB), (C, PC)):
            g.move_to(p)
        ev = VGroup(txt("khả thi", 18, LIME).next_to(A, DOWN, buff=0.12), txt("tạm được", 18, GOLD).next_to(B, DOWN, buff=0.12),
                    txt("quá lớn", 18, WARN).next_to(C, DOWN, buff=0.12))
        e1 = VGroup(*[Line(R + DOWN * 0.32, g.get_top(), color=DIM, stroke_width=2) for g in (A, B, C)])
        self.beat("expand", "Cây suy nghĩ: mỗi nút là một bước, sinh nhiều nhánh",
                  "Cây suy nghĩ làm khác: từ trạng thái gốc, mô hình đề xuất vài bước khả dĩ, mỗi bước là một nhánh. Nhánh A: 13 trừ 9 bằng 4, còn 4, 4, 10. Nhánh B: 4 nhân 9 bằng 36. Nhánh C: 13 nhân 10 bằng 130. Rồi chính mô hình chấm điểm từng nhánh.",
                  FadeIn(root), title="Cây suy nghĩ")
        for k, g in enumerate((A, B, C)):
            self.pen([R + DOWN * 0.32, g.get_top()], 0.8, [LIME, GOLD, WARN][k], lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(0.9, Create(e1[k]))
            self.adv(0.7, FadeIn(g))
        for k in range(3):
            self.adv(0.6, FadeIn(ev[k]))
        self.later()

        # 4 ---- cắt tỉa + mở rộng A
        A2 = box("10−4=6 → 4 6", PA + DOWN * 1.5, LIME, w=2.3, size=18)
        A3 = box("4×6 = 24 ✓", PA + DOWN * 3.0, LIME, w=2.3, size=20)
        e2 = Line(A.get_bottom() + DOWN * 0.3, A2.get_top(), color=DIM, stroke_width=2)
        e3 = Line(A2.get_bottom(), A3.get_top(), color=DIM, stroke_width=2)
        sol = mono("(10 − (13 − 9)) × 4 = 24", 24, GOLD).move_to([0.6, 0.2, 0])
        self.beat("prune", "Cắt nhánh vô vọng, đào sâu nhánh hứa hẹn",
                  "Nhánh C còn số 130, quá lớn, cắt bỏ ngay, khỏi tốn công. Đào sâu nhánh A: từ 4, 4, 10, lấy 10 trừ 4 bằng 6, còn 4 và 6. Rồi 4 nhân 6 bằng 24. Tìm ra lời giải: 10 trừ cho 13 trừ 9, tất cả nhân 4.",
                  title="Cắt tỉa và đào sâu")
        self.pulse(C.get_center(), WARN, r=1.0)
        cross = Cross(C, stroke_color=WARN, stroke_width=4)
        self.adv(0.8, Create(cross))
        self.adv(0.6, VGroup(C, cross, ev[2], e1[2]).animate.set_opacity(0.25))
        self.pen([A.get_bottom() + DOWN * 0.3, A2.get_top()], 0.9, LIME, lit=False, pulse_end=True)
        self.adv(1.0, Create(e2))
        self.adv(0.7, FadeIn(A2))
        self.pen([A2.get_bottom(), A3.get_top()], 0.9, LIME, lit=False, pulse_end=True)
        self.adv(1.0, Create(e3))
        self.adv(0.7, FadeIn(A3))
        self.pulse(A3.get_center(), GOLD, r=1.0)
        self.pen([R, A.get_center(), A2.get_center(), A3.get_center()], 2.0, GOLD, trail=0.7)
        self.adv(2.0)
        self.adv(0.6, FadeIn(sol))
        self.later(root, rc, A, B, C, cross, ev, e1, A2, A3, e2, e3, sol)

        # 5 ---- bùng nổ tổ hợp
        lv = [("gốc", 1), ("tầng 1", 36), ("tầng 2", 648), ("tầng 3", 3888)]
        bars, labs = VGroup(), VGroup()
        for k, (nm, n) in enumerate(lv):
            y = 4.6 - 0.9 * k
            w = 1.0 * np.log10(n) + 0.06
            bars.add(Rectangle(width=w, height=0.45, stroke_width=0, fill_color=spectral_n(k, 4), fill_opacity=0.85).move_to([-1.9, y, 0], aligned_edge=LEFT))
            labs.add(VGroup(txt(nm, 20, SOFT).move_to([-3.0, y, 0]), mono(f"{n:,}".replace(",", "."), 20, INK).next_to(bars[-1], RIGHT, buff=0.15)))
        n5 = VGroup(mono("6 cặp × 6 phép = 36 nhánh ở tầng 1", 20, INK), txt("số nút tăng như bᵈ: phải cắt tỉa sớm", 22, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
        self.beat("explode", "Không cắt tỉa: cây nổ tung theo bᵈ",
                  "Tại sao phải cắt tỉa? Từ bốn số, chọn hai số có sáu cách, ghép bằng sáu phép tính có thứ tự: 36 nhánh. Tầng hai đã có 648 nút, tầng ba 3888 lá. Số nút tăng theo b mũ d, nên một bộ chấm điểm tốt giúp cắt nhánh chết thật sớm.",
                  title="Bùng nổ tổ hợp")
        for k in range(4):
            self.adv(0.4, FadeIn(labs[k][0]))
            self.pen([bars[k].get_left(), bars[k].get_right()], 0.9, spectral_n(k, 4), lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(0.9, GrowFromEdge(bars[k], LEFT))
            self.adv(0.4, FadeIn(labs[k][1]))
        self.adv(0.7, FadeIn(n5))
        self.later(bars, labs, n5)

        # 6 ---- BFS beam
        rng = np.random.default_rng(5)
        levels = []
        allg = VGroup()
        for d in range(4):
            n = [1, 12, 12, 12][d]
            xs = np.linspace(-3.3, 3.3, n) if n > 1 else [0.0]
            dots = VGroup(*[Dot([x, 4.8 - 1.25 * d, 0], radius=0.11, color=SOFT) for x in xs])
            levels.append(dots)
            allg.add(dots)
        kept = [[0], sorted(rng.choice(12, 3, replace=False)), sorted(rng.choice(12, 3, replace=False)), [int(rng.integers(12))]]
        edges = VGroup()
        n6 = txt("BFS kiểu beam: mỗi tầng chỉ giữ b = 3 nút điểm cao nhất", 21, LIME).move_to([0, 0.2, 0])
        self.beat("beam", "BFS beam: mở rộng cả tầng, giữ lại b nút tốt nhất",
                  "Chiến lược thứ nhất là BFS kiểu beam. Mở rộng mọi nút ở tầng hiện tại, chấm điểm tất cả, rồi chỉ giữ lại ba nút điểm cao nhất để đi tiếp. Các nút còn lại bị bỏ. Cứ thế từng tầng một cho tới đích.",
                  FadeIn(levels[0]), title="Duyệt BFS beam")
        for d in range(1, 4):
            for i in kept[d - 1]:
                for j in range(12):
                    edges.add(Line(levels[d - 1][i].get_center(), levels[d][j].get_center(), color=DIM, stroke_width=0.8, stroke_opacity=0.5))
            self.adv(1.2, FadeIn(levels[d], lag_ratio=0.05), Create(edges[-36 if d > 1 else -12:]))
            for j in kept[d]:
                self.pulse(levels[d][j].get_center(), LIME, r=0.35)
            self.adv(1.0, *[levels[d][j].animate.set_color(LIME).scale(1.5) for j in kept[d]],
                     *[levels[d][j].animate.set_opacity(0.25) for j in range(12) if j not in kept[d]])
        self.adv(0.6, FadeIn(n6))
        self.later(allg, edges, n6)

        # 7 ---- DFS quay lui
        T = {"r": np.array([0, 4.9, 0]), "B": np.array([1.6, 3.6, 0]), "A": np.array([-1.6, 3.6, 0]),
             "B1": np.array([0.8, 2.3, 0]), "B2": np.array([2.4, 2.3, 0]), "A1": np.array([-1.6, 2.3, 0]), "A2": np.array([-1.6, 1.0, 0])}
        lab7 = {"r": "4 9 10 13", "B": "10 13 36", "A": "4 4 10", "B1": "23 36", "B2": "10 49", "A1": "4 6", "A2": "24 ✓"}
        nodes7 = {k: box(lab7[k], p, LIME if k.startswith("A") else SOFT, w=1.55, size=17) for k, p in T.items()}
        ed7 = VGroup(*[Line(T[a], T[b], color=DIM, stroke_width=2).set_z_index(-2) for a, b in
                       [("r", "B"), ("r", "A"), ("B", "B1"), ("B", "B2"), ("A", "A1"), ("A1", "A2")]])
        n7 = txt("DFS: đào sâu, gặp ngõ cụt thì quay lui", 22, GOLD).move_to([0, 0.0, 0])
        self.beat("dfs", "DFS quay lui: đào sâu một nhánh, ngõ cụt thì lùi lại",
                  "Chiến lược thứ hai là DFS có quay lui. Đào sâu nhánh B trước: 13 cộng 10 được 23, còn 23 và 36, không ra 24, lùi lại. Thử 36 cộng 13 bằng 49, còn 10 và 49, cũng ngõ cụt, lùi về gốc. Sang nhánh A thì tìm ra 24.",
                  FadeIn(ed7), *[FadeIn(nodes7[k]) for k in T], title="Duyệt DFS quay lui")
        path = [T["r"], T["B"], T["B1"], T["B"], T["B2"], T["B"], T["r"], T["A"], T["A1"], T["A2"]]
        self.pen(path, 9.0, GOLD, trail=0.8)
        for t_, k in [(2.0, "B1"), (2.0, "B2")]:
            self.adv(t_)
            self.pulse(T[k], WARN, r=0.6)
            self.adv(0.3, nodes7[k][0].animate.set_stroke(WARN))
        self.adv(4.4)
        self.pulse(T["A2"], GOLD, r=0.9)
        self.adv(0.6, FadeIn(n7))
        self.later(ed7, n7, *nodes7.values())

        # 8 ---- bộ chấm điểm
        rows = [("4 6", "chắc chắn", LIME), ("4 4 10", "có thể", GOLD), ("10 13 36", "có thể", GOLD), ("4 9 130", "không thể", WARN)]
        rg = VGroup(*[VGroup(box(a, [-1.4, 4.4 - 0.9 * k, 0], c, w=2.0, size=20), txt(b, 22, c).move_to([1.6, 4.4 - 0.9 * k, 0]))
                      for k, (a, b, c) in enumerate(rows)])
        n8 = txt("mô hình tự đánh giá mỗi trạng thái: còn với tới 24 không?", 21, SOFT).move_to([0, 0.6, 0])
        self.beat("eval", "Bộ chấm điểm: chắc chắn, có thể, hay không thể",
                  "Linh hồn của cây suy nghĩ là bộ chấm điểm. Với mỗi trạng thái, mô hình tự hỏi: từ đây còn với tới 24 không? 4 và 6: chắc chắn được. 4, 4, 10: có thể. 4, 9, 130: không thể, cắt. Đây chính là hàm lượng giá heuristic.",
                  title="Hàm đánh giá")
        for k in range(4):
            self.adv(0.6, FadeIn(rg[k][0]))
            self.pen([rg[k][0].get_right(), rg[k][1].get_left()], 0.6, rows[k][2], lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(0.9, FadeIn(rg[k][1]))
        self.adv(0.6, FadeIn(n8))
        self.later(rg, n8)

        # 9 ---- kết quả
        b1 = Rectangle(width=0.04 * 4 + 0.02, height=0.6, stroke_width=0, fill_color=WARN, fill_opacity=0.85).move_to([-2.2, 4.0, 0], aligned_edge=LEFT)
        b2 = Rectangle(width=0.06 * 74, height=0.6, stroke_width=0, fill_color=LIME, fill_opacity=0.85).move_to([-2.2, 2.8, 0], aligned_edge=LEFT)
        l9 = VGroup(txt("chuỗi suy nghĩ", 20, WARN).move_to([-3.0, 4.0, 0]), txt("cây suy nghĩ", 20, LIME).move_to([-3.0, 2.8, 0]))
        p9 = VGroup(mono("4%", 22, WARN).next_to(b1, RIGHT, buff=0.15), mono("74%", 22, LIME).next_to(b2, RIGHT, buff=0.15))
        n9 = VGroup(txt("GPT-4 trên Game of 24 (Yao và cộng sự, NeurIPS 2023)", 18, SOFT),
                    txt("cho thêm thời gian tìm kiếm lúc suy luận → giải được bài khó hơn", 21, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 1.3, 0])
        self.beat("results", "Kết quả: 4% thành 74% chỉ nhờ tìm kiếm trên cây",
                  "Kết quả trong bài báo năm 2023: trên trò chơi 24, GPT 4 dùng chuỗi suy nghĩ chỉ giải đúng 4 phần trăm. Dùng cây suy nghĩ, giữ năm nhánh mỗi tầng, tỉ lệ vọt lên 74 phần trăm. Cùng một mô hình, chỉ khác ở thuật toán duyệt cây của chương 16.",
                  FadeIn(l9), title="Kết quả")
        self.adv(1.0, GrowFromEdge(b1, LEFT), FadeIn(p9[0]))
        self.pen([b2.get_left(), b2.get_right()], 2.0, LIME, lit=False, pulse_end=True)
        self.adv(2.0, GrowFromEdge(b2, LEFT))
        self.adv(0.5, FadeIn(p9[1]))
        self.adv(0.7, FadeIn(n9))
        self.orbit_box(p9[1], LIME, period=4.0)
        self.later(b1, b2, l9, p9, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("nút = một bước suy nghĩ;  cạnh = một phép tính", 22, CYAN), txt("BFS beam / DFS quay lui + hàm đánh giá", 22, LIME),
                   txt("cắt tỉa sớm để chặn bùng nổ bᵈ", 22, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Ra 24 từ bốn số 1, 5, 5, 5.", 22, INK),
                    txt("Gợi ý: phải dùng phân số ở bước giữa.", 20, SOFT)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: cây suy nghĩ biến lời giải thành tìm kiếm trên cây, với BFS beam hoặc DFS quay lui cộng một hàm đánh giá để cắt nhánh sớm. Đố bạn một bài rất khó: ra 24 từ bốn số 1, 5, 5, 5. Gợi ý: ở bước giữa phải dùng tới phân số.",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
