"""Reel 9:16 — Phản chứng: √2 vô tỉ (bài 03-02)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 10.6


def frac(num, den, pos, ncolor=INK, dcolor=INK, scale=1.0):
    n = Text(str(num), font=BODY_FONT, font_size=int(40 * scale), color=ncolor)
    d = Text(str(den), font=BODY_FONT, font_size=int(40 * scale), color=dcolor)
    bar = Line([-0.55 * scale, 0, 0], [0.55 * scale, 0, 0], color=SOFT, stroke_width=3)
    n.move_to([0, 0.42 * scale, 0])
    d.move_to([0, -0.42 * scale, 0])
    g = VGroup(n, bar, d)
    g.move_to(pos)
    return n, bar, d, g


def proof_row(num, form, y, color=INK):
    n = Text(num, font=BODY_FONT, font_size=18, color=DIM)
    n.move_to([-3.55, y, 0])
    f = Text(form, font=BODY_FONT, font_size=22, color=color)
    if f.width > 7.2:
        f.scale_to_fit_width(7.2)
    f.move_to([-2.50 + f.width / 2, y, 0])
    return n, f


class SqrtTwoIrrational(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Căn hai hữu tỉ?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + PAD)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # hook: 7/5 nearly sqrt 2
        n7, b75, d5, g75 = frac("7", "5", [0, 3.55, 0])
        left = Text("7² = 49", font=BODY_FONT, font_size=24, color=INK)
        right = Text("2 · 5² = 50", font=BODY_FONT, font_size=24, color=INK)
        left.move_to([-2.15, 1.85, 0])
        right.move_to([2.15, 1.85, 0])
        gap = Text("lệch 1", font=BODY_FONT, font_size=22, color=WARN)
        gap.move_to([0, 0.85, 0])
        say("Bảy phần năm gần căn hai. Bình phương: bốn mươi chín, còn hai nhân hai mươi lăm là năm mươi. Lệch một.",
            [FadeIn(g75), FadeIn(left), FadeIn(right), FadeIn(gap)],
            hold=5.2, mark="hook")

        t2 = make_title("Giả sử có khớp")
        say("Có phân số nào khớp đúng không? Giả sử có: căn hai bằng a trên b, và phân số tối giản.",
            [ReplacementTransform(title, t2)],
            hold=5.0, mark="assume")
        title = t2

        # replace 7/5 with a/b + lock
        na, ba, da, gab = frac("a", "b", [0, 3.55, 0])
        lock = Text("tối giản,  gcd(a, b) = 1", font=BODY_FONT, font_size=20, color=GOLD)
        if lock.width > 8.1:
            lock.scale_to_fit_width(8.1)
        lock.move_to([0, 2.15, 0])
        say("a trên b không còn rút được. Ước chung lớn nhất bằng 1 — đặc biệt, không cùng chia hết cho 2.",
            [FadeOut(g75), FadeOut(left), FadeOut(right), FadeOut(gap),
             FadeIn(gab), FadeIn(lock)],
            hold=5.2, mark="lowest")

        y0, dy = 1.15, 0.50
        r1 = proof_row("1", "√2 = a / b,    gcd(a, b) = 1", y0)
        r2 = proof_row("2", "a² = 2b²", y0 - dy, GOLD)
        say("Bình phương hai vế: a bình phương bằng 2 nhân b bình phương. Vế phải chia hết cho 2, vậy a bình phương chẵn.",
            [FadeIn(r1[0]), FadeIn(r1[1]), FadeIn(r2[0]), FadeIn(r2[1])],
            hold=5.4, mark="sq")

        t3 = make_title("a phải chẵn")
        stamp_a = Text("a chẵn", font=BODY_FONT, font_size=20, color=GOLD)
        stamp_a.move_to([2.55, 3.75, 0])
        # recolor numerator
        na2 = Text("a", font=BODY_FONT, font_size=40, color=GOLD)
        na2.move_to(na)
        r3 = proof_row("3", "a = 2k", y0 - 2 * dy, GOLD)
        say("Nếu a lẻ thì a bình phương lẻ. Ở đây a bình phương chẵn, nên a phải chẵn: a bằng 2k.",
            [ReplacementTransform(title, t3), FadeTransform(na, na2), FadeIn(stamp_a),
             FadeIn(r3[0]), FadeIn(r3[1])],
            hold=5.2, mark="aeven")
        title = t3
        na = na2

        t4 = make_title("Thế ngược vào")
        r4 = proof_row("4", "(2k)² = 2b²  →  b² = 2k²", y0 - 3 * dy, GOLD)
        say("Thế a bằng 2k vào: bốn k bình phương bằng 2 nhân b bình phương, suy ra b bình phương bằng 2k bình phương.",
            [ReplacementTransform(title, t4), FadeIn(r4[0]), FadeIn(r4[1])],
            hold=5.2, mark="plug")
        title = t4

        t5 = make_title("b cũng chẵn")
        stamp_b = Text("b chẵn", font=BODY_FONT, font_size=20, color=GOLD)
        stamp_b.move_to([2.55, 3.35, 0])
        da2 = Text("b", font=BODY_FONT, font_size=40, color=GOLD)
        da2.move_to(da)
        r5 = proof_row("5", "b chẵn", y0 - 4 * dy, GOLD)
        say("b bình phương chẵn, nên b cũng chẵn. Cả a lẫn b đều chia hết cho 2.",
            [ReplacementTransform(title, t5), FadeTransform(da, da2), FadeIn(stamp_b),
             FadeIn(r5[0]), FadeIn(r5[1])],
            hold=5.2, mark="beven")
        title = t5
        da = da2

        t6 = make_title("Mâu thuẫn")
        bad = Text("gcd(a, b) ≥ 2    mâu thuẫn", font=BODY_FONT, font_size=24, color=WARN)
        if bad.width > 8.1:
            bad.scale_to_fit_width(8.1)
        bad.move_to([0, -1.90, 0])
        lock2 = Text("không còn tối giản!", font=BODY_FONT, font_size=20, color=WARN)
        if lock2.width > 8.1:
            lock2.scale_to_fit_width(8.1)
        lock2.move_to(lock)
        r6 = proof_row("6", "mâu thuẫn với gcd = 1", y0 - 5 * dy, WARN)
        say("Cùng chia hết cho 2 thì ước chung ít nhất là 2. Mâu thuẫn với giả thiết tối giản.",
            [ReplacementTransform(title, t6), FadeTransform(lock, lock2), FadeIn(bad),
             FadeIn(r6[0]), FadeIn(r6[1])],
            hold=5.4, mark="contra")
        title = t6
        lock = lock2

        t7 = make_title("Vậy √2 vô tỉ")
        th = Text("Giả sử sai.  √2 không viết được thành a / b.", font=BODY_FONT, font_size=22, color=GOLD)
        if th.width > 8.1:
            th.scale_to_fit_width(8.1)
        th.move_to(bad)
        say("Giả sử hữu tỉ là sai. Căn hai không viết được thành phân số nguyên. Đó là số vô tỉ.",
            [ReplacementTransform(title, t7), FadeTransform(bad, th)],
            hold=5.2, mark="qed")
        title = t7
        bad = th

        t8 = make_title("Đố bạn")
        q = Text("Lập luận này dùng cho √4 được không?", font=BODY_FONT, font_size=24, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(bad)
        say("Đố bạn: cùng lập luận này, áp cho căn bốn được không? Căn bốn bằng 2, là số hữu tỉ. Viết được hoặc không ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t8), FadeTransform(bad, q)],
            hold=5.6, mark="puzzle")
        title = t8

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_sqrt2.txt")
