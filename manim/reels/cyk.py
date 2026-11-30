"""Reel 9:16 — Thuật toán CYK điền bảng cho chuỗi aabb (bài 19-11)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

W = "aabb"
N = 4
# Binary and terminal productions (CNF, a^n b^n, n >= 1)
BIN = {("A", "B"): "S", ("A", "X"): "S", ("S", "B"): "X"}
TERM = {"a": "A", "b": "B"}


def cyk_table(word):
    n = len(word)
    T = [[set() for _ in range(n)] for _ in range(n)]
    for i, ch in enumerate(word):
        if ch in TERM:
            T[i][i].add(TERM[ch])
    for L in range(2, n + 1):
        for i in range(0, n - L + 1):
            j = i + L - 1
            for k in range(i, j):
                for A in T[i][k]:
                    for B in T[k + 1][j]:
                        if (A, B) in BIN:
                            T[i][j].add(BIN[(A, B)])
    return T


TABLE = cyk_table(W)
assert TABLE[0][0] == {"A"} and TABLE[1][1] == {"A"}
assert TABLE[2][2] == {"B"} and TABLE[3][3] == {"B"}
assert TABLE[0][1] == set() and TABLE[1][2] == {"S"} and TABLE[2][3] == set()
assert TABLE[0][2] == set() and TABLE[1][3] == {"X"}
assert TABLE[0][3] == {"S"}, TABLE


def fmt(s):
    if not s:
        return "∅"
    return "{" + ", ".join(sorted(s)) + "}"


class CykAabb(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("aabb thuộc văn phạm chứ?")
        take = None

        def say(text, anims=(), hold=3.7, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 1.65)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # ----- string aabb -----
        letters = VGroup()
        letter_ch = []
        step = 1.08
        letter_y = -1.42
        for i, ch in enumerate(W):
            lab = Text(ch, font=TITLE_FONT, font_size=36, color=INK)
            idx = Text(str(i + 1), font=BODY_FONT, font_size=16, color=DIM)
            g = VGroup(lab, idx)
            idx.next_to(lab, DOWN, buff=0.08)
            g.move_to([ -1.5 * step + i * step, letter_y, 0])
            letters.add(g)
            letter_ch.append(lab)
        brace_note = Text("w = a a b b", font=BODY_FONT, font_size=18, color=DIM)
        brace_note.move_to([0, letter_y - 0.72, 0])

        say("Chuỗi a a b b trông giống a mũ n b mũ n. Nhưng máy không được đoán, phải kiểm tra từng đoạn.",
            [FadeIn(letters), FadeIn(brace_note)],
            hold=4.8, mark="hook")

        say("Câu hỏi: aabb có thuộc văn phạm không? Nếu cứ viết dẫn xuất thì dễ bị vòng lặp.",
            [letter_ch[0].animate.set_color(GOLD),
             letter_ch[1].animate.set_color(GOLD),
             letter_ch[2].animate.set_color(GOLD),
             letter_ch[3].animate.set_color(GOLD)],
            hold=4.8, mark="q1")
        self.play(*[c.animate.set_color(INK) for c in letter_ch], run_time=0.3)

        # ----- grammar panel (left, in the visual band) -----
        rule_lines = [
            ("S → AB | AX", GOLD),
            ("X → SB", SOFT),
            ("A → a    B → b", SOFT),
        ]
        rules = VGroup()
        rule_m = []
        for txt, col in rule_lines:
            tm = Text(txt, font=BODY_FONT, font_size=20, color=col)
            rules.add(tm)
            rule_m.append(tm)
        rules.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        rbox = RoundedRectangle(
            width=2.55, height=1.55, corner_radius=0.12,
            color=SOFT, fill_color=CELL, fill_opacity=0.92, stroke_width=1.6,
        )
        panel = VGroup(rbox, rules)
        rules.move_to(rbox.get_center())
        panel.move_to([-3.15, 3.55, 0])
        ptag = Text("CNF", font=BODY_FONT, font_size=14, color=DIM)
        ptag.next_to(rbox, UP, buff=0.08)

        new_title = make_title("Thuật toán CYK")
        say("Văn phạm đã ở dạng chuẩn Chomsky: luật kết thúc A tới a, B tới b, và luật hai vế A tới BC.",
            [ReplacementTransform(title, new_title), FadeIn(panel), FadeIn(ptag)],
            hold=5.0, mark="grammar")
        title = new_title

        # ----- triangular table -----
        cs_w, cs_h, gap = 0.98, 0.70, 0.10
        base_y = -0.42
        dy = 1.14

        def cell_pos(i, j):
            L = j - i  # 0 = length 1
            count = N - L
            total = count * (cs_w + gap)
            x = -total / 2 + (i + 0.5) * (cs_w + gap)
            y = base_y + L * dy
            return np.array([x, y, 0.0])

        cells = {}
        labs = {}
        layer = VGroup()
        lab_layer = VGroup()
        for i in range(N):
            for j in range(i, N):
                box = RoundedRectangle(
                    width=cs_w, height=cs_h, corner_radius=0.08,
                    color=DIM, fill_color=CELL, fill_opacity=1, stroke_width=1.8,
                )
                box.move_to(cell_pos(i, j))
                # span tag like 1–1, hidden until filled? small, always show
                span = Text(f"{i + 1}–{j + 1}", font=BODY_FONT, font_size=12, color=DIM)
                span.move_to(box.get_center() + UP * (cs_h / 2 - 0.14))
                lab = Text("", font=BODY_FONT, font_size=24, color=INK)
                lab.move_to(box.get_center() + DOWN * 0.06)
                lab.set_z_index(5)
                span.set_z_index(5)
                cells[(i, j)] = box
                labs[(i, j)] = lab
                layer.add(box, span)
                lab_layer.add(lab)

        # hide longer cells initially? We'll fade the whole triangle in dim, then fill bottom first.
        say("Dựng bảng tam giác: mỗi ô là một đoạn con của chuỗi, ô đỉnh là cả aabb.",
            [FadeIn(layer), FadeIn(lab_layer)],
            hold=4.8, mark="table")

        def prep_write(i, j, text, color=GOLD):
            new = Text(text, font=BODY_FONT, font_size=24 if text != "∅" else 26, color=color)
            new.move_to(cells[(i, j)].get_center() + DOWN * 0.06)
            new.set_z_index(5)
            old = labs[(i, j)]
            labs[(i, j)] = new
            anims = [FadeOut(old), FadeIn(new),
                     cells[(i, j)].animate.set_stroke(DIM if text == "∅" else color, width=2.2 if text == "∅" else 3)]
            return anims

        def flash_span(i, j):
            anims = []
            for k, ch in enumerate(letter_ch):
                anims.append(ch.animate.set_color(GOLD if i <= k <= j else INK))
            return anims

        def clear_span():
            return [c.animate.set_color(INK) for c in letter_ch]

        def flash_rule(idx):
            return [rule_m[idx].animate.set_color(GOLD)]

        def dim_rules():
            return [
                rule_m[0].animate.set_color(GOLD),  # S stays gold as main
                rule_m[1].animate.set_color(SOFT),
                rule_m[2].animate.set_color(SOFT),
            ]

        # ----- length 1 -----
        say("Hàng đáy, độ dài 1: đọc từng ký tự bằng luật kết thúc.",
            flash_span(0, 3) + flash_rule(2),
            hold=4.6, mark="len1")

        say("Hai chữ a, mỗi chữ cho một A.",
            prep_write(0, 0, "A", color=INK) + prep_write(1, 1, "A", color=INK),
            hold=4.0)
        say("Hai chữ b, mỗi chữ cho một B. Xong hàng ký tự đơn.",
            prep_write(2, 2, "B", color=INK) + prep_write(3, 3, "B", color=INK),
            hold=4.0, mark="len1done")
        self.play(*clear_span(), *dim_rules(), run_time=0.3)

        # ----- method + length 2 -----
        say("Đoạn dài hơn: thử mọi chỗ cắt, lấy ô trái nhân ô phải, xem có luật A tới BC không.",
            [], hold=5.2, mark="method")

        # T[1,2] i=0,j=1  AA, empty
        say("Đoạn a a: A nhân A thành A A. Không có luật nào sinh A A, nên ô rỗng.",
            flash_span(0, 1) + prep_write(0, 1, "∅", color=DIM),
            hold=4.8, mark="t12")
        self.play(*clear_span(), run_time=0.25)

        # T[2,3] i=1,j=2  AB -> S
        say("Đoạn a b: A nhân B thành A B. Có luật S tới A B, viết S vào ô.",
            flash_span(1, 2) + flash_rule(0) + prep_write(1, 2, "S", color=GOLD),
            hold=5.0, mark="t23")
        self.play(*clear_span(), *dim_rules(), run_time=0.25)

        # T[3,4] i=2,j=3  BB empty
        say("Đoạn b b: B nhân B, không có luật, ô rỗng.",
            flash_span(2, 3) + prep_write(2, 3, "∅", color=DIM),
            hold=4.6, mark="t34")
        self.play(*clear_span(), run_time=0.25)

        # ----- length 3 -----
        say("Độ dài 3: mỗi ô có hai cách cắt. Thử lần lượt.",
            [], hold=4.6, mark="len3")

        # T[1,3] i=0,j=2 : cut 0|1-2 = A×S = AS no; cut 0-1|2 = ∅×B
        say("Đoạn a a b. Cắt sau ký tự 1: A nhân S, không có luật A S.",
            flash_span(0, 2),
            hold=4.8, mark="t13a")
        say("Cắt sau ký tự 2: ô rỗng nhân B, vẫn rỗng.",
            prep_write(0, 2, "∅", color=DIM), hold=4.6, mark="t13b")
        self.play(*clear_span(), run_time=0.25)

        # T[2,4] i=1,j=3 : cut 1|2-3 = A×∅; cut 1-2|3 = S×B = SB -> X
        say("Đoạn a b b. Cắt sau a: A nhân ô rỗng, chưa được.",
            flash_span(1, 3),
            hold=4.6, mark="t24a")
        say("Cắt trước b cuối: S nhân B thành S B. Có luật X tới S B, viết X.",
            flash_rule(1) + prep_write(1, 3, "X", color=GOLD),
            hold=5.0, mark="t24b")
        self.play(*clear_span(), *dim_rules(), run_time=0.25)

        # ----- length 4 -----
        say("Ô đỉnh, cả chuỗi. Ba cách cắt. Chỉ cần một cách cho ra S là đủ.",
            flash_span(0, 3),
            hold=4.8, mark="len4")

        say("Cắt giữa: ô rỗng nhân ô rỗng. Cắt trước b cuối: ô rỗng nhân B. Cả hai đều không ra S.",
            [], hold=5.0, mark="t14fail")

        say("Cắt sau a đầu: A nhân X thành A X. Có luật S tới A X, viết S lên đỉnh.",
            flash_rule(0) + prep_write(0, 3, "S", color=GOLD),
            hold=5.0, mark="t14win")

        # result
        say("S nằm ở ô đỉnh, vậy aabb thuộc ngôn ngữ. Không cần quay lui, chỉ tra bảng.",
            [cells[(0, 3)].animate.set_stroke(GOLD, width=5)],
            hold=5.2, mark="result")

        # tiny walk-back reminder (same frame)
        say("Đường vừa dùng: S tới A X, X tới S B, S tới A B. Đúng a a b b.",
            [labs[(0, 3)].animate.set_color(GOLD),
             labs[(1, 3)].animate.set_color(GOLD),
             labs[(1, 2)].animate.set_color(GOLD)],
            hold=5.0, mark="walk")
        self.play(*clear_span(), *dim_rules(), run_time=0.3)

        # puzzle
        new2 = Text("b", font=TITLE_FONT, font_size=36, color=WARN)
        new2.move_to(letter_ch[1])
        new3 = Text("a", font=TITLE_FONT, font_size=36, color=WARN)
        new3.move_to(letter_ch[2])
        neww = Text("w = a b a b", font=BODY_FONT, font_size=18, color=WARN)
        neww.move_to(brace_note)
        say("Đố bạn: nếu chuỗi là a b a b, ô đỉnh còn S không?",
            [FadeTransform(letter_ch[1], new2),
             FadeTransform(letter_ch[2], new3),
             FadeTransform(brace_note, neww)],
            hold=5.2, mark="puzzle")
        letter_ch[1], letter_ch[2], brace_note = new2, new3, neww
        say("Viết câu trả lời ở bình luận. Mình sẽ đọc hết.",
            [], hold=4.8, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_cyk.txt")


if __name__ == "__main__":
    T = cyk_table(W)
    for i in range(N):
        row = []
        for j in range(N):
            row.append(fmt(T[i][j]) if j >= i else ".")
        print(i, row)
