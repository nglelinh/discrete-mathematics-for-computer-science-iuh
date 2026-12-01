"""Reel 9:16 — DPLL và lan truyền đơn vị trên SAT 3 biến (bài 01-06)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.2


def var_chip(name, val, pos):
    if val is None:
        txt, col = "?", DIM
    elif val:
        txt, col = "T", GOLD
    else:
        txt, col = "F", WARN
    box = RoundedRectangle(
        width=2.20, height=0.92, corner_radius=0.12,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
    )
    box.move_to(pos)
    lab = Text(name, font=BODY_FONT, font_size=16, color=DIM)
    lab.move_to([pos[0] - 0.62, pos[1], 0])
    d = Text(txt, font=BODY_FONT, font_size=26, color=col)
    d.move_to([pos[0] + 0.55, pos[1], 0])
    return box, lab, d


def set_var(box, dig, val):
    txt, col = ("T", GOLD) if val else ("F", WARN)
    new = Text(txt, font=BODY_FONT, font_size=26, color=col)
    new.move_to(dig.get_center())
    return new, FadeTransform(dig, new), box.animate.set_stroke(col, 2.5)


def clause_row(name, body, y, body_color=INK, tag="", tag_color=DIM):
    n = Text(name, font=TITLE_FONT, font_size=20, color=DIM)
    n.move_to([-3.55, y, 0])
    b = Text(body, font=TITLE_FONT, font_size=24, color=body_color)
    if b.width > 4.4:
        b.scale_to_fit_width(4.4)
    b.move_to([-0.55, y, 0])
    t = Text(tag, font=BODY_FONT, font_size=18, color=tag_color)
    if t.width > 2.2:
        t.scale_to_fit_width(2.2)
    t.move_to([3.15, y, 0])
    return n, b, t


def swap_text(old, text, font, size, color, pos=None):
    new = Text(text, font=font, font_size=size, color=color)
    if pos is None:
        pos = old.get_center()
    # keep roughly same slot: if tag, may change width
    new.move_to(pos)
    return new, FadeTransform(old, new)


class DpllSat(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Duyệt cả tám?")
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

        vpos = {
            "x1": [-2.40, 4.40, 0],
            "x2": [0.00, 4.40, 0],
            "x3": [2.40, 4.40, 0],
        }
        chips = {k: var_chip(k, None, p) for k, p in vpos.items()}

        formula = Text("F  =  C1 ∧ C2 ∧ C3 ∧ C4", font=TITLE_FONT, font_size=22, color=INK)
        formula.move_to([0, 3.45, 0])

        ys = [2.55, 1.78, 1.01, 0.24]
        init = [
            ("C1", "(x1 ∨ x2)", ""),
            ("C2", "(¬x1 ∨ x3)", ""),
            ("C3", "(¬x2 ∨ ¬x3)", ""),
            ("C4", "(¬x1 ∨ ¬x3)", ""),
        ]
        rows = [clause_row(n, b, y, tag=tg) for (n, b, tg), y in zip(init, ys)]

        hook_bits = [chips[k][i] for k in ("x1", "x2", "x3") for i in range(3)]
        hook_bits += [formula]
        hook_bits += [p for row in rows for p in row]

        say("Ba biến, tám phép gán. Có phải duyệt cả tám mới biết công thức thỏa mãn không?",
            [FadeIn(mob) for mob in hook_bits],
            hold=5.2, mark="hook")

        t2 = make_title("DPLL")
        say("Bốn ràng buộc CNF. Chưa có mệnh đề đơn vị, nên solver phải đoán một nhánh.",
            [ReplacementTransform(title, t2)],
            hold=4.8, mark="plan")
        title = t2

        d1, a1, b1 = set_var(chips["x1"][0], chips["x1"][2], True)
        chips["x1"] = (chips["x1"][0], chips["x1"][1], d1)
        say("Đoán nhánh một: gán x1 bằng T.",
            [a1, b1], hold=4.4, mark="dec1")

        # C1 sat, C2 unit (x3), C4 unit (¬x3)
        nb1, ab1 = swap_text(rows[0][1], "(x1 ∨ x2)", TITLE_FONT, 24, DIM)
        nt1, at1 = swap_text(rows[0][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[0], 0])
        nb2, ab2 = swap_text(rows[1][1], "(x3)", TITLE_FONT, 24, GOLD)
        nt2, at2 = swap_text(rows[1][2], "đơn vị", BODY_FONT, 18, GOLD, [3.15, ys[1], 0])
        nb4, ab4 = swap_text(rows[3][1], "(¬x3)", TITLE_FONT, 24, GOLD)
        nt4, at4 = swap_text(rows[3][2], "đơn vị", BODY_FONT, 18, GOLD, [3.15, ys[3], 0])
        rows[0] = (rows[0][0], nb1, nt1)
        rows[1] = (rows[1][0], nb2, nt2)
        rows[3] = (rows[3][0], nb4, nt4)
        say("C1 đúng, bỏ. C2 còn mỗi x3, C4 còn mỗi không x3. Hai mệnh đề đơn vị trái ngược!",
            [ab1, at1, ab2, at2, ab4, at4], hold=5.4, mark="units1")

        d3, a3, b3 = set_var(chips["x3"][0], chips["x3"][2], True)
        chips["x3"] = (chips["x3"][0], chips["x3"][1], d3)
        nb2s, ab2s = swap_text(rows[1][1], "(x3)", TITLE_FONT, 24, DIM)
        nt2s, at2s = swap_text(rows[1][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[1], 0])
        nb4b, ab4b = swap_text(rows[3][1], "( )", TITLE_FONT, 24, WARN)
        nt4b, at4b = swap_text(rows[3][2], "mâu thuẫn", BODY_FONT, 18, WARN, [3.15, ys[3], 0])
        rows[1] = (rows[1][0], nb2s, nt2s)
        rows[3] = (rows[3][0], nb4b, nt4b)
        conflict = Text("nhánh x1 = T  bị loại", font=BODY_FONT, font_size=22, color=WARN)
        conflict.move_to([0, -1.70, 0])
        say("Lan truyền đơn vị: buộc x3 bằng T. Thế là C4 thành mệnh đề rỗng — mâu thuẫn. Nhánh này chết.",
            [a3, b3, ab2s, at2s, ab4b, at4b, FadeIn(conflict)], hold=5.6, mark="conflict")

        # backtrack: reset vars and clauses
        t3 = make_title("Quay lui")
        rx1, ax1, bx1 = set_var(chips["x1"][0], chips["x1"][2], False)
        # x3 back to ?
        q3 = Text("?", font=BODY_FONT, font_size=26, color=DIM)
        q3.move_to(chips["x3"][2].get_center())
        reset = [
            ReplacementTransform(title, t3),
            FadeOut(conflict),
            ax1, bx1,
            FadeTransform(chips["x3"][2], q3),
            chips["x3"][0].animate.set_stroke(DIM, 2.5),
        ]
        chips["x1"] = (chips["x1"][0], chips["x1"][1], rx1)
        chips["x3"] = (chips["x3"][0], chips["x3"][1], q3)
        # restore clause texts
        bodies = ["(x1 ∨ x2)", "(¬x1 ∨ x3)", "(¬x2 ∨ ¬x3)", "(¬x1 ∨ ¬x3)"]
        new_rows = []
        for i, body in enumerate(bodies):
            nb, ab = swap_text(rows[i][1], body, TITLE_FONT, 24, INK)
            nt, at = swap_text(rows[i][2], "", BODY_FONT, 18, DIM, [3.15, ys[i], 0])
            reset += [ab, at]
            new_rows.append((rows[i][0], nb, nt))
        rows = new_rows
        say("Quay lui. Thử nhánh còn lại: gán x1 bằng F.",
            reset, hold=5.0, mark="back")
        title = t3

        # after x1=F: C1 unit (x2), C2 sat, C3 same, C4 sat
        nb1, ab1 = swap_text(rows[0][1], "(x2)", TITLE_FONT, 24, GOLD)
        nt1, at1 = swap_text(rows[0][2], "đơn vị", BODY_FONT, 18, GOLD, [3.15, ys[0], 0])
        nb2, ab2 = swap_text(rows[1][1], "(¬x1 ∨ x3)", TITLE_FONT, 24, DIM)
        nt2, at2 = swap_text(rows[1][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[1], 0])
        nb4, ab4 = swap_text(rows[3][1], "(¬x1 ∨ ¬x3)", TITLE_FONT, 24, DIM)
        nt4, at4 = swap_text(rows[3][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[3], 0])
        rows[0] = (rows[0][0], nb1, nt1)
        rows[1] = (rows[1][0], nb2, nt2)
        rows[3] = (rows[3][0], nb4, nt4)
        say("C2 và C4 đúng, bỏ. C1 còn mỗi x2 — mệnh đề đơn vị, không cần đoán nữa.",
            [ab1, at1, ab2, at2, ab4, at4], hold=5.2, mark="units2")

        d2, a2, b2 = set_var(chips["x2"][0], chips["x2"][2], True)
        chips["x2"] = (chips["x2"][0], chips["x2"][1], d2)
        nb3, ab3 = swap_text(rows[2][1], "(¬x3)", TITLE_FONT, 24, GOLD)
        nt3, at3 = swap_text(rows[2][2], "đơn vị", BODY_FONT, 18, GOLD, [3.15, ys[2], 0])
        nt1b, at1b = swap_text(rows[0][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[0], 0])
        nb1b, ab1b = swap_text(rows[0][1], "(x2)", TITLE_FONT, 24, DIM)
        rows[2] = (rows[2][0], nb3, nt3)
        rows[0] = (rows[0][0], nb1b, nt1b)
        say("Lan truyền: buộc x2 bằng T. C3 còn mỗi không x3.",
            [a2, b2, ab3, at3, ab1b, at1b], hold=5.0, mark="prop2")

        d3b, a3b, b3b = set_var(chips["x3"][0], chips["x3"][2], False)
        chips["x3"] = (chips["x3"][0], chips["x3"][1], d3b)
        nb3b, ab3b = swap_text(rows[2][1], "(¬x3)", TITLE_FONT, 24, DIM)
        nt3b, at3b = swap_text(rows[2][2], "đúng, bỏ", BODY_FONT, 18, GOLD, [3.15, ys[2], 0])
        rows[2] = (rows[2][0], nb3b, nt3b)
        t4 = make_title("SAT")
        banner = Text("nghiệm   x1 = F,  x2 = T,  x3 = F", font=BODY_FONT, font_size=22, color=GOLD)
        banner.move_to([0, -1.70, 0])
        say("Buộc x3 bằng F. Mọi mệnh đề đều đúng. Trả về SAT, chỉ đoán đúng một lần.",
            [ReplacementTransform(title, t4), a3b, b3b, ab3b, at3b, FadeIn(banner)],
            hold=5.6, mark="sat")
        title = t4

        say("Không cần tám dòng bảng chân trị. Đoán một nhánh, lan truyền đơn vị làm nốt phần còn lại.",
            [], hold=4.8, mark="recap")

        t5 = make_title("Đố bạn")
        nt4p, at4p = swap_text(rows[3][2], "nếu bỏ?", BODY_FONT, 18, WARN, [3.15, ys[3], 0])
        nb4p, ab4p = swap_text(rows[3][1], "(¬x1 ∨ ¬x3)", TITLE_FONT, 24, WARN)
        rows[3] = (rows[3][0], nb4p, nt4p)
        say("Đố bạn: nếu bỏ mệnh đề C4, nhánh x1 bằng T còn mâu thuẫn không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t5), FadeOut(banner), ab4p, at4p],
            hold=5.6, mark="puzzle")
        title = t5

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_dpll_sat.txt")
