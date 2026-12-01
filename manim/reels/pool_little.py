"""Reel 9:16 — Little's Law: 10.000 người dùng, chỉ 5 kết nối bận (bài 09-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 9.5


def slot(pos, color=SOFT, fill=False, v=""):
    box = RoundedRectangle(
        width=1.05, height=1.05, corner_radius=0.12,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.2,
    )
    box.move_to(pos)
    parts = [box]
    if v:
        t = Text(v, font=BODY_FONT, font_size=22, color=color if fill else INK)
        t.move_to(pos)
        parts.append(t)
    return VGroup(*parts)


def row_slots(n, y, color=SOFT, gap=0.18, width=1.05):
    span = n * width + (n - 1) * gap
    ox = -span / 2 + width / 2
    items = []
    for j in range(n):
        items.append(slot([ox + j * (width + gap), y, 0], color=color))
    return items


class LittlePool(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("10.000 người, 200 kết nối?")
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

        users = Text("10.000  người dùng", font=BODY_FONT, font_size=32, color=INK)
        if users.width > 8.1:
            users.scale_to_fit_width(8.1)
        users.move_to([0, 3.20, 0])
        pool200 = Text("pool  =  200", font=BODY_FONT, font_size=32, color=WARN)
        pool200.move_to([0, 1.90, 0])
        p99 = Text("P99  12 ms  →  340 ms", font=BODY_FONT, font_size=24, color=WARN)
        if p99.width > 8.1:
            p99.scale_to_fit_width(8.1)
        p99.move_to([0, 0.70, 0])
        say("Mười nghìn người dùng. Đặt pool 200 cho chắc. P99 nhảy từ 12 lên 340 mili giây. Lớn hơn mà chậm hơn?",
            [FadeIn(users), FadeIn(pool200), FadeIn(p99)], hold=5.2, mark="hook")

        t2 = make_title("Thời gian nghĩ")
        think = Text("mỗi người bấm một lần / 20 giây", font=BODY_FONT, font_size=24, color=GOLD)
        if think.width > 8.1:
            think.scale_to_fit_width(8.1)
        think.move_to([0, 0.70, 0])
        say("Phần lớn thời gian họ đang đọc màn hình. Trung bình 20 giây mới bấm một lần, không phải mười nghìn kết nối cùng lúc.",
            [ReplacementTransform(title, t2), FadeOut(pool200), FadeOut(p99), FadeIn(think)],
            hold=5.4, mark="think")
        title = t2

        t3 = make_title("Request mỗi giây")
        api = Text("10.000  /  20  =  500  req/s", font=BODY_FONT, font_size=28, color=GOLD)
        if api.width > 8.1:
            api.scale_to_fit_width(8.1)
        api.move_to(think)
        say("Mười nghìn chia 20 giây: 500 request API mỗi giây. Đó là tốc độ thật sự đến máy chủ.",
            [ReplacementTransform(title, t3), FadeTransform(think, api)],
            hold=5.2, mark="api")
        title = t3

        t4 = make_title("Hai câu SQL")
        sql = Text("500  ×  2  =  1.000  query/s", font=BODY_FONT, font_size=28, color=GOLD)
        if sql.width > 8.1:
            sql.scale_to_fit_width(8.1)
        sql.move_to(api)
        note = Text("λ  =  1.000  query/s", font=BODY_FONT, font_size=22, color=SOFT)
        note.move_to([0, -0.40, 0])
        say("Mỗi request chạy hai câu SQL. Thông lượng xuống DB: 1.000 query mỗi giây. Đó là lambda.",
            [ReplacementTransform(title, t4), FadeTransform(api, sql), FadeIn(note)],
            hold=5.2, mark="sql")
        title = t4

        t5 = make_title("Mỗi câu 5 ms")
        ww = Text("W  =  5 ms  =  0,005 s", font=BODY_FONT, font_size=28, color=GOLD)
        if ww.width > 8.1:
            ww.scale_to_fit_width(8.1)
        ww.move_to(sql)
        say("Khi pool còn hợp lý, mỗi câu SQL mất 5 mili giây. Đó là W: thời gian một query nằm trong hệ thống.",
            [ReplacementTransform(title, t5), FadeTransform(sql, ww)],
            hold=5.2, mark="hold")
        title = t5

        t6 = make_title("Little's Law")
        law = Text("L  =  λ × W  =  1.000 × 0,005  =  5", font=BODY_FONT, font_size=24, color=GOLD)
        if law.width > 8.1:
            law.scale_to_fit_width(8.1)
        law.move_to(ww)
        say("Định luật Little: L bằng lambda nhân W. Một nghìn nhân 0,005 ra đúng 5. Trung bình chỉ năm kết nối đang bận.",
            [ReplacementTransform(title, t6), FadeTransform(ww, law), FadeOut(users), FadeOut(note)],
            hold=5.4, mark="little")
        title = t6

        t7 = make_title("Năm ô, không phải 200")
        # 5 gold busy slots at y=3.05 (below take 5.88). users is at 3.20 — OVERLAP if users still there!
        # Fade users (and note) before slots.
        busy = row_slots(5, 3.05, color=GOLD, gap=0.22)
        for s in busy:
            # add a small "bận" or leave empty gold
            pass
        blab = Text("5 kết nối bận", font=BODY_FONT, font_size=18, color=GOLD)
        blab.move_to([0, 2.20, 0])
        bad = Text("200  là ảo giác", font=BODY_FONT, font_size=24, color=WARN)
        bad.move_to([0, -0.40, 0])
        say("Năm ô vàng đang bận. Không phải hai trăm. Con số 10.000 người đã biến thành ảo giác kích thước pool.",
            [ReplacementTransform(title, t7)]
            + [FadeIn(s) for s in busy] + [FadeIn(blab), FadeIn(bad)],
            hold=5.4, mark="boom")
        title = t7

        t8 = make_title("Trần HikariCP")
        hik = Text("8 lõi  ×  2  +  1 SSD  =  17", font=BODY_FONT, font_size=26, color=GOLD)
        if hik.width > 8.1:
            hik.scale_to_fit_width(8.1)
        hik.move_to(law)
        cap = Text("trần hiệu quả của máy DB", font=BODY_FONT, font_size=18, color=SOFT)
        cap.move_to([0, -0.95, 0])
        say("Công thức HikariCP: 8 lõi nhân 2, cộng 1 SSD, trần khoảng 17 kết nối cho cả máy chủ PostgreSQL.",
            [ReplacementTransform(title, t8), FadeTransform(law, hik), FadeOut(bad), FadeIn(cap)],
            hold=5.2, mark="hikari")
        title = t8

        t9 = make_title("Vì sao 200 lại chậm")
        why = Text("200 tiến trình  →  tranh CPU  →  W phình", font=BODY_FONT, font_size=24, color=WARN)
        if why.width > 8.1:
            why.scale_to_fit_width(8.1)
        why.move_to(hik)
        say("Hai trăm tiến trình backend không tạo thêm lõi CPU. Chúng chỉ tranh CPU, đổi ngữ cảnh, làm W phình ra — P99 tăng.",
            [ReplacementTransform(title, t9), FadeTransform(hik, why), FadeOut(cap)],
            hold=5.4, mark="why")
        title = t9

        t10 = make_title("Đếm đúng đại lượng")
        moral = Text("Đếm λ và W, không đếm người đang mở trình duyệt.", font=BODY_FONT, font_size=22, color=GOLD)
        if moral.width > 8.1:
            moral.scale_to_fit_width(8.1)
        moral.move_to(why)
        say("Người dùng đồng thời đếm người. Lambda đếm query mỗi giây. Pool đếm kết nối đang bận. Ba thứ khác nhau.",
            [ReplacementTransform(title, t10), FadeTransform(why, moral)],
            hold=5.2, mark="moral")
        title = t10

        t11 = make_title("Đố bạn")
        q = Text("Think time còn 10 giây,  L  =  ?", font=BODY_FONT, font_size=26, color=GOLD)
        if q.width > 8.1:
            q.scale_to_fit_width(8.1)
        q.move_to(moral)
        say("Đố bạn: nếu mỗi người bấm một lần mỗi 10 giây, các thông số kia giữ nguyên, L bằng bao nhiêu? Viết số ở bình luận, mình sẽ đọc hết.",
            [ReplacementTransform(title, t11), FadeTransform(moral, q), FadeOut(blab)],
            hold=5.6, mark="puzzle")
        title = t11

        self.wait(0.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_pool_little.txt")
