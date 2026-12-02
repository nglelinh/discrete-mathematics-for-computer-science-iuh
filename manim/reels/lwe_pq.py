"""Reel 9:16 - Hậu lượng tử: thu thập hôm nay giải mã mai sau, nhiễu LWE phá khử Gauss mod 17, chuẩn NIST 2024 (15-06)."""
from glow_reel import *  # noqa: F401,F403


class LwePq(GlowReel):
    REEL_TITLE = "Thêm nhiễu để giấu bí mật"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel mật mã hậu lượng tử và LWE (15-06)."

    def lock(self, name, pos, col):
        body = RoundedRectangle(width=1.3, height=1.0, corner_radius=0.15, color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.5)
        shackle = Arc(radius=0.38, start_angle=0, angle=PI, color=col, stroke_width=4).next_to(body, UP, buff=-0.02)
        return VGroup(shackle, body, txt(name, 18, col).move_to(body)).move_to(pos)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        l1, l2 = self.lock("RSA", [-1.5, 3.8, 0], CYAN), self.lock("ECC / DH", [1.5, 3.8, 0], PEACH)
        q = VGroup(txt("Cả internet đang khoá bằng hai ổ này.", 23, INK),
                   txt("Máy tính lượng tử đủ lớn sẽ mở được cả hai.", 23, WARN)).arrange(DOWN, buff=0.2).move_to([0, 1.6, 0])
        self.beat("hook", "RSA và Diffie–Hellman trước máy tính lượng tử",
                  "Gần như mọi kết nối an toàn trên internet hôm nay khoá bằng RSA hoặc Diffie Hellman trên đường cong elliptic. Năm 1994, Peter Shor chỉ ra rằng một máy tính lượng tử đủ lớn sẽ phá được cả hai trong thời gian đa thức.",
                  FadeIn(l1), FadeIn(l2))
        self.orbit_box(l1, CYAN, period=4.0)
        self.orbit_box(l2, PEACH, period=4.0)
        self.adv(2.0, FadeIn(q))
        self.pulse(l1.get_center(), WARN, r=1.0, at=0.5)
        self.pulse(l2.get_center(), WARN, r=1.0, at=0.9)
        self.adv(1.5)
        self.later(l1, l2, q)

        # 2 ---- thu thập hôm nay
        vault = VGroup(RoundedRectangle(width=1.8, height=1.6, corner_radius=0.2, color=WARN, stroke_width=2.5), txt("kho lưu\ncủa kẻ xấu", 18, WARN)).move_to([2.2, 3.4, 0])
        vault[1].move_to(vault[0])
        src = VGroup(Circle(radius=0.4, color=CYAN, stroke_width=2.5), txt("bạn", 18, CYAN)).move_to([-2.6, 3.4, 0])
        tl = Line([-3.2, 1.4, 0], [3.2, 1.4, 0], color=DIM)
        yrs = VGroup(mono("hôm nay", 16, SOFT).move_to([-3.0, 1.0, 0]), mono("+10–15 năm?", 16, WARN).move_to([2.6, 1.0, 0]))
        n2 = txt("\"thu thập hôm nay, giải mã ngày mai\"", 22, GOLD).move_to([0, 0.1, 0])
        self.beat("harvest", "Thu thập hôm nay, giải mã ngày mai",
                  "Máy lượng tử đủ mạnh chưa có. Nhưng kẻ xấu có thể chép lại dữ liệu mã hoá ngay hôm nay, cất vào kho, rồi chờ mười hay mười lăm năm nữa mới mở. Hồ sơ bệnh án hay bí mật quốc gia vẫn còn giá trị lúc đó. Vì vậy phải đổi ổ khoá từ bây giờ.",
                  FadeIn(src), FadeIn(vault), FadeIn(tl), FadeIn(yrs), title="Đổi khoá từ bây giờ")
        for k in range(8):
            self.pen([src.get_right(), vault.get_left()], 0.8, spectral_n(k, 8), lit=False, delay=0.3 * k, trail=0.35)
        self.adv(3.2)
        self.pen([[-3.2, 1.4, 0], [3.2, 1.4, 0]], 3.0, WARN, trail=0.6)
        self.adv(3.0)
        self.pulse(vault.get_center(), WARN, r=1.1)
        self.adv(0.6, FadeIn(n2))
        self.later(src, vault, tl, yrs, n2)

        # 3 ---- không nhiễu: khử Gauss
        eq = VGroup(mono("2·s₁ + 1·s₂ ≡ 11  (mod 17)", 22, INK), mono("4·s₁ + 3·s₂ ≡ 10  (mod 17)", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 4.2, 0])
        st = VGroup(mono("PT2 − 2·PT1:  s₂ ≡ 10 − 22 = −12 ≡ 5", 21, LIME), mono("thế lại:  2·s₁ ≡ 11 − 5 = 6  →  s₁ = 3", 21, LIME)).arrange(DOWN, buff=0.2).move_to([0, 2.4, 0])
        ok = txt("không có nhiễu: tìm ra bí mật s = (3, 5) trong 2 bước", 22, GOLD).move_to([0, 1.2, 0])
        self.beat("gauss", "Không nhiễu: khử Gauss giải ngay ra bí mật",
                  "Thử ý tưởng mới với số nhỏ. Bí mật là cặp số s bằng 3 và 5, mọi phép tính lấy dư cho 17. Công khai hai phương trình tuyến tính. Lấy phương trình hai trừ hai lần phương trình một, ra s2 bằng 5, thế lại ra s1 bằng 3. Quá dễ.",
                  FadeIn(eq), title="Hệ phương trình mod 17")
        self.pen(rect_points(eq, 0.2), 2.0, CYAN, trail=0.5, lit=False)
        self.adv(2.2)
        for k in range(2):
            self.adv(0.8, FadeIn(st[k], shift=DOWN * 0.2))
            self.adv(1.2)
        self.adv(0.6, FadeIn(ok))
        self.later(eq, st, ok)

        # 4 ---- có nhiễu
        eq4 = VGroup(mono("2·s₁ + 1·s₂ ≡ 11 + 1 = 12", 22, INK), mono("4·s₁ + 3·s₂ ≡ 10 − 1 = 9", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 4.2, 0])
        noise = VGroup(mono("+1", 20, WARN).next_to(eq4[0], RIGHT, buff=0.2), mono("−1", 20, WARN).next_to(eq4[1], RIGHT, buff=0.2))
        st4 = mono("PT2 − 2·PT1:  s₂ ≡ 9 − 24 = −15 ≡ 2", 21, WARN).move_to([0, 2.6, 0])
        bad = txt("đáp án thật là 5: nhiễu nhỏ ±1 làm khử Gauss sai hoàn toàn", 21, WARN).move_to([0, 1.7, 0])
        self.beat("noise", "Thêm nhiễu ±1: khử Gauss ra sai bét",
                  "Giờ cộng thêm một chút nhiễu: vế phải của phương trình một cộng 1, phương trình hai trừ 1. Kẻ tấn công làm y hệt, lấy phương trình hai trừ hai lần phương trình một, và ra s2 bằng 2. Sai hoàn toàn, vì phép trừ đã khuếch đại nhiễu và lấy dư làm nó lạc đi.",
                  FadeIn(eq4), title="Học có nhiễu (LWE)")
        for k in range(2):
            self.pulse(noise[k].get_center(), WARN, r=0.5)
            self.adv(0.7, FadeIn(noise[k], scale=0.5))
        self.adv(1.2)
        self.adv(0.8, FadeIn(st4, shift=DOWN * 0.2))
        self.adv(1.2)
        self.adv(0.6, FadeIn(bad))
        self.later(eq4, noise, st4, bad)

        # 5 ---- hình học: lưới
        b1, b2 = np.array([0.9, 0.25, 0]), np.array([0.35, 0.8, 0])
        C = np.array([0, 3.2, 0])
        pts = [C + i * b1 + j * b2 for i in range(-5, 6) for j in range(-5, 6)]
        pts = [p for p in pts if abs(p[0]) < 3.6 and 1.0 < p[1] < 5.3]
        dots = VGroup(*[Dot(p, radius=0.06, color=SOFT) for p in pts])
        secret = C + 1 * b1 + 1 * b2
        noisy = secret + np.array([0.22, -0.17, 0])
        sd = Dot(secret, radius=0.1, color=LIME)
        nd = Dot(noisy, radius=0.1, color=WARN)
        n5 = txt("tìm điểm lưới gần nhất: 2 chiều thì dễ, 1000 chiều thì cực khó", 21, GOLD).move_to([0, 0.3, 0])
        self.beat("lattice", "Nhìn bằng hình: một điểm bị đẩy lệch khỏi lưới",
                  "Nhìn bằng hình: các phương trình tạo ra một mạng lưới điểm đều đặn. Không nhiễu, kết quả nằm đúng một điểm lưới. Có nhiễu, nó bị đẩy lệch ra một chút. Tìm lại điểm lưới gần nhất trong hai chiều thì nhìn là thấy, nhưng trong hàng trăm chiều thì không ai biết làm nhanh, kể cả máy lượng tử.",
                  FadeIn(dots, lag_ratio=0.01), title="Mạng tinh thể")
        self.adv(0.6, FadeIn(sd))
        self.pulse(secret, LIME, r=0.5)
        self.pen([secret, noisy], 0.8, WARN, lit=False, pulse_end=True, pulse_r=0.4)
        self.adv(1.0, FadeIn(nd))
        for r in (0.4, 0.8, 1.2):
            c = Circle(radius=r, color=WARN, stroke_width=1.5, stroke_opacity=0.7).move_to(noisy)
            self.adv(0.7, Create(c))
            self.add(c)
            self.live.append(c)
        self.adv(0.7, FadeIn(n5))
        self.later(dots, sd, nd, n5)

        # 6 ---- số chiều
        dim = ValueTracker(2)
        num6 = always_redraw(lambda: mono(f"số chiều: {int(round(dim.get_value()))}", 30, GOLD).move_to([0, 4.4, 0]))
        rows = VGroup(*[mono(s, 21, c) for s, c in [("ML-KEM-512:  512 chiều", CYAN), ("ML-KEM-768:  768 chiều", LIME),
                                                      ("ML-KEM-1024: 1024 chiều", PEACH)]]).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, 2.6, 0])
        n6 = txt("phép tính trong vành đa thức mod X²⁵⁶ + 1, tăng tốc bằng NTT", 20, SOFT).move_to([0, 1.2, 0])
        self.beat("dims", "Ngoài đời: hàng trăm chiều, dùng đa thức cho nhanh",
                  "Ngoài đời, ví dụ hai chiều được phóng lên hàng trăm chiều. Chuẩn ML KEM có ba mức: 512, 768 và 1024 chiều, xếp từ các khối đa thức bậc 256. Phép tính trên đa thức được tăng tốc bằng NTT, họ hàng của biến đổi Fourier nhanh, nên chạy nhanh ngang đường cong elliptic.",
                  title="Hàng trăm chiều")
        self.add(num6)
        self.adv(4.0, dim.animate(rate_func=smooth).set_value(1024))
        for k in range(3):
            self.pen([rows[k].get_left(), rows[k].get_right()], 0.9, [CYAN, LIME, PEACH][k], lit=False)
            self.adv(1.1, FadeIn(rows[k]))
        self.adv(0.6, FadeIn(n6))
        self.later(num6, rows, n6)

        # 7 ---- chuẩn NIST
        cards = [("FIPS 203", "ML-KEM", "từ Kyber: đóng gói khoá", CYAN), ("FIPS 204", "ML-DSA", "từ Dilithium: chữ ký (lưới)", LIME),
                 ("FIPS 205", "SLH-DSA", "từ SPHINCS+: chữ ký (hàm băm)", PEACH)]
        cg = VGroup(*[VGroup(RoundedRectangle(width=7.0, height=1.0, corner_radius=0.15, color=c, stroke_width=2.2),
                             mono(a, 20, c).move_to([-2.6, 0, 0]), txt(b, 22, INK).move_to([-0.7, 0, 0]),
                             txt(d, 17, SOFT).move_to([1.9, 0, 0])) for a, b, d, c in cards]).arrange(DOWN, buff=0.3).move_to([0, 3.3, 0])
        date = mono("NIST, 13/08/2024", 24, GOLD).move_to([0, 1.2, 0])
        self.beat("nist", "13/08/2024: NIST ban hành 3 chuẩn hậu lượng tử",
                  "Ngày 13 tháng 8 năm 2024, Viện Tiêu chuẩn và Công nghệ Mỹ ban hành ba chuẩn đầu tiên. FIPS 203 là ML KEM, từ Kyber, dùng để thoả thuận khoá. FIPS 204 là ML DSA, chữ ký dựa trên lưới. FIPS 205 là SLH DSA, chữ ký chỉ dựa trên hàm băm.",
                  FadeIn(date), title="Chuẩn NIST 2024")
        for k in range(3):
            self.adv(0.7, FadeIn(cg[k], shift=UP * 0.2))
            self.pen(rect_points(cg[k][0], 0.0), 1.6, cards[k][3], lit=False, trail=0.5)
            self.adv(1.8)
        self.later(cg, date)

        # 8 ---- chế độ lai
        k1 = VGroup(RoundedRectangle(width=2.2, height=0.8, corner_radius=0.15, color=PEACH), txt("X25519", 20, PEACH)).move_to([-2.0, 4.4, 0])
        k2 = VGroup(RoundedRectangle(width=2.2, height=0.8, corner_radius=0.15, color=CYAN), txt("ML-KEM-768", 20, CYAN)).move_to([2.0, 4.4, 0])
        for g in (k1, k2):
            g[1].move_to(g[0])
        h = VGroup(RoundedRectangle(width=2.4, height=0.8, corner_radius=0.15, color=GOLD), txt("băm chung", 20, GOLD)).move_to([0, 2.6, 0])
        h[1].move_to(h[0])
        key = VGroup(RoundedRectangle(width=2.4, height=0.8, corner_radius=0.15, color=LIME), txt("khoá phiên", 20, LIME)).move_to([0, 1.2, 0])
        key[1].move_to(key[0])
        n8 = txt("muốn đọc trộm phải phá được CẢ HAI", 22, GOLD).move_to([0, 0.1, 0])
        self.beat("hybrid", "Chế độ lai: khoá cổ điển + khoá hậu lượng tử",
                  "Trong lúc chuyển giao, trình duyệt và máy chủ dùng chế độ lai: chạy song song một trao đổi khoá cổ điển X25519 và một ML KEM, rồi băm cả hai kết quả thành một khoá phiên. Kẻ tấn công phải phá được cả hai mới đọc trộm được.",
                  FadeIn(k1), FadeIn(k2), title="Chế độ lai")
        for rep in range(2):
            self.pen([k1.get_bottom(), h.get_top() + LEFT * 0.4], 1.0, PEACH, lit=False, trail=0.5)
            self.pen([k2.get_bottom(), h.get_top() + RIGHT * 0.4], 1.0, CYAN, lit=False, trail=0.5)
            self.adv(1.1, FadeIn(h) if rep == 0 else Wait(0))
            self.pen([h.get_bottom(), key.get_top()], 0.8, GOLD, lit=False, pulse_end=True)
            self.adv(0.9, FadeIn(key) if rep == 0 else Wait(0))
            self.adv(0.5)
        self.adv(0.6, FadeIn(n8))
        self.later(k1, k2, h, key, n8)

        # 9 ---- kích thước
        rows9 = [("X25519 khoá công khai", 32, PEACH), ("RSA-2048 khoá công khai", 256, SOFT),
                 ("ML-KEM-768 khoá đóng gói", 1184, CYAN), ("ML-KEM-768 bản mã", 1088, LIME)]
        bars, labs = VGroup(), VGroup()
        for k, (nm, b, c) in enumerate(rows9):
            y = 4.6 - 0.95 * k
            w = 5.6 * b / 1184
            bars.add(Rectangle(width=max(w, 0.04), height=0.36, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([-3.2, y - 0.25, 0], aligned_edge=LEFT))
            labs.add(VGroup(txt(nm, 18, c).move_to([-3.2, y + 0.12, 0], aligned_edge=LEFT), mono(f"{b} B", 18, INK).next_to(bars[-1], RIGHT, buff=0.15)))
        n9 = txt("khoá lớn gấp vài chục lần: phải tối ưu giao thức mạng", 20, SOFT).move_to([0, 0.5, 0])
        self.beat("sizes", "Cái giá: khoá và bản mã lớn hơn nhiều",
                  "Cái giá phải trả là kích thước. Khoá công khai X25519 chỉ 32 byte. RSA 2048 bit là 256 byte. Khoá ML KEM 768 dài 1184 byte, bản mã 1088 byte, gấp mấy chục lần. Giao thức mạng và phần cứng bảo mật phải được tối ưu lại.",
                  title="Cái giá kích thước")
        for k in range(4):
            self.adv(0.5, FadeIn(labs[k][0]))
            self.pen([bars[k].get_left(), bars[k].get_right()], 0.9, rows9[k][2], lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(0.9, GrowFromEdge(bars[k], LEFT))
            self.adv(0.4, FadeIn(labs[k][1]))
        self.adv(0.6, FadeIn(n9))
        self.later(bars, labs, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("b ≡ A·s + e (mod q): nhiễu nhỏ e giấu bí mật s", 22, GOLD),
                   txt("FIPS 203/204/205 (NIST, 2024)", 22, CYAN),
                   txt("chế độ lai X25519 + ML-KEM trong lúc chuyển giao", 22, LIME)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("q = 17, bí mật s = (1, 4); vẫn hai hàng (2, 1) và (4, 3).", 21, INK),
                    txt("Nhiễu e = (+1, 0). Khử Gauss ra s₂ bằng mấy?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: thêm một chút nhiễu nhỏ vào hệ phương trình tuyến tính modulo q là đủ biến bài toán dễ thành bài toán khó, kể cả với máy lượng tử. Đố bạn: q bằng 17, bí mật s bằng 1 và 4, vẫn hai hàng như cũ, nhiễu cộng 1 ở phương trình đầu. Khử Gauss ra s2 bằng bao nhiêu?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
