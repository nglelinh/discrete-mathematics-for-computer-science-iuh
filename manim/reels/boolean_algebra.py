"""Reel 9:16 — Luật hấp thụ, De Morgan và đối ngẫu (bài 13-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks, and_gate, or_gate, not_gate, gate_in, gate_out, polyline
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.3
ON, OFF = GOLD, DIM


def vcol(v):
    return ON if int(v) else OFF


def pin(name, val, pos):
    col = vcol(val)
    box = RoundedRectangle(
        width=0.72, height=0.72, corner_radius=0.10,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
    )
    box.move_to(pos)
    lab = Text(name, font=BODY_FONT, font_size=18, color=DIM)
    lab.next_to(box, UP, buff=0.08)
    d = Text(str(int(val)), font=BODY_FONT, font_size=24, color=col)
    d.move_to(pos)
    return box, lab, d


def swap_digit(old, val):
    col = vcol(val)
    new = Text(str(int(val)), font=BODY_FONT, font_size=24, color=col)
    new.move_to(old.get_center())
    return new, FadeTransform(old, new)


def lamp(val, pos):
    col = vcol(val)
    c = Circle(
        radius=0.34, color=col, stroke_width=2.5,
        fill_color=col, fill_opacity=0.42 if val else 0.05,
    )
    c.move_to(pos)
    d = Text(str(int(val)), font=BODY_FONT, font_size=24, color=col)
    d.move_to(pos)
    lab = Text("F", font=BODY_FONT, font_size=18, color=DIM)
    lab.next_to(c, RIGHT, buff=0.10)
    return c, lab, d


def set_lamp(circ, dig, val):
    col = vcol(val)
    new = Text(str(int(val)), font=BODY_FONT, font_size=24, color=col)
    new.move_to(dig.get_center())
    opac = 0.42 if val else 0.05
    return new, FadeTransform(dig, new), circ.animate.set_stroke(col, 2.5).set_fill(col, opac)


class BooleanBasics(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Cổng thừa?")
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

        # ----- absorption circuit: F = x + xy -----
        x_pos, y_pos = [-3.25, 3.45, 0], [-3.25, 1.45, 0]
        xb, xl, xd = pin("x", 0, x_pos)
        yb, yl, yd = pin("y", 0, y_pos)

        ag = and_gate(h=0.90, color=SOFT, stroke=3.0)
        ag.move_to([0.05, 1.45, 0])
        og = or_gate(h=1.05, color=SOFT, stroke=3.0)
        og.move_to([2.05, 2.65, 0])
        lc, ll, ld = lamp(0, [3.70, 2.65, 0])

        j = [-1.70, 3.45, 0]  # split of x
        w_x1 = Line(xb.get_right(), j, color=OFF, stroke_width=3.2)
        w_x_or = Line(j, gate_in(og, 0, 2), color=OFF, stroke_width=3.2)
        w_x_and = polyline(j, [-1.70, 1.70, 0], gate_in(ag, 0, 2), color=OFF)
        w_x_and.set_stroke(OFF, 3.2)
        w_y = Line(yb.get_right(), gate_in(ag, 1, 2), color=OFF, stroke_width=3.2)
        w_and = Line(gate_out(ag), gate_in(og, 1, 2), color=OFF, stroke_width=3.2)
        w_out = Line(gate_out(og), lc.get_left(), color=OFF, stroke_width=3.2)
        dot = Dot(j, radius=0.06, color=OFF)

        expr = Text("F = x + x y", font=TITLE_FONT, font_size=26, color=INK)
        expr.move_to([0, 4.55, 0])

        # live table
        heads = ["x", "y", "xy", "x+xy"]
        hx = [-2.55, -0.85, 0.85, 2.55]
        hy, dy = -0.05, 0.48
        htxt = []
        for i, h in enumerate(heads):
            t = Text(h, font=TITLE_FONT, font_size=20, color=DIM)
            t.move_to([hx[i], hy, 0])
            htxt.append(t)
        DATA = [
            (0, 0, 0, 0),
            (0, 1, 0, 0),
            (1, 0, 0, 1),
            (1, 1, 1, 1),
        ]
        cells = []
        for r, row in enumerate(DATA):
            crow = []
            for c, val in enumerate(row):
                t = Text(str(val), font=BODY_FONT, font_size=22, color=DIM)
                t.move_to([hx[c], hy - (r + 1) * dy, 0])
                t.set_opacity(0)
                crow.append(t)
            cells.append(crow)
        row_box = RoundedRectangle(
            width=6.6, height=0.46, corner_radius=0.08,
            color=GOLD, fill_color=GOLD, fill_opacity=0.10, stroke_width=2.6,
        )
        row_box.move_to([0, hy - 1 * dy, 0])
        row_box.set_opacity(0)

        circuit = [
            xb, xl, xd, yb, yl, yd, ag, og, lc, ll, ld,
            w_x1, w_x_or, w_x_and, w_y, w_and, w_out, dot, expr,
        ]

        for r in range(4):
            for c in range(4):
                self.add(cells[r][c])

        say("Mạch F bằng x cộng x nhân y: một cổng AND và một cổng OR. Cổng AND có thừa không?",
            [FadeIn(mob) for mob in circuit] + [FadeIn(t) for t in htxt],
            hold=5.2, mark="hook")

        def apply(xv, yv, row, lighten=()):
            nonlocal xd, yd, ld
            xyv = xv & yv
            fv = xv | xyv
            ndx, ax = swap_digit(xd, xv)
            ndy, ay = swap_digit(yd, yv)
            nld, al, alamp = set_lamp(lc, ld, fv)
            anims = [
                ax, ay, al, alamp,
                xb.animate.set_stroke(vcol(xv), 2.5),
                yb.animate.set_stroke(vcol(yv), 2.5),
                w_x1.animate.set_color(vcol(xv)),
                w_x_or.animate.set_color(vcol(xv)),
                w_x_and.animate.set_color(vcol(xv)),
                w_y.animate.set_color(vcol(yv)),
                w_and.animate.set_color(vcol(xyv)),
                w_out.animate.set_color(vcol(fv)),
                dot.animate.set_color(vcol(xv)),
            ]
            # reveal / brighten this row
            for c, t in enumerate(cells[row]):
                t.set_color(vcol(DATA[row][c]))
                anims.append(t.animate.set_opacity(1))
            dest = [0, hy - (row + 1) * dy, 0]
            if row_box.get_stroke_opacity() == 0:
                row_box.move_to(dest)
                anims.append(FadeIn(row_box))
            else:
                anims.append(row_box.animate.move_to(dest))
            anims.extend(lighten)
            xd, yd, ld = ndx, ndy, nld
            return anims

        say("x tắt, y tắt: tích xy bằng 0, tổng cũng 0. Đèn tắt.",
            apply(0, 0, 0), hold=4.4, mark="r00")

        say("x tắt, y bật: tích vẫn 0, đèn vẫn tắt. Nhánh AND không cứu được khi x bằng 0.",
            apply(0, 1, 1), hold=4.8, mark="r01")

        say("x bật, y tắt: tích 0, nhưng nhánh x thẳng vào OR đã đủ để đèn bật.",
            apply(1, 0, 2), hold=4.8, mark="r10")

        say("x bật, y bật: đèn vẫn bật. Cả bốn dòng, cột x cộng xy luôn bằng cột x.",
            apply(1, 1, 3), hold=5.0, mark="r11")

        # collapse to just x
        t2 = make_title("Luật hấp thụ")
        banner = Text("x + x y  =  x", font=TITLE_FONT, font_size=30, color=GOLD)
        banner.move_to(expr)
        lamp_y = x_pos[1]
        w_simp = Line(
            xb.get_right(),
            [lc.get_center()[0] - 0.34, lamp_y, 0],
            color=ON, stroke_width=3.2,
        )
        gone = [yb, yl, yd, ag, og, w_x_and, w_y, w_and, w_x_or, w_x1, w_out, dot, expr]
        say("Luật hấp thụ: x cộng x nhân y bằng x. Cổng AND thừa, bỏ được, mạch còn mỗi dây x.",
            [ReplacementTransform(title, t2), FadeOut(row_box)]
            + [FadeOut(mob) for mob in gone]
            + [FadeIn(w_simp), FadeIn(banner),
               lc.animate.move_to([3.70, lamp_y, 0]),
               ld.animate.move_to([3.70, lamp_y, 0]),
               ll.animate.move_to([3.70 + 0.34 + 0.28, lamp_y, 0])],
            hold=5.4, mark="abs")
        title = t2

        # duality
        t3 = make_title("Đối ngẫu")
        dual = Text("x (x + y)  =  x", font=TITLE_FONT, font_size=30, color=GOLD)
        dual.move_to(banner)
        fade_tbl = [FadeOut(tt) for tt in htxt] + [FadeOut(cells[r][c]) for r in range(4) for c in range(4)]
        say("Nguyên lý đối ngẫu: đổi cộng thành nhân, nhân thành cộng. Từ đẳng thức vừa rồi, được ngay x nhân (x cộng y) bằng x, không cần chứng minh lại.",
            [ReplacementTransform(title, t3), FadeTransform(banner, dual)] + fade_tbl,
            hold=5.6, mark="dual")
        title = t3
        banner = dual

        # De Morgan: fade remaining absorption circuit + table, show compare table
        t4 = make_title("Luật De Morgan")
        fade_rest = [FadeOut(xb), FadeOut(xl), FadeOut(xd), FadeOut(lc), FadeOut(ll),
                     FadeOut(ld), FadeOut(w_simp), FadeOut(banner)]

        dm_heads = ["x", "y", "(x+y)'", "x' y'"]
        dhx = [-2.55, -0.85, 0.70, 2.55]
        dhy, ddy = 3.20, 0.58
        dht = []
        for i, h in enumerate(dm_heads):
            tt = Text(h, font=TITLE_FONT, font_size=22, color=DIM)
            if tt.width > 1.9:
                tt.scale_to_fit_width(1.9)
            tt.move_to([dhx[i], dhy, 0])
            dht.append(tt)
        DM = [
            (0, 0, 1, 1),
            (0, 1, 0, 0),
            (1, 0, 0, 0),
            (1, 1, 0, 0),
        ]
        dcells = []
        appear = [ReplacementTransform(title, t4)] + fade_rest + [FadeIn(tt) for tt in dht]
        for r, row in enumerate(DM):
            crow = []
            for c, val in enumerate(row):
                tt = Text(str(val), font=BODY_FONT, font_size=26, color=vcol(val) if c < 2 else DIM)
                tt.move_to([dhx[c], dhy - (r + 1) * ddy, 0])
                if c >= 2:
                    tt.set_opacity(0)
                crow.append(tt)
                if c < 2:
                    appear.append(FadeIn(tt))
                else:
                    self.add(tt)
            dcells.append(crow)
        say("Còn luật De Morgan: phủ định của tổng bằng tích các phủ định. Đừng thuộc lòng, mình so cột.",
            appear, hold=5.0, mark="dm")
        title = t4

        # reveal last two columns
        rev = []
        for r in range(4):
            for c in (2, 3):
                dcells[r][c].set_color(vcol(DM[r][c]))
                rev.append(dcells[r][c].animate.set_opacity(1))
        match = Text("hai cột cuối khớp cả bốn dòng", font=BODY_FONT, font_size=22, color=GOLD)
        match.move_to([0, -0.85, 0])
        say("Cột (x cộng y) phủ định và cột x' nhân y' trùng nhau từng dòng. Đó là luật De Morgan.",
            rev + [FadeIn(match)], hold=5.2, mark="dmok")

        # common mistake / puzzle
        t5 = make_title("Bẫy thường gặp?")
        wrong = Text("(x + y)'   ≠   x' + y'", font=TITLE_FONT, font_size=28, color=WARN)
        wrong.move_to([0, -1.70, 0])
        say("Sai lầm hay gặp: đảo biến mà quên đảo phép. Phủ định của tổng không phải là tổng các phủ định.",
            [ReplacementTransform(title, t5), FadeOut(match), FadeIn(wrong)],
            hold=5.2, mark="trap")
        title = t5

        say("Đố bạn: với x bằng 0, y bằng 1, (x cộng y) phủ định và x' cộng y' có bằng nhau không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [], hold=5.6, mark="puzzle")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_boolean_algebra.txt")
