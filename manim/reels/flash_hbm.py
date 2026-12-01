"""Reel 9:16 — Tính tay lưu lượng HBM FlashAttention vs Attention chuẩn (10-05)."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)

PAD = 12.2
BASE = -1.70
# bar heights: 16.78 vs 1.05  ->  3.20 vs 0.20
SCALE = 3.20 / 16.78


def io_bar(millions, x, color, lab, nlab):
    h = max(millions * SCALE, 0.22)
    rect = RoundedRectangle(
        width=1.90, height=h, corner_radius=0.08,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
    )
    rect.move_to([x, BASE + h / 2, 0])
    name = Text(lab, font=BODY_FONT, font_size=16, color=SOFT)
    name.next_to(rect, DOWN, buff=0.12)
    num = Text(nlab, font=BODY_FONT, font_size=18, color=color)
    num.next_to(rect, UP, buff=0.12)
    return VGroup(rect, name, num)


class FlashHbm(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)
        title = make_title("Lưu lượng HBM")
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
        hook = VGroup(
            Text("N  =  4.096 token,    d  =  64", font=BODY_FONT, font_size=24, color=GOLD),
            Text("Attention chuẩn ghi ma trận N × N ra HBM.", font=BODY_FONT, font_size=20, color=INK),
            Text("Bao nhiêu phần tử?  Chia khối tiết kiệm mấy lần?", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Chuỗi 4.096 token, chiều ẩn 64. Attention chuẩn ghi một ma trận N nhân N ra bộ nhớ HBM. Bao nhiêu phần tử? Chia khối tiết kiệm được mấy lần?",
            [FadeIn(hook)],
            mark="hook",
        )

        # ---- N×N count ----
        retitle("Ma trận điểm")
        sq = RoundedRectangle(
            width=3.40, height=3.40, corner_radius=0.12,
            color=WARN, fill_color=CELL, fill_opacity=1, stroke_width=2.5,
        )
        sq.move_to([0, 0.85, 0])
        sq_lab = Text("N  ×  N", font=BODY_FONT, font_size=26, color=WARN)
        sq_lab.move_to([0, 1.25, 0])
        sq_num = Text("16.777.216", font=BODY_FONT, font_size=28, color=GOLD)
        sq_num.move_to([0, 0.45, 0])
        sq_cap = Text("≈  16,78 triệu phần tử  (S và P)", font=BODY_FONT, font_size=18, color=SOFT)
        sq_cap.move_to([0, -1.45, 0])
        say(
            "N nhân N bằng 4.096 bình phương, đúng 16 triệu 777 nghìn 216, khoảng 16,78 triệu phần tử. Cả ma trận điểm S lẫn ma trận softmax P đều từng đó.",
            [FadeOut(hook), FadeIn(sq), FadeIn(sq_lab), FadeIn(sq_num), FadeIn(sq_cap)],
            mark="square",
        )

        # ---- bottleneck ----
        retitle("Nút thắt HBM")
        bn = VGroup(
            Text("SRAM nhỏ, nhanh.", font=BODY_FONT, font_size=24, color=GOLD),
            Text("HBM lớn, chậm hàng chục lần.", font=BODY_FONT, font_size=24, color=WARN),
            Text("Điểm nghẽn là số byte qua lại, không phải FLOPs.", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Trên GPU, SRAM trên chip rất nhỏ nhưng nhanh. HBM chậm hơn hàng chục lần. Điểm nghẽn thật sự là số byte đi qua lại, không phải số phép nhân.",
            [FadeOut(sq), FadeOut(sq_lab), FadeOut(sq_num), FadeOut(sq_cap), FadeIn(bn)],
            mark="bottleneck",
        )

        # ---- tiling formula ----
        retitle("Chia khối SRAM")
        tile = VGroup(
            Text("M  =  65.536 phần tử vừa khít SRAM", font=BODY_FONT, font_size=20, color=SOFT),
            Text("IO Flash  =  Θ(N² d² / M)", font=BODY_FONT, font_size=26, color=GOLD),
            Text("d  =  64,    d²  =  4.096", font=BODY_FONT, font_size=22, color=INK),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "FlashAttention chia khối vừa khít SRAM, M bằng 65.536 phần tử. Lưu lượng HBM còn bậc N bình phương nhân d bình phương, chia M. d bằng 64, nên d bình phương bằng 4.096.",
            [FadeOut(bn), FadeIn(tile)],
            mark="tile",
        )

        # ---- ratio ----
        retitle("Tỷ số")
        ratio = VGroup(
            Text("d² / M  =  4.096 / 65.536", font=BODY_FONT, font_size=24, color=INK),
            Text("=  1 / 16", font=BODY_FONT, font_size=40, color=GOLD),
        ).arrange(DOWN, buff=0.32).move_to([0, 0.70, 0])
        say(
            "Tỷ số d bình phương trên M: 4.096 chia 65.536, đúng bằng 1 trên 16. Lưu lượng HBM còn một phần mười sáu so với ghi ma trận N nhân N.",
            [FadeOut(tile), FadeIn(ratio)],
            mark="ratio",
        )

        # ---- bars ----
        retitle("Giảm 16 lần")
        bar_std = io_bar(16.78, -2.10, WARN, "chuẩn", "16,78 triệu")
        bar_fa = io_bar(1.05, 2.10, GOLD, "Flash", "1,05 triệu")
        say(
            "Cùng N, cùng d: Attention chuẩn khoảng 16,78 triệu phần tử trên HBM, Flash còn khoảng 1,05 triệu. Giảm đúng 16 lần.",
            [FadeOut(ratio), FadeIn(bar_std), FadeIn(bar_fa)],
            mark="bars",
        )

        # ---- two block stats ----
        retitle("Hai thống kê")
        b1 = RoundedRectangle(width=3.20, height=2.40, corner_radius=0.12, color=GOLD, fill_color=CELL, fill_opacity=1, stroke_width=2.4)
        b1.move_to([-2.00, 0.70, 0])
        b2 = RoundedRectangle(width=3.20, height=2.40, corner_radius=0.12, color=GOLD, fill_color=CELL, fill_opacity=1, stroke_width=2.4)
        b2.move_to([2.00, 0.70, 0])
        t1 = VGroup(
            Text("khối 1", font=BODY_FONT, font_size=18, color=SOFT),
            Text("m1  =  2", font=BODY_FONT, font_size=24, color=GOLD),
            Text("L1  =  1", font=BODY_FONT, font_size=24, color=INK),
        ).arrange(DOWN, buff=0.18).move_to([-2.00, 0.70, 0])
        t2 = VGroup(
            Text("khối 2", font=BODY_FONT, font_size=18, color=SOFT),
            Text("m2  =  3", font=BODY_FONT, font_size=24, color=GOLD),
            Text("L2  =  1", font=BODY_FONT, font_size=24, color=INK),
        ).arrange(DOWN, buff=0.18).move_to([2.00, 0.70, 0])
        stats_cap = Text("m : max hàng,    L : tổng chuẩn hóa", font=BODY_FONT, font_size=16, color=SOFT)
        stats_cap.move_to([0, -1.45, 0])
        say(
            "Softmax online giữ hai thống kê trên mỗi khối: m là max theo hàng, ell là tổng chuẩn hóa. Khối 1: m bằng 2, ell bằng 1. Khối 2: m bằng 3, ell bằng 1.",
            [FadeOut(bar_std), FadeOut(bar_fa), FadeIn(b1), FadeIn(b2), FadeIn(t1), FadeIn(t2), FadeIn(stats_cap)],
            mark="stats",
        )

        # ---- merge ----
        retitle("Gộp nghiệm con")
        merge = VGroup(
            Text("m  =  max(2, 3)  =  3", font=BODY_FONT, font_size=26, color=GOLD),
            Text("L  =  e^(2−3)·1  +  e^(3−3)·1", font=BODY_FONT, font_size=20, color=INK),
            Text("=  1/e  +  1  ≈  1,368", font=BODY_FONT, font_size=26, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Gộp như chia để trị: m mới là max của 2 và 3, bằng 3. Ell mới bằng e mũ 2 trừ 3 nhân 1, cộng e mũ 0 nhân 1. Một trên e cộng 1, khoảng 1,368.",
            [FadeOut(b1), FadeOut(b2), FadeOut(t1), FadeOut(t2), FadeOut(stats_cap), FadeIn(merge)],
            mark="merge",
        )

        # ---- moral ----
        retitle("Cùng kết quả")
        moral = VGroup(
            Text("Kết quả khớp attention chuẩn.", font=BODY_FONT, font_size=22, color=INK),
            Text("Tư duy truy hồi không đổi.", font=BODY_FONT, font_size=22, color=GOLD),
            Text("Chỉ đổi đại lượng chi phí: lưu lượng HBM.", font=BODY_FONT, font_size=20, color=SOFT),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Kết quả khớp attention chuẩn, từng phần tử. Tư duy truy hồi của chương không đổi; điểm khác là đại lượng chi phí lúc này đo lưu lượng HBM, đúng nút thắt trên GPU.",
            [FadeOut(merge), FadeIn(moral)],
            mark="moral",
        )

        # ---- puzzle ----
        retitle("Đố bạn")
        q = VGroup(
            Text("Nếu N tăng lên 8.192,", font=BODY_FONT, font_size=22, color=INK),
            Text("cùng d  =  64  và  M  =  65.536,", font=BODY_FONT, font_size=20, color=SOFT),
            Text("hệ số giảm lưu lượng còn 16 lần không?", font=BODY_FONT, font_size=22, color=GOLD),
        ).arrange(DOWN, buff=0.28).move_to([0, 0.55, 0])
        say(
            "Đố bạn: nếu N tăng lên 8.192, cùng d bằng 64 và M bằng 65.536, hệ số giảm lưu lượng còn 16 lần không? Vì sao? Viết câu trả lời ở bình luận, mình sẽ đọc hết.",
            [FadeOut(moral), FadeIn(q)],
            mark="puzzle",
        )

        self.wait(0.4)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_flash_hbm.txt")
