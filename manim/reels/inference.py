"""Reel 9:16 — Quy tắc suy diễn, chẩn đoán máy chủ (bài 01-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.2

CHIP_POS = {
    "cpu": [-2.05, 4.32, 0],
    "lat": [2.05, 4.32, 0],
    "alr": [-2.05, 3.38, 0],
    "db":  [2.05, 3.38, 0],
}

# num, formula, reason, derived?
LINES = [
    ("1", "c → l", "tiền đề", False),
    ("2", "l → a", "tiền đề", False),
    ("3", "c → a", "tam đoạn luận giả định", True),
    ("4", "¬a", "tiền đề", False),
    ("5", "¬c", "modus tollens", True),
    ("6", "c ∨ d", "tiền đề", False),
    ("7", "d", "tam đoạn luận tuyển", True),
]


def make_chip(name, val, pos, vcolor=DIM):
    box = RoundedRectangle(
        width=3.85, height=0.84, corner_radius=0.12,
        color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2,
    )
    box.move_to(pos)
    lab = Text(name, font=BODY_FONT, font_size=16, color=DIM)
    lab.move_to([pos[0] - 1.20, pos[1], 0])
    v = Text(val, font=TITLE_FONT, font_size=20, color=vcolor)
    if v.width > 1.65:
        v.scale_to_fit_width(1.65)
    v.move_to([pos[0] + 0.95, pos[1], 0])
    return box, lab, v


def swap_val(old, text, color):
    pos = old.get_center()
    new = Text(text, font=TITLE_FONT, font_size=20, color=color)
    if new.width > 1.65:
        new.scale_to_fit_width(1.65)
    new.move_to(pos)
    return new, FadeTransform(old, new)


def proof_row(num, form, why, y, derived=False):
    n = Text(num, font=BODY_FONT, font_size=18, color=DIM)
    n.move_to([-3.55, y, 0])
    f = Text(form, font=TITLE_FONT, font_size=24, color=GOLD if derived else INK)
    f.move_to([-2.50 + f.width / 2, y, 0])
    w = Text(why, font=BODY_FONT, font_size=16, color=DIM)
    if w.width > 3.3:
        w.scale_to_fit_width(3.3)
    w.move_to([3.55 - w.width / 2, y, 0])
    return n, f, w


class RulesOfInference(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("Máy chủ sập?")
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

        # status chips
        cpu_box, cpu_lab, cpu_v = make_chip("CPU", "?", CHIP_POS["cpu"])
        lat_box, lat_lab, lat_v = make_chip("Độ trễ", "?", CHIP_POS["lat"])
        alr_box, alr_lab, alr_v = make_chip("Cảnh báo", "TẮT", CHIP_POS["alr"], WARN)
        db_box, db_lab, db_v = make_chip("CSDL", "?", CHIP_POS["db"])
        chips = [
            cpu_box, cpu_lab, cpu_v,
            lat_box, lat_lab, lat_v,
            alr_box, alr_lab, alr_v,
            db_box, db_lab, db_v,
        ]

        say("Máy chủ sập. Cảnh báo đỏ không bật. Có kết luận được là cơ sở dữ liệu bị ngắt không?",
            [FadeIn(mob) for mob in chips],
            hold=5.2, mark="hook")

        t2 = make_title("Quy tắc suy diễn")
        say("Có bốn tiền đề. Đừng đoán — mình nối chúng bằng quy tắc suy diễn, từng dòng một.",
            [ReplacementTransform(title, t2)],
            hold=4.6, mark="plan")
        title = t2

        # proof lines
        y0, dy = 2.45, 0.55
        rows = []
        for i, (num, form, why, der) in enumerate(LINES):
            rows.append(proof_row(num, form, why, y0 - i * dy, der))

        say("Hai kéo theo đầu: nếu CPU quá tải thì độ trễ tăng; nếu độ trễ tăng thì cảnh báo đỏ bật.",
            [FadeIn(rows[0][0]), FadeIn(rows[0][1]), FadeIn(rows[0][2]),
             FadeIn(rows[1][0]), FadeIn(rows[1][1]), FadeIn(rows[1][2])],
            hold=5.0, mark="p12")

        say("Tam đoạn luận giả định: từ c kéo theo l và l kéo theo a, suy ra c kéo theo a.",
            [FadeIn(rows[2][0]), FadeIn(rows[2][1]), FadeIn(rows[2][2])],
            hold=5.2, mark="hs")

        say("Quan sát thực tế, tiền đề thứ tư: cảnh báo đỏ không bật, tức không a.",
            [FadeIn(rows[3][0]), FadeIn(rows[3][1]), FadeIn(rows[3][2])],
            hold=4.6, mark="nota")

        cpu_v2, a_cpu = swap_val(cpu_v, "ổn", GOLD)
        say("Modus tollens: không a, mà c kéo theo a, vậy không c. CPU không quá tải.",
            [FadeIn(rows[4][0]), FadeIn(rows[4][1]), FadeIn(rows[4][2]), a_cpu],
            hold=5.2, mark="mt")
        cpu_v = cpu_v2

        say("Còn tiền đề: CPU quá tải hoặc cơ sở dữ liệu bị ngắt, c hoặc d.",
            [FadeIn(rows[5][0]), FadeIn(rows[5][1]), FadeIn(rows[5][2])],
            hold=4.4, mark="or")

        db_v2, a_db = swap_val(db_v, "ngắt", WARN)
        banner = Text("vậy CSDL bị ngắt", font=BODY_FONT, font_size=24, color=GOLD)
        banner.move_to([0, -1.70, 0])
        say("Tam đoạn luận tuyển: đã có không c, vậy phải là d. Cơ sở dữ liệu bị ngắt.",
            [FadeIn(rows[6][0]), FadeIn(rows[6][1]), FadeIn(rows[6][2]), a_db, FadeIn(banner)],
            hold=5.4, mark="ds")
        db_v = db_v2

        say("Không đoán mò. Từng bước một quy tắc, kết luận buộc phải đúng.",
            [], hold=4.4, mark="recap")

        # fallacy: if the alert were ON, we cannot conclude CPU overload
        t3 = make_title("Bẫy thường gặp?")
        alr_v2, a_alr = swap_val(alr_v, "BẬT", GOLD)
        cpu_v3, a_cpu2 = swap_val(cpu_v, "?", DIM)
        db_v3, a_db2 = swap_val(db_v, "?", DIM)
        fade_tail = []
        for r in rows[3:]:
            fade_tail.extend([FadeOut(r[0]), FadeOut(r[1]), FadeOut(r[2])])
        say("Giả sử cảnh báo đỏ lại bật. Có suy ra được CPU quá tải không?",
            [ReplacementTransform(title, t3), FadeOut(banner), a_alr, a_cpu2, a_db2, *fade_tail],
            hold=5.0, mark="trap")
        title = t3
        alr_v = alr_v2
        cpu_v = cpu_v3
        db_v = db_v3

        noeq = Text("khẳng định hệ quả — không hợp lệ", font=BODY_FONT, font_size=22, color=WARN)
        noeq.move_to([0, -1.70, 0])
        say("Đố bạn: từ c kéo theo a và a, suy ra c được không? Viết có hoặc không ở bình luận, mình sẽ đọc hết.",
            [FadeIn(noeq)], hold=5.6, mark="puzzle")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_inference.txt")
