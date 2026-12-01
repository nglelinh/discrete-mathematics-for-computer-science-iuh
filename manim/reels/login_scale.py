"""Reel 9:16 — TaskFlow 1 triệu DAU: năm sự cố, năm phép đếm (bài 09-10)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2

# (left label, bad, good)
ROWS = [
    ("Pool", "200 kết nối?", "L = 4"),
    ("QA", "144 ca", "~16 pairwise"),
    ("Phiên", "INT32", "UUID v4"),
    ("Email", "????", "UTF-8"),
    ("Metric", "1.000.000", "12 series"),
]
RY = [2.70, 1.55, 0.40, -0.75, -1.90]


def row(i, on=False, show_good=False):
    lab, bad, good = ROWS[i]
    y = RY[i]
    box = RoundedRectangle(
        width=8.20, height=1.00, corner_radius=0.12,
        color=GOLD if on else SOFT, fill_color=CELL, fill_opacity=1, stroke_width=2.0,
    )
    box.move_to([0, y, 0])
    tlab = Text(lab, font=BODY_FONT, font_size=18, color=GOLD if on else DIM)
    tlab.move_to([-3.15, y, 0])
    tbad = Text(bad, font=BODY_FONT, font_size=18, color=WARN if on else DIM)
    tbad.move_to([-0.35, y, 0])
    tgood = Text(good if show_good else "?", font=BODY_FONT, font_size=18, color=GOLD if show_good else DIM)
    tgood.move_to([2.70, y, 0])
    arrow = Text("→", font=BODY_FONT, font_size=20, color=SOFT if show_good else DIM)
    arrow.move_to([1.25, y, 0])
    return VGroup(box, tlab, tbad, arrow, tgood)


class TaskFlowLogin(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("1 triệu DAU, năm sự cố")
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

        # ---- hook: four alerts ----
        msgs = VGroup(
            Text("SRE:  login timeout,  200 kết nối", font=BODY_FONT, font_size=20, color=WARN),
            Text("Support:  email tiếng Nhật  ????", font=BODY_FONT, font_size=20, color=INK),
            Text("QA:  OAuth lỗi trên Safari", font=BODY_FONT, font_size=20, color=INK),
            Text("SRE:  Prometheus OOM,  nhãn user_id?", font=BODY_FONT, font_size=20, color=WARN),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([0, 0.55, 0])
        say(
            "Sáng nay TaskFlow, một triệu người dùng mỗi ngày. Bốn tin nhắn cùng lúc: timeout, email chấm hỏi, Safari OAuth, Prometheus tràn bộ nhớ.",
            [FadeIn(msgs)],
            mark="hook",
        )

        # ---- board of 5 ----
        retitle("Năm chữ ký toán")
        board = VGroup(*[row(i, on=False, show_good=False) for i in range(5)])
        say(
            "Không phải một lỗi. Năm sự cố độc lập, mỗi cái là chữ ký toán đã học: pool, tổ hợp, sinh nhật, mã hóa, lực lượng.",
            [FadeOut(msgs), FadeIn(board)],
            mark="board",
        )

        # helper to swap one row on the board
        def light(i, *extra):
            nonlocal board
            new_board = VGroup(*[
                row(j, on=(j == i), show_good=(j < i or j == i))
                for j in range(5)
            ])
            anims = [FadeTransform(board, new_board), *extra]
            board = new_board
            return anims

        # ---- pool ----
        retitle("Định luật Little")
        calc1 = Text("L  =  400 × 0,01  =  4", font=BODY_FONT, font_size=22, color=GOLD)
        # don't add calc below board — would hit safe bottom. Put nothing extra; the row shows L=4.
        say(
            "Cao điểm 400 lượt đăng nhập mỗi giây, mỗi lượt 10 mili giây. L bằng 4 kết nối bận. Trần 200 không phải câu trả lời.",
            light(0),
            mark="pool",
        )

        # ---- QA ----
        retitle("144 ca, hay 16?")
        say(
            "Ba trình duyệt, ba hệ điều hành, bốn ngôn ngữ, hai OAuth, hai mạng: 144 cấu hình vét cạn. Pairwise chỉ cần khoảng 16 ca, vẫn phủ Safari cộng OAuth.",
            light(1),
            mark="qa",
        )

        # ---- session ----
        retitle("INT32 không đủ")
        say(
            "Hai trăm nghìn phiên đang mở. Ngưỡng 50% của INT32 chỉ khoảng 77.000. Xác suất va chạm khoảng 99%. Đổi sang UUID phiên bản 4.",
            light(2),
            mark="session",
        )

        # ---- utf-8 ----
        retitle("Ba byte, không phải một")
        say(
            "Chữ Đông 東 trong UTF-8 là ba byte: E6 9D B1. Cột latin1 chỉ chứa một byte, cắt thành dấu chấm hỏi. Thống nhất UTF-8 từ API tới email.",
            light(3),
            mark="utf",
        )

        # ---- metric ----
        retitle("1 triệu nhãn?")
        say(
            "Gắn user_id vào metric: một triệu chuỗi thời gian, Prometheus tràn RAM. Đổi sang auth_method nhân status_code: tối đa 12 chuỗi.",
            light(4),
            mark="metric",
        )

        # ---- wrap ----
        retitle("Năm phép đếm")
        wrap = Text("1 triệu DAU  không cần  1 triệu lời giải", font=BODY_FONT, font_size=22, color=GOLD)
        wrap.move_to([0, 3.85, 0])
        # 3.85 might be close to take 5.88 — OK. Board stays.
        say(
            "Một triệu người dùng không đòi một triệu lời giải phức tạp. Chỉ cần năm phép đếm trên giấy, trước khi mở cổng production.",
            [FadeIn(wrap)],
            mark="wrap",
        )

        # ---- moral ----
        retitle("Chặn cận trên")
        moral = VGroup(
            Text("Kết nối, ca kiểm thử, bộ nhớ metric:", font=BODY_FONT, font_size=22, color=INK),
            Text("mỗi thứ phải có cận trên tường minh.", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.24).move_to([0, 0.45, 0])
        say(
            "Mọi tài nguyên hữu hạn phải được chặn bằng một đại lượng: lambda nhân W, số ca pairwise, 122 bit ngẫu nhiên, UTF-8, lực lượng nhãn.",
            [FadeOut(board), FadeOut(wrap), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("auth_method × status_code = 12.", font=BODY_FONT, font_size=22, color=INK),
            Text("Thêm nhãn country, 200 giá trị.", font=BODY_FONT, font_size=22, color=SOFT),
            Text("Tối đa bao nhiêu time-series?", font=BODY_FONT, font_size=24, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.45, 0])
        say(
            "Đố bạn: nếu gắn thêm nhãn country gồm 200 giá trị vào metric auth_method nhân status_code, tối đa bao nhiêu time-series? Viết một số ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_login_scale.txt")
