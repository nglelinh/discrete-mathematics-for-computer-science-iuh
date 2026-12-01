"""Reel 9:16 — Tháp Hà Nội và hệ thức H_n = 2H_{n-1} + 1 (bài 10-01)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PEG_X = [-2.35, 0.00, 2.35]
BASE_Y = -1.15
DISK_H = 0.34
LIFT_Y = 2.00
# widths for disks 0=largest .. 2=smallest (3 disks)
WIDTHS = [2.15, 1.55, 0.95]
COLORS = [SOFT, GOLD, INK]


def disk_y(level):
    return BASE_Y + 0.08 + DISK_H / 2 + level * DISK_H


def make_disk(i):
    d = RoundedRectangle(
        width=WIDTHS[i], height=DISK_H, corner_radius=0.08,
        color=COLORS[i], fill_color=CELL, fill_opacity=1, stroke_width=3.5,
    )
    # small index on the disk
    lab = Text(str(3 - i), font=BODY_FONT, font_size=16, color=DIM)
    return VGroup(d, lab)


def make_peg(x):
    pole = Line([x, BASE_Y, 0], [x, 2.05, 0], color=DIM, stroke_width=4)
    base = Line([x - 1.20, BASE_Y, 0], [x + 1.20, BASE_Y, 0], color=DIM, stroke_width=5)
    return VGroup(pole, base)


class HanoiRecurrence(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Tháp Hà Nội: bao nhiêu bước?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 7.0)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        pegs_m = [make_peg(x) for x in PEG_X]
        names = [
            Text("A", font=TITLE_FONT, font_size=18, color=DIM).move_to([PEG_X[0], -1.85, 0]),
            Text("B", font=TITLE_FONT, font_size=18, color=DIM).move_to([PEG_X[1], -1.85, 0]),
            Text("C", font=TITLE_FONT, font_size=18, color=DIM).move_to([PEG_X[2], -1.85, 0]),
        ]
        # stacks: bottom to top, disk 0 largest
        disks = [make_disk(i) for i in range(3)]
        stacks = {0: [0, 1, 2], 1: [], 2: []}
        for i, d in enumerate(disks):
            d.move_to([PEG_X[0], disk_y(i), 0])

        CTR = [0, 3.25, 0]
        counter = Text("bước: 0", font=BODY_FONT, font_size=28, color=GOLD)
        counter.move_to(CTR)
        steps = 0

        def set_counter(n, color=GOLD):
            nonlocal counter, steps
            steps = n
            new = Text("bước: %d" % n, font=BODY_FONT, font_size=28, color=color)
            new.move_to(CTR)
            anim = FadeTransform(counter, new)
            counter = new
            return anim

        say("Ba đĩa, chuyển cả tháp từ A sang C. Không được đặt đĩa lớn lên đĩa nhỏ. Bao nhiêu bước?",
            [FadeIn(VGroup(*pegs_m)), *[FadeIn(n) for n in names],
             *[FadeIn(d) for d in disks], FadeIn(counter)],
            hold=5.0, mark="hook")

        # illegal hint: flash a warning, don't actually stack illegal
        say("Luật vàng: đĩa lớn hơn không được nằm trên đĩa nhỏ hơn.",
            [disks[0][0].animate.set_stroke(WARN, width=5)],
            hold=4.4, mark="rule")
        self.play(disks[0][0].animate.set_stroke(COLORS[0], width=3.5), run_time=0.3)

        def move(src, dst, rt=0.55, count=True):
            nonlocal steps
            di = stacks[src].pop()
            d = disks[di]
            self.play(d.animate.set_y(LIFT_Y), run_time=rt * 0.34)
            self.play(d.animate.set_x(PEG_X[dst]), run_time=rt * 0.36)
            self.play(d.animate.set_y(disk_y(len(stacks[dst]))), run_time=rt * 0.30)
            stacks[dst].append(di)
            if count:
                steps += 1
                self.play(set_counter(steps), run_time=0.18)

        say("Muốn chuyển 3 đĩa, trước hết chuyển tháp 2 sang cột phụ B.",
            [], hold=3.8, mark="plan2")
        # first 3 moves: 2-tower A → B (using C as helper)
        move(0, 2, 0.50)
        move(0, 1, 0.50)
        move(2, 1, 0.50)

        say("Xong tháp 2 ở B. Giờ đĩa lớn nhất đi một bước sang đích C.",
            [], hold=3.8, mark="big")
        move(0, 2, 0.60)

        say("Rồi chuyển tháp 2 từ B lên C, đặt lên đĩa lớn.",
            [], hold=3.6, mark="finish")
        move(1, 0, 0.50)
        move(1, 2, 0.50)
        move(0, 2, 0.50)

        say("Bảy bước. Đó là hai lần chuyển tháp 2, cộng một bước đĩa lớn: 3 + 3 + 1.",
            [set_counter(7, GOLD)],
            hold=5.0, mark="seven")

        # recurrence formula
        t2 = make_title("Hệ thức truy hồi")
        formula = Text("H(n)  =  2 H(n-1)  +  1", font=TITLE_FONT, font_size=32, color=GOLD)
        formula.move_to([0, -1.85, 0])
        # names occupy -1.85 at pegs; formula at center might overlap B label
        # move names down? They're already at -1.85. Put formula above bases? Crowded.
        # Fade out names and put formula at y=-1.85
        say("Viết thành hệ thức: số bước n đĩa bằng hai lần số bước n trừ 1, cộng 1.",
            [ReplacementTransform(title, t2),
             FadeOut(names[0]), FadeOut(names[1]), FadeOut(names[2]),
             FadeIn(formula)],
            hold=5.0, mark="rec")
        title = t2

        # show values H1..H4
        vals = Text("H(1)=1    H(2)=3    H(3)=7    H(4)=2·7+1=15", font=BODY_FONT, font_size=22, color=INK)
        vals.move_to(CTR)
        say("Một đĩa: 1 bước. Hai đĩa: 3. Ba đĩa vừa thấy: 7. Bốn đĩa: 2 nhân 7 cộng 1 bằng 15.",
            [FadeTransform(counter, vals)],
            hold=5.4, mark="values")
        counter = vals

        say("Dãy 1, 3, 7, 15: mỗi số kém đúng một đơn vị so với lũy thừa của 2.",
            [], hold=4.6, mark="pattern")
        closed = Text("H(n)  =  2^n  -  1", font=TITLE_FONT, font_size=34, color=GOLD)
        closed.move_to(formula)
        say("Công thức đóng: 2 mũ n, trừ 1. Kiểm tra: 2 mũ 3 trừ 1 bằng 7. Khớp.",
            [FadeTransform(formula, closed)],
            hold=5.0, mark="closed")
        formula = closed

        say("Đây chính là quan hệ truy hồi: giá trị sau viết bằng giá trị trước.",
            [], hold=4.6, mark="recap")

        say("Đố bạn: năm đĩa, H₅ bằng bao nhiêu bước? Dùng H₅ = 2 H₄ + 1.",
            [], hold=5.2, mark="puzzle")
        say("Viết số ở bình luận, mình sẽ đọc hết.",
            [], hold=4.4, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_hanoi.txt")
