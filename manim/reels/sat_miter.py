"""Reel 9:16 — SAT kiểm chứng tương đương mạch: miter, Tseitin, UNSAT (13-08)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2


def box(x, y, w, h, color, heading, lines=(), head_size=20):
    r = RoundedRectangle(
        width=w, height=h, corner_radius=0.12,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.4,
    )
    r.move_to([x, y, 0])
    head = Text(heading, font=BODY_FONT, font_size=head_size, color=color)
    head.move_to([x, y + (0.28 if not lines else 0.55), 0] if h > 1.4 else [x, y, 0])
    if not lines:
        head.move_to([x, y, 0])
        return VGroup(r, head)
    body = VGroup(*[
        Text(s, font=BODY_FONT, font_size=16, color=INK)
        for s in lines
    ]).arrange(DOWN, buff=0.12)
    body.move_to([x, y - 0.20, 0])
    return VGroup(r, head, body)


class SatMiter(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Hai mạch")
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
        c1 = box(-2.20, 0.80, 3.20, 2.20, GOLD, "C1", ["mạch gốc"])
        c2 = box(2.20, 0.80, 3.20, 2.20, GOLD, "C2", ["mạch sau tối ưu"])
        hook_cap = Text("Có bằng nhau trên mọi đầu vào?", font=BODY_FONT, font_size=20, color=SOFT)
        hook_cap.move_to([0, -1.35, 0])
        say(
            "Hai mạch tổ hợp: C1 là mạch gốc, C2 là bản sau tối ưu. Chúng có bằng nhau trên mọi đầu vào? Không thể vét 2 mũ n bằng tay.",
            [FadeIn(c1), FadeIn(c2), FadeIn(hook_cap)],
            mark="hook",
        )

        # ---- miter ----
        retitle("Mạch miter")
        # rebuild a compact miter: C1, C2 on left, XOR in middle, M on right
        m_c1 = box(-2.60, 1.50, 2.40, 1.50, GOLD, "C1", head_size=24)
        m_c2 = box(-2.60, -0.30, 2.40, 1.50, GOLD, "C2", head_size=24)
        xor = box(0.40, 0.60, 2.10, 1.70, WARN, "XOR", head_size=24)
        mout = box(2.80, 0.60, 1.80, 1.70, GOLD, "M", head_size=26)
        # connectors as short lines
        lines = VGroup(
            Line([-1.40, 1.50, 0], [-0.65, 1.00, 0], color=SOFT, stroke_width=2.5),
            Line([-1.40, -0.30, 0], [-0.65, 0.20, 0], color=SOFT, stroke_width=2.5),
            Line([1.45, 0.60, 0], [1.90, 0.60, 0], color=SOFT, stroke_width=2.5),
        )
        miter_cap = Text("M  =  C1  ⊕  C2", font=BODY_FONT, font_size=20, color=SOFT)
        miter_cap.move_to([0, -1.85, 0])
        say(
            "Ghép hai ngõ ra vào một cổng XOR, được mạch miter. M bằng 1 đúng khi hai mạch khác nhau trên đầu vào đó.",
            [FadeOut(c1), FadeOut(c2), FadeOut(hook_cap), FadeIn(m_c1), FadeIn(m_c2), FadeIn(xor), FadeIn(mout), FadeIn(lines), FadeIn(miter_cap)],
            mark="miter",
        )

        # ---- hunt counterexample ----
        retitle("Tìm phản ví dụ")
        hunt = VGroup(
            Text("Tìm  x*  sao cho  M(x*)  =  1", font=BODY_FONT, font_size=26, color=WARN),
            Text("tức  C1(x*)  ≠  C2(x*)", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.60, 0])
        say(
            "Mục tiêu của bộ giải: tìm một đầu vào x sao cho M bằng 1, nghĩa là hai mạch cho kết quả khác nhau. Đó chính là phản ví dụ.",
            [FadeOut(m_c1), FadeOut(m_c2), FadeOut(xor), FadeOut(mout), FadeOut(lines), FadeOut(miter_cap), FadeIn(hunt)],
            mark="hunt",
        )

        # ---- tseitin idea ----
        retitle("Biến đổi Tseitin")
        ts = VGroup(
            Text("Mỗi cổng:  1 biến phụ,", font=BODY_FONT, font_size=24, color=GOLD),
            Text("3 đến 4 mệnh đề CNF.", font=BODY_FONT, font_size=24, color=INK),
            Text("Số mệnh đề tăng tuyến tính, không mũ.", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Mã hóa mạch thành CNF bằng Tseitin: mỗi cổng thêm một biến phụ và chỉ tốn 3 đến 4 mệnh đề. Số mệnh đề tăng tuyến tính, không nở theo hàm mũ.",
            [FadeOut(hunt), FadeIn(ts)],
            mark="tseitin",
        )

        # ---- AND three clauses ----
        retitle("Ba mệnh đề AND")
        andh = Text("z  ↔  (x  ∧  y)", font=BODY_FONT, font_size=26, color=GOLD)
        andh.move_to([0, 1.85, 0])
        cl = VGroup(
            Text("(~x  +  ~y  +  z)", font=BODY_FONT, font_size=24, color=INK),
            Text("(x  +  ~z)", font=BODY_FONT, font_size=24, color=INK),
            Text("(y  +  ~z)", font=BODY_FONT, font_size=24, color=INK),
        ).arrange(DOWN, buff=0.24).move_to([0, 0.20, 0])
        say(
            "Cổng AND: z khi và chỉ khi x và y. Viết thành ba mệnh đề: không x cộng không y cộng z, rồi x cộng không z, rồi y cộng không z.",
            [FadeOut(ts), FadeIn(andh), FadeIn(cl)],
            mark="and",
        )

        # ---- hand check ----
        retitle("Kiểm tra tay")
        chk = VGroup(
            Text("x  =  1,  y  =  1  →  mệnh đề đầu ép z  =  1", font=BODY_FONT, font_size=20, color=GOLD),
            Text("x  =  0  →  mệnh đề hai ép z  =  0", font=BODY_FONT, font_size=20, color=INK),
            Text("đúng định nghĩa AND, không bung SOP.", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Kiểm tra tay: x và y cùng 1, mệnh đề đầu ép z bằng 1. Nếu x bằng 0, mệnh đề thứ hai ép z bằng 0. Đúng định nghĩa AND, không cần khai triển SOP.",
            [FadeOut(andh), FadeOut(cl), FadeIn(chk)],
            mark="check",
        )

        # ---- CDCL ----
        retitle("Học xung đột")
        cdcl = VGroup(
            Text("Gán thử → mâu thuẫn", font=BODY_FONT, font_size=24, color=WARN),
            Text("→ học một mệnh đề mới", font=BODY_FONT, font_size=24, color=GOLD),
            Text("không lặp lại nhánh sai.", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Bộ giải CDCL gán thử. Mỗi lần gặp mâu thuẫn, nó phân tích nguyên nhân và học thêm một mệnh đề, để không bao giờ lặp lại nhánh sai đó.",
            [FadeOut(chk), FadeIn(cdcl)],
            mark="cdcl",
        )

        # ---- SAT bug ----
        retitle("SAT")
        sat = VGroup(
            Text("SAT", font=BODY_FONT, font_size=40, color=WARN),
            Text("in ra đúng vector đầu vào gây lỗi", font=BODY_FONT, font_size=22, color=INK),
            Text("C1 và C2 khác nhau tại x*", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Nếu bộ giải trả SAT, nó chỉ đích danh vector đầu vào làm hai mạch khác nhau. Đó là lỗi, bắt được trước khi đưa chip đi sản xuất.",
            [FadeOut(cdcl), FadeIn(sat)],
            mark="sat",
        )

        # ---- UNSAT stamp ----
        retitle("UNSAT")
        uns = VGroup(
            Text("UNSAT", font=BODY_FONT, font_size=40, color=GOLD),
            Text("M không bao giờ bằng 1", font=BODY_FONT, font_size=22, color=INK),
            Text("tương đương trên cả 2^n đầu vào", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Nếu trả về UNSAT, M không bao giờ bằng 1. Hai mạch giống nhau trên cả 2 mũ n đầu vào. Đó là chứng minh toán học, không phải lời đoán.",
            [FadeOut(sat), FadeIn(uns)],
            mark="unsat",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Viết 3 mệnh đề Tseitin", font=BODY_FONT, font_size=22, color=INK),
            Text("cho cổng OR:   z  ↔  (x  ∨  y).", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Ba mệnh đề đó là gì?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Đố bạn: viết ba mệnh đề Tseitin cho cổng OR, z khi và chỉ khi x hoặc y. Ba mệnh đề đó là gì? Viết ra ở bình luận, mình sẽ đọc hết.",
            [FadeOut(uns), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_sat_miter.txt")
