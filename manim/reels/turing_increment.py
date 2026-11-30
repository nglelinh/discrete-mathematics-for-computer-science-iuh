"""Reel 9:16 — Máy Turing cộng 1 vào số nhị phân 1011 (bài 18-12)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *

# Tape: blanks around 1011. Head starts on leftmost 1.
# qR: move right over 0/1; on blank, go left into qC
# qC: 1 -> write 0, go left; 0 or blank -> write 1, enter qA
BLANK = "⊔"
INIT = list("⊔⊔1011⊔⊔")
START = 2  # index of first 1


def simulate():
    tape = INIT[:]
    i, q = START, "qR"
    log = [(q, i, tape[:], "bắt đầu, đầu đọc ở bit trái")]
    while q not in ("qA", "qRjt"):
        sym = tape[i]
        if q == "qR":
            if sym in ("0", "1"):
                i += 1
                act = f"gặp {sym}: giữ, đi phải"
            else:
                q = "qC"
                i -= 1
                act = "gặp ô trống: quay trái, sang qC"
        elif q == "qC":
            if sym == "1":
                tape[i] = "0"
                i -= 1
                act = "1 + nhớ = 0, giữ nhớ, đi trái"
            else:
                tape[i] = "1"
                q = "qA"
                act = f"{'ô trống' if sym == BLANK else '0'} + nhớ = 1, hết nhớ, dừng"
        log.append((q, i, tape[:], act))
    return log


LOG = simulate()
assert "".join(LOG[-1][2]).replace(BLANK, " ").strip() == "1100", LOG[-1]


class TuringIncrement(Scene):
    def construct(self):
        m = Marks(self)
        title = cap("Máy Turing: cộng 1 vào 1011", 34, GOLD)
        self.play(FadeIn(title), run_time=0.55)
        m.add("title")
        hook = para(
            "Không cần CPU phức tạp: một băng, một đầu đọc,\n"
            "hai trạng thái làm việc — vẫn cộng được nhớ nhị phân.",
            size=24, color=DIM, y=5.35,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(8.0)
        self.play(FadeOut(hook), run_time=0.3)

        # machine parts
        tape = INIT[:]
        n = len(tape)
        cells = VGroup()
        glyphs = []
        for k, ch in enumerate(tape):
            sq = Square(0.78, color=DIM, stroke_width=3, fill_color=CELL, fill_opacity=1)
            t = Text(ch, font=FONT, font_size=36, color=DIM if ch == BLANK else WHITE)
            g = VGroup(sq, t)
            cells.add(g)
            glyphs.append(t)
        cells.arrange(RIGHT, buff=0.06).move_to([0, 2.55, 0])
        tag = Text("băng", font=FONT, font_size=18, color=DIM).next_to(cells, UP, buff=0.16)

        head_i = [START]
        tri = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1).scale(0.18).rotate(PI)
        def head_pos(i):
            return cells[i].get_bottom() + DOWN * 0.28
        tri.move_to(head_pos(START))
        head_lab = Text("đầu đọc", font=FONT, font_size=18, color=GOLD).next_to(tri, DOWN, buff=0.08)

        def qbadge(name, col):
            body = RoundedRectangle(width=1.55, height=0.62, corner_radius=0.12,
                                    color=col, fill_color=CELL, fill_opacity=1, stroke_width=3)
            lab = Text(name, font=FONT, font_size=24, color=col)
            return VGroup(body, lab)

        # three state boxes
        qb = {
            "qR": qbadge("q_right", WHITE).move_to([-2.4, 0.35, 0]),
            "qC": qbadge("q_carry", WHITE).move_to([0.0, 0.35, 0]),
            "qA": qbadge("q_accept", WHITE).move_to([2.4, 0.35, 0]),
        }
        qhint = {
            "qR": Text("sang phải, tìm cuối", font=FONT, font_size=16, color=DIM),
            "qC": Text("cộng nhớ, sang trái", font=FONT, font_size=16, color=DIM),
            "qA": Text("dừng, chấp nhận", font=FONT, font_size=16, color=DIM),
        }
        for k, h in qhint.items():
            h.next_to(qb[k], DOWN, buff=0.10)

        val = Text("1011₂  =  11", font=FONT, font_size=28, color=WHITE).move_to([0, -0.95, 0])

        self.play(FadeIn(cells), FadeIn(tag), run_time=0.5)
        self.play(FadeIn(tri), FadeIn(head_lab), run_time=0.35)
        self.play(*[FadeIn(qb[k]) for k in qb], *[FadeIn(qhint[k]) for k in qhint], run_time=0.5)
        self.play(FadeIn(val), run_time=0.3)

        cap_m = [None]

        def show_cap(text, color=GOLD, y=-4.85, size=22):
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None
            msg = para(text, size=size, color=color, y=y)
            self.play(FadeIn(msg), run_time=0.25)
            cap_m[0] = msg

        def clear_cap():
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None

        def set_q(name):
            anims = []
            for k, box in qb.items():
                on = (k == name)
                col, w = ((GREEN if k == "qA" else GOLD), 5) if on else (WHITE, 3)
                anims.append(box[0].animate.set_stroke(col, width=w))
                anims.append(box[1].animate.set_color(col if on else WHITE))
            self.play(*anims, run_time=0.3)

        def ring_cell(i, color=GOLD):
            return SurroundingRectangle(cells[i], color=color, buff=0.05, stroke_width=4)

        def write_cell(i, ch, color=GOLD):
            new = Text(ch, font=FONT, font_size=36, color=color if ch != BLANK else DIM)
            new.move_to(cells[i][0].get_center())
            old = glyphs[i]
            cells[i].remove(old)
            self.play(FadeOut(old), FadeIn(new), run_time=0.4)
            cells[i].add(new)
            glyphs[i] = new
            tape[i] = ch

        def refresh_tape():
            for i, ch in enumerate(tape):
                new = Text(ch, font=FONT, font_size=36, color=DIM if ch == BLANK else WHITE)
                new.move_to(cells[i][0].get_center())
                old = glyphs[i]
                cells[i].remove(old)
                self.remove(old)
                cells[i].add(new)
                glyphs[i] = new

        def move_head(i, rt=0.45):
            self.play(tri.animate.move_to(head_pos(i)),
                      head_lab.animate.next_to(head_pos(i) + UP * 0, DOWN, buff=0.36),
                      run_time=rt)
            # fix lab: keep under triangle
            self.play(head_lab.animate.next_to(tri, DOWN, buff=0.08), run_time=0.15)
            head_i[0] = i

        set_q("qR")
        cursor = ring_cell(START)
        self.play(Create(cursor), run_time=0.3)
        show_cap("Trạng thái q_right: đi sang phải, tìm ô trống sau số.", color=WHITE)
        m.add("go_right")
        self.wait(8.0)

        # Replay LOG from step 1 (step 0 is initial)
        # LOG[0] is start; then each transition
        for step_i, (q, i, tp, act) in enumerate(LOG[1:], start=1):
            prev_q, prev_i, prev_tp, _ = LOG[step_i - 1]
            show_cap(act, color=WHITE if q != "qA" else GREEN)
            # highlight the symbol being read, then hold so the caption matches the head
            new_ring = ring_cell(prev_i)
            self.play(Transform(cursor, new_ring), run_time=0.25)
            hold = 10.5 if q == "qA" else (11.0 if q == "qC" else 9.0)
            self.wait(hold)
            if tp[prev_i] != prev_tp[prev_i]:
                write_cell(prev_i, tp[prev_i], color=GOLD if tp[prev_i] != "0" else DIM)
            if i != prev_i:
                move_head(i)
                self.play(Transform(cursor, ring_cell(i)), run_time=0.25)
            if q != prev_q:
                set_q(q)
            if q == "qC" and prev_q == "qR":
                m.add("carry")
                show_cap("Tới cuối rồi. Sang q_carry: cộng 1 từ bit thấp.", color=GOLD)
                self.wait(8.0)
            self.wait(1.2)

        # result
        refresh_tape()
        shown = "".join(tape).replace(BLANK, "")
        newv = Text(f"{shown}₂  =  12", font=FONT, font_size=32, color=GREEN).move_to([0, -0.95, 0])
        self.play(Transform(val, newv), run_time=0.4)
        banner = Text("DỪNG  •  1011 + 1 = 1100", font=FONT, font_size=30, color=GREEN).move_to([0, -2.00, 0])
        self.play(FadeIn(banner), run_time=0.4)
        show_cap("Hai trạng thái làm việc đã cộng nhớ cho chuỗi dài tùy ý.", color=GREEN)
        m.add("done")
        self.wait(11.0)

        # recap
        clear_cap()
        fade = [cells, tag, tri, head_lab, val, banner, cursor] + list(qb.values()) + list(qhint.values())
        fade += glyphs
        self.play(*[FadeOut(x) for x in fade if x is not None], run_time=0.45)
        title = swap_cap(self, title, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Máy Turing = băng + đầu đọc + trạng thái.", size=26, color=DIM, y=3.55)
        lines = [
            ("Mỗi bước", "đọc, ghi, dịch trái/phải, đổi trạng thái"),
            ("q_right", "đi tới ô trống sau số"),
            ("q_carry", "cộng nhớ: 1→0 rồi tiếp; 0→1 rồi dừng"),
            ("1011 + 1", "thành 1100, tức 11 + 1 = 12"),
            ("Sức mạnh", "cùng mô hình tính được mọi thuật toán"),
        ]
        col_n = VGroup(*[Text(a, font=FONT, font_size=22, color=GOLD) for a, _ in lines])
        col_d = VGroup(*[Text(b, font=FONT, font_size=20, color=WHITE) for _, b in lines])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.30)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.30)
        for a, b in zip(col_n, col_d):
            b.set_y(a.get_y())
        col_n.set_x(-3.55, direction=LEFT)
        col_d.set_x(-1.00, direction=LEFT)
        packed = VGroup(col_n, col_d).move_to([0, 0.55, 0])
        r3 = para("Luận đề Church–Turing: đây là mô hình của “thuật toán”.", size=22, color=GOLD, y=-3.35)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(2.0)
        self.play(FadeIn(packed), run_time=0.65)
        self.wait(11.0)
        self.play(FadeIn(r3), run_time=0.35)
        self.wait(8.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_turing_increment.txt")


# print trace for sanity
if __name__ == "__main__":
    for i, (q, p, tp, act) in enumerate(LOG):
        print(i, q, p, "".join(tp), act)
