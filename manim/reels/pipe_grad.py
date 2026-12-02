"""Reel 9:16 - filter-map-reduce và một bước gradient descent cho f_w(x) = w·x (06-04)."""
from glow_reel import *  # noqa: F401,F403

S = [4, 7, 9, 5, 10]


def L(w):
    return 0.5 * (2 * w - 10) ** 2


def xs(n, gap=1.55):
    return [(k - (n - 1) / 2) * gap for k in range(n)]


class PipeGrad(GlowReel):
    REEL_TITLE = "Mọi thứ đều là hàm"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel filter-map-reduce và một bước học tham số (06-04)."

    def row(self, vals, y, color, label_color=INK, gap=1.55, w=1.15):
        return VGroup(*[cell(v, [x, y, 0], w=w, h=0.72, color=color, size=26, label_color=label_color).set_z_index(8)
                        for v, x in zip(vals, xs(len(vals), gap))])

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        r0 = self.row(S, 4.3, CYAN)
        lab0 = mono("S = [4, 7, 9, 5, 10]", 22, SOFT).move_to([0, 5.1, 0])
        pipe = mono("reduce ∘ map ∘ filter", 30, GOLD).move_to([0, 1.6, 0])
        sub = txt("ba hàm thuần, ghép nối tiếp, không sửa S", 22, SOFT).move_to([0, 0.8, 0])
        self.beat("hook", "Một pipeline = hợp của ba hàm",
                  "Từ máy Turing tới mô hình học máy, mọi thứ đều là hàm. Bắt đầu với danh sách điểm 4, 7, 9, 5, 10. Ta sẽ cho nó chạy qua ba hàm thuần ghép nối tiếp: filter, map, rồi reduce.",
                  FadeIn(lab0))
        for k in range(5):
            self.pulse(r0[k].get_center(), CYAN, r=0.55)
            self.adv(0.4, FadeIn(r0[k], scale=0.6))
        self.adv(0.7, FadeIn(pipe))
        self.pen(rect_points(pipe, 0.2), 2.4, GOLD, trail=0.6)
        self.adv(2.5)
        self.adv(0.6, FadeIn(sub))
        self.later(pipe, sub)

        # 2 ---- filter
        r1v = [7, 9, 5, 10]
        r1 = self.row(r1v, 2.6, MINT)
        fl = mono("filter(x ≥ 5)", 24, MINT).move_to([0, 3.45, 0])
        self.beat("filter", "filter(x ≥ 5) → [7, 9, 5, 10]",
                  "Hàm thứ nhất, filter, giữ lại các điểm từ 5 trở lên. Bút sáng quét qua từng phần tử: 4 bị loại, 7, 9, 5 và 10 được giữ. Kết quả là một danh sách mới bốn phần tử.",
                  FadeIn(fl), title="Bước 1: filter")
        j = 0
        for k, v in enumerate(S):
            p = r0[k].get_center()
            if v >= 5:
                q = r1[j].get_center()
                self.pen([p + DOWN * 0.38, q + UP * 0.38], 0.7, MINT, lit=True, lit_width=2, lit_opacity=0.45,
                         pulse_end=True, pulse_r=0.4)
                self.adv(0.8, FadeIn(r1[j], scale=0.7))
                j += 1
            else:
                self.pulse(p, WARN, r=0.7)
                self.adv(0.8, r0[k][0].animate.set_stroke(WARN, 3), r0[k][1].animate.set_color(WARN))
        self.adv(0.4)

        # 3 ---- map
        r2v = [70, 90, 50, 100]
        r2 = self.row(r2v, 0.7, PEACH)
        mp = mono("map(x → 10·x)", 24, PEACH).move_to([0, 1.6, 0])
        self.beat("map", "map(x → 10x) → [70, 90, 50, 100]",
                  "Hàm thứ hai, map, áp cùng một quy tắc lên từng phần tử: nhân 10 để đổi sang thang điểm 100. Bảy thành 70, chín thành 90, năm thành 50, mười thành 100. Độ dài danh sách giữ nguyên.",
                  FadeIn(mp), title="Bước 2: map")
        for k in range(4):
            self.pen([r1[k].get_center() + DOWN * 0.38, r2[k].get_center() + UP * 0.38], 0.7, PEACH, lit=True,
                     lit_width=2, lit_opacity=0.45, pulse_end=True, pulse_r=0.4)
            self.adv(0.85, FadeIn(r2[k], scale=0.7))
        self.adv(0.4)

        # 4 ---- reduce
        acc_vals = [0, 70, 160, 210, 310]
        rd = mono("reduce(+, 0)", 24, GOLD).move_to([0, -0.3, 0])
        acc = cell("0", [0, -1.25, 0], w=1.6, h=0.8, color=GOLD, size=30, label_color=GOLD).set_z_index(8)
        self.beat("reduce", "reduce(+) → 310, trung bình 77,5",
                  "Hàm thứ ba, reduce, gộp cả danh sách về một con số. Bộ tích lũy bắt đầu từ 0 rồi cộng dần: 70, 160, 210, cuối cùng 310. Chia cho 4 phần tử, điểm trung bình là 77 phẩy 5.",
                  FadeIn(rd), FadeIn(acc), title="Bước 3: reduce")
        for k in range(4):
            self.pen([r2[k].get_center() + DOWN * 0.38, acc.get_center() + UP * 0.42], 0.8, spectral_n(k, 4),
                     lit=False, trail=0.6)
            self.adv(0.8)
            new = cell(str(acc_vals[k + 1]), acc.get_center(), w=1.6, h=0.8, color=GOLD, size=30,
                       label_color=GOLD).set_z_index(8)
            self.pulse(acc.get_center(), GOLD, r=0.9)
            self.adv(0.5, Transform(acc, new))
        avg = mono("310 / 4 = 77,5", 26, LIME).move_to([0, -2.05, 0])
        self.adv(0.6, FadeIn(avg))
        self.later(r0, r1, r2, fl, mp, rd, acc, avg, lab0)

        # 5 ---- thuần
        s_again = self.row(S, 4.0, CYAN)
        tag = mono("S vẫn = [4, 7, 9, 5, 10]", 24, CYAN).move_to([0, 3.0, 0])
        comp = mono("avg = reduce(map(filter(S))) / 4", 22, GOLD).move_to([0, 1.7, 0])
        why = VGroup(txt("Cùng đầu vào → luôn cùng đầu ra", 24, LIME),
                     txt("dễ kiểm thử, dễ chạy song song", 22, SOFT)).arrange(DOWN, buff=0.2).move_to([0, 0.4, 0])
        self.beat("pure", "Hàm thuần: S không hề bị sửa",
                  "Điều quan trọng: cả ba bước đều là hàm thuần. Mảng gốc S vẫn nguyên vẹn, mỗi bước tạo một danh sách mới. Cùng đầu vào luôn cho cùng đầu ra, nên pipeline dễ kiểm thử và chạy song song trên nhiều máy.",
                  FadeIn(s_again), FadeIn(tag), title="Hàm thuần")
        self.orbit_box(s_again, CYAN, pad=0.2, period=6.0)
        self.adv(1.0)
        self.adv(0.7, FadeIn(comp))
        self.pen([comp.get_left() + LEFT * 0.2, comp.get_right() + RIGHT * 0.2], 1.4, GOLD, lit=False)
        self.adv(1.6)
        self.adv(0.7, FadeIn(why))
        self.later(s_again, tag, comp, why)

        # 6 ---- mô hình f_w và hàm mất mát
        ax = Axes(x_range=[1.5, 7.5, 1], y_range=[0, 26, 5], x_length=6.6, y_length=4.2,
                  axis_config={"color": DIM, "stroke_width": 2, "include_tip": False}).move_to([0, 2.55, 0])
        ticks = VGroup(*[txt(str(v), 18, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in range(2, 8)])
        par = ax.plot(L, x_range=[1.5, 7.5], color=CYAN, stroke_width=3)
        wl = txt("w", 22, SOFT).next_to(ax.x_axis.get_right(), RIGHT, buff=0.1)
        ll = txt("L(w)", 22, SOFT).next_to(ax.y_axis.get_top(), UP, buff=0.1)
        info = VGroup(mono("f(x) = w·x,  dữ liệu (x=2, y=10)", 21, INK),
                      mono("w₀ = 3 → ŷ = 6, sai số −4", 21, INK),
                      mono("L = ½(ŷ − y)² = 8,00", 24, GOLD)).arrange(DOWN, buff=0.18).move_to([0, -1.05, 0])
        self.beat("loss", "w₀ = 3: dự đoán 6, mất mát 8",
                  "Giờ một hàm có tham số: f của w tại x bằng w nhân x. Dữ liệu là x bằng 2, y bằng 10, đáp án đúng là w bằng 5. Mô hình khởi tạo w bằng 3, dự đoán 6, sai 4, mất mát nửa bình phương sai số bằng 8.",
                  FadeIn(ax), FadeIn(ticks), FadeIn(wl), FadeIn(ll), title="Học là tối ưu một hàm")
        pts = [ax.c2p(w, L(w)) for w in np.linspace(1.5, 7.5, 60)]
        self.pen(pts, 2.2, CYAN, lit=False)
        self.adv(2.3, Create(par))
        dot = Dot(ax.c2p(3, L(3)), color=GOLD, radius=0.1).set_z_index(9)
        self.pulse(dot.get_center(), GOLD, r=0.6)
        self.adv(0.6, FadeIn(dot))
        for k in range(3):
            self.adv(0.6, FadeIn(info[k]))
        self.later(info)

        # 7 ---- gradient
        tan = ax.plot(lambda w: L(3) - 8 * (w - 3), x_range=[2.0, 4.1], color=WARN, stroke_width=3)
        g7 = VGroup(mono("L'(w) = (w·x − y)·x", 22, INK),
                    mono("L'(3) = (6 − 10)·2 = −8", 24, WARN)).arrange(DOWN, buff=0.2).move_to([0, -0.95, 0])
        self.beat("grad", "Đạo hàm L'(3) = −8: dốc xuống bên phải",
                  "Đạo hàm của mất mát theo w bằng sai số nhân x. Tại w bằng 3, đó là trừ 4 nhân 2, bằng trừ 8. Độ dốc âm nghĩa là tăng w thì mất mát giảm, nên ta phải bước sang phải.",
                  title="Gradient")
        self.pen([ax.c2p(2.0, L(3) + 8), ax.c2p(4.1, L(3) - 8.8)], 1.2, WARN, lit=False)
        self.adv(1.3, Create(tan))
        for k in range(2):
            self.adv(0.6, FadeIn(g7[k]))
        arr = Arrow(ax.c2p(3, 12.5), ax.c2p(4.2, 12.5), buff=0, color=LIME, stroke_width=4)
        self.adv(0.7, GrowArrow(arr))
        self.pulse(dot.get_center(), WARN, r=0.7)
        self.later(tan, g7, arr)

        # 8 ---- cập nhật
        g8 = VGroup(mono("w₁ = w₀ − η·L'(w₀)", 22, INK),
                    mono("= 3 − 0,1·(−8) = 3,8", 24, LIME)).arrange(DOWN, buff=0.2).move_to([0, -0.95, 0])
        self.beat("update", "w₁ = 3 − 0,1·(−8) = 3,8",
                  "Quy tắc cập nhật: w mới bằng w cũ trừ tốc độ học nhân gradient. Với eta bằng 0 phẩy 1: 3 trừ 0 phẩy 1 nhân trừ 8, bằng 3 phẩy 8. Điểm vàng trượt xuống dọc đường cong mất mát.",
                  title="Một bước cập nhật")
        for k in range(2):
            self.adv(0.6, FadeIn(g8[k]))
        path = [ax.c2p(w, L(w)) for w in np.linspace(3, 3.8, 20)]
        self.pen(path, 1.6, GOLD, lit=True, lit_width=3, lit_opacity=0.7, pulse_end=True)
        self.adv(1.6, MoveAlongPath(dot, VMobject().set_points_smoothly(path)))
        self.later(g8)

        # 9 ---- kiểm tra + hội tụ
        ws = [3.0]
        for _ in range(4):
            ws.append(0.6 * ws[-1] + 2)
        tbl = VGroup(*[mono(f"w{k} = {ws[k]:.3f}   L = {L(ws[k]):.2f}".replace(".", ","), 21,
                            [GOLD, LIME, INK, INK, INK][k]) for k in range(5)]).arrange(DOWN, buff=0.12)
        tbl.move_to([0, -1.3, 0])
        self.beat("converge", "L: 8,00 → 2,88 sau một bước",
                  "Kiểm tra: dự đoán mới 3 phẩy 8 nhân 2 bằng 7 phẩy 6, mất mát rơi từ 8 xuống 2 phẩy 88 chỉ sau một bước. Lặp lại, w tiến dần về 5. Mô hình hàng tỷ tham số cũng chỉ lặp đúng phép tính này ở quy mô lớn hơn.",
                  title="Lặp lại tới w = 5")
        self.adv(0.5, FadeIn(tbl[0]), FadeIn(tbl[1]))
        for k in range(1, 4):
            path = [ax.c2p(w, L(w)) for w in np.linspace(ws[k], ws[k + 1], 12)]
            self.pen(path, 0.9, spectral_n(k, 4), lit=True, lit_width=3, lit_opacity=0.6, pulse_end=True,
                     pulse_r=0.45)
            self.adv(1.0, MoveAlongPath(dot, VMobject().set_points_smoothly(path)), FadeIn(tbl[k + 1]))
        tgt = DashedLine(ax.c2p(5, 0), ax.c2p(5, 10), color=LIME, stroke_width=2)
        self.adv(0.6, Create(tgt))
        self.later(ax, ticks, par, wl, ll, dot, tbl, tgt)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Từ w₁ = 3,8 làm thêm một bước", 24, INK),
                   txt("(x = 2, y = 10, η = 0,1)", 24, INK),
                   txt("w₂ bằng bao nhiêu? L(w₂) bằng bao nhiêu?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: bắt đầu từ w bằng 3 phẩy 8, vẫn dữ liệu x bằng 2, y bằng 10 và tốc độ học 0 phẩy 1. Tính gradient, cập nhật một bước nữa. w hai bằng bao nhiêu, và mất mát mới là bao nhiêu? Viết ở bình luận nhé.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
