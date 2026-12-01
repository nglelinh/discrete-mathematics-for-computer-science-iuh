"""Reel 9:16 — Mệnh đề là gì? Phân loại 6 phát biểu (bài 01-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 7.0


def sentence_card(text, pos, color=INK):
    box = RoundedRectangle(
        width=7.6, height=1.25, corner_radius=0.14,
        color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3,
    )
    box.move_to(pos)
    lab = Text(text, font=BODY_FONT, font_size=24, color=color)
    if lab.width > 7.1:
        lab.scale_to_fit_width(7.1)
    lab.move_to(pos)
    return box, lab


def bin_box(label, pos, color):
    box = RoundedRectangle(
        width=3.55, height=2.18, corner_radius=0.14,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=3,
    )
    box.move_to(pos)
    lab = Text(label, font=TITLE_FONT, font_size=22, color=color)
    if lab.width > 3.2:
        lab.scale_to_fit_width(3.2)
    lab.move_to([pos[0], pos[1] + 0.82, 0])
    return box, lab


def stamp(text, color, pos):
    t = Text(text, font=TITLE_FONT, font_size=36, color=color)
    t.move_to(pos)
    return t


def chip(text, color, pos):
    box = RoundedRectangle(
        width=3.15, height=0.36, corner_radius=0.08,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=1.6,
    )
    box.move_to(pos)
    lab = Text(text, font=BODY_FONT, font_size=14, color=color)
    if lab.width > 2.95:
        lab.scale_to_fit_width(2.95)
    lab.move_to(pos)
    return box, lab


class WhatIsAProposition(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Cho vào đâu?")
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

        yes_pos, no_pos = [-2.10, -1.30, 0], [2.10, -1.30, 0]
        yb, yl = bin_box("MỆNH ĐỀ", yes_pos, GOLD)
        nb, nl = bin_box("KHÔNG", no_pos, WARN)
        card_pos = [0, 2.35, 0]
        stamp_pos = [0, 0.85, 0]

        # chips stack downward inside bins, under the label
        yes_chips, no_chips = [], []

        def next_chip_pos(kind):
            n = len(yes_chips) if kind == "yes" else len(no_chips)
            base = yes_pos if kind == "yes" else no_pos
            return [base[0], base[1] + 0.32 - n * 0.38, 0]

        # cards: keep the current sentence on screen during the verdict, then swap
        def put_chip(text, kind, color):
            chb, chl = chip(text, color, next_chip_pos(kind))
            (yes_chips if kind == "yes" else no_chips).append((chb, chl))
            return [FadeIn(chb), FadeIn(chl)]

        cb, cl = sentence_card("17 là số nguyên tố.", card_pos)
        say("Câu này: 17 là số nguyên tố. Cho vào cửa mệnh đề, hay cửa không?",
            [FadeIn(yb), FadeIn(yl), FadeIn(nb), FadeIn(nl), FadeIn(cb), FadeIn(cl)],
            hold=5.2, mark="hook")

        t2 = make_title("Mệnh đề là gì?")
        st = stamp("T", GOLD, stamp_pos)
        say("Câu trần thuật, chân trị xác định: đúng. Đây là mệnh đề — dù là câu đúng.",
            [ReplacementTransform(title, t2), FadeIn(st)] + put_chip("17 là số nguyên tố  ·  T", "yes", GOLD),
            hold=4.8, mark="p1")
        title = t2

        cb2, cl2 = sentence_card("2 + 2 = 5.", card_pos)
        say("Còn câu 2 cộng 2 bằng 5. Sai rồi — vậy có phải mệnh đề không?",
            [FadeOut(st), FadeOut(cb), FadeOut(cl), FadeIn(cb2), FadeIn(cl2)],
            hold=4.6, mark="p2q")

        st = stamp("F", WARN, stamp_pos)
        say("Vẫn là mệnh đề. Mệnh đề sai vẫn là mệnh đề. Đừng nhầm với câu đúng.",
            [FadeIn(st)] + put_chip("2 + 2 = 5  ·  F", "yes", WARN),
            hold=5.0, mark="p2")

        cb3, cl3 = sentence_card("Hãy đóng cửa lại!", card_pos)
        say("Hãy đóng cửa lại! Câu này có đúng hay sai không?",
            [FadeOut(st), FadeOut(cb2), FadeOut(cl2), FadeIn(cb3), FadeIn(cl3)],
            hold=4.4, mark="p3q")

        say("Câu mệnh lệnh, không có đúng hay sai. Không phải mệnh đề.",
            put_chip("Hãy đóng cửa lại!", "no", WARN),
            hold=4.6, mark="p3")

        cb4, cl4 = sentence_card("x + 3 = 7", card_pos)
        xa = Text("x = 4  →  T", font=BODY_FONT, font_size=22, color=GOLD)
        xb = Text("x = 0  →  F", font=BODY_FONT, font_size=22, color=WARN)
        xa.move_to([-1.85, 0.85, 0])
        xb.move_to([1.85, 0.85, 0])
        say("x cộng 3 bằng 7. Khi x bằng 4 thì đúng, khi x bằng 0 thì sai.",
            [FadeOut(cb3), FadeOut(cl3), FadeIn(cb4), FadeIn(cl4), FadeIn(xa), FadeIn(xb)],
            hold=5.2, mark="p4q")

        say("Chứa biến tự do, đúng sai tùy x. Đây là vị từ, chưa phải mệnh đề.",
            put_chip("x + 3 = 7  ·  vị từ", "no", WARN),
            hold=5.0, mark="p4")

        cb5, cl5 = sentence_card("Trên sao Hỏa từng có nước lỏng.", card_pos)
        st = stamp("?", GOLD, stamp_pos)
        say("Trên sao Hỏa từng có nước lỏng. Ta chưa chắc biết, nhưng có phải mệnh đề không?",
            [FadeOut(cb4), FadeOut(cl4), FadeOut(xa), FadeOut(xb),
             FadeIn(cb5), FadeIn(cl5), FadeIn(st)],
            hold=5.0, mark="p5q")

        say("Vẫn là mệnh đề. Chân trị tồn tại khách quan, dù ta đã biết hay chưa.",
            put_chip("Sao Hỏa từng có nước  ·  ?", "yes", GOLD),
            hold=5.0, mark="p5")

        cb6, cl6 = sentence_card("Câu này là sai.", card_pos)
        st_t = stamp("T", GOLD, stamp_pos)
        say("Câu này là sai. Nếu đúng thì hóa sai, nếu sai thì hóa đúng.",
            [FadeOut(st), FadeOut(cb5), FadeOut(cl5), FadeIn(cb6), FadeIn(cl6), FadeIn(st_t)],
            hold=4.4, mark="p6q")
        st_f = stamp("F", WARN, stamp_pos)
        self.play(FadeTransform(st_t, st_f), run_time=0.45)
        st_t2 = stamp("T", GOLD, stamp_pos)
        self.play(FadeTransform(st_f, st_t2), run_time=0.45)
        st_f2 = stamp("F", WARN, stamp_pos)
        self.play(FadeTransform(st_t2, st_f2), run_time=0.45)

        t3 = make_title("Hai tiêu chí")
        say("Nghịch lý kẻ nói dối: vừa đúng vừa sai. Vi phạm nguyên lý nhị trị — không phải mệnh đề.",
            [ReplacementTransform(title, t3), FadeOut(st_f2)] + put_chip("Câu này là sai.  ·  nghịch lý", "no", WARN),
            hold=5.4, mark="p6")
        title = t3

        t4 = make_title("Đố bạn")
        cb7, cl7 = sentence_card("Hôm nay là thứ Hai.", card_pos)
        qmark = Text("?", font=TITLE_FONT, font_size=40, color=GOLD)
        qmark.move_to(stamp_pos)
        say("Đố bạn: hôm nay là thứ Hai. Là mệnh đề không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t4), FadeOut(cb6), FadeOut(cl6),
             FadeIn(cb7), FadeIn(cl7), FadeIn(qmark)],
            hold=5.6, mark="puzzle")
        title = t4

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_propositions.txt")
