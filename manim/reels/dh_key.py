"""Reel 9:16 - Trao đổi khoá Diffie-Hellman trên p = 23, g = 5: trộn màu, lũy thừa mod, logarit rời rạc (15-05)."""
from glow_reel import *  # noqa: F401,F403

P, G = 23, 5
CC = np.array([0, 2.35, 0])
CR = 1.75


def cpos(k):
    a = PI / 2 - 2 * PI * k / P
    return CC + CR * np.array([np.cos(a), np.sin(a), 0])


class DhKey(GlowReel):
    REEL_TITLE = "Chung một bí mật giữa chợ"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel trao đổi khoá Diffie-Hellman (15-05)."

    def person(self, name, x, col):
        return VGroup(Circle(radius=0.32, color=col, stroke_width=2.5, fill_color=CELL, fill_opacity=1), txt(name, 18, col)).move_to([x, 5.0, 0]).arrange(DOWN, buff=0.08).move_to([x, 4.95, 0])

    def blob(self, col, pos, r=0.42):
        return Circle(radius=r, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to(pos)

    def hops(self, start, mult, n, col, dur=0.55):
        x = start
        seq = [x]
        for _ in range(n):
            nx = (x * mult) % P
            pa, pb = cpos(x), cpos(nx)
            mid = (pa + pb) / 2 + (CC - (pa + pb) / 2) * 0.45
            self.pen([pa, mid, pb], dur * 0.9, col, lit=False, trail=0.45)
            self.adv(dur)
            x = nx
            seq.append(x)
        self.pulse(cpos(x), col, r=0.5)
        return seq

    def construct(self):
        self.setup_reel()
        al, bo, ev = self.person("Alice", -2.8, CYAN), self.person("Bob", 2.8, PEACH), self.person("Eve", 0, WARN)

        # 1 ---- hook
        q = VGroup(txt("Alice và Bob muốn có chung một khoá bí mật,", 22, INK),
                   txt("nhưng mọi tin nhắn đều bị Eve đọc được.", 22, INK),
                   txt("Có làm được không?", 26, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 2.6, 0])
        self.beat("hook", "Thoả thuận khoá bí mật trên kênh công khai",
                  "Alice và Bob muốn có chung một khoá bí mật để mã hoá tin nhắn. Rắc rối là mọi thứ họ gửi cho nhau đều bị Eve đọc được. Nghe như bất khả thi, đúng không? Năm 1976, Diffie và Hellman chỉ ra cách làm.",
                  FadeIn(al), FadeIn(bo), FadeIn(ev))
        for k in range(3):
            self.pen([al.get_right(), bo.get_left()], 1.0, GOLD, lit=False, delay=0.4 * k)
        self.adv(1.8)
        self.pulse(ev.get_center(), WARN, r=0.7)
        self.adv(0.8, FadeIn(q))
        self.later(q)

        # 2 ---- trộn màu
        ycol, rcol, bcol = "#f2d04b", "#e2574c", "#4c8be2"
        ya, yb = self.blob(ycol, [-2.8, 3.4, 0]), self.blob(ycol, [2.8, 3.4, 0])
        sa, sb = self.blob(rcol, [-2.8, 2.2, 0], 0.32), self.blob(bcol, [2.8, 2.2, 0], 0.32)
        ma, mb = self.blob(interpolate_color(ManimColor(ycol), ManimColor(rcol), 0.5), [-2.8, 3.4, 0]), self.blob(interpolate_color(ManimColor(ycol), ManimColor(bcol), 0.5), [2.8, 3.4, 0])
        fin = interpolate_color(interpolate_color(ManimColor(ycol), ManimColor(rcol), 0.5), ManimColor(bcol), 0.4)
        ka, kb = self.blob(fin, [-2.8, 1.0, 0], 0.45), self.blob(fin, [2.8, 1.0, 0], 0.45)
        n2 = txt("trộn màu thì dễ, tách màu thì gần như không thể", 22, GOLD).move_to([0, -0.4, 0])
        self.beat("paint", "Trực giác: trộn màu thì dễ, tách màu thì khó",
                  "Hình dung bằng sơn. Cả hai công khai một màu vàng chung. Alice trộn thêm màu đỏ bí mật, Bob trộn màu xanh bí mật, rồi gửi hỗn hợp cho nhau. Mỗi người trộn tiếp màu bí mật của mình vào hỗn hợp nhận được, và cả hai ra cùng một màu nâu.",
                  FadeIn(ya), FadeIn(yb), title="Trộn sơn")
        self.adv(0.8, FadeIn(sa), FadeIn(sb))
        self.adv(1.0, sa.animate.move_to(ya), sb.animate.move_to(yb))
        self.adv(0.6, FadeIn(ma), FadeIn(mb), FadeOut(sa), FadeOut(sb))
        self.pen([ma.get_center(), [0, 4.0, 0], mb.get_center()], 1.6, GOLD, lit=False, trail=0.6)
        self.pen([mb.get_center(), [0, 2.8, 0], ma.get_center()], 1.6, GOLD, lit=False, trail=0.6)
        self.adv(1.6, ma.animate.move_to([2.8, 2.2, 0]), mb.animate.move_to([-2.8, 2.2, 0]))
        self.pulse(ev.get_center(), WARN, r=0.6)
        self.adv(0.8)
        self.adv(1.0, FadeIn(ka), FadeIn(kb))
        self.pulse(ka.get_center(), GOLD, r=0.7)
        self.pulse(kb.get_center(), GOLD, r=0.7)
        self.adv(0.6, FadeIn(n2))
        self.later(ya, yb, ma, mb, ka, kb, n2)

        # 3 ---- đồng hồ 23
        ring = Circle(radius=CR, color=DIM, stroke_width=1.5).move_to(CC)
        ns = VGroup(*[VGroup(Dot(cpos(k), radius=0.06, color=SOFT), mono(str(k), 13, DIM).move_to(CC + (cpos(k) - CC) * 1.13)) for k in range(P)])
        f3 = mono("5¹, 5², 5³, … mod 23", 22, GOLD).move_to([0, -0.1, 0])
        n3 = txt("tính xuôi rất dễ; nhìn kết quả đoán số mũ thì khó", 21, SOFT).move_to([0, -0.8, 0])
        self.beat("clock", "Phiên bản toán học: lũy thừa của 5 trên đồng hồ 23 giờ",
                  "Phiên bản toán học dùng một đồng hồ 23 giờ. Màu vàng chung là số 5. Mỗi bước, nhân thêm 5 rồi lấy dư khi chia 23. Chấm sáng nhảy lung tung khắp mặt đồng hồ, ghé đủ 22 giờ khác không. Tính xuôi thì dễ, nhưng nhìn vị trí để đoán đã nhảy bao nhiêu bước thì rất khó.",
                  FadeIn(ring), FadeIn(ns), FadeIn(f3), title="Đồng hồ 23 giờ")
        self.pulse(cpos(1), GOLD, r=0.4)
        self.hops(1, G, 22, GOLD, 0.45)
        self.adv(0.6, FadeIn(n3))
        self.later(f3, n3)

        # 4 ---- Alice
        f4 = mono("Alice: bí mật a = 6,  A = 5⁶ mod 23 = 8", 21, CYAN).move_to([0, -0.1, 0])
        self.beat("alice", "Alice nhảy 6 bước bí mật, công bố A = 8",
                  "Alice chọn một số bí mật, a bằng 6. Cô bắt đầu từ 1 và nhảy sáu bước nhân 5 trên đồng hồ: 5, 2, 10, 4, 20, rồi 8. Cô công bố vị trí cuối, A bằng 8, nhưng giữ kín số bước.",
                  FadeIn(f4), title="Alice")
        self.hops(1, G, 6, CYAN, 1.0)
        tagA = mono("A=8", 18, CYAN).move_to(CC + (cpos(8) - CC) * 1.35)
        self.adv(0.6, FadeIn(tagA))
        self.later(f4)

        # 5 ---- Bob
        f5 = mono("Bob: bí mật b = 15,  B = 5¹⁵ mod 23 = 19", 21, PEACH).move_to([0, -0.1, 0])
        self.beat("bob", "Bob nhảy 15 bước bí mật, công bố B = 19",
                  "Bob chọn số bí mật b bằng 15 và nhảy mười lăm bước nhân 5. Anh dừng ở 19 và công bố B bằng 19. Giờ Eve thấy bốn con số: 23, 5, 8 và 19. Cô không thấy 6 hay 15.",
                  FadeIn(f5), title="Bob")
        self.hops(1, G, 15, PEACH, 0.6)
        tagB = mono("B=19", 18, PEACH).move_to(CC + (cpos(19) - CC) * 1.35)
        self.adv(0.6, FadeIn(tagB))
        seen = mono("Eve thấy: 23, 5, 8, 19", 20, WARN).move_to([0, -0.8, 0])
        self.adv(0.6, FadeIn(seen))
        self.pulse(ev.get_center(), WARN, r=0.6)
        self.later(f5, seen)

        # 6 ---- khoá chung
        f6 = mono("Alice: 19⁶ mod 23 = 2", 21, CYAN).move_to([0, -0.1, 0])
        f6b = mono("Bob:   8¹⁵ mod 23 = 2", 21, PEACH).move_to([0, -0.7, 0])
        n6 = txt("khoá chung K = 2, chưa hề đi qua mạng", 22, GOLD).move_to([0, -1.4, 0])
        self.beat("shared", "Mỗi người nhảy tiếp bằng số bí mật của mình: cùng tới 2",
                  "Giờ Alice lấy số 19 của Bob làm bước nhảy, nhân 19 sáu lần, và dừng ở 2. Bob lấy số 8 của Alice, nhân 8 mười lăm lần, cũng dừng ở 2. Vì cả hai đều đang tính 5 mũ 6 nhân 15. Khoá chung bằng 2 chưa từng đi qua mạng.",
                  FadeIn(f6), title="Khoá chung")
        self.pen([bo.get_left(), al.get_right()], 1.0, PEACH, lit=False, trail=0.6)
        self.adv(1.0)
        self.hops(1, 19, 6, CYAN, 0.7)
        self.adv(0.4, FadeIn(f6b))
        self.hops(1, 8, 15, PEACH, 0.35)
        self.pulse(cpos(2), GOLD, r=0.9)
        self.adv(0.6, FadeIn(n6))
        self.later(f6, f6b, n6, tagA, tagB)

        # 7 ---- Eve: logarit rời rạc
        tries = ValueTracker(0)
        num7 = always_redraw(lambda: mono(f"Eve thử: 5^{int(round(tries.get_value()))} mod 23 = {pow(5, int(round(tries.get_value())), 23)}", 22, WARN).move_to([0, -0.1, 0]))
        n7 = VGroup(txt("23 giờ: thử 6 lần là ra", 21, SOFT), txt("p dài 2048 bit: khoảng 10⁶¹⁶ khả năng", 21, WARN)).arrange(DOWN, buff=0.18).move_to([0, -1.0, 0])
        self.beat("eve", "Eve phải giải logarit rời rạc: tìm số bước từ vị trí",
                  "Eve muốn tìm số bước của Alice từ con số 8. Đó là bài toán logarit rời rạc. Với đồng hồ 23 giờ, cô thử lần lượt và sáu lần là ra. Nhưng ngoài đời, p là số nguyên tố dài 2048 bit, số khả năng cần thử lớn cỡ mười mũ 616. Không máy nào thử hết.",
                  title="Bài toán của Eve")
        self.add(num7)
        x = 1
        for k in range(1, 7):
            nx = (x * G) % P
            pa, pb = cpos(x), cpos(nx)
            self.pen([pa, (pa + pb) / 2 + (CC - (pa + pb) / 2) * 0.45, pb], 0.8, WARN, lit=False, trail=0.4)
            self.adv(0.9, tries.animate.set_value(k))
            x = nx
        self.pulse(cpos(8), WARN, r=0.6)
        self.adv(0.6, FadeIn(n7))
        self.later(num7, n7)

        # 8 ---- bình phương và nhân
        bits = VGroup(*[mono(s, 21, c) for s, c in [("15 = 1111₂ = 8 + 4 + 2 + 1", INK), ("5¹ = 5", SOFT), ("5² = 25 ≡ 2", SOFT),
                                                       ("5⁴ ≡ 2² = 4", SOFT), ("5⁸ ≡ 4² = 16", SOFT), ("5¹⁵ ≡ 16·4·2·5 = 640 ≡ 19", LIME)]]).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([0, 2.4, 0])
        n8 = txt("3 phép bình phương thay cho 14 phép nhân: O(log b)", 21, GOLD).move_to([0, -0.2, 0])
        self.beat("fastpow", "Alice và Bob tính nhanh nhờ bình phương liên tiếp",
                  "Còn Alice và Bob tính nhanh bằng cách nào khi số mũ khổng lồ? Bình phương liên tiếp. Viết 15 thành tám cộng bốn cộng hai cộng một. Bình phương ba lần: 5, 2, 4, 16. Nhân bốn số đó lại được 19. Số phép tính chỉ tăng theo số chữ số của số mũ.",
                  FadeOut(ring), FadeOut(ns), title="Bình phương và nhân")
        for k in range(6):
            self.adv(0.5, FadeIn(bits[k], shift=RIGHT * 0.2))
            if 1 <= k <= 4:
                self.pulse(bits[k].get_left() + LEFT * 0.2, spectral_n(k, 5), r=0.3)
            self.adv(0.8)
        self.adv(0.7, FadeIn(n8))
        self.orbit_box(bits[-1], LIME, period=4.0)
        self.later(bits, n8)

        # 9 ---- dòng thời gian
        evs = [("~300 TCN", "Euclid: số nguyên tố, ƯCLN", CYAN), ("1801", "Gauss: đồng dư thức", MINT),
               ("1976", "Diffie–Hellman", GOLD), ("1977", "RSA", PEACH), ("2009", "Bitcoin: băm + chữ ký", PINK)]
        tl = Line([-3.0, 4.6, 0], [-3.0, 0.4, 0], color=DIM, stroke_width=2)
        eg = VGroup(*[VGroup(Dot([-3.0, 4.4 - 0.95 * k, 0], radius=0.09, color=c), mono(y, 18, c).move_to([-2.0, 4.4 - 0.95 * k, 0]),
                             txt(s, 20, INK).move_to([-0.6, 4.4 - 0.95 * k, 0], aligned_edge=LEFT)) for k, (y, s, c) in enumerate(evs)])
        self.beat("history", "2300 năm: từ Euclid đến blockchain",
                  "Toàn bộ câu chuyện này đi một chặng hai nghìn ba trăm năm. Euclid nghiên cứu số nguyên tố. Gauss viết về đồng dư năm 1801. Diffie và Hellman năm 1976, RSA năm 1977, và đến 2009 Bitcoin ghép băm với chữ ký số. Toán thuần tuý hoá thành hạ tầng của internet.",
                  FadeIn(tl), FadeOut(al), FadeOut(bo), FadeOut(ev), title="Từ Euclid đến blockchain")
        for k in range(5):
            self.pen([[-3.0, 4.6 - 0.95 * k + (0 if k == 0 else 0.75), 0], [-3.0, 4.4 - 0.95 * k, 0]], 0.6, evs[k][2], lit=False, pulse_end=True, pulse_r=0.35)
            self.adv(0.7)
            self.adv(0.7, FadeIn(eg[k], shift=RIGHT * 0.2))
        self.later(tl, eg)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("A = gᵃ mod p,  B = gᵇ mod p", 22, CYAN), txt("K = Bᵃ = Aᵇ = gᵃᵇ mod p", 22, GOLD),
                   txt("an toàn nhờ logarit rời rạc khó", 22, WARN)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("p = 23, g = 5; Alice chọn a = 3, Bob chọn b = 7.", 21, INK),
                    txt("A, B và khoá chung K bằng bao nhiêu?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: mỗi người công bố g mũ số bí mật của mình, rồi lũy thừa con số nhận được bằng số bí mật đó, và cả hai cùng ra g mũ a nhân b. Đố bạn: vẫn p bằng 23, g bằng 5; Alice chọn a bằng 3, Bob chọn b bằng 7. A, B và khoá chung bằng bao nhiêu?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
