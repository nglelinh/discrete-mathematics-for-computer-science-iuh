"""Reel 9:16 - Dirichlet trong máy tính: bất khả nén tệp 8 bit và cận Hamming cho gói 7 bit (08-03)."""
from glow_reel import *  # noqa: F401,F403


def syndrome(w):
    s = 0
    for p in range(1, 8):
        if (w >> (p - 1)) & 1:
            s ^= p
    return s


CODE = [w for w in range(128) if syndrome(w) == 0]          # 16 từ mã Hamming(7,4)
OWNER = {}
for w in range(128):
    s = syndrome(w)
    OWNER[w] = w if s == 0 else w ^ (1 << (s - 1))
BALLS = {c: [c] + sorted([w for w in range(128) if OWNER[w] == c and w != c]) for c in CODE}


class PigeonCompress(GlowReel):
    REEL_TITLE = "Nén mọi tệp? Không thể"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel nguyên lý chuồng bồ câu trong nén dữ liệu và mã Hamming (08-03)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        ad = VGroup(txt("“App nén thần kỳ”", 30, PEACH),
                    txt("làm MỌI tệp ngắn đi ít nhất 1 bit", 26, INK)).arrange(DOWN, buff=0.25).move_to([0, 3.8, 0])
        stamp = txt("KHÔNG THỂ", 44, WARN).move_to([0, 1.8, 0]).rotate(0.12)
        why = txt("chỉ cần đếm — không cần thử app", 22, SOFT).move_to([0, 0.6, 0])
        self.beat("hook", "Quảng cáo: nén MỌI tệp ngắn đi 1 bit",
                  "Một quảng cáo hứa hẹn: ứng dụng nén thần kỳ làm mọi tệp ngắn đi ít nhất một bit, rồi giải nén lại nguyên vẹn. Không cần cài thử. Chỉ cần đếm, nguyên lý chuồng bồ câu sẽ bác bỏ nó ngay.",
                  FadeIn(ad))
        self.pen(rect_points(ad, 0.25), 2.4, PEACH, trail=0.6)
        self.adv(2.6)
        self.pulse(stamp.get_center(), WARN, r=1.6)
        self.adv(0.6, FadeIn(stamp, scale=1.5))
        self.adv(0.6, FadeIn(why))
        self.later(ad, stamp, why)

        # 2 ---- bản nhỏ: tệp 2 bit
        files = ["00", "01", "10", "11"]
        fx = [-2.7, -0.9, 0.9, 2.7]
        fc = VGroup(*[cell(f, [x, 4.2, 0], w=1.1, h=0.7, color=CYAN, size=26).set_z_index(8) for f, x in zip(files, fx)])
        holes = ["ε", "0", "1"]
        hx = [-1.8, 0.0, 1.8]
        hc = VGroup(*[cell(h, [x, 1.9, 0], w=1.1, h=0.7, color=PEACH, size=26).set_z_index(8) for h, x in zip(holes, hx)])
        l2a = txt("4 tệp 2 bit (bồ câu)", 20, CYAN).move_to([0, 5.0, 0])
        l2b = txt("3 tệp ngắn hơn: 0 bit hoặc 1 bit (chuồng)", 20, PEACH).move_to([0, 1.1, 0])
        self.beat("tiny", "4 tệp 2 bit, chỉ 3 tệp ngắn hơn",
                  "Thử với bản nhỏ trước. Có bốn tệp dài 2 bit. Các tệp ngắn hơn chỉ có ba: tệp rỗng, tệp 0 và tệp 1. Ghép từng tệp vào một mã ngắn hơn: ba tệp đầu vừa khít, tệp thứ tư buộc phải dùng lại một mã đã có.",
                  FadeIn(fc), FadeIn(hc), FadeIn(l2a), FadeIn(l2b), title="Bản nhỏ: 2 bit")
        for k in range(4):
            j = k if k < 3 else 1
            col = MINT if k < 3 else WARN
            s = fc[k].get_bottom() + DOWN * 0.05
            e = hc[j].get_top() + UP * 0.05
            self.pen([s, e], 0.9, col, lit=True, lit_width=2.6, lit_opacity=0.6, pulse_end=True, pulse_r=0.5)
            self.adv(1.2)
        self.pulse(hc[1].get_center(), WARN, r=0.9)
        clash = txt("01 và 11 cùng mã “0” → giải nén ra cái nào?", 22, WARN).move_to([0, 0.2, 0])
        self.adv(0.7, FadeIn(clash))
        self.later(fc, hc, l2a, l2b, clash)

        # 3 ---- 8 bit: 256 vs 255
        dots = VGroup(*[Dot(radius=0.065, color=CYAN) for _ in range(256)]).arrange_in_grid(16, 16, buff=0.1)
        dots.move_to([-2.0, 3.05, 0])
        l3a = txt("2⁸ = 256 tệp 8 bit", 20, CYAN).next_to(dots, DOWN, buff=0.2)
        sums = VGroup(*[mono(f"{k} bit: {2 ** k:>3}", 20, PEACH) for k in range(8)]).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=RIGHT)
        sums.move_to([2.2, 3.15, 0])
        tot = mono("tổng = 2⁸ − 1 = 255", 22, GOLD).next_to(sums, DOWN, buff=0.25)
        self.beat("count", "256 bồ câu, 255 chuồng",
                  "Với tệp 8 bit: có 2 mũ 8 bằng 256 tệp. Đếm mọi tệp ngắn hơn, từ 0 bit tới 7 bit: 1 cộng 2 cộng 4, tới 128, tổng là 2 mũ 8 trừ 1, bằng 255. Bồ câu nhiều hơn chuồng đúng một con.",
                  FadeIn(dots, lag_ratio=0.002), FadeIn(l3a), title="Tệp 8 bit")
        for k in range(8):
            self.pen([sums[k].get_left() + LEFT * 0.15, sums[k].get_right() + RIGHT * 0.1], 0.45, PEACH,
                     lit=False, trail=0.4)
            self.adv(0.5, FadeIn(sums[k]))
        self.adv(0.6, FadeIn(tot))
        self.orbit_box(tot, GOLD, period=5.0)

        # 4 ---- con thứ 256
        self.beat("collide", "Con thứ 256 buộc phải chung chuồng",
                  "Thử nhốt từng tệp vào một mã ngắn hơn khác nhau. Sau 255 tệp, mọi mã đã bị dùng. Tệp thứ 256 bắt buộc trùng mã với một tệp khác, và khi giải nén ta không thể biết nó là tệp nào. Ứng dụng thần kỳ là bất khả.",
                  title="Va chạm bắt buộc")
        for r in range(16):
            row = dots[16 * r:16 * r + 16] if r < 15 else dots[240:255]
            self.adv(0.42, *[d.animate.set_color(MINT) for d in row])
        last = dots[255]
        self.pulse(last.get_center(), WARN, r=0.8)
        self.adv(0.6, last.animate.set_color(WARN).scale(1.8))
        v4 = txt("không có đơn ánh từ 256 vào 255", 24, WARN).move_to([0, 0.6, 0])
        self.adv(0.6, FadeIn(v4))
        self.later(dots, l3a, sums, tot, v4)

        # 5 ---- trình nén thật
        r1 = VGroup(mono("aaaaaaaaaaaaaaaa", 22, MINT), mono("→  16×a", 22, MINT)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(mono("x7Q!m2Rz…(ngẫu nhiên)", 20, PEACH), mono("→  +1 bit cờ", 20, WARN)).arrange(RIGHT, buff=0.3)
        r1.move_to([0, 4.0, 0])
        r2.move_to([0, 2.7, 0])
        n5 = VGroup(txt("Có lặp → co lại mạnh", 22, MINT), txt("Ngẫu nhiên → phình nhẹ", 22, WARN)).arrange(
            DOWN, buff=0.2).move_to([0, 1.2, 0])
        self.beat("tradeoff", "ZIP/Zstd: co tệp có lặp, phình tệp ngẫu nhiên",
                  "Vậy ZIP hay Zstd làm gì? Chúng không nén được mọi tệp. Chúng cược vào cấu trúc: chuỗi lặp như mười sáu chữ a co lại còn vài byte. Đổi lại, tệp thật sự ngẫu nhiên bị phình thêm một chút, ít nhất là một bit cờ.",
                  title="Trình nén thật đánh đổi")
        self.adv(0.5, FadeIn(r1[0]))
        self.pen([r1[0].get_right(), r1[1].get_left()], 0.8, MINT, lit=False, pulse_end=True)
        self.adv(0.9, FadeIn(r1[1]))
        self.adv(0.5, FadeIn(r2[0]))
        self.pen([r2[0].get_right(), r2[1].get_left()], 0.8, WARN, lit=False, pulse_end=True)
        self.adv(0.9, FadeIn(r2[1]))
        self.adv(0.6, FadeIn(n5))
        self.later(r1, r2, n5)

        # 6 ---- Hamming: không gian 7 bit
        cs = 0.36
        grid_pos = {w: np.array([(w % 16 - 7.5) * (cs + 0.04), 4.35 - (w // 16) * (cs + 0.04), 0]) for w in range(128)}
        ball_idx = {c: i for i, c in enumerate(CODE)}
        sq = {w: Square(side_length=cs, stroke_width=1, stroke_color=DIM, fill_color=CELL, fill_opacity=1).move_to(
            grid_pos[w]) for w in range(128)}
        grid = VGroup(*sq.values())
        l6 = txt("2⁷ = 128 chuỗi 7 bit", 20, SOFT).move_to([0, 0.95, 0])
        b6 = mono("mỗi từ mã sửa 1 lỗi cần 1 + 7 = 8 chuỗi", 22, GOLD).move_to([0, 0.35, 0])
        self.beat("hamming", "Sửa 1 lỗi: mỗi từ mã chiếm 1 + 7 = 8 chuỗi",
                  "Nguyên lý này cũng đặt trần cho mã sửa lỗi. Gói tin 7 bit có 128 chuỗi. Muốn sửa được một bit lỗi, mỗi từ mã cần giữ riêng cho mình chính nó cộng bảy chuỗi lệch một bit, tức tám chuỗi không được chồng lên nhau.",
                  FadeIn(grid, lag_ratio=0.004), FadeIn(l6), title="Gói tin 7 bit")
        c0 = CODE[5]
        self.pulse(grid_pos[c0], GOLD, r=0.6)
        self.adv(0.5, sq[c0].animate.set_fill(GOLD, 1))
        for w in BALLS[c0][1:]:
            self.pen([grid_pos[c0], grid_pos[w]], 0.5, GOLD, lit=True, lit_width=2, lit_opacity=0.5)
            self.adv(0.45, sq[w].animate.set_fill(GOLD, 0.45))
        self.adv(0.5, FadeIn(l6))
        self.adv(0.6, FadeIn(b6))

        # 7 ---- tô 16 quả cầu
        self.beat("balls", "128 / 8 = 16 = 2⁴ từ mã",
                  "Tô màu vùng của cả mười sáu từ mã Hamming bảy bốn. Mỗi chuỗi 7 bit rơi vào đúng một vùng. 128 chia 8 bằng 16, bằng 2 mũ 4: bốn bit dữ liệu, ba bit kiểm tra.",
                  FadeOut(b6), title="16 vùng, không chồng")
        for i, c in enumerate(CODE):
            col = spectral_n(i, 16)
            self.adv(0.4, *[sq[w].animate.set_fill(col, 1.0 if w == c else 0.55) for w in BALLS[c]])
        e7 = mono("⌊128 / 8⌋ = 16 = 2⁴", 26, GOLD).move_to([0, 0.35, 0])
        self.adv(0.6, FadeIn(e7))
        self.later(e7, l6)

        # 8 ---- xếp lại: đóng gói hoàn hảo
        tgt = {}
        for i, c in enumerate(CODE):
            for r, w in enumerate(BALLS[c]):
                tgt[w] = np.array([(i - 7.5) * (cs + 0.04), 4.35 - r * (cs + 0.04), 0])
        e8 = VGroup(txt("Mỗi cột = 1 từ mã + 7 hàng xóm", 22, INK),
                    txt("không thừa một chuỗi nào: mã hoàn hảo", 24, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
        self.beat("perfect", "Xếp lại: 16 cột × 8, không thừa ô nào",
                  "Xếp lại mỗi vùng thành một cột: từ mã ở trên, bảy hàng xóm bên dưới. Mười sáu cột lấp kín đúng 128 ô, không thừa một chuỗi nào. Hamming bảy bốn chạm đúng trần của cận đóng gói, nên được gọi là mã hoàn hảo.",
                  title="Đóng gói hoàn hảo")
        self.adv(2.4, *[sq[w].animate.move_to(tgt[w]) for w in range(128)])
        for i, c in enumerate(CODE):
            self.pulse(tgt[c], spectral_n(i, 16), r=0.35, at=0.08 * i)
        self.adv(1.5)
        self.adv(0.7, FadeIn(e8))
        self.orbit_box(grid, GOLD, pad=0.15, period=7.0)
        self.later(grid, e8)

        # 9 ---- quy tắc chung
        rule = mono("đơn ánh f: A → B  ⇒  |A| ≤ |B|", 26, GOLD).move_to([0, 4.4, 0])
        rows = VGroup(mono("nén mọi tệp 8 bit:   256 > 255  ✗", 21, WARN),
                      mono("băm 32 bit, 2³² + 1 đầu vào → va chạm", 20, WARN),
                      mono("mã sửa 1 lỗi, 7 bit:  16 · 8 ≤ 128  ✓", 21, LIME)).arrange(DOWN, buff=0.35)
        rows.move_to([0, 2.4, 0])
        q9 = txt("Hỏi: hệ thống đang đánh đổi điều gì?", 24, INK).move_to([0, 0.6, 0])
        self.beat("rule", "Không mất mát ⇒ cần |A| ≤ |B|",
                  "Quy tắc chung: mọi thuật toán không mất mát là một đơn ánh, nên đòi tập đầu vào không lớn hơn tập đầu ra. Hễ đầu vào nhiều hơn, dù chỉ một phần tử, va chạm là bắt buộc. Câu hỏi đúng luôn là: hệ thống đang đánh đổi điều gì?",
                  FadeIn(rule), title="Một bất đẳng thức")
        self.pulse(rule.get_center(), GOLD, r=1.3)
        for k in range(3):
            self.pen([rows[k].get_left() + LEFT * 0.15, rows[k].get_right() + RIGHT * 0.15], 0.9,
                     [WARN, WARN, LIME][k], lit=False, trail=0.5)
            self.adv(1.1, FadeIn(rows[k]))
        self.adv(0.6, FadeIn(q9))
        self.orbit_box(rule, GOLD, period=5.0)
        self.later(rule, rows, q9)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Gói tin dài 5 bit, cần sửa được 1 bit lỗi.", 24, INK),
                   txt("Tối đa bao nhiêu từ mã?", 24, INK),
                   txt("Có thể có 6 từ mã không?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: gói tin chỉ dài 5 bit và cần sửa được một bit lỗi. Theo cận đóng gói, tối đa có bao nhiêu từ mã? Có thể có sáu từ mã không? Viết lập luận đếm của bạn ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
