"""Reel 9:16 - Tập lũy thừa P({a, b, c}) và 8 chuỗi bit 3-bit (04-01)."""
from glow_reel import *  # noqa: F401,F403

EL = ["a", "b", "c"]
ECOL = [SKY, MINT, PEACH]


def subset_of(mask):
    """mask 3-bit (a là bit trái) -> chuỗi tập con."""
    items = [EL[k] for k in range(3) if (mask >> (2 - k)) & 1]
    return "∅" if not items else "{" + ", ".join(items) + "}"


def tpos(level, idx):
    return np.array([(idx + 0.5) * (8 / 2 ** level) - 4, 4.4 - 1.8 * level, 0])


class PowersetBits(GlowReel):
    REEL_TITLE = "Tập con của {a, b, c}"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Tập lũy thừa và chuỗi bit 3-bit (04-01)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: tập A và câu hỏi
        ya = 3.0
        els = VGroup(*[node(e, [x, ya, 0], ECOL[i], r=0.44, size=32)
                       for i, (e, x) in enumerate(zip(EL, [-1.6, 0.0, 1.6]))])
        self.beat("hook", "A có bao nhiêu tập con?",
                  "Tập A có ba phần tử a, b, c. Câu hỏi: A có bao nhiêu tập con, và làm sao liệt kê đủ mà không sót, không trùng cái nào?",
                  FadeIn(els))
        self.pen(ring_points([0, ya], 2.75, 1.05), 3.0, GOLD, trail=0.7)
        self.adv(3.0)
        alab = txt("A", 34, GOLD).move_to([3.2, ya + 0.95, 0])
        q = txt("?  tập con", 44, SOFT).move_to([0, 0.6, 0])
        self.adv(0.6, FadeIn(alab))
        self.adv(0.8, FadeIn(q, shift=UP * 0.2))
        for i in range(3):
            self.pulse(els[i].get_center(), ECOL[i], r=0.75)
            self.adv(1.1)
        self.orbit(ring_points([0, ya], 2.75, 1.05, n=48), 6.0, GOLD)

        # 2 ---- mỗi phần tử: chọn hoặc không
        sws = VGroup(*[cell("0", [x, 1.35, 0], w=0.8, h=0.8, color=ECOL[i], size=30)
                       for i, x in enumerate([-1.6, 0.0, 1.6])])
        self.beat("choice", "Mỗi phần tử: vào (1) hoặc không (0)",
                  "Mỗi phần tử chỉ có hai lựa chọn độc lập: được chọn vào tập con, ghi 1, hoặc không được chọn, ghi 0. Ba phần tử, ba công tắc.",
                  FadeOut(q), FadeIn(sws), title="Hai lựa chọn")
        for rep in range(2):
            for i in range(3):
                x = [-1.6, 0.0, 1.6][i]
                self.pen([[x, ya - 0.46, 0], [x, 1.78, 0]], 0.6, ECOL[i], pulse_end=True, pulse_r=0.55)
                self.adv(0.6)
                newv = "1" if rep == 0 else "0"
                lab = mono(newv, 30, ECOL[i] if newv == "1" else INK).move_to(sws[i][1])
                self.adv(0.4, Transform(sws[i][1], lab))
        prod = txt("2  ×  2  ×  2", 40, GOLD).move_to([0, -0.4, 0])
        self.adv(0.8, FadeIn(prod, shift=UP * 0.2))
        self.orbit_box(prod, GOLD)

        # 3 ---- cây quyết định
        self.later(els, alab, sws)
        tree = VGroup()
        dots = {}
        for L in range(4):
            for j in range(2 ** L):
                d = Dot(tpos(L, j), radius=0.09 if L < 3 else 0.12, color=SOFT)
                dots[(L, j)] = d
                tree.add(d)
        edges = VGroup()
        elabs = VGroup()
        for L in range(3):
            for j in range(2 ** L):
                for b in (0, 1):
                    a, c = tpos(L, j), tpos(L + 1, 2 * j + b)
                    edges.add(Line(a, c, color=DIM, stroke_width=1.6, stroke_opacity=0.7))
                    mid = a * 0.35 + c * 0.65
                    elabs.add(mono(str(b), 15, DIM).move_to(mid + np.array([0.16 if b else -0.16, 0.05, 0])))
        lvl = VGroup(*[txt(EL[L] + "?", 20, ECOL[L]).move_to([-4.15, 4.4 - 1.8 * L - 0.9, 0]) for L in range(3)])
        self.beat("tree", "2 × 2 × 2 = 8 nhánh",
                  "Vẽ thành cây quyết định: tầng một hỏi a, tầng hai hỏi b, tầng ba hỏi c. Đi trái là 0, đi phải là 1. Mỗi đường từ gốc xuống lá là một cách chọn.",
                  FadeOut(prod), FadeIn(tree), FadeIn(edges), FadeIn(elabs), FadeIn(lvl), title="Cây quyết định")
        self.adv(0.8)
        for i in range(8):
            pts = [tpos(0, 0), tpos(1, i >> 2), tpos(2, i >> 1), tpos(3, i)]
            self.pen(pts, 2.2, spectral_n(i, 8), trail=0.45, lit_width=2.2, lit_opacity=0.75,
                     pulse_end=True, pulse_r=0.45, delay=0.0)
            self.adv(1.15)
        self.adv(1.4)
        cnt = txt("8 lá", 34, GOLD).move_to([3.4, 4.4, 0])
        self.adv(0.6, FadeIn(cnt))
        self.orbit_box(cnt, GOLD, period=3.5)

        # 4 ---- lá = chuỗi bit
        leafbits = VGroup(*[mono(format(i, "03b"), 17, spectral_n(i, 8)).move_to(tpos(3, i) + DOWN * 0.5)
                            for i in range(8)])
        leafsets = VGroup(*[txt(subset_of(i), 13, INK).move_to(tpos(3, i) + DOWN * 0.98) for i in range(8)])
        for ls in leafsets:
            if ls.width > 0.95:
                ls.scale_to_fit_width(0.95)
        self.beat("leaves", "Mỗi lá = một chuỗi 3 bit",
                  "Ghi lại các bước rẽ, mỗi lá thành một chuỗi 3 bit, từ 000 đến 111. Đọc bit theo thứ tự a, b, c là biết ngay tập con tương ứng.",
                  FadeOut(cnt))
        self.sweep(dur=0.4)
        self.pen([[-4.0, -1.5, 0], [4.0, -1.5, 0]], 4.0, CYAN, lit=False, trail=0.8)
        for i in range(8):
            self.adv(0.5, FadeIn(leafbits[i], shift=DOWN * 0.1), FadeIn(leafsets[i]))
        gold_path = [tpos(0, 0), tpos(1, 1), tpos(2, 2), tpos(3, 5)]
        self.pen(gold_path, 2.4, GOLD, width=4.2, lit_width=4.0, pulse_end=True, pulse_r=0.7)
        self.adv(2.4)
        ex = VGroup(txt("phải, trái, phải", 20, SOFT), txt("101 = {a, c}", 28, GOLD)).arrange(DOWN, buff=0.12)
        ex.move_to([2.9, 4.45, 0])
        self.adv(0.6, FadeIn(ex))
        self.orbit_box(ex, GOLD, period=6.0)

        # 5 ---- bit 1 = chọn
        self.later(tree, edges, elabs, lvl, leafbits, leafsets, ex)
        reg_x = [-1.3, 0.0, 1.3]
        heads = VGroup(*[txt(EL[k], 28, ECOL[k]).move_to([reg_x[k], 4.35, 0]) for k in range(3)])
        reg = VGroup(*[cell("0", [reg_x[k], 3.4, 0], w=1.0, h=1.0, color=ECOL[k], size=38) for k in range(3)])
        br = txt("{                              }", 46, SOFT).move_to([0, 0.6, 0])
        self.beat("mask", "Bit 1 = phần tử được chọn",
                  "Đây là bitmask. Với mask 101, bit của a bằng 1 nên a vào tập, bit của b bằng 0 nên b ở ngoài, bit của c bằng 1 nên c vào. Kết quả là tập a, c.",
                  FadeIn(heads), FadeIn(reg), FadeIn(br), title="Bitmask")
        slots = [-1.6, 0.0, 1.6]

        def run_mask(mask, col):
            chips = VGroup()
            for k in range(3):
                bit = (mask >> (2 - k)) & 1
                lab = mono(str(bit), 38, ECOL[k] if bit else DIM).move_to(reg[k][1])
                self.adv(0.4, Transform(reg[k][1], lab))
                if bit:
                    self.pen([[reg_x[k], 2.85, 0], [reg_x[k], 1.6, 0], [slots[k], 0.6, 0]], 1.1, ECOL[k],
                             pulse_end=True, pulse_r=0.6)
                    self.adv(1.1)
                    ch = node(EL[k], [slots[k], 0.6, 0], ECOL[k], r=0.4, size=28)
                    chips.add(ch)
                    self.adv(0.35, FadeIn(ch, scale=0.6))
                else:
                    self.adv(0.6, Indicate(reg[k], color=DIM, scale_factor=1.05))
            res = txt(subset_of(mask), 34, col).move_to([0, -0.9, 0])
            self.adv(0.6, FadeIn(res))
            return chips, res

        c1, r1 = run_mask(0b101, GOLD)
        self.adv(1.2)
        self.sweep(c1, r1, dur=0.4)
        c2, r2 = run_mask(0b011, GOLD)
        self.orbit_box(r2, GOLD, period=4.0)

        # 6 ---- đếm nhị phân liệt kê đủ
        self.later(c2, r2, br, heads, reg)
        counter = mono("mask = 000", 34, GOLD).move_to([0, 4.4, 0])
        rows = VGroup()
        for i in range(8):
            x = -2.0 if i < 4 else 2.0
            y = 3.0 - 1.05 * (i % 4)
            b = mono(format(i, "03b"), 28, spectral_n(i, 8))
            st = txt(subset_of(i), 26, INK)
            rows.add(VGroup(b, st).arrange(RIGHT, buff=0.35).move_to([x, y, 0]))
        self.beat("count", "Đếm 0 → 7: đủ cả 8 tập, không trùng",
                  "Muốn liệt kê đủ mà không trùng, chỉ cần đếm mask từ 0 đến 7. Mỗi số đúng một tập con, mỗi tập con đúng một số. Đây là song ánh giữa tập lũy thừa và chuỗi bit.",
                  FadeIn(counter), title="Đếm nhị phân")
        for i in range(8):
            newc = mono(f"mask = {i:03b}", 34, GOLD).move_to(counter)
            self.adv(0.35, Transform(counter, newc))
            self.pen([[0, 4.0, 0], rows[i].get_top() + UP * 0.1], 0.8, spectral_n(i, 8), lit=False, trail=0.5)
            self.adv(0.8)
            self.adv(0.35, FadeIn(rows[i], scale=0.8))
            self.pulse(rows[i].get_center(), spectral_n(i, 8), r=0.9)
        self.adv(0.8)
        bij = txt("P(A)  ↔  {000, ..., 111}", 28, SOFT).move_to([0, -1.6, 0])
        self.adv(0.6, FadeIn(bij))
        self.orbit_box(bij, CYAN, period=6.0)

        # 7 ---- nhóm theo số bit 1
        self.later(counter, bij)
        pop = [bin(i).count("1") for i in range(8)]
        colx = [-3.15, -1.05, 1.05, 3.15]
        heights = [0, 0, 0, 0]
        targets = []
        for i in range(8):
            k = pop[i]
            targets.append(np.array([colx[k], -0.6 + 0.95 * heights[k], 0]))
            heights[k] += 1
        khead = VGroup(*[txt(f"k = {k}", 22, SOFT).move_to([colx[k], -1.45, 0]) for k in range(4)])
        self.beat("pop", "Số phần tử = số bit 1: 1, 3, 3, 1",
                  "Xếp các tập con theo số phần tử, cũng là số bit 1 trong mask. Ta được 1 tập rỗng, 3 tập một phần tử, 3 tập hai phần tử và 1 tập đầy đủ: hàng 1, 3, 3, 1 của tam giác Pascal.",
                  *[rows[i].animate.scale(0.72).move_to(targets[i]) for i in range(8)], FadeIn(khead),
                  title="Theo số bit 1")
        self.adv(1.0)
        sil = [[-4.2, -1.05, 0]]
        for k in range(4):
            top = -1.05 + 0.95 * [1, 3, 3, 1][k] + 0.05
            sil += [[colx[k] - 1.0, top, 0], [colx[k] + 1.0, top, 0]]
        sil += [[4.2, -1.05, 0]]
        self.pen(sil, 4.0, LIME, trail=0.7, lit_width=2.4, lit_opacity=0.8)
        self.adv(4.0)
        nums = VGroup(*[txt(str(v), 40, GOLD).move_to([colx[k], -1.05 + 0.95 * v + 0.55, 0])
                        for k, v in enumerate([1, 3, 3, 1])])
        for k in range(4):
            self.pulse(nums[k].get_center(), GOLD, r=0.6)
            self.adv(0.45, FadeIn(nums[k], scale=0.7))
        tot = txt("1 + 3 + 3 + 1  =  8  =  2³", 30, GOLD).move_to([0, -2.1, 0])
        self.adv(0.6, FadeIn(tot))
        self.orbit_box(tot, GOLD, period=6.0)

        # 8 ---- bẫy ∈ và ⊆
        self.later(rows, khead, nums, tot)
        ya2 = 3.4
        els2 = VGroup(*[node(e, [x, ya2, 0], ECOL[i], r=0.4, size=28)
                        for i, (e, x) in enumerate(zip(EL, [-1.3, 0.0, 1.3]))])
        ringA = VMobject().set_points_smoothly([np.array(p) for p in ring_points([0, ya2], 2.3, 0.9, n=24)])
        ringA.set_stroke(GOLD, 2.4)
        labA = txt("A", 30, GOLD).move_to([2.75, ya2 + 0.8, 0])
        chip = txt("{a}", 34, SKY).move_to([-2.4, 1.2, 0])
        pbox = RoundedRectangle(width=2.6, height=1.3, corner_radius=0.15, stroke_color=LIME, stroke_width=2.4,
                                fill_color=CELL, fill_opacity=1).move_to([2.3, 1.2, 0])
        plab = VGroup(txt("P(A)", 26, LIME), txt("8 tập con", 18, SOFT)).arrange(DOWN, buff=0.1).move_to(pbox)
        self.beat("trap", "{a} ⊆ A đúng, nhưng {a} ∈ A sai",
                  "Cái bẫy kinh điển: tập a là tập con của A, đúng. Nhưng tập a không phải phần tử của A, vì phần tử của A là chữ a, không phải tập chứa a. Còn tập a lại là phần tử của tập lũy thừa P của A.",
                  FadeIn(els2), FadeIn(ringA), FadeIn(labA), FadeIn(chip), FadeIn(pbox), FadeIn(plab),
                  title="Bẫy ∈ và ⊆")
        self.adv(0.6)
        self.pen(ring_points(els2[0].get_center(), 0.62, 0.62, n=40), 1.6, SKY, trail=0.5)
        self.adv(1.6)
        s1 = txt("{a}  ⊆  A     đúng", 28, MINT).move_to([0, -0.2, 0])
        self.adv(0.5, FadeIn(s1))
        self.adv(0.8)
        self.pen([chip.get_center(), [-1.6, 2.4, 0], [0, 2.75, 0]], 1.2, WARN, lit=False)
        self.adv(1.2)
        self.pulse([0, 2.75, 0], WARN, r=0.8)
        s2 = txt("{a}  ∈  A     sai", 28, WARN).move_to([0, -0.95, 0])
        self.adv(0.9, FadeIn(s2))
        self.adv(0.6)
        self.pen([chip.get_center(), [0, 0.6, 0], pbox.get_left() + RIGHT * 0.1], 1.4, LIME, pulse_end=True)
        self.adv(1.4)
        s3 = txt("{a}  ∈  P(A)     đúng", 28, LIME).move_to([0, -1.7, 0])
        self.adv(0.6, FadeIn(s3))
        self.orbit_box(s3, LIME, period=6.0)

        # 9 ---- thêm d: gấp đôi
        self.later(els2, ringA, labA, chip, pbox, plab, s1, s2, s3)
        left = VGroup(*[txt(subset_of(i), 20, INK).move_to([-2.2, 4.4 - 0.72 * i, 0]) for i in range(8)])

        def with_d(i):
            items = [EL[k] for k in range(3) if (i >> (2 - k)) & 1] + ["d"]
            return "{" + ", ".join(items) + "}"
        right = VGroup(*[txt(with_d(i), 20, PINK).move_to([2.0, 4.4 - 0.72 * i, 0]) for i in range(8)])
        hl = txt("không có d", 18, SOFT).move_to([-2.2, 5.0, 0])
        hr = txt("có d", 18, PINK).move_to([2.0, 5.0, 0])
        self.beat("double", "Thêm 1 phần tử: số tập con gấp đôi",
                  "Thêm phần tử thứ tư là d. Mỗi tập con cũ sinh ra đúng hai tập mới: không có d, hoặc có d. Số tập con gấp đôi, từ 8 lên 16. Tổng quát, n phần tử cho 2 mũ n tập con.",
                  FadeIn(left), FadeIn(hl), title="Thêm phần tử d")
        self.adv(0.4, FadeIn(hr))
        for i in range(8):
            a = left[i].get_right() + RIGHT * 0.15
            b = right[i].get_left() + LEFT * 0.15
            self.pen([a, b], 0.9, spectral_n(i, 8), lit=True, lit_opacity=0.5, lit_width=1.6, pulse_end=False)
            self.adv(0.45, FadeIn(right[i], shift=RIGHT * 0.2, rate_func=lambda x: smooth(min(1, max(0, (x - 0.5) * 2)))))
        self.adv(0.6)
        seq = txt("2,  4,  8,  16,  32,  ...  2^n", 30, GOLD).move_to([0, -1.6, 0])
        self.pulse(seq.get_center(), GOLD, r=1.0)
        self.adv(0.7, FadeIn(seq))
        self.orbit_box(seq, GOLD, period=6.0)

        # 10 ---- đố
        self.later(left, right, hl, hr, seq)
        q1 = VGroup(txt("Câu 1", 24, GOLD), txt("mask 110 ứng với tập con nào?", 26, INK)).arrange(DOWN, buff=0.2)
        q1.move_to([0, 3.4, 0])
        q2 = VGroup(txt("Câu 2", 24, GOLD), txt("A có 5 phần tử.", 26, INK),
                    txt("Bao nhiêu tập con chứa a?", 26, INK)).arrange(DOWN, buff=0.2)
        q2.move_to([0, 0.7, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn hai câu. Một: mask 110 ứng với tập con nào của a, b, c? Hai: nếu A có 5 phần tử, có bao nhiêu tập con chứa a? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q1), title="Đố bạn")
        self.pen(rect_points(q1, 0.3), 2.5, CYAN, trail=0.6)
        self.adv(3.0)
        self.adv(0.6, FadeIn(q2))
        self.pen(rect_points(q2, 0.3), 2.8, PINK, trail=0.6)
        self.adv(3.2)
        hint = txt("Gợi ý: bit của a luôn bằng 1", 22, SOFT).move_to([0, -1.4, 0])
        self.adv(0.6, FadeIn(hint))
        self.orbit_box(hint, SOFT, period=6.0)
        self.end()
