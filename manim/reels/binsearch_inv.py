"""Reel 9:16 - Tìm kiếm nhị phân, bất biến vòng lặp, tính dừng, tiền điều kiện và lỗi biên L<R (14-01)."""
from glow_reel import *  # noqa: F401,F403

A = [3, 7, 11, 15, 19, 23, 31, 42]
Y = 3.7


def cx(i):
    return -3.15 + 0.9 * i


class BinsearchInv(GlowReel):
    REEL_TITLE = "Tìm 23 trong 8 thẻ"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel tìm kiếm nhị phân và bất biến vòng lặp (14-01)."

    def cards(self, vals, col=SOFT):
        return VGroup(*[cell(v, [cx(i), Y, 0], w=0.8, h=0.8, color=col, size=24) for i, v in enumerate(vals)])

    def marker(self, name, i, col, dy):
        tri = Triangle(color=col, fill_color=col, fill_opacity=1).scale(0.13).move_to([cx(i), Y - 0.62 - dy, 0])
        lab = mono(name, 18, col).next_to(tri, DOWN, buff=0.06)
        return VGroup(tri, lab)

    def bracket(self, l, r, col=LIME):
        return SurroundingRectangle(VGroup(*[self.cs[i] for i in range(l, r + 1)]), color=col, buff=0.08, corner_radius=0.1)

    def construct(self):
        self.setup_reel()
        self.cs = self.cards(A)
        idx = VGroup(*[mono(str(i), 16, DIM).move_to([cx(i), Y + 0.62, 0]) for i in range(8)])

        # 1 ---- hook
        q = VGroup(txt("8 thẻ đã xếp tăng dần. Tìm số 23.", 24, INK),
                   txt("Phải lật ít nhất bao nhiêu thẻ?", 24, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 1.2, 0])
        self.beat("hook", "Một trò chơi đoán số rất quen",
                  "Tám thẻ số úp xuống, đã xếp tăng dần từ trái sang phải. Ta cần tìm số 23. Mỗi lần chỉ được lật một thẻ. Hỏi: phải lật ít nhất bao nhiêu thẻ mới chắc chắn tìm ra?",
                  FadeIn(self.cs, lag_ratio=0.12), FadeIn(idx))
        self.pen([[cx(0) - 0.5, Y + 0.5, 0], [cx(7) + 0.5, Y + 0.5, 0], [cx(7) + 0.5, Y - 0.5, 0], [cx(0) - 0.5, Y - 0.5, 0], [cx(0) - 0.5, Y + 0.5, 0]], 3.0, CYAN, trail=0.6, lit=False)
        self.adv(3.2, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.later(q)

        # 2 ---- tuyến tính
        cnt = ValueTracker(0)
        num = always_redraw(lambda: mono(f"số lần so sánh: {int(round(cnt.get_value()))}", 26, PEACH).move_to([0, 1.2, 0]))
        self.beat("linear", "Cách ngây thơ: lật lần lượt từ trái sang",
                  "Cách ngây thơ nhất là lật từ trái sang phải: 3, 7, 11, 15, 19, rồi 23. Mất sáu lần so sánh. Với một tỷ thẻ, trường hợp xấu nhất là một tỷ lần. Ta chưa dùng tới chuyện các thẻ đã được xếp thứ tự.",
                  title="Tìm tuyến tính")
        self.add(num)
        for i in range(6):
            self.pen([[cx(i), Y + 0.9, 0], [cx(i), Y + 0.45, 0]], 0.5, PEACH, lit=False, pulse_end=True, pulse_r=0.45)
            self.adv(0.6)
            self.adv(0.5, self.cs[i][0].animate.set_stroke(LIME if A[i] == 23 else PEACH), cnt.animate.set_value(i + 1))
        self.pulse(self.cs[5].get_center(), LIME, r=0.8)
        self.adv(1.0)
        self.later(num)

        # 3 ---- bất biến
        inv = VGroup(txt("Bất biến I:", 24, LIME),
                     txt("nếu 23 có trong mảng thì nó nằm trong đoạn [L, R]", 22, INK)).arrange(DOWN, buff=0.18).move_to([0, 1.2, 0])
        mL, mR = self.marker("L", 0, CYAN, 0), self.marker("R", 7, PEACH, 0)
        br = self.bracket(0, 7)
        self.beat("inv", "Bất biến: đáp án luôn nằm trong đoạn [L, R]",
                  "Tìm kiếm nhị phân giữ một lời hứa gọi là bất biến vòng lặp: nếu 23 có trong mảng, nó chắc chắn nằm giữa hai chỉ số L và R. Ban đầu L bằng 0, R bằng 7, cả mảng, nên lời hứa hiển nhiên đúng.",
                  *[c[0].animate.set_stroke(SOFT) for c in self.cs], FadeIn(mL), FadeIn(mR), title="Bất biến vòng lặp")
        self.adv(0.8, Create(br))
        self.adv(0.8, FadeIn(inv))
        self.orbit(rect_points(br, 0.05), 5.0, LIME)
        self.adv(2.0)
        self.later(inv)

        # 4 ---- bước 1
        mM = self.marker("mid", 3, GOLD, 0.55)
        f4 = mono("mid = ⌊(0+7)/2⌋ = 3,  A[3] = 15 < 23", 22, GOLD).move_to([0, 1.2, 0])
        f4b = txt("23 không thể ở bên trái → L = 4. Bất biến vẫn đúng", 22, LIME).move_to([0, 0.5, 0])
        self.beat("step1", "Bước 1: lật thẻ giữa, loại cả nửa trái",
                  "Bước một: lật thẻ ở giữa, chỉ số 3, được 15. 15 nhỏ hơn 23, mà mảng tăng dần, nên mọi thẻ bên trái 15 đều nhỏ hơn 23. Loại hết nửa trái trong một lần, đặt L bằng 4. Lời hứa vẫn giữ nguyên.",
                  FadeIn(mM), title="Bước 1")
        self.pulse(self.cs[3].get_center(), GOLD, r=0.7)
        self.adv(0.6, self.cs[3][0].animate.set_stroke(GOLD), FadeIn(f4))
        self.adv(1.5)
        self.pen([[cx(3), Y - 0.45, 0], [cx(0), Y - 0.45, 0]], 1.2, WARN, lit=False, trail=0.6)
        self.adv(1.3, *[self.cs[i].animate.set_opacity(0.25) for i in range(4)])
        nbr = self.bracket(4, 7)
        self.adv(0.9, mL.animate.move_to([cx(4), mL.get_y(), 0]), Transform(br, nbr))
        self.adv(0.6, FadeIn(f4b))
        self.later(f4, f4b)

        # 5 ---- bước 2
        f5 = mono("mid = ⌊(4+7)/2⌋ = 5,  A[5] = 23 = x", 22, LIME).move_to([0, 1.2, 0])
        f5b = txt("tìm thấy sau 2 lần so sánh (tuyến tính: 6)", 24, GOLD).move_to([0, 0.5, 0])
        self.beat("step2", "Bước 2: thẻ giữa đoạn mới chính là 23",
                  "Bước hai: giữa đoạn từ 4 tới 7 là chỉ số 5. Lật ra 23, đúng số cần tìm. Chỉ hai lần so sánh, so với sáu lần của cách lật lần lượt. Mỗi lần lật, ta vứt đi một nửa số thẻ còn nghi ngờ.",
                  mM.animate.move_to([cx(5), mM.get_y(), 0]), title="Bước 2")
        self.pulse(self.cs[5].get_center(), LIME, r=0.9)
        self.adv(0.6, self.cs[5][0].animate.set_stroke(LIME).set_fill(LIME, 0.25), FadeIn(f5))
        self.adv(1.8)
        self.adv(0.6, FadeIn(f5b))
        self.orbit_box(f5b, GOLD, period=5.0)
        self.later(f5, f5b, mL, mR, mM, br)

        # 6 ---- tính dừng
        lens = [8, 4, 2, 1]
        bars = VGroup(*[Rectangle(width=0.55 * n, height=0.4, fill_color=spectral_n(k, 4), fill_opacity=0.85, stroke_width=0)
                        .move_to([-3.6, 1.6 - 0.65 * k, 0], aligned_edge=LEFT) for k, n in enumerate(lens)])
        bl = VGroup(*[mono(f"R − L + 1 = {n}", 20, INK).next_to(bars[k], RIGHT, buff=0.25) for k, n in enumerate(lens)])
        n6 = txt("số nguyên dương giảm ngặt → vòng lặp chắc chắn dừng", 22, LIME).move_to([0, -1.3, 0])
        self.beat("halt", "Tính dừng: độ dài đoạn giảm ngặt mỗi bước",
                  "Làm sao chắc vòng lặp không chạy mãi? Nhìn độ dài đoạn R trừ L cộng 1: tám, bốn, hai, một. Đó là một số nguyên dương giảm ngặt sau mỗi bước, mà số nguyên dương không thể giảm mãi. Vòng lặp chắc chắn dừng.",
                  *[c.animate.set_opacity(1) for c in self.cs], *[c[0].animate.set_stroke(SOFT).set_fill(CELL, 1) for c in self.cs],
                  title="Tính dừng")
        for k in range(4):
            self.pen([bars[k].get_left(), bars[k].get_right()], 0.8, spectral_n(k, 4), lit=False, pulse_end=True, pulse_r=0.35)
            self.adv(1.0, GrowFromEdge(bars[k], LEFT), FadeIn(bl[k]))
        self.adv(0.7, FadeIn(n6))
        self.later(bars, bl, n6)

        # 7 ---- tiền điều kiện
        U = [15, 3, 42, 23, 7, 31, 11, 19]
        uc = self.cards(U, WARN)
        f7 = mono("mid = 3: A[3] = 23 ✓ (may mắn)", 22, SOFT).move_to([0, 1.3, 0])
        f7b = mono("tìm 7: mid=3, 23 > 7 → R = 2 → hụt!", 22, WARN).move_to([0, 0.6, 0])
        n7 = txt("tiền điều kiện: mảng phải được sắp xếp", 24, GOLD).move_to([0, -0.3, 0])
        self.beat("pre", "Tiền điều kiện: mảng phải đã sắp xếp",
                  "Bất biến dựa trên một tiền điều kiện: mảng phải được sắp xếp. Xáo trộn các thẻ rồi tìm số 7. Lật thẻ giữa được 23, lớn hơn 7, ta vứt nửa phải, nhưng số 7 lại nằm ở nửa phải. Code không báo lỗi, chỉ lặng lẽ trả sai.",
                  ReplacementTransform(self.cs, uc), title="Tiền điều kiện")
        self.adv(1.0)
        mm = self.marker("mid", 3, GOLD, 0.0)
        self.adv(0.6, FadeIn(mm), FadeIn(f7b))
        self.pulse(uc[3].get_center(), GOLD, r=0.7)
        self.adv(1.2)
        self.pen([[cx(3), Y - 0.45, 0], [cx(7), Y - 0.45, 0]], 1.2, WARN, lit=False, trail=0.6)
        self.adv(1.3, *[uc[i].animate.set_opacity(0.25) for i in range(4, 8)])
        self.pulse(uc[4].get_center(), WARN, r=0.8)
        self.adv(0.8, uc[4].animate.set_opacity(1))
        self.adv(0.4, uc[4][0].animate.set_stroke(WARN).set_fill(WARN, 0.3))
        self.adv(0.7, FadeIn(n7))
        self.later(f7b, n7, mm)

        # 8 ---- một tỷ
        cs2 = self.cards(A)
        st = ValueTracker(0)
        W = 6.8
        bar = Rectangle(width=W, height=0.5, fill_color=CYAN, fill_opacity=0.8, stroke_width=0).move_to([0, 1.6, 0])
        num8 = always_redraw(lambda: mono(f"bước {int(round(st.get_value()))}:  còn ≈ {max(1, round(1e9 / 2 ** st.get_value())):,} thẻ".replace(",", "."), 22, INK).move_to([0, 0.8, 0]))
        n8 = txt("⌊log₂ 10⁹⌋ + 1 = 30 lần so sánh", 26, GOLD).move_to([0, -0.2, 0])
        self.beat("billion", "Một tỷ thẻ: chỉ cần 30 lần lật",
                  "Giờ phóng lên một tỷ thẻ đã sắp xếp. Mỗi bước, đoạn còn nghi ngờ co lại một nửa: năm trăm triệu, hai trăm năm mươi triệu, rồi cứ thế. Chỉ sau ba mươi bước là còn đúng một thẻ. Ba mươi, so với một tỷ.",
                  ReplacementTransform(uc, cs2), FadeIn(bar), title="Một tỷ thẻ")
        self.add(num8)
        for k in range(1, 31):
            self.adv(0.27, st.animate.set_value(k), bar.animate.stretch_to_fit_width(max(W / 2 ** k, 0.02)).move_to([0, 1.6, 0]))
        self.pulse([0, 1.6, 0], GOLD, r=0.8)
        self.adv(0.7, FadeIn(n8))
        self.orbit_box(n8, GOLD, period=5.0)
        self.later(bar, num8, n8)

        # 9 ---- lỗi biên
        code = mono("while L < R:   ← sai một ký tự", 22, WARN).move_to([0, 1.4, 0])
        trace = VGroup(*[mono(s, 20, INK) for s in ["mid 3: 15 < 42 → L = 4", "mid 5: 23 < 42 → L = 6",
                                                      "mid 6: 31 < 42 → L = 7", "L = R = 7 → thoát: 'không thấy'"]]).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([0, -0.2, 0])
        trace[-1].set_color(WARN)
        fix = mono("sửa: while L ≤ R → xét mid 7 → thấy 42", 22, LIME).move_to([0, -1.6, 0])
        mL9, mR9 = self.marker("L", 0, CYAN, 0), self.marker("R", 7, PEACH, 0)
        self.beat("edge", "Lỗi kinh điển: L < R hay L ≤ R?",
                  "Một lỗi kinh điển: viết while L nhỏ hơn R thay vì nhỏ hơn hoặc bằng. Tìm 42, thẻ cuối cùng. L nhảy lên 4, rồi 6, rồi 7. Lúc này L bằng R, vòng lặp thoát mà chưa hề lật thẻ 7. Bất biến giúp ta thấy chỗ sai.",
                  FadeIn(code), FadeIn(mL9), FadeIn(mR9), title="Lỗi biên")
        for k, l in enumerate([4, 6, 7]):
            self.adv(0.5, FadeIn(trace[k]))
            self.adv(0.8, mL9.animate.move_to([cx(l), mL9.get_y(), 0]))
        self.adv(0.6, FadeIn(trace[3]))
        self.pulse(cs2[7].get_center(), WARN, r=0.8)
        self.adv(1.2)
        self.adv(0.6, FadeIn(fix))
        self.pulse(cs2[7].get_center(), LIME, r=0.8)
        self.adv(0.6, cs2[7][0].animate.set_stroke(LIME))
        self.later(code, trace, fix, mL9, mR9, cs2, idx)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("Tiền điều kiện: mảng đã sắp xếp", 22, GOLD),
                   txt("Bất biến: x ∈ A ⇒ x nằm trong [L, R]", 22, LIME),
                   txt("Dừng: R − L + 1 giảm ngặt;  ≤ ⌊log₂ n⌋ + 1 bước", 22, CYAN)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Tìm x = 8 trong [3, 7, 11, 15, 19, 23, 31, 42].", 22, INK),
                    txt("Những mid nào được xét? Cuối cùng L, R bằng mấy?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: tiền điều kiện là mảng đã sắp xếp, bất biến giữ đáp án trong đoạn L R, và độ dài đoạn giảm ngặt nên thuật toán dừng sau khoảng log hai của n bước. Đố bạn: tìm số 8 trong mảng này. Những chỉ số mid nào được xét, và cuối cùng L, R bằng bao nhiêu?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.35, period=7.0)
        self.end()
