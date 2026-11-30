"""Reel 9:16 — NFA nhận chuỗi kết thúc bằng 01: tập trạng thái chạy song song (bài 18-03)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *

EDGE_C = "#8a8d93"
R = 0.62
SY = 1.15
SP = {"q0": np.array([-2.35, SY, 0]), "q1": np.array([0.10, SY, 0]), "q2": np.array([2.55, SY, 0])}
DELTA = {("q0", "0"): ["q0", "q1"], ("q0", "1"): ["q0"], ("q1", "1"): ["q2"]}
FINAL = {"q2"}


def step(S, a):
    out = []
    for q in ["q0", "q1", "q2"]:
        if q in S:
            for r in DELTA.get((q, a), []):
                if r not in out:
                    out.append(r)
    return sorted(out)


def run(w):
    S = ["q0"]
    tr = [S]
    for a in w:
        S = step(S, a)
        tr.append(S)
    return tr


assert run("001") == [["q0"], ["q0", "q1"], ["q0", "q1"], ["q0", "q2"]]
assert run("010") == [["q0"], ["q0", "q1"], ["q0", "q2"], ["q0", "q1"]]


def sset(S):
    return "{" + ", ".join(S) + "}" if S else "∅"


def make_state(name, final=False):
    p = SP[name]
    body = Circle(radius=R, color=WHITE, fill_color=CELL, fill_opacity=1, stroke_width=3).move_to(p)
    g = VGroup(body)
    inner = None
    if final:
        inner = Circle(radius=R - 0.11, color=WHITE, stroke_width=3).move_to(p)
        g.add(inner)
    lab = Text(name, font=FONT, font_size=28, color=WHITE).move_to(p)
    g.add(lab)
    g.body, g.inner = body, inner
    return g


class NfaAcceptance(Scene):
    def construct(self):
        m = Marks(self)
        title = cap("NFA: kết thúc bằng 01?", 38, GOLD)
        self.play(FadeIn(title), run_time=0.55)
        m.add("title")
        hook = para(
            "NFA được phép đoán. Gặp chỗ rẽ, nó tách thành\n"
            "nhiều bản sao chạy song song. Chỉ cần một bản tới đích.",
            size=24, color=DIM, y=5.35,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(6.0)
        self.play(FadeOut(hook), run_time=0.3)

        st = {q: make_state(q, final=(q in FINAL)) for q in ["q0", "q1", "q2"]}
        c0 = SP["q0"]
        loop = CurvedArrow(c0 + np.array([-0.30, R - 0.02, 0]), c0 + np.array([0.30, R - 0.02, 0]),
                           angle=-1.40 * PI, color=EDGE_C, stroke_width=4, tip_length=0.18)
        loop_l = Text("0, 1", font=FONT, font_size=24, color=WHITE).move_to(c0 + np.array([0, R + 0.78, 0]))
        a01 = Arrow(SP["q0"], SP["q1"], buff=R, color=EDGE_C, stroke_width=4, tip_length=0.22, max_tip_length_to_length_ratio=0.3)
        a01_l = Text("0", font=FONT, font_size=26, color=WHITE).next_to(a01, UP, buff=0.10)
        a12 = Arrow(SP["q1"], SP["q2"], buff=R, color=EDGE_C, stroke_width=4, tip_length=0.22, max_tip_length_to_length_ratio=0.3)
        a12_l = Text("1", font=FONT, font_size=26, color=WHITE).next_to(a12, UP, buff=0.10)
        sa = Arrow(c0 + LEFT * (R + 0.85), c0 + LEFT * R, buff=0, color=WHITE, stroke_width=4, tip_length=0.2,
                   max_tip_length_to_length_ratio=0.4)
        self.play(*[FadeIn(st[q]) for q in st], FadeIn(sa), run_time=0.6)
        self.play(Create(loop), FadeIn(loop_l), Create(a01), FadeIn(a01_l), Create(a12), FadeIn(a12_l), run_time=0.8)

        paths = {
            ("q0", "0", "q0"): loop, ("q0", "1", "q0"): loop,
            ("q0", "0", "q1"): Line(a01.get_start(), a01.get_end()),
            ("q1", "1", "q2"): Line(a12.get_start(), a12.get_end()),
        }
        hl_edge = {("q0", "0", "q0"): (loop, loop_l), ("q0", "1", "q0"): (loop, loop_l),
                   ("q0", "0", "q1"): (a01, a01_l), ("q1", "1", "q2"): (a12, a12_l)}

        cap_m = [None]

        def show_cap(text, color=GOLD, y=-4.95, size=22):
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

        show_cap("q0 đọc 0 có HAI lựa chọn: ở lại q0, hoặc đoán\n“đây là số 0 áp chót” và sang q1.", color=WHITE)
        self.play(Indicate(a01_l, color=GOLD, scale_factor=1.6), Indicate(loop_l, color=GOLD, scale_factor=1.3), run_time=0.8)
        self.wait(6.0)
        show_cap("q1 đọc 0, hay q2 đọc bất kỳ: không có mũi tên.\nBản sao ở đó chết.", color=WHITE)
        self.wait(6.0)
        show_cap("Vòng đôi q2 là đích. Đoán đúng thì đọc 0 rồi 1 là tới q2.", color=GOLD)
        self.wait(5.5)
        clear_cap()

        def set_active(S, rt=0.3):
            anims = []
            for q, g in st.items():
                on = q in S
                col, wdt = (GOLD, 6) if on else (WHITE, 3)
                anims.append(g.body.animate.set_stroke(col, width=wdt))
                if g.inner is not None:
                    anims.append(g.inner.animate.set_stroke(col, width=wdt - 1))
            self.play(*anims, run_time=rt)

        s_lab = [Text("S = {q0}", font=FONT, font_size=30, color=GOLD).move_to([0, -0.55, 0])]

        def set_slab(S, color=GOLD):
            new = Text(f"S = {sset(S)}", font=FONT, font_size=30, color=color).move_to([0, -0.55, 0])
            self.play(Transform(s_lab[0], new), run_time=0.3)

        def make_tape(w, y=4.45):
            cells = VGroup()
            for ch in w:
                sq = Square(0.72, color=DIM, stroke_width=3, fill_color=CELL, fill_opacity=1)
                cells.add(VGroup(sq, Text(ch, font=FONT, font_size=36, color=WHITE)))
            cells.arrange(RIGHT, buff=0.08).move_to([0, y, 0])
            return cells

        def run_word(w, mark_key, hold_step, hold_end):
            tape = make_tape(w)
            tag = Text("băng nhập", font=FONT, font_size=18, color=DIM).next_to(tape, UP, buff=0.12)
            self.play(FadeIn(tape), FadeIn(tag), run_time=0.4)
            S = ["q0"]
            set_active(S)
            s_lab[0] = Text("S = {q0}", font=FONT, font_size=30, color=GOLD).move_to([0, -0.55, 0])
            self.play(FadeIn(s_lab[0]), run_time=0.3)
            log_lines = ["bắt đầu:  {q0}"]
            hist = [None]

            def refresh_hist():
                grp = VGroup(*[
                    Text(s, font=FONT, font_size=22, color=DIM if i == 0 else WHITE)
                    for i, s in enumerate(log_lines)
                ])
                grp.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, -1.70, 0])
                if hist[0] is None:
                    self.play(FadeIn(grp), run_time=0.3)
                else:
                    self.play(ReplacementTransform(hist[0], grp), run_time=0.3)
                hist[0] = grp

            refresh_hist()
            show_cap("Bắt đầu với một bản sao ở q0.", color=WHITE)
            self.wait(3.4)
            cursor = None
            for i, a in enumerate(w):
                ring = SurroundingRectangle(tape[i], color=GOLD, buff=0.06, stroke_width=4)
                if cursor is None:
                    self.play(Create(ring), run_time=0.25)
                    cursor = ring
                else:
                    self.play(Transform(cursor, ring), run_time=0.3)
                moves, dead = [], []
                for q in S:
                    tg = DELTA.get((q, a), [])
                    if not tg:
                        dead.append(q)
                    for r in tg:
                        moves.append((q, r))
                desc = "; ".join([f"{q}→{r}" for q, r in moves])
                show_cap(f"Đọc {a}: mỗi bản sao đi theo mọi mũi tên nhãn {a}.", color=WHITE)
                self.wait(0.8)
                # highlight edges + dots
                hl = []
                for q, r in moves:
                    e, l = hl_edge[(q, a, r)]
                    hl += [e.animate.set_color(GOLD), l.animate.set_color(GOLD)]
                if hl:
                    self.play(*hl, run_time=0.25)
                dots = []
                anims = []
                for q, r in moves:
                    pth = paths[(q, a, r)]
                    d = Dot(color=GOLD, radius=0.12).move_to(pth.point_from_proportion(0))
                    self.add(d)
                    dots.append(d)
                    anims.append(MoveAlongPath(d, pth))
                if anims:
                    self.play(*anims, run_time=1.1)
                xs = []
                for q in dead:
                    x = Cross(st[q].body, stroke_color=RED, stroke_width=6, scale_factor=0.6)
                    xs.append(x)
                if xs:
                    self.play(*[Create(x) for x in xs], run_time=0.35)
                    show_cap("Bản sao ở " + ", ".join(dead) + f" không có mũi tên nhãn {a}: chết.", color=RED)
                    self.wait(1.6)
                    self.play(*[FadeOut(x) for x in xs], run_time=0.25)
                for d in dots:
                    self.remove(d)
                un = []
                for q, r in moves:
                    e, l = hl_edge[(q, a, r)]
                    un += [e.animate.set_color(EDGE_C), l.animate.set_color(WHITE)]
                if un:
                    self.play(*un, run_time=0.2)
                S = step(S, a)
                set_active(S)
                set_slab(S)
                log_lines.append(f"đọc {a}:  {sset(S)}")
                refresh_hist()
                show_cap(f"Gộp lại (hợp): S = {sset(S)}" + (f"   ({desc})" if desc else ""), color=GOLD)
                self.wait(hold_step)
            self.play(FadeOut(cursor), run_time=0.2)
            ok = any(q in FINAL for q in S)
            if ok:
                show_cap(f"Hết chuỗi: S = {sset(S)} có q2 ∈ F.  CHẤP NHẬN.", color=GREEN)
                banner = Text("CHẤP NHẬN", font=FONT, font_size=40, color=GREEN)
            else:
                show_cap(f"Hết chuỗi: S = {sset(S)} không có q2.  TỪ CHỐI.", color=RED)
                banner = Text("TỪ CHỐI", font=FONT, font_size=40, color=RED)
            banner.move_to([0, -3.85, 0])
            self.play(FadeIn(banner), run_time=0.35)
            m.add(mark_key)
            self.wait(hold_end)
            return tape, tag, hist[0], banner, s_lab[0]

        machine = [st["q0"], st["q1"], st["q2"], loop, loop_l, a01, a01_l, a12, a12_l, sa]

        def clear_run():
            clear_cap()
            wipe(self, keep=(title, *machine), rt=0.4)

        title = swap_cap(self, title, cap("Chạy tay: 001", 36, GOLD))
        m.add("run_001")
        run_word("001", "accept", hold_step=8.0, hold_end=8.0)
        clear_run()
        set_active([])

        title = swap_cap(self, title, cap("Chạy tay: 010", 36, GOLD))
        m.add("run_010")
        run_word("010", "reject", hold_step=7.4, hold_end=5.2)
        show_cap("Đã từng chạm q2 sau 01, nhưng chữ 0 cuối làm bản sao đó chết.\nNFA chỉ xét tập S ở cuối chuỗi.", color=GOLD)
        self.wait(7.5)
        clear_run()

        # recap
        wipe(self, keep=(title,), rt=0.4)
        title = swap_cap(self, title, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("NFA chạy như nhiều bản sao song song.", size=26, color=DIM, y=3.55)
        lines = [
            ("δ", "Q × Σ → tập con của Q"),
            ("Mỗi ký tự", "mọi bản sao đi mọi mũi tên đúng nhãn"),
            ("Không có mũi tên", "bản sao đó chết"),
            ("Trạng thái", "là cả một tập S"),
            ("Chấp nhận", "S cuối có ít nhất một trạng thái thuộc F"),
            ("Sức mạnh", "NFA ≡ DFA (dựng tập con, bài 18.5)"),
        ]
        col_n = VGroup(*[Text(a, font=FONT, font_size=22, color=GOLD) for a, _ in lines])
        col_d = VGroup(*[Text(b, font=FONT, font_size=20, color=WHITE) for _, b in lines])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.27)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.27)
        for a, b in zip(col_n, col_d):
            b.set_y(a.get_y())
        col_n.set_x(-3.55, direction=LEFT)
        col_d.set_x(-0.95, direction=LEFT)
        packed = VGroup(col_n, col_d).move_to([0, 0.45, 0])
        r3 = para("w được nhận ⇔ δ̂({q0}, w) ∩ F ≠ ∅", size=26, color=GOLD, y=-3.55)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(1.6)
        self.play(FadeIn(packed), run_time=0.65)
        self.wait(9.2)
        self.play(FadeIn(r3), run_time=0.35)
        self.wait(6.0)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_nfa_acceptance.txt")
