"""Reel 9:16 — DFA nhận chuỗi có số bit 1 chẵn, bài 18-01."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *

EDGE_C = "#8a8d93"
R = 0.80


def make_state(name, p, final=False, size=28):
    body = Circle(radius=R, color=WHITE, fill_color=CELL, fill_opacity=1, stroke_width=3).move_to(p)
    g = VGroup(body)
    inner = None
    if final:
        inner = Circle(radius=R - 0.12, color=WHITE, stroke_width=3).move_to(p)
        g.add(inner)
    lab = Text(name, font=FONT, font_size=size, color=WHITE).move_to(p)
    g.add(lab)
    g.body, g.inner, g.lab = body, inner, lab
    g.sname = name
    return g


def up_loop(st, label):
    c = np.array(st.get_center())
    a = CurvedArrow(
        c + np.array([-0.32, R - 0.02, 0]),
        c + np.array([0.32, R - 0.02, 0]),
        angle=-1.40 * PI,
        color=EDGE_C, stroke_width=4, tip_length=0.18,
    )
    lab = Text(label, font=FONT, font_size=26, color=WHITE)
    lab.move_to(c + np.array([0, R + 0.78, 0]))
    g = VGroup(a, lab)
    g.path = a
    return g


def trans_arrow(s1, s2, label, angle):
    p1, p2 = np.array(s1.get_center()), np.array(s2.get_center())
    d = (p2 - p1) / np.linalg.norm(p2 - p1)
    def rot(v, t):
        return np.array([v[0] * np.cos(t) - v[1] * np.sin(t), v[0] * np.sin(t) + v[1] * np.cos(t), 0])
    q1 = p1 + rot(d, angle / 2) * R
    q2 = p2 - rot(d, -angle / 2) * R
    a = CurvedArrow(q1, q2, angle=angle, color=EDGE_C, stroke_width=4, tip_length=0.22)
    mid = a.point_from_proportion(0.5)
    chord = (p1 + p2) / 2
    nrm = mid - chord
    nrm = nrm / max(np.linalg.norm(nrm), 1e-6)
    lp = mid + nrm * 0.34
    t = Text(label, font=FONT, font_size=26, color=WHITE).move_to(lp)
    g = VGroup(a, t)
    g.path = a
    return g


def start_arrow(st):
    c = np.array(st.get_center())
    a = Arrow(c + LEFT * (R + 0.85), c + LEFT * R, buff=0, color=WHITE,
              stroke_width=4, tip_length=0.2, max_tip_length_to_length_ratio=0.4)
    t = Text("start", font=FONT, font_size=18, color=DIM).next_to(a, UP, buff=0.06)
    return VGroup(a, t)


def make_tape(w, y=4.50):
    cells = VGroup()
    for ch in w:
        sq = Square(0.72, color=DIM, stroke_width=3, fill_color=CELL, fill_opacity=1)
        t = Text(ch, font=FONT, font_size=36, color=WHITE)
        cells.add(VGroup(sq, t))
    cells.arrange(RIGHT, buff=0.08).move_to([0, y, 0])
    return cells


# even/odd DFA: 0 stays, 1 flips. F = {even}
def next_state(q, a):
    if a == "0":
        return q
    return "lẻ" if q == "chẵn" else "chẵn"


class DfaAcceptance(Scene):
    def construct(self):
        m = Marks(self)
        title = cap("DFA: số bit 1 chẵn?", 40, GOLD)
        self.play(FadeIn(title), run_time=0.55)
        m.add("title")
        hook = para(
            "Máy hữu hạn chỉ nhớ một điều:\n"
            "từ đầu đến giờ, số bit 1 là chẵn hay lẻ.",
            size=26, color=DIM, y=5.35,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.2)
        self.play(FadeOut(hook), run_time=0.3)

        even = make_state("chẵn", [-1.95, 0.55, 0], final=True, size=28)
        odd = make_state("lẻ", [1.95, 0.55, 0], final=False, size=28)
        states = {"chẵn": even, "lẻ": odd}
        sa = start_arrow(even)
        e0 = up_loop(even, "0")
        o0 = up_loop(odd, "0")
        e1 = trans_arrow(even, odd, "1", angle=1.05)
        o1 = trans_arrow(odd, even, "1", angle=1.05)
        edges = {("chẵn", "0"): e0, ("lẻ", "0"): o0, ("chẵn", "1"): e1, ("lẻ", "1"): o1}

        self.play(FadeIn(even), FadeIn(odd), run_time=0.5)
        self.play(FadeIn(sa), run_time=0.35)
        note_f = para("Vòng đôi = trạng thái chấp nhận.", size=22, color=DIM, y=-0.15)
        self.play(FadeIn(note_f), run_time=0.3)
        self.wait(2.8)
        self.play(*[FadeIn(x) for x in (e0, o0, e1, o1)], run_time=0.6)
        rule = para("Đọc 0: ở nguyên.  Đọc 1: đổi bên.", size=24, color=GOLD, y=-0.85)
        self.play(FadeOut(note_f), FadeIn(rule), run_time=0.4)
        self.wait(4.4)
        meaning = para(
            "chẵn: đã gặp số bit 1 chẵn.\nlẻ: đã gặp số bit 1 lẻ.",
            size=24, color=WHITE, y=-2.00,
        )
        self.play(FadeIn(meaning), run_time=0.4)
        self.wait(4.8)
        eps = para("Chuỗi rỗng ε: đứng yên ở chẵn, đã thuộc F — chấp nhận.", size=22, color=GOLD, y=-3.25)
        self.play(FadeIn(eps), run_time=0.35)
        self.wait(5.2)
        self.play(FadeOut(rule), FadeOut(meaning), FadeOut(eps), run_time=0.35)

        # helpers below; first run title is set just before run_word

        # helpers
        def paint_state(name, on, rt=0.25):
            st = states[name]
            col = GOLD if on else WHITE
            w = 6 if on else 3
            st.body.set_stroke(col, width=w)
            if st.inner is not None:
                st.inner.set_stroke(col, width=w - 1)
            self.wait(0.02)  # allow stroke to show; no play needed if set instantly
            # actually we should animate
            return st

        def activate(name, rt=0.25):
            anims = []
            for k, st in states.items():
                on = (k == name)
                col = GOLD if on else WHITE
                w = 6 if on else 3
                anims.append(st.body.animate.set_stroke(col, width=w))
                if st.inner is not None:
                    anims.append(st.inner.animate.set_stroke(col, width=w - 1))
            self.play(*anims, run_time=rt)

        def flash_edge(edge, rt=0.2):
            self.play(edge.path.animate.set_color(GOLD), edge[1].animate.set_color(GOLD), run_time=rt)

        def unflash_edge(edge, rt=0.2):
            self.play(edge.path.animate.set_color(EDGE_C), edge[1].animate.set_color(WHITE), run_time=rt)

        def travel(edge, rt=0.75):
            path = edge.path
            dot = Dot(color=GOLD, radius=0.11).move_to(path.point_from_proportion(0.02))
            self.add(dot)
            flash_edge(edge, rt=0.18)
            self.play(MoveAlongPath(dot, path), run_time=rt)
            self.remove(dot)
            unflash_edge(edge, rt=0.18)

        ones = [0]
        ones_lab = Text("số bit 1: 0  (chẵn)", font=FONT, font_size=24, color=DIM).move_to([0, -1.85, 0])
        cursor = [None]
        result = [None]

        def set_ones(n, parity):
            ones[0] = n
            new = Text(f"số bit 1: {n}  ({parity})", font=FONT, font_size=24,
                       color=GOLD if n else DIM).move_to([0, -1.85, 0])
            self.play(Transform(ones_lab, new), run_time=0.3)

        def clear_result():
            if result[0] is not None:
                self.play(FadeOut(result[0]), run_time=0.25)
                result[0] = None

        def show_cap(text, color=GOLD, y=-4.55):
            clear_result()
            msg = para(text, size=24, color=color, y=y)
            self.play(FadeIn(msg), run_time=0.3)
            result[0] = msg

        def place_cursor(tape, i):
            cell = tape[i]
            ring = SurroundingRectangle(cell, color=GOLD, buff=0.06, stroke_width=4)
            if cursor[0] is None:
                self.play(Create(ring), run_time=0.25)
                cursor[0] = ring
            else:
                self.play(Transform(cursor[0], ring), run_time=0.3)

        def drop_cursor():
            if cursor[0] is not None:
                self.play(FadeOut(cursor[0]), run_time=0.2)
                cursor[0] = None

        def run_word(w, reject, holds, key_hold, mark_key, start_hold=2.2):
            tape = make_tape(w)
            tag = Text("băng nhập", font=FONT, font_size=18, color=DIM).next_to(tape, UP, buff=0.12)
            self.play(FadeIn(tape), FadeIn(tag), run_time=0.45)
            activate("chẵn", rt=0.3)
            if ones[0] != 0:
                set_ones(0, "chẵn")
            else:
                self.play(FadeIn(ones_lab), run_time=0.25)
            show_cap("Bắt đầu ở chẵn — chưa đọc gì, số 1 đang chẵn.")
            self.wait(start_hold)
            q = "chẵn"
            for i, a in enumerate(w):
                place_cursor(tape, i)
                nxt = next_state(q, a)
                if a == "1":
                    show_cap(f"Đọc 1: đổi {q} → {nxt}.")
                else:
                    show_cap(f"Đọc 0: ở nguyên tại {q}.")
                self.wait(0.55)
                travel(edges[(q, a)])
                q = nxt
                activate(q, rt=0.25)
                if a == "1":
                    set_ones(ones[0] + 1, q)
                self.wait(holds[i])
            drop_cursor()
            # color last tape cells dim
            ok = (q == "chẵn")
            if reject:
                show_cap(f"Kết thúc ở {q}, không thuộc F.  TỪ CHỐI.", color=RED)
                banner = Text("TỪ CHỐI", font=FONT, font_size=40, color=RED).move_to([0, -3.55, 0])
            else:
                show_cap(f"Kết thúc ở {q}, thuộc F.  CHẤP NHẬN.", color=GREEN)
                banner = Text("CHẤP NHẬN", font=FONT, font_size=40, color=GREEN).move_to([0, -3.55, 0])
            self.play(FadeIn(banner), run_time=0.35)
            m.add(mark_key)
            self.wait(key_hold)
            # teardown run leftovers
            clear_result()
            self.play(FadeOut(banner), FadeOut(tape), FadeOut(tag), FadeOut(ones_lab), run_time=0.4)
            if cursor[0] is not None:
                self.play(FadeOut(cursor[0]), run_time=0.15)
                cursor[0] = None
            ones[0] = 0
            ones_lab.become(Text("số bit 1: 0  (chẵn)", font=FONT, font_size=24, color=DIM).move_to([0, -1.85, 0]))
            activate("chẵn", rt=0.2)
            return q

        # Each (state, symbol) has exactly one arrow — walk delta first
        title = swap_cap(self, title, cap("Đúng một mũi tên mỗi cặp", 34, GOLD))
        m.add("delta")
        show_cap("Đặc trưng DFA: mỗi (trạng thái, ký tự) đúng một mũi tên.")
        self.wait(2.2)
        for src, sym, dst, edge, hold in (
            ("chẵn", "0", "chẵn", e0, 3.4),
            ("chẵn", "1", "lẻ", e1, 3.6),
            ("lẻ", "0", "lẻ", o0, 3.4),
            ("lẻ", "1", "chẵn", o1, 3.6),
        ):
            activate(src, rt=0.25)
            show_cap(f"δ({src}, {sym}) = {dst}")
            self.wait(0.4)
            travel(edge)
            activate(dst, rt=0.25)
            self.wait(hold)
        clear_result()
        activate("chẵn", rt=0.25)

        title = swap_cap(self, title, cap("Chạy tay: 10110", 36, GOLD))
        m.add("run_10110")
        # 10110: three 1s, odd, reject
        run_word("10110", reject=True,
                 holds=[5.4, 5.0, 5.4, 5.4, 5.6],
                 key_hold=7.0, mark_key="reject", start_hold=3.2)

        title = swap_cap(self, title, cap("Chạy tay: 1010", 36, GOLD))
        m.add("run_1010")
        run_word("1010", reject=False,
                 holds=[5.4, 5.0, 5.4, 6.0],
                 key_hold=7.2, mark_key="accept", start_hold=2.8)

        # Recap
        self.play(*[FadeOut(x) for x in (even, odd, sa, e0, o0, e1, o1)], run_time=0.4)
        title = swap_cap(self, title, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("DFA nhớ hữu hạn bằng hữu hạn trạng thái.", size=26, color=DIM, y=3.55)
        lines = [
            ("Máy", "M = (Q, Σ, δ, q0, F)"),
            ("Chạy", "đọc từng ký tự, đi đúng một mũi tên"),
            ("Chấp nhận", "dừng ở một trạng thái thuộc F"),
            ("Ở đây", "F = {chẵn}: số bit 1 là chẵn"),
            ("Giới hạn", "chỉ nhớ chẵn/lẻ, không đếm vô hạn"),
        ]
        col_n = VGroup(*[Text(a, font=FONT, font_size=23, color=GOLD) for a, _ in lines])
        col_d = VGroup(*[Text(b, font=FONT, font_size=22, color=WHITE) for _, b in lines])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        for n, d in zip(col_n, col_d):
            d.set_y(n.get_y())
        col_n.set_x(-3.3, direction=LEFT)
        col_d.set_x(-1.15, direction=LEFT)
        packed = VGroup(col_n, col_d).move_to([0, 0.55, 0])
        r3 = para("w được nhận khi δ̂(q0, w) thuộc F.", size=26, color=GOLD, y=-3.35)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(1.8)
        self.play(FadeIn(packed), run_time=0.65)
        self.wait(7.5)
        self.play(FadeIn(r3), run_time=0.35)
        self.wait(6.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_dfa_acceptance.txt")
