"""Reel 9:16 — UNION vs UNION ALL, rồi Bloom filter 8 bit (bài 09-11)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 10.6


def chip(lab, pos, col=INK, border=SOFT):
    box = RoundedRectangle(
        width=1.35, height=0.62, corner_radius=0.12,
        color=border, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to(pos)
    t = Text(str(lab), font=BODY_FONT, font_size=18, color=col)
    t.move_to(pos)
    return VGroup(box, t)


def bit_cell(i, on, x, y=0.25):
    col = GOLD if on else SOFT
    vcol = GOLD if on else DIM
    box = RoundedRectangle(
        width=0.85, height=1.05, corner_radius=0.10,
        color=col, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to([x, y, 0])
    val = Text("1" if on else "0", font=BODY_FONT, font_size=22, color=vcol)
    val.move_to([x, y + 0.08, 0])
    idx = Text(str(i), font=BODY_FONT, font_size=14, color=DIM)
    idx.next_to(box, DOWN, buff=0.10)
    return VGroup(box, val, idx)


def bloom_row(bits, y=0.25):
    xs = [ -3.50 + i * 1.00 for i in range(8) ]
    return VGroup(*[bit_cell(i, bits[i], xs[i], y) for i in range(8)]), xs


class UnionBloom(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("48.000 khách, 61.000 email?")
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
        crm = VGroup(
            Text("CRM", font=BODY_FONT, font_size=18, color=SOFT),
            Text("48.000", font=BODY_FONT, font_size=40, color=GOLD),
            Text("email duy nhất", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.16).move_to([-2.30, 0.70, 0])
        sent = VGroup(
            Text("SendGrid", font=BODY_FONT, font_size=18, color=SOFT),
            Text("61.000", font=BODY_FONT, font_size=40, color=WARN),
            Text("thư đã gửi", font=BODY_FONT, font_size=18, color=SOFT),
        ).arrange(DOWN, buff=0.16).move_to([2.30, 0.70, 0])
        why = Text("UNION ALL  giữ bản sao", font=BODY_FONT, font_size=22, color=INK)
        why.move_to([0, -1.35, 0])
        say(
            "Bốn mươi tám nghìn địa chỉ duy nhất, nhưng dịch vụ gửi thư báo sáu mươi mốt nghìn người nhận. Thừa ra từ đâu?",
            [FadeIn(crm), FadeIn(sent)],
            mark="hook",
        )

        # ---- two sets ----
        retitle("Hai tập khách")
        head_a = Text("A  mở app", font=BODY_FONT, font_size=18, color=SOFT)
        head_a.move_to([-2.40, 2.55, 0])
        head_b = Text("B  đã mua", font=BODY_FONT, font_size=18, color=SOFT)
        head_b.move_to([2.40, 2.55, 0])
        a_chips = VGroup(
            chip(101, [-2.40, 1.70, 0]),
            chip(102, [-2.40, 0.90, 0], col=GOLD, border=GOLD),
            chip(103, [-2.40, 0.10, 0], col=GOLD, border=GOLD),
        )
        b_chips = VGroup(
            chip(102, [2.40, 1.70, 0], col=GOLD, border=GOLD),
            chip(103, [2.40, 0.90, 0], col=GOLD, border=GOLD),
            chip(104, [2.40, 0.10, 0]),
        )
        say(
            "Tập A: khách mở app, 101, 102, 103. Tập B: khách đã mua, 102, 103, 104. Hai người nằm ở cả hai tập.",
            [FadeOut(crm), FadeOut(sent),
             FadeIn(head_a), FadeIn(head_b), FadeIn(a_chips), FadeIn(b_chips)],
            mark="sets",
        )

        # ---- UNION ----
        retitle("UNION")
        u_lab = Text("A  UNION  B    =    4 email duy nhất", font=BODY_FONT, font_size=22, color=GOLD)
        u_lab.move_to([0, -1.15, 0])
        u_row = VGroup(
            chip(101, [-2.70, -1.95, 0]),
            chip(102, [-0.90, -1.95, 0], col=GOLD, border=GOLD),
            chip(103, [0.90, -1.95, 0], col=GOLD, border=GOLD),
            chip(104, [2.70, -1.95, 0]),
        )
        say(
            "UNION là phép hợp tập. 102 và 103 chỉ còn một lần. Bốn địa chỉ, mỗi người một thư.",
            [FadeIn(u_lab), FadeIn(u_row)],
            mark="union",
        )

        # ---- UNION ALL ----
        retitle("UNION ALL")
        all_lab = Text("A  UNION ALL  B    =    6 thư,  có bản sao", font=BODY_FONT, font_size=22, color=WARN)
        all_lab.move_to([0, -1.15, 0])
        all_row = VGroup(
            chip(101, [-3.50, -1.95, 0]),
            chip(102, [-2.10, -1.95, 0], col=WARN, border=WARN),
            chip(102, [-0.70, -1.95, 0], col=WARN, border=WARN),
            chip(103, [0.70, -1.95, 0], col=WARN, border=WARN),
            chip(103, [2.10, -1.95, 0], col=WARN, border=WARN),
            chip(104, [3.50, -1.95, 0]),
        )
        say(
            "UNION ALL là hợp đa tập, giữ bản sao. Sáu thư. Khách 102 và 103 bị gửi hai lần.",
            [FadeTransform(u_lab, all_lab), FadeTransform(u_row, all_row)],
            mark="bag",
        )

        # ---- EXCEPT ----
        retitle("EXCEPT")
        ex_lab = Text("A  EXCEPT  B    =    { 101 }", font=BODY_FONT, font_size=24, color=GOLD)
        ex_lab.move_to([0, -1.15, 0])
        ex_row = VGroup(chip(101, [0, -1.95, 0], col=GOLD, border=GOLD))
        note = Text("mở app, chưa mua", font=BODY_FONT, font_size=18, color=SOFT)
        note.move_to([0, -2.55, 0])
        # -2.55 is at SAFE_BOTTOM=-2.45, slightly into bottom third. Move note up or drop it.
        # I'll put note at -2.40 and chips a bit higher? all_row is at -1.95. Keep ex_row at -1.95, skip note or put beside.
        say(
            "A trừ B: chỉ còn 101. Người mở app nhưng chưa mua. Ba phép: hợp, hợp đa tập, hiệu — ba câu trả lời khác nhau.",
            [FadeTransform(all_lab, ex_lab), FadeTransform(all_row, ex_row)],
            mark="except",
        )

        # ---- bloom intro + insert ----
        retitle("Bloom, 8 bit")
        bits = [0] * 8
        bloom, xs = bloom_row(bits)
        cap = Text("m = 8,   k = 2 hàm băm", font=BODY_FONT, font_size=20, color=SOFT)
        cap.move_to([0, 2.05, 0])
        ins = Text('chèn  "an"  (1, 5)    rồi    "binh"  (3, 5)', font=BODY_FONT, font_size=20, color=INK)
        ins.move_to([0, -1.55, 0])
        say(
            "Khi RAM không đủ lưu cả tập, Bloom filter chỉ giữ một dãy bit. Tám ô, hai hàm băm. Ban đầu toàn số 0.",
            [FadeOut(head_a), FadeOut(head_b), FadeOut(a_chips), FadeOut(b_chips),
             FadeOut(ex_lab), FadeOut(ex_row), FadeIn(cap), FadeIn(bloom)],
            mark="bloom",
        )

        # inserts as their own beat with sequential animation
        bits_an = [0, 1, 0, 0, 0, 1, 0, 0]
        bits_ab = [0, 1, 0, 1, 0, 1, 0, 0]
        bloom_an, _ = bloom_row(bits_an)
        bloom_ab, _ = bloom_row(bits_ab)
        take = swap_take(
            self, take,
            "Chèn an: bật bit 1 và 5. Chèn binh: bật bit 3, bit 5 đã sáng sẵn.",
            extra=(FadeTransform(bloom, bloom_an), FadeIn(ins)),
        )
        bloom = bloom_an
        self.play(FadeTransform(bloom, bloom_ab), run_time=0.55)
        bloom = bloom_ab
        m.add("insert")
        self.wait(3.8 + PAD)
        self.wait(0.5)

        # ---- chi: definitely not ----
        retitle("Chắc chắn không")
        qchi = Text('truy vấn  "chi"  (1, 6)', font=BODY_FONT, font_size=22, color=INK)
        qchi.move_to([0, -1.55, 0])
        res_chi = Text("bit 6 = 0    →    chắc chắn chưa có", font=BODY_FONT, font_size=22, color=GOLD)
        res_chi.move_to([0, -2.20, 0])
        say(
            "Hỏi chi, hàm băm ra bit 1 và 6. Bit 1 đang sáng, nhưng bit 6 còn 0. Chắc chắn chi chưa từng được chèn. Không có âm tính giả.",
            [FadeOut(ins), FadeIn(qchi), FadeIn(res_chi)],
            mark="chi",
        )

        # ---- dung: false positive ----
        retitle("Dương tính giả")
        qdung = Text('truy vấn  "dung"  (1, 3)', font=BODY_FONT, font_size=22, color=INK)
        qdung.move_to([0, -1.55, 0])
        res_dung = Text("bit 1 và 3 đều 1    →    dương tính giả", font=BODY_FONT, font_size=22, color=WARN)
        res_dung.move_to([0, -2.20, 0])
        say(
            "Hỏi dung, ra bit 1 và 3. Cả hai đã được an và binh bật sẵn. Bộ lọc báo có thể có, dù dung chưa từng được chèn.",
            [FadeTransform(qchi, qdung), FadeTransform(res_chi, res_dung)],
            mark="fp",
        )

        # ---- moral ----
        retitle("Tập hay đa tập?")
        moral = VGroup(
            Text("Gửi thư duy nhất:  UNION, không UNION ALL", font=BODY_FONT, font_size=22, color=GOLD),
            Text("Bloom: không bỏ sót, có thể báo nhầm có", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Gửi thông báo cho người dùng duy nhất phải là phép hợp tập. Bloom không bao giờ bỏ sót phần tử thật, chỉ có thể báo nhầm là đã có.",
            [FadeOut(cap), FadeOut(bloom), FadeOut(qdung), FadeOut(res_dung), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text('Chèn thêm  "em"  với h = 6 và 7.', font=BODY_FONT, font_size=22, color=INK),
            Text('Hỏi lại "chi" (bit 1 và 6).', font=BODY_FONT, font_size=22, color=SOFT),
            Text("Chắc chắn không, hay có thể có?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: nếu chèn thêm em, hàm băm ra bit 6 và 7, rồi hỏi lại chi ở bit 1 và 6: chắc chắn không, hay chỉ là có thể có? Viết câu trả lời ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_union_bloom.txt")
