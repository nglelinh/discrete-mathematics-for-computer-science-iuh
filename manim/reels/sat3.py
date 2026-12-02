"""Reel 9:16 - Từ SAT sang 3SAT: đệm mệnh đề 1 và 2 literal, tách mệnh đề dài bằng dây chuyền biến phụ y (20-08)."""
from glow_reel import *  # noqa: F401,F403


class Sat3(GlowReel):
    REEL_TITLE = "Từ SAT sang 3SAT"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel đưa CNF về 3CNF, đồng khả thỏa (20-08)."

    def clause(self, lits, y, cols=None, w=1.05, x0=0.0, step=1.2):
        n = len(lits)
        xs = [x0 + step * (i - (n - 1) / 2) for i in range(n)]
        chips = VGroup(*[cell(l, [xs[i], y, 0], w=w, h=0.6, color=(cols[i] if cols else SOFT), size=20) for i, l in enumerate(lits)])
        box = RoundedRectangle(width=step * n + 0.35, height=0.85, corner_radius=0.2, stroke_color=DIM, stroke_width=2.0
                               ).move_to([x0, y, 0])
        return VGroup(box, chips)

    def mark(self, cl, ok):
        return cl[0].animate.set_stroke(LIME if ok else WARN, 3.4)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        ex = VGroup(self.clause(["a", "b", "c"], 4.5), self.clause(["a", "b"], 3.5, x0=0), self.clause(["a"], 2.5),
                    self.clause(["a", "b", "c", "d", "e"], 1.5, w=0.95, step=1.05))
        tags = VGroup(*[txt(t, 18, c).move_to([3.4, y, 0]) for t, c, y in
                        [("3", LIME, 4.5), ("2", PEACH, 3.5), ("1", PEACH, 2.5), ("5", PEACH, 1.5)]])
        q = txt("Làm sao mọi mệnh đề đều đúng 3 literal?", 23, GOLD).move_to([0, 0.5, 0])
        self.beat("hook", "3SAT: mọi mệnh đề đúng 3 literal",
                  "Bài toán ba SAT yêu cầu mỗi mệnh đề có đúng ba literal. Nhưng công thức CNF thông thường có mệnh đề dài một, hai, năm, cả chục literal. Để chứng minh ba SAT cũng khó như SAT, ta cần một phép biến đổi nhanh biến mọi CNF thành ba CNF mà không đổi việc khả thỏa.",
                  FadeIn(ex, lag_ratio=0.3))
        self.adv(2.5, FadeIn(tags))
        self.pulse([0, 4.5, 0], LIME, r=1.0)
        self.adv(1.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(ex, tags, q)

        # 2 ---- k = 2
        c2 = self.clause(["ℓ₁", "ℓ₂"], 4.5, cols=[CYAN, PEACH])
        c2a = self.clause(["ℓ₁", "ℓ₂", "u"], 3.2, cols=[CYAN, PEACH, LIME])
        c2b = self.clause(["ℓ₁", "ℓ₂", "¬u"], 2.2, cols=[CYAN, PEACH, PINK])
        n2 = VGroup(txt("nếu ℓ₁ ∨ ℓ₂ sai: u sai thì mệnh đề trên sai,", 19, INK),
                    txt("u đúng thì mệnh đề dưới sai ⇒ không thể thỏa", 19, WARN),
                    txt("nếu ℓ₁ ∨ ℓ₂ đúng: cả hai đúng với mọi u", 19, LIME)).arrange(DOWN, buff=0.22).move_to([0, 0.5, 0])
        self.beat("two", "Mệnh đề 2 literal: thêm u và ¬u",
                  "Mệnh đề hai literal thì thêm một biến phụ u: viết hai mệnh đề, một có u, một có phủ định của u. Nếu hai literal gốc cùng sai, dù u đúng hay sai vẫn có một mệnh đề sai. Nếu ít nhất một literal đúng thì cả hai mệnh đề đúng. Vậy phép biến đổi giữ nguyên khả năng thỏa.",
                  FadeIn(c2), title="Trường hợp 2 literal")
        self.adv(1.0, FadeIn(c2a), FadeIn(c2b))
        self.pen([[0, 3.95, 0], [0, 3.45, 0]], 0.8, GOLD, lit=False)
        self.adv(1.5, FadeIn(n2[0]))
        self.adv(1.5, self.mark(c2a, False), FadeIn(n2[1]))
        self.adv(1.2, self.mark(c2b, False))
        self.adv(1.5, FadeIn(n2[2]))
        self.later(c2, c2a, c2b, n2)

        # 3 ---- k = 1
        cl4 = [(["ℓ", "u", "v"], "u=0, v=0"), (["ℓ", "u", "¬v"], "u=0, v=1"), (["ℓ", "¬u", "v"], "u=1, v=0"), (["ℓ", "¬u", "¬v"], "u=1, v=1")]
        g4 = VGroup(*[self.clause(l, 4.5 - 0.95 * i, cols=[CYAN, LIME, PINK] if False else [CYAN, PEACH, PEACH]) for i, (l, _) in enumerate(cl4)])
        st = mono("", 22, INK).move_to([0, 0.5, 0])
        self.beat("one", "Mệnh đề 1 literal: bốn mệnh đề với u, v",
                  "Mệnh đề chỉ một literal thì thêm hai biến phụ u và v, rồi viết bốn mệnh đề với bốn cách chọn dấu cho u và v. Nếu literal ℓ sai, thì với mỗi cách gán u, v luôn có đúng một mệnh đề trong bốn mệnh đề sai. Nên cả bốn chỉ thỏa khi ℓ đúng.",
                  title="Trường hợp 1 literal")
        self.adv(2.0, FadeIn(g4, lag_ratio=0.3))
        self.add(st)
        for i, (_, a) in enumerate(cl4):
            new = txt(f"giả sử ℓ sai, {a}  ⇒  mệnh đề {i + 1} sai", 20, WARN).move_to([0, 0.5, 0])
            self.adv(0.4, Transform(st, new))
            self.pen(rect_points(g4[i], 0.1), 1.4, WARN, trail=0.6)
            self.adv(1.6, self.mark(g4[i], False))
            self.adv(0.6, g4[i][0].animate.set_stroke(DIM, 2.0))
        self.adv(1.0)
        self.later(g4, st)

        # 4 ---- k = 5 chuỗi
        k5 = VGroup(self.clause(["ℓ₁", "ℓ₂", "ℓ₃", "ℓ₄", "ℓ₅"], 4.7, cols=[SOFT] * 5, w=0.95, step=1.05))
        d1 = self.clause(["ℓ₁", "ℓ₂", "y₁"], 3.4, cols=[CYAN, CYAN, GOLD])
        d2 = self.clause(["¬y₁", "ℓ₃", "y₂"], 2.4, cols=[GOLD, CYAN, LIME])
        d3 = self.clause(["¬y₂", "ℓ₄", "ℓ₅"], 1.4, cols=[LIME, CYAN, CYAN])
        n4 = txt("k = 5 literal → 3 mệnh đề, 2 biến phụ (k − 3)", 21, GOLD).move_to([0, 0.3, 0])
        self.beat("chain", "Mệnh đề dài: tách thành dây chuyền biến phụ",
                  "Mệnh đề dài, ví dụ năm literal, được tách thành dây chuyền các mệnh đề ba literal. Mỗi biến phụ y xuất hiện hai lần: lần đầu ở dạng dương, lần sau ở dạng phủ định, như một chiếc cầu nối hai mệnh đề kề nhau. Năm literal cần hai biến phụ và ba mệnh đề.",
                  FadeIn(k5), title="Trường hợp k ≥ 4")
        self.adv(1.0, FadeIn(d1))
        self.pen([[d1[1][2].get_center()[0], 3.1, 0], [d2[1][0].get_center()[0], 2.7, 0]], 1.0, GOLD, lit=False, pulse_end=True, pulse_r=0.4)
        self.adv(1.2, FadeIn(d2))
        self.pen([[d2[1][2].get_center()[0], 2.1, 0], [d3[1][0].get_center()[0], 1.7, 0]], 1.0, LIME, lit=False, pulse_end=True, pulse_r=0.4)
        self.adv(1.2, FadeIn(d3))
        self.adv(1.0, FadeIn(n4))
        self.orbit_box(n4, GOLD, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(k5, d1, d2, d3, n4)

        # 5 ---- đúng chiều thuận
        e1 = self.clause(["F", "F", "y₁"], 4.4, cols=[WARN, WARN, LIME])
        e2 = self.clause(["¬y₁", "T", "y₂"], 3.4, cols=[WARN, LIME, WARN])
        e3 = self.clause(["¬y₂", "F", "F"], 2.4, cols=[LIME, WARN, WARN])
        e1.add(mono("y₁ = T", 17, LIME).move_to([-3.6, 4.4, 0]).scale(0.8)); e3.add(mono("y₂ = F", 17, LIME).move_to([-3.6, 2.4, 0]).scale(0.8))
        n5 = VGroup(txt("giả sử ℓ₃ đúng, các literal khác sai", 20, INK), txt("chọn y₁ = đúng, y₂ = sai ⇒ cả 3 mệnh đề đúng", 20, LIME)
                    ).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("sound", "Có literal đúng thì chọn được y",
                  "Vì sao đúng? Giả sử một literal nào đó đúng, chẳng hạn ℓ ba. Mệnh đề đầu cần y một đúng, mệnh đề giữa đã có ℓ ba đúng, mệnh đề cuối cần phủ định y hai đúng nên y hai sai. Chọn y một đúng, y hai sai thì cả ba mệnh đề đều thỏa.",
                  FadeIn(n5[0]), title="Chiều thuận")
        self.adv(1.0, FadeIn(e1), FadeIn(e2), FadeIn(e3))
        for cl in (e1, e2, e3):
            self.adv(1.4, self.mark(cl, True))
            self.pulse(cl[0].get_center(), LIME, r=1.0)
        self.adv(1.0, FadeIn(n5[1]))
        self.adv(2.0)
        self.later(e1, e2, e3, n5)

        # 6 ---- chiều ngược
        f1 = self.clause(["F", "F", "y₁"], 4.4, cols=[WARN, WARN, GOLD])
        f2 = self.clause(["¬y₁", "F", "y₂"], 3.4, cols=[WARN, WARN, GOLD])
        f3 = self.clause(["¬y₂", "F", "F"], 2.4, cols=[WARN, WARN, WARN])
        n6 = VGroup(txt("mọi ℓ đều sai:", 20, INK), txt("mệnh đề 1 ép y₁ = đúng", 20, GOLD), txt("mệnh đề 2 ép y₂ = đúng", 20, GOLD),
                    txt("mệnh đề 3 cần ¬y₂ đúng: mâu thuẫn ✗", 21, WARN)).arrange(DOWN, buff=0.25).move_to([0, 0.5, 0])
        self.beat("complete", "Mọi literal sai thì dây chuyền đứt",
                  "Chiều ngược lại: nếu mọi literal gốc đều sai thì mệnh đề đầu buộc y một đúng. Khi đó mệnh đề giữa buộc y hai đúng. Nhưng mệnh đề cuối cần phủ định y hai đúng. Mâu thuẫn. Vậy dây chuyền thỏa được khi và chỉ khi có ít nhất một literal gốc đúng.",
                  title="Chiều ngược")
        self.adv(1.0, FadeIn(f1), FadeIn(f2), FadeIn(f3))
        self.adv(1.0, FadeIn(n6[0]))
        for k in range(1, 4):
            self.adv(1.5, FadeIn(n6[k]))
        self.pen(rect_points(f3, 0.15), 1.5, WARN, trail=0.6)
        self.adv(1.7, self.mark(f3, False))
        self.pulse(f3[0].get_center(), WARN, r=1.1)
        self.adv(2.0)
        self.later(f1, f2, f3, n6)

        # 7 ---- kích thước
        sz = VGroup(mono("k literal  →  k − 2 mệnh đề, k − 3 biến phụ", 19, GOLD),
                    mono("k = 1:  4 mệnh đề, 2 biến phụ", 20, CYAN),
                    mono("k = 2:  2 mệnh đề, 1 biến phụ", 20, CYAN),
                    mono("tổng kích thước tăng tuyến tính", 20, LIME),
                    txt("⇒ phép biến đổi chạy trong thời gian đa thức", 21, INK)).arrange(DOWN, buff=0.4).move_to([0, 3.3, 0])
        self.beat("size", "Kích thước tăng tuyến tính",
                  "Còn kích thước: mệnh đề k literal sinh ra k trừ hai mệnh đề và k trừ ba biến phụ. Mệnh đề một literal thành bốn, mệnh đề hai literal thành hai. Tổng kích thước tăng chỉ tuyến tính, nên phép biến đổi chạy trong thời gian đa thức.",
                  title="Phép biến đổi đa thức")
        for k in range(5):
            self.adv(1.5, FadeIn(sz[k], shift=UP * 0.15))
        self.pen(rect_points(sz[4], 0.2), 2.5, LIME, trail=0.6)
        self.adv(2.5)
        self.later(sz)

        # 8 ---- đồng khả thỏa
        eqv = VGroup(mono("φ  ≢  φ'", 28, WARN), txt("φ' có thêm biến phụ, không tương đương về logic", 19, INK),
                     mono("φ thỏa được  ⇔  φ' thỏa được", 22, LIME), txt("đồng khả thỏa (equisatisfiable)", 22, GOLD)
                     ).arrange(DOWN, buff=0.42).move_to([0, 3.2, 0])
        self.beat("equi", "Đồng khả thỏa, không tương đương",
                  "Lưu ý: công thức mới không tương đương logic với công thức cũ, vì có thêm biến phụ. Nhưng chúng đồng khả thỏa: công thức cũ thỏa được khi và chỉ khi công thức mới thỏa được. Với một phép quy dẫn, đồng khả thỏa là đủ.",
                  title="Đồng khả thỏa")
        for k in range(4):
            self.adv(1.6, FadeIn(eqv[k], shift=UP * 0.15))
        self.orbit_box(eqv[3], GOLD, pad=0.25, period=5.0)
        self.adv(3.0)
        self.later(eqv)

        # 9 ---- kết luận
        cc = VGroup(mono("SAT ≤p 3SAT", 28, GOLD), txt("3SAT ∈ NP (chứng chỉ = phép gán)", 21, CYAN),
                    txt("3SAT là NP-đầy đủ", 26, LIME), txt("điểm xuất phát cho nhiều quy dẫn khác: Clique, Vertex Cover…", 18, SOFT)
                    ).arrange(DOWN, buff=0.45).move_to([0, 3.2, 0])
        self.beat("conclude", "Kết luận: 3SAT là NP-đầy đủ",
                  "Ghép các mảnh lại: SAT quy dẫn đa thức về ba SAT, và ba SAT thuộc NP vì chứng chỉ là phép gán. Vậy ba SAT là NP đầy đủ. Đây là điểm xuất phát quen thuộc cho nhiều phép quy dẫn khác, như sang bài toán nhóm hay phủ đỉnh.",
                  title="3SAT là NP-đầy đủ")
        for k in range(4):
            self.adv(1.6, FadeIn(cc[k], shift=UP * 0.15))
            self.pulse(cc[k].get_left(), [GOLD, CYAN, LIME, SOFT][k], r=0.5)
        self.pen(rect_points(cc[2], 0.25), 2.5, LIME, trail=0.6)
        self.adv(3.0)
        self.later(cc)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("1 và 2 literal: đệm biến phụ u, v", 21, CYAN),
                   txt("k ≥ 4: dây chuyền k − 3 biến phụ y", 21, LIME),
                   txt("đồng khả thỏa, kích thước tuyến tính", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Mệnh đề có 7 literal được tách thành", 21, INK),
                    txt("bao nhiêu mệnh đề 3 literal và bao nhiêu biến phụ?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: mệnh đề ngắn thì đệm biến phụ, mệnh đề dài thì tách thành dây chuyền, và công thức mới đồng khả thỏa với công thức cũ. Đố bạn: một mệnh đề có bảy literal được tách thành bao nhiêu mệnh đề ba literal và dùng bao nhiêu biến phụ?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
