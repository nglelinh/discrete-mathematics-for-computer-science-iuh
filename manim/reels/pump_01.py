"""Reel 9:16 - Bổ đề bơm cho ngôn ngữ chính quy: chuồng bồ câu, trò chơi đối kháng và chứng minh {0^n 1^n} không chính quy (18-09)."""
from glow_reel import *  # noqa: F401,F403


def row(spec, y, step=0.6, w=0.5, size=22):
    """spec = [(ký tự, màu)], căn giữa quanh x = 0."""
    x0 = -step * (len(spec) - 1) / 2
    return VGroup(*[cell(ch, [x0 + step * i, y, 0], w=w, h=0.62, color=c, size=size) for i, (ch, c) in enumerate(spec)])


class Pump01(GlowReel):
    REEL_TITLE = "Bổ đề bơm"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel bổ đề bơm và chứng minh 0^n 1^n không chính quy (18-09)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        ex = row([("0", CYAN)] * 4 + [("1", PEACH)] * 4, 4.0)
        q = VGroup(txt("Chuỗi 0ⁿ1ⁿ: n số 0 rồi đúng n số 1.", 22, INK),
                   txt("Máy hữu hạn có đếm được n bất kỳ không?", 24, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 1.8, 0])
        self.beat("hook", "Bộ nhớ hữu hạn không đếm được đến vô cùng",
                  "Xét ngôn ngữ gồm n số không rồi đúng n số một. Để kiểm tra, máy phải nhớ đã đọc bao nhiêu số không, mà n có thể lớn tùy ý. Ô-tô-mát hữu hạn chỉ có số trạng thái cố định, vậy nó có làm được không? Bổ đề bơm sẽ cho câu trả lời.",
                  FadeIn(ex, lag_ratio=0.1))
        for k in range(8):
            self.pulse(ex[k].get_center(), CYAN if k < 4 else PEACH, r=0.35, at=0.15 * k)
        self.adv(2.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(ex, q)

        # 2 ---- chuồng bồ câu
        XS = [-3.0, -1.0, 1.0, 3.0]
        nd = [node(f"q{i}", [XS[i], 3.8, 0], [CYAN, PEACH, LIME, PINK][i], r=0.36, size=22) for i in range(4)]
        arrows = [Arrow([XS[i] + 0.4, 3.8, 0], [XS[i + 1] - 0.4, 3.8, 0], buff=0, stroke_width=2.6, color=DIM, tip_length=0.18) for i in range(3)]
        back = CurvedArrow([XS[3] - 0.15, 4.2, 0], [XS[1] + 0.15, 4.2, 0], angle=1.0, stroke_width=2.6, color=GOLD, tip_length=0.18)
        seq = mono("q0 → q1 → q2 → q3 → q1", 22, INK).move_to([0, 2.5, 0])
        pg = VGroup(txt("DFA có p = 4 trạng thái, đọc 4 ký tự → thăm 5 trạng thái", 19, INK),
                    txt("⇒ phải có trạng thái lặp lại (chuồng bồ câu)", 20, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 1.5, 0])
        self.beat("pigeon", "Đủ dài thì máy phải đi lại một trạng thái",
                  "Giả sử có DFA với p trạng thái. Đọc p ký tự thì thăm p cộng một trạng thái, theo nguyên lý chuồng bồ câu phải có trạng thái lặp lại. Ở đây q một xuất hiện hai lần. Đoạn đường giữa hai lần ghé q một là một vòng lặp, và ta có thể quay vòng đó bao nhiêu lần tùy ý.",
                  title="Nguyên lý chuồng bồ câu")
        for k in range(4):
            self.adv(0.7, FadeIn(nd[k]), *([FadeIn(arrows[k - 1])] if k else []))
        self.adv(1.0, Create(back))
        self.pen([[XS[1], 3.8, 0], [XS[2], 3.8, 0], [XS[3], 3.8, 0], [XS[3] - 0.15, 4.2, 0]] +
                 [back.point_from_proportion(t) for t in np.linspace(0, 1, 14)], 3.0, GOLD, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(2.0, FadeIn(seq))
        self.adv(1.0, FadeIn(pg, lag_ratio=0.5))
        self.orbit_box(pg[1], GOLD, pad=0.2, period=5.0)
        self.adv(1.5)
        self.later(*nd, *arrows, back, seq, pg)

        # 3 ---- phát biểu
        c = VGroup(mono("s = x y z", 26, GOLD), mono("1.  |xy| ≤ p", 22, CYAN), mono("2.  |y| ≥ 1", 22, PEACH),
                   mono("3.  x yⁱ z ∈ L   với mọi i ≥ 0", 22, LIME)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 3.4, 0])
        ex3 = row([("0", CYAN), ("0", CYAN), ("0", PEACH), ("1", LIME), ("1", LIME), ("1", LIME)], 0.9, step=0.7, w=0.6)
        self.beat("lemma", "Nếu L chính quy thì mọi chuỗi dài đều bơm được",
                  "Bổ đề bơm: nếu L chính quy thì có hằng số p sao cho mọi chuỗi s trong L dài ít nhất p đều tách được thành x, y, z. Phần x và y nằm gọn trong p ký tự đầu, y không rỗng, và lặp y bao nhiêu lần, kể cả không lần, chuỗi vẫn thuộc L.",
                  title="Phát biểu bổ đề")
        for k in range(4):
            self.adv(1.2, FadeIn(c[k], shift=UP * 0.2))
        self.adv(1.0, FadeIn(ex3))
        self.pen(rect_points(c[3], 0.2), 2.5, LIME, trail=0.6)
        self.adv(2.0)
        self.later(c, ex3)

        # 4 ---- trò chơi
        g = [("đối thủ chọn p", WARN), ("bạn chọn chuỗi s ∈ L, |s| ≥ p", CYAN), ("đối thủ tách s = xyz", WARN), ("bạn chọn i sao cho xyⁱz ∉ L", CYAN)]
        gg = VGroup(*[VGroup(RoundedRectangle(width=6.8, height=0.75, corner_radius=0.15, color=col, stroke_width=2.2),
                             txt(f"{i + 1}.  {t}", 21, col)).move_to([0, 4.4 - 1.05 * i, 0]) for i, (t, col) in enumerate(g)])
        nt = txt("bạn thắng với mọi cách tách của đối thủ ⇒ L không chính quy", 19, GOLD).move_to([0, 0.0, 0])
        self.beat("game", "Trò chơi đối kháng: bạn phải thắng mọi cách tách",
                  "Dùng bổ đề để chứng minh một ngôn ngữ không chính quy giống như một trò chơi hai người. Đối thủ chọn p. Bạn chọn chuỗi s phụ thuộc p. Đối thủ tách s thành x, y, z theo cách có lợi nhất cho họ. Bạn chọn số lần bơm i để phá vỡ. Nếu bạn thắng với mọi cách tách thì ngôn ngữ không chính quy.",
                  title="Trò chơi đối kháng")
        for k in range(4):
            self.adv(1.6, FadeIn(gg[k]))
            self.pulse(gg[k].get_left() + RIGHT * 0.3, g[k][1], r=0.5)
        self.adv(1.0, FadeIn(nt))
        self.later(gg, nt)

        # 5 ---- chọn s
        s5 = row([("0", CYAN)] * 5 + [("1", PEACH)] * 5, 3.8, step=0.62)
        n5 = VGroup(mono("s = 0ᵖ 1ᵖ     (p = 5)", 24, GOLD), txt("s ∈ L và |s| = 2p ≥ p ✓", 21, LIME),
                    txt("viết s theo p, không chọn p cụ thể", 20, SOFT)).arrange(DOWN, buff=0.35).move_to([0, 1.6, 0])
        self.beat("choose", "Bạn chọn s = 0ᵖ1ᵖ",
                  "Bạn chọn chuỗi s bằng p số không rồi p số một. Chuỗi này thuộc ngôn ngữ và dài hai p, đủ dài. Lưu ý, phải viết s theo p, vì p là ẩn số do đối thủ đưa ra. Ở hình, p bằng năm chỉ để minh họa.",
                  title="Chọn chuỗi s")
        self.adv(2.0, FadeIn(s5, lag_ratio=0.12))
        for k in range(3):
            self.adv(1.2, FadeIn(n5[k]))
        self.pen(rect_points(s5, 0.15), 3.0, GOLD, trail=0.6)
        self.adv(2.5)
        self.later(s5, n5)

        # 6 ---- tách
        s6 = row([("0", CYAN), ("0", CYAN), ("0", PEACH), ("0", LIME), ("0", LIME)] + [("1", SOFT)] * 5, 3.8, step=0.62)
        lb = VGroup(mono("x", 22, CYAN).move_to([s6[0].get_center()[0] / 2 + s6[1].get_center()[0] / 2, 3.1, 0]),
                    mono("y", 22, PEACH).move_to([s6[2].get_center()[0], 3.1, 0]),
                    mono("z", 22, SOFT).move_to([(s6[3].get_center()[0] + s6[9].get_center()[0]) / 2, 3.1, 0]))
        n6 = VGroup(txt("|xy| ≤ p ⇒ x và y nằm trong p số 0 đầu tiên", 20, INK), mono("y = 0ᵏ,  k ≥ 1", 24, PEACH)
                    ).arrange(DOWN, buff=0.32).move_to([0, 1.6, 0])
        self.beat("split", "Đối thủ tách xyz, nhưng y chỉ toàn số 0",
                  "Đối thủ phải tách s thành x, y, z với x và y nằm trong p ký tự đầu. Mà p ký tự đầu toàn là số không, nên y cũng toàn số không, giả sử k số không với k lớn hơn hoặc bằng một. Dù đối thủ chọn cách nào, y vẫn có dạng đó.",
                  title="Đối thủ tách xyz")
        self.adv(1.5, FadeIn(s6))
        for k in range(3):
            self.adv(0.8, FadeIn(lb[k]))
        self.pen(rect_points(VGroup(*s6[:2]), 0.1), 1.0, CYAN, trail=0.6)
        self.pen(rect_points(s6[2], 0.1), 1.0, PEACH, trail=0.6, delay=1.0)
        self.adv(2.2)
        self.adv(0.8, FadeIn(n6[0]))
        self.adv(1.0, FadeIn(n6[1]))
        self.orbit_box(n6[1], PEACH, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(s6, lb, n6)

        # 7 ---- bơm i=2
        s7 = row([("0", CYAN), ("0", CYAN), ("0", PEACH), ("0", PEACH), ("0", LIME), ("0", LIME)] + [("1", SOFT)] * 5, 3.8, step=0.6, w=0.5)
        n7 = VGroup(mono("i = 2:  x y² z = 0ᵖ⁺ᵏ 1ᵖ", 23, GOLD), mono("ở hình: 6 số 0, 5 số 1", 21, INK)
                    ).arrange(DOWN, buff=0.35).move_to([0, 2.0, 0])
        self.beat("pump", "Bạn bơm i = 2: thêm một vòng y",
                  "Bây giờ bạn chọn i bằng hai, lặp y thêm một lần. Chuỗi mới là p cộng k số không, rồi p số một. Trong hình minh họa, sáu số không đứng trước năm số một. Số không đã nhiều hơn số một.",
                  title="Bơm i = 2")
        self.adv(1.5, FadeIn(s7))
        self.pulse(s7[3].get_center(), PEACH, r=0.6)
        self.adv(1.0)
        self.adv(1.0, FadeIn(n7[0]))
        self.adv(1.0, FadeIn(n7[1]))
        self.pen(rect_points(VGroup(*s7[:6]), 0.12), 2.0, CYAN, trail=0.6)
        self.pen(rect_points(VGroup(*s7[6:]), 0.12), 2.0, PEACH, trail=0.6, delay=2.0)
        self.adv(4.5)
        self.later(s7, n7)

        # 8 ---- mâu thuẫn
        n8 = VGroup(mono("p + k  >  p   (vì k ≥ 1)", 24, WARN), mono("0ᵖ⁺ᵏ 1ᵖ ∉ L", 26, WARN),
                    txt("mâu thuẫn với bổ đề bơm", 22, INK), txt("⇒ L = {0ⁿ1ⁿ} KHÔNG chính quy", 24, LIME)
                    ).arrange(DOWN, buff=0.4).move_to([0, 3.4, 0])
        self.beat("contra", "Mâu thuẫn: số 0 nhiều hơn số 1",
                  "Vì k ít nhất là một nên p cộng k lớn hơn p, chuỗi mới có số không nhiều hơn số một, không thuộc ngôn ngữ. Điều này trái với bổ đề bơm. Vậy giả sử ban đầu sai: ngôn ngữ không có dạng n không rồi n một không chính quy.",
                  title="Mâu thuẫn")
        for k in range(4):
            self.adv(1.5, FadeIn(n8[k], shift=UP * 0.2))
            self.pulse(n8[k].get_left(), [WARN, WARN, INK, LIME][k], r=0.5)
        self.orbit_box(n8[3], LIME, pad=0.25, period=5.0)
        self.adv(2.5)
        self.later(n8)

        # 9 ---- lưu ý
        w = VGroup(txt("điều kiện CẦN, không phải điều kiện ĐỦ", 21, WARN),
                   txt("chỉ dùng để chứng minh KHÔNG chính quy", 20, INK),
                   txt("không chọn p cụ thể; khóa y bằng |xy| ≤ p", 20, CYAN),
                   txt("thử cả bơm lên (i = 2) lẫn bơm xuống (i = 0)", 20, LIME),
                   txt("hệ quả: regex thuần không kiểm được ngoặc ((( ))) lồng nhau", 19, GOLD)
                   ).arrange(DOWN, buff=0.38).move_to([0, 3.2, 0])
        self.beat("warning", "Lưu ý khi dùng bổ đề bơm",
                  "Vài lưu ý. Bổ đề chỉ là điều kiện cần, nên chỉ dùng để chứng minh không chính quy, không dùng để chứng minh chính quy. Đừng chọn p cụ thể. Dùng điều kiện x y nhỏ hơn hoặc bằng p để khóa y. Thử cả bơm lên và bơm xuống. Hệ quả thực tế là biểu thức chính quy thuần không kiểm tra được ngoặc lồng nhau.",
                  title="Lưu ý")
        for k in range(5):
            self.adv(1.3, FadeIn(w[k], shift=UP * 0.15))
        self.pen(rect_points(w[0], 0.2), 2.0, WARN, trail=0.6)
        self.adv(2.5)
        self.later(w)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("DFA p trạng thái ⇒ chuỗi dài có vòng lặp để bơm", 20, CYAN),
                   txt("chứng minh phản chứng: bạn thắng mọi cách tách", 20, LIME),
                   txt("{0ⁿ1ⁿ} không chính quy", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("L = { 0ᵐ1ⁿ : m > n }.", 21, INK),
                    txt("Chọn s = 0^(p+1) 1^p: nên bơm i bằng bao nhiêu?", 20, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: DFA có p trạng thái thì chuỗi dài luôn có vòng lặp để bơm; muốn chứng minh không chính quy, bạn phải thắng mọi cách tách của đối thủ. Đố bạn: với ngôn ngữ m không, n một, trong đó m lớn hơn n, chọn s là p cộng một số không rồi p số một. Nên bơm i bằng bao nhiêu để phá?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
