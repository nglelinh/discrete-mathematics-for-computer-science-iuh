"""Reel 9:16 - Đếm không gian khóa, bit entropy và thời gian phá mật khẩu (07-06)."""
from glow_reel import *  # noqa: F401,F403

RNG = np.random.default_rng(706)
LO, HI = -5.0, 12.0          # log10(giây) trên trục thời gian
X0, X1 = -1.2, 4.1           # vị trí x của trục


def tx(lg):
    return X0 + (lg - LO) / (HI - LO) * (X1 - X0)


class CrackTime(GlowReel):
    REEL_TITLE = "Mật khẩu sống được bao lâu?"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel đếm không gian khóa, entropy và thời gian phá (07-06)."

    def tbar(self, label, secs, txt_time, y, col):
        lg = np.log10(secs)
        lab = txt(label, 19, INK).move_to([-2.85, y, 0])
        bar = Rectangle(width=max(tx(lg) - X0, 0.05), height=0.36, stroke_width=0, fill_color=col,
                        fill_opacity=0.85).move_to([X0, y, 0], aligned_edge=LEFT)
        tt = txt(txt_time, 18, col).next_to(bar, RIGHT, buff=0.1)
        if tt.get_right()[0] > 4.35:
            tt.next_to(bar.get_right(), LEFT, buff=0.08).set_color(NAVY_EDGE)
        return VGroup(lab, bar, tt)

    def grow(self, g, col):
        lab, bar, tt = g
        self.adv(0.35, FadeIn(lab))
        self.pen([bar.get_left(), bar.get_right()], 0.9, col, lit=False, trail=0.5, pulse_end=True, pulse_r=0.4)
        self.adv(0.95, GrowFromEdge(bar, LEFT))
        self.adv(0.35, FadeIn(tt))

    def axis(self, y):
        ln = Line([X0, y, 0], [X1, y, 0], color=DIM, stroke_width=2)
        ticks = VGroup()
        for lg, s in [(-4, "0,1 ms"), (0, "1 s"), (np.log10(86400), "1 ngày"), (np.log10(3.15e7), "1 năm"),
                      (np.log10(3.15e10), "1000 năm")]:
            ticks.add(Line([tx(lg), y - 0.07, 0], [tx(lg), y + 0.07, 0], color=DIM, stroke_width=2))
            ticks.add(txt(s, 15, SOFT).move_to([tx(lg), y - 0.3, 0]))
        return VGroup(ln, ticks)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: 8 ô chữ thường quay
        xs = [(-3.5 + k) * 0.92 for k in range(8)]
        slots = VGroup(*[cell("a", [x, 4.0, 0], w=0.78, h=0.95, color=CYAN, size=32) for x in xs])
        gpu = txt("GPU: 10¹⁰ lần thử mỗi giây", 24, PEACH).move_to([0, 2.5, 0])
        hk = txt("8 chữ thường ngẫu nhiên: ~10 giây", 26, WARN).move_to([0, 1.5, 0])
        self.beat("hook", "8 chữ thường: bị phá trong ~10 giây",
                  "Một mật khẩu tám chữ cái thường, chọn hoàn toàn ngẫu nhiên. Nghe có vẻ chắc chắn. Nhưng một dàn GPU thử mười tỷ mật khẩu mỗi giây sẽ đoán ra trung bình chỉ trong khoảng mười giây. Hãy đếm để xem vì sao.",
                  FadeIn(slots))
        self.pen(rect_points(slots, 0.15), 2.0, CYAN, trail=0.6)
        for r in range(8):
            new = VGroup(*[cell(chr(97 + int(RNG.integers(26))), slots[k].get_center(), w=0.78, h=0.95, color=CYAN,
                                size=32) for k in range(8)])
            self.adv(0.3, *[Transform(slots[k], new[k]) for k in range(8)])
        self.adv(0.6, FadeIn(gpu))
        self.adv(0.6, FadeIn(hk))
        self.pulse(hk.get_center(), WARN, r=1.1)

        # 2 ---- không gian khóa
        prod = mono("26 × 26 × 26 × 26 × 26 × 26 × 26 × 26", 20, CYAN).move_to([0, 2.75, 0])
        k2 = mono("26⁸ = 208 827 064 576 ≈ 2,09·10¹¹", 24, GOLD).move_to([0, 1.8, 0])
        self.beat("space", "Không gian khóa: 26⁸ ≈ 2,09·10¹¹",
                  "Quy tắc nhân: mỗi ô có 26 lựa chọn, tám ô độc lập, nên có 26 mũ 8 mật khẩu, khoảng 209 tỷ. Con số trông lớn, nhưng với máy tính hiện đại thì chưa là gì.",
                  FadeOut(gpu), FadeOut(hk), title="Đếm không gian khóa")
        for k in range(8):
            self.pulse(slots[k].get_center(), CYAN, r=0.55)
            self.adv(0.4, slots[k][1].animate.become(mono("26", 22, GOLD).move_to(slots[k].get_center())))
        self.adv(0.6, FadeIn(prod))
        self.adv(0.8, FadeIn(k2))
        self.orbit_box(k2, GOLD, period=5.0)
        self.later(prod, k2)

        # 3 ---- entropy
        bits = VGroup(*[Square(side_length=0.3, stroke_width=1, stroke_color=DIM, fill_color=CELL, fill_opacity=1)
                        for _ in range(64)]).arrange_in_grid(rows=4, cols=16, buff=0.07).move_to([0, 2.15, 0])
        h3 = mono("H = 8 · log₂ 26 ≈ 8 · 4,70 = 37,6 bit", 22, GOLD).move_to([0, 0.75, 0])
        n3 = txt("mỗi bit thêm vào nhân đôi công sức", 20, SOFT).move_to([0, 0.15, 0])
        self.beat("entropy", "Entropy: 8 · log₂ 26 ≈ 37,6 bit",
                  "Đổi sang bit để dễ so sánh: lấy log cơ số 2 của không gian khóa. Mỗi chữ thường mang khoảng 4 phẩy 7 bit, tám chữ là 37 phẩy 6 bit. Mỗi bit thêm vào nhân đôi công sức của kẻ tấn công.",
                  FadeIn(bits), title="Bit entropy")
        for k in range(38):
            col = CYAN if k < 37 else GOLD
            self.adv(0.12, bits[k].animate.set_fill(col, 0.9 if k < 37 else 0.5))
        self.pulse(bits[37].get_center(), GOLD, r=0.5)
        self.adv(0.6, FadeIn(h3))
        self.adv(0.5, FadeIn(n3))
        self.later(bits, h3, n3)

        # 4 ---- thời gian
        f4 = VGroup(mono("trung bình thử 1/2 không gian", 20, SOFT),
                    mono("2,09·10¹¹ / (2 · 10¹⁰) ≈ 10,4 giây", 24, WARN)).arrange(DOWN, buff=0.2).move_to([0, 2.6, 0])
        clock = mono("0,0 s", 40, WARN).move_to([0, 1.2, 0])
        self.beat("time", "Chia cho tốc độ thử: ≈ 10,4 giây",
                  "Tính thời gian: trung bình kẻ tấn công phải thử một nửa không gian. 209 tỷ chia hai, chia mười tỷ mỗi giây, ra khoảng 10 phẩy 4 giây. Đồng hồ chưa kịp chạy hết một quảng cáo.",
                  FadeIn(f4), title="Thời gian phá")
        tv = ValueTracker(0.0)
        clock.add_updater(lambda m: m.become(mono(f"{tv.get_value():.1f} s".replace(".", ","), 40, WARN).move_to([0, 1.2, 0])))
        self.add(clock)
        self.pen(ring_points([0, 1.2, 0], 1.6, 0.6), 4.0, WARN, trail=0.6)
        self.adv(4.2, tv.animate(rate_func=linear).set_value(10.4))
        clock.clear_updaters()
        self.pulse(clock.get_center(), WARN, r=1.2)
        self.adv(0.4)
        self.later(slots, f4, clock)

        # 5 ---- passphrase
        words = VGroup(*[cell(w, [x, 4.2, 0], w=1.75, h=0.75, color=MINT, size=22, font=BODY_FONT)
                         for w, x in zip(["ngựa", "pin", "đúng", "ghim"], [-3.0, -1.0, 1.0, 3.0])])
        p5 = VGroup(mono("từ điển 2048 = 2¹¹ từ", 22, MINT),
                    mono("4 từ: (2¹¹)⁴ = 2⁴⁴  → 44 bit", 22, INK),
                    mono("GPU: ≈ 14,7 phút", 24, PEACH),
                    mono("5 từ: 55 bit → ≈ 21 ngày", 24, LIME)).arrange(DOWN, buff=0.24).move_to([0, 1.75, 0])
        self.beat("passphrase", "4 từ ngẫu nhiên: 2⁴⁴, 44 bit",
                  "So với một passphrase gồm bốn từ chọn ngẫu nhiên từ từ điển 2048 từ. Mỗi từ mang 11 bit, bốn từ là 44 bit, GPU cần trung bình gần 15 phút. Thêm một từ nữa là 55 bit, khoảng 21 ngày. Độ dài thắng độ phức tạp.",
                  FadeIn(words), title="Passphrase")
        for k in range(4):
            self.pulse(words[k].get_center(), MINT, r=0.7)
            self.adv(0.4)
        for k in range(4):
            self.adv(0.7, FadeIn(p5[k]))
        self.orbit_box(p5[3], LIME, period=5.0)
        self.later(words, p5)

        # 6 ---- lý thuyết vs thực tế
        bar_t = Rectangle(width=52.4 / 60 * 7, height=0.5, stroke_width=0, fill_color=CYAN, fill_opacity=0.85)
        bar_r = Rectangle(width=20 / 60 * 7, height=0.5, stroke_width=0, fill_color=WARN, fill_opacity=0.85)
        bar_t.move_to([-3.5, 3.6, 0], aligned_edge=LEFT)
        bar_r.move_to([-3.5, 1.9, 0], aligned_edge=LEFT)
        l_t = txt("94⁸ ≈ 6,1·10¹⁵ → 52,4 bit (lý thuyết)", 21, CYAN).next_to(bar_t, UP, buff=0.15).align_to(bar_t, LEFT)
        l_r = txt("Tên + NămSinh + ! ≈ 10⁶ → 20 bit (thực tế)", 21, WARN).next_to(bar_r, UP, buff=0.15).align_to(bar_r, LEFT)
        e6 = mono("10⁶ / (2·10¹⁰) ≈ 0,05 ms", 24, WARN).move_to([0, 0.6, 0])
        self.beat("pattern", "Không gian THỰC tế mới đáng đếm",
                  "Một mật khẩu tám ký tự đủ chữ hoa, chữ thường, số và ký hiệu có 94 mũ 8 khả năng, 52 bit trên lý thuyết. Nhưng nếu người dùng chọn theo mẫu tên cộng năm sinh cộng chấm than, chỉ còn khoảng một triệu khả năng, 20 bit, phá trong 0 phẩy 05 mili giây.",
                  title="Lý thuyết và thực tế")
        self.adv(0.4, FadeIn(l_t))
        self.pen([bar_t.get_left(), bar_t.get_right()], 1.4, CYAN, lit=False, pulse_end=True)
        self.adv(1.5, GrowFromEdge(bar_t, LEFT))
        self.adv(0.4, FadeIn(l_r))
        self.pen([bar_r.get_left(), bar_r.get_right()], 0.8, WARN, lit=False, pulse_end=True)
        self.adv(0.9, GrowFromEdge(bar_r, LEFT))
        self.adv(0.7, FadeIn(e6))
        self.pulse(e6.get_center(), WARN, r=1.0)
        self.later(bar_t, bar_r, l_t, l_r, e6)

        # 7 ---- băm chậm
        ax7 = self.axis(1.0)
        b1 = self.tbar("MD5, 10¹⁰/s", 3.05e5, "≈ 3,5 ngày", 3.6, WARN)
        b2 = self.tbar("bcrypt, 10⁴/s", 3.05e11, "≈ 9 700 năm", 2.4, LIME)
        n7 = txt("cùng 94⁸ khóa, chỉ đổi hàm băm", 22, SOFT).move_to([0, 4.7, 0])
        self.beat("slowhash", "Băm chậm: 3,5 ngày → 9 700 năm",
                  "Tốc độ thử phụ thuộc hàm băm máy chủ dùng. Cùng không gian 94 mũ 8: với MD5 nhanh, GPU mất khoảng 3 phẩy 5 ngày. Với bcrypt hay Argon2 chỉ vài nghìn lần thử mỗi giây, con số nhảy lên gần mười nghìn năm.",
                  FadeIn(ax7), FadeIn(n7), title="Hàm băm chậm")
        self.grow(b1, WARN)
        self.grow(b2, LIME)
        self.orbit_box(b2[2], LIME, pad=0.15, period=4.0)
        self.later(ax7, b1, b2, n7)

        # 8 ---- OTP
        otp = VGroup(*[cell(str(int(RNG.integers(10))), [(-2.5 + k) * 0.85, 4.2, 0], w=0.72, h=0.9, color=PEACH,
                            size=30) for k in range(6)])
        o8 = VGroup(mono("10⁶ mã ≈ 20 bit", 22, PEACH),
                    mono("không giới hạn: 10⁶/10¹⁰ = 0,1 ms", 21, WARN),
                    mono("5 lần/phút: TB ≈ 69 ngày", 22, MINT),
                    mono("khóa sau 5 lần sai: 5/10⁶ = 0,0005%", 22, LIME)).arrange(DOWN, buff=0.24).move_to([0, 1.9, 0])
        self.beat("otp", "OTP 6 số chỉ an toàn nhờ rate-limit",
                  "Mã OTP sáu chữ số chỉ có một triệu khả năng, khoảng 20 bit, nếu thử thoải mái thì mất 0 phẩy 1 mili giây. Thứ bảo vệ nó là giới hạn số lần thử: 5 lần mỗi phút cần trung bình 69 ngày, và khóa sau 5 lần sai thì cơ hội chỉ còn 5 phần triệu.",
                  FadeIn(otp), title="OTP và giới hạn thử")
        self.pen(rect_points(otp, 0.15), 1.6, PEACH, trail=0.6)
        self.adv(1.7)
        for k in range(4):
            self.adv(0.75, FadeIn(o8[k]))
        self.orbit_box(o8[3], LIME, period=5.0)
        self.later(otp, o8)

        # 9 ---- tổng kết trên một trục
        ax9 = self.axis(-0.45)
        rows = [("Tên+Năm+!", 5e-5, "0,05 ms", WARN), ("8 chữ thường", 10.4, "10 s", WARN),
                ("4 từ", 880, "15 phút", PEACH), ("94⁸, MD5", 3.05e5, "3,5 ngày", PEACH),
                ("5 từ", 1.8e6, "21 ngày", MINT), ("94⁸, bcrypt", 3.05e11, "9 700 năm", LIME)]
        bars = [self.tbar(a, s, t, 4.6 - 0.8 * k, c) for k, (a, s, t, c) in enumerate(rows)]
        self.beat("summary", "|K| → log₂ → bit → ÷ tốc độ → thời gian",
                  "Gom tất cả lên một trục thời gian logarit. Quy trình luôn là ba bước: đếm không gian khóa thực tế, đổi sang bit bằng log cơ số 2, rồi chia cho tốc độ thử thật. Từ 0 phẩy 05 mili giây tới gần mười nghìn năm, chỉ khác nhau ở phép đếm.",
                  FadeIn(ax9), title="Một quy trình")
        for k, g in enumerate(bars):
            self.grow(g, rows[k][3])
        self.later(ax9, *bars)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Mật khẩu 10 ký tự ngẫu nhiên", 24, INK),
                   txt("từ chữ thường + chữ số (36 ký tự).", 24, INK),
                   txt("Bao nhiêu bit? GPU 10¹⁰/s mất bao lâu?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: mật khẩu mười ký tự chọn ngẫu nhiên từ chữ thường và chữ số, tổng 36 ký tự. Nó có bao nhiêu bit entropy, và GPU mười tỷ lần mỗi giây cần trung bình bao lâu để đoán ra? Viết ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
