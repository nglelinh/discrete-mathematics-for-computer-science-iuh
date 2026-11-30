"""Reel 9:16 — Thuật toán Warshall trên đồ thị 4 đỉnh (bài 05-04)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401  (config 1080x1920)
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, make_takeaway, swap_take,
)

# Graph from lesson 05-04: R = {(1,2),(2,3),(3,4),(4,2)}
N = 4
INIT = [
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1],
    [0, 1, 0, 0],
]
EXPECTED = [
    [0, 1, 1, 1],
    [0, 1, 1, 1],
    [0, 1, 1, 1],
    [0, 1, 1, 1],
]

R = 0.34
# Rectangle: 1 enters the cycle {2,3,4} at the top-left.
POS = {
    0: np.array([-3.40, 3.15, 0.0]),
    1: np.array([-0.55, 3.15, 0.0]),
    2: np.array([-0.55, 0.45, 0.0]),
    3: np.array([-3.40, 0.45, 0.0]),
}

# angles for opposing / diagonal arrows so they do not sit on top of each other
ANGLES = {
    (0, 1): 0.0,
    (1, 2): 0.0,
    (2, 3): 0.55,
    (3, 1): 0.62,
    (0, 2): -0.90,  # bow toward 2, avoid crossing 4→2
    (0, 3): 0.0,
    (3, 2): -0.55,
    (1, 3): -0.62,
}


def warshall_trace(M0):
    M = [row[:] for row in M0]
    steps = []  # (k, i, j, added:bool, M snapshot after this i,j)
    for k in range(N):
        for i in range(N):
            for j in range(N):
                added = False
                if (not M[i][j]) and M[i][k] and M[k][j]:
                    M[i][j] = 1
                    added = True
                steps.append((k, i, j, added, [r[:] for r in M]))
    return M, steps


FINAL, TRACE = warshall_trace(INIT)
assert FINAL == EXPECTED, FINAL
# New pairs in lesson order, per k
NEW_BY_K = {k: [] for k in range(N)}
for k, i, j, added, _ in TRACE:
    if added:
        NEW_BY_K[k].append((i, j))
assert NEW_BY_K[0] == []
assert NEW_BY_K[1] == [(0, 2), (3, 2)]          # (1,3), (4,3)
assert NEW_BY_K[2] == [(0, 3), (1, 3), (3, 3)]  # (1,4), (2,4), (4,4)
assert NEW_BY_K[3] == [(1, 1), (2, 1), (2, 2)]  # (2,2), (3,2), (3,3)


def node(idx):
    c = Circle(radius=R, color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3)
    lab = Text(str(idx + 1), font=TITLE_FONT, font_size=28, color=INK)
    g = VGroup(c, lab).move_to(POS[idx])
    return g


def edge_ends(a, b):
    p1, p2 = POS[a], POS[b]
    d = p2 - p1
    n = d / np.linalg.norm(d)
    return p1 + n * (R + 0.03), p2 - n * (R + 0.03)


def make_arrow(a, b, color=SOFT, width=3.5):
    if a == b:
        # outward self-loop: 1 left, 2 up, 3 right, 4 down
        outward = {
            0: LEFT,
            1: UP,
            2: RIGHT,
            3: DOWN,
        }[a]
        center = POS[a] + outward * (R + 0.28)
        # a small circular loop via CurvedArrow around a point offset from the node
        start = POS[a] + rotate_vector(outward, 0.7) * (R + 0.02)
        end = POS[a] + rotate_vector(outward, -0.7) * (R + 0.02)
        arr = CurvedArrow(start, end, angle=-2.2, color=color, tip_length=0.14)
        arr.set_stroke(color, width=width)
        return arr
    start, end = edge_ends(a, b)
    ang = ANGLES.get((a, b), 0.0)
    if abs(ang) < 1e-6:
        arr = Arrow(
            start, end, buff=0, color=color, stroke_width=width,
            max_tip_length_to_length_ratio=0.16, tip_length=0.15,
        )
    else:
        arr = CurvedArrow(start, end, angle=ang, color=color, tip_length=0.15)
        arr.set_stroke(color, width=width)
    return arr


def rotate_vector(v, ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0.0])


class WarshallClosure(Scene):
    def construct(self):
        m = Marks(self)
        bg = add_backdrop(self)

        title = make_title("Bay được tới đâu?")
        take = make_takeaway("Bốn thành phố, chỉ bốn chuyến bay thẳng.")
        self.play(FadeIn(title), FadeIn(take), run_time=0.55)
        m.add("title")

        # --- graph ---
        nodes = VGroup(*[node(i) for i in range(N)])
        init_edges = [(0, 1), (1, 2), (2, 3), (3, 1)]
        arrows = {}
        for a, b in init_edges:
            arrows[(a, b)] = make_arrow(a, b, color=SOFT)
        graph = VGroup(nodes, *arrows.values())

        def say(text, anims=(), hold=3.6, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 0.85)
            self.wait(0.5)

        # Hook (~3 s then the open questions)
        self.play(FadeIn(graph), run_time=0.7)
        self.wait(2.3)
        m.add("hook")

        say("Từ 1, quá cảnh bao nhiêu lần cũng được, có tới 4 không?",
            [Indicate(nodes[0], color=GOLD, scale_factor=1.08),
             Indicate(nodes[2], color=GOLD, scale_factor=1.08)],
            hold=3.8, mark="q1")

        say("Còn từ 4, có quay ngược về 1 không?",
            [Indicate(nodes[3], color=GOLD, scale_factor=1.08),
             Indicate(nodes[0], color=GOLD, scale_factor=1.08)],
            hold=3.8, mark="q2")

        # What's unknown / known
        say("Mình mới biết các chuyến thẳng. Các đường quá cảnh vẫn đang bỏ ngỏ.",
            [], hold=3.7, mark="unknown")

        # Matrix appears — known facts
        ox, oy = 1.25, 3.55
        cs, gap = 0.58, 0.07
        step = cs + gap

        def cell_center(i, j):
            return np.array([ox + (j + 0.5) * step, oy - (i + 0.5) * step, 0.0])

        cells, glyphs = [], []
        matrix = VGroup()
        # labels
        for j in range(N):
            lab = Text(str(j + 1), font=BODY_FONT, font_size=18, color=DIM)
            lab.move_to([ox + (j + 0.5) * step, oy + 0.28, 0])
            matrix.add(lab)
        for i in range(N):
            lab = Text(str(i + 1), font=BODY_FONT, font_size=18, color=DIM)
            lab.move_to([ox - 0.28, oy - (i + 0.5) * step, 0])
            matrix.add(lab)
        mtag = Text("W", font=TITLE_FONT, font_size=20, color=DIM)
        mtag.move_to([ox - 0.28, oy + 0.28, 0])
        matrix.add(mtag)

        for i in range(N):
            row_c, row_g = [], []
            for j in range(N):
                sq = Square(cs, color=DIM, stroke_width=1.8, fill_color=CELL, fill_opacity=1)
                sq.move_to(cell_center(i, j))
                ch = Text("0", font=BODY_FONT, font_size=22, color=DIM)
                ch.move_to(sq)
                ch.set_z_index(5)
                matrix.add(sq)
                row_c.append(sq)
                row_g.append(ch)
            cells.append(row_c)
            glyphs.append(row_g)

        W = [row[:] for row in INIT]
        glyph_layer = VGroup(*[glyphs[i][j] for i in range(N) for j in range(N)])
        glyph_layer.set_z_index(5)

        def put_digit(i, j, animate=False):
            val = W[i][j]
            col = GOLD if (val == 1 and (i, j) not in init_edges) else (INK if val else DIM)
            new = Text(str(val), font=BODY_FONT, font_size=22, color=col)
            new.move_to(cells[i][j].get_center())
            new.set_z_index(5)
            old = glyphs[i][j]
            if old in glyph_layer.submobjects:
                glyph_layer.remove(old)
            if animate:
                self.play(FadeOut(old), FadeIn(new),
                          cells[i][j].animate.set_stroke(GOLD, width=3),
                          run_time=0.4)
            else:
                self.remove(old)
                self.add(new)
            glyph_layer.add(new)
            glyphs[i][j] = new

        def refresh_matrix():
            for i in range(N):
                for j in range(N):
                    put_digit(i, j, animate=False)

        say("Ghi bốn chuyến thẳng vào ma trận: 1 là có mũi tên.",
            [FadeIn(matrix), FadeIn(glyph_layer)], hold=3.4, mark="matrix")

        # fill the four initial 1s, one visual group (all four together would be 4 changes;
        # do them as one simultaneous reveal — one sentence)
        fills = []
        for a, b in init_edges:
            W[a][b] = 1
            newg = Text("1", font=BODY_FONT, font_size=22, color=GOLD)
            newg.move_to(cells[a][b].get_center())
            newg.set_z_index(5)
            oldg = glyphs[a][b]
            if oldg in glyph_layer.submobjects:
                glyph_layer.remove(oldg)
            fills += [FadeOut(oldg), FadeIn(newg),
                      cells[a][b].animate.set_stroke(GOLD, width=2.6),
                      arrows[(a, b)].animate.set_color(GOLD)]
            glyph_layer.add(newg)
            glyphs[a][b] = newg
        say("Mỗi số 1 khớp đúng một chuyến bay thẳng trên hình.",
            fills, hold=3.8, mark="init1s")
        # settle edges back to soft so new gold edges will stand out later
        self.play(*[arrows[e].animate.set_color(SOFT).set_stroke(SOFT, width=3.5) for e in arrows],
                  *[cells[a][b].animate.set_stroke(SOFT, width=2.0) for a, b in init_edges],
                  *[glyphs[a][b].animate.set_color(INK) for a, b in init_edges],
                  run_time=0.4)

        # Method
        new_title = make_title("Thuật toán Warshall")
        say("Cho từng đỉnh k làm điểm quá cảnh, lần lượt từ 1 tới 4.",
            [ReplacementTransform(title, new_title)], hold=3.7, mark="method")
        title = new_title

        # k badge + new-pair tray in the lower visual band (above SAFE_BOTTOM)
        kbadge_box = RoundedRectangle(
            width=1.7, height=0.52, corner_radius=0.1,
            color=GOLD, fill_color=CELL, fill_opacity=0.95, stroke_width=2,
        )
        kbadge_lab = Text("k = ?", font=BODY_FONT, font_size=22, color=GOLD)
        kbadge = VGroup(kbadge_box, kbadge_lab).move_to([-2.0, -1.55, 0])
        tray_tag = Text("cặp mới", font=BODY_FONT, font_size=16, color=DIM)
        tray_tag.move_to([1.6, -1.15, 0])
        pair_row = VGroup().move_to([1.6, -1.65, 0])
        self.play(FadeIn(kbadge), FadeIn(tray_tag), run_time=0.4)

        def set_k(k):
            lab = Text(f"k = {k + 1}", font=BODY_FONT, font_size=22, color=GOLD)
            lab.move_to(kbadge_lab)
            self.play(kbadge_lab.animate.become(lab), run_time=0.35)
            # keep reference: become morphs in place

        col_box = [None]

        def around_col(k, color=GOLD):
            left = cells[0][k].get_left()[0]
            right = cells[0][k].get_right()[0]
            top = cells[0][k].get_top()[1]
            bot = cells[N - 1][k].get_bottom()[1]
            rec = Rectangle(
                width=right - left + 0.10,
                height=top - bot + 0.10,
                color=color, stroke_width=3, fill_opacity=0,
            )
            rec.move_to([(left + right) / 2, (top + bot) / 2, 0])
            return rec

        def highlight_col(k):
            box = around_col(k)
            if col_box[0] is None:
                self.play(Create(box), run_time=0.35)
            else:
                self.play(ReplacementTransform(col_box[0], box), run_time=0.35)
            col_box[0] = box

        def highlight_nodes(idxs, on=True):
            anims = []
            for i, nd in enumerate(nodes):
                if i in idxs and on:
                    anims.append(nd[0].animate.set_stroke(GOLD, width=5))
                else:
                    anims.append(nd[0].animate.set_stroke(SOFT, width=3))
            return anims

        def write_one(i, j):
            W[i][j] = 1
            put_digit(i, j, animate=True)

        def add_edge(i, j):
            arr = make_arrow(i, j, color=GOLD, width=4)
            arrows[(i, j)] = arr
            self.play(Create(arr), run_time=0.45)
            return arr

        def add_pair_chip(i, j):
            chip = Text(f"({i + 1},{j + 1})", font=BODY_FONT, font_size=20, color=GOLD)
            pair_row.add(chip)
            pair_row.arrange(RIGHT, buff=0.22).move_to([1.6, -1.65, 0])
            self.play(FadeIn(chip), run_time=0.3)

        def clear_pairs():
            if len(pair_row):
                old = list(pair_row.submobjects)
                self.play(*[FadeOut(x) for x in old], run_time=0.25)
                pair_row.remove(*old)

        def fly(i, k, j):
            """A token travels i → k → j to justify a new pair."""
            path_mobs = []
            # build a polyline along node centers, staying outside nodes
            pts = [POS[i], POS[k], POS[j]]
            dots = VMobject()
            dots.set_points_as_corners(pts)
            tok = Dot(POS[i], radius=0.09, color=GOLD)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(MoveAlongPath(tok, dots), run_time=1.15)
            self.play(FadeOut(tok), run_time=0.2)

        # ----- k = 1 -----
        set_k(0)
        say("Bắt đầu với k = 1: ai đã bay được vào 1?",
            highlight_nodes([0]) + [nodes[0][0].animate.set_stroke(GOLD, width=5)],
            hold=3.5, mark="k1")
        highlight_col(0)
        say("Cột 1 toàn 0: không có mũi tên nào đi vào 1.",
            [], hold=3.8)
        say("Không OR hàng nào. Ma trận giữ nguyên.",
            highlight_nodes([]), hold=3.4)

        # ----- k = 2 -----
        clear_pairs()
        set_k(1)
        highlight_col(1)
        say("Sang k = 2. Ai đã tới được 2? Hàng 1 và hàng 4.",
            highlight_nodes([0, 3, 1]), hold=3.7, mark="k2")
        say("Từ 2 chỉ đi tới 3. OR hàng 2 vào hàng 1 và hàng 4.",
            [cells[1][j].animate.set_stroke(GOLD, width=3.2) for j in range(N)],
            hold=3.6)

        # (1,3)
        fly(0, 1, 2)
        write_one(0, 2)
        add_edge(0, 2)
        add_pair_chip(0, 2)
        say("Thêm (1, 3): từ 1 qua 2 rồi tới 3.",
            [], hold=3.7, mark="add13")

        # (4,3)
        fly(3, 1, 2)
        write_one(3, 2)
        add_edge(3, 2)
        add_pair_chip(3, 2)
        say("Thêm (4, 3): từ 4 qua 2 rồi tới 3.",
            [], hold=3.7, mark="add43")

        # ----- k = 3 -----
        clear_pairs()
        set_k(2)
        highlight_col(2)
        say("Sang k = 3. Ba hàng 1, 2, 4 đã tới được 3.",
            highlight_nodes([0, 1, 3, 2]), hold=3.7, mark="k3")
        say("Từ 3 chỉ đi tới 4. OR hàng 3 vào ba hàng đó.",
            [cells[2][j].animate.set_stroke(GOLD, width=3.2) for j in range(N)],
            hold=3.5)

        fly(0, 2, 3)
        write_one(0, 3)
        add_edge(0, 3)
        add_pair_chip(0, 3)
        say("Thêm (1, 4): từ 1, quá cảnh 3, tới 4. Câu hỏi lúc nãy có câu trả lời.",
            [], hold=4.0, mark="add14")

        write_one(1, 3)
        add_edge(1, 3)
        add_pair_chip(1, 3)
        say("Thêm (2, 4).",
            [], hold=3.3, mark="add24")

        write_one(3, 3)
        add_edge(3, 3)
        add_pair_chip(3, 3)
        say("Thêm khuyên (4, 4): từ 4 đi một vòng qua 3 rồi về 4.",
            [], hold=3.8, mark="add44")

        # ----- k = 4 -----
        clear_pairs()
        set_k(3)
        highlight_col(3)
        say("Sang k = 4. Cả bốn hàng đều tới được 4.",
            highlight_nodes([0, 1, 2, 3]), hold=3.7, mark="k4")
        say("Từ 4 tới được 2, 3 và chính 4. OR hàng 4 vào mọi hàng.",
            [cells[3][j].animate.set_stroke(GOLD, width=3.2) for j in range(N)],
            hold=3.6)

        write_one(1, 1)
        add_edge(1, 1)
        add_pair_chip(1, 1)
        say("Thêm khuyên (2, 2).",
            [], hold=3.3, mark="add22")

        write_one(2, 1)
        add_edge(2, 1)
        add_pair_chip(2, 1)
        say("Thêm (3, 2).",
            [], hold=3.3, mark="add32")

        write_one(2, 2)
        add_edge(2, 2)
        add_pair_chip(2, 2)
        say("Thêm khuyên (3, 3). Xong bốn vòng k.",
            [], hold=3.6, mark="add33")

        # Result
        if col_box[0] is not None:
            self.play(FadeOut(col_box[0]), run_time=0.3)
            col_box[0] = None
        # highlight column 1 (still zeros) as the key observation — not a warning of error,
        # but a negative result: use WARN only on the empty column to show "cannot return"
        col0 = around_col(0, color=WARN)
        say("Cột 1 vẫn toàn 0: không có đường nào quay về 1.",
            highlight_nodes([0]) + [Create(col0)],
            hold=4.4, mark="col1")

        # gold cluster {2,3,4}
        say("Từ mọi đỉnh đều tới được cả cụm 2, 3, 4. Đó là bao đóng bắc cầu.",
            highlight_nodes([1, 2, 3]) + [FadeOut(col0)],
            hold=4.6, mark="result")

        # Puzzle — invite comments. Fade the 4→2 edge to warn as a hypothetical.
        e42 = arrows[(3, 1)]
        say("Đố bạn: nếu bỏ chuyến 4 tới 2, từ 1 còn tới 4 được không?",
            [e42.animate.set_color(WARN).set_stroke(WARN, width=4)],
            hold=4.8, mark="puzzle")
        say("Viết câu trả lời ở bình luận. Mình sẽ đọc hết.",
            [], hold=4.4, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_warshall.txt")


if __name__ == "__main__":
    M, steps = warshall_trace(INIT)
    print("final", M)
    for k, pairs in NEW_BY_K.items():
        print("k", k + 1, [(i + 1, j + 1) for i, j in pairs])
