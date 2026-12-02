"""Reel 9:16 - Tô màu tham lam vs tối ưu, chu trình lẻ, đồ thị hai phía, định lý Hall và đường tăng (17-03)."""
from itertools import combinations
from glow_reel import *  # noqa: F401,F403

PAL = [CYAN, PEACH, LIME, PINK]


def ends(pa, pb, r=0.36):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


class ColorMatch(GlowReel):
    REEL_TITLE = "Tô màu và ghép cặp"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel tô màu đồ thị, đồ thị hai phía và ghép cặp Hall (17-03)."

    def graph(self, P, E, col=SOFT, labels=None):
        ns = {k: node(labels[k] if labels else k, p, col, r=0.34, size=20) for k, p in P.items()}
        es = {e: Line(*ends(P[e[0]], P[e[1]]), color=DIM, stroke_width=2.2) for e in E}
        return ns, es

    def paint(self, n, col):
        return n[0].animate.set_fill(col, 0.55).set_stroke(col)

    def construct(self):
        self.setup_reel()
        # crown graph
        CP = {"a1": np.array([-2.2, 4.7, 0]), "a2": np.array([0, 4.7, 0]), "a3": np.array([2.2, 4.7, 0]),
              "b1": np.array([-2.2, 2.5, 0]), "b2": np.array([0, 2.5, 0]), "b3": np.array([2.2, 2.5, 0])}
        CE = [(f"a{i}", f"b{j}") for i in range(1, 4) for j in range(1, 4) if i != j]
        lab = {"a1": "T1", "a2": "T2", "a3": "T3", "b1": "L1", "b2": "L2", "b3": "L3"}
        ns, es = self.graph(CP, CE, labels=lab)

        # 1 ---- hook
        q = VGroup(txt("6 môn thi, cạnh = hai môn có chung sinh viên", 22, INK),
                   txt("Cần ít nhất bao nhiêu ca thi?", 26, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.9, 0])
        self.beat("hook", "Xếp lịch thi = tô màu đồ thị",
                  "Sáu môn thi. Hai môn nối nhau nếu có sinh viên học cả hai, nên không thể thi cùng ca. Mỗi ca thi là một màu, hai đỉnh kề nhau phải khác màu. Câu hỏi: cần ít nhất bao nhiêu ca, tức bao nhiêu màu?",
                  *[FadeIn(n) for n in ns.values()])
        for k, e in enumerate(CE):
            self.pen(list(ends(CP[e[0]], CP[e[1]])), 0.5, spectral_n(k, 6), lit=False, delay=0.25 * k)
        self.adv(1.8, *[Create(l) for l in es.values()])
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(q)

        # 2 ---- tham lam thứ tự xấu
        order = ["a1", "b1", "a2", "b2", "a3", "b3"]
        adj = {k: set() for k in CP}
        for u, v in CE:
            adj[u].add(v)
            adj[v].add(u)
        col = {}
        cnt = mono("thứ tự: T1, L1, T2, L2, T3, L3", 21, SOFT).move_to([0, 1.2, 0])
        res = mono("tham lam dùng 3 màu", 24, WARN).move_to([0, 0.4, 0])
        self.beat("greedy", "Tô tham lam: mỗi đỉnh lấy màu nhỏ nhất còn trống",
                  "Cách tham lam: đi lần lượt từng đỉnh, tô màu có số thứ tự nhỏ nhất mà hàng xóm chưa dùng. Theo thứ tự T1, L1, T2, L2, T3, L3: xanh, xanh, cam, cam, rồi T3 kề với cả xanh lẫn cam, phải mở màu thứ ba.",
                  FadeIn(cnt), title="Tô màu tham lam")
        for k in order:
            used = {col[v] for v in adj[k] if v in col}
            c = min(i for i in range(4) if i not in used)
            col[k] = c
            for v in adj[k]:
                if v in col and v != k:
                    self.pen([CP[v], CP[k]], 0.5, PAL[col[v]], lit=False, trail=0.3)
            self.adv(0.6)
            self.pulse(CP[k], PAL[c], r=0.55)
            self.adv(0.8, self.paint(ns[k], PAL[c]))
        self.adv(0.6, FadeIn(res))
        self.later(cnt, res)

        # 3 ---- tối ưu 2 màu
        res3 = VGroup(txt("tô hàng trên một màu, hàng dưới một màu: 2 ca là đủ", 21, LIME),
                      txt("thứ tự duyệt khác → kết quả tham lam khác", 21, SOFT)).arrange(DOWN, buff=0.2).move_to([0, 0.8, 0])
        self.beat("optimal", "Thật ra chỉ cần 2 màu: tham lam không tối ưu",
                  "Nhưng nhìn kỹ: mọi cạnh đều nối hàng trên với hàng dưới. Tô cả hàng trên màu xanh, cả hàng dưới màu cam là xong, chỉ hai ca thi. Tham lam phụ thuộc thứ tự duyệt và có thể tệ hơn tối ưu rất xa. Sắc số của đồ thị này bằng 2.",
                  title="Sắc số χ(G) = 2")
        self.adv(1.2, *[self.paint(ns[k], CYAN) for k in ("a1", "a2", "a3")])
        self.adv(1.2, *[self.paint(ns[k], PEACH) for k in ("b1", "b2", "b3")])
        for k, e in enumerate(CE):
            self.pen(list(ends(CP[e[0]], CP[e[1]])), 0.5, LIME, lit=False, delay=0.2 * k)
        self.adv(1.8)
        self.adv(0.7, FadeIn(res3))
        self.later(res3, *ns.values(), *es.values())

        # 4 ---- chu trình lẻ
        C5 = {k: np.array([1.7 * np.cos(PI / 2 + 2 * PI * k / 5), 3.5 + 1.7 * np.sin(PI / 2 + 2 * PI * k / 5), 0]) for k in range(5)}
        E5 = [(k, (k + 1) % 5) for k in range(5)]
        n5, e5 = self.graph(C5, E5, labels={k: str(k + 1) for k in range(5)})
        r4 = txt("chu trình lẻ: xen kẽ 2 màu sẽ đụng nhau → cần 3 màu", 21, WARN).move_to([0, 0.9, 0])
        self.beat("odd", "Chu trình lẻ: hai màu không đủ",
                  "Thử chu trình năm đỉnh. Tô xen kẽ xanh, cam, xanh, cam, xanh. Đỉnh thứ năm xanh lại kề đỉnh một cũng xanh. Đụng! Chu trình có số đỉnh lẻ thì không thể tô bằng hai màu, phải thêm màu thứ ba.",
                  *[FadeIn(n) for n in n5.values()], *[Create(l) for l in e5.values()], title="Chu trình lẻ")
        for k in range(5):
            self.pen([C5[k - 1] if k else C5[0], C5[k]], 0.6, PAL[k % 2], lit=False) if k else None
            self.adv(0.7)
            self.adv(0.6, self.paint(n5[k], PAL[k % 2]))
        self.pulse((C5[4] + C5[0]) / 2, WARN, r=0.8)
        self.adv(0.8, e5[(4, 0)].animate.set_color(WARN).set_stroke(width=5))
        self.adv(0.8, self.paint(n5[4], LIME), e5[(4, 0)].animate.set_color(DIM).set_stroke(width=2.2))
        self.adv(0.7, FadeIn(r4))
        self.later(r4, *n5.values(), *e5.values())

        # 5 ---- định lý đặc trưng + BFS
        thm = VGroup(txt("Đồ thị là hai phía", 24, CYAN), txt("⇔ tô được bằng 2 màu", 24, INK),
                     txt("⇔ không có chu trình lẻ", 24, LIME)).arrange(DOWN, buff=0.25).move_to([0, 3.6, 0])
        bfs = VGroup(txt("Kiểm tra: BFS, tô xen kẽ theo tầng, gặp cạnh cùng màu là có chu trình lẻ", 19, SOFT),
                     txt("χ(G) ≤ 2 kiểm được nhanh; χ(G) ≤ 3 là NP-đầy đủ", 21, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 1.1, 0])
        self.beat("bipartite", "Hai phía ⇔ 2 màu ⇔ không có chu trình lẻ",
                  "Từ đó có một định lý đẹp: đồ thị là hai phía khi và chỉ khi tô được bằng hai màu, khi và chỉ khi không có chu trình lẻ. Kiểm tra rất nhanh bằng BFS, tô xen kẽ theo từng tầng. Nhưng hỏi tô được bằng ba màu không thì đã là bài NP đầy đủ.",
                  title="Đồ thị hai phía")
        for k in range(3):
            self.adv(0.7, FadeIn(thm[k], shift=UP * 0.2))
            self.pen([thm[k].get_left() + LEFT * 0.15, thm[k].get_right() + RIGHT * 0.15], 1.0, [CYAN, SOFT, LIME][k], lit=False)
            self.adv(1.0)
        for k in range(2):
            self.adv(0.8, FadeIn(bfs[k]))
        self.later(thm, bfs)

        # 6 ---- Hall vi phạm
        L = {"A": np.array([-1.8, 4.6, 0]), "B": np.array([-1.8, 3.3, 0]), "C": np.array([-1.8, 2.0, 0])}
        Rr = {"J1": np.array([1.8, 4.6, 0]), "J2": np.array([1.8, 3.3, 0]), "J3": np.array([1.8, 2.0, 0])}
        PP = {**L, **Rr}
        ln = {k: node(k, p, CYAN, r=0.34, size=20) for k, p in L.items()}
        rn = {k: node(k, p, PEACH, r=0.38, size=18) for k, p in Rr.items()}
        E1 = [("A", "J1"), ("B", "J1"), ("C", "J1"), ("C", "J2"), ("C", "J3")]
        e1 = VGroup(*[Line(*ends(PP[a], PP[b], 0.4), color=SOFT, stroke_width=2.2) for a, b in E1])
        h6 = VGroup(mono("S = {A, B}:  |S| = 2", 21, INK), mono("N(S) = {J1}:  |N(S)| = 1 < 2", 21, WARN)).arrange(DOWN, buff=0.18).move_to([0, 0.9, 0])
        n6 = txt("vi phạm điều kiện Hall → không thể xếp đủ việc", 21, WARN).move_to([0, 0.0, 0])
        self.beat("hall_bad", "Ghép cặp: 3 ứng viên, 3 việc. A và B chỉ biết J1",
                  "Chuyển sang ghép cặp. Ba ứng viên A, B, C và ba công việc. A chỉ làm được J1, B cũng chỉ J1, C làm được cả ba. Xét nhóm A và B: hai người nhưng chung lại chỉ biết một việc. Định lý Hall nói: vậy là không thể xếp đủ việc cho cả ba.",
                  *[FadeIn(n) for n in ln.values()], *[FadeIn(n) for n in rn.values()], Create(e1), title="Định lý Hall")
        self.adv(0.8)
        grp = SurroundingRectangle(VGroup(ln["A"], ln["B"]), color=WARN, buff=0.15, corner_radius=0.15)
        self.adv(0.8, Create(grp))
        for k in (0, 1):
            self.pen(list(ends(PP[E1[k][0]], PP[E1[k][1]], 0.4)), 0.8, WARN, lit=False, pulse_end=True, pulse_r=0.45, delay=0.2 * k)
        self.adv(1.2)
        self.adv(0.7, FadeIn(h6))
        self.adv(0.7, FadeIn(n6))
        self.later(e1, grp, h6, n6)

        # 7 ---- Hall thoả
        E2 = [("A", "J1"), ("B", "J1"), ("B", "J2"), ("C", "J2"), ("C", "J3")]
        e2 = {(a, b): Line(*ends(PP[a], PP[b], 0.4), color=SOFT, stroke_width=2.2) for a, b in E2}
        N = {"A": {"J1"}, "B": {"J1", "J2"}, "C": {"J2", "J3"}}
        subs = [S for r in (1, 2, 3) for S in combinations("ABC", r)]
        chk = VGroup()
        for i, S in enumerate(subs):
            ns_ = set().union(*[N[x] for x in S])
            chk.add(mono(f"{''.join(S):>3}: {len(ns_)} ≥ {len(S)} ✓", 18, LIME).move_to([-2.4 + 2.4 * (i % 3), 1.2 - 0.45 * (i // 3), 0]))
        self.beat("hall_ok", "Sửa lại: mọi nhóm đều đủ việc → có ghép cặp hoàn hảo",
                  "Sửa lại: B biết thêm J2, còn C làm J2 và J3. Giờ kiểm tra cả bảy nhóm con: mỗi người, mỗi cặp, và cả ba. Nhóm nào cũng biết số việc ít nhất bằng số người. Điều kiện Hall thoả mãn, nên chắc chắn tồn tại cách ghép hoàn hảo.",
                  *[Create(l) for l in e2.values()], title="Điều kiện Hall thoả")
        for i in range(7):
            S = subs[i]
            g = SurroundingRectangle(VGroup(*[ln[x] for x in S]), color=LIME, buff=0.12, corner_radius=0.12)
            self.adv(0.4, Create(g))
            self.adv(0.5, FadeIn(chk[i]), FadeOut(g))
        self.later(chk)

        # 8 ---- đường tăng
        m_lines = {}
        n8 = txt("đường tăng A–J1–B–J2: đảo cạnh, ghép thêm được 1 cặp", 20, GOLD).move_to([0, 1.0, 0])
        f8 = mono("A–J1,  B–J2,  C–J3", 26, LIME).move_to([0, 0.1, 0])
        self.beat("augment", "Tìm ghép cặp bằng đường tăng",
                  "Tìm cách ghép bằng đường tăng. Giả sử đã ghép B với J1, C với J3. A chỉ biết J1 mà J1 đã có người. Đi đường A, J1, B, J2: đảo trạng thái các cạnh trên đường này. B chuyển sang J2, A nhận J1. Ghép đủ ba cặp.",
                  title="Đường tăng")
        for a, b in [("B", "J1"), ("C", "J3")]:
            m_lines[(a, b)] = Line(*ends(PP[a], PP[b], 0.4), color=GOLD, stroke_width=6)
            self.adv(0.8, Create(m_lines[(a, b)]))
        self.adv(0.8)
        path = [PP["A"], PP["J1"], PP["B"], PP["J2"]]
        self.pen(path, 3.0, PINK, trail=0.8, width=4.0)
        self.adv(3.2)
        new1 = Line(*ends(PP["A"], PP["J1"], 0.4), color=GOLD, stroke_width=6)
        new2 = Line(*ends(PP["B"], PP["J2"], 0.4), color=GOLD, stroke_width=6)
        self.adv(1.0, FadeOut(m_lines[("B", "J1")]), Create(new1), Create(new2))
        self.pulse(PP["A"], GOLD, r=0.6)
        self.adv(0.6, FadeIn(n8))
        self.adv(0.6, FadeIn(f8))
        self.later(n8, f8, new1, new2, m_lines[("C", "J3")], *e2.values(), *ln.values(), *rn.values())

        # 9 ---- bản đồ độ khó
        rows = [("2-tô màu (hai phía?)", "BFS, O(V + E)", LIME), ("ghép cặp cực đại hai phía", "đường tăng, đa thức", LIME),
                ("3-tô màu", "NP-đầy đủ", WARN), ("tính χ(G)", "NP-khó", WARN)]
        rg = VGroup(*[VGroup(txt(a, 21, INK).move_to([-1.3, 4.5 - 0.9 * k, 0]), mono(b, 19, c).move_to([2.2, 4.5 - 0.9 * k, 0]))
                      for k, (a, b, c) in enumerate(rows)])
        n9 = txt("lịch thi lớn: dùng tham lam + heuristic, chấp nhận gần tối ưu", 20, SOFT).move_to([0, 0.6, 0])
        self.beat("hardness", "Bản đồ độ khó: ghép cặp dễ, tô màu khó",
                  "Bản đồ độ khó: kiểm tra hai phía và ghép cặp trên đồ thị hai phía đều giải nhanh trong thời gian đa thức. Nhưng tô ba màu là NP đầy đủ, tính đúng sắc số là NP khó. Vì vậy lịch thi thật thường dùng tham lam kèm heuristic.",
                  title="Bản đồ độ khó")
        for k in range(4):
            self.adv(0.6, FadeIn(rg[k][0]))
            self.pen([rg[k][0].get_right() + RIGHT * 0.1, rg[k][1].get_left()], 0.6, rows[k][2], lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(0.9, FadeIn(rg[k][1]))
        self.adv(0.6, FadeIn(n9))
        self.later(rg, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("hai phía ⇔ 2 màu ⇔ không có chu trình lẻ", 22, CYAN),
                   txt("Hall: ghép đủ ⇔ |N(S)| ≥ |S| với mọi S", 22, LIME),
                   txt("tham lam nhanh nhưng không chắc tối ưu", 22, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Bánh xe W5: một đỉnh ở tâm nối với", 22, INK),
                    txt("cả 5 đỉnh của chu trình C5. χ(W5) = ?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: hai phía tương đương hai màu, tương đương không có chu trình lẻ; định lý Hall cho biết khi nào ghép được đủ cặp. Đố bạn: bánh xe W5 gồm chu trình năm đỉnh cộng một đỉnh ở tâm nối với tất cả. Cần ít nhất bao nhiêu màu?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
