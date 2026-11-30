"""Reel 9:16 — Sắp xếp topo bằng thuật toán Kahn (5 môn tiên quyết), bài 17-02."""
import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *

EDGE_C = "#8a8d93"

# Lesson example: Toán RR → CTDL, Lập trình → CTDL,
# CTDL → Thuật toán, CTDL → HĐH.
NAMES = ["Toán RR", "Lập trình", "CTDL", "Thuật toán", "HĐH"]
POS = {
    "Toán RR": np.array([-2.20, 2.55, 0]),
    "Lập trình": np.array([2.20, 2.55, 0]),
    "CTDL": np.array([0.00, 0.85, 0]),
    "Thuật toán": np.array([-2.20, -0.90, 0]),
    "HĐH": np.array([2.20, -0.90, 0]),
}
EDGES = [
    ("Toán RR", "CTDL"),
    ("Lập trình", "CTDL"),
    ("CTDL", "Thuật toán"),
    ("CTDL", "HĐH"),
]
OUTS = {
    "Toán RR": ["CTDL"],
    "Lập trình": ["CTDL"],
    "CTDL": ["Thuật toán", "HĐH"],
    "Thuật toán": [],
    "HĐH": [],
}


def pill(name, width=2.15):
    body = RoundedRectangle(
        width=width, height=0.72, corner_radius=0.16,
        color=WHITE, fill_color=CELL, fill_opacity=1, stroke_width=3,
    )
    lab = Text(name, font=FONT, font_size=22, color=WHITE)
    if lab.width > width - 0.20:
        lab.scale_to_fit_width(width - 0.20)
    g = VGroup(body, lab)
    g.body, g.lab, g.sname = body, lab, name
    return g


def badge(val, pos):
    c = Circle(radius=0.20, color=GOLD, fill_color="#1a1b20", fill_opacity=1, stroke_width=2.5)
    t = Text(str(val), font=FONT, font_size=18, color=GOLD, weight=BOLD)
    g = VGroup(c, t).move_to(pos)
    g.val = val
    g.circ, g.txt = c, t
    return g


