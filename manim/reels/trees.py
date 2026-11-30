"""Reel 9:16 — Cây và đẳng thức E = V − 1 (bài 16-01)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

R = 0.34
POS = {
    1: np.array([0.00, 3.05, 0.0]),
    2: np.array([-1.60, 1.45, 0.0]),
    3: np.array([1.60, 1.45, 0.0]),
    4: np.array([-2.55, -0.20, 0.0]),
    5: np.array([-0.65, -0.20, 0.0]),
}
TREE = [(1, 2), (1, 3), (2, 4), (2, 5)]
EXTRA = (3, 5)  # chord → cycle 1-2-5-3-1


def ends(a, b):
    p1, p2 = POS[a], POS[b]
    d = p2 - p1
    n = d / np.linalg.norm(d)
    return p1 + n * (R + 0.04), p2 - n * (R + 0.04)


def make_edge(a, b, color=SOFT, width=4.0):
    s, e = ends(a, b)
    return Line(s, e, color=color, stroke_width=width)


def make_node(i):
    c = Circle(radius=R, color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3)
    lab = Text(str(i), font=TITLE_FONT, font_size=28, color=INK)
    return VGroup(c, lab).move_to(POS[i])


class WhatIsATree(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Đây có phải là cây?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 3.3)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        nodes = {i: make_node(i) for i in range(1, 6)}
        edges = {}
        for a, b in TREE + [EXTRA]:
            edges[(a, b)] = make_edge(a, b, color=SOFT)
        graph = VGroup(*nodes.values(), *edges.values())

        def place_count(label, val, x, color=INK):
            tag = Text(label, font=BODY_FONT, font_size=20, color=DIM)
            num = Text(str(val), font=TITLE_FONT, font_size=32, color=color)
            # keep num unparented — FadeTransform of a VGroup child can drop glyphs
            pair = VGroup(tag, num.copy()).arrange(RIGHT, buff=0.16)
            pair.move_to([x, -1.55, 0])
            tag.move_to(pair[0])
            num.move_to(pair[1])
            return tag, num

        vtag, vnum = place_count("V =", 5, -2.35)
        etag, enum = place_count("E =", 5, -0.15)
        check = Text("E ≠ V − 1", font=BODY_FONT, font_size=22, color=WARN)
        check.move_to([2.20, -1.55, 0])

        def num_swap(which, val, color=GOLD):
            nonlocal vnum, enum
            old = vnum if which == "v" else enum
            new = Text(str(val), font=TITLE_FONT, font_size=32, color=color)
            new.move_to(old)
            if which == "v":
                vnum = new
            else:
                enum = new
            return FadeTransform(old, new)

        def check_swap(text, color):
            nonlocal check
            new = Text(text, font=BODY_FONT, font_size=22, color=color)
            new.move_to(check)
            anim = FadeTransform(check, new)
            check = new
            return anim

        def paint_nodes(color=SOFT, width=3, only=None):
            anims = []
            for i, nd in nodes.items():
                if only is not None and i not in only:
                    continue
                if nd not in self.mobjects and all(nd is not m for m in self.mobjects):
                    # still allow if a parent group is on scene
                    pass
                anims.append(nd[0].animate.set_stroke(color, width=width))
            return anims

        def paint_edges(color=SOFT, width=4.0, which=None):
            anims = []
            keys = which if which is not None else list(edges)
            for k in keys:
                if k not in edges:
                    continue
                anims.append(edges[k].animate.set_color(color).set_stroke(color, width=width))
            return anims

        say("Năm ngôi nhà, năm con đường. Nhìn đã thấy một vòng.",
            [FadeIn(graph), FadeIn(vtag), FadeIn(vnum), FadeIn(etag), FadeIn(enum), FadeIn(check)],
            hold=4.2, mark="hook")

        cyc_anims = [edges[e].animate.set_color(WARN).set_stroke(WARN, width=5)
                     for e in [(1, 2), (2, 5), EXTRA, (1, 3)]]
        cyc_anims += [nodes[i][0].animate.set_stroke(WARN, width=5) for i in (1, 2, 5, 3)]
        say("Đi vòng 1, 2, 5, 3, rồi về 1. Có chu trình thì không phải cây.",
            cyc_anims, hold=4.6, mark="cycle")

        new_title = make_title("Cây: E = V − 1")
        say("Bỏ đúng một cạnh của vòng. Còn 4 cạnh, 5 đỉnh. E bằng V trừ 1.",
            [FadeOut(edges[EXTRA]),
             ReplacementTransform(title, new_title),
             num_swap("e", 4, GOLD),
             check_swap("E = V − 1", GOLD)]
            + paint_nodes(SOFT, 3, only=(1, 2, 3, 5))
            + paint_edges(SOFT, 4.0, which=TREE),
            hold=4.4, mark="tree")
        title = new_title
        self.remove(edges[EXTRA])

        say("Vẫn liên thông, không còn vòng. Đây mới là cây.",
            paint_nodes(GOLD, 5), hold=4.2)
        self.play(*paint_nodes(SOFT, 3), run_time=0.3)

        path_nodes = [4, 2, 1, 3]
        path_edges = [(2, 4), (1, 2), (1, 3)]
        say("Từ 4 tới 3: chỉ có một đường. Theo dõi viên bi vàng.",
            [nodes[i][0].animate.set_stroke(GOLD, width=5) for i in path_nodes]
            + paint_edges(GOLD, 5.0, which=path_edges),
            hold=3.6, mark="path")
        pts = [POS[i] for i in path_nodes]
        trail = VMobject().set_points_as_corners(pts)
        tok = Dot(POS[4], radius=0.10, color=GOLD)
        self.play(FadeIn(tok), run_time=0.2)
        self.play(MoveAlongPath(tok, trail), run_time=2.2)
        self.play(FadeOut(tok), run_time=0.2)
        say("Giữa mọi cặp đỉnh, đúng một đường đi đơn. Đó là đặc trưng của cây.",
            [], hold=4.4)

        self.play(
            *paint_nodes(SOFT, 3),
            *paint_edges(SOFT, 4.0, which=TREE),
            run_time=0.3,
        )

        edges[EXTRA] = make_edge(*EXTRA, color=WARN, width=5)
        say("Thêm lại cạnh 3–5. Ngay lập tức có đúng một chu trình.",
            [Create(edges[EXTRA]),
             num_swap("e", 5, WARN),
             check_swap("E ≠ V − 1", WARN)]
            + paint_edges(WARN, 5.0, which=[(1, 2), (2, 5), (1, 3)])
            + [nodes[i][0].animate.set_stroke(WARN, width=5) for i in (1, 2, 5, 3)],
            hold=4.6, mark="add")

        say("Cây cộng một cạnh thì ra đúng một vòng. Không còn là cây.",
            [], hold=4.0)

        say("Gỡ cạnh thừa đi, trở lại cây. E lại bằng V trừ 1.",
            [FadeOut(edges[EXTRA]),
             num_swap("e", 4, GOLD),
             check_swap("E = V − 1", GOLD)]
            + paint_nodes(SOFT, 3)
            + paint_edges(SOFT, 4.0, which=TREE),
            hold=4.0)
        self.remove(edges[EXTRA])

        say("Còn nếu xóa một cạnh của cây, chẳng hạn 1–3?",
            [edges[(1, 3)].animate.set_color(WARN).set_stroke(WARN, width=5),
             nodes[3][0].animate.set_stroke(WARN, width=5)],
            hold=3.8, mark="cut")
        say("Đỉnh 3 tách ra. Mất liên thông. Cây không chịu mất cạnh nào.",
            [FadeOut(edges[(1, 3)]),
             nodes[3].animate.shift(RIGHT * 0.55),
             num_swap("e", 3, WARN),
             check_swap("mất liên thông", WARN)],
            hold=4.6)
        self.remove(edges[(1, 3)])

        self.play(nodes[3].animate.shift(LEFT * 0.55), run_time=0.4)
        edges[(1, 3)] = make_edge(1, 3, color=GOLD, width=5)
        say("Gắn lại cạnh 1–3. Năm nhà lại thành một cây.",
            [Create(edges[(1, 3)]),
             nodes[3][0].animate.set_stroke(GOLD, width=5),
             num_swap("e", 4, GOLD),
             check_swap("E = V − 1", GOLD)],
            hold=4.0)
        self.play(
            *paint_nodes(SOFT, 3),
            *paint_edges(SOFT, 4.0, which=TREE),
            run_time=0.3,
        )

        leaves = (3, 4, 5)
        say("Ba đỉnh bậc 1: 3, 4 và 5. Đó là các lá.",
            [nodes[i][0].animate.set_stroke(GOLD, width=5) for i in leaves],
            hold=4.4, mark="leaves")
        say("Mọi cây có từ hai đỉnh trở lên đều có ít nhất hai lá.",
            [], hold=4.2)

        say("Ngắt lá 4 cùng cạnh nối của nó. Còn 4 đỉnh, 3 cạnh — vẫn là cây.",
            [FadeOut(nodes[4]), FadeOut(edges[(2, 4)]),
             num_swap("v", 4, GOLD),
             num_swap("e", 3, GOLD)],
            hold=4.8, mark="prune")
        self.remove(nodes[4], edges[(2, 4)])

        root_tag = Text("gốc", font=BODY_FONT, font_size=18, color=GOLD)
        root_tag.next_to(nodes[1], UP, buff=0.12)
        say("Chọn 1 làm gốc. Mỗi nhà còn lại có đúng một đường từ gốc — như thư mục.",
            [nodes[1][0].animate.set_stroke(GOLD, width=5), FadeIn(root_tag)],
            hold=4.8, mark="root")

        say("Ba cách nói cùng một điều: liên thông không vòng, E bằng V trừ 1, và đúng một đường đi.",
            paint_nodes(GOLD, 4, only=(1, 2, 3, 5)),
            hold=5.0, mark="recap")

        say("Đố bạn: sáu đỉnh, sáu cạnh, vẫn liên thông. Đây có phải là cây?",
            [], hold=5.2, mark="puzzle")
        say("Viết câu trả lời ở bình luận. Mình sẽ đọc hết.",
            [], hold=4.4, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_trees.txt")
