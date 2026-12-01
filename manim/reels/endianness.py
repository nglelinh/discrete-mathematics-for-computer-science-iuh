"""Reel 9:16 — Quên htons: cổng 80 thành 20480 (bài 09-02)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5
# two memory cells
CX = [-1.35, 1.35]
CY = 2.35


def cell(addr, val, pos, vcolor=INK, bcolor=SOFT):
    box = RoundedRectangle(width=2.35, height=1.70, corner_radius=0.12,
                           color=bcolor, fill_color=CELL, fill_opacity=1, stroke_width=2.2)
    box.move_to(pos)
    a = Text(addr, font=BODY_FONT, font_size=16, color=DIM)
    a.move_to([pos[0], pos[1] + 0.52, 0])
    v = Text(val, font=BODY_FONT, font_size=32, color=vcolor)
    if v.width > 2.05:
        v.scale_to_fit_width(2.05)
    v.move_to([pos[0], pos[1] - 0.18, 0])
    return box, a, v


def swap_val(old, text, color):
    pos = old.get_center()
    new = Text(text, font=BODY_FONT, font_size=32, color=color)
    if new.width > 2.05:
        new.scale_to_fit_width(2.05)
    new.move_to(pos)
    return new, FadeTransform(old, new)


class PortEighty(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Cổng 80 hay 20480?")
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

        port = Text("cổng HTTP  =  80", font=BODY_FONT, font_size=28, color=INK)
        if port.width > 8.1:
            port.scale_to_fit_width(8.1)
        port.move_to([0, 4.35, 0])
        say("Gửi cổng 80. Máy nhận lại thấy cổng 20480. Byte nào đứng trước?",
            [FadeIn(port)], hold=5.0, mark="hook")

        t2 = make_title("Tách thành hai byte")
        hx = Text("80  =  0x0050", font=BODY_FONT, font_size=28, color=GOLD)
        if hx.width > 8.1:
            hx.scale_to_fit_width(8.1)
        hx.move_to(port)
        hi = Text("byte cao  00", font=BODY_FONT, font_size=22, color=INK)
        lo = Text("byte thấp  50", font=BODY_FONT, font_size=22, color=INK)
        hi.move_to([-2.15, 3.25, 0])
        lo.move_to([2.15, 3.25, 0])
        say("80 viết hex là 0x0050. Byte cao 00, byte thấp 50. Chỉ hai byte, chưa xếp vào RAM.",
            [ReplacementTransform(title, t2), FadeTransform(port, hx),
             FadeIn(hi), FadeIn(lo)],
            hold=5.2, mark="split")
        title = t2
        port = hx

        # memory cells empty
        t3 = make_title("Little-endian ghi RAM")
        b0, a0, v0 = cell("địa chỉ 1000", "?", [CX[0], CY, 0])
        b1, a1, v1 = cell("địa chỉ 1001", "?", [CX[1], CY, 0])
        say("Hai ô nhớ liền nhau. Trên máy PC, little-endian: byte thấp đứng ở địa chỉ nhỏ hơn.",
            [ReplacementTransform(title, t3), FadeOut(hi), FadeOut(lo),
             FadeIn(b0), FadeIn(a0), FadeIn(v0),
             FadeIn(b1), FadeIn(a1), FadeIn(v1)],
            hold=5.0, mark="ram")
        title = t3

        v0n, an0 = swap_val(v0, "50", GOLD)
        say("Ô 1000 nhận byte thấp: 50.",
            [an0, b0.animate.set_stroke(GOLD, 2.2)],
            hold=4.4, mark="lo")
        v0 = v0n

        v1n, an1 = swap_val(v1, "00", GOLD)
        dump = Text("hex dump:   50 00", font=BODY_FONT, font_size=24, color=GOLD)
        dump.move_to([0, 0.55, 0])
        say("Ô 1001 nhận byte cao: 00. Hex dump ra 50 00 — trông ngược với cách viết trên giấy.",
            [an1, b1.animate.set_stroke(GOLD, 2.2), FadeIn(dump)],
            hold=5.2, mark="dump")
        v1 = v1n

        t4 = make_title("Máy nhận đọc big-endian")
        # highlight first cell as high byte (wrong for host, right for network)
        ring = RoundedRectangle(width=5.20, height=2.00, corner_radius=0.14,
                                color=WARN, fill_opacity=0, stroke_width=2.4)
        ring.move_to([0, CY, 0])
        say("Trên mạng, quy ước là big-endian: byte đứng trước là byte cao.",
            [ReplacementTransform(title, t4), FadeIn(ring)],
            hold=4.8, mark="net")
        title = t4

        bad = Text("0x5000  =  20480", font=BODY_FONT, font_size=28, color=WARN)
        if bad.width > 8.1:
            bad.scale_to_fit_width(8.1)
        bad.move_to([0, -1.15, 0])
        say("Đọc 50 rồi 00 thành 0x5000, tức 20480. Cổng 80 biến thành cổng 20480.",
            [FadeIn(bad)], hold=5.2, mark="boom")

        t5 = make_title("Quên htons")
        why = Text("Quên đổi sang thứ tự mạng trước khi gửi.", font=BODY_FONT, font_size=22, color=WARN)
        if why.width > 8.1:
            why.scale_to_fit_width(8.1)
        why.move_to(bad)
        say("Không phải sai phép tính. Chỉ quên htons: đổi little-endian của máy sang big-endian của mạng.",
            [ReplacementTransform(title, t5), FadeTransform(bad, why)],
            hold=5.4, mark="why")
        title = t5
        bad = why

        t6 = make_title("Ghi đúng: big-endian")
        v0c, a0c = swap_val(v0, "00", GOLD)
        v1c, a1c = swap_val(v1, "50", GOLD)
        dump2 = Text("hex dump:   00 50", font=BODY_FONT, font_size=24, color=GOLD)
        dump2.move_to(dump)
        ok = Text("0x0050  =  80", font=BODY_FONT, font_size=28, color=GOLD)
        if ok.width > 8.1:
            ok.scale_to_fit_width(8.1)
        ok.move_to(bad)
        say("Đổi thứ tự trước khi gửi: ô 1000 là 00, ô 1001 là 50. Máy nhận đọc 0x0050, đúng cổng 80.",
            [ReplacementTransform(title, t6), a0c, a1c,
             FadeTransform(dump, dump2), FadeOut(ring), FadeTransform(bad, ok),
             b0.animate.set_stroke(GOLD, 2.2), b1.animate.set_stroke(GOLD, 2.2)],
            hold=5.6, mark="fix")
        title = t6
        dump = dump2
        bad = ok
        v0, v1 = v0c, v1c

        t7 = make_title("Thứ tự mạng = big-endian")
        moral = Text("Cùng hai byte, đổi chỗ là đổi số.", font=BODY_FONT, font_size=24, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to(bad)
        say("Quy ước mạng là big-endian, giống cách viết trên giấy. Cùng hai byte, đổi chỗ là đổi số.",
            [ReplacementTransform(title, t7), FadeTransform(bad, moral)],
            hold=5.2, mark="moral")
        title = t7
        bad = moral

        t8 = make_title("Đố bạn")
        q = Text("0x1234 lưu little-endian, hex dump ra gì?", font=BODY_FONT, font_size=22, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(bad)
        say("Đố bạn: số 0x1234 lưu little-endian, hex dump ra 12 34 hay 34 12? Viết dãy byte ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t8), FadeTransform(bad, q)],
            hold=5.6, mark="puzzle")
        title = t8

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_endianness.txt")
