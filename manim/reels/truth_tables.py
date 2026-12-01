"""Reel 9:16 — Luật phản đảo trên bảng chân trị (bài 01-03)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)


def tf_color(val):
    return GOLD if val else WARN


def tf_glyph(val, size=28):
    return Text("T" if val else "F", font=TITLE_FONT, font_size=size, color=tf_color(val))


# rows: p, q, ~p, ~q, p→q, ~q→~p, q→p (converse, shown later)
ROWS = [
    # p     q     ~p    ~q    p→q   ~q→~p  q→p
    (True,  True,  False, False, True,  True,  True),
    (True,  False, False, True,  False, False, True),
    (False, True,  True,  False, True,  True,  False),
    (False, False, True,  True,  True,  True,  True),
]


class Contrapositive(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Cùng nghĩa không?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 8.2)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # two sentences as tiles
        def sentence(text, pos, color=INK):
            box = RoundedRectangle(
                width=7.6, height=1.05, corner_radius=0.14,
                color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3,
            )
            lab = Text(text, font=BODY_FONT, font_size=22, color=color)
            if lab.width > 7.1:
                lab.scale_to_fit_width(7.1)
            g = VGroup(box, lab).move_to(pos)
            return g

        s1 = sentence("Nếu trời mưa thì đường ướt.", [0, 1.80, 0])
        s2 = sentence("Nếu đường không ướt thì trời không mưa.", [0, 0.35, 0])
        qmark = Text("?", font=TITLE_FONT, font_size=40, color=GOLD)
        qmark.move_to([0, -1.40, 0])

        say("Nếu trời mưa thì đường ướt. Câu này có cùng nghĩa với: nếu đường không ướt thì trời không mưa?",
            [FadeIn(s1), FadeIn(s2), FadeIn(qmark)],
            hold=5.2, mark="hook")

        t2 = make_title("Luật phản đảo")
        say("Không đoán. Lập bảng chân trị, so sánh từng dòng.",
            [ReplacementTransform(title, t2),
             FadeOut(s1), FadeOut(s2), FadeOut(qmark)],
            hold=4.2, mark="plan")
        title = t2

        # table: 6 main columns
        headers = ["p", "q", "¬p", "¬q", "p → q", "¬q → ¬p"]
        xs = [-3.35, -2.10, -0.85, 0.40, 1.80, 3.35]
        hy = 3.15
        row_y = [2.15, 1.15, 0.15, -0.85]
        heads = []
        for h, x in zip(headers, xs):
            tm = Text(h, font=TITLE_FONT, font_size=22, color=DIM)
            tm.move_to([x, hy, 0])
            heads.append(tm)
        self.play(*[FadeIn(h) for h in heads], run_time=0.45)

        # cells[row][col] — start with p,q only
        cells = [[None] * 6 for _ in range(4)]
        pq_anims = []
        for r, row in enumerate(ROWS):
            for c in (0, 1):
                t = tf_glyph(row[c], 28)
                t.move_to([xs[c], row_y[r], 0])
                cells[r][c] = t
                pq_anims.append(FadeIn(t))
        say("Hai biến, bốn dòng: mọi cặp T và F, không bỏ sót.",
            pq_anims, hold=4.6, mark="pq")

        # fill ~p and ~q
        neg_anims = []
        for r, row in enumerate(ROWS):
            for c in (2, 3):
                t = tf_glyph(row[c], 28)
                t.move_to([xs[c], row_y[r], 0])
                cells[r][c] = t
                neg_anims.append(FadeIn(t))
        say("Lật từng giá trị: cột không p và không q.",
            neg_anims, hold=4.6, mark="neg")

        # fill p→q, highlight the unique F
        impl_anims = []
        for r, row in enumerate(ROWS):
            t = tf_glyph(row[4], 28)
            t.move_to([xs[4], row_y[r], 0])
            cells[r][4] = t
            impl_anims.append(FadeIn(t))
        box_f = RoundedRectangle(
            width=1.15, height=0.80, corner_radius=0.10,
            color=WARN, fill_opacity=0, stroke_width=3,
        )
        box_f.move_to([xs[4], row_y[1], 0])
        say("Cột p kéo theo q: chỉ sai ở dòng hai, khi đúng kéo theo sai.",
            impl_anims + [Create(box_f)], hold=5.0, mark="impl")

        # fill contrappositive
        cp_anims = []
        for r, row in enumerate(ROWS):
            t = tf_glyph(row[5], 28)
            t.move_to([xs[5], row_y[r], 0])
            cells[r][5] = t
            cp_anims.append(FadeIn(t))
        box_f2 = RoundedRectangle(
            width=1.15, height=0.80, corner_radius=0.10,
            color=WARN, fill_opacity=0, stroke_width=3,
        )
        box_f2.move_to([xs[5], row_y[1], 0])
        say("Cột phản đảo: không q kéo theo không p. Dòng hai cũng ra F, các dòng khác đều T.",
            cp_anims + [Create(box_f2)], hold=5.2, mark="cp")

        # match banner
        result = Text("cùng cột, khớp cả bốn dòng", font=BODY_FONT, font_size=24, color=GOLD)
        result.move_to([0, -1.85, 0])
        say("Hai cột cuối trùng nhau từng dòng. Vậy hai câu cùng nghĩa: đó là luật phản đảo.",
            [FadeIn(result)], hold=5.2, mark="eq")

        t3 = make_title("Hằng đúng")
        new_res = Text("hằng đúng  (A ↔ B luôn T)", font=BODY_FONT, font_size=24, color=GOLD)
        new_res.move_to(result)
        say("Cột so sánh luôn T: đây là hằng đúng. Không cần thuộc lòng, chỉ cần đọc bảng.",
            [ReplacementTransform(title, t3), FadeTransform(result, new_res)],
            hold=5.0, mark="taut")
        title = t3
        result = new_res

        t4 = make_title("Còn câu đảo?")
        conv_head = Text("q → p", font=TITLE_FONT, font_size=22, color=WARN)
        conv_head.move_to(heads[5])
        conv_anims = [ReplacementTransform(title, t4),
                      FadeOut(box_f), FadeOut(box_f2), FadeOut(result),
                      FadeTransform(heads[5], conv_head)]
        title = t4
        for r, row in enumerate(ROWS):
            t = tf_glyph(row[6], 28)
            t.move_to(cells[r][5])
            conv_anims.append(FadeTransform(cells[r][5], t))
            cells[r][5] = t
        heads[5] = conv_head
        say("Còn câu đảo: nếu đường ướt thì trời mưa, tức q kéo theo p. Có khớp không?",
            conv_anims, hold=5.0, mark="conv")

        # highlight mismatched rows 2 and 3 (index 1 and 2)
        mism = []
        for r in (1, 2):
            b = RoundedRectangle(
                width=1.20, height=0.80, corner_radius=0.10,
                color=WARN, fill_opacity=0, stroke_width=3,
            )
            b.move_to([xs[4], row_y[r], 0])
            b2 = RoundedRectangle(
                width=1.20, height=0.80, corner_radius=0.10,
                color=WARN, fill_opacity=0, stroke_width=3,
            )
            b2.move_to([xs[5], row_y[r], 0])
            mism.extend([b, b2])
        noeq = Text("không tương đương", font=BODY_FONT, font_size=24, color=WARN)
        noeq.move_to([0, -1.85, 0])
        say("Dòng hai và dòng ba lệch. Câu đảo không tương đương với câu gốc.",
            [Create(b) for b in mism] + [FadeIn(noeq)], hold=5.2, mark="diff")

        say("Đố bạn: dòng nào là phản ví dụ gọn nhất? p đúng, q sai, hay p sai, q đúng?",
            [], hold=5.4, mark="puzzle")
        say("Viết câu trả lời ở bình luận, mình sẽ đọc hết.",
            [], hold=4.4, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_truth_tables.txt")
