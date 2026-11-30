"""Reel 9:16 — Các cổng logic cơ bản (AND, OR, NOT, NAND, NOR, XOR, XNOR), bài 13-03."""
from circuit_lib import *
from common import *


def nand_gate(h=1.15, color=WHITE, stroke=GATE_W):
    base = and_gate(h=h, color=color, stroke=stroke)
    bubble_r = 0.11 * h + 0.05
    tip = np.array(base.get_right())
    bub = Circle(radius=bubble_r, color=color, stroke_width=stroke, fill_opacity=0)
    bub.move_to([tip[0] + bubble_r * 0.75, tip[1], 0])
    g = VGroup(base, bub)
    g.h, g.w = h, base.w + 1.6 * bubble_r
    g.in_y = base.in_y
    return g


def nor_gate(h=1.15, color=WHITE, stroke=GATE_W):
    base = or_gate(h=h, color=color, stroke=stroke)
    bubble_r = 0.11 * h + 0.05
    tip = np.array(base.get_right())
    bub = Circle(radius=bubble_r, color=color, stroke_width=stroke, fill_opacity=0)
    bub.move_to([tip[0] + bubble_r * 0.75, tip[1], 0])
    g = VGroup(base, bub)
    g.h, g.w = h, base.w + 1.6 * bubble_r
    g.in_y = base.in_y
    return g


def xnor_gate(h=1.15, color=WHITE, stroke=GATE_W):
    base = xor_gate(h=h, color=color, stroke=stroke)
    bubble_r = 0.11 * h + 0.05
    tip = np.array(base.get_right())
    bub = Circle(radius=bubble_r, color=color, stroke_width=stroke, fill_opacity=0)
    bub.move_to([tip[0] + bubble_r * 0.75, tip[1], 0])
    g = VGroup(base, bub)
    g.h, g.w = h, base.w + 1.6 * bubble_r
    g.in_y = base.in_y
    return g


def f_and(a, b):
    return a & b


def f_or(a, b):
    return a | b


def f_not(a, b=0):
    return 1 - a


def f_nand(a, b):
    return 1 - (a & b)


def f_nor(a, b):
    return 1 - (a | b)


def f_xor(a, b):
    return a ^ b


def f_xnor(a, b):
    return 1 - (a ^ b)


for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
    assert f_nand(a, b) == 1 - f_and(a, b)
    assert f_nor(a, b) == 1 - f_or(a, b)
    assert f_xnor(a, b) == 1 - f_xor(a, b)
assert f_not(0) == 1 and f_not(1) == 0


