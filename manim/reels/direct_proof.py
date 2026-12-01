"""Reel 9:16 — Chứng minh trực tiếp: n chẵn ⇒ n² chẵn (bài 03-01)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5
N = 6
K = 3
SIZE = 0.52
GAP = 0.10
# grid top-left origin, centered
SPAN = N * SIZE + (N - 1) * GAP
OX = -SPAN / 2 + SIZE / 2
OY = 3.15


def cell_pos(i, j):
    # i row from top, j col from left
    x = OX + j * (SIZE + GAP)
    y = OY - i * (SIZE + GAP)
    return [x, y, 0]


def square(pos, color=SOFT, fill=CELL):
    b = RoundedRectangle(
        width=SIZE, height=SIZE, corner_radius=0.06,
        color=color, fill_color=fill, fill_opacity=1, stroke_width=1.6,
    )
    b.move_to(pos)
    return b


class EvenSquare(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Bình phương số chẵn")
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

        # hook: n and n^2 numbers
        nbox = RoundedRectangle(width=2.4, height=1.15, corner_radius=0.12,
                                color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
        nbox.move_to([-1.9, 4.35, 0])
        nlab = Text("n = 6", font=BODY_FONT, font_size=26, color=INK)
        nlab.move_to(nbox)
        sbox = nbox.copy().move_to([1.9, 4.35, 0])
        slab = Text("n² = 36", font=BODY_FONT, font_size=26, color=INK)
        slab.move_to(sbox)
        q = Text("Cũng chẵn — trùng hợp?", font=BODY_FONT, font_size=20, color=DIM)
        q.move_to([0, 3.40, 0])
        say("Sáu là số chẵn. Bình phương ra ba mươi sáu, cũng chẵn. Trùng hợp, hay luôn đúng?",
            [FadeIn(nbox), FadeIn(nlab), FadeIn(sbox), FadeIn(slab), FadeIn(q)],
            hold=5.0, mark="hook")

        t2 = make_title("Chẵn nghĩa là gì?")
        # a row of 6 cells, grouped in 3 pairs, below the n boxes: reuse later as first row of grid
        row0 = [square(cell_pos(0, j)) for j in range(N)]
        say("Đừng đoán kết quả. Mở định nghĩa: số chẵn là hai nhân k. Sáu bằng hai nhân ba.",
            [ReplacementTransform(title, t2), FadeOut(q)]
            + [FadeIn(c) for c in row0],
            hold=5.0, mark="def")
        title = t2

        # color pairs in the first row + k labels
        pair_anims = []
        pair_labs = []
        for p in range(K):
            c1, c2 = row0[2 * p], row0[2 * p + 1]
            pair_anims += [c1.animate.set_stroke(GOLD, 2.0), c2.animate.set_stroke(GOLD, 2.0)]
            lab = Text("k", font=BODY_FONT, font_size=14, color=GOLD)
            mid = (c1.get_center() + c2.get_center()) / 2
            lab.move_to([mid[0], mid[1] + 0.42, 0])
            pair_labs.append(lab)
            pair_anims.append(FadeIn(lab))
        kban = Text("n = 2k,    k = 3", font=BODY_FONT, font_size=22, color=GOLD)
        kban.move_to([0, -1.85, 0])
        say("Ba cặp. Mỗi cặp là một đơn vị k. n bằng 2k, với k bằng 3.",
            pair_anims + [FadeIn(kban)], hold=4.8, mark="pairs")

        t3 = make_title("Dựng hình vuông")
        # fade hook number boxes up? keep them. Build remaining 5 rows
        rest = []
        for i in range(1, N):
            rest.extend([square(cell_pos(i, j)) for j in range(N)])
        say("Bình phương là hình vuông 6 nhân 6. Ba mươi sáu ô, xếp thành lưới.",
            [ReplacementTransform(title, t3), FadeOut(VGroup(*pair_labs)),
             FadeOut(nbox), FadeOut(nlab), FadeOut(sbox), FadeOut(slab)]
            + [FadeIn(c) for c in rest]
            + [c.animate.set_stroke(SOFT, 1.6) for c in row0],
            hold=4.8, mark="grid")
        title = t3
        cells = row0 + rest  # row-major

        # group as 3 vertical stripes of width 2
        t4 = make_title("Gom từng cặp cột")
        stripes = []
        for p in range(K):
            left = cell_pos(0, 2 * p)
            right = cell_pos(N - 1, 2 * p + 1)
            cx = (left[0] + right[0]) / 2
            cy = (left[1] + right[1]) / 2
            w = 2 * SIZE + GAP + 0.10
            h = SPAN + 0.12
            r = RoundedRectangle(width=w, height=h, corner_radius=0.08,
                                 color=GOLD, fill_color=GOLD, fill_opacity=0.10, stroke_width=2.0)
            r.move_to([cx, cy, 0])
            stripes.append(r)
        say("Gom từng hai cột một. Ba dải, mỗi dải rộng 2. Số ô mỗi dải là 6 nhân 2, bằng 12 — chẵn.",
            [ReplacementTransform(title, t4)] + [FadeIn(s) for s in stripes],
            hold=5.4, mark="stripes")
        title = t4

        t_tiles = make_title("Chín ô 2 nhân 2")
        tiles = []
        for r in range(K):
            for c in range(K):
                tl = cell_pos(2 * r, 2 * c)
                br = cell_pos(2 * r + 1, 2 * c + 1)
                cx = (tl[0] + br[0]) / 2
                cy = (tl[1] + br[1]) / 2
                w = 2 * SIZE + GAP + 0.08
                h = 2 * SIZE + GAP + 0.08
                box = RoundedRectangle(width=w, height=h, corner_radius=0.08,
                                       color=GOLD, fill_opacity=0, stroke_width=2.0)
                box.move_to([cx, cy, 0])
                tiles.append(box)
        say("Hay gom 2 nhân 2: chín ô vuông, mỗi ô bốn viên. Tổng 4k bình phương — vẫn chẵn.",
            [ReplacementTransform(title, t_tiles)]
            + [FadeOut(s) for s in stripes]
            + [FadeIn(box) for box in tiles],
            hold=5.2, mark="tiles")
        title = t_tiles

        t5 = make_title("Viết ra công thức")
        f1 = Text("(2k)²  =  4k²", font=BODY_FONT, font_size=26, color=INK)
        f1.move_to(kban)
        say("Đặt n bằng 2k vào bình phương: hai k, bình phương, ra 4k bình phương.",
            [ReplacementTransform(title, t5), FadeTransform(kban, f1)],
            hold=4.8, mark="alg1")
        title = t5
        kban = f1

        f2 = Text("4k²  =  2 · (2k²)    — dạng 2m", font=BODY_FONT, font_size=24, color=GOLD)
        if f2.width > 8.1:
            f2.scale_to_fit_width(8.1)
        f2.move_to(kban)
        say("Bốn k bình phương viết lại thành 2 nhân 2k bình phương. Đó đúng là dạng 2m — số chẵn.",
            [FadeTransform(kban, f2)], hold=5.2, mark="alg2")
        kban = f2

        t6 = make_title("Kết luận")
        th = Text("n chẵn   ⇒   n² chẵn", font=BODY_FONT, font_size=28, color=GOLD)
        th.move_to(kban)
        say("Vì k nguyên nên 2k bình phương cũng nguyên. Vậy n bình phương luôn chẵn, không phải trùng hợp.",
            [ReplacementTransform(title, t6), FadeTransform(kban, th)],
            hold=5.2, mark="qed")
        title = t6
        kban = th

        t7 = make_title("Không giả sử kết luận")
        warn = Text("Chứng minh trực tiếp: bắt đầu từ n chẵn, đi tới n² chẵn.",
                    font=BODY_FONT, font_size=20, color=WARN)
        if warn.width > 8.1:
            warn.scale_to_fit_width(8.1)
        warn.move_to([0, kban.get_y() - 0.70, 0])
        # keep theorem, add warning below — but SAFE_BOTTOM is -2.45, kban is -1.85, -1.85-0.70=-2.55 slightly below. Put warn in place of? or shift th up.
        # Better fade stripes a bit and place warn at -1.85, theorem stays? Tight.
        # Put warn replacing nothing; move theorem already at -1.85, warn might clip.
        # I'll put warn AT kban position and fade... no, keep theorem, skip separate warn y.
        # Place warn as new banner and fade theorem? Skill says formula at end. Keep theorem, skip extra line or put warn as title only.
        say("Lưu ý: không được giả sử n bình phương chẵn từ đầu. Đi từ giả thiết, mở định nghĩa, rồi kết luận.",
            [ReplacementTransform(title, t7)],
            hold=5.0, mark="warn")
        title = t7

        t8 = make_title("Đố bạn")
        pq = Text("Nếu n lẻ, n² chẵn hay lẻ?", font=BODY_FONT, font_size=26, color=GOLD)
        if pq.width > 8.1:
            pq.scale_to_fit_width(8.1)
        pq.move_to(kban)
        say("Đố bạn: nếu n là số lẻ, thì n bình phương chẵn hay lẻ? Viết chẵn hoặc lẻ ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t8), FadeTransform(kban, pq)],
            hold=5.6, mark="puzzle")
        title = t8

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_direct_proof.txt")
