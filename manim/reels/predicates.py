"""Reel 9:16 — Logic vị từ: ∀x∃y khác ∃y∀x (bài 02-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 8.8
D = [1, 2, 3]
# grid positions
CX = [-1.35, 0.15, 1.65]
CY = [3.05, 1.70, 0.35]


def cell(val, pos, on=False):
    col = GOLD if on else DIM
    b = RoundedRectangle(
        width=1.25, height=1.10, corner_radius=0.12,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.4,
    )
    b.move_to(pos)
    t = Text(str(val), font=BODY_FONT, font_size=26, color=col)
    t.move_to(pos)
    return b, t


class PredicateQuantifiers(Scene):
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
            self.wait(hold + PAD)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        pred = Text("P(x, y):   x + y = 4,    D = {1, 2, 3}", font=BODY_FONT, font_size=22, color=INK)
        if pred.width > 8.1:
            pred.scale_to_fit_width(8.1)
        pred.move_to([0, 4.45, 0])

        xlab = Text("x \\ y", font=BODY_FONT, font_size=16, color=DIM)
        xlab.move_to([-2.85, 4.05, 0])
        yheads = []
        for j, y in enumerate(D):
            t = Text(str(y), font=BODY_FONT, font_size=20, color=DIM)
            t.move_to([CX[j], 4.05, 0])
            yheads.append(t)
        xheads = []
        for i, x in enumerate(D):
            t = Text(str(x), font=BODY_FONT, font_size=20, color=DIM)
            t.move_to([-2.85, CY[i], 0])
            xheads.append(t)

        boxes, digits, on = [], [], []
        for i, x in enumerate(D):
            brow, drow, orow = [], [], []
            for j, y in enumerate(D):
                hit = (x + y == 4)
                b, d = cell(x + y, [CX[j], CY[i], 0], on=False)
                brow.append(b); drow.append(d); orow.append(hit)
            boxes.append(brow); digits.append(drow); on.append(orow)

        hook = [FadeIn(pred), FadeIn(xlab)] + [FadeIn(t) for t in yheads + xheads]
        hook += [FadeIn(boxes[i][j]) for i in range(3) for j in range(3)]
        hook += [FadeIn(digits[i][j]) for i in range(3) for j in range(3)]
        say("Ba số 1, 2, 3. Ô nào cộng lại bằng 4? Mọi x đều có một y, hay có một y cho mọi x?",
            hook, hold=5.4, mark="hook")

        # light the three matches
        lights = []
        for i in range(3):
            for j in range(3):
                if on[i][j]:
                    lights += [
                        boxes[i][j].animate.set_stroke(GOLD, 2.4),
                        digits[i][j].animate.set_color(GOLD),
                    ]
        t2 = make_title("Với mọi x, tồn tại y")
        say("Ba ô vàng: 1 cộng 3, 2 cộng 2, 3 cộng 1. Đó là các cặp đúng.",
            [ReplacementTransform(title, t2)] + lights, hold=4.8, mark="pairs")
        title = t2

        # walk each row for forall-exists
        row_tags = []
        for i, x in enumerate(D):
            y = 4 - x
            tag = Text(f"x={x}  →  y={y}", font=BODY_FONT, font_size=20, color=GOLD)
            tag.move_to([3.35, CY[i], 0])
            if tag.width > 2.0:
                tag.scale_to_fit_width(2.0)
                tag.move_to([3.35, CY[i], 0])
            mark = "r1" if i == 0 else ("r2" if i == 1 else "r3")
            say(f"x bằng {x}: chọn y bằng {y}, tổng bằng 4. Hàng này có nhân chứng.",
                [FadeIn(tag)], hold=4.2, mark=mark)
            row_tags.append(tag)

        banner = Text("∀x ∃y (x + y = 4)   đúng", font=BODY_FONT, font_size=24, color=GOLD)
        if banner.width > 8.1:
            banner.scale_to_fit_width(8.1)
        banner.move_to([0, -1.70, 0])
        say("Mỗi x đều tìm được một y. Với mọi x, tồn tại y — công thức này đúng.",
            [FadeIn(banner)], hold=4.8, mark="fae")

        # swap to exists-forall
        t3 = make_title("Tồn tại y cho mọi x?")
        nb = Text("∃y ∀x (x + y = 4)   ?", font=BODY_FONT, font_size=24, color=INK)
        if nb.width > 8.1:
            nb.scale_to_fit_width(8.1)
        nb.move_to(banner)
        fade_tags = [FadeOut(t) for t in row_tags]
        say("Đổi thứ tự: có một y cố định, dùng cho mọi x được không?",
            [ReplacementTransform(title, t3), FadeTransform(banner, nb)] + fade_tags,
            hold=4.8, mark="swap")
        title = t3
        banner = nb

        # check each column
        col_tags = []
        for j, y in enumerate(D):
            # highlight this column, show it fails (only one cell gold)
            ring = RoundedRectangle(
                width=1.35, height=3.55, corner_radius=0.14,
                color=WARN, fill_opacity=0, stroke_width=2.4,
            )
            ring.move_to([CX[j], CY[1], 0])
            fails = [x for x in D if x + y != 4]
            tag = Text(f"y={y}  trượt x={fails[0]}", font=BODY_FONT, font_size=18, color=WARN)
            if tag.width > 2.15:
                tag.scale_to_fit_width(2.15)
            tag.move_to([3.35, CY[j], 0])
            mark = "c1" if j == 0 else ("c2" if j == 1 else "c3")
            extra = [FadeIn(ring), FadeIn(tag)]
            if col_tags:
                extra = [FadeOut(col_tags[-1][0]), FadeOut(col_tags[-1][1])] + extra
            say(f"y bằng {y}: không cứu được x bằng {fails[0]}, vì {fails[0]} cộng {y} khác 4.",
                extra, hold=4.4, mark=mark)
            col_tags.append((ring, tag))

        t4 = make_title("Không đổi thứ tự")
        bad = Text("∃y ∀x (x + y = 4)   sai", font=BODY_FONT, font_size=24, color=WARN)
        if bad.width > 8.1:
            bad.scale_to_fit_width(8.1)
        bad.move_to(banner)
        say("Không có cột nào toàn vàng. Tồn tại y cho mọi x — sai. Đổi thứ tự lượng từ là đổi nghĩa.",
            [ReplacementTransform(title, t4), FadeTransform(banner, bad),
             FadeOut(col_tags[-1][0]), FadeOut(col_tags[-1][1])],
            hold=5.4, mark="diff")
        title = t4
        banner = bad

        t5 = make_title("Đố bạn")
        q = Text("∃x ∀y (x + y = 4)   đúng hay sai?", font=BODY_FONT, font_size=24, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(banner)
        say("Đố bạn: tồn tại x cho mọi y, x cộng y bằng 4, trên miền này đúng hay sai? Viết đúng hoặc sai ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t5), FadeTransform(banner, q)],
            hold=5.6, mark="puzzle")
        title = t5

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_predicates.txt")
