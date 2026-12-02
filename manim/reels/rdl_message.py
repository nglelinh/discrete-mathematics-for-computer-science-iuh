"""Reel 9:16 - Relational Deep Learning: 3 bảng thành đồ thị, 1 bước truyền thông điệp (05-07)."""
from glow_reel import *  # noqa: F401,F403

U = {"U1": ("An", np.array([-3.0, 3.7, 0])), "U2": ("Bình", np.array([-3.0, 1.3, 0]))}
O = {"O1": (200, np.array([0.0, 4.3, 0])), "O2": (500, np.array([0.0, 2.5, 0])), "O3": (300, np.array([0.0, 0.7, 0]))}
Pd = {"P1": ("Sách", np.array([3.0, 3.7, 0])), "P2": ("Tai nghe", np.array([3.0, 1.3, 0]))}
R1 = [("O1", "U1"), ("O2", "U1"), ("O3", "U2")]
R2 = [("O1", "P1"), ("O2", "P2"), ("O3", "P2")]


def pos(k):
    return (U.get(k) or O.get(k) or Pd.get(k))[1]


def ends(a, b, r=0.5):
    pa, pb = pos(a), pos(b)
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


class RdlMessage(GlowReel):
    REEL_TITLE = "Cơ sở dữ liệu là đồ thị"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Relational Deep Learning, truyền thông điệp (05-07)."

    def table(self, title, rows, x, y, col):
        lines = VGroup(txt(title, 22, col), *[mono(r, 17, INK) for r in rows]).arrange(DOWN, buff=0.14,
                                                                                         aligned_edge=LEFT)
        box = SurroundingRectangle(lines, color=col, buff=0.18, corner_radius=0.1, stroke_width=2)
        return VGroup(box, lines).move_to([x, y, 0])

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: 3 bảng
        tu = self.table("Users", ["U1 An", "U2 Bình"], -2.6, 3.9, CYAN)
        tp = self.table("Products", ["P1 Sách", "P2 Tai nghe"], 2.4, 3.9, PEACH)
        to = self.table("Orders", ["O1 U1 P1 200", "O2 U1 P2 500", "O3 U2 P2 300"], 0, 1.3, PINK)
        q = txt("bảng + khóa ngoại = quan hệ", 26, GOLD).move_to([0, -0.4, 0])
        self.beat("hook", "3 bảng SQL, nối nhau bằng khóa ngoại",
                  "Một cơ sở dữ liệu mini có ba bảng: Users, Orders và Products. Mỗi đơn hàng trỏ tới một người dùng và một sản phẩm qua khóa ngoại. Khóa ngoại chính là quan hệ hai ngôi của chương 5.",
                  FadeIn(tu), FadeIn(tp), FadeIn(to))
        for k in range(3):
            row = to[1][k + 1]
            self.pen([row.get_left() + LEFT * 0.1, tu.get_bottom()], 1.0, CYAN, lit=False, trail=0.45)
            self.pen([row.get_right() + RIGHT * 0.1, tp.get_bottom()], 1.0, PEACH, lit=False, trail=0.45)
            self.adv(1.2)
        self.adv(0.5, FadeIn(q))
        self.orbit_box(q, GOLD, period=5.0)
        self.later(tu, tp, to, q)

        # 2 ---- đỉnh
        nodes = {}
        for k, (name, p) in U.items():
            nodes[k] = node(k, p, CYAN, r=0.5, size=22)
        for k, (amt, p) in O.items():
            nodes[k] = node(k, p, PINK, r=0.5, size=22)
        for k, (name, p) in Pd.items():
            nodes[k] = node(k, p, PEACH, r=0.5, size=22)
        names = VGroup(*[txt(U[k][0], 18, CYAN).next_to(nodes[k], DOWN, buff=0.12) for k in U],
                       *[txt(f"{O[k][0]}k", 18, GOLD).next_to(nodes[k], RIGHT, buff=0.12) for k in O],
                       *[txt(Pd[k][0], 18, PEACH).next_to(nodes[k], DOWN, buff=0.12) for k in Pd])
        allnodes = VGroup(*nodes.values())
        self.beat("nodes", "Mỗi dòng → một đỉnh",
                  "Chuyển sang đồ thị: mỗi dòng của mỗi bảng thành một đỉnh. Hai người dùng, ba đơn hàng, hai sản phẩm: bảy đỉnh. Giá trị đơn hàng trở thành đặc trưng gắn trên đỉnh.",
                  title="Dòng thành đỉnh")
        for k in ["U1", "U2", "O1", "O2", "O3", "P1", "P2"]:
            self.pulse(pos(k), GOLD, r=0.7)
            self.adv(0.45, FadeIn(nodes[k], scale=0.6))
        self.adv(0.6, FadeIn(names))

        # 3 ---- R1
        e1 = VGroup()
        f3 = txt("R1 = {(O1, U1), (O2, U1), (O3, U2)}", 22, CYAN).move_to([0, -0.5, 0])
        self.beat("r1", "R1 ⊆ Orders × Users: nhiều–một",
                  "Khóa ngoại user_id cho quan hệ R1 giữa Orders và Users: O1 và O2 thuộc An, O3 thuộc Bình. Mỗi đơn có đúng một chủ, nên đây là quan hệ nhiều–một, tức một hàm từ Orders sang Users.",
                  title="Khóa ngoại user_id")
        for a, b in R1:
            s, e = ends(a, b)
            self.pen([s, e], 1.0, CYAN, lit=False, pulse_end=True, pulse_r=0.5)
            ar = Arrow(s, e, buff=0, color=CYAN, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            e1.add(ar)
            self.adv(1.0, GrowArrow(ar))
        self.adv(0.5, FadeIn(f3))

        # 4 ---- R2
        e2 = VGroup()
        f4 = txt("R2 = {(O1, P1), (O2, P2), (O3, P2)}", 22, PEACH).move_to([0, -1.2, 0])
        self.beat("r2", "R2 ⊆ Orders × Products",
                  "Khóa ngoại prod_id cho quan hệ thứ hai R2 giữa Orders và Products: O1 mua sách, O2 và O3 mua tai nghe. Ba bảng giờ là một đồ thị quan hệ với hai loại cạnh.",
                  title="Khóa ngoại prod_id")
        for a, b in R2:
            s, e = ends(a, b)
            self.pen([s, e], 1.0, PEACH, lit=False, pulse_end=True, pulse_r=0.5)
            ar = Arrow(s, e, buff=0, color=PEACH, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            e2.add(ar)
            self.adv(1.0, GrowArrow(ar))
        self.adv(0.5, FadeIn(f4))
        self.later(f3, f4)

        # 5 ---- truyền thông điệp vào U1
        msgs = VGroup()
        self.beat("msg", "Tầng 1: O1, O2 gửi thông điệp về U1",
                  "Bước truyền thông điệp: đi ngược quan hệ R1, mỗi đơn gửi giá trị của nó về người dùng sở hữu. U1 nhận hai thông điệp, 200 từ O1 và 500 từ O2. U2 nhận 300 từ O3.",
                  title="Truyền thông điệp")
        for a, b, col in [("O1", "U1", GOLD), ("O2", "U1", GOLD), ("O3", "U2", LIME)]:
            s, e = ends(a, b)
            for rep in range(2):
                self.pen([e, s][::-1], 0.9, col, lit=False, trail=0.6, delay=0.0)
                self.adv(0.5)
            off = {"O1": [0.4, 0.85, 0], "O2": [-0.75, 0.85, 0], "O3": [1.1, -0.65, 0]}[a]
            m = txt(str(O[a][0]), 22, col).move_to(pos(b) + np.array(off))
            msgs.add(m)
            self.pulse(pos(b), col, r=0.7)
            self.adv(0.6, FadeIn(m, scale=0.6))
        self.adv(0.5)

        # 6 ---- MEAN = 350
        f6 = VGroup(mono("h(U1) = MEAN(200, 500) = 350", 24, GOLD),
                    mono("h(U2) = MEAN(300) = 300", 22, LIME),
                    txt("giống SELECT AVG(amount) ... GROUP BY user_id", 20, SOFT)).arrange(DOWN, buff=0.22)
        f6.move_to([0, -1.1, 0])
        self.beat("mean", "MEAN: (200 + 500) / 2 = 350",
                  "Gộp các thông điệp bằng phép trung bình. Đặc trưng mới của An là 200 cộng 500 chia 2, bằng 350. Của Bình là 300. Mạng tự học được đúng AVG amount theo user_id, không cần ai viết câu SQL đó.",
                  title="Phép gộp MEAN")
        self.pen([msgs[0].get_center(), msgs[1].get_center()], 1.0, GOLD, lit=False, trail=0.5)
        self.adv(1.0)
        avg = txt("350", 30, GOLD).move_to(pos("U1") + RIGHT * 1.2)
        self.pulse(pos("U1"), GOLD, r=1.0)
        self.adv(0.8, ReplacementTransform(VGroup(msgs[0], msgs[1]), avg))
        for k in range(3):
            self.adv(0.5, FadeIn(f6[k]))
        self.orbit_box(f6[0], GOLD, period=5.0)
        self.later(f6, msgs[2], avg)

        # 7 ---- R1^{-1}
        inv = VGroup()
        f7 = txt("R1⁻¹ = {(U1, O1), (U1, O2), (U2, O3)}", 22, CYAN).move_to([0, -0.5, 0])
        self.beat("inv", "Quan hệ ngược R1⁻¹: Users → Orders",
                  "Hướng đi của thông điệp chính là quan hệ ngược R1 mũ trừ 1: từ mỗi người dùng tới các đơn của họ. U1 đi tới O1 và O2. U2 đi tới O3. Ngược của một hàm nhiều–một thì không còn là hàm.",
                  *[ar.animate.set_opacity(0.25) for ar in e1], title="Quan hệ ngược")
        for b, a in [("U1", "O1"), ("U1", "O2"), ("U2", "O3")]:
            s, e = ends(b, a)
            self.pen([s, e], 1.0, SKY, lit=False, pulse_end=True)
            ar = Arrow(s, e, buff=0, color=SKY, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            inv.add(ar)
            self.adv(1.0, GrowArrow(ar))
        self.adv(0.5, FadeIn(f7))
        self.later(f7)

        # 8 ---- hợp thành
        f8 = txt("R2 ∘ R1⁻¹:  U1 → {P1, P2},   U2 → {P2}", 22, LIME).move_to([0, -0.5, 0])
        self.beat("comp", "Hợp thành R2 ∘ R1⁻¹: Users → Products",
                  "Ghép hai bước: đi theo R1 ngược từ người dùng tới đơn hàng, rồi theo R2 tới sản phẩm. Đó là quan hệ hợp thành R2 hợp R1 ngược. U1 tới cả sách lẫn tai nghe, U2 chỉ tới tai nghe.",
                  title="Hợp thành hai bước")
        for k, (u, o, p) in enumerate([("U1", "O1", "P1"), ("U1", "O2", "P2"), ("U2", "O3", "P2")]):
            s1, e1_ = ends(u, o)
            s2, e2_ = ends(o, p)
            self.pen([s1, e1_, s2, e2_], 2.0, spectral_n(k, 3), width=4, lit_width=3, lit_opacity=0.6,
                     pulse_end=True)
            self.adv(2.1)
        self.adv(0.5, FadeIn(f8))

        # 9 ---- tầng 2 GNN
        f9 = VGroup(txt("Tầng 2: tín hiệu sản phẩm chảy về người dùng", 22, GOLD),
                    txt("U1 ← Sách + Tai nghe,   U2 ← Tai nghe", 22, INK)).arrange(DOWN, buff=0.2).move_to([0, -1.4, 0])
        self.beat("layer2", "Tầng 2: U1 nhận tín hiệu từ Sách và Tai nghe",
                  "Ở tầng thứ hai của mạng nơ-ron đồ thị, thông điệp đi đúng đường hợp thành đó theo chiều ngược: đặc trưng của Sách và Tai nghe chảy về U1, còn U2 chỉ nhận từ Tai nghe. Mỗi tầng là thêm một bước hợp thành quan hệ.",
                  title="Hai tầng GNN")
        for rep in range(2):
            for k, (u, o, p) in enumerate([("U1", "O1", "P1"), ("U1", "O2", "P2"), ("U2", "O3", "P2")]):
                s1, e1_ = ends(p, o)
                s2, e2_ = ends(o, u)
                self.pen([s1, e1_, s2, e2_], 1.8, [PEACH, GOLD, LIME][k], lit=False, trail=0.7, delay=0.3 * k)
            self.adv(2.6)
            self.pulse(pos("U1"), GOLD, r=0.9)
            self.pulse(pos("U2"), LIME, r=0.9)
            self.adv(0.6)
            if rep == 0:
                self.adv(0.5, FadeIn(f9))
        self.later(f8, f9, allnodes, names, e1, e2, inv)

        # 10 ---- đố
        q = VGroup(txt("Đố bạn", 28, GOLD), txt("Thêm đơn O4: U2 mua P1, giá 100.", 24, INK),
                   txt("Đặc trưng MEAN mới của U2 là bao nhiêu?", 24, INK),
                   txt("R2 ∘ R1⁻¹ đưa U2 tới những sản phẩm nào?", 24, INK)).arrange(DOWN, buff=0.3)
        q.move_to([0, 2.6, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Đố bạn: thêm đơn O4, Bình mua sách với giá 100. Sau một bước truyền thông điệp, đặc trưng trung bình mới của Bình là bao nhiêu? Và hợp thành hai bước đưa Bình tới những sản phẩm nào? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
