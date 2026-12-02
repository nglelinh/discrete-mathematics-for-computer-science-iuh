"""Reel 9:16 - Biểu thức chính quy: ba toán tử, ∅ và ε, chứa 00 và không chứa 00 bằng khối (1 + 01)*(0 + ε) (18-07)."""
from glow_reel import *  # noqa: F401,F403


def tiles(blocks, y, w=0.62, gap=0.2, step=0.7):
    """blocks = [(chuỗi bit, màu)], trả về VGroup các khối, căn giữa quanh x = 0."""
    total = sum(len(b) * step for b, _ in blocks) + gap * (len(blocks) - 1)
    x = -total / 2
    out = VGroup()
    for b, c in blocks:
        cells = VGroup(*[cell(ch, [x + step * i + step / 2, y, 0], w=w, h=0.7, color=c, size=26) for i, ch in enumerate(b)])
        frame = SurroundingRectangle(cells, color=c, buff=0.08, corner_radius=0.1, stroke_width=2.2)
        out.add(VGroup(cells, frame))
        x += len(b) * step + gap
    return out


class RegexNo00(GlowReel):
    REEL_TITLE = "Biểu thức chính quy"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel biểu thức chính quy: chứa 00 và không chứa 00 (18-07)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook
        ex = VGroup(mono("011010   ✓ không có 00", 22, LIME), mono("1001     ✗ có 00", 22, WARN),
                    mono("10101    ✓ không có 00", 22, LIME)).arrange(DOWN, buff=0.3).move_to([0, 3.8, 0])
        q = VGroup(txt("Một công thức ngắn mô tả mọi chuỗi", 22, INK), txt("không chứa hai số 0 liền nhau?", 24, GOLD)
                   ).arrange(DOWN, buff=0.2).move_to([0, 1.2, 0])
        self.beat("hook", "Mô tả cả một ngôn ngữ bằng một công thức",
                  "Có vô số chuỗi nhị phân, nhưng ta muốn mô tả riêng những chuỗi không có hai số không đứng cạnh nhau bằng một công thức ngắn. Không một không một không thì được, một không không một thì không. Công cụ để làm việc đó là biểu thức chính quy.",
                  *[FadeIn(x, shift=UP * 0.2) for x in ex])
        for k, c in enumerate([LIME, WARN, LIME]):
            self.pulse(ex[k].get_left(), c, r=0.5, at=0.4 * k)
        self.adv(2.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(1.0)
        self.later(ex, q)

        # 2 ---- ba toán tử
        ops = [("r + s", "hợp: chọn một trong hai", "0 + 1  →  {0, 1}", CYAN), ("r s", "nối đuôi", "01  →  {01}", PEACH),
               ("r*", "lặp 0, 1, 2, … lần", "0*  →  {ε, 0, 00, 000, …}", LIME)]
        og = VGroup()
        for i, (a, b, c, col) in enumerate(ops):
            y = 4.4 - 1.5 * i
            og.add(VGroup(RoundedRectangle(width=1.9, height=0.8, corner_radius=0.15, color=col, stroke_width=2.2).move_to([-2.9, y, 0]),
                          mono(a, 24, col).move_to([-2.9, y, 0]),
                          txt(b, 19, INK).move_to([0.5, y + 0.22, 0]), mono(c, 18, SOFT).move_to([0.5, y - 0.24, 0])))
        self.beat("ops", "Ba toán tử: hợp, nối, lặp",
                  "Biểu thức chính quy chỉ dùng ba toán tử. Dấu cộng là hợp, chọn một trong hai. Viết hai biểu thức cạnh nhau là nối đuôi. Dấu sao là lặp không, một, hai lần hay nhiều hơn. Từ những ký tự đơn lẻ, ba phép này đủ để xây mọi ngôn ngữ chính quy.",
                  title="Ba toán tử")
        for k in range(3):
            self.adv(1.3, FadeIn(og[k]))
            self.pulse([-2.9, 4.4 - 1.5 * k, 0], ops[k][3], r=0.7)
            self.adv(1.0)
        self.adv(1.0)
        self.later(og)

        # 3 ---- rỗng vs epsilon
        eq = VGroup(mono("R · ∅ = ∅", 24, WARN), mono("R · ε = R", 24, LIME), mono("∅* = {ε}", 24, GOLD)
                    ).arrange(DOWN, buff=0.45).move_to([0, 3.6, 0])
        nt = VGroup(txt("∅: tập rỗng, không có chuỗi nào", 20, WARN), txt("ε: đúng một chuỗi, chuỗi rỗng", 20, LIME)
                    ).arrange(DOWN, buff=0.25).move_to([0, 0.9, 0])
        self.beat("empty", "Phân biệt ∅ và ε",
                  "Hai ký hiệu hay bị nhầm. Tập rỗng không chứa chuỗi nào, nên nối với nó cho ra tập rỗng. Epsilon là một chuỗi, chuỗi rỗng, nên nối với nó thì giữ nguyên. Và lặp tập rỗng không lần vẫn cho ra chuỗi rỗng, nên tập rỗng sao bằng tập chỉ có epsilon.",
                  title="∅ khác ε")
        for k in range(3):
            self.adv(1.3, FadeIn(eq[k], shift=UP * 0.2))
        self.adv(0.8, FadeIn(nt, lag_ratio=0.5))
        self.orbit_box(eq[2], GOLD, pad=0.25, period=5.0)
        self.adv(2.5)
        self.later(eq, nt)

        # 4 ---- chứa 00
        R1 = mono("(0+1)* 00 (0+1)*", 24, GOLD).move_to([0, 4.6, 0])
        t1 = tiles([("1", CYAN), ("00", PEACH), ("1", CYAN)], 3.3)
        lab1 = VGroup(mono("∈(0+1)*", 15, CYAN).next_to(t1[0], DOWN, buff=0.15), mono("00", 15, PEACH).next_to(t1[1], DOWN, buff=0.15),
                      mono("∈(0+1)*", 15, CYAN).next_to(t1[2], DOWN, buff=0.15))
        t2 = tiles([("1", SOFT), ("0", SOFT), ("1", SOFT), ("0", SOFT), ("1", SOFT)], 1.8, gap=0.1)
        res = VGroup(mono("1001   → khớp ✓", 22, LIME), mono("10101  → không có 00 ✗", 22, WARN)).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
        self.beat("has00", "Chứa 00: ký tự đại diện (0+1)* hai đầu",
                  "Ví dụ đầu tiên: chuỗi có chứa hai số không liền nhau. Ta viết: tùy ý, rồi không không, rồi tùy ý. Dấu không cộng một sao đóng vai ký tự đại diện. Chuỗi một không không một tách được thành một, không không, một. Còn một không một không một không có chỗ nào tách như vậy.",
                  FadeIn(R1), title="Chuỗi chứa 00")
        self.adv(1.0, FadeIn(t1[0]), FadeIn(lab1[0]))
        self.adv(1.0, FadeIn(t1[1]), FadeIn(lab1[1]))
        self.adv(1.0, FadeIn(t1[2]), FadeIn(lab1[2]))
        self.pen(rect_points(t1[1], 0.2), 1.8, PEACH, trail=0.6)
        self.adv(1.6, FadeIn(res[0]))
        self.adv(1.2, FadeIn(t2))
        self.adv(1.2, FadeIn(res[1]))
        self.later(R1, t1, lab1, t2, res)

        # 5 ---- ý tưởng khối
        idea = VGroup(txt("Mỗi số 0 phải được \"khóa\" bởi một số 1 ngay sau nó", 20, INK),
                      txt("→ chỉ có hai loại khối: 1  và  01", 22, GOLD),
                      txt("riêng số 0 ở tận cùng chuỗi không cần khóa: (0 + ε)", 20, LIME)).arrange(DOWN, buff=0.4).move_to([0, 4.0, 0])
        bl = VGroup(tiles([("1", CYAN)], 1.6).shift(LEFT * 1.6), tiles([("01", PEACH)], 1.6).shift(RIGHT * 1.6))
        self.beat("idea", "Không chứa 00: mỗi 0 được khóa bằng một 1",
                  "Bài ngược lại: không chứa hai số không liền nhau. Mẹo là mỗi số không phải có số một đi liền sau nó. Vì vậy chuỗi cắt được thành các khối chỉ có hai loại: khối một, và khối không một. Riêng số không ở cuối chuỗi thì không cần khóa, nên thêm một lựa chọn không hoặc rỗng.",
                  title="Gắn khóa sau số 0")
        for k in range(3):
            self.adv(1.3, FadeIn(idea[k], shift=UP * 0.2))
        self.adv(1.0, FadeIn(bl[0]))
        self.adv(1.2, FadeIn(bl[1]))
        self.pulse([1.6, 1.6, 0], PEACH, r=0.8)
        self.adv(1.5)
        self.later(idea, bl)

        # 6 ---- R2 trên 011010
        R2 = mono("(1 + 01)* (0 + ε)", 26, GOLD).move_to([0, 4.6, 0])
        t3 = tiles([("01", PEACH), ("1", CYAN), ("01", PEACH), ("0", LIME)], 3.2)
        lb3 = VGroup(*[mono(s, 15, c).next_to(t3[i], DOWN, buff=0.15) for i, (s, c) in enumerate(
            [("01", PEACH), ("1", CYAN), ("01", PEACH), ("0 ∈ (0+ε)", LIME)])])
        res6 = mono("011010  = (01)(1)(01) + (0)  → khớp ✓", 18, LIME).move_to([0, 1.7, 0])
        self.beat("tile", "R2 = (1 + 01)*(0 + ε) tách 011010 thành khối",
                  "Biểu thức cuối cùng là: một hoặc không một, lặp nhiều lần, rồi tùy chọn một số không. Thử với không một một không một không: cắt thành không một, một, không một, rồi số không cuối cùng. Khớp hoàn toàn, đúng là chuỗi không có hai số không liền nhau.",
                  FadeIn(R2), title="Biểu thức R2")
        for k in range(4):
            self.adv(1.2, FadeIn(t3[k]), FadeIn(lb3[k]))
            self.pulse(t3[k].get_center(), [PEACH, CYAN, PEACH, LIME][k], r=0.7)
        self.adv(1.0, FadeIn(res6))
        self.pen(rect_points(res6, 0.2), 2.5, LIME, trail=0.6)
        self.adv(2.0)
        self.later(R2, t3, lb3, res6)

        # 7 ---- thử 1001: thất bại
        t4 = tiles([("1", CYAN), ("0", PEACH), ("0", WARN), ("1", SOFT)], 3.6, gap=0.12)
        why = VGroup(txt("1 → khối \"1\" ✓", 20, CYAN), txt("0 cần 1 ngay sau, nhưng sau nó là 0", 20, WARN),
                     txt("0 có thể là số 0 cuối? không, còn ký tự phía sau", 19, SOFT),
                     txt("không tách được → không khớp ✗", 22, WARN)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 1.3, 0])
        self.beat("fail", "Thử 1001: không tách được thành khối",
                  "Thử chuỗi một không không một. Số một đầu tiên là một khối. Số không kế tiếp cần một ngay sau, nhưng sau nó lại là số không. Nó cũng không thể là số không ở cuối, vì phía sau còn ký tự. Không có cách tách, nên biểu thức không khớp, đúng như mong muốn.",
                  title="Thử chuỗi 1001")
        self.adv(0.8, FadeIn(t4, lag_ratio=0.2))
        self.adv(1.0, FadeIn(why[0]))
        self.pen(rect_points(t4[1], 0.18), 1.5, PEACH, trail=0.6)
        self.adv(1.2, FadeIn(why[1]))
        self.pen(rect_points(t4[2], 0.18), 1.5, WARN, trail=0.6)
        self.adv(1.5, FadeIn(why[2]))
        self.adv(1.2, FadeIn(why[3]))
        self.pulse(t4[2].get_center(), WARN, r=0.9)
        self.adv(1.5)
        self.later(t4, why)

        # 8 ---- thứ tự ưu tiên
        pr = VGroup(mono("( )  >  *  >  nối  >  +", 24, GOLD), mono("a b* + c", 24, INK),
                    mono("= (a (b*)) + c", 24, CYAN), txt("khác với  (ab)*  và  a(b + c)", 20, SOFT)).arrange(DOWN, buff=0.4).move_to([0, 3.4, 0])
        self.beat("prec", "Thứ tự ưu tiên: ngoặc, sao, nối, cộng",
                  "Thứ tự ưu tiên khi đọc biểu thức: ngoặc trước, rồi dấu sao, rồi nối đuôi, cuối cùng mới đến dấu cộng. Vì vậy a b sao cộng c nghĩa là: a nối với b sao, rồi hợp với c. Khác hẳn với a b cả khối rồi sao, hay a nối với b cộng c.",
                  title="Thứ tự ưu tiên")
        for k in range(4):
            self.adv(1.5, FadeIn(pr[k], shift=UP * 0.2))
        self.pen(rect_points(pr[2], 0.2), 2.5, CYAN, trail=0.6)
        self.adv(2.5)
        self.later(pr)

        # 9 ---- đẳng thức
        ids = VGroup(mono("(R*)* = R*", 24, CYAN), mono("ε + R R* = R*", 24, LIME), mono("(a* b*)* = (a + b)*", 24, PEACH),
                     mono("R⁺ = R R*  (lặp ít nhất 1 lần)", 20, GOLD)).arrange(DOWN, buff=0.45).move_to([0, 3.4, 0])
        self.beat("laws", "Đẳng thức đại số để rút gọn",
                  "Vài đẳng thức bỏ túi giúp rút gọn. Lặp của lặp vẫn là lặp. Epsilon cộng R nối R sao bằng R sao. Và a sao b sao, lặp lại, bằng a cộng b, lặp lại. Còn R mũ cộng nghĩa là lặp ít nhất một lần, bằng R nối R sao.",
                  title="Đẳng thức đại số")
        for k in range(4):
            self.adv(1.5, FadeIn(ids[k], shift=UP * 0.2))
            self.pulse(ids[k].get_left(), [CYAN, LIME, PEACH, GOLD][k], r=0.5)
        self.orbit_box(ids[2], PEACH, pad=0.25, period=5.0)
        self.adv(3.0)
        self.later(ids)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("ba toán tử: hợp, nối, lặp; nguyên tử: ∅, ε, ký tự", 20, CYAN),
                   txt("\"chứa\" → bọc (0+1)* hai đầu", 21, LIME),
                   txt("\"không chứa\" → khóa sau ký tự cấm", 21, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Viết biểu thức chính quy cho chuỗi nhị phân", 21, INK),
                    txt("không chứa hai số 1 liền nhau.", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: ba toán tử và ba loại nguyên tử xây được mọi biểu thức; muốn chứa thì bọc ký tự đại diện hai đầu; muốn không chứa thì khóa phía sau ký tự cấm. Đố bạn: viết biểu thức chính quy cho chuỗi nhị phân không chứa hai số một liền nhau.",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
