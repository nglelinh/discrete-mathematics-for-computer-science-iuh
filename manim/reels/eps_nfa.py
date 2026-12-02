"""Reel 9:16 - ε-NFA: cung ε, bao đóng ECLOSE bằng DFS, bước đọc ký tự kiểu "bánh mì kẹp" và khử cung ε (18-04)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


P = {0: np.array([-3.0, 3.9, 0]), 1: np.array([-0.5, 3.9, 0]), 2: np.array([2.5, 3.9, 0]), 3: np.array([-0.5, 2.1, 0])}
COL = {0: CYAN, 1: PEACH, 2: LIME, 3: PINK}
EDGES = [(0, 1, "ε"), (1, 2, "ε"), (1, 3, "a"), (3, 2, "ε")]


class EpsNfa(GlowReel):
    REEL_TITLE = "ε-NFA và bao đóng ECLOSE"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel ε-NFA, bao đóng epsilon và khử cung ε (18-04)."

    def construct(self):
        self.setup_reel()
        ns = {k: node(f"q{k}", P[k], SOFT, r=0.4, size=24) for k in P}
        es = {}
        for u, v, l in EDGES:
            a, b = ends(P[u], P[v])
            es[(u, v)] = Arrow(a, b, buff=0, stroke_width=2.8, color=GOLD if l == "a" else DIM, tip_length=0.2, max_tip_length_to_length_ratio=0.2)
        loop = CurvedArrow(P[2] + np.array([-0.25, 0.4, 0]), P[2] + np.array([0.25, 0.4, 0]), angle=-4.7, stroke_width=2.8, color=GOLD, tip_length=0.2)
        lp = {(0, 1): [-1.75, 4.25, 0], (1, 2): [1.0, 4.25, 0], (1, 3): [-0.15, 3.0, 0], (3, 2): [1.5, 2.7, 0]}
        lab = {(u, v): mono(l, 22, GOLD if l == "a" else INK).move_to(lp[(u, v)]) for u, v, l in EDGES}
        lab["loop"] = mono("a", 22, GOLD).move_to([2.5, 4.95, 0])
        acc = Circle(radius=0.5, stroke_color=LIME, stroke_width=2.4).move_to(P[2])
        start = Arrow([-4.2, 3.9, 0], [-3.42, 3.9, 0], buff=0, stroke_width=2.6, color=SOFT, tip_length=0.2)
        graph = VGroup(*ns.values(), *es.values(), loop, *lab.values(), acc, start)

        def fill(ks, on=True):
            return [ns[k][0].animate.set_fill(COL[k], 0.55).set_stroke(COL[k]) if on else
                    ns[k][0].animate.set_fill(CELL, 1).set_stroke(SOFT) for k in ks]

        # 1 ---- hook
        q = VGroup(txt("Máy được nhảy mà không đọc ký tự nào.", 22, INK),
                   txt("Vậy sau khi đọc \"a\" máy có thể ở đâu?", 24, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        self.beat("hook", "Cung ε: nhảy mà không tiêu ký tự",
                  "Trong ô-tô-mát ε-NFA, có những mũi tên gắn nhãn epsilon: máy được phép nhảy qua mũi tên đó mà không đọc ký tự nào. Với bốn trạng thái này, sau khi đọc một chữ a, máy có thể đang ở những trạng thái nào? Ta cần một công cụ gọi là bao đóng epsilon.",
                  *[FadeIn(n) for n in ns.values()])
        self.adv(1.2, *[Create(e) for e in es.values()], Create(loop), FadeIn(start), *[FadeIn(l) for l in lab.values()], FadeIn(acc))
        for k, (u, v, l) in enumerate(EDGES):
            self.pen(list(ends(P[u], P[v])), 0.8, spectral_n(k, 4), lit=False, delay=0.3 * k)
        self.adv(2.0)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(q)

        # 2 ---- định nghĩa
        d = VGroup(mono("δ : Q × (Σ ∪ {ε}) → P(Q)", 21, GOLD),
                   txt("cung ε = dịch chuyển tức thời, không đọc gì", 20, INK)).arrange(DOWN, buff=0.3).move_to([0, 0.9, 0])
        self.beat("eps", "Hàm chuyển mở rộng thêm nhãn ε",
                  "Hàm chuyển được mở rộng: ngoài ký tự của bảng chữ cái, còn cho phép nhãn epsilon. Đi qua cung epsilon thì không tốn ký tự đầu vào, và có thể đi liên tiếp nhiều cung như vậy. Ví dụ từ q không, đi tới q một, rồi tới q hai mà chưa đọc gì.",
                  FadeIn(d, lag_ratio=0.3), title="Hàm chuyển mở rộng")
        self.pen([P[0], P[1], P[2]], 3.0, GOLD, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(4.5)
        self.later(d)

        # 3 ---- ECLOSE từng trạng thái
        rows = [(0, "ECLOSE(q0) = {q0, q1, q2}"), (1, "ECLOSE(q1) = {q1, q2}"),
                (2, "ECLOSE(q2) = {q2}"), (3, "ECLOSE(q3) = {q3, q2}")]
        tl = VGroup(*[mono(t, 21, COL[k]) for k, t in rows]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.5, 0])
        self.beat("eclose", "ECLOSE(q): đến được chỉ bằng cung ε",
                  "Bao đóng epsilon của một trạng thái là tập mọi trạng thái đến được chỉ bằng không, một, hai bước epsilon. Luôn chứa chính nó. Từ q không ta đến q không, q một, q hai. Từ q một là q một và q hai. Từ q hai chỉ có chính nó. Từ q ba là q ba và q hai.",
                  title="Bao đóng ECLOSE")
        pths = {0: [P[0], P[1], P[2]], 1: [P[1], P[2]], 2: [loop.point_from_proportion(t) for t in np.linspace(0, 1, 12)], 3: [P[3], P[2]]}
        for k, t in rows:
            self.pen(pths[k], 1.0, COL[k], lit=False, pulse_end=True, pulse_r=0.5)
            self.adv(1.3, FadeIn(tl[k]))
            self.adv(1.2)
        self.later(tl)

        # 4 ---- DFS
        st = VGroup(mono("duyệt từ q0, chỉ theo cung ε:", 20, SOFT), mono("thăm q0   ", 22, CYAN), mono("thăm q1   (q0 -ε→ q1)", 22, PEACH),
                    mono("thăm q2   (q1 -ε→ q2)", 22, LIME), mono("q1 -a→ q3: không phải cung ε, bỏ qua", 19, WARN)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.9, 0])
        self.beat("dfs", "Tính ECLOSE bằng DFS trên cung ε",
                  "Tính bao đóng bằng tìm kiếm theo chiều sâu, chỉ đi theo cung epsilon. Bắt đầu ở q không, thăm q một, rồi q hai. Cạnh từ q một sang q ba mang nhãn a nên bị bỏ qua. Kết quả q không, q một, q hai, đúng như bảng.",
                  title="DFS chỉ theo cung ε")
        self.adv(0.8, FadeIn(st[0]))
        for k in range(3):
            self.adv(0.6, *fill([k]))
            self.pulse(P[k], COL[k], r=0.7)
            self.adv(1.2, FadeIn(st[k + 1]))
        self.pen(list(ends(P[1], P[3])), 1.2, WARN, lit=False)
        self.adv(1.4, FadeIn(st[4]))
        self.adv(1.0)
        self.later(st)

        # 5 ---- tập khởi đầu
        n5 = VGroup(mono("S0 = ECLOSE(q0) = {q0, q1, q2}", 22, GOLD),
                    txt("máy bắt đầu ở cả ba trạng thái cùng lúc", 20, INK)).arrange(DOWN, buff=0.3).move_to([0, 0.8, 0])
        self.beat("start", "Điểm xuất phát là ECLOSE của q0",
                  "Điểm xuất phát không phải chỉ q không. Trước khi đọc ký tự đầu tiên, máy đã có thể nhảy sang q một và q hai. Vậy tập trạng thái ban đầu là bao đóng của q không, gồm ba trạng thái. Quên bước này là lỗi rất hay gặp.",
                  title="Tập khởi đầu")
        self.adv(0.6, *fill([3], False))
        for k in range(3):
            self.pulse(P[k], COL[k], r=0.7)
        self.adv(1.0, *fill([0, 1, 2]))
        self.adv(1.0, FadeIn(n5, lag_ratio=0.4))
        self.orbit_box(n5[0], GOLD, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(n5)

        # 6 ---- bước đọc a (bánh mì)
        f = VGroup(mono("δ̂(S, a) = ECLOSE( ∪ δ(p, a) )", 21, GOLD),
                   mono("δ(q0,a)=∅   δ(q1,a)={q3}   δ(q2,a)={q2}", 18, INK),
                   mono("∪ = {q2, q3}", 22, CYAN)).arrange(DOWN, buff=0.34).move_to([0, 0.7, 0])
        self.beat("sandwich", "Đọc a: đi theo mũi tên a rồi ECLOSE lần nữa",
                  "Bây giờ đọc chữ a. Từ mỗi trạng thái đang sống, đi theo mũi tên a. Từ q không không có gì, từ q một sang q ba, từ q hai quay về q hai. Hợp lại là q hai và q ba. Sau đó lại lấy bao đóng epsilon, như miếng bánh mì kẹp hai phía.",
                  FadeIn(f[0]), title="Đọc ký tự a")
        self.pen(list(ends(P[1], P[3])), 1.2, GOLD, lit=False, pulse_end=True, pulse_r=0.5, delay=0.5)
        self.pen(list(loop.point_from_proportion(t) for t in np.linspace(0, 1, 12)), 1.2, GOLD, lit=False, delay=1.2)
        self.adv(2.0, FadeIn(f[1]))
        self.adv(1.2, *fill([0, 1], False), *fill([3]))
        self.adv(1.2, FadeIn(f[2]))
        self.later(f)

        # 7 ---- ECLOSE lần 2
        n7 = VGroup(mono("ECLOSE({q2, q3}) = {q2} ∪ {q3, q2}", 20, INK), mono("= {q2, q3}", 24, LIME),
                    txt("sau khi đọc a, máy ở q2 hoặc q3", 20, SOFT)).arrange(DOWN, buff=0.32).move_to([0, 0.8, 0])
        self.beat("second", "ECLOSE lần hai thêm các trạng thái ε-kề",
                  "Lấy bao đóng lần hai: từ q hai chỉ có chính nó, từ q ba còn đi thêm được sang q hai. Hợp lại vẫn là q hai và q ba, không có gì mới. Vậy sau khi đọc a, máy có thể đang ở q hai hoặc q ba.",
                  title="ECLOSE lần hai")
        self.pen(list(ends(P[3], P[2])), 1.2, LIME, lit=False, pulse_end=True, pulse_r=0.6)
        self.adv(1.5, FadeIn(n7[0]))
        self.adv(1.0, FadeIn(n7[1]))
        self.pulse(P[2], LIME, r=0.8)
        self.pulse(P[3], PINK, r=0.8)
        self.adv(1.0, FadeIn(n7[2]))
        self.orbit_box(n7[1], LIME, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(n7)

        # 8 ---- chuỗi rỗng
        n8 = VGroup(mono("ECLOSE(q0) ∩ F ≠ ∅ ?", 22, GOLD), mono("{q0,q1,q2} ∩ {q2} = {q2}", 21, LIME),
                    txt("⇒ chuỗi rỗng ε được nhận (giả sử F = {q2})", 20, INK)).arrange(DOWN, buff=0.32).move_to([0, 0.8, 0])
        self.beat("empty", "Chuỗi rỗng được nhận nếu ECLOSE(q0) chạm F",
                  "Một hệ quả: chuỗi rỗng. Nếu q hai là trạng thái chấp nhận, thì từ q không máy nhảy được tới q hai mà không đọc gì, nên chuỗi rỗng được nhận. Điều kiện tổng quát: bao đóng của q không giao với tập chấp nhận phải khác rỗng.",
                  title="Chuỗi rỗng")
        self.adv(0.6, *fill([0, 1, 2]), *fill([3], False))
        self.pen(ring_points(P[2], 0.62, 0.62), 2.0, LIME, closed=True, trail=0.6)
        for k in range(3):
            self.adv(1.3, FadeIn(n8[k]))
        self.adv(2.0)
        self.later(n8, graph)

        # 9 ---- khử ε
        hdr = ["q", "δ'(q, a)", "q ∈ F'?"]
        data = [["q0", "{q2,q3}", "✓"], ["q1", "{q2,q3}", "✓"], ["q2", "{q2}", "✓"], ["q3", "{q2}", "✓"]]
        cx = [-2.6, 0.2, 2.9]
        w = [1.2, 2.8, 1.5]
        tb = VGroup()
        for j, h in enumerate(hdr):
            tb.add(cell(h, [cx[j], 4.6, 0], w=w[j], h=0.65, color=SOFT, size=19, label_color=GOLD))
        for i, row in enumerate(data):
            for j, v in enumerate(row):
                tb.add(cell(v, [cx[j], 3.7 - 0.8 * i, 0], w=w[j], h=0.65, color=COL[i] if j == 0 else SOFT, size=20,
                            label_color=LIME if j == 2 else INK))
        fm = VGroup(mono("δ'(q,a) = ECLOSE(δ(ECLOSE(q), a))", 19, GOLD),
                    mono("F' = {q : ECLOSE(q) ∩ F ≠ ∅}", 19, CYAN)).arrange(DOWN, buff=0.28).move_to([0, 0.2, 0])
        self.beat("remove", "Khử cung ε: gộp ECLOSE vào hàm chuyển",
                  "Muốn bỏ hẳn cung epsilon, gộp bao đóng vào hàm chuyển: chuyển mới của q khi đọc a là bao đóng của chuyển từ bao đóng của q. Trạng thái chấp nhận mới là những trạng thái có bao đóng chạm tập chấp nhận. Bảng bên cho đúng một NFA thường, không còn cung epsilon.",
                  title="NFA không cung ε")
        for r in range(5):
            self.adv(1.0, *[FadeIn(tb[r * 3 + j]) for j in range(3)])
        self.adv(1.0, FadeIn(fm[0]))
        self.adv(1.2, FadeIn(fm[1]))
        self.pen(rect_points(fm, 0.2), 2.5, CYAN, trail=0.6)
        self.adv(2.0)
        self.later(tb, fm)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("ECLOSE(q) = đến được chỉ bằng cung ε, luôn chứa q", 20, CYAN),
                   txt("đọc ký tự: đi theo mũi tên rồi ECLOSE lần nữa", 20, LIME),
                   txt("ε-NFA → NFA thường → DFA (xây tập lũy thừa)", 20, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Thêm cung ε từ q2 quay về q0.", 21, INK),
                    txt("ECLOSE(q3) có bao nhiêu phần tử?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: bao đóng epsilon gom mọi nơi đến được chỉ bằng cung epsilon; đọc ký tự là đi theo mũi tên rồi lấy bao đóng lần nữa; từ đó đổi ε-NFA thành NFA thường rồi thành DFA. Đố bạn: thêm một cung epsilon từ q hai về q không. Bao đóng của q ba có mấy phần tử?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
