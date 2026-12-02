"""Reel 9:16 - Đồng dư trong phần mềm: LCG chu kỳ đủ, băm mod nguyên tố, ISBN-10 mod 11 và Luhn (15-04)."""
from glow_reel import *  # noqa: F401,F403

CC = np.array([0, 3.4, 0])
CR = 1.75


def cpos(k, m=8):
    a = PI / 2 - 2 * PI * k / m
    return CC + CR * np.array([np.cos(a), np.sin(a), 0])


def lcg(a, c, m, x, n):
    out = [x]
    for _ in range(n):
        x = (a * x + c) % m
        out.append(x)
    return out


class NtApps(GlowReel):
    REEL_TITLE = "Phép chia lấy dư làm việc"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel LCG, băm, ISBN-10 và Luhn (15-04)."

    def clock(self, m=8, col=CYAN):
        ring = Circle(radius=CR, color=DIM, stroke_width=2).move_to(CC)
        ns = VGroup(*[node(k, cpos(k, m), col, r=0.3, size=22) for k in range(m)])
        return ring, ns

    def hop(self, seq, col, dur=0.9, m=8):
        for a, b in zip(seq, seq[1:]):
            pa, pb = cpos(a, m), cpos(b, m)
            mid = (pa + pb) / 2 + (CC - (pa + pb) / 2) * 0.35
            self.pen([pa, mid, pb], dur * 0.9, col, lit=False, trail=0.5, pulse_end=True, pulse_r=0.4)
            self.adv(dur)

    def construct(self):
        self.setup_reel()
        ring, ns = self.clock()

        # 1 ---- hook
        q = VGroup(txt("Máy tính không tung xúc xắc được.", 24, INK),
                   txt("Vậy số \"ngẫu nhiên\" từ đâu ra?", 24, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.6, 0])
        self.beat("hook", "Đồng hồ 8 giờ và một công thức",
                  "Máy tính chỉ làm đúng theo lệnh, nó không biết tung xúc xắc. Vậy những con số ngẫu nhiên trong game hay trong mô phỏng từ đâu ra? Câu trả lời nằm trên một chiếc đồng hồ chỉ có tám giờ, và phép chia lấy dư.",
                  FadeIn(ring), FadeIn(ns, lag_ratio=0.1))
        self.orbit(ring_points(CC, CR, CR), 6.0, CYAN)
        self.adv(1.0, FadeIn(q))
        self.adv(3.0)
        self.later(q)

        # 2 ---- LCG đủ chu kỳ
        f2 = mono("x → (5x + 3) mod 8,   x₀ = 1", 24, GOLD).move_to([0, 1.0, 0])
        seq = lcg(5, 3, 8, 1, 8)
        st = mono(" → ".join(map(str, seq)), 22, LIME).move_to([0, 0.2, 0])
        self.beat("lcg", "Bộ sinh đồng dư tuyến tính: nhân, cộng, lấy dư",
                  "Bộ sinh đồng dư tuyến tính: lấy số hiện tại, nhân 5, cộng 3, rồi lấy dư khi chia cho 8. Bắt đầu từ 1: ra 0, rồi 3, 2, 5, 4, 7, 6 và quay về 1. Cả tám giờ đều được ghé đúng một lần trước khi lặp lại.",
                  FadeIn(f2), title="Bộ sinh LCG")
        self.pulse(cpos(1), GOLD, r=0.6)
        for a, b in zip(seq, seq[1:]):
            pa, pb = cpos(a), cpos(b)
            mid = (pa + pb) / 2 + (CC - (pa + pb) / 2) * 0.35
            self.pen([pa, mid, pb], 0.9, GOLD, lit=False, trail=0.5, pulse_end=True, pulse_r=0.4)
            self.adv(1.0, ns[b][0].animate.set_stroke(LIME))
        self.adv(0.6, FadeIn(st))
        self.later(f2, st)

        # 3 ---- LCG hỏng
        f3 = mono("x → (5x + 2) mod 8,   x₀ = 1", 24, WARN).move_to([0, 1.0, 0])
        sq3 = lcg(5, 2, 8, 1, 4)
        st3 = mono(" → ".join(map(str, sq3)) + "   chu kỳ 4", 22, WARN).move_to([0, 0.2, 0])
        n3 = txt("số chẵn không bao giờ xuất hiện", 22, SOFT).move_to([0, -0.5, 0])
        self.beat("bad", "Đổi số cộng thành 2: chỉ còn chu kỳ 4",
                  "Đổi số cộng thành 2 xem sao. Từ 1: ra 7, rồi 5, rồi 3, rồi về 1. Chỉ bốn giờ lẻ được ghé, các giờ chẵn bị bỏ quên mãi mãi. Một bộ sinh như vậy mà dùng cho game thì người chơi sẽ sớm nhận ra quy luật.",
                  *[n[0].animate.set_stroke(CYAN) for n in ns], FadeIn(f3), title="Chọn hằng số sai")
        for a, b in zip(sq3, sq3[1:]):
            pa, pb = cpos(a), cpos(b)
            mid = (pa + pb) / 2 + (CC - (pa + pb) / 2) * 0.35
            self.pen([pa, mid, pb], 1.1, WARN, lit=False, trail=0.5, pulse_end=True, pulse_r=0.4)
            self.adv(1.3, ns[b][0].animate.set_stroke(WARN))
        self.adv(0.6, FadeIn(st3))
        self.adv(0.6, *[ns[k].animate.set_opacity(0.3) for k in range(0, 8, 2)], FadeIn(n3))
        self.later(f3, st3, n3)

        # 4 ---- Hull-Dobell
        conds = VGroup(mono("gcd(c, m) = 1", 22, INK), mono("a − 1 chia hết mọi ước nguyên tố của m", 20, INK),
                       mono("4 | m  ⇒  4 | a − 1", 22, INK)).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-0.5, 0.6, 0])
        t1 = VGroup(*[txt("✓", 24, LIME).next_to(conds[k], RIGHT, buff=0.25) for k in range(3)])
        x1 = txt("✗ nếu c = 2", 22, WARN).next_to(t1[0], RIGHT, buff=0.35)
        self.beat("hull", "Định lý Hull–Dobell: 3 điều kiện cho chu kỳ đủ",
                  "Khi nào thì đủ chu kỳ? Định lý Hull Dobell cho ba điều kiện. Số cộng c nguyên tố cùng nhau với m. a trừ 1 chia hết cho mọi ước nguyên tố của m. Và nếu 4 chia hết m thì 4 chia hết a trừ 1. Với c bằng 3, cả ba đều đạt; c bằng 2 hỏng ngay điều đầu.",
                  *[n.animate.set_opacity(1) for n in ns], *[n[0].animate.set_stroke(CYAN) for n in ns], title="Hull–Dobell")
        for k in range(3):
            self.adv(0.7, FadeIn(conds[k]))
            self.pen([conds[k].get_left() + LEFT * 0.1, conds[k].get_right() + RIGHT * 0.1], 0.8, LIME, lit=False)
            self.adv(0.9, FadeIn(t1[k], scale=0.5))
        self.adv(0.7, FadeIn(x1))
        self.pulse(x1.get_center(), WARN, r=0.6)
        self.adv(0.6)
        self.later(conds, t1, x1, ring, ns)

        # 5 ---- băm mod 8 vs mod 7
        keys = [4, 8, 12, 16, 20, 24]

        def buckets(m, y, col):
            bx = VGroup(*[VGroup(Rectangle(width=0.62, height=0.5, color=col, stroke_width=1.8), mono(str(i), 14, DIM))
                          for i in range(m)]).arrange(RIGHT, buff=0.12).move_to([0, y, 0])
            for b in bx:
                b[1].next_to(b[0], DOWN, buff=0.06)
            return bx
        b8, b7 = buckets(8, 3.2, PEACH), buckets(7, 0.9, LIME)
        l8 = txt("mod 8", 20, PEACH).next_to(b8, LEFT, buff=0.15)
        l7 = txt("mod 7", 20, LIME).next_to(b7, LEFT, buff=0.15)
        kr = VGroup(*[mono(str(k), 20, INK).move_to([-2.5 + 1.0 * i, 5.25, 0]) for i, k in enumerate(keys)])
        n5 = txt("chọn m nguyên tố: khoá có quy luật vẫn rải đều", 22, GOLD).move_to([0, -0.5, 0])
        self.beat("hash", "Bảng băm: h(k) = k mod m, nên chọn m nguyên tố",
                  "Ứng dụng thứ hai: bảng băm, đặt khoá k vào ngăn k mod m. Các khoá 4, 8, 12 tới 24 đều là bội của 4. Với m bằng 8, chúng chỉ rơi vào hai ngăn 0 và 4, chồng chất lên nhau. Với m bằng 7, số nguyên tố, sáu khoá rơi vào sáu ngăn khác nhau.",
                  FadeIn(kr), FadeIn(b8), FadeIn(b7), FadeIn(l8), FadeIn(l7), title="Hàm băm")
        cnt8 = [0] * 8
        cnt7 = [0] * 7
        chips = VGroup()
        for i, k in enumerate(keys):
            h8, h7 = k % 8, k % 7
            c8 = mono(str(k), 15, PEACH).move_to(b8[h8][0].get_center() + UP * (0.55 + 0.3 * cnt8[h8]))
            c7 = mono(str(k), 15, LIME).move_to(b7[h7][0].get_center() + UP * (0.45 + 0.3 * cnt7[h7]))
            cnt8[h8] += 1
            cnt7[h7] += 1
            self.pen([kr[i].get_bottom(), c8.get_center()], 0.6, PEACH, lit=False, pulse_end=True, pulse_r=0.3)
            self.pen([kr[i].get_bottom(), c7.get_center()], 0.8, LIME, lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(0.9, FadeIn(c8), FadeIn(c7))
            chips.add(c8, c7)
        self.adv(0.6, FadeIn(n5))
        self.later(kr, b8, b7, l8, l7, chips, n5)

        # 6 ---- ISBN-10
        D = [0, 3, 0, 6, 4, 0, 6, 1, 5, 2]
        dg = VGroup(*[cell(d, [-3.15 + 0.7 * i, 4.4, 0], w=0.6, h=0.6, color=CYAN, size=22) for i, d in enumerate(D)])
        wg = VGroup(*[mono(f"×{i + 1}", 16, SOFT).move_to([-3.15 + 0.7 * i, 3.75, 0]) for i in range(10)])
        tot = ValueTracker(0)
        num = always_redraw(lambda: mono(f"Σ i·dᵢ = {int(round(tot.get_value()))}", 26, GOLD).move_to([0, 2.8, 0]))
        f6 = mono("165 = 15 × 11  →  165 mod 11 = 0  ✓", 22, LIME).move_to([0, 2.0, 0])
        self.beat("isbn", "ISBN-10: tổng có trọng số phải chia hết cho 11",
                  "Ứng dụng thứ ba: mã sách ISBN mười chữ số. Nhân chữ số thứ i với i rồi cộng hết lại. Với mã 0 306 40615 2, tổng là 165, đúng bằng mười lăm nhân mười một. Chia hết cho 11 nghĩa là mã hợp lệ.",
                  FadeIn(dg), FadeIn(wg), title="ISBN-10")
        self.add(num)
        s = 0
        for i, d in enumerate(D):
            s += (i + 1) * d
            self.pulse(dg[i].get_center(), CYAN, r=0.4)
            self.adv(0.55, tot.animate.set_value(s))
        self.adv(0.7, FadeIn(f6))
        self.orbit_box(f6, LIME, period=5.0)
        self.later(f6)

        # 7 ---- đảo chỗ
        D2 = D[:3] + [D[4], D[3]] + D[5:]
        s2 = sum((i + 1) * d for i, d in enumerate(D2))
        f7 = mono(f"gõ nhầm 6,4 → 4,6:  Σ = {s2},  {s2} mod 11 = {s2 % 11}  ✗", 21, WARN).move_to([0, 2.0, 0])
        f7b = mono("độ lệch = hiệu 2 chữ số: ±1 … ±10", 21, INK).move_to([0, 1.2, 0])
        n7 = txt("11 nguyên tố → mọi lỗi đảo 2 chữ số kề đều bị bắt", 22, GOLD).move_to([0, 0.4, 0])
        self.beat("swap", "Gõ đảo hai chữ số kề nhau: ISBN bắt được 100%",
                  "Giờ thử gõ nhầm, đảo chỗ hai chữ số kề nhau, 6 và 4. Tổng mới là 167, chia 11 dư 2, máy báo sai ngay. Độ lệch luôn bằng hiệu hai chữ số, nằm từ âm mười tới mười và khác không, nên không bao giờ chia hết cho số nguyên tố 11.",
                  title="Bắt lỗi gõ nhầm")
        self.pen([dg[3].get_center(), dg[4].get_center()], 0.8, WARN, lit=False)
        n3_, n4_ = cell(D2[3], dg[3].get_center(), w=0.6, h=0.6, color=WARN, size=22), cell(D2[4], dg[4].get_center(), w=0.6, h=0.6, color=WARN, size=22)
        self.adv(1.0, Transform(dg[3], n3_), Transform(dg[4], n4_))
        self.adv(1.2, tot.animate.set_value(s2))
        self.adv(0.6, FadeIn(f7))
        self.pulse(num.get_center(), WARN, r=0.9)
        self.adv(1.2)
        self.adv(0.6, FadeIn(f7b))
        self.adv(0.6, FadeIn(n7))
        self.later(f7, f7b, n7, dg, wg, num)

        # 8 ---- Luhn
        L = [7, 9, 9, 2, 7, 3, 9, 8, 7, 1, 3]
        lg = VGroup(*[cell(d, [-3.4 + 0.68 * i, 4.4, 0], w=0.58, h=0.58, color=PEACH, size=22) for i, d in enumerate(L)])
        dbl = []
        for i, d in enumerate(L):
            fromright = len(L) - 1 - i
            if fromright % 2 == 1:
                v = 2 * d
                dbl.append(v - 9 if v > 9 else v)
            else:
                dbl.append(d)
        dg2 = VGroup(*[cell(v, [-3.4 + 0.68 * i, 3.3, 0], w=0.58, h=0.58, color=GOLD if (len(L) - 1 - i) % 2 else SOFT, size=22)
                       for i, v in enumerate(dbl)])
        f8 = mono(f"tổng = {sum(dbl)}  →  {sum(dbl)} mod 10 = 0  ✓", 24, LIME).move_to([0, 2.2, 0])
        n8 = txt("Luhn bắt mọi lỗi gõ sai 1 chữ số", 22, SOFT).move_to([0, 1.4, 0])
        self.beat("luhn", "Thẻ ngân hàng: thuật toán Luhn, mod 10",
                  "Số thẻ ngân hàng dùng thuật toán Luhn. Đi từ phải sang, cứ cách một chữ số thì nhân đôi; nếu được số hai chữ số thì trừ 9. Cộng tất cả lại. Với dãy 7992 7398 713, tổng là 70, chia hết cho 10: dãy số hợp lệ.",
                  FadeIn(lg), title="Thuật toán Luhn")
        for i in reversed(range(len(L))):
            dbl_ = (len(L) - 1 - i) % 2 == 1
            self.pen([lg[i].get_bottom(), dg2[i].get_top()], 0.4, GOLD if dbl_ else SOFT, lit=False)
            self.adv(0.5, FadeIn(dg2[i], shift=DOWN * 0.2))
        self.adv(0.7, FadeIn(f8))
        self.adv(0.6, FadeIn(n8))
        self.later(lg, dg2, f8, n8)

        # 9 ---- nguyên tắc
        rules = ["PRNG cho game, mô phỏng: LCG đủ chu kỳ", "mật mã, mật khẩu: KHÔNG dùng LCG", "bảng băm: m nguyên tố",
                 "mã kiểm tra: modulo nguyên tố (11) bắt lỗi đảo chỗ"]
        rb = VGroup(*[VGroup(RoundedRectangle(width=7.4, height=0.7, corner_radius=0.15, color=spectral_n(k, 4), stroke_width=2),
                             txt(s, 20, WARN if k == 1 else INK)) for k, s in enumerate(rules)]).arrange(DOWN, buff=0.3).move_to([0, 3.2, 0])
        n9 = mono("LCG mod 8: bit cuối 1,0,1,0,… đoán được ngay", 20, WARN).move_to([0, 0.5, 0])
        self.beat("rules", "Chọn đúng công cụ: LCG không dành cho mật mã",
                  "Bốn nguyên tắc chọn công cụ. LCG đủ tốt cho game và mô phỏng, nhưng tuyệt đối không dùng cho mật khẩu hay khoá bí mật: nhìn lại dãy vừa rồi, bit cuối cứ lẻ, chẵn, lẻ, chẵn, đoán được ngay. Bảng băm thì chọn m nguyên tố, mã kiểm tra dùng modulo nguyên tố.",
                  title="Chọn đúng công cụ")
        for k in range(4):
            self.adv(0.6, FadeIn(rb[k], shift=UP * 0.2))
            self.pen(rect_points(rb[k][0], 0.0), 1.3, spectral_n(k, 4), lit=False, trail=0.5)
            self.adv(1.4)
        self.adv(0.6, FadeIn(n9))
        self.later(rb, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("LCG: x mới = (a·x + c) mod m", 22, GOLD), txt("ISBN-10: Σ i·dᵢ ≡ 0 (mod 11)", 22, CYAN),
                   txt("Luhn: tổng sau khi nhân đôi ≡ 0 (mod 10)", 22, PEACH)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Chạy x → (3x + 1) mod 8, bắt đầu từ 0.", 22, INK),
                    txt("Chu kỳ dài bao nhiêu? Điều kiện Hull–Dobell nào bị vi phạm?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: một phép chia lấy dư sinh số giả ngẫu nhiên, rải khoá vào bảng băm và bắt lỗi gõ nhầm. Đố bạn: chạy x chuyển thành ba x cộng một, mod 8, bắt đầu từ 0. Chu kỳ dài bao nhiêu, và điều kiện Hull Dobell nào bị vi phạm?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
