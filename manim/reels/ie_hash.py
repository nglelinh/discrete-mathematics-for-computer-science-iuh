"""Reel 9:16 — Bao hàm–loại trừ cho 3 vị trí băm (11-06)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2


def bit_cell(x, y, top, mid, mid_color=GOLD, bot="", bot_color=SOFT):
    box = RoundedRectangle(
        width=1.70, height=2.10, corner_radius=0.12,
        color=GOLD if mid_color != WARN else WARN,
        fill_color=CELL, fill_opacity=1, stroke_width=2.4,
    )
    box.move_to([x, y, 0])
    t = Text(top, font=BODY_FONT, font_size=16, color=SOFT)
    t.move_to([x, y + 0.72, 0])
    m = Text(mid, font=BODY_FONT, font_size=36, color=mid_color)
    m.move_to([x, y + 0.05, 0])
    parts = [box, t, m]
    if bot:
        b = Text(bot, font=BODY_FONT, font_size=16, color=bot_color)
        b.move_to([x, y - 0.72, 0])
        parts.append(b)
    return VGroup(*parts)


class IeThreeHash(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Ba vị trí băm")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + PAD)
            self.wait(0.5)

        def retitle(text):
            nonlocal title
            nxt = make_title(text)
            self.play(ReplacementTransform(title, nxt), run_time=0.45)
            title = nxt

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        xs = (-2.40, 0.00, 2.40)
        cy = 1.05

        # ---- hook ----
        cells_q = VGroup(*[
            bit_cell(x, cy, f"vị trí {i}", "?", GOLD)
            for i, x in zip((1, 2, 3), xs)
        ])
        hook_cap = Text("k  =  3    độc lập,    Pr(bit 1)  =  0,2", font=BODY_FONT, font_size=20, color=SOFT)
        hook_cap.move_to([0, -1.55, 0])
        say(
            "Ba vị trí băm độc lập, mỗi chỗ mang bit 1 với xác suất 0,2. Muốn loại đúng một phần tử lạ, cần ít nhất một bit không. Xác suất đó tính thế nào?",
            [FadeIn(cells_q), FadeIn(hook_cap)],
            mark="hook",
        )

        # ---- setup: events A_i ----
        retitle("Ba biến cố")
        cells_a = VGroup(*[
            bit_cell(x, cy, f"A{i}", "0", GOLD, "Pr  =  0,80")
            for i, x in zip((1, 2, 3), xs)
        ])
        setup_cap = Text("A i : vị trí i đang là không", font=BODY_FONT, font_size=20, color=SOFT)
        setup_cap.move_to([0, -1.55, 0])
        say(
            "Gọi A i là biến cố vị trí i đang bằng không. Mỗi biến cố có xác suất 0,8, và ba vị trí độc lập với nhau.",
            [FadeOut(cells_q), FadeOut(hook_cap), FadeIn(cells_a), FadeIn(setup_cap)],
            mark="setup",
        )

        # ---- union bound overshoots ----
        retitle("Cận hợp lỏng")
        loose = VGroup(
            Text("3  ×  0,80  =  2,40", font=BODY_FONT, font_size=32, color=WARN),
            Text("lớn hơn 1 — đếm trùng các giao", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Nếu chỉ cộng 3 nhân 0,8, ra 2,40 — lớn hơn 1, vô lý. Cận hợp quá lỏng vì đếm trùng những phần giao nhau.",
            [FadeOut(cells_a), FadeOut(setup_cap), FadeIn(loose)],
            mark="loose",
        )

        # ---- IE term 1 ----
        retitle("Cộng đơn")
        t1 = Text("+   3  ×  0,80   =   2,40", font=BODY_FONT, font_size=28, color=GOLD)
        t1.move_to([0, 1.35, 0])
        note1 = Text("đếm đủ từng biến cố, nhưng trùng cặp", font=BODY_FONT, font_size=20, color=SOFT)
        note1.move_to([0, -0.15, 0])
        say(
            "Bao hàm–loại trừ bắt đầu bằng tổng từng biến cố: 3 nhân 0,8 bằng 2,40. Đếm đủ, nhưng còn đếm trùng các cặp.",
            [FadeOut(loose), FadeIn(t1), FadeIn(note1)],
            mark="singles",
        )

        # ---- IE term 2 ----
        retitle("Trừ từng cặp")
        t2 = Text("−   3  ×  0,64   =   1,92", font=BODY_FONT, font_size=28, color=WARN)
        t2.move_to([0, 0.55, 0])
        sub = Text("2,40  −  1,92  =  0,48", font=BODY_FONT, font_size=24, color=INK)
        sub.move_to([0, -0.35, 0])
        note2 = Text("mỗi cặp giao:  0,80 bình phương  =  0,64", font=BODY_FONT, font_size=18, color=SOFT)
        note2.move_to([0, -1.25, 0])
        say(
            "Mỗi cặp giao có xác suất 0,8 bình phương, bằng 0,64. Ba cặp, trừ 1,92. Còn 2,40 trừ 1,92 bằng 0,48.",
            [FadeOut(note1), FadeIn(t2), FadeIn(sub), FadeIn(note2)],
            mark="pairs",
        )

        # ---- IE term 3 ----
        retitle("Cộng lại bộ ba")
        t3 = Text("+        0,512   =   0,512", font=BODY_FONT, font_size=28, color=GOLD)
        t3.move_to([0, -0.25, 0])
        # shift previous sub out, show total
        total = Text("0,48  +  0,512  =  0,992", font=BODY_FONT, font_size=26, color=GOLD)
        total.move_to([0, -1.25, 0])
        note3 = Text("0,80 lập phương  =  0,512", font=BODY_FONT, font_size=18, color=SOFT)
        note3.move_to([0, -2.05, 0])
        # move t1,t2 stay; replace sub and note2
        say(
            "Bộ ba bị trừ quá, phải cộng lại: 0,8 lập phương bằng 0,512. 0,48 cộng 0,512 bằng 0,992.",
            [FadeOut(sub), FadeOut(note2), FadeIn(t3), FadeIn(total), FadeIn(note3)],
            mark="triple",
        )

        # ---- union result ----
        retitle("Xác suất loại đúng")
        cells_ok = VGroup(
            bit_cell(xs[0], cy, "vị trí 1", "1", WARN),
            bit_cell(xs[1], cy, "vị trí 2", "0", GOLD),
            bit_cell(xs[2], cy, "vị trí 3", "1", WARN),
        )
        pr = Text("Pr(có ít nhất một không)  =  0,992", font=BODY_FONT, font_size=22, color=GOLD)
        pr.move_to([0, -1.55, 0])
        say(
            "Xác suất có ít nhất một bit không, đúng 0,992. Gần như luôn loại đúng phần tử ngoại lai.",
            [FadeOut(t1), FadeOut(t2), FadeOut(t3), FadeOut(total), FadeOut(note3), FadeIn(cells_ok), FadeIn(pr)],
            mark="union",
        )

        # ---- false positive ----
        retitle("Dương tính giả")
        cells_fp = VGroup(*[
            bit_cell(x, cy, f"vị trí {i}", "1", WARN)
            for i, x in zip((1, 2, 3), xs)
        ])
        eps = VGroup(
            Text("ε  =  1  −  0,992  =  0,008", font=BODY_FONT, font_size=26, color=WARN),
            Text("cả ba vị trí đều là 1", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.20).move_to([0, -1.70, 0])
        say(
            "Phần tử chỉ lọt qua nhầm khi cả ba vị trí đều là 1. Epsilon bằng 1 trừ 0,992, tức 0,008.",
            [FadeOut(cells_ok), FadeOut(pr), FadeIn(cells_fp), FadeIn(eps)],
            mark="fp",
        )

        # ---- moral / counting bound ----
        retitle("Cận đếm")
        moral = VGroup(
            Text("log2(1/0,008)  =  log2(125)", font=BODY_FONT, font_size=24, color=INK),
            Text("≈  6,97 bit/khóa", font=BODY_FONT, font_size=32, color=GOLD),
            Text("mốc Fuse so sánh mức dư 8–13%", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Muốn đạt epsilon 0,008, cận đếm đòi hỏi ít nhất khoảng 6,97 bit mỗi khóa. Đó là mốc Binary Fuse dùng để so mức dư 8 đến 13%.",
            [FadeOut(cells_fp), FadeOut(eps), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Nếu chỉ còn 2 vị trí băm,", font=BODY_FONT, font_size=22, color=INK),
            Text("cùng Pr(A i)  =  0,80,", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Pr(hợp) bằng bao nhiêu?  ε bằng bao nhiêu?", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: nếu chỉ còn hai vị trí băm, cùng xác suất 0,8, bao hàm–loại trừ cho ra xác suất loại đúng bao nhiêu? Epsilon bằng bao nhiêu? Viết hai số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_ie_hash.txt")
