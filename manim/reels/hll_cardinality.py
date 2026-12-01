"""Reel 9:16 — Cardinality: 1 triệu DNS qps, nén GROUP BY, trực giác HyperLogLog (09-09)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 10.2


def bar(height, x, color, lab, nlab):
    # baseline y=-1.70, max height ~3.2 → top at 1.50
    base = -1.70
    rect = RoundedRectangle(
        width=1.55, height=max(height, 0.18), corner_radius=0.08,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
    )
    rect.move_to([x, base + max(height, 0.18) / 2, 0])
    name = Text(lab, font=BODY_FONT, font_size=16, color=SOFT)
    name.next_to(rect, DOWN, buff=0.12)
    num = Text(nlab, font=BODY_FONT, font_size=18, color=color)
    num.next_to(rect, UP, buff=0.12)
    return VGroup(rect, name, num)


def register(lab, val, x):
    box = RoundedRectangle(
        width=1.55, height=1.35, corner_radius=0.12,
        color=GOLD, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to([x, 0.35, 0])
    tag = Text(lab, font=BODY_FONT, font_size=16, color=DIM)
    tag.next_to(box, UP, buff=0.12)
    n = Text(str(val), font=BODY_FONT, font_size=36, color=GOLD)
    n.move_to(box.get_center())
    return VGroup(box, tag, n)


class HllCard(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("1 triệu dòng, còn bao nhiêu?")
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
        qps = Text("1.000.000", font=BODY_FONT, font_size=52, color=GOLD)
        qps.move_to([0, 1.20, 0])
        cap = Text("truy vấn DNS mỗi giây", font=BODY_FONT, font_size=22, color=SOFT)
        cap.move_to([0, 0.35, 0])
        ask = Text("GROUP BY  xong  còn bao nhiêu dòng?", font=BODY_FONT, font_size=22, color=INK)
        ask.move_to([0, -0.55, 0])
        say(
            "Một triệu truy vấn DNS mỗi giây. Tổng hợp xong, bảng còn bao nhiêu dòng? Phụ thuộc cột bạn chọn để gom nhóm.",
            [FadeIn(qps), FadeIn(cap), FadeIn(ask)],
            mark="hook",
        )

        # ---- response_code ----
        retitle("GROUP BY response_code")
        raw = bar(3.20, -2.40, SOFT, "thô", "1.000.000")
        rc = bar(0.22, 2.00, GOLD, "rcode", "10")
        ratio1 = Text("100.000×", font=BODY_FONT, font_size=36, color=GOLD)
        ratio1.move_to([0, 0.55, 0])
        note1 = Text("|V|  ≈  10 mã", font=BODY_FONT, font_size=20, color=SOFT)
        note1.move_to([0, -0.20, 0])
        say(
            "Gom theo mã phản hồi: khoảng mười giá trị. Một triệu dòng còn tối đa mười dòng. Tỷ lệ nén 100.000 lần.",
            [FadeOut(qps), FadeOut(cap), FadeOut(ask), FadeIn(raw), FadeIn(rc), FadeIn(ratio1), FadeIn(note1)],
            mark="rcode",
        )

        # ---- qname attack ----
        retitle("GROUP BY qname")
        qn = bar(3.05, 2.00, WARN, "qname", "950.000")
        ratio2 = Text("1,05×", font=BODY_FONT, font_size=36, color=WARN)
        ratio2.move_to([0, 0.55, 0])
        note2 = Text("|V|  ≈  950.000 tên", font=BODY_FONT, font_size=20, color=WARN)
        note2.move_to([0, -0.20, 0])
        attack = Text("tấn công random-subdomain", font=BODY_FONT, font_size=18, color=SOFT)
        attack.move_to([0, -2.15, 0])
        say(
            "Gom theo tên miền trong đợt tấn công subdomain ngẫu nhiên: 950.000 giá trị phân biệt. Nén chỉ 1,05 lần. Hầu như không giảm được dòng nào.",
            [FadeOut(rc), FadeOut(ratio1), FadeOut(note1), FadeIn(qn), FadeIn(ratio2), FadeIn(note2), FadeIn(attack)],
            mark="qname",
        )

        # ---- bound ----
        retitle("Tỷ lệ nén")
        law = Text("tỷ lệ nén   ≤   N  /  |V_C|", font=BODY_FONT, font_size=28, color=GOLD)
        law.move_to([0, 0.55, 0])
        hint = Text("cột nhiều giá trị phân biệt  →  không nén được", font=BODY_FONT, font_size=20, color=SOFT)
        hint.move_to([0, -0.35, 0])
        say(
            "Tỷ lệ nén bị chặn trên bởi N chia lực lượng cột. Khi số giá trị phân biệt gần bằng số dòng thô, tổng hợp không còn là phép màu.",
            [FadeOut(raw), FadeOut(qn), FadeOut(ratio2), FadeOut(note2), FadeOut(attack), FadeIn(law), FadeIn(hint)],
            mark="bound",
        )

        # ---- incident ----
        retitle("Zone chậm, qname nào?")
        left = VGroup(
            Text("bảng zone", font=BODY_FONT, font_size=18, color=SOFT),
            Text("hơi chậm", font=BODY_FONT, font_size=28, color=INK),
        ).arrange(DOWN, buff=0.20).move_to([-2.30, 0.55, 0])
        right = VGroup(
            Text("nhật ký thô", font=BODY_FONT, font_size=18, color=SOFT),
            Text("vài qname rất chậm", font=BODY_FONT, font_size=24, color=WARN),
        ).arrange(DOWN, buff=0.20).move_to([2.15, 0.55, 0])
        say(
            "Bảng tổng hợp theo zone chỉ thấy tín hiệu mờ: zone hơi chậm. Nhật ký chưa gom mới chỉ ra vài tên miền cụ thể bị chậm bất thường.",
            [FadeOut(law), FadeOut(hint), FadeIn(left), FadeIn(right)],
            mark="incident",
        )

        # ---- HLL intro ----
        retitle("HyperLogLog")
        hll = VGroup(
            Text("COUNT DISTINCT qname", font=BODY_FONT, font_size=24, color=INK),
            Text("không lưu từng khóa", font=BODY_FONT, font_size=24, color=GOLD),
            Text("vài kilobyte, sai số khoảng 1%", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Cần biết có bao nhiêu tên miền khác nhau? Không lưu từng khóa. HyperLogLog ước lượng lực lượng với vài kilobyte, sai số khoảng một phần trăm.",
            [FadeOut(left), FadeOut(right), FadeIn(hll)],
            mark="hll",
        )

        # ---- leading zeros ----
        retitle("Đếm bit không đầu")
        bits = Text("00000101…", font=BODY_FONT, font_size=40, color=INK)
        bits.move_to([0, 1.35, 0])
        # underline first 5 zeros with a gold brace-like label
        five = Text("5 bit 0 đầu", font=BODY_FONT, font_size=20, color=GOLD)
        five.move_to([0, 0.55, 0])
        rule = VGroup(
            Text("P(k số 0)  =  2^-k", font=BODY_FONT, font_size=22, color=SOFT),
            Text("thấy 5 số 0  →  khoảng  2^5  =  32", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.22).move_to([0, -0.70, 0])
        say(
            "Hàm băm biến mỗi khóa thành chuỗi bit như tung đồng xu. Xác suất k bit 0 đầu bằng 2 mũ trừ k. Thấy năm số 0: khoảng 32 giá trị phân biệt.",
            [FadeOut(hll), FadeIn(bits), FadeIn(five), FadeIn(rule)],
            mark="zeros",
        )

        # ---- 4 registers ----
        retitle("4 giỏ")
        regs = VGroup(
            register("M1", 4, -3.15),
            register("M2", 5, -1.05),
            register("M3", 4, 1.05),
            register("M4", 3, 3.15),
        )
        capr = Text("m = 4    M  =  [4,  5,  4,  3]", font=BODY_FONT, font_size=22, color=SOFT)
        capr.move_to([0, -1.70, 0])
        say(
            "Một thanh ghi dễ lệch. Chia bốn giỏ, mỗi giỏ nhớ số 0 dài nhất: 4, 5, 4 và 3. Chỉ lưu bốn số nguyên nhỏ.",
            [FadeOut(bits), FadeOut(five), FadeOut(rule), FadeIn(regs), FadeIn(capr)],
            mark="regs",
        )

        # ---- calculation ----
        retitle("Ước lượng")
        calc = VGroup(
            Text("2^-4 + 2^-5 + 2^-4 + 2^-3  =  9/32", font=BODY_FONT, font_size=22, color=INK),
            Text("n  =  0,532 × 16  /  (9/32)", font=BODY_FONT, font_size=22, color=SOFT),
            Text("n  ≈  30,3", font=BODY_FONT, font_size=40, color=GOLD),
        ).arrange(DOWN, buff=0.24).move_to([0, -0.15, 0])
        # regs stay above? regs centered at y=0.35 will overlap calc. Fade regs, keep a compact M row.
        compact = Text("M  =  [4,  5,  4,  3]", font=BODY_FONT, font_size=20, color=SOFT)
        compact.move_to([0, 2.00, 0])
        say(
            "Trung bình điều hòa: tổng 2 mũ trừ M bằng 9/32. Nhân hệ số 0,532 với 16, chia 9/32, ra khoảng 30,3 phần tử phân biệt.",
            [FadeOut(regs), FadeOut(capr), FadeIn(compact), FadeIn(calc)],
            mark="calc",
        )

        # ---- moral ----
        retitle("Hai lớp dữ liệu")
        moral = VGroup(
            Text("cardinality thấp:  bảng điều khiển", font=BODY_FONT, font_size=22, color=GOLD),
            Text("cardinality cao:  HLL hoặc lấy mẫu", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, buff=0.30).move_to([0, 0.45, 0])
        say(
            "Cột ít giá trị phân biệt để theo dõi xu hướng. Cột nhiều giá trị: dùng HyperLogLog hoặc nhật ký lấy mẫu để tìm đúng khóa gây sự cố.",
            [FadeOut(compact), FadeOut(calc), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Chuỗi băm bắt đầu 0000001…", font=BODY_FONT, font_size=24, color=INK),
            Text("6 bit 0 đầu.", font=BODY_FONT, font_size=24, color=SOFT),
            Text("Ước lượng |V| khoảng bao nhiêu?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: nếu chuỗi băm bắt đầu bằng sáu bit 0, ước lượng số giá trị phân biệt khoảng bao nhiêu? Viết một số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_hll_cardinality.txt")
