"""Reel 9:16 — Mã đi tuần 5x5, quy tắc Warnsdorf: ô chật nhất trước (09-12)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2
PITCH = 1.08
CY = 0.70  # board center y


def cell_xy(r, c, n=5):
    x = (c - (n - 1) / 2) * PITCH
    y = CY + ((n - 1) / 2 - r) * PITCH
    return [x, y, 0]


def square(r, c, n=5, fill=CELL, border=SOFT, width=2.0):
    pos = cell_xy(r, c, n)
    box = RoundedRectangle(
        width=PITCH - 0.10, height=PITCH - 0.10, corner_radius=0.08,
        color=border, fill_color=fill, fill_opacity=1, stroke_width=width,
    )
    box.move_to(pos)
    return box


def knight(pos):
    d = Dot(point=pos, radius=0.28, color=GOLD)
    t = Text("M", font=BODY_FONT, font_size=18, color="#1a1520")
    t.move_to(pos)
    return VGroup(d, t)


def wlab(r, c, w, col=GOLD, n=5):
    t = Text(f"W={w}", font=BODY_FONT, font_size=14, color=col)
    t.move_to(cell_xy(r, c, n))
    return t


class WarnsdorfTour(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Ô chật nhất trước")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + PAD)
            self.wait(0.5)

        def retitle(text):
            nonlocal title
            nxt = make_title(text)
            self.play(ReplacementTransform(title, nxt), run_time=0.45)
            title = nxt

        def make_board(n, special=None):
            g = VGroup()
            for r in range(n):
                for c in range(n):
                    key = (r, c)
                    if special and key in special:
                        border, fill, w = special[key]
                        g.add(square(r, c, n, fill=fill, border=border, width=w))
                    else:
                        g.add(square(r, c, n))
            return g

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # ---- hook ----
        big = Text("8 × 8", font=BODY_FONT, font_size=52, color=GOLD)
        big.move_to([0, 1.20, 0])
        sub = VGroup(
            Text("64 ô, mỗi ô tối đa 8 nước", font=BODY_FONT, font_size=22, color=SOFT),
            Text("vét cạn: cây 8^64", font=BODY_FONT, font_size=22, color=WARN),
        ).arrange(DOWN, buff=0.22).move_to([0, -0.25, 0])
        say(
            "Bàn 8 nhân 8, sáu mươi tư ô. Vét cạn nở thành cây 8 mũ 64. Vì sao chọn ô chật hẹp nhất trước lại tìm được đường đi?",
            [FadeIn(big), FadeIn(sub)],
            mark="hook",
        )

        # ---- 3x3 isolated center ----
        retitle("Bàn 3 × 3")
        # temporarily smaller pitch via n=3 on same helper — cells will be large; OK
        b3 = make_board(3, special={(1, 1): (WARN, CELL, 3.0)})
        # scale down 3x3 so it doesn't fill the frame like 5x5
        b3.scale(0.85)
        iso = Text("tâm: bậc 0", font=BODY_FONT, font_size=22, color=WARN)
        iso.move_to([0, -2.15, 0])
        no = Text("không có hành trình đủ 9 ô", font=BODY_FONT, font_size=20, color=GOLD)
        no.move_to([0, 2.55, 0])
        say(
            "Bàn 3 nhân 3: ô giữa không nhảy được nước mã nào, bậc bằng 0. Đồ thị không liên thông, không có đường đi qua đủ 9 ô.",
            [FadeOut(big), FadeOut(sub), FadeIn(b3), FadeIn(iso), FadeIn(no)],
            mark="three",
        )

        # ---- degrees on 5x5 empty ----
        retitle("Góc bậc 2, giữa bậc 8")
        b5 = make_board(5)
        # degree labels on a few representative squares
        d_corner = Text("2", font=BODY_FONT, font_size=16, color=WARN)
        d_corner.move_to(cell_xy(0, 0))
        d_mid = Text("8", font=BODY_FONT, font_size=16, color=GOLD)
        d_mid.move_to(cell_xy(2, 2))
        d_edge = Text("3", font=BODY_FONT, font_size=16, color=SOFT)
        d_edge.move_to(cell_xy(0, 1))
        deg_cap = Text("ô góc dễ thành ngõ cụt", font=BODY_FONT, font_size=20, color=SOFT)
        deg_cap.move_to([0, -2.20, 0])
        say(
            "Trên bàn lớn, ô góc chỉ có 2 láng giềng, ô giữa có tới 8. Nếu để sót góc đến cuối, rất dễ mất hết lối vào.",
            [FadeOut(b3), FadeOut(iso), FadeOut(no), FadeIn(b5), FadeIn(d_corner), FadeIn(d_mid), FadeIn(d_edge), FadeIn(deg_cap)],
            mark="deg",
        )

        # ---- start at (0,0) ----
        retitle("Xuất phát góc")
        kt = knight(cell_xy(0, 0))
        n00 = Text("1", font=BODY_FONT, font_size=14, color=DIM)
        p=cell_xy(0,0); n00.move_to([p[0]+0.32, p[1]-0.32, 0])
        cands0 = VGroup(
            wlab(1, 2, 5, GOLD),
            wlab(2, 1, 5, GOLD),
        )
        # highlight those two squares
        h12 = square(1, 2, 5, border=GOLD, width=3.0)
        h21 = square(2, 1, 5, border=GOLD, width=3.0)
        start_cap = Text("(1, 2) và (2, 1): cùng W = 5", font=BODY_FONT, font_size=20, color=SOFT)
        start_cap.move_to([0, -2.20, 0])
        say(
            "Bàn 5 nhân 5, mã đứng góc (0, 0). Hai ô kế tiếp hợp lệ: (1, 2) và (2, 1). Cả hai đều còn 5 lối thoát. Chọn (1, 2).",
            [FadeOut(d_corner), FadeOut(d_mid), FadeOut(d_edge), FadeOut(deg_cap),
             FadeIn(kt), FadeIn(n00), FadeIn(h12), FadeIn(h21), FadeIn(cands0), FadeIn(start_cap)],
            mark="start",
        )

        # ---- move to (1,2) ----
        retitle("Bước 1")
        kt2 = knight(cell_xy(1, 2))
        n12 = Text("2", font=BODY_FONT, font_size=14, color=DIM)
        p=cell_xy(1,2); n12.move_to([p[0]+0.32, p[1]-0.32, 0])
        say(
            "Hai ô đối xứng, cùng W bằng 5. Warnsdorf cho phép phá hòa theo thứ tự cố định. Ta đi tới (1, 2).",
            [FadeOut(cands0), FadeOut(h12), FadeOut(h21), FadeOut(start_cap),
             FadeTransform(kt, kt2), FadeIn(n12)],
            mark="step1",
        )
        kt = kt2

        # ---- five candidates, (0,4) has W=1 ----
        retitle("Năm ứng viên")
        # W labels: (0,4)=1 warn, (2,0)=2, (2,4)=2, (3,1)=4, (3,3)=4
        labs = VGroup(
            wlab(0, 4, 1, WARN),
            wlab(2, 0, 2, SOFT),
            wlab(2, 4, 2, SOFT),
            wlab(3, 1, 4, SOFT),
            wlab(3, 3, 4, SOFT),
        )
        hs = VGroup(
            square(0, 4, 5, border=WARN, width=3.0),
            square(2, 0, 5, border=SOFT, width=2.0),
            square(2, 4, 5, border=SOFT, width=2.0),
            square(3, 1, 5, border=SOFT, width=2.0),
            square(3, 3, 5, border=SOFT, width=2.0),
        )
        cap5 = Text("(0, 4) góc:  W = 1  nhỏ nhất", font=BODY_FONT, font_size=20, color=WARN)
        cap5.move_to([0, -2.20, 0])
        say(
            "Từ (1, 2) có năm ứng viên. Ô góc (0, 4) chỉ còn một lối thoát. Các ô khác còn 2 hoặc 4. Warnsdorf chọn ngay ô chật nhất.",
            [FadeIn(hs), FadeIn(labs), FadeIn(cap5)],
            mark="cands",
        )

        # ---- pick (0,4) ----
        retitle("Warnsdorf chọn góc")
        kt3 = knight(cell_xy(0, 4))
        n04 = Text("3", font=BODY_FONT, font_size=14, color=DIM)
        p=cell_xy(0,4); n04.move_to([p[0]+0.32, p[1]-0.32, 0])
        say(
            "Đi tới (0, 4). Ô góc được ghé khi còn đúng một lối vào. Quy tắc: luôn vào ô có số lối thoát chưa thăm nhỏ nhất.",
            [FadeOut(hs), FadeOut(labs), FadeOut(cap5), FadeTransform(kt, kt3), FadeIn(n04)],
            mark="pick",
        )
        kt = kt3

        # ---- trap warning ----
        retitle("Nếu bỏ góc lại")
        warn = VGroup(
            Text("Bỏ (0, 4), đi vào giữa trước:", font=BODY_FONT, font_size=20, color=INK),
            Text("ô góc mất nốt lối vào duy nhất", font=BODY_FONT, font_size=22, color=WARN),
            Text("→  ngõ cụt, phải quay lui", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.22).move_to([0, -1.85, 0])
        # -1.85 might overlap bottom of 5x5 board. Board bottom: r=4 at CY - 2*PITCH = 0.20-2.16=-1.96. OVERLAP!
        # Move warning above the board or fade/scale board up... Put warn at y=3.85? take is 5.88. Tight.
        # Better: fade board slightly and put warn in the middle? Or move board up?
        # I'll put warn BELOW by shrinking nothing — fade the board down? 
        # Actually place warn at y=3.20 is between take (5.88) and board top.
        # Board top: r=0 at CY+2*PITCH = 0.20+2.16=2.36. Knight is at (0,4) right side. Gap 2.36 to 5.88 is take area.
        # Put warn at [0, 3.35, 0] — might be close to take. TAKE_Y=5.88, warn at 3.35 should be OK (1.5 units).
        warn.move_to([0, 0.45, 0])
        say(
            "Nếu bỏ góc, đi vào giữa bàn trước, lát nữa (0, 4) mất nốt lối vào duy nhất và cả nhánh tìm kiếm sụp. Phải quay lui.",
            [FadeOut(b5), FadeOut(kt), FadeOut(n00), FadeOut(n12), FadeOut(n04), FadeIn(warn)],
            mark="trap",
        )

        # ---- moral ----
        retitle("Fail-first")
        moral = VGroup(
            Text("Quét mép, góc trước.", font=BODY_FONT, font_size=22, color=GOLD),
            Text("Giữ ô giữa, nhiều lối, làm vùng đệm.", font=BODY_FONT, font_size=22, color=INK),
            Text("Cùng nguyên lý MRV trong SAT, Sudoku.", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.26).move_to([0, 0.45, 0])
        say(
            "Warnsdorf quét sát mép, giữ vùng giữa giàu lối thoát làm đệm cho nước cuối. Cùng nguyên lý fail-first: chọn chỗ ít lựa chọn nhất trước.",
            [FadeOut(warn), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Đã đi  (0, 0) → (1, 2) → (0, 4).", font=BODY_FONT, font_size=22, color=INK),
            Text("Từ góc (0, 4), lối thoát duy nhất", font=BODY_FONT, font_size=22, color=SOFT),
            Text("còn lại là ô nào?", font=BODY_FONT, font_size=26, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: sau ba nước (0, 0) tới (1, 2) tới (0, 4), từ góc đó lối thoát duy nhất còn lại là ô nào? Viết tọa độ ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_knights_tour.txt")
