"""Reel 9:16 — Bộ cộng lan truyền nhớ (ripple-carry) và phép trừ bù 2, mô phỏng, bài 13-07."""
from circuit_lib import *
from common import *


def fa_sum(a, b, cin):
    return a ^ b ^ cin


def fa_cout(a, b, cin):
    return (a & b) | ((a ^ b) & cin)


def rca(a_bits, b_bits, c0=0):
    """a_bits, b_bits: LSB first. Trả (s_bits LSB first, carries c0..cn)."""
    s, carries = [], [c0]
    c = c0
    for i in range(len(a_bits)):
        si = fa_sum(a_bits[i], b_bits[i], c)
        c = fa_cout(a_bits[i], b_bits[i], c)
        s.append(si)
        carries.append(c)
    return s, carries


s, c = rca([1, 0, 1, 0], [1, 1, 0, 0], 0)
assert s == [0, 0, 0, 1] and c == [0, 1, 1, 1, 0]
s, c = rca([1, 1, 0, 1], [0, 1, 1, 0], 0)
assert s == [1, 0, 0, 0] and c[-1] == 1
s, c = rca([1, 0, 1, 0], [0, 0, 1, 1], 1)
assert s == [0, 1, 0, 0] and c[-1] == 1


def fa_box(label="FA", w=2.15, h=0.92):
    r = RoundedRectangle(
        width=w, height=h, corner_radius=0.10,
        color=WHITE, stroke_width=2.8, fill_color=CELL, fill_opacity=1,
    )
    t = Text(label, font=FONT, font_size=22, color=GOLD).move_to(r.get_center())
    g = VGroup(r, t)
    g.body, g.tag = r, t
    g.w, g.h = w, h
    return g


def _cap(l1, l2, y=-4.55):
    t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
    t2 = Text(l2, font=FONT, font_size=21, color=GOLD)
    if t2.width > 7.6:
        t2.scale_to_fit_width(7.6)
    return VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to([0, y, 0])


