"""Reel 9:16 — Ngân sách bit: Bloom vs Binary Fuse, 1 triệu khóa (09-13)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2
BASE = -1.70
# heights proportional to bits: 8 -> 2.22, 9.04 -> 2.51, 11.52 -> 3.20
SCALE = 3.20 / 11.52


def mem_bar(bits, x, color, lab, nlab, mb):
    h = max(bits * SCALE, 0.20)
    rect = RoundedRectangle(
        width=1.70, height=h, corner_radius=0.08,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
    )
    rect.move_to([x, BASE + h / 2, 0])
    name = Text(lab, font=BODY_FONT, font_size=16, color=SOFT)
    name.next_to(rect, DOWN, buff=0.12)
    num = Text(nlab, font=BODY_FONT, font_size=18, color=color)
    num.next_to(rect, UP, buff=0.12)
    mbt = Text(mb, font=BODY_FONT, font_size=16, color=SOFT)
    mbt.move_to([x, -2.25, 0])
    return VGroup(rect, name, num, mbt)


class FuseBloom(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Tám bit đã đủ?")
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

        # ---- hook ----
        nlab = Text("1.000.000 khóa", font=BODY_FONT, font_size=40, color=GOLD)
        nlab.move_to([0, 1.15, 0])
        elab = Text("ε  ≈  0,39%    (2^-8)", font=BODY_FONT, font_size=24, color=INK)
        elab.move_to([0, 0.25, 0])
        ask = Text("Mỗi khóa cần bao nhiêu bit?", font=BODY_FONT, font_size=22, color=SOFT)
        ask.move_to([0, -0.55, 0])
        say(
            "Một triệu khóa, chấp nhận dương tính giả khoảng 0,39%, tức 2 mũ trừ 8. Bộ lọc xấp xỉ cần bao nhiêu bit cho mỗi khóa?",
            [FadeIn(nlab), FadeIn(elab), FadeIn(ask)],
            mark="hook",
        )

        # ---- information bound ----
        retitle("Cận dưới lý thuyết")
        bound = VGroup(
            Text("log2(1/ε)  =  8 bit/khóa", font=BODY_FONT, font_size=26, color=GOLD),
            Text("1.000.000 × 8 bit  =  1,00 MB", font=BODY_FONT, font_size=22, color=INK),
            Text("không bộ lọc nào rẻ hơn thế", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Cận dưới lý thuyết thông tin: log hai của 1 trên epsilon bằng 8 bit mỗi khóa. Một triệu khóa, đúng 1 megabyte. Không bộ lọc nào rẻ hơn được.",
            [FadeOut(nlab), FadeOut(elab), FadeOut(ask), FadeIn(bound)],
            mark="bound",
        )

        # ---- eight bits ----
        retitle("Tám bit mỗi khóa")
        cells = VGroup()
        for i in range(8):
            x = -3.50 + i * 1.00
            box = RoundedRectangle(
                width=0.85, height=0.95, corner_radius=0.10,
                color=GOLD, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
            )
            box.move_to([x, 0.35, 0])
            bit = Text("1", font=BODY_FONT, font_size=20, color=GOLD)
            bit.move_to([x, 0.35, 0])
            cells.add(VGroup(box, bit))
        eight_cap = Text("2^8  =  256    mức dương tính giả", font=BODY_FONT, font_size=20, color=SOFT)
        eight_cap.move_to([0, -1.15, 0])
        say(
            "Tám bit mã hóa đúng 256 khả năng. Epsilon 2 mũ trừ 8 nghĩa là khoảng một lần báo nhầm trong 256. Đó là cái giá thông tin tối thiểu.",
            [FadeOut(bound), FadeIn(cells), FadeIn(eight_cap)],
            mark="eight",
        )

        # ---- bloom factor ----
        retitle("Hệ số Bloom")
        fac = VGroup(
            Text("Bloom cổ điển ≈  1,44 × cận dưới", font=BODY_FONT, font_size=24, color=WARN),
            Text("1,44 × 8  =  11,52 bit/khóa", font=BODY_FONT, font_size=26, color=GOLD),
            Text("1,44 MB,   dư 44%", font=BODY_FONT, font_size=22, color=WARN),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Bloom cổ điển tốn khoảng 1,44 lần cận dưới. 1,44 nhân 8 bằng 11,52 bit mỗi khóa, tức 1,44 megabyte. Dư 44% so với giới hạn lý thuyết.",
            [FadeOut(cells), FadeOut(eight_cap), FadeIn(fac)],
            mark="bloom",
        )

        # ---- three bars: lower, bloom ----
        retitle("Hai ngân sách")
        bar_lo = mem_bar(8.00, -2.40, GOLD, "cận dưới", "8 bit", "1,00 MB")
        bar_bl = mem_bar(11.52, 2.40, WARN, "Bloom", "11,52 bit", "1,44 MB")
        say(
            "Cùng một triệu khóa, cùng 0,39% dương tính giả: cận dưới một megabyte, Bloom một phẩy bốn bốn. Khoảng trống ở giữa là chỗ Binary Fuse nhắm tới.",
            [FadeOut(fac), FadeIn(bar_lo), FadeIn(bar_bl)],
            mark="bars",
        )

        # ---- fuse appears in the middle ----
        retitle("Binary Fuse, 2022")
        bar_fu = mem_bar(9.04, 0.00, GOLD, "Fuse", "9,04 bit", "1,13 MB")
        fuse_eq = Text("1,13 × 8  =  9,04 bit/khóa", font=BODY_FONT, font_size=20, color=GOLD)
        fuse_eq.move_to([0, 2.55, 0])
        say(
            "Binary Fuse filter, năm 2022: khoảng 1,13 lần cận dưới, 9,04 bit mỗi khóa, 1,13 megabyte. Sát trần lý thuyết hơn nhiều.",
            [FadeIn(bar_fu), FadeIn(fuse_eq)],
            mark="fuse",
        )

        # ---- 21% savings ----
        retitle("Tiết kiệm 21%")
        save = Text("ít hơn Bloom  21% RAM", font=BODY_FONT, font_size=32, color=GOLD)
        save.move_to([0, 2.55, 0])
        say(
            "So với Bloom, Fuse tiết kiệm khoảng 21% bộ nhớ, vẫn tra cứu nhanh. Cùng bài toán ngân sách va chạm, mô hình khác, trần bộ nhớ khác.",
            [FadeTransform(fuse_eq, save)],
            mark="save",
        )

        # ---- why: linear system on a hash graph, static ----
        retitle("Bộ lọc tĩnh")
        why = VGroup(
            Text("Bloom: thêm khóa tại chỗ.", font=BODY_FONT, font_size=22, color=INK),
            Text("Fuse: giải hệ trên đồ thị băm,", font=BODY_FONT, font_size=22, color=GOLD),
            Text("xây một lần, rồi chỉ đọc.", font=BODY_FONT, font_size=22, color=SOFT),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.45, 0])
        say(
            "Bloom thêm khóa tại chỗ. Fuse giải một hệ tuyến tính trên đồ thị băm, xây một lần rồi chỉ đọc. Đổi tính linh hoạt lấy sát cận dưới thông tin.",
            [FadeOut(bar_lo), FadeOut(bar_bl), FadeOut(bar_fu), FadeOut(save), FadeIn(why)],
            mark="static",
        )

        # ---- moral ----
        retitle("Chọn đúng mô hình")
        moral = VGroup(
            Text("Cận dưới:  8 bit/khóa.", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Bloom dư 44%.  Fuse chỉ dư khoảng 13%.", font=BODY_FONT, font_size=22, color=GOLD),
            Text("Mô hình rời rạc quyết định trần bộ nhớ.", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.45, 0])
        say(
            "Cùng epsilon, cận dưới là 8 bit. Bloom dư 44%, Fuse chỉ dư khoảng 13%. Chọn đúng mô hình toán rời rạc quyết định trần bộ nhớ.",
            [FadeTransform(why, moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Nếu ε  =  2^-10  (khoảng 0,1%),", font=BODY_FONT, font_size=22, color=INK),
            Text("cận dưới bao nhiêu bit mỗi khóa?", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Bloom tốn khoảng bao nhiêu bit?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: nếu epsilon bằng 2 mũ trừ 10, khoảng 0,1%, cận dưới là bao nhiêu bit mỗi khóa? Bloom tốn khoảng bao nhiêu bit? Viết hai số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_fuse_bloom.txt")
