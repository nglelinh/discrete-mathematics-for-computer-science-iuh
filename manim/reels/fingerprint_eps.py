"""Reel 9:16 - Tập xấp xỉ: vân tay 8 bit, epsilon = 1/256 và RAM cho 10 triệu khóa (04-06)."""
from glow_reel import *  # noqa: F401,F403

RNG = np.random.default_rng(2095)
STORED = int(RNG.integers(256))
QUERIES = RNG.integers(256, size=2560)
MATCH_IDX = [int(i) for i in np.nonzero(QUERIES == STORED)[0]]
N_MATCH = len(MATCH_IDX)
BX = [-2.8 + 0.8 * j for j in range(8)]


def b8(v):
    return format(int(v), "08b")


def vnd(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")


class FingerprintEps(GlowReel):
    REEL_TITLE = "Tập xấp xỉ"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel vân tay 8 bit và RAM của bộ lọc xấp xỉ (04-06)."

    def row(self, v, y, color, dim_zero=True):
        s = b8(v)
        return VGroup(*[cell(s[j], [BX[j], y, 0], w=0.7, h=0.7, color=color, size=26,
                             label_color=color if (s[j] == "1" or not dim_zero) else DIM) for j in range(8)])

    def bars(self):
        """Khung trục cho biểu đồ MB."""
        ax = Line([-3.3, -0.9, 0], [3.6, -0.9, 0], color=DIM, stroke_width=2)
        ticks = VGroup()
        for mb in (0, 5, 10, 15):
            x = -3.3 + mb * 0.44
            ticks.add(Line([x, -0.9, 0], [x, -1.05, 0], color=DIM, stroke_width=2),
                      txt(f"{mb} MB", 16, DIM).move_to([x, -1.3, 0]))
        return VGroup(ax, ticks)

    def bar(self, y, mb, color, label, val):
        x0 = -3.3
        x1 = x0 + mb * 0.44
        self.pen([[x0, y, 0], [x1, y, 0]], 1.6, color, width=6, lit_width=22, lit_opacity=0.55, pulse_end=True,
                 pulse_r=0.5)
        self.adv(1.6)
        lab = txt(label, 19, color).move_to([x0, y + 0.42, 0], aligned_edge=LEFT)
        v = txt(val, 22, INK).move_to([x1 + 0.12, y, 0], aligned_edge=LEFT)
        self.adv(0.5, FadeIn(lab), FadeIn(v))
        return VGroup(lab, v)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        box = RoundedRectangle(width=3.0, height=1.6, corner_radius=0.2, stroke_color=GOLD, stroke_width=2.6,
                               fill_color=CELL, fill_opacity=1).move_to([0, 2.2, 0])
        bl = txt("bộ lọc", 28, GOLD).move_to(box)
        src = txt("10.000.000 URL độc hại", 24, WARN).move_to([0, 4.4, 0])
        yes = txt("có thể có", 22, PEACH).move_to([-2.2, 0.2, 0])
        no = txt("chắc chắn không", 22, MINT).move_to([2.2, 0.2, 0])
        self.beat("hook", "10 triệu URL: cần bao nhiêu RAM?",
                  "Trình duyệt cần kiểm tra mỗi đường link có nằm trong danh sách 10 triệu URL độc hại hay không. Lưu nguyên danh sách thì quá nặng. Bộ lọc xấp xỉ chỉ trả lời: có thể có, hoặc chắc chắn không.",
                  FadeIn(box), FadeIn(bl), FadeIn(src))
        for k in range(6):
            self.pen([[-1.5 + 0.6 * k, 4.05, 0], [0, 3.0, 0]], 0.8, spectral_n(k, 6), lit=False, trail=0.5)
            self.adv(0.35)
        self.adv(0.6)
        self.adv(0.5, FadeIn(yes), FadeIn(no))
        self.pen([box.get_bottom(), yes.get_top()], 0.8, PEACH, lit_opacity=0.5)
        self.pen([box.get_bottom(), no.get_top()], 0.8, MINT, lit_opacity=0.5)
        self.adv(1.0)
        self.orbit_box(box, GOLD, pad=0.15, period=4.0)
        self.later(box, bl, src, yes, no)

        # 2 ---- vân tay 8 bit
        url = mono("evil.example/x", 26, WARN).move_to([0, 4.3, 0])
        hb = RoundedRectangle(width=2.2, height=0.9, corner_radius=0.15, stroke_color=SOFT, stroke_width=2,
                              fill_color=CELL, fill_opacity=1).move_to([0, 3.05, 0])
        hl = txt("hash", 24, SOFT).move_to(hb)
        fp = self.row(STORED, 1.6, CYAN)
        self.beat("fp", "Mỗi khóa → vân tay 8 bit",
                  "Thay vì lưu cả URL, ta băm nó và chỉ giữ một vân tay ngắn 8 bit. Tám bit có 256 giá trị. Mỗi khóa trong tập chỉ tốn đúng 8 bit này.",
                  FadeIn(url), FadeIn(hb), FadeIn(hl), title="Vân tay 8 bit")
        self.pen([url.get_bottom(), hb.get_top()], 0.8, WARN, lit=False)
        self.adv(0.8)
        self.pulse(hb.get_center(), SOFT, r=0.9)
        for j in range(8):
            self.pen([hb.get_bottom(), fp[j].get_top()], 0.5, spectral_n(j, 8), lit=False, trail=0.3)
            self.adv(0.22)
            self.add(fp[j])
        self.adv(0.6)
        n256 = txt("2⁸ = 256 giá trị", 30, GOLD).move_to([0, 0.3, 0])
        self.adv(0.5, FadeIn(n256))
        self.orbit_box(fp, CYAN, pad=0.18, period=5.0)
        self.later(url, hb, hl, n256)

        # 3 ---- so từng bit
        lab_s = txt("lưu", 20, CYAN).move_to([-3.8, 1.6, 0])
        lab_q = txt("hỏi", 20, PINK).move_to([-3.8, 0.45, 0])
        self.beat("compare", "Người lạ trùng vân tay: xác suất 1/256",
                  "Hỏi một URL lạ: băm ra vân tay rồi so từng bit với vân tay đã lưu. Gặp bit khác là loại ngay. Chỉ khi cả 8 bit đều trùng, bộ lọc mới báo có thể có. Xác suất đó là 1 phần 256.",
                  FadeIn(lab_s), FadeIn(lab_q), title="So vân tay")
        sb = b8(STORED)
        picks = [int(QUERIES[0]), int(QUERIES[1]), STORED]
        prev = None
        for qi, qv in enumerate(picks):
            qr = self.row(qv, 0.45, PINK)
            self.adv(0.4, FadeIn(qr) if prev is None else ReplacementTransform(prev, qr))
            prev = qr
            qb = b8(qv)
            stop = next((j for j in range(8) if qb[j] != sb[j]), 8)
            end = BX[min(stop, 7)]
            self.pen([[BX[0], 1.02, 0], [end, 1.02, 0]], 0.25 + 0.22 * min(stop + 1, 8), GOLD, lit=False, trail=0.5)
            self.adv(0.25 + 0.22 * min(stop + 1, 8))
            if stop < 8:
                self.pulse([BX[stop], 1.02, 0], WARN, r=0.55)
                v = txt(f"khác ở bit {stop + 1} → loại", 24, MINT).move_to([0, -0.5, 0])
            else:
                for j in range(8):
                    self.pulse([BX[j], 1.02, 0], WARN, r=0.4)
                v = txt("trùng cả 8 bit → \"có thể có\" (nhầm!)", 24, WARN).move_to([0, -0.5, 0])
            self.adv(0.5, FadeIn(v))
            self.adv(1.0)
            if qi < 2:
                self.adv(0.3, FadeOut(v))
        eps = txt("ε = 1/256 ≈ 0,39%", 30, GOLD).move_to([0, -1.35, 0])
        self.adv(0.5, FadeIn(eps))
        self.later(prev, v, eps, lab_q)

        # 4 ---- mô phỏng 2560 truy vấn
        cnt = txt("", 28, INK)
        self.beat("sim", f"Mô phỏng 2.560 URL lạ → {N_MATCH} lần nhầm",
                  f"Mô phỏng thật: 2.560 URL lạ ngẫu nhiên, so với vân tay đã lưu. Kỳ vọng nhầm 2.560 chia 256 bằng 10 lần. Lần chạy này nhầm đúng {N_MATCH} lần. Tỉ lệ dương tính giả bám sát 1 phần 256.",
                  FadeOut(lab_s), title="Mô phỏng")
        D = 10.0
        t0 = self.now()

        def cnt_upd(m):
            f = min(max((self.t.get_value() - t0) / D, 0), 1)
            n = int(f * 2560)
            k = sum(1 for i in MATCH_IDX if i < n)
            m.become(VGroup(txt(f"đã hỏi: {n:,}".replace(",", "."), 28, INK),
                            txt(f"khớp nhầm: {k}", 28, WARN if k else SOFT)).arrange(DOWN, buff=0.25)
                     .move_to([0, -0.4, 0]))
        cnt.add_updater(cnt_upd)
        self.add(cnt)
        for i in MATCH_IDX:
            self.pulse(fp.get_center(), WARN, r=1.6, at=D * i / 2560)
        for k in range(28):
            x = -3.0 + 6.0 * ((k * 0.37) % 1.0)
            self.pen([[x, -1.6, 0], [x * 0.3, 1.2, 0]], 0.6, spectral_n(k % 7, 7), lit=False, trail=0.35,
                     delay=D * k / 28, radius=0.03, halo=0.12)
        self.adv(D)
        self.freeze(cnt)
        exp = txt("kỳ vọng: 2.560 / 256 = 10", 24, GOLD).move_to([0, -1.7, 0])
        self.adv(0.5, FadeIn(exp))
        self.later(cnt, exp, fp)

        # 5 ---- cận dưới
        axes = self.bars()
        f5 = VGroup(txt("log₂(1/ε) = log₂ 256 = 8 bit/khóa", 26, GOLD),
                    txt("10⁷ khóa × 8 bit = 8·10⁷ bit = 10 MB", 24, INK)).arrange(DOWN, buff=0.25).move_to([0, 4.3, 0])
        self.beat("floor", "Sàn lý thuyết: 8 bit/khóa = 10 MB",
                  "Cận dưới lý thuyết thông tin: muốn sai số 1 phần 256 thì mỗi khóa cần ít nhất log hai của 256, bằng 8 bit. Mười triệu khóa nhân 8 bit là 80 triệu bit, đúng 10 megabyte. Không thuật toán nào xuống dưới được.",
                  FadeIn(axes), FadeIn(f5), title="Cận dưới")
        self.adv(0.6)
        b1 = self.bar(2.6, 10.0, MINT, "sàn lý thuyết", "10,00 MB")
        floor_line = DashedLine([-3.3 + 10 * 0.44, 3.0, 0], [-3.3 + 10 * 0.44, -0.9, 0], color=MINT, stroke_width=2,
                                dash_length=0.12)
        self.adv(0.6, Create(floor_line))
        o5 = self.orbit_box(f5, GOLD, pad=0.2, period=6.0)

        # 6 ---- Bloom
        self.beat("bloom", "Bloom chuẩn: 11,54 bit → 14,43 MB",
                  "Bloom filter chuẩn tốn khoảng 1,44 lần sàn: 11,54 bit mỗi khóa, tức 14,43 megabyte cho 10 triệu khóa. Dư 44% so với giới hạn lý thuyết.",
                  title="Bloom filter")
        self.live.remove(o5)
        self.drop(o5, dur=0.3)
        b2 = self.bar(1.6, 14.43, PEACH, "Bloom (1,44 × 8)", "14,43 MB")
        gap = self.pen([[-3.3 + 10 * 0.44, 1.2, 0], [-3.3 + 14.43 * 0.44, 1.2, 0]], 1.2, WARN, width=3, lit_width=3)
        self.adv(1.2)
        g44 = txt("+44%", 24, WARN).move_to([-3.3 + 12.2 * 0.44, 0.9, 0])
        self.adv(0.5, FadeIn(g44))
        o6 = self.orbit_box(b2[1], PEACH, pad=0.15, period=3.5)

        # 7 ---- Binary Fuse
        self.beat("fuse", "Binary Fuse 2022: 11,30 và 10,80 MB",
                  "Binary Fuse filter năm 2022 lưu vân tay trực tiếp trong một mảng giải bằng đồ thị băm. Bản 3 hàm băm tốn 9,04 bit mỗi khóa, 11,30 megabyte. Bản 4 hàm băm chỉ 8,64 bit, 10,80 megabyte.",
                  title="Binary Fuse filter")
        self.live.remove(o6)
        self.drop(o6, dur=0.3)
        b3 = self.bar(0.6, 11.30, SKY, "Fuse 3-wise (1,13 × 8)", "11,30 MB")
        b4 = self.bar(-0.35, 10.80, LIME, "Fuse 4-wise (1,08 × 8)", "10,80 MB")
        self.adv(0.4)
        self.orbit_box(b4[1], LIME, pad=0.15, period=3.5)

        # 8 ---- tiết kiệm
        sav = VGroup(txt("Bloom → Fuse: tiết kiệm 3,1–3,6 MB", 26, GOLD),
                     txt("trên mỗi 10 triệu khóa, cùng ε = 1/256", 22, SOFT),
                     txt("dư so với sàn:  44%  →  13%  →  8%", 24, INK)).arrange(DOWN, buff=0.22).move_to([0, 4.2, 0])
        self.beat("save", "Cùng sai số, bớt 3,1–3,6 MB RAM",
                  "Cùng sai số 1 phần 256, chuyển từ Bloom sang Binary Fuse tiết kiệm từ 3,1 đến 3,6 megabyte cho mỗi 10 triệu khóa. Phần dư so với sàn giảm từ 44% xuống 13% rồi 8%. Nhân lên hàng nghìn máy chủ là hàng chục gigabyte.",
                  FadeOut(f5), title="Tiết kiệm RAM")
        for yy, col in ((1.6, PEACH), (0.6, SKY), (-0.35, LIME)):
            self.pulse([-3.3, yy, 0], col, r=0.6)
            self.adv(0.5)
        self.pen([[-3.3 + 14.43 * 0.44, 1.35, 0], [-3.3 + 14.43 * 0.44, -0.6, 0], [-3.3 + 10.8 * 0.44, -0.6, 0]],
                 1.6, GOLD, width=3, lit_width=2.4)
        self.adv(1.6)
        self.adv(0.5, FadeIn(sav))
        self.orbit_box(sav[0], GOLD, period=5.0)
        self.later(axes, b1, b2, b3, b4, floor_line, g44, sav)

        # 9 ---- sai một phía
        mem = VGroup(*[node(f"k{i + 1}", [-3.0 + 1.2 * i, 3.6, 0], CYAN, r=0.38, size=18) for i in range(6)])
        out = VGroup(*[node(f"x{i + 1}", [-3.0 + 1.2 * i, 0.3, 0], PINK, r=0.38, size=18) for i in range(6)])
        fil = Rectangle(width=8.0, height=0.7, stroke_color=GOLD, stroke_width=2.4, fill_color=CELL,
                        fill_opacity=1).move_to([0, 1.95, 0])
        fl = txt("bộ lọc: vân tay 8 bit", 20, GOLD).move_to(fil)
        self.beat("onesided", "Sai một phía: không bao giờ bỏ sót",
                  "Điểm then chốt: mọi khóa thật đều có vân tay đã lưu, nên luôn được báo có thể có, không bao giờ bị bỏ sót. Chỉ có người lạ đôi khi bị báo nhầm. Câu trả lời chắc chắn không luôn đúng 100%.",
                  FadeIn(mem), FadeIn(out), FadeIn(fil), FadeIn(fl), title="Sai một phía")
        for i in range(6):
            self.pen([mem[i].get_bottom(), [mem[i].get_center()[0], 1.6, 0]], 0.7, MINT, lit_opacity=0.5,
                     pulse_end=True, pulse_r=0.45)
            self.adv(0.35)
        self.adv(0.6)
        okt = txt("6/6 khóa thật: \"có thể có\"", 22, MINT).move_to([0, 4.45, 0])
        self.adv(0.5, FadeIn(okt))
        bad = 4
        for i in range(6):
            col = WARN if i == bad else SOFT
            self.pen([out[i].get_top(), [out[i].get_center()[0], 1.6 if i == bad else 0.95, 0]], 0.7, col,
                     lit_opacity=0.5, pulse_end=(i == bad))
            self.adv(0.35)
        self.adv(0.6)
        badt = txt("x5 bị báo nhầm (xác suất ε)", 22, WARN).move_to([0, -0.6, 0])
        self.adv(0.5, FadeIn(badt))
        self.later(mem, out, fil, fl, okt, badt)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Muốn ε = 1/1024 cho 10 triệu khóa:", 24, INK),
                   txt("sàn lý thuyết bao nhiêu MB?", 24, INK), txt("Bloom chuẩn tốn khoảng bao nhiêu?", 24, INK)
                   ).arrange(DOWN, buff=0.28).move_to([0, 2.4, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: nếu muốn sai số 1 phần 1024 cho 10 triệu khóa, sàn lý thuyết là bao nhiêu megabyte? Và Bloom chuẩn tốn khoảng bao nhiêu? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        hint = txt("Gợi ý: 1024 = 2¹⁰", 22, SOFT).move_to([0, 0.2, 0])
        self.adv(0.5, FadeIn(hint))
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