class RippleCarry(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Bộ cộng lan truyền nhớ", 42, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        sub = para("Ripple-carry adder  ·  bốn full adder mắc nối tiếp", size=26, color=DIM, y=5.55)
        self.play(FadeIn(sub), run_time=0.4)
        hook = para(
            "Bit thấp ở dưới. Mình cho tín hiệu chạy từ FA0 lên FA3,\n"
            "xem bit nhớ lan từng bậc — rồi dùng cùng mạch để trừ.",
            size=24, color=DIM, y=5.38,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(5.0)
        self.play(FadeOut(sub), FadeOut(hook), run_time=0.3)

        c = swap_cap(self, c, cap("Theo dõi nhớ chạy trên mạch", 34, GOLD))
        m.add("sim")

        ys = [-1.35, 0.15, 1.65, 3.15]  # FA0..FA3, LSB dưới
        boxes, sw_a, sw_b, lp_s = [], [], [], []
        wa, wb, ws = [], [], []
        for i, y in enumerate(ys):
            box = fa_box(f"FA{i}").move_to([0.35, y, 0])
            a = Switch(f"A{i}", font_size=18, box=0.50).move_to([-3.55, y + 0.20, 0])
            b = Switch(f"B{i}", font_size=18, box=0.50).move_to([-2.35, y - 0.20, 0])
            s = Lamp(f"S{i}", name_side=RIGHT, font_size=20, r=0.28)
            s.shift(np.array([3.35, y, 0.0]) - s.body.get_center())
            boxes.append(box)
            sw_a.append(a)
            sw_b.append(b)
            lp_s.append(s)
            wa.append(polyline(a.port() + RIGHT * 0.04, box.get_left() + LEFT * 0.0 + UP * 0.20))
            wb.append(polyline(b.port() + RIGHT * 0.04, box.get_left() + LEFT * 0.0 + DOWN * 0.20))
            ws.append(polyline(box.get_right() + RIGHT * 0.02, s.port() - RIGHT * 0.04))

        sw_c0 = Switch("C0", font_size=18, box=0.50).move_to([0.35, -2.55, 0])
        lp_c4 = Lamp("C4", name_side=UP, font_size=20, r=0.28)
        lp_c4.shift(np.array([0.35, 4.25, 0.0]) - lp_c4.body.get_center())

        wc = []
        wc.append(polyline(sw_c0.body.get_top() + UP * 0.04, boxes[0].get_bottom() + DOWN * 0.02))
        for i in range(3):
            wc.append(polyline(boxes[i].get_top() + UP * 0.02, boxes[i + 1].get_bottom() + DOWN * 0.02))
        wc.append(polyline(boxes[3].get_top() + UP * 0.02, lp_c4.body.get_bottom() + DOWN * 0.02))

        note = para("Bit thấp (cột 0) ở dưới. Nhớ đi từ dưới lên.", size=22, color=DIM, y=-3.55)
        self.play(FadeIn(sw_c0), FadeIn(note), run_time=0.4)
        self.wait(1.0)
        for i in range(4):
            self.play(
                FadeIn(boxes[i]), FadeIn(sw_a[i]), FadeIn(sw_b[i]), FadeIn(lp_s[i]),
                Create(wa[i]), Create(wb[i]), Create(ws[i]), Create(wc[i]),
                run_time=0.55,
            )
            self.wait(0.55)
        self.play(Create(wc[4]), FadeIn(lp_c4), run_time=0.45)
        self.wait(1.6)
        self.play(FadeOut(note), run_time=0.3)

        all_paths = wa + wb + ws + wc
        badges = {f"c{i}": [None] for i in range(5)}
        result = [None]

        def clear_extra():
            mobs = [b[0] for b in badges.values() if b[0] is not None]
            if result[0] is not None:
                mobs.append(result[0])
                result[0] = None
            if mobs:
                self.play(*[FadeOut(x) for x in mobs], run_time=0.28)
            for b in badges.values():
                b[0] = None

        def set_inputs(A, B, c0):
            for i in range(4):
                sw_a[i].set(self, A[i], rt=0.18)
                sw_b[i].set(self, B[i], rt=0.18)
            sw_c0.set(self, c0, rt=0.2)

        def reset_outputs():
            reset_paths(self, *all_paths, rt=0.28)
            for i in range(4):
                if lp_s[i].value != 0:
                    lp_s[i].set(self, 0, rt=0.15)
            if lp_c4.value != 0:
                lp_c4.set(self, 0, rt=0.15)

        def ripple(A, B, c0, hold_stage=2.6, final_hold=8.0, lines=None, key=None):
            s_bits, carries = rca(A, B, c0)
            if key:
                m.add(key)
            set_inputs(A, B, c0)
            self.wait(0.8)
            # C0 đi vào FA0
            travel(
                self, wc[0], c0, rt=1.05,
                badge=badges["c0"], badge_at=0.45, badge_nudge=LEFT * 0.42,
            )
            for i in range(4):
                if result[0] is not None:
                    self.play(FadeOut(result[0]), run_time=0.2)
                    result[0] = None
                travel_many(self, [(wa[i], A[i]), (wb[i], B[i])], rt=0.7)
                flash_gate(self, boxes[i], GOLD if (s_bits[i] or carries[i + 1]) else DIM, rt=0.35)
                travel(self, ws[i], s_bits[i], rt=0.65)
                lp_s[i].set(self, s_bits[i], rt=0.2)
                # nhớ chạy lên tầng sau — chậm hơn để thấy độ trễ
                nudge = LEFT * 0.42 if i < 3 else RIGHT * 0.40
                travel(
                    self, wc[i + 1], carries[i + 1], rt=1.15,
                    badge=badges[f"c{i+1}"], badge_at=0.55, badge_nudge=nudge,
                )
                if i == 3:
                    lp_c4.set(self, carries[4], rt=0.2)
                if lines and i < len(lines):
                    if result[0] is not None:
                        self.play(FadeOut(result[0]), run_time=0.2)
                        result[0] = None
                    msg = _cap(*lines[i])
                    self.play(FadeIn(msg), run_time=0.25)
                    result[0] = msg
                self.wait(hold_stage)
            if lines and len(lines) > 4:
                if result[0] is not None:
                    self.play(FadeOut(result[0]), run_time=0.2)
                msg = _cap(*lines[4])
                self.play(FadeIn(msg), run_time=0.3)
                result[0] = msg
            self.wait(final_hold)
            return s_bits, carries

        # ---- Cộng 1011 + 0110 ----
        A_add = [1, 1, 0, 1]  # LSB first, 1011
        B_add = [0, 1, 1, 0]  # 0110
        add_lines = [
            ("Cột 0:  1 + 0 + C0=0  →  S0=1, nhớ 0.", "Nhớ 0 đi lên FA1. Tầng trên phải chờ."),
            ("Cột 1:  1 + 1 + 0  →  S1=0, nhớ 1.", "Nhớ 1 bắt đầu lan — nhìn dây vàng đi lên."),
            ("Cột 2:  0 + 1 + 1  →  S2=0, nhớ 1.", "Nhớ vẫn là 1, tiếp tục chạy lên FA3."),
            ("Cột 3:  1 + 0 + 1  →  S3=0, nhớ C4=1.", "Nhớ đã đi hết bốn tầng, ra đèn C4."),
            ("1011 + 0110 = 10001₂  =  17.", "Nhớ phải «chạy bộ» qua từng FA, độ trễ khoảng n · t_FA."),
        ]
        ripple(A_add, B_add, 0, hold_stage=7.5, final_hold=14.0, lines=add_lines, key="ex_add")

        # Reset, rồi trừ 5 − 3
        clear_extra()
        reset_outputs()
        c = swap_cap(self, c, cap("Cùng mạch, làm phép trừ 5 − 3", 34, GOLD))
        m.add("ex_sub")
        intro = _cap(
            "Không cần mạch trừ riêng:  A − B = A + ~B + 1.",
            "A = 0101₂ (5).  B = 0011₂ (3).  Mình đảo B và đặt C0 = 1.",
        )
        self.play(FadeIn(intro), run_time=0.35)
        result[0] = intro
        self.wait(5.5)
        # Đảo B: 0011 → 1100  (LSB 1100? B=0011 LSB=[1,1,0,0], ~B=[0,0,1,1] viết 1100)
        B_orig = [1, 1, 0, 0]
        B_inv = [0, 0, 1, 1]
        A_sub = [1, 0, 1, 0]
        for i in range(4):
            sw_a[i].set(self, A_sub[i], rt=0.15)
            sw_b[i].set(self, B_orig[i], rt=0.15)
        sw_c0.set(self, 0, rt=0.15)
        self.wait(1.2)
        self.play(FadeOut(intro), run_time=0.3)
        result[0] = None
        flip_note = para("Đảo từng bit của B, bật C0 lên 1.", size=22, color=GOLD, y=-4.55)
        self.play(FadeIn(flip_note), run_time=0.25)
        for i in range(4):
            sw_b[i].set(self, B_inv[i], rt=0.25)
            self.wait(0.15)
        sw_c0.set(self, 1, rt=0.3)
        self.wait(1.0)
        self.play(FadeOut(flip_note), run_time=0.3)

        sub_lines = [
            ("Cột 0:  1 + 0 + C0=1  →  S0=0, nhớ 1.", "~B0=0. Có C0=1 nên nhớ đi lên ngay."),
            ("Cột 1:  0 + 0 + 1  →  S1=1, nhớ 0.", "S1 sáng. Nhớ 0 đi tiếp."),
            ("Cột 2:  1 + 1 + 0  →  S2=0, nhớ 1.", "HA của cột 2 nhớ, C3 = 1 đi lên."),
            ("Cột 3:  0 + 1 + 1  →  S3=0, nhớ C4=1.", "Bốn bit thấp là 0010₂."),
            ("0101 + 1100 + 1  =  10010₂.", "Lấy 4 bit thấp: 0010₂ = 2.  Đúng 5 − 3."),
        ]
        ripple(A_sub, B_inv, 1, hold_stage=7.0, final_hold=12.0, lines=sub_lines)

        wipe(self, keep=[c])
        c = swap_cap(self, c, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Mình vừa xem nhớ chạy từng bậc, rồi lấy cùng mạch để trừ.", size=24, color=DIM, y=2.55)
        r1 = para(
            "Nhớ đi từ bit thấp lên bit cao.\nTầng sau phải chờ tầng trước — độ trễ khoảng n · t_FA.",
            size=28, color=WHITE, y=1.15,
        )
        r2 = para("Muốn trừ: đảo B, đặt C0 = 1. 5 − 3 = 2.", size=30, color=GOLD, y=-0.35)
        r3 = para("Khi n lớn, có cách tính nhớ song song: carry lookahead.", size=26, color=DIM, y=-1.85)
        self.play(FadeIn(r0), run_time=0.4)
        self.wait(2.0)
        self.play(FadeIn(r1), run_time=0.45)
        self.wait(4.5)
        self.play(FadeIn(r2), run_time=0.45)
        self.wait(3.5)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(3.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_ripple_carry.txt")
