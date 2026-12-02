"""Reel 9:16 - Phép tập hợp SQL trên đa tập và Bloom filter 10 bit băm mod 10 (04-05)."""
from glow_reel import *  # noqa: F401,F403

A_IDS = [1, 2, 2, 3]
B_IDS = [2, 3, 4]
RC = np.array([0, 1.75, 0])     # tâm vòng 10 bit
RR = 2.2


def ang(k):
    return PI / 2 - 2 * PI * k / 10


def ring_pt(k, r=RR):
    return RC + r * np.array([np.cos(ang(k)), np.sin(ang(k)), 0])


def arc_pts(steps, r=RR + 0.55):
    n = max(int(steps * 6), 2)
    return [RC + r * np.array([np.cos(PI / 2 - 2 * PI * (steps * i / n) / 10),
                               np.sin(PI / 2 - 2 * PI * (steps * i / n) / 10), 0]) for i in range(n + 1)]


def tok(v, pos, color, r=0.34, size=24):
    return node(str(v), pos, color, r=r, size=size)


class SqlBloom10(GlowReel):
    REEL_TITLE = "Hai bảng khách hàng"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel SQL đa tập và Bloom filter 10 bit (04-05)."

    def tables(self):
        ta = VGroup(*[tok(v, [-3.4 + 0.85 * i, 4.2, 0], CYAN) for i, v in enumerate(A_IDS)])
        tb = VGroup(*[tok(v, [1.4 + 0.85 * i, 4.2, 0], PINK) for i, v in enumerate(B_IDS)])
        la = txt("A: mua sách", 20, CYAN).move_to([-2.1, 4.85, 0])
        lb = txt("B: mua khóa học", 20, PINK).move_to([2.25, 4.85, 0])
        return ta, tb, VGroup(la, lb)

    def flow(self, srcs, dsts, colors, dur=0.9, gap=0.35):
        for s, d, c in zip(srcs, dsts, colors):
            self.pen([s, d], dur, c, lit=False, trail=0.45, pulse_end=True, pulse_r=0.45)
            self.adv(gap)
        self.adv(dur - gap + 0.1)

    def construct(self):
        self.setup_reel()
        ta, tb, labs = self.tables()

        # 1 ---- hook
        warn = txt("ID 2 xuất hiện hai lần trong A", 24, GOLD).move_to([0, 2.6, 0])
        self.beat("hook", "Bảng SQL là đa tập: có thể trùng",
                  "Bảng A là khách mua sách, có 4 dòng ID: 1, 2, 2, 3. Bảng B là khách mua khóa học: 2, 3, 4. Chú ý: bảng SQL là đa tập, ID 2 xuất hiện hai lần trong A.",
                  FadeIn(ta), FadeIn(tb), FadeIn(labs))
        self.adv(1.0)
        for i in (1, 2):
            self.pulse(ta[i].get_center(), GOLD, r=0.6)
            self.adv(0.6)
        self.adv(0.5, FadeIn(warn))
        self.pen([ta[1].get_bottom(), [-1.3, 3.1, 0], ta[2].get_bottom()], 1.4, GOLD, trail=0.5)
        self.adv(1.6)
        self.later(warn)

        # 2 ---- UNION ALL
        slots = [np.array([-3.15 + 1.05 * k, 1.6, 0]) for k in range(7)]
        srcs = list(ta) + list(tb)
        cols = [CYAN] * 4 + [PINK] * 3
        out = VGroup(*[tok(v, slots[k], cols[k]) for k, v in enumerate(A_IDS + B_IDS)])
        lbl = mono("A UNION ALL B", 28, GOLD).move_to([0, 2.75, 0])
        self.beat("all", "UNION ALL: giữ mọi bản sao, 7 dòng",
                  "UNION ALL nối hai bảng và giữ nguyên mọi bản sao. Bốn dòng của A cộng ba dòng của B: 7 dòng, trong đó 2 xuất hiện ba lần và 3 xuất hiện hai lần.",
                  FadeIn(lbl), title="Hợp đa tập")
        for k, s in enumerate(srcs):
            self.pen([s.get_bottom(), slots[k] + UP * 0.35], 0.8, cols[k], lit=False, trail=0.45, pulse_end=True,
                     pulse_r=0.4)
            self.adv(0.45)
            self.add(out[k])
        self.adv(0.6)
        c7 = txt("4 + 3 = 7 dòng", 30, GOLD).move_to([0, 0.5, 0])
        self.adv(0.5, FadeIn(c7))
        self.orbit_box(c7, GOLD, period=5.0)
        self.later(out, c7, lbl)

        # 3 ---- UNION
        uslots = [np.array([-1.6 + 1.05 * k, 1.6, 0]) for k in range(4)]
        lbl3 = mono("A UNION B", 28, LIME).move_to([0, 2.75, 0])
        self.beat("union", "UNION khử trùng: {1, 2, 3, 4}",
                  "UNION là phép hợp tập chuẩn: mọi bản sao gộp lại thành một. Ba token số 2 bay về cùng một ô, hai token số 3 cũng vậy. Còn đúng 4 dòng: 1, 2, 3, 4.",
                  FadeIn(lbl3), title="Hợp tập hợp")
        vals = A_IDS + B_IDS
        cells = {}
        for k, s in enumerate(srcs):
            v = vals[k]
            d = uslots[v - 1]
            self.pen([s.get_bottom(), d + UP * 0.35], 0.9, cols[k], lit=False, trail=0.45, pulse_end=True,
                     pulse_r=0.5)
            self.adv(0.55)
            if v not in cells:
                cells[v] = tok(v, d, LIME)
                self.add(cells[v])
        self.adv(0.6)
        c4 = txt("4 dòng", 30, LIME).move_to([0, 0.5, 0])
        self.adv(0.5, FadeIn(c4))
        self.orbit_box(c4, LIME, period=4.0)
        self.later(VGroup(*cells.values()), c4, lbl3)

        # 4 ---- INTERSECT, EXCEPT
        lbl4 = mono("INTERSECT", 26, SKY).move_to([-2.0, 2.75, 0])
        lbl5 = mono("EXCEPT", 26, PEACH).move_to([2.0, 2.75, 0])
        self.beat("inter", "INTERSECT {2, 3}   ·   EXCEPT {1}",
                  "INTERSECT giữ các ID có ở cả hai bảng: 2 và 3. EXCEPT lấy A trừ B: chỉ còn khách 1, người mua sách nhưng chưa mua khóa học. Cả hai đều khử trùng như tập hợp.",
                  FadeIn(lbl4), FadeIn(lbl5), title="Giao và hiệu")
        found = []
        for i, va in enumerate(A_IDS):
            if i == 2:
                continue
            hit = [j for j, vb in enumerate(B_IDS) if vb == va]
            if hit:
                j = hit[0]
                self.pen([ta[i].get_bottom(), [0.0, 3.1, 0], tb[j].get_bottom()], 1.2, SKY, trail=0.5, pulse_end=True,
                         pulse_r=0.5, lit_opacity=0.5)
                self.adv(1.3)
                found.append(va)
            else:
                self.pen([ta[i].get_bottom(), ta[i].get_bottom() + DOWN * 0.6], 0.6, PEACH, lit=False)
                self.adv(0.4)
                self.pulse(ta[i].get_center(), WARN, r=0.55)
                self.adv(0.6)
        ri = VGroup(tok(2, [-2.5, 1.6, 0], SKY), tok(3, [-1.5, 1.6, 0], SKY))
        re = VGroup(tok(1, [2.0, 1.6, 0], PEACH))
        self.adv(0.6, FadeIn(ri, scale=0.6), FadeIn(re, scale=0.6))
        self.later(ri, re, lbl4, lbl5)

        # 5 ---- INNER JOIN trên đa tập
        gx = [-1.0 + 1.3 * j for j in range(3)]
        gy = [2.9 - 0.85 * i for i in range(4)]
        grid = VGroup()
        hits = []
        for i, va in enumerate(A_IDS):
            for j, vb in enumerate(B_IDS):
                c = RoundedRectangle(width=1.15, height=0.7, corner_radius=0.08, stroke_color=DIM, stroke_width=1.5,
                                     fill_color=CELL, fill_opacity=1).move_to([gx[j], gy[i], 0])
                lab = mono(f"({va},{vb})", 18, DIM).move_to(c)
                grid.add(VGroup(c, lab))
                if va == vb:
                    hits.append((c, lab))
        rl = VGroup(*[mono(str(v), 22, CYAN).move_to([-2.2, gy[i], 0]) for i, v in enumerate(A_IDS)])
        cl = VGroup(*[mono(str(v), 22, PINK).move_to([gx[j], 3.65, 0]) for j, v in enumerate(B_IDS)])
        f = txt("CROSS JOIN: 4 × 3 = 12  →  ON A.ID = B.ID: 3 dòng", 22, GOLD).move_to([0, -0.85, 0])
        self.beat("join", "JOIN trên đa tập: (2,2) xuất hiện 2 lần",
                  "INNER JOIN xét đủ 12 cặp của tích Descartes 4 nhân 3, rồi giữ cặp có ID bằng nhau. Vì A có hai dòng ID 2, cặp 2, 2 xuất hiện hai lần, thêm cặp 3, 3: tổng cộng 3 dòng, không phải 2.",
                  FadeOut(ta), FadeOut(tb), FadeOut(labs), FadeIn(grid), FadeIn(rl), FadeIn(cl), title="INNER JOIN")
        order = [grid[i * 3 + j] for i in range(4) for j in (range(3) if i % 2 == 0 else reversed(range(3)))]
        self.pen([g.get_center() for g in order], 4.5, SOFT, trail=0.6, lit_opacity=0.35, lit_width=1.4)
        self.adv(4.6)
        for c, lab in hits:
            self.pulse(c.get_center(), LIME, r=0.65)
            self.adv(0.6, c.animate.set_fill(LIME, opacity=0.4).set_stroke(LIME, 2.4), lab.animate.set_color(INK))
        self.adv(0.5, FadeIn(f))
        self.orbit_box(f, GOLD, period=6.0)
        self.later(grid, rl, cl, f)

        # 6 ---- Bloom 10 bit: chèn 4
        bits = [0] * 10
        cells10 = VGroup(*[node("0", ring_pt(k), SOFT, r=0.36, size=22, label_color=DIM) for k in range(10)])
        idx10 = VGroup(*[txt(str(k), 18, GOLD).move_to(ring_pt(k, RR + 0.78)) for k in range(10)])
        hf = VGroup(mono("h1(x) = (2x + 1) mod 10", 22, CYAN), mono("h2(x) = (3x + 2) mod 10", 22, PINK))
        hf.arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.ring = (cells10, bits)

        def setbit(k, col):
            if bits[k]:
                self.pulse(ring_pt(k), col, r=0.6)
                return
            bits[k] = 1
            c = cells10[k]
            lab = txt("1", 22, INK).move_to(c[1])
            self.pulse(ring_pt(k), col, r=0.7)
            self.adv(0.4, c[0].animate.set_fill(col, opacity=0.55).set_stroke(col), Transform(c[1], lab))

        def hash_run(x, which, col, show):
            raw = 2 * x + 1 if which == 1 else 3 * x + 2
            k = raw % 10
            eq = mono(f"h{which}({x}) = {raw} → {k}", 24, col).move_to(show)
            self.adv(0.4, FadeIn(eq))
            dur = 0.11 * raw + 0.4
            self.pen(arc_pts(raw), dur, col, lit=True, lit_opacity=0.35, lit_width=1.6, trail=0.6)
            self.adv(dur)
            self.pen([ring_pt(k, RR + 0.55), ring_pt(k, RR + 0.1)], 0.3, col, lit=False, trail=0.2)
            self.adv(0.3)
            return k, eq

        mid = txt("chèn 4", 30, GOLD).move_to(RC)
        self.beat("ins4", "Bloom 10 bit: chèn 4 → bật bit 9 và 4",
                  "Phần hai: Bloom filter 10 bit với hai hàm băm modulo 10. Chèn x bằng 4: h1 bằng 9, h2 bằng 14, vòng qua số 0 nên còn 4. Bật bit 9 và bit 4. Vòng tròn chính là phép mod.",
                  FadeIn(cells10), FadeIn(idx10), FadeIn(hf), FadeIn(mid), title="Bloom filter 10 bit")
        k1, e1 = hash_run(4, 1, CYAN, [0, 5.05 - 0.05, 0] if False else RC + DOWN * 0.5)
        setbit(k1, CYAN)
        k2, e2 = hash_run(4, 2, PINK, RC + DOWN * 1.0)
        setbit(k2, PINK)
        self.later(mid, e1, e2)

        # 7 ---- chèn 7
        mid7 = txt("chèn 7", 30, GOLD).move_to(RC)
        self.beat("ins7", "Chèn 7 → bật bit 5 và 3",
                  "Chèn x bằng 7: h1 bằng 15, mod 10 là 5. h2 bằng 23, chạy hơn hai vòng, dừng ở 3. Bây giờ các bit 3, 4, 5 và 9 đang sáng, sáu bit còn lại vẫn bằng 0.",
                  FadeIn(mid7), title="Chèn thêm phần tử")
        k1, e1 = hash_run(7, 1, CYAN, RC + DOWN * 0.5)
        setbit(k1, CYAN)
        k2, e2 = hash_run(7, 2, PINK, RC + DOWN * 1.0)
        setbit(k2, PINK)
        st = mono("bit sáng: 3, 4, 5, 9", 22, SOFT).move_to(RC + UP * 0.75)
        self.adv(0.5, FadeIn(st))
        self.later(mid7, e1, e2, st)

        # 8 ---- truy vấn 6 và 2: chắc chắn không
        def query(x, show_y):
            res = []
            eqs = []
            for which, col in ((1, CYAN), (2, PINK)):
                k, eq = hash_run(x, which, col, RC + DOWN * show_y[which - 1])
                eqs.append(eq)
                res.append(bits[k])
                if bits[k]:
                    self.pulse(ring_pt(k), LIME, r=0.6)
                else:
                    self.pulse(ring_pt(k), WARN, r=0.7)
                self.adv(0.4)
            return res, eqs

        mq = txt("hỏi 6", 30, GOLD).move_to(RC)
        self.beat("neg", "Gặp một bit 0: chắc chắn không có",
                  "Hỏi 6: h1 ra 3, bit đang sáng, nhưng h2 ra 0, bit bằng 0. Chỉ cần một bit 0 là chắc chắn 6 chưa từng được chèn. Hỏi 2 cũng vậy: bit 5 sáng nhưng bit 8 tắt.",
                  FadeIn(mq), title="Âm tính chắc chắn")
        _, eqs = query(6, (0.5, 1.0))
        no6 = txt("6 ∉ S  (chắc chắn)", 22, MINT).move_to(RC + UP * 0.75)
        self.adv(0.5, FadeIn(no6))
        self.adv(0.6, FadeOut(VGroup(*eqs)), FadeOut(mq))
        mq2 = txt("hỏi 2", 30, GOLD).move_to(RC)
        self.adv(0.3, FadeIn(mq2))
        _, eqs2 = query(2, (0.5, 1.0))
        no2 = txt("2 ∉ S  (chắc chắn)", 22, MINT).move_to(RC + UP * 1.25)
        self.adv(0.5, FadeIn(no2))
        self.later(mq2, no6, no2, *eqs2)

        # 9 ---- truy vấn 9: dương tính giả
        mq9 = txt("hỏi 9", 30, GOLD).move_to(RC)
        self.beat("fp", "Hỏi 9: cả hai bit đều sáng → dương tính giả",
                  "Hỏi 9: h1 bằng 19, ra bit 9. h2 bằng 29, cũng ra bit 9. Bit 9 đã được số 4 bật từ trước, nên bộ lọc báo có thể có. Nhưng 9 chưa từng được chèn: đó là dương tính giả, cái giá của mảng bit hữu hạn.",
                  FadeIn(mq9), title="Dương tính giả")
        _, eq9 = query(9, (0.5, 1.0))
        fp = txt("báo \"có thể\", nhưng 9 ∉ S", 22, WARN).move_to(RC + UP * 0.75)
        self.pulse(ring_pt(9), WARN, r=1.0)
        self.adv(0.6, FadeIn(fp))
        self.orbit(ring_points(RC, RR + 0.55, RR + 0.55, n=60), 4.0, WARN)
        self.later(mq9, fp, *eq9)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Chèn thêm x = 1.", 24, INK),
                   txt("Hỏi lại 6: vẫn chắc chắn không?", 24, INK),
                   txt("Hỏi 8: kết quả là gì?", 24, INK)).arrange(DOWN, buff=0.3).move_to([0, 1.8, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: chèn thêm x bằng 1. Bit nào được bật? Sau đó hỏi lại 6, bộ lọc vẫn chắc chắn trả lời không chứ? Và hỏi 8 thì sao? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeOut(cells10), FadeOut(idx10), FadeOut(hf), FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.25), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=6.0)
        self.end()
