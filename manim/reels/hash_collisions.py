"""Reel 9:16 — Kỳ vọng số lần trùng hash, công thức Matt Might (bài 09-08)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.2


def person(name, pos):
    circ = Circle(
        radius=0.42, color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    circ.move_to(pos)
    nm = Text(name, font=BODY_FONT, font_size=18, color=INK)
    nm.move_to(pos)
    dt = Text("01/07", font=BODY_FONT, font_size=16, color=GOLD)
    dt.next_to(circ, DOWN, buff=0.10)
    return VGroup(circ, nm, dt)


def bucket(lab, x, y=0.15):
    box = RoundedRectangle(
        width=1.70, height=2.00, corner_radius=0.12,
        color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to([x, y, 0])
    t = Text(lab, font=BODY_FONT, font_size=16, color=DIM)
    t.next_to(box, UP, buff=0.12)
    return VGroup(box, t), box


def ball(pos):
    d = Dot(point=pos, radius=0.16, color=GOLD)
    return d


class MightMatches(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("50%, hay 0,68?")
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

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # ---- hook ----
        p_big = Text("P  ≈  50,7%", font=BODY_FONT, font_size=40, color=GOLD)
        p_big.move_to([0, 1.35, 0])
        p_cap = Text("23 người, 365 ngày: có ít nhất một cặp trùng", font=BODY_FONT, font_size=18, color=SOFT)
        p_cap.move_to([0, 2.35, 0])
        e_q = Text("E[lần trùng]  =  ?", font=BODY_FONT, font_size=32, color=INK)
        e_q.move_to([0, -0.15, 0])
        say(
            "Phòng 23 người. Xác suất có một cặp trùng sinh nhật khoảng 50%. Trung bình có bao nhiêu lần trùng?",
            [FadeIn(p_cap), FadeIn(p_big), FadeIn(e_q)],
            mark="hook",
        )

        # ---- two questions ----
        retitle("Hai câu hỏi")
        left = VGroup(
            Text("P(collision)", font=BODY_FONT, font_size=22, color=GOLD),
            Text("≈ 50,7%", font=BODY_FONT, font_size=30, color=INK),
            Text("có hay không?", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.22).move_to([-2.35, 0.70, 0])
        right = VGroup(
            Text("E[matches]", font=BODY_FONT, font_size=22, color=GOLD),
            Text("=  ?", font=BODY_FONT, font_size=30, color=INK),
            Text("bao nhiêu lần?", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.22).move_to([2.35, 0.70, 0])
        say(
            "P trả lời có hay không. E trả lời trung bình bao nhiêu lần phần tử mới đụng giá trị đã có.",
            [FadeOut(p_cap), FadeOut(p_big), FadeOut(e_q), FadeIn(left), FadeIn(right)],
            mark="twoq",
        )

        # ---- three people, Might's count ----
        retitle("Cách đếm của Might")
        p1 = person("P1", [-2.40, 1.15, 0])
        p2 = person("P2", [0.00, 1.15, 0])
        p3 = person("P3", [2.40, 1.15, 0])
        steps = VGroup(
            Text("P1 vào:  0 lần trùng", font=BODY_FONT, font_size=20, color=SOFT),
            Text("P2 vào:  +1", font=BODY_FONT, font_size=20, color=INK),
            Text("P3 vào:  +1", font=BODY_FONT, font_size=20, color=INK),
            Text("Tổng  =  2 lần trùng", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([0, -0.85, 0])
        say(
            "Ba người cùng ngày 01/07. Người một: không trùng. Người hai: một lần. Người ba: một lần. Tổng hai, không phải ba.",
            [FadeOut(left), FadeOut(right), FadeIn(p1), FadeIn(p2), FadeIn(p3), FadeIn(steps)],
            mark="three",
        )

        # ---- not pairs ----
        pairs = Text("3 cặp  =  C(3, 2)   ≠   2 lần đụng", font=BODY_FONT, font_size=24, color=WARN)
        pairs.move_to([0, -2.05, 0])
        say(
            "Ba người tạo ba cặp không thứ tự. Might đếm sự kiện người mới rơi vào ngày đã có mặt: đúng hai lần xử lý.",
            [FadeIn(pairs)],
            mark="pairs",
        )

        # ---- 4 keys, 3 buckets ----
        retitle("4 khóa, 3 hộp")
        b0, box0 = bucket("hộp 1", -2.40)
        b1, box1 = bucket("hộp 2", 0.00)
        b2, box2 = bucket("hộp 3", 2.40)
        nd = Text("n = 4      D = 3", font=BODY_FONT, font_size=22, color=SOFT)
        nd.move_to([0, 3.15, 0])
        starts = [[-2.40, 3.15, 0], [0.00, 3.15, 0], [2.40, 3.15, 0], [0.00, 3.85, 0]]
        # land: box0, box1, box0, box0  → 2 collisions
        lands = [
            [-2.40, 0.55, 0],
            [0.00, 0.55, 0],
            [-2.40, 0.05, 0],
            [-2.40, -0.45, 0],
        ]
        balls = [ball(s) for s in starts]
        # nd is at same y as starts — put nd above later; hide nd until after drops, or put keys at y=2.55 and nd stays at 3.15
        # fix: move starts down a bit, nd already at 3.15 — overlap with 4th ball at 3.85. Adjust.
        say(
            "Cùng công thức trên bảng băm: bốn khóa ném vào ba hộp. Một kịch bản cụ thể, rồi lấy kỳ vọng trên mọi kịch bản.",
            [FadeOut(p1), FadeOut(p2), FadeOut(p3), FadeOut(steps), FadeOut(pairs),
             FadeIn(b0), FadeIn(b1), FadeIn(b2), FadeIn(nd)],
            mark="boxes",
        )

        # sequential drops (after the boxes beat's wait — actually I want drops during a NEW beat)
        # Redo: I already said boxes without balls. Next beat "drop" with animation.
        # Wait, I used boxes mark already. I'll animate drops now as their own beat.

        k1, k2, k3, k4 = [ball([-1.80, 2.55, 0]), ball([-0.60, 2.55, 0]),
                          ball([0.60, 2.55, 0]), ball([1.80, 2.55, 0])]
        drop_lab = Text("một kịch bản: 2 lần va chạm", font=BODY_FONT, font_size=22, color=GOLD)
        drop_lab.move_to([0, -1.85, 0])
        # custom beat with sequential plays
        take = swap_take(self, take,
                         "Khóa một vào hộp 1, khóa hai vào hộp 2. Khóa ba và bốn cũng vào hộp 1: hai lần va chạm.",
                         extra=(FadeIn(k1), FadeIn(k2), FadeIn(k3), FadeIn(k4)))
        self.play(k1.animate.move_to(lands[0]), run_time=0.45)
        self.play(k2.animate.move_to(lands[1]), run_time=0.45)
        self.play(k3.animate.move_to(lands[2]), box0.animate.set_stroke(GOLD, 3), run_time=0.45)
        self.play(k4.animate.move_to(lands[3]), run_time=0.45)
        self.play(FadeIn(drop_lab), run_time=0.40)
        m.add("drop")
        self.wait(3.8 + PAD)
        self.wait(0.5)

        # ---- empty expectation ----
        retitle("Đếm hộp trống")
        empty = VGroup(
            Text("P(một hộp trống)  =  (2/3)^4  =  16/81", font=BODY_FONT, font_size=22, color=INK),
            Text("E[trống]  =  3 × 16/81  =  16/27  ≈  0,59", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.22).move_to([0, -1.85, 0])
        say(
            "Xác suất một hộp còn trống sau bốn lần ném: hai phần ba mũ bốn, bằng 16/81. Ba hộp, kỳ vọng trống 16/27, khoảng 0,59.",
            [FadeOut(drop_lab), FadeOut(k1), FadeOut(k2), FadeOut(k3), FadeOut(k4),
             box0.animate.set_stroke(SOFT, 2.0), FadeIn(empty)],
            mark="empty",
        )

        # ---- occupied and collisions ----
        occ = VGroup(
            Text("E[có người]  =  3 − 16/27  =  65/27  ≈  2,41", font=BODY_FONT, font_size=22, color=INK),
            Text("E[va chạm]  =  4 − 65/27  =  43/27  ≈  1,59", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.22).move_to([0, -1.85, 0])
        say(
            "Hộp có người: 65/27. Mỗi khóa sau khóa đầu tiên rơi vào hộp đã có là một lần va chạm. Kỳ vọng: 43/27, khoảng 1,59. Không phải 2.",
            [FadeTransform(empty, occ)],
            mark="occ",
        )

        # ---- closed form, birthday check ----
        retitle("Công thức đóng")
        formula = Text("E  =  n − D  +  D × ((D−1)/D)^n", font=BODY_FONT, font_size=24, color=GOLD)
        formula.move_to([0, 1.55, 0])
        check = VGroup(
            Text("n = 23,   D = 365", font=BODY_FONT, font_size=22, color=SOFT),
            Text("E  ≈  23 − 365  +  365 × (364/365)^23", font=BODY_FONT, font_size=20, color=INK),
            Text("E  ≈  0,68", font=BODY_FONT, font_size=36, color=GOLD),
        ).arrange(DOWN, buff=0.24).move_to([0, -0.35, 0])
        say(
            "Công thức đóng: n trừ D, cộng D nhân ((D trừ 1) trên D) mũ n. Hai mươi ba người, 365 ngày: E khoảng 0,68. Không phải 50%.",
            [FadeOut(b0), FadeOut(b1), FadeOut(b2), FadeOut(nd),
             FadeOut(k1), FadeOut(k2), FadeOut(k3), FadeOut(k4),
             FadeOut(occ), FadeIn(formula), FadeIn(check)],
            mark="formula",
        )

        # ---- clinic ----
        retitle("1.000 bệnh nhân, 500 mã")
        clinic = VGroup(
            Text("n = 1.000,   D = 500", font=BODY_FONT, font_size=22, color=SOFT),
            Text("(499/500)^1000  ≈  e^-2  ≈  0,135", font=BODY_FONT, font_size=20, color=INK),
            Text("mã trống  ≈  67,5", font=BODY_FONT, font_size=22, color=SOFT),
            Text("E  ≈  1.000 − 500 + 67,5  =  567,5", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.24).move_to([0, 0.35, 0])
        say(
            "Một nghìn bệnh nhân, năm trăm mã bệnh. (499/500) mũ 1000 gần e mũ trừ 2, khoảng 0,135. Kỳ vọng khoảng 568 lần trùng cần rà soát.",
            [FadeOut(formula), FadeOut(check), FadeIn(clinic)],
            mark="clinic",
        )

        # ---- moral ----
        retitle("P hay E?")
        moral = VGroup(
            Text("P:  thiết kế UUID, session ID", font=BODY_FONT, font_size=22, color=INK),
            Text("E:  khối lượng việc rà soát", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "P nói có rủi ro va chạm hay không. E nói đội điều dưỡng phải xử lý trung bình bao nhiêu hồ sơ trùng.",
            [FadeOut(clinic), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("4 người cùng ngày 01/07.", font=BODY_FONT, font_size=24, color=INK),
            Text("Số lần trùng theo Might?", font=BODY_FONT, font_size=24, color=GOLD),
            Text("Số cặp phân biệt?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.45, 0])
        say(
            "Đố bạn: bốn người cùng ngày 01/07. Số lần trùng theo Might bằng bao nhiêu? Số cặp phân biệt bằng bao nhiêu? Viết hai số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_hash_collisions.txt")
