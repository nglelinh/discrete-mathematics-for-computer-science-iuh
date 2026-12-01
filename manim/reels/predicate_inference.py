"""Reel 9:16 — EI bắt buộc hằng mới: bẫy chẵn-lẻ (bài 02-03)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.2


def token(num, pos, name="", name_color=GOLD):
    circ = Circle(radius=0.72, color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.4)
    circ.move_to(pos)
    n = Text(str(num), font=BODY_FONT, font_size=36, color=INK)
    n.move_to(pos)
    parts = [circ, n]
    lab = None
    if name:
        lab = Text(name, font=BODY_FONT, font_size=22, color=name_color)
        lab.move_to([pos[0], pos[1] - 1.10, 0])
        parts.append(lab)
    return circ, n, lab


def proof_row(num, form, why, y, color=INK):
    n = Text(num, font=BODY_FONT, font_size=18, color=DIM)
    n.move_to([-3.55, y, 0])
    f = Text(form, font=BODY_FONT, font_size=22, color=color)
    if f.width > 5.2:
        f.scale_to_fit_width(5.2)
    f.move_to([-2.50 + f.width / 2, y, 0])
    w = Text(why, font=BODY_FONT, font_size=16, color=DIM)
    if w.width > 2.6:
        w.scale_to_fit_width(2.6)
    w.move_to([3.55 - w.width / 2, y, 0])
    return n, f, w


class FreshConstantTrap(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Vừa chẵn vừa lẻ?")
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

        p1 = Text("∃x  Chẵn(x)", font=BODY_FONT, font_size=26, color=INK)
        p2 = Text("∃x  Lẻ(x)", font=BODY_FONT, font_size=26, color=INK)
        p1.move_to([-2.05, 4.55, 0])
        p2.move_to([2.05, 4.55, 0])
        b1 = RoundedRectangle(width=3.6, height=0.85, corner_radius=0.12,
                              color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2)
        b2 = b1.copy()
        b1.move_to(p1); b2.move_to(p2)

        say("Có số chẵn. Có số lẻ. Vậy có số vừa chẵn vừa lẻ hay không?",
            [FadeIn(b1), FadeIn(p1), FadeIn(b2), FadeIn(p2)],
            hold=5.2, mark="hook")

        t2 = make_title("Cụ thể hóa tồn tại")
        y0, dy = 1.15, 0.52
        r1 = proof_row("1", "∃x Chẵn(x)", "tiền đề", y0)
        r2 = proof_row("2", "∃x Lẻ(x)", "tiền đề", y0 - dy)
        say("Hai tiền đề đều đúng trên số nguyên. Mình cụ thể hóa tồn tại, từng dòng một.",
            [ReplacementTransform(title, t2),
             FadeIn(r1[0]), FadeIn(r1[1]), FadeIn(r1[2]),
             FadeIn(r2[0]), FadeIn(r2[1]), FadeIn(r2[2])],
            hold=4.8, mark="plan")
        title = t2

        # first witness: 2 named c
        c_circ, c_num, _ = token(2, [-2.05, 3.20, 0])
        c_lab = Text("c", font=BODY_FONT, font_size=24, color=GOLD)
        c_lab.move_to([-2.05, 2.15, 0])
        r3 = proof_row("3", "Chẵn(c)", "EI, hằng mới c", y0 - 2 * dy, GOLD)
        say("Từ 'có số chẵn', chọn hằng mới c, gắn với nhân chứng 2. Được Chẵn(c).",
            [FadeIn(c_circ), FadeIn(c_num), FadeIn(c_lab),
             FadeIn(r3[0]), FadeIn(r3[1]), FadeIn(r3[2])],
            hold=5.0, mark="ei1")

        ring = Circle(radius=0.82, color=GOLD, fill_opacity=0, stroke_width=3.0)
        ring.move_to(c_circ)
        rule = Text("c chưa xuất hiện trước đó — hằng mới tinh.", font=BODY_FONT, font_size=20, color=GOLD)
        if rule.width > 8.1:
            rule.scale_to_fit_width(8.1)
        rule.move_to([0, -2.05, 0])
        say("Điều kiện bắt buộc: tên c phải mới, chưa dùng trong chứng minh.",
            [FadeIn(ring), FadeIn(rule)],
            hold=4.8, mark="rule")

        # TRAP: reuse c for odd 3
        t3 = make_title("Dùng lại tên c?")
        d_circ, d_num, _ = token(3, [2.05, 3.20, 0])
        bad_lab = Text("c  ?", font=BODY_FONT, font_size=24, color=WARN)
        bad_lab.move_to([2.05, 2.15, 0])
        r4 = proof_row("4", "Lẻ(c)    ← sai", "EI, dùng lại c", y0 - 3 * dy, WARN)
        say("Tiền đề hai: có số lẻ. Nếu gắn luôn tên c cho số 3 thì sao?",
            [ReplacementTransform(title, t3),
             FadeIn(d_circ), FadeIn(d_num), FadeIn(bad_lab),
             FadeIn(r4[0]), FadeIn(r4[1]), FadeIn(r4[2]),
             FadeOut(rule)],
            hold=5.0, mark="reuse")
        title = t3

        r5 = proof_row("5", "Chẵn(c) ∧ Lẻ(c)", "hội", y0 - 4 * dy, WARN)
        r6 = proof_row("6", "∃x (Chẵn(x) ∧ Lẻ(x))", "EG", y0 - 5 * dy, WARN)
        banner = Text("Tồn tại số vừa chẵn vừa lẻ?  Vô lý.", font=BODY_FONT, font_size=22, color=WARN)
        if banner.width > 8.1:
            banner.scale_to_fit_width(8.1)
        banner.move_to([0, -2.05, 0])
        say("Gộp lại: c vừa chẵn vừa lẻ. Tổng quát hóa tồn tại — ra kết luận vô lý.",
            [FadeIn(r5[0]), FadeIn(r5[1]), FadeIn(r5[2]),
             FadeIn(r6[0]), FadeIn(r6[1]), FadeIn(r6[2]),
             FadeIn(banner)],
            hold=5.2, mark="boom")

        hit = RoundedRectangle(width=8.2, height=0.48, corner_radius=0.08,
                               color=WARN, fill_color=WARN, fill_opacity=0.12, stroke_width=2.0)
        hit.move_to([0, y0 - 3 * dy, 0])
        say("Chỗ gãy là bước bốn: dùng lại đúng cái tên c cho nhân chứng khác.",
            [FadeIn(hit)],
            hold=4.8, mark="spot")

        # reset trap lines, fix
        t4 = make_title("Hằng phải mới tinh")
        good_lab = Text("d", font=BODY_FONT, font_size=24, color=GOLD)
        good_lab.move_to(bad_lab)
        r4g = proof_row("4", "Lẻ(d)", "EI, hằng mới d", y0 - 3 * dy, GOLD)
        r5g = proof_row("5", "Chẵn(c) ∧ Lẻ(d)", "hội", y0 - 4 * dy, GOLD)
        gone = [r4[0], r4[1], r4[2], r5[0], r5[1], r5[2], r6[0], r6[1], r6[2], banner, hit, ring]
        say("Lỗi ở bước bốn: nhân chứng thứ hai phải đặt tên khác, hằng mới tinh d.",
            [ReplacementTransform(title, t4),
             FadeTransform(bad_lab, good_lab)]
            + [FadeOut(g) for g in gone]
            + [FadeIn(r4g[0]), FadeIn(r4g[1]), FadeIn(r4g[2]),
               FadeIn(r5g[0]), FadeIn(r5g[1]), FadeIn(r5g[2])],
            hold=5.4, mark="fix")
        title = t4

        t5 = make_title("Không gộp được")
        nb = Text("Không suy ra được ∃x (Chẵn(x) ∧ Lẻ(x))", font=BODY_FONT, font_size=22, color=GOLD)
        if nb.width > 8.1:
            nb.scale_to_fit_width(8.1)
        nb.move_to([0, -2.05, 0])
        say("Được Chẵn(c) và Lẻ(d) — hai đối tượng khác nhau. Không gộp thành một x.",
            [ReplacementTransform(title, t5), FadeIn(nb)],
            hold=5.2, mark="ok")
        title = t5

        t_eg = make_title("EG một nhân chứng thì được")
        eg = Text("Chẵn(2)  ⊢  ∃x Chẵn(x)    hợp lệ", font=BODY_FONT, font_size=22, color=GOLD)
        if eg.width > 8.1:
            eg.scale_to_fit_width(8.1)
        eg.move_to(nb)
        say("Ngược lại, tổng quát hóa tồn tại từ một nhân chứng thì hợp lệ: từ chẵn của 2, được tồn tại x chẵn.",
            [ReplacementTransform(title, t_eg), FadeTransform(nb, eg)],
            hold=5.2, mark="egok")
        title = t_eg
        nb = eg

        t6 = make_title("Đố bạn")
        q = Text("Từ ∃x P(x) và ∃x Q(x), suy ra ∃x (P(x) ∧ Q(x)) được không?",
                 font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(nb)
        say("Đố bạn: từ tồn tại x thỏa P và tồn tại x thỏa Q, suy ra tồn tại x thỏa cả hai được không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t6), FadeTransform(nb, q)],
            hold=5.6, mark="puzzle")
        title = t6

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_pred_inf.txt")
