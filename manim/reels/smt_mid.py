"""Reel 9:16 — SMT bắt tràn i32 của mid=(low+high)/2 (02-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2


class SmtMid(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Điểm giữa")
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
        formula = VGroup(
            Text("mid  =  (low  +  high)  /  2", font=BODY_FONT, font_size=28, color=GOLD),
            Text("low, high  ≥  0.   mid có thể âm?", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.70, 0])
        say(
            "Công thức điểm giữa quen thuộc: mid bằng low cộng high, chia 2. Low và high đều không âm. Mid có thể ra số âm không?",
            [FadeIn(formula)],
            mark="hook",
        )

        # ---- i32 bound ----
        retitle("Giới hạn i32")
        bound = VGroup(
            Text("số nguyên có dấu 32 bit", font=BODY_FONT, font_size=20, color=SOFT),
            Text("max  =  2^31 − 1", font=BODY_FONT, font_size=28, color=GOLD),
            Text("=  2.147.483.647", font=BODY_FONT, font_size=26, color=INK),
            Text("cộng vượt trần thì quay vòng", font=BODY_FONT, font_size=20, color=WARN),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.55, 0])
        say(
            "Trên kiểu i32, số lớn nhất là 2 mũ 31 trừ 1, hơn 2 tỷ 147 triệu. Cộng vượt trần thì quay vòng theo bù 2, có thể ra số âm.",
            [FadeOut(formula), FadeIn(bound)],
            mark="bound",
        )

        # ---- negated query ----
        retitle("Truy vấn phủ định")
        query = VGroup(
            Text("tìm  low, high  sao cho", font=BODY_FONT, font_size=20, color=SOFT),
            Text("0  ≤  low  ≤  high", font=BODY_FONT, font_size=26, color=INK),
            Text("và  (low + high) / 2  <  0", font=BODY_FONT, font_size=26, color=WARN),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.60, 0])
        say(
            "Gửi Z3 một truy vấn phủ định: tìm low, high không âm, low không vượt high, nhưng mid tính trong i32 lại nhỏ hơn 0.",
            [FadeOut(bound), FadeIn(query)],
            mark="query",
        )

        # ---- SAT witness ----
        retitle("Z3 trả SAT")
        wit = VGroup(
            Text("SAT", font=BODY_FONT, font_size=36, color=WARN),
            Text("low   =   2^30   =   1.073.741.824", font=BODY_FONT, font_size=22, color=GOLD),
            Text("high  =   2^30   =   1.073.741.824", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.60, 0])
        say(
            "Z3 trả về SAT, kèm một phản ví dụ: low và high cùng bằng 2 mũ 30, tức 1 tỷ 073 triệu.",
            [FadeOut(query), FadeIn(wit)],
            mark="sat",
        )

        # ---- sum ----
        retitle("Cộng hai số")
        sm = VGroup(
            Text("2^30  +  2^30  =  2^31", font=BODY_FONT, font_size=30, color=GOLD),
            Text("2^31  =  2.147.483.648", font=BODY_FONT, font_size=22, color=INK),
            Text("lớn hơn max i32 đúng 1 đơn vị", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.60, 0])
        say(
            "Cộng hai số: 2 mũ 30 cộng 2 mũ 30 bằng 2 mũ 31, tức 2 tỷ 147 triệu 483 nghìn 648. Lớn hơn trần i32 đúng một đơn vị.",
            [FadeOut(wit), FadeIn(sm)],
            mark="sum",
        )

        # ---- wrap ----
        retitle("Quay vòng bù hai")
        wr = VGroup(
            Text("2^31   ≡   −2.147.483.648", font=BODY_FONT, font_size=26, color=WARN),
            Text("(trong i32, modulo 2^32)", font=BODY_FONT, font_size=18, color=SOFT),
            Text("mid  =  −1.073.741.824", font=BODY_FONT, font_size=28, color=WARN),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Trong i32, 2 mũ 31 quay vòng thành âm 2 tỷ 147 triệu. Chia 2, mid bằng âm 1 tỷ 073 triệu — vượt ra ngoài biên mảng.",
            [FadeOut(sm), FadeIn(wr)],
            mark="wrap",
        )

        # ---- danger ----
        retitle("Lỗi ẩn hai mươi năm")
        dang = VGroup(
            Text("low, high  đều dương,", font=BODY_FONT, font_size=22, color=INK),
            Text("mid lại âm.", font=BODY_FONT, font_size=32, color=WARN),
            Text("công thức cũ từng sống gần 20 năm", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Low và high đều dương, vậy mà mid âm. Công thức cũ từng sống gần hai mươi năm trong tìm kiếm nhị phân trước khi bị bắt.",
            [FadeOut(wr), FadeIn(dang)],
            mark="danger",
        )

        # ---- fix ----
        retitle("Công thức sửa")
        fix = VGroup(
            Text("mid  =  low  +  (high − low) / 2", font=BODY_FONT, font_size=26, color=GOLD),
            Text("không cộng hai số lớn với nhau", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.70, 0])
        say(
            "Bản sửa chuẩn: mid bằng low cộng hiệu high trừ low, chia 2. Không cộng hai số lớn với nhau, nên không vượt trần i32.",
            [FadeOut(dang), FadeIn(fix)],
            mark="fix",
        )

        # ---- UNSAT ----
        retitle("UNSAT")
        uns = VGroup(
            Text("UNSAT", font=BODY_FONT, font_size=40, color=GOLD),
            Text("cùng truy vấn phủ định, công thức mới", font=BODY_FONT, font_size=20, color=SOFT),
            Text("không một cặp hợp lệ nào làm mid âm", font=BODY_FONT, font_size=20, color=INK),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Hỏi lại đúng truy vấn phủ định trên công thức mới, Z3 trả về UNSAT. Đó là chứng minh: không một cặp hợp lệ nào còn làm mid âm.",
            [FadeOut(fix), FadeIn(uns)],
            mark="unsat",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Ngoài cặp low  =  high  =  2^30,", font=BODY_FONT, font_size=20, color=INK),
            Text("nêu một cặp (low, high) khác", font=BODY_FONT, font_size=20, color=SOFT),
            Text("cũng làm mid âm trong i32.", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.55, 0])
        say(
            "Đố bạn: ngoài cặp low bằng high bằng 2 mũ 30, nêu một cặp low, high khác cũng làm mid âm trong i32. Viết hai số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(uns), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_smt_mid.txt")
