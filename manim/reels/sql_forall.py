"""Reel 9:16 — ∀ môn bắt buộc như NOT EXISTS (bài 02-04)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.6

CX = [-1.15, 1.15]
CY = [2.55, 0.85]


def course_chip(name, pos, color=SOFT):
    b = RoundedRectangle(width=2.15, height=0.70, corner_radius=0.12,
                         color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    b.move_to(pos)
    t = Text(name, font=BODY_FONT, font_size=20, color=INK if color == SOFT else color)
    t.move_to(pos)
    return b, t


def cell_box(pos, w=2.05, h=1.35):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.12,
                         color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    b.move_to(pos)
    return b


def mark(ok, pos):
    if ok:
        t = Text("✓", font=BODY_FONT, font_size=42, color=GOLD)
    else:
        t = Text("—", font=BODY_FONT, font_size=36, color=DIM)
    t.move_to(pos)
    return t


class SqlForall(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Học đủ mọi môn?")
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

        req_lab = Text("Bắt buộc", font=BODY_FONT, font_size=16, color=DIM)
        req_lab.move_to([-3.45, 4.55, 0])
        r1b, r1t = course_chip("CS101", [-1.15, 4.55, 0])
        r2b, r2t = course_chip("CS102", [1.15, 4.55, 0])

        h101 = Text("CS101", font=BODY_FONT, font_size=18, color=DIM)
        h102 = Text("CS102", font=BODY_FONT, font_size=18, color=DIM)
        h101.move_to([CX[0], 3.55, 0])
        h102.move_to([CX[1], 3.55, 0])
        an = Text("An", font=BODY_FONT, font_size=22, color=INK)
        binh = Text("Bình", font=BODY_FONT, font_size=22, color=INK)
        an.move_to([-3.45, CY[0], 0])
        binh.move_to([-3.45, CY[1], 0])

        boxes = [[cell_box([CX[j], CY[i], 0]) for j in range(2)] for i in range(2)]
        # enrolled: An both, Binh only CS101
        enrolled = [[True, True], [True, False]]

        hook = [FadeIn(req_lab), FadeIn(r1b), FadeIn(r1t), FadeIn(r2b), FadeIn(r2t),
                FadeIn(h101), FadeIn(h102), FadeIn(an), FadeIn(binh)]
        hook += [FadeIn(boxes[i][j]) for i in range(2) for j in range(2)]
        say("Hai sinh viên, hai môn bắt buộc. Ai đã học đủ mọi môn?",
            hook, hold=4.8, mark="hook")

        # fill enrollments one by one
        marks = [[None, None], [None, None]]
        marks[0][0] = mark(True, [CX[0], CY[0], 0])
        say("An đăng ký CS101.",
            [FadeIn(marks[0][0])], hold=3.6, mark="an101")

        marks[0][1] = mark(True, [CX[1], CY[0], 0])
        say("An đăng ký CS102.",
            [FadeIn(marks[0][1])], hold=3.6, mark="an102")

        marks[1][0] = mark(True, [CX[0], CY[1], 0])
        marks[1][1] = mark(False, [CX[1], CY[1], 0])
        say("Bình chỉ đăng ký CS101. Ô CS102 còn trống.",
            [FadeIn(marks[1][0]), FadeIn(marks[1][1])], hold=4.4, mark="binh")

        t2 = make_title("Với mọi môn bắt buộc")
        form = Text("∀c ∈ Required,  Enrolled(s, c)", font=BODY_FONT, font_size=22, color=INK)
        if form.width > 8.1:
            form.scale_to_fit_width(8.1)
        form.move_to([0, -1.85, 0])
        say("Cần mọi môn bắt buộc đều có trong bảng đăng ký. Với mọi c thuộc Required, Enrolled của s và c.",
            [ReplacementTransform(title, t2), FadeIn(form)], hold=5.0, mark="forall")
        title = t2

        # walk An
        t3 = make_title("An")
        ring_a = RoundedRectangle(width=4.70, height=1.50, corner_radius=0.14,
                                  color=GOLD, fill_opacity=0, stroke_width=2.4)
        ring_a.move_to([(CX[0] + CX[1]) / 2, CY[0], 0])
        miss_a = Text("thiếu:  ∅", font=BODY_FONT, font_size=20, color=GOLD)
        miss_a.move_to([3.62, CY[0], 0])
        say("An: CS101 có, CS102 có. Tập môn thiếu là rỗng.",
            [ReplacementTransform(title, t3), FadeIn(ring_a), FadeIn(miss_a)],
            hold=4.8, mark="an")
        title = t3

        tag_a = Text("chọn An", font=BODY_FONT, font_size=22, color=GOLD)
        
        # miss_a already at CY[0]; shift miss up a tad? keep and put tag to the right of miss if overlap.
        # miss is at 3.45, CY[0]; tag would overlap. Move tag below miss or replace miss.
        tag_a.move_to([3.62, CY[0], 0])
        say("Không tồn tại môn bắt buộc mà An chưa học. Chọn An.",
            [FadeTransform(miss_a, tag_a)], hold=4.8, mark="pick")

        # walk Binh
        t4 = make_title("Bình")
        ring_b = RoundedRectangle(width=4.70, height=1.50, corner_radius=0.14,
                                  color=WARN, fill_opacity=0, stroke_width=2.4)
        ring_b.move_to([(CX[0] + CX[1]) / 2, CY[1], 0])
        miss_b = Text("thiếu:  CS102", font=BODY_FONT, font_size=20, color=WARN)
        if miss_b.width > 2.2:
            miss_b.scale_to_fit_width(2.2)
        miss_b.move_to([3.62, CY[1], 0])
        # highlight empty cell
        boxes[1][1].set_stroke(WARN, 2.4)
        say("Bình: CS101 có, nhưng CS102 trống. Tập môn thiếu khác rỗng.",
            [ReplacementTransform(title, t4), FadeOut(ring_a), FadeIn(ring_b),
             FadeIn(miss_b), boxes[1][1].animate.set_stroke(WARN, 2.4)],
            hold=5.0, mark="miss")
        title = t4

        tag_b = Text("loại Bình", font=BODY_FONT, font_size=22, color=WARN)
        tag_b.move_to([3.62, CY[1], 0])
        say("Tồn tại môn bắt buộc Bình chưa học. Loại Bình.",
            [FadeTransform(miss_b, tag_b)], hold=4.8, mark="drop")

        t5 = make_title("Không tồn tại môn thiếu")
        dm = Text("¬∃c (c bắt buộc  ∧  chưa học)", font=BODY_FONT, font_size=22, color=GOLD)
        if dm.width > 8.1:
            dm.scale_to_fit_width(8.1)
        dm.move_to(form)
        say("Với mọi môn đã học, viết lại: không tồn tại môn bắt buộc mà chưa học. Đó là NOT EXISTS trong SQL.",
            [ReplacementTransform(title, t5), FadeTransform(form, dm), FadeOut(ring_b)],
            hold=5.4, mark="demorgan")
        title = t5
        form = dm

        t6 = make_title("Đố bạn")
        q = Text("Thêm CS103 vào môn bắt buộc, An còn được chọn không?",
                 font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(form)
        r3b, r3t = course_chip("CS103?", [3.40, 4.55, 0], color=WARN)
        r3t.set_color(WARN)
        say("Đố bạn: nếu thêm CS103 vào danh sách bắt buộc, An còn được chọn không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t6), FadeTransform(form, q),
             FadeIn(r3b), FadeIn(r3t)],
            hold=5.6, mark="puzzle")
        title = t6

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_sql_forall.txt")