class KahnTopo(Scene):
    def construct(self):
        m = Marks(self)
        title = cap("Sắp xếp topo: 5 môn học", 36, GOLD)
        self.play(FadeIn(title), run_time=0.55)
        m.add("title")
        hook = para(
            "Cạnh là môn tiên quyết: phải học xong gốc\n"
            "thì mới được học ngọn. Đó là thuật toán Kahn.",
            size=24, color=DIM, y=5.35,
        )
        self.play(FadeIn(hook), run_time=0.4)
        self.wait(6.2)
        self.play(FadeOut(hook), run_time=0.3)

        nodes = {}
        for name in NAMES:
            nd = pill(name).move_to(POS[name])
            nodes[name] = nd
        self.play(*[FadeIn(nodes[n]) for n in NAMES], run_time=0.6)
        self.wait(1.2)

        arrows = {}
        anims = []
        for u, v in EDGES:
            a = Arrow(
                POS[u], POS[v], buff=0.48, color=EDGE_C,
                stroke_width=4, tip_length=0.22, max_tip_length_to_length_ratio=0.25,
            )
            arrows[(u, v)] = a
            anims.append(Create(a))
        self.play(*anims, run_time=0.8)
        note = para("Mũi tên: A → B nghĩa là A phải học trước B.", size=22, color=GOLD, y=-2.25)
        self.play(FadeIn(note), run_time=0.3)
        self.wait(4.4)
        self.play(FadeOut(note), run_time=0.25)

        # In-degrees start at 0, then increment per incoming edge
        title = swap_cap(self, title, cap("Đếm bậc vào", 36, GOLD))
        m.add("indeg")
        deg = {n: 0 for n in NAMES}
        badge_off = {
            "Toán RR": np.array([1.00, 0.48, 0]),
            "Lập trình": np.array([1.00, 0.48, 0]),
            "CTDL": np.array([0.00, 0.62, 0]),
            "Thuật toán": np.array([1.00, 0.48, 0]),
            "HĐH": np.array([1.00, 0.48, 0]),
        }
        badges = {}
        for n in NAMES:
            bg = badge(0, POS[n] + badge_off[n])
            badges[n] = bg
        tag = para("Số trên mỗi môn = bậc vào (số tiên quyết còn lại).", size=22, color=DIM, y=-2.25)
        self.play(*[FadeIn(badges[n]) for n in NAMES], FadeIn(tag), run_time=0.5)
        self.wait(3.4)

        def set_badge(n, val, color=GOLD, rt=0.3):
            deg[n] = val
            old = badges[n]
            bpos = old.get_center()
            new = badge(val, bpos)
            new.circ.set_stroke(color)
            new.txt.set_color(color)
            self.play(Transform(old, new), run_time=rt)
            badges[n].val = val

        def flash_arrow(uv, on=True, rt=0.2):
            col = GOLD if on else EDGE_C
            self.play(arrows[uv].animate.set_color(col), run_time=rt)

        cap_m = [None]

        def show_cap(text, color=GOLD, y=-4.85):
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None
            msg = para(text, size=22, color=color, y=y)
            self.play(FadeIn(msg), run_time=0.25)
            cap_m[0] = msg

        def clear_cap():
            if cap_m[0] is not None:
                self.play(FadeOut(cap_m[0]), run_time=0.2)
                cap_m[0] = None

        for u, v in EDGES:
            flash_arrow((u, v), True, rt=0.2)
            show_cap(f"{u} → {v}: bậc vào của {v} tăng thêm 1.")
            set_badge(v, deg[v] + 1, rt=0.3)
            self.wait(3.4)
            flash_arrow((u, v), False, rt=0.18)
        self.wait(1.4)
        show_cap("Toán RR và Lập trình có bậc 0: không cần môn nào trước.")
        self.wait(5.0)
        self.play(FadeOut(tag), run_time=0.25)
        clear_cap()

        # Queue + output trays
        title = swap_cap(self, title, cap("Kahn: hàng đợi bậc 0", 34, GOLD))
        m.add("kahn")

        q_label = Text("hàng đợi", font=FONT, font_size=18, color=DIM).move_to([-3.15, -2.55, 0])
        o_label = Text("thứ tự", font=FONT, font_size=18, color=DIM).move_to([-3.15, -3.55, 0])
        q_base = Line([-2.35, -2.80, 0], [3.55, -2.80, 0], color=DIM, stroke_width=2)
        o_base = Line([-2.35, -3.80, 0], [3.55, -3.80, 0], color=DIM, stroke_width=2)
        self.play(FadeIn(q_label), FadeIn(o_label), Create(q_base), Create(o_base), run_time=0.45)

        queue = []
        order = []
        q_mobs = [VGroup()]
        o_mobs = [VGroup()]
        self.add(q_mobs[0], o_mobs[0])

        def mini(name, fs=18):
            t = Text(name, font=FONT, font_size=fs, color=WHITE)
            box = RoundedRectangle(
                width=max(t.width + 0.28, 1.15), height=0.48, corner_radius=0.10,
                color=GOLD, fill_color=CELL, fill_opacity=1, stroke_width=2,
            )
            g = VGroup(box, t)
            return g

        def layout_row(items, y, start_x=-2.20, gap=0.12):
            grp = VGroup()
            x = start_x
            for name in items:
                p = mini(name)
                p.move_to([x + p.width / 2, y, 0])
                x += p.width + gap
                grp.add(p)
            return grp

        def refresh_q(rt=0.35):
            new = layout_row(queue, y=-2.50)
            old = q_mobs[0]
            if len(old) == 0 and len(new) == 0:
                return
            if len(old) == 0:
                self.play(FadeIn(new), run_time=rt)
            elif len(new) == 0:
                self.play(FadeOut(old), run_time=rt)
            else:
                self.play(ReplacementTransform(old, new), run_time=rt)
            q_mobs[0] = new if len(new) else VGroup()
            if len(new) == 0:
                self.remove(old)

        def refresh_o(rt=0.35):
            new = layout_row(order, y=-3.50)
            for p in new:
                p[0].set_stroke(GREEN)
            old = o_mobs[0]
            if len(old) == 0:
                self.play(FadeIn(new), run_time=rt)
            else:
                self.play(ReplacementTransform(old, new), run_time=rt)
            o_mobs[0] = new

        def paint_node(name, color, width=4, rt=0.25):
            self.play(nodes[name].body.animate.set_stroke(color, width=width), run_time=rt)

        def dim_node(name, rt=0.3):
            self.play(nodes[name].animate.set_opacity(0.35), badges[name].animate.set_opacity(0.35), run_time=rt)

        # seed queue
        for n in NAMES:
            if deg[n] == 0:
                paint_node(n, GOLD, 5, rt=0.25)
                queue.append(n)
        refresh_q()
        show_cap("Đưa mọi môn bậc 0 vào hàng đợi: Toán RR, rồi Lập trình.")
        self.wait(7.0)

        # Kahn steps (lesson order)
        steps = [
            ("Toán RR", [("CTDL", 1)], 6.8),
            ("Lập trình", [("CTDL", 0)], 7.4),
            ("CTDL", [("Thuật toán", 0), ("HĐH", 0)], 8.0),
            ("Thuật toán", [], 5.8),
            ("HĐH", [], 6.4),
        ]
        # verify against deg simulation
        sim_deg = {"Toán RR": 0, "Lập trình": 0, "CTDL": 2, "Thuật toán": 1, "HĐH": 1}
        sim_q = [n for n in NAMES if sim_deg[n] == 0]
        for u, decs, _ in steps:
            assert sim_q and sim_q[0] == u, (sim_q, u)
            sim_q.pop(0)
            for v, expect in decs:
                sim_deg[v] -= 1
                assert sim_deg[v] == expect
                if expect == 0:
                    sim_q.append(v)

        for u, decs, hold in steps:
            show_cap(f"Rút {u} ra khỏi hàng đợi, ghi vào thứ tự.")
            paint_node(u, GREEN, 5, rt=0.25)
            queue.pop(0)
            refresh_q()
            order.append(u)
            refresh_o()
            self.wait(2.2)
            for v, expect in decs:
                flash_arrow((u, v), True, rt=0.2)
                show_cap(f"Gỡ cạnh {u} → {v}: bậc vào {v} còn {expect}.")
                set_badge(v, expect, color=GREEN if expect == 0 else GOLD, rt=0.3)
                self.wait(2.0)
                if expect == 0:
                    paint_node(v, GOLD, 5, rt=0.25)
                    queue.append(v)
                    refresh_q()
                    show_cap(f"Bậc vào {v} xuống 0: đẩy {v} vào hàng đợi.")
                    self.wait(3.4)
                flash_arrow((u, v), False, rt=0.18)
            dim_node(u)
            self.wait(hold)

        show_cap("Đủ 5/5 môn. Một thứ tự hợp lệ: Toán RR, Lập trình, CTDL, Thuật toán, HĐH.", color=GREEN, y=-4.85)
        m.add("done")
        self.wait(8.2)
        show_cap("Thứ tự topo không duy nhất: đổi Toán RR và Lập trình vẫn đúng.", color=GOLD, y=-4.85)
        self.wait(8.8)

        # Recap
        clear_cap()
        keep = ()
        fade = [nodes[n] for n in NAMES] + [badges[n] for n in NAMES] + list(arrows.values())
        fade += [q_label, o_label, q_base, o_base, q_mobs[0], o_mobs[0]]
        self.play(*[FadeOut(x) for x in fade if x is not None], run_time=0.45)
        title = swap_cap(self, title, cap("Tóm lại", 48, GOLD))
        m.add("recap")
        r0 = para("Kahn xếp các việc theo ràng buộc trước–sau.", size=26, color=DIM, y=3.55)
        lines = [
            ("Điều kiện", "đồ thị phải là DAG, không chu trình"),
            ("Bậc vào", "số tiên quyết còn chưa học"),
            ("Hàng đợi", "các đỉnh bậc vào = 0"),
            ("Mỗi bước", "rút một đỉnh, gỡ cạnh, giảm bậc"),
            ("Xong đủ n đỉnh", "một thứ tự topo hợp lệ"),
            ("Còn đỉnh kẹt", "có chu trình — không sắp được"),
        ]
        col_n = VGroup(*[Text(a, font=FONT, font_size=22, color=GOLD) for a, _ in lines])
        col_d = VGroup(*[Text(b, font=FONT, font_size=21, color=WHITE) for _, b in lines])
        col_n.arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        col_d.arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        for a, b in zip(col_n, col_d):
            b.set_y(a.get_y())
        col_n.set_x(-3.45, direction=LEFT)
        col_d.set_x(-0.85, direction=LEFT)
        packed = VGroup(col_n, col_d).move_to([0, 0.45, 0])
        r3 = para("Chỉ DAG mới có thứ tự topo. Kahn chạy O(V + E).", size=24, color=GOLD, y=-3.55)
        self.play(FadeIn(r0), run_time=0.35)
        self.wait(2.0)
        self.play(FadeIn(packed), run_time=0.65)
        self.wait(7.2)
        self.play(FadeIn(r3), run_time=0.35)
        self.wait(5.8)
        m.add("end")
        m.dump("/tmp/circuit_reels/marks_topo_sort.txt")