class BasicLogicGates(Scene):
    def construct(self):
        m = Marks(self)
        c = cap("Các cổng logic cơ bản", 40, GOLD)
        self.play(FadeIn(c), run_time=0.6)
        m.add("title")
        hook = para(
            "Hai công tắc A, B và một đèn Y.\n"
            "Mình lần lượt gắn từng cổng, bật mọi tổ hợp, xem đèn sáng khi nào.",
            size=24, color=DIM, y=5.45,
        )
        self.play(FadeIn(hook), run_time=0.45)
        self.wait(2.4)
        self.play(FadeOut(hook), run_time=0.3)

        # Shared workbench
        sw_a = Switch("A").move_to([-3.40, 2.20, 0])
        sw_b = Switch("B").move_to([-3.40, 0.10, 0])
        a_home = sw_a.get_center().copy()
        a_not = np.array([-3.40, 1.15, 0])
        lp = Lamp("Y", name_side=RIGHT)
        lp.shift(np.array([3.25, 1.15, 0]) - lp.body.get_center())
        self.play(FadeIn(sw_a), FadeIn(sw_b), FadeIn(lp), run_time=0.5)

        mid = -1.25
        parts = {"gate": None, "wires": [], "table": None, "live": None, "hint": None, "tag": None}
        result = [None]
        b_visible = [True]

        def clear_result():
            if result[0] is not None:
                self.play(FadeOut(result[0]), run_time=0.2)
                result[0] = None

        def show_cap(l1, l2=None, y=-4.65):
            clear_result()
            t1 = Text(l1, font=FONT, font_size=24, color=GOLD)
            if t1.width > 7.6:
                t1.scale_to_fit_width(7.6)
            if l2:
                t2 = Text(l2, font=FONT, font_size=22, color=GOLD)
                if t2.width > 7.6:
                    t2.scale_to_fit_width(7.6)
                msg = VGroup(t1, t2).arrange(DOWN, buff=0.12).move_to([0, y, 0])
            else:
                msg = t1.move_to([0, y, 0])
            self.play(FadeIn(msg), run_time=0.25)
            result[0] = msg

        def teardown():
            clear_result()
            mobs = []
            if parts["gate"] is not None:
                mobs.append(parts["gate"])
            if parts["tag"] is not None:
                mobs.append(parts["tag"])
            mobs.extend(parts["wires"])
            if parts["table"] is not None:
                mobs.append(parts["table"])
            if parts["live"] is not None and parts["live"].hl is not None:
                mobs.append(parts["live"].hl)
            if parts["hint"] is not None:
                mobs.append(parts["hint"])
            if mobs:
                self.play(*[FadeOut(x) for x in mobs], run_time=0.35)
            parts["gate"] = parts["tag"] = parts["table"] = parts["live"] = parts["hint"] = None
            parts["wires"] = []
            if lp.value != 0:
                lp.set(self, 0, rt=0.15)
            if sw_a.value != 0:
                sw_a.set(self, 0, rt=0.15)
            if sw_b.value != 0:
                sw_b.set(self, 0, rt=0.15)

        def hook_wires(gate, n_in):
            wires = []
            if n_in == 1:
                wa = polyline(sw_a.port() + RIGHT * 0.05, gate_in(gate, 0, 1))
                wy = polyline(gate_out(gate) + RIGHT * 0.02, lp.port() - RIGHT * 0.04)
                wires = [wa, wy]
            else:
                wa = elbow(sw_a.port() + RIGHT * 0.05, gate_in(gate, 0, 2), mid_x=mid)
                wb = elbow(sw_b.port() + RIGHT * 0.05, gate_in(gate, 1, 2), mid_x=mid)
                wy = polyline(gate_out(gate) + RIGHT * 0.02, lp.port() - RIGHT * 0.04)
                wires = [wa, wb, wy]
            return wires

        def set_b_visible(want):
            if want and not b_visible[0]:
                self.play(FadeIn(sw_b), sw_a.animate.move_to(a_home), run_time=0.4)
                b_visible[0] = True
            elif (not want) and b_visible[0]:
                self.play(FadeOut(sw_b), sw_a.animate.move_to(a_not), run_time=0.4)
                b_visible[0] = False

        def present(title, key, gate_factory, tag, intuition, fn, n_in, rows, holds, key_row=None, sim_n=None):
            teardown()
            c_new = swap_cap(self, c_holder[0], cap(title, 36, GOLD))
            c_holder[0] = c_new
            m.add(key)
            set_b_visible(n_in == 2)
            gate = gate_factory().move_to([0.45, 1.15, 0])
            gtag = Text(tag, font=FONT, font_size=16, color=DIM).next_to(gate, DOWN, buff=0.08)
            wires = hook_wires(gate, n_in)
            if n_in == 1:
                headers = ["A", "Y"]
                data = [[str(r[0]), str(r[1])] for r in rows]
            else:
                headers = ["A", "B", "Y"]
                data = [[str(r[0]), str(r[1]), str(r[2])] for r in rows]
            tbl = truth_table(headers, data, col_w=0.85, row_h=0.40, font_size=22)
            tbl.move_to([0, -2.70, 0])
            hint = para(intuition, size=22, color=GOLD, y=-4.45)
            self.play(FadeIn(gate), FadeIn(gtag), run_time=0.4)
            self.play(*[Create(w) for w in wires], FadeIn(tbl), run_time=0.55)
            self.play(FadeIn(hint), run_time=0.3)
            self.wait(1.35)
            self.play(FadeOut(hint), run_time=0.25)
            live = LiveTable(tbl)
            parts.update(gate=gate, wires=wires, table=tbl, live=live, hint=None, tag=gtag)

            n_sim = len(rows) if sim_n is None else sim_n
            for i, row in enumerate(rows[:n_sim]):
                if n_in == 1:
                    a, y = row
                    b = 0
                else:
                    a, b, y = row
                live.select(self, i, rt=0.25)
                sw_a.set(self, a, rt=0.25)
                if n_in == 2:
                    sw_b.set(self, b, rt=0.25)
                self.wait(0.22)
                if n_in == 1:
                    travel(self, wires[0], a, rt=0.55)
                    flash_gate(self, gate, GOLD if y else DIM, rt=0.30)
                    travel(self, wires[1], y, rt=0.5)
                else:
                    travel_many(self, [(wires[0], a), (wires[1], b)], rt=0.6)
                    flash_gate(self, gate, GOLD if y else DIM, rt=0.30)
                    travel(self, wires[2], y, rt=0.5)
                lp.set(self, y, rt=0.25)
                if key_row is not None and i == key_row[0]:
                    show_cap(*key_row[1])
                self.wait(holds[i])
                clear_result()
                reset_paths(self, *wires, rt=0.2)
                # keep lamp until next set; next combo may stay 1

        c_holder = [c]

        present(
            "AND: hai công tắc nối tiếp",
            "and",
            lambda: and_gate(h=1.15),
            "AND",
            "Mắc nối tiếp: đèn sáng chỉ khi cả hai công tắc đều bật.",
            f_and, 2,
            [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)],
            holds=[1.6, 1.6, 1.6, 2.6],
            key_row=(3, ("Cả hai là 1: đèn Y sáng.", "AND chỉ sáng ở đúng một hàng này.")),
        )
        present(
            "OR: hai công tắc song song",
            "or",
            lambda: or_gate(h=1.15),
            "OR",
            "Mắc song song: đèn sáng nếu ít nhất một công tắc bật.",
            f_or, 2,
            [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)],
            holds=[1.6, 2.0, 1.8, 2.0],
            key_row=(1, ("Một bên bật là đủ.", "OR sáng ở ba hàng, chỉ tắt khi cả hai là 0.")),
        )
        present(
            "NOT: cổng đảo",
            "not",
            lambda: not_gate(h=0.95),
            "NOT",
            "Cổng đảo: 0 thành 1, 1 thành 0.",
            f_not, 1,
            [(0, 1), (1, 0)],
            holds=[2.2, 2.4],
            key_row=(1, ("A = 1 thì đèn tắt.", "NOT luôn đảo: sáng khi vào là 0.")),
        )
        present(
            "NAND: AND rồi đảo",
            "nand",
            lambda: nand_gate(h=1.15),
            "NAND",
            "NAND là AND rồi đảo. Chỉ tắt khi cả hai vào đều 1.",
            f_nand, 2,
            [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)],
            holds=[1.6, 1.6, 1.6, 2.6],
            key_row=(3, ("Cả hai là 1: lần này đèn tắt.", "Ngược đúng với AND vừa xem.")),
        )
        present(
            "NOR: OR rồi đảo",
            "nor",
            lambda: nor_gate(h=1.15),
            "NOR",
            "NOR là OR rồi đảo. Chỉ sáng khi cả hai vào đều 0.",
            f_nor, 2,
            [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0)],
            holds=[2.4, 1.6, 1.6, 1.6],
            key_row=(0, ("Cả hai tắt: đèn NOR sáng.", "Các hàng còn lại đèn đều tắt.")),
        )
        present(
            "XOR: công tắc cầu thang",
            "xor",
            lambda: xor_gate(h=1.15),
            "XOR",
            "Giống công tắc cầu thang: đèn sáng khi hai công tắc khác nhau.",
            f_xor, 2,
            [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)],
            holds=[1.6, 2.2, 2.2, 2.4],
            key_row=(2, ("Hai bên khác nhau: đèn sáng.", "Giống nhau thì tắt — đúng hai công tắc cầu thang.")),
        )
        # XNOR briefly: 00 (on) and 01 (off) are enough to show "same → on"
        present(
            "XNOR: ngược của XOR",
            "xnor",
            lambda: xnor_gate(h=1.15),
            "XNOR",
            "XNOR là đảo của XOR: đèn sáng khi hai công tắc giống nhau.",
            f_xnor, 2,
            [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)],
            holds=[2.3, 2.3],
            key_row=(0, ("Cả hai giống nhau: đèn sáng.", "Khác nhau thì tắt — ngược XOR.")),
            sim_n=2,
        )

        # Recap
        teardown()
        if not b_visible[0]:
            set_b_visible(True)
        # fade remaining workbench
        self.play(FadeOut(sw_a), FadeOut(sw_b), FadeOut(lp), run_time=0.4)
        c_holder[0] = swap_cap(self, c_holder[0], cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Bảy cổng, bảy cách thắp đèn Y.", size=26, color=DIM, y=3.55)
        names = ["NOT", "AND", "OR", "NAND", "NOR", "XOR", "XNOR"]
        forms = ["Y = A'", "Y = A · B", "Y = A + B", "Y = (A · B)'", "Y = (A + B)'", "Y = A ⊕ B", "Y = (A ⊕ B)'"]
        descs = [
            "đảo ngõ vào",
            "cả hai là 1",
            "ít nhất một là 1",
            "đảo của AND",
            "đảo của OR",
            "hai ngõ khác nhau",
            "hai ngõ giống nhau",
        ]
        col_n = VGroup(*[Text(s, font=FONT, font_size=23, color=GOLD) for s in names])
        col_f = VGroup(*[Text(s, font=FONT, font_size=23, color=WHITE) for s in forms])
        col_d = VGroup(*[Text(s, font=FONT, font_size=21, color=DIM) for s in descs])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        col_f.arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        for n, f, d in zip(col_n, col_f, col_d):
            f.set_y(n.get_y())
            d.set_y(n.get_y())
        col_n.set_x(-3.15, direction=LEFT)
        col_f.set_x(-1.55, direction=LEFT)
        col_d.set_x(1.15, direction=LEFT)
        packed = VGroup(col_n, col_f, col_d).move_to([0, 0.15, 0])
        r3 = para("Chỉ riêng NAND đã đủ dựng mọi cổng còn lại.", size=26, color=GOLD, y=-4.15)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(1.1)
        self.play(FadeIn(packed), run_time=0.7)
        self.wait(5.0)
        self.play(FadeIn(r3), run_time=0.4)
        self.wait(4.5)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_basic_gates.txt")
