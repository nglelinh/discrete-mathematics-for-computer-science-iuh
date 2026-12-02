"""Reel 9:16 - Lộ trình nghiên cứu ô-tô-mát: tàu điện 13 bài, bốn nhánh, Büchi chạy vô hạn, thuật toán học L* của Angluin, kế hoạch 10 tuần (18-14)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def arrow(a, b, col=DIM, tip=0.2, w=2.6):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


def box(label, pos, col=SOFT, w=2.2, h=0.7, size=18):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=col, stroke_width=2.4, fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, Text(label, font=BODY_FONT, font_size=size, color=INK).move_to(pos))


STOPS = ["DFA", "thiết kế", "NFA", "ε-NFA", "tập con", "Mealy", "Regex", "Kleene", "bơm", "đóng", "M–N", "Turing", "dừng"]
SP = [np.array([-3.3 + 1.1 * k, 4.4, 0]) for k in range(7)] + [np.array([3.3 - 1.1 * k, 2.8, 0]) for k in range(6)]


class AutomataRoadmap(GlowReel):
    REEL_TITLE = "Lộ trình nghiên cứu ô-tô-mát"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel lộ trình nghiên cứu ô-tô-mát: bản đồ 13 bài, Büchi, thuật toán học L*, kế hoạch 10 tuần (18-14)."

    def construct(self):
        self.setup_reel()

        # 1 ---- tàu điện 13 bài
        route = [SP[k] for k in range(7)] + [np.array([3.9, 4.4, 0]), np.array([3.9, 2.8, 0])] + [SP[k] for k in range(7, 13)]
        line = VMobject(color=DIM, stroke_width=4)
        line.set_points_as_corners(route)
        dots = VGroup(*[Circle(radius=0.2, stroke_color=SOFT, stroke_width=2.4, fill_color=CELL, fill_opacity=1).move_to(p) for p in SP])
        nums = VGroup(*[mono(str(k + 1), 14, INK).move_to(SP[k]) for k in range(13)])
        lbl = VGroup(*[txt(STOPS[k], 14, SOFT).move_to(SP[k] + [0, -0.45, 0]) for k in range(13)])
        q = VGroup(txt("13 bài: từ DFA nhỏ bé đến bài toán dừng của Turing.", 20, INK), txt("Đi tiếp từ đây theo hướng nào?", 22, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 0.9, 0])
        self.beat("hook", "Mười ba bài đã đi qua",
                  "Bạn đã đi qua mười ba bài, từ ô-tô-mát hữu hạn nhỏ bé, qua biểu thức chính quy, định lý Kleene, bổ đề bơm, Myhill và Nerode, đến máy Turing và bài toán dừng. Gần một thế kỷ nền móng của khoa học máy tính. Nhưng đây không phải điểm cuối. Lý thuyết ô-tô-mát vẫn đang sống trong chip, trình biên dịch và cả mạng nơ-ron.",
                  Create(line))
        self.adv(1.0, FadeIn(dots), FadeIn(nums), FadeIn(lbl))
        tot = sum(np.linalg.norm(route[k + 1] - route[k]) for k in range(len(route) - 1))
        cum = 0.0
        times = {}
        for k in range(len(route) - 1):
            cum += np.linalg.norm(route[k + 1] - route[k])
            times[k + 1] = cum / tot * 7.0
        stopt = {}
        for idx, p in enumerate(SP):
            for k, rp in enumerate(route):
                if np.allclose(rp, p):
                    stopt[idx] = times.get(k, 0.0)
        self.pen(route, 7.0, GOLD, lit=True, trail=0.8, pulse_end=True, pulse_r=0.8)
        for idx in range(13):
            self.pulse(SP[idx], spectral_n(idx, 13), r=0.5, at=stopt[idx])
        self.adv(7.4)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(2.0)
        self.later(line, dots, nums, lbl, q)

        # 2 ---- bốn nhánh
        root = box("Chương 18", [0, 4.8, 0], GOLD, w=2.4, h=0.55, size=18)
        br = [("Kiểm chứng mô hình, Büchi", [-2.0, 3.7, 0], CYAN), ("Ô-tô-mát trọng số, xác suất", [2.0, 3.7, 0], PEACH),
              ("Học ô-tô-mát: L* của Angluin", [-2.0, 2.4, 0], LIME), ("Khả tính → độ phức tạp", [2.0, 2.4, 0], PINK)]
        bb = [box(t, p, c, w=3.6, h=0.9, size=15) for t, p, c in br]
        lines = [Line([0, 4.5, 0], b.get_top(), color=DIM, stroke_width=2.2) for b in bb]
        n2 = txt("bốn nhánh mở rộng từ Chương 18", 20, GOLD).move_to([0, 0.9, 0])
        self.beat("branches", "Bốn nhánh nghiên cứu mở rộng",
                  "Từ chương này mở ra bốn nhánh. Một: kiểm chứng mô hình, với ô-tô-mát trên từ vô hạn. Hai: ô-tô-mát có trọng số hoặc xác suất, cầu nối sang chuỗi Markov và xử lý ngôn ngữ. Ba: học ô-tô-mát chủ động bằng thuật toán L sao của Angluin. Bốn: từ câu hỏi giải được hay không, sang giải được nhanh hay không, tức độ phức tạp ở Chương hai mươi.",
                  FadeIn(root), title="Bốn nhánh")
        for l, b, (t, p, c) in zip(lines, bb, br):
            self.adv(0.4, Create(l))
            self.pen([l.get_start(), l.get_end()], 0.8, c, lit=False, pulse_end=True, pulse_r=0.5)
            self.adv(2.6, FadeIn(b))
        self.adv(1.0, FadeIn(n2))
        self.orbit_box(n2, GOLD, pad=0.2, period=5.0)
        self.adv(4.0)
        self.later(root, *bb, *lines, n2)

        # 3 ---- Büchi
        a0, a1 = np.array([-1.7, 3.6, 0]), np.array([1.7, 3.6, 0])
        s0, s1 = node("rảnh", a0, CYAN, r=0.55, size=17), node("chờ", a1, PEACH, r=0.55, size=17)
        acc0 = Circle(radius=0.64, stroke_color=CYAN, stroke_width=2.4).move_to(a0)
        e1 = arrow(*ends(a0 + [0, 0.18, 0], a1 + [0, 0.18, 0], 0.55), GOLD)
        e2 = arrow(*ends(a1 + [0, -0.18, 0], a0 + [0, -0.18, 0], 0.55), LIME)
        l1, l2 = txt("yêu cầu", 16, GOLD).move_to([0, 4.2, 0]), txt("phản hồi", 16, LIME).move_to([0, 3.0, 0])
        lp = CurvedArrow(a1 + [-0.3, 0.55, 0], a1 + [0.3, 0.55, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        ll = txt("yêu cầu", 15, GOLD).move_to(a1 + [0, 1.4, 0])
        n3 = VGroup(txt("'mọi yêu cầu cuối cùng đều được phản hồi'", 19, INK), txt("chấp nhận ⇔ ghé trạng thái 'rảnh' VÔ HẠN lần", 19, CYAN),
                    txt("kẹt mãi ở 'chờ' ⇒ vi phạm", 19, WARN)).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("buchi", "Büchi: ô-tô-mát chạy mãi không dừng",
                  "Nhánh kiểm chứng mô hình. Hệ điều hành và giao thức mạng không dừng, nên cần ô-tô-mát đọc chuỗi vô hạn, gọi là Büchi. Ví dụ tính chất: mọi yêu cầu cuối cùng đều được phản hồi. Máy có hai trạng thái, rảnh và chờ. Một chuỗi vô hạn được chấp nhận nếu ghé trạng thái rảnh vô hạn lần. Kẹt mãi ở trạng thái chờ nghĩa là hệ thống vi phạm.",
                  title="Kiểm chứng mô hình", *[FadeIn(m) for m in (s0, s1, acc0)])
        self.adv(1.4, Create(e1), Create(e2), Create(lp), FadeIn(l1), FadeIn(l2), FadeIn(ll))
        self.orbit([a0 + [0, 0.7, 0], a1 + [0, 0.7, 0], a1 + [0, -0.7, 0], a0 + [0, -0.7, 0]], period=3.0, color=LIME, trail=1.2)
        self.adv(1.0, FadeIn(n3[0]))
        self.adv(4.0, FadeIn(n3[1]))
        self.pen(ring_points(a1 + [0, 0.95, 0], 0.5, 0.35), 2.5, WARN, closed=True, trail=0.6)
        self.adv(2.5, FadeIn(n3[2]))
        self.adv(3.0)
        self.later(s0, s1, acc0, e1, e2, lp, l1, l2, ll, n3)

        # 4 ---- L*: hộp đen + truy vấn
        bx = box("hộp đen", [-2.2, 4.3, 0], SOFT, w=2.0, h=0.8, size=20)
        lr = box("người học L*", [2.2, 4.3, 0], LIME, w=2.2, h=0.8, size=19)
        qs = [("ε", "✓", LIME), ("0", "✓", LIME), ("1", "✗", WARN), ("10", "✗", WARN), ("11", "✓", LIME)]
        ql = VGroup()
        for k, (w, a, c) in enumerate(qs):
            y = 3.2 - 0.62 * k
            ql.add(VGroup(mono(f"{w} ∈ L ?", 20, INK).move_to([-1.2, y, 0]), txt(a, 24, c).move_to([1.3, y, 0])))
        n4 = txt("truy vấn thành viên: chỉ hỏi được 'có' hoặc 'không'", 19, GOLD).move_to([0, -0.1, 0])
        self.beat("lstar", "L*: học DFA của hộp đen bằng truy vấn",
                  "Nhánh thứ ba, thuật toán L sao của Angluin, biến định lý Myhill và Nerode thành thuật toán. Ta có một hộp đen, chẳng hạn một cài đặt giao thức, và không biết bên trong. Người học chỉ được hỏi: chuỗi này có thuộc ngôn ngữ không. Rỗng, có. Không, có. Một, không. Một không, không. Một một, có. Câu trả lời được ghi vào một bảng quan sát.",
                  FadeIn(bx), FadeIn(lr), title="Học ô-tô-mát chủ động")
        for k in range(5):
            y = 3.2 - 0.62 * k
            self.pen([[1.4, 3.9, 0], [1.4, y, 0]], 0.7, LIME, lit=False)
            self.adv(1.2, FadeIn(ql[k][0]))
            self.adv(1.0, FadeIn(ql[k][1]))
            self.pulse([1.3, y, 0], ql[k][1].get_color(), r=0.4)
        self.adv(1.0, FadeIn(n4))
        self.orbit_box(n4, GOLD, pad=0.2, period=5.0)
        self.adv(3.0)
        self.later(bx, lr, ql, n4)

        # 5 ---- bảng quan sát chưa đóng
        def row(lbl, v, y, col=SOFT, vc=INK):
            return VGroup(cell(lbl, [-1.8, y, 0], w=1.6, h=0.6, color=col, size=19), cell(v, [0.1, y, 0], w=0.9, h=0.6, color=col, size=20, label_color=vc))
        hd = VGroup(txt("hàng", 17, GOLD).move_to([-1.8, 4.9, 0]), mono("E=ε", 17, GOLD).move_to([0.1, 4.9, 0]))
        r_e, r_0, r_1 = row("ε", "1", 4.2, CYAN), row("0", "1", 3.1), row("1", "0", 2.3, WARN, WARN)
        sep = Line([-2.8, 3.65, 0], [1.1, 3.65, 0], color=GOLD, stroke_width=2.4)
        tS, tSA = txt("S", 17, GOLD).move_to([-3.3, 4.2, 0]), txt("S·Σ", 17, GOLD).move_to([-3.4, 2.7, 0])
        n5 = VGroup(txt("hàng '1' = (0) khác mọi hàng trong S", 19, WARN), txt("bảng CHƯA ĐÓNG ⇒ thêm '1' vào S", 20, GOLD)).arrange(DOWN, buff=0.25).move_to([0, 0.8, 0])
        self.beat("open", "Bảng chưa đóng: hàng 1 là hàng mới",
                  "Bảng quan sát có các hàng là chuỗi trong S và các chuỗi mở rộng thêm một ký tự. Cột là hậu tố, ban đầu chỉ có rỗng. Hàng rỗng và hàng không đều ghi một. Nhưng hàng một ghi không, khác mọi hàng trong S. Bảng chưa đóng: có một hành vi mới mà ta chưa có trạng thái nào đại diện. Cách sửa là thêm chuỗi một vào S.",
                  title="Bảng quan sát", *[FadeIn(m) for m in (hd, tS, tSA, sep)])
        for r in (r_e, r_0, r_1):
            self.adv(1.2, FadeIn(r))
        self.pen(rect_points(r_1, 0.2), 2.5, WARN, trail=0.6, pulse_end=True)
        self.adv(2.7, FadeIn(n5[0]))
        self.adv(1.5, FadeIn(n5[1]))
        self.adv(3.0)
        self.later(hd, tS, tSA, sep, r_e, r_0, r_1, n5)

        # 6 ---- bảng đóng
        rows6 = [("ε", "1", CYAN), ("1", "0", PEACH), ("0", "1", CYAN), ("10", "0", PEACH), ("11", "1", CYAN)]
        ys6 = [4.3, 3.5, 2.5, 1.7, 0.9]
        rr6 = VGroup(*[row(l, v, y, c, c) for (l, v, c), y in zip(rows6, ys6)])
        sep6 = Line([-2.8, 3.0, 0], [1.1, 3.0, 0], color=GOLD, stroke_width=2.4)
        eqs = VGroup(txt("≡ ε", 18, CYAN).move_to([1.8, 2.5, 0]), txt("≡ 1", 18, PEACH).move_to([1.8, 1.7, 0]), txt("≡ ε", 18, CYAN).move_to([1.8, 0.9, 0]))
        tS6, tSA6 = txt("S", 17, GOLD).move_to([-3.3, 3.9, 0]), txt("S·Σ", 17, GOLD).move_to([-3.4, 1.7, 0])
        n6 = txt("mọi hàng của S·Σ trùng một hàng của S ⇒ ĐÓNG: 2 trạng thái", 18, GOLD).move_to([0, -0.1, 0])
        self.beat("closed", "Thêm '1' vào S: bảng đóng, 2 lớp hàng",
                  "Sau khi thêm một vào S, ta hỏi thêm vài truy vấn. Bây giờ mọi hàng mở rộng đều trùng với một hàng trong S: hàng không giống hàng rỗng, hàng một không giống hàng một, hàng một một lại giống hàng rỗng. Bảng đóng, và chỉ có hai kiểu hàng khác nhau, vậy giả thuyết của ta có hai trạng thái.",
                  title="Bảng đóng", *[FadeIn(m) for m in (tS6, tSA6, sep6)])
        for r in rr6:
            self.adv(1.0, FadeIn(r))
        for k in range(3):
            self.pen([rr6[2 + k][1].get_right(), [1.5, ys6[2 + k], 0]], 0.8, rows6[2 + k][2], lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.4, FadeIn(eqs[k]))
        self.adv(1.0, FadeIn(n6))
        self.orbit_box(n6, GOLD, pad=0.2, period=6.0)
        self.adv(3.0)
        self.later(tS6, tSA6, sep6, rr6, eqs, n6)

        # 7 ---- giả thuyết DFA + truy vấn tương đương
        c0, c1 = np.array([-1.7, 4.0, 0]), np.array([1.7, 4.0, 0])
        d0, d1 = node("[ε]", c0, CYAN, r=0.5, size=19), node("[1]", c1, PEACH, r=0.5, size=19)
        ac = Circle(radius=0.58, stroke_color=CYAN, stroke_width=2.4).move_to(c0)
        st = arrow([-3.5, 4.0, 0], [-2.3, 4.0, 0], SOFT)
        f1 = arrow(*ends(c0 + [0, 0.17, 0], c1 + [0, 0.17, 0], 0.5), GOLD)
        f2 = arrow(*ends(c1 + [0, -0.17, 0], c0 + [0, -0.17, 0], 0.5), GOLD)
        lo0 = CurvedArrow(c0 + [-0.25, 0.5, 0], c0 + [0.25, 0.5, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lo1 = CurvedArrow(c1 + [-0.25, 0.5, 0], c1 + [0.25, 0.5, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lbs = [mono("0", 18, GOLD).move_to(c0 + [0, 1.2, 0]), mono("0", 18, GOLD).move_to(c1 + [0, 1.2, 0]), mono("1", 18, GOLD).move_to([0, 4.5, 0]), mono("1", 18, GOLD).move_to([0, 3.5, 0])]
        te = box("giáo viên: có phản ví dụ không?", [0, 1.9, 0], LIME, w=5.4, h=0.75, size=18)
        ok = txt("không ⇒ đúng ô-tô-mát!", 22, LIME).move_to([0, 0.9, 0])
        self.beat("hyp", "Giả thuyết DFA + truy vấn tương đương",
                  "Từ bảng đóng đọc ra ô-tô-mát giả thuyết. Mỗi lớp hàng là một trạng thái, đọc ký tự thì nhìn hàng mở rộng trùng hàng nào. Trạng thái rỗng chấp nhận vì cột rỗng ghi một. Ta thu được đúng ô-tô-mát chẵn lẻ hai trạng thái. Người học đem nó hỏi giáo viên: có phản ví dụ không? Giáo viên trả lời không, vậy học xong.",
                  title="Giả thuyết", *[FadeIn(m) for m in (d0, d1, ac, st)])
        self.adv(1.4, *[Create(m) for m in (f1, f2, lo0, lo1)], *[FadeIn(m) for m in lbs])
        self.pen([c0, c1, c0 + [0, -0.5, 0]], 2.5, GOLD, lit=True, pulse_end=True, pulse_r=0.6)
        self.adv(2.8, FadeIn(te))
        self.pen([[0, 3.1, 0], [0, 2.3, 0]], 1.0, LIME, lit=False, pulse_end=True, pulse_r=0.5)
        self.adv(1.8, FadeIn(ok))
        self.pen(rect_points(ok, 0.25), 3.0, LIME, trail=0.6)
        self.adv(4.0)
        self.later(d0, d1, ac, st, f1, f2, lo0, lo1, *lbs, te, ok)

        # 8 ---- ánh xạ bài toán thực tế -> công cụ
        mp = [("Tường lửa kiểm gói tin 100 Gbps", "DFA, tối tiểu hoá", CYAN), ("Hàm đệ quy có bao giờ treo?", "Bài toán dừng, Rice", WARN),
              ("Giao thức có bế tắc không?", "Büchi, logic LTL", PEACH), ("Suy ra máy trạng thái của chip", "Thuật toán L*", LIME)]
        tbl = VGroup()
        for k, (a, b, c) in enumerate(mp):
            y = 4.4 - 1.05 * k
            tbl.add(VGroup(box(a, [-1.7, y, 0], c, w=3.9, h=0.8, size=15), box(b, [2.4, y, 0], SOFT, w=2.5, h=0.8, size=15),
                           arrow([0.3, y, 0], [1.05, y, 0], c, 0.18, 2.6)))
        n8 = txt("định vị đề tài của bạn trên bản đồ ô-tô-mát", 19, GOLD).move_to([0, 0.0, 0])
        self.beat("map", "Bài toán thực tế ↔ công cụ của Chương 18",
                  "Bảng ánh xạ giúp định vị đề tài. Bộ lọc tường lửa tốc độ một trăm gigabit dùng DFA và tối tiểu hoá. Kiểm tra hàm đệ quy có treo hay không đụng bài toán dừng và định lý Rice. Kiểm chứng giao thức không bế tắc dùng Büchi và logic thời gian tuyến tính. Suy ra máy trạng thái của chip hộp đen dùng thuật toán L sao.",
                  title="Bản đồ ứng dụng")
        for r in tbl:
            self.adv(0.8, FadeIn(r[0]))
            self.pen([[0.3, r[0][0].get_center()[1], 0], [1.05, r[0][0].get_center()[1], 0]], 0.8, r[2].get_color(), lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(2.4, FadeIn(r[1]), FadeIn(r[2]))
        self.adv(1.0, FadeIn(n8))
        self.orbit_box(n8, GOLD, pad=0.2, period=5.0)
        self.adv(1.0)
        self.later(tbl, n8)

        # 9 ---- kế hoạch 10 tuần
        plan = [("T1–3: chứng minh lại tập con, bơm, Myhill–Nerode", 1, 3, CYAN), ("T4–5: Kleene và tính đóng", 4, 5, PEACH),
                ("T6–7: máy Turing, không quyết định được", 6, 7, LIME), ("T8: chọn nhánh, đọc ~10 bài báo", 8, 8, GOLD), ("T9–10: viết 6 trang hoặc trình bày", 9, 10, PINK)]
        gx0, gw = -3.2, 0.64
        axis = VGroup(Line([gx0, 1.1, 0], [gx0 + gw * 10, 1.1, 0], color=DIM, stroke_width=2.4),
                      *[mono(str(k + 1), 14, SOFT).move_to([gx0 + gw * (k + 0.5), 0.8, 0]) for k in range(10)])
        gb = VGroup()
        for k, (t, a, b, c) in enumerate(plan):
            y = 4.5 - 0.78 * k
            bar = Rectangle(width=gw * (b - a + 1) - 0.06, height=0.3, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([gx0 + gw * (a - 1) + 0.03, y, 0], aligned_edge=LEFT)
            gb.add(VGroup(txt(t, 15, INK).move_to([-3.2, y + 0.36, 0], aligned_edge=LEFT), bar))
        n9 = txt("10 tuần ≈ một ghi chú tổng hợp hoặc buổi thuyết trình ngắn", 18, GOLD).move_to([0, 0.0, 0])
        self.beat("plan", "Kế hoạch tự đọc 10 tuần",
                  "Kế hoạch tự đọc mười tuần. Tuần một đến ba: tự chứng minh lại xây dựng tập con, bổ đề bơm và Myhill, Nerode. Tuần bốn, năm: Kleene và tính đóng. Tuần sáu, bảy: máy Turing và tính không quyết định được. Tuần tám: chọn một nhánh và đọc khoảng mười bài báo. Tuần chín, mười: viết ghi chú sáu trang hoặc chuẩn bị buổi trình bày.",
                  FadeIn(axis), title="Kế hoạch 10 tuần")
        for k, g in enumerate(gb):
            self.adv(0.4, FadeIn(g[0]))
            self.pen([g[1].get_left(), g[1].get_right()], 1.8, plan[k][3], lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(1.8, GrowFromEdge(g[1], LEFT))
            self.adv(1.0)
        self.adv(1.0, FadeIn(n9))
        self.orbit_box(n9, GOLD, pad=0.2, period=6.0)
        self.adv(1.5)
        self.later(axis, gb, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("bốn nhánh: kiểm chứng, trọng số/xác suất, học L*, độ phức tạp", 19, CYAN),
                   txt("L* = Myhill–Nerode thành thuật toán (truy vấn thành viên + tương đương)", 18, LIME),
                   txt("chọn một nhánh, đọc ~10 bài báo, viết 6 trang", 19, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Angluin's L* cần hai loại câu hỏi nào?", 21, INK),
                    txt("Và nó dựa trên định lý nào của Chương 18?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: từ Chương mười tám mở ra bốn nhánh nghiên cứu, kiểm chứng mô hình, ô-tô-mát trọng số và xác suất, học ô-tô-mát, và độ phức tạp. Thuật toán L sao chính là Myhill và Nerode biến thành thuật toán. Đố bạn: L sao dùng hai loại câu hỏi nào, và nó dựa trên định lý nào của chương này?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
