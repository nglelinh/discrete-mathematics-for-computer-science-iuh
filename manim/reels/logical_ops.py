"""Reel 9:16 — Phép hội, phép tuyển và phép kéo theo (bài 01-02)."""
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


def tf_text(val, size=32):
    return Text("T" if val else "F", font=TITLE_FONT, font_size=size, color=tf_color(val))


class LogicalOps(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Vào được không?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 6.8)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # --- four login bits ---
        names = ["p", "q", "r", "s"]
        gloss = ["mật khẩu", "chưa khóa", "thiết bị lạ", "OTP"]
        xs = [-2.55, -0.85, 0.85, 2.55]
        y_bit = 2.35
        boxes, labs, glosses, vals_m = {}, {}, {}, {}
        state = {"p": True, "q": True, "r": True, "s": False}

        for k, g, x in zip(names, gloss, xs):
            box = RoundedRectangle(
                width=1.45, height=1.25, corner_radius=0.14,
                color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3,
            )
            box.move_to([x, y_bit, 0])
            lab = Text(k, font=TITLE_FONT, font_size=18, color=DIM)
            lab.next_to(box, UP, buff=0.10)
            gl = Text(g, font=BODY_FONT, font_size=16, color=DIM)
            gl.next_to(box, DOWN, buff=0.12)
            vm = tf_text(state[k], 34)
            vm.move_to(box.get_center())
            boxes[k], labs[k], glosses[k], vals_m[k] = box, lab, gl, vm

        formula = Text("p ∧ q ∧ (¬r ∨ s)", font=TITLE_FONT, font_size=30, color=INK)
        formula.move_to([0, 0.35, 0])

        out = Text("?", font=TITLE_FONT, font_size=34, color=GOLD)
        out.move_to([0, -1.50, 0])

        def set_out(text, color):
            nonlocal out
            new = Text(text, font=TITLE_FONT, font_size=32, color=color)
            if new.width > 8.0:
                new.scale_to_fit_width(8.0)
            new.move_to([0, -1.50, 0])
            anim = FadeTransform(out, new)
            out = new
            return anim

        def set_bit(k, val):
            old = vals_m[k]
            new = tf_text(val, 34)
            new.move_to(old)
            vals_m[k] = new
            state[k] = val
            stroke = GOLD if val else WARN
            return [FadeTransform(old, new), boxes[k].animate.set_stroke(stroke, width=4)]

        bits_in = [FadeIn(boxes[k]) for k in names] + [FadeIn(labs[k]) for k in names]
        bits_in += [FadeIn(glosses[k]) for k in names] + [FadeIn(vals_m[k]) for k in names]
        say("Mật khẩu đúng, tài khoản chưa khóa, nhưng thiết bị lạ và quên OTP. Vào được không?",
            bits_in + [FadeIn(formula), FadeIn(out)],
            hold=5.0, mark="hook")

        # AND p,q
        say("Phép hội, dấu và: p và q đều phải đúng. Ở đây cả hai đều T.",
            [boxes["p"].animate.set_stroke(GOLD, width=5),
             boxes["q"].animate.set_stroke(GOLD, width=5),
             set_out("p ∧ q  =  T", GOLD)],
            hold=4.6, mark="and")

        # NOT r and OR s
        nr = Text("¬r = F", font=TITLE_FONT, font_size=26, color=WARN)
        nr.move_to([-1.70, -0.45, 0])
        say("Thiết bị lạ, r đúng, nên không r là F. OTP cũng F.",
            [boxes["r"].animate.set_stroke(WARN, width=5),
             boxes["s"].animate.set_stroke(WARN, width=5),
             FadeIn(nr)],
            hold=4.6, mark="not")

        say("Phép tuyển, dấu hoặc: ¬r hoặc s. F hoặc F vẫn là F.",
            [set_out("¬r ∨ s  =  F", WARN)],
            hold=4.6, mark="or")

        say("Cả biểu thức: T và T và F. Một vế sai, phép hội thành F. Từ chối đăng nhập.",
            [set_out("TỪ CHỐI", WARN),
             formula.animate.set_color(WARN)],
            hold=5.0, mark="deny")

        # flip OTP
        say("Nhập OTP, s thành T. F hoặc T = T. Ba vế đều đúng — được vào.",
            set_bit("s", True) + [set_out("ĐƯỢC VÀO", GOLD),
                                  formula.animate.set_color(INK),
                                  FadeOut(nr)],
            hold=5.0, mark="allow")

        # implication
        t_imp = make_title("Kéo theo: sai khi nào?")
        login_mobs = []
        for k in names:
            login_mobs += [boxes[k], labs[k], glosses[k], vals_m[k]]
        login_mobs += [formula, out]
        say("Còn phép kéo theo, nếu p thì q. Chỉ sai trong đúng một trường hợp.",
            [ReplacementTransform(title, t_imp)] + [FadeOut(x) for x in login_mobs],
            hold=4.4, mark="impl")
        title = t_imp

        # 4-row table p | q | p→q
        headers = ["p", "q", "p → q"]
        hx = [-2.10, 0.00, 2.10]
        hy = 3.15
        head_m = []
        for h, x in zip(headers, hx):
            tm = Text(h, font=TITLE_FONT, font_size=26, color=DIM)
            tm.move_to([x, hy, 0])
            head_m.append(tm)
        rows = [(True, True, True), (True, False, False), (False, True, True), (False, False, True)]
        cells = []  # list of (p,q,imp) texts
        row_y = [2.20, 1.15, 0.10, -0.95]
        self.play(*[FadeIn(t) for t in head_m], run_time=0.4)
        # draw rows one by one
        first_row_anims = []
        for i, ((pv, qv, iv), y) in enumerate(zip(rows, row_y)):
            trip = []
            for val, x in zip((pv, qv, iv), hx):
                t = tf_text(val, 30)
                t.move_to([x, y, 0])
                trip.append(t)
            cells.append(trip)
            if i == 0:
                first_row_anims = [FadeIn(t) for t in trip]
            # rest filled after first say

        say("Hàng một: đúng kéo theo đúng, kết quả đúng. Như mưa thì đường ướt.",
            first_row_anims, hold=4.4, mark="row1")
        self.play(*[FadeIn(t) for t in cells[1]], run_time=0.4)
        # highlight the F in implication
        box_f = RoundedRectangle(
            width=1.50, height=0.85, corner_radius=0.10,
            color=WARN, fill_opacity=0, stroke_width=3,
        )
        box_f.move_to(cells[1][2])
        say("Hàng hai: đúng kéo theo sai — đây là hàng duy nhất ra F.",
            [Create(box_f)], hold=5.0, mark="row2")
        self.play(*[FadeIn(t) for t in cells[2] + cells[3]], run_time=0.5)
        say("Hai hàng dưới: giả thiết sai thì kéo theo vẫn đúng, dù kết luận đúng hay sai.",
            [], hold=5.0, mark="vacuous")

        say("Nhớ: phép kéo theo chỉ sai khi đúng kéo theo sai. Các hàng còn lại đều T.",
            [], hold=4.8, mark="recap")

        # puzzle: no rain, road wet
        box3 = RoundedRectangle(
            width=6.4, height=0.90, corner_radius=0.10,
            color=GOLD, fill_opacity=0, stroke_width=3,
        )
        box3.move_to([0, row_y[2], 0])
        say("Đố bạn: không mưa, nhưng đường vẫn ướt. Câu «nếu mưa thì đường ướt» đúng hay sai?",
            [FadeOut(box_f), FadeIn(box3)],
            hold=5.2, mark="puzzle")
        say("Viết T hoặc F ở bình luận, mình sẽ đọc hết.",
            [], hold=4.4, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_logical_ops.txt")
