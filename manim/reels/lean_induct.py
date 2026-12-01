"""Reel 9:16 — Lean kiểm tra chứng minh quy nạp 2·sum(n)=n(n+1) (03-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2


def goal_card(x, heading, lines, color=GOLD, checked=False):
    box = RoundedRectangle(
        width=3.20, height=2.60, corner_radius=0.12,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.4,
    )
    box.move_to([x, 0.70, 0])
    head = Text(heading, font=BODY_FONT, font_size=18, color=color)
    head.move_to([x, 1.55, 0])
    body = VGroup(*[
        Text(s, font=BODY_FONT, font_size=16, color=INK if i == 0 else SOFT)
        for i, s in enumerate(lines)
    ]).arrange(DOWN, buff=0.16)
    body.move_to([x, 0.35, 0])
    parts = [box, head, body]
    if checked:
        tick = Text("✓", font=BODY_FONT, font_size=28, color=GOLD)
        tick.move_to([x, -0.35, 0])
        # put tick under body; adjust body up a tad already in lines
        tick.move_to([x + 1.20, 1.55, 0])
        parts.append(tick)
    return VGroup(*parts)


class LeanInduct(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Hai mục tiêu")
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
        thm = VGroup(
            Text("2  ·  sum(n)   =   n(n + 1)", font=BODY_FONT, font_size=30, color=GOLD),
            Text("sum(n)  =  0 + 1 + … + n", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.70, 0])
        say(
            "Một chứng minh quy nạp cho hai nhân tổng từ không đến n, bằng n nhân n cộng 1. Lean không tin chữ viết tay. Máy kiểm tra từng bước thế nào?",
            [FadeIn(thm)],
            mark="hook",
        )

        # ---- two goals appear ----
        retitle("Hai mục tiêu Lean")
        g_base = goal_card(-2.00, "Cơ sở", ["cần chứng minh", "khi n bằng không"])
        g_step = goal_card(2.00, "Bước quy nạp", ["từ k sang k + 1", "dùng giả thiết ih"])
        say(
            "Bộ kiểm tra kiểu tự sinh đúng hai mục tiêu: cơ sở, và bước từ k sang k cộng 1. Không thể bỏ sót một trong hai.",
            [FadeOut(thm), FadeIn(g_base), FadeIn(g_step)],
            mark="goals",
        )

        # ---- base goal ----
        retitle("Mục tiêu cơ sở")
        base = VGroup(
            Text("2  ·  sum(0)   =   0  ·  1", font=BODY_FONT, font_size=28, color=GOLD),
            Text("cần khớp hai vế khi n bằng không", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.70, 0])
        say(
            "Mục tiêu cơ sở: hai nhân sum của không, phải bằng không nhân một. Đây là bước nhiều người viết tay hay quên.",
            [FadeOut(g_base), FadeOut(g_step), FadeIn(base)],
            mark="base",
        )

        # ---- rfl ----
        retitle("Phản xạ")
        rfl = VGroup(
            Text("0  =  0", font=BODY_FONT, font_size=40, color=GOLD),
            Text("rfl   —   mục tiêu cơ sở đóng", font=BODY_FONT, font_size=22, color=SOFT),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.70, 0])
        say(
            "Nhân rút gọn hai vế, còn 0 bằng 0. Khớp bằng tính phản xạ, tactic rfl. Mục tiêu cơ sở đóng.",
            [FadeTransform(base, rfl)],
            mark="rfl",
        )

        # ---- inductive hypothesis ----
        retitle("Bước quy nạp")
        ih = VGroup(
            Text("ih:   2  ·  sum(k)  =  k(k + 1)", font=BODY_FONT, font_size=22, color=SOFT),
            Text("cần:  2  ·  sum(k + 1)", font=BODY_FONT, font_size=26, color=GOLD),
            Text("      =  (k + 1)(k + 2)", font=BODY_FONT, font_size=26, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Giả thiết quy nạp: 2 nhân sum k bằng k nhân k cộng 1. Phải chứng minh điều tương tự cho k cộng 1, vế phải là k cộng 1 nhân k cộng 2.",
            [FadeOut(rfl), FadeIn(ih)],
            mark="ih",
        )

        # ---- expand ----
        retitle("Khai triển đệ quy")
        exp = VGroup(
            Text("2  ·  (sum(k)  +  (k + 1))", font=BODY_FONT, font_size=26, color=INK),
            Text("=   2  ·  sum(k)  +  2(k + 1)", font=BODY_FONT, font_size=26, color=GOLD),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.70, 0])
        say(
            "Khai triển định nghĩa đệ quy: sum của k cộng 1 là sum k cộng k cộng 1. Nhân 2 vào, được 2 sum k cộng 2 nhân k cộng 1.",
            [FadeOut(ih), FadeIn(exp)],
            mark="expand",
        )

        # ---- rewrite with ih ----
        retitle("Thay giả thiết")
        rw = VGroup(
            Text("2  ·  sum(k)  +  2(k + 1)", font=BODY_FONT, font_size=24, color=SOFT),
            Text("↓  thay ih", font=BODY_FONT, font_size=18, color=DIM),
            Text("k(k + 1)  +  2(k + 1)", font=BODY_FONT, font_size=28, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.60, 0])
        say(
            "Thay đúng giả thiết ih vào chỗ 2 nhân sum k. Còn k nhân k cộng 1, cộng 2 nhân k cộng 1.",
            [FadeOut(exp), FadeIn(rw)],
            mark="rewrite",
        )

        # ---- factor ----
        retitle("Gom nhân tử")
        fac = VGroup(
            Text("k(k + 1)  +  2(k + 1)", font=BODY_FONT, font_size=24, color=SOFT),
            Text("=   (k + 1)(k + 2)", font=BODY_FONT, font_size=32, color=GOLD),
            Text("khớp vế phải", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.60, 0])
        say(
            "Gom nhân tử k cộng 1, ra k cộng 1 nhân k cộng 2. Khớp một trăm phần trăm vế phải. Bước quy nạp đóng.",
            [FadeOut(rw), FadeIn(fac)],
            mark="factor",
        )

        # ---- moral ----
        retitle("Nhân kiểm chứng")
        done_base = goal_card(-2.00, "Cơ sở", ["0 = 0", "đóng bằng rfl"], checked=True)
        done_step = goal_card(2.00, "Bước quy nạp", ["khớp (k + 1)(k + 2)", "đóng"], checked=True)
        moral_cap = Text("AI đề xuất bước, nhân soát từng bước.", font=BODY_FONT, font_size=18, color=SOFT)
        moral_cap.move_to([0, -1.55, 0])
        say(
            "Cả hai mục tiêu đóng. AI có thể đề xuất các bước, nhưng nhân Lean soát từng bước. Quên cơ sở, hoặc dùng biến chưa chứng minh, là lỗi đỏ.",
            [FadeOut(fac), FadeIn(done_base), FadeIn(done_step), FadeIn(moral_cap)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Nếu chỉ viết bước quy nạp,", font=BODY_FONT, font_size=22, color=INK),
            Text("quên mục tiêu cơ sở,", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Lean có chấp nhận chứng minh không?", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Đố bạn: nếu chỉ viết bước quy nạp, quên mục tiêu cơ sở, Lean có chấp nhận chứng minh không? Mục tiêu nào còn mở? Viết câu trả lời ở bình luận, mình sẽ đọc hết.",
            [FadeOut(done_base), FadeOut(done_step), FadeOut(moral_cap), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_lean_induct.txt")
