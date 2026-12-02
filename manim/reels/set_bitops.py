"""Reel 9:16 - Phép toán tập hợp = phép toán bit trên bitvector 6-bit (04-02)."""
from glow_reel import *  # noqa: F401,F403

NAMES = ["read", "write", "exec", "del", "share", "admin"]  # chỉ số 0..5
A_SET = {0, 1, 4}
B_SET = {0, 2, 4}
XS = [-2.5 + 1.0 * j for j in range(6)]        # cột j hiển thị bit 5-j
YA, YB, YR = 3.0, 1.9, 0.45


def bits_of(S):
    return "".join("1" if (5 - j) in S else "0" for j in range(6))


def set_str(S):
    return "{" + ", ".join(str(i) for i in sorted(S)) + "}" if S else "∅"


class SetBitops(GlowReel):
    REEL_TITLE = "Phân quyền bằng tập hợp"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel phép toán tập hợp bằng bitvector 6-bit (04-02)."

    def reg(self, S, y, color, lab):
        b = bits_of(S)
        cells = VGroup(*[cell(b[j], [XS[j], y, 0], w=0.86, h=0.86, color=color, size=30,
                              label_color=color if b[j] == "1" else DIM) for j in range(6)])
        name = txt(lab, 26, color).move_to([-3.75, y, 0])
        return VGroup(cells, name)

    def run_op(self, key, take, narr, title, sym, S, color, extra_rows=None):
        """Quét từng cột từ bit 0 (phải) sang bit 5 (trái): bút đi qua A, B rồi xuống ô kết quả."""
        res = VGroup(*[cell("", [XS[j], YR, 0], w=0.86, h=0.86, color=color, size=30) for j in range(6)])
        symm = txt(sym, 30, color).move_to([-3.75, YR, 0])
        self.beat(key, take, narr, FadeIn(res), FadeIn(symm), title=title)
        b = bits_of(S)
        for j in reversed(range(6)):
            top = self.rows[0][0][j].get_top() + UP * 0.05
            self.pen([top, [XS[j], YR + 0.45, 0]], 0.45, spectral_n(5 - j, 6), lit=False, trail=0.4)
            self.adv(0.45)
            lab = mono(b[j], 30, color if b[j] == "1" else DIM).move_to(res[j])
            res[j].add(lab)
            self.adv(0.3, FadeIn(lab, scale=0.6))
            if b[j] == "1":
                self.pulse(res[j].get_center(), color, r=0.6)
        st = VGroup(mono(b, 30, color), txt("=", 28, SOFT), txt(set_str(S), 30, color)).arrange(RIGHT, buff=0.3)
        st.move_to([0, -0.85, 0])
        self.adv(0.6, FadeIn(st, shift=UP * 0.15))
        names = txt("  ".join(NAMES[i] for i in sorted(S)) if S else "(không quyền nào)", 22, SOFT)
        names.move_to([0, -1.6, 0])
        self.adv(0.5, FadeIn(names))
        self.orbit_box(st, color, period=5.0)
        self.later(res, symm, st, names)

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: 6 quyền, 2 vai trò
        chips = VGroup()
        for i in range(6):
            x = -3.4 + 1.36 * i
            c = RoundedRectangle(width=1.22, height=0.9, corner_radius=0.1, stroke_color=SOFT, stroke_width=2,
                                 fill_color=CELL, fill_opacity=1).move_to([x, 3.6, 0])
            t1 = mono(str(i), 22, GOLD).move_to([x, 3.82, 0])
            t2 = txt(NAMES[i], 16, INK).move_to([x, 3.42, 0])
            chips.add(VGroup(c, t1, t2))
        ed = node("Editor", [-1.9, 0.9, 0], CYAN, r=0.75, size=20)
        rv = node("Reviewer", [1.9, 0.9, 0], PINK, r=0.75, size=18)
        self.beat("hook", "Mỗi vai trò = một tập con quyền",
                  "Hệ thống có 6 quyền: đọc, ghi, chạy, xóa, chia sẻ và quản trị. Vai trò Editor có ba quyền 0, 1, 4. Vai trò Reviewer có ba quyền 0, 2, 4. Mỗi vai trò là một tập con.",
                  FadeIn(chips), FadeIn(ed), FadeIn(rv))
        self.adv(0.6)
        for S, src, col in ((A_SET, ed, CYAN), (B_SET, rv, PINK)):
            for i in sorted(S):
                self.pen([src.get_top(), chips[i].get_bottom()], 0.9, col, pulse_end=True, pulse_r=0.55,
                         lit_opacity=0.6, lit_width=2.0)
                self.adv(0.75)
            self.adv(0.6)
        sa = txt("A = {0, 1, 4}", 26, CYAN).move_to([-1.9, -0.5, 0])
        sb = txt("B = {0, 2, 4}", 26, PINK).move_to([1.9, -0.5, 0])
        self.adv(0.6, FadeIn(sa), FadeIn(sb))
        self.later(ed, rv, sa, sb)

        # 2 ---- bitvector
        idx = VGroup(*[mono(str(5 - j), 18, GOLD).move_to([XS[j], 4.0, 0]) for j in range(6)])
        nm = VGroup(*[txt(NAMES[5 - j], 14, SOFT).move_to([XS[j], 3.65, 0]) for j in range(6)])
        ra = self.reg(A_SET, YA, CYAN, "A")
        rb = self.reg(B_SET, YB, PINK, "B")
        self.rows = [ra, rb]
        self.beat("bits", "Tập con ↔ bitvector 6 bit",
                  "Đổi mỗi tập con thành 6 bit: bit thứ i bằng 1 khi quyền i thuộc tập. Bit 5 bên trái, bit 0 bên phải. Editor là 010011, Reviewer là 010101.",
                  FadeOut(chips), FadeIn(idx), FadeIn(nm), title="Bitvector")
        for row, S, col in ((ra, A_SET, CYAN), (rb, B_SET, PINK)):
            self.adv(0.5, FadeIn(row[1]))
            for j in reversed(range(6)):
                self.adv(0.32, FadeIn(row[0][j], shift=DOWN * 0.15))
                if (5 - j) in S:
                    self.pulse(row[0][j].get_center(), col, r=0.55)
            self.pen([[XS[5] + 0.5, row[0].get_center()[1] - 0.55, 0], [XS[0] - 0.5, row[0].get_center()[1] - 0.55, 0]],
                     1.6, col, lit=False, trail=0.6)
            self.adv(1.6)
        hdr = VGroup(idx, nm)

        # 3..7 ---- năm phép toán
        U = set(range(6))
        self.run_op("union", "Hợp A ∪ B  =  A | B", "Phép hợp là OR từng cột: chỉ cần một trong hai bit bằng 1. Quét từ bit 0 sang bit 5 được 010111, tức tập 0, 1, 2, 4. Khớp đúng với A hợp B.",
                    "Hợp = OR", "|", A_SET | B_SET, LIME)
        self.run_op("inter", "Giao A ∩ B  =  A & B", "Phép giao là AND: cột nào cả hai bit cùng bằng 1 mới giữ. Kết quả 010001, tức tập 0 và 4, là hai quyền cả Editor lẫn Reviewer đều có.",
                    "Giao = AND", "&", A_SET & B_SET, SKY)
        self.run_op("diff", "Hiệu A \\ B  =  A & ~B", "Phép hiệu A trừ B là A AND với phần bù của B. Giữ bit có trong A mà không có trong B. Kết quả 000010, chỉ còn quyền ghi, số 1.",
                    "Hiệu = AND NOT", "&~", A_SET - B_SET, PEACH)
        self.run_op("xor", "Hiệu đối xứng A △ B  =  A ^ B", "Hiệu đối xứng là XOR: bit bằng 1 khi hai bên khác nhau. Kết quả 000110, tức quyền 1 và 2, là chỗ hai vai trò lệch nhau.",
                    "Đối xứng = XOR", "^", A_SET ^ B_SET, PINK)
        self.run_op("comp", "Phần bù Aᶜ  =  ~A (đúng 6 bit)", "Phần bù của A là NOT, nhưng phải giới hạn trong vũ trụ 6 quyền. Đảo 010011 thành 101100, tức các quyền 2, 3, 5. Nếu quên giới hạn, máy sẽ bật cả những bit ngoài vũ trụ.",
                    "Phần bù = NOT", "~A", U - A_SET, GOLD)

        # 8 ---- Venn: khớp 100%
        self.later(ra, rb, hdr)
        uni = RoundedRectangle(width=8.4, height=5.2, corner_radius=0.2, stroke_color=SOFT, stroke_width=2,
                               fill_opacity=0).move_to([0, 1.6, 0])
        ca = Circle(radius=1.75, stroke_color=CYAN, stroke_width=2.6).move_to([-0.95, 1.85, 0])
        cb = Circle(radius=1.75, stroke_color=PINK, stroke_width=2.6).move_to([0.95, 1.85, 0])
        la = txt("A", 26, CYAN).move_to([-2.5, 3.6, 0])
        lb = txt("B", 26, PINK).move_to([2.5, 3.6, 0])
        lu = txt("U", 22, SOFT).move_to([-3.85, 3.85, 0])
        tpos = {1: [-1.9, 1.85], 2: [1.9, 1.85], 0: [0, 2.45], 4: [0, 1.25], 3: [-3.3, -0.4], 5: [3.3, -0.4]}
        toks = {i: node(str(i), [*tpos[i], 0], GOLD, r=0.3, size=22) for i in range(6)}
        tokg = VGroup(*toks.values())
        self.beat("venn", "Bit và Venn: khớp 100%",
                  "Kiểm tra lại bằng biểu đồ Venn. Mỗi quyền là một chấm trong vùng của nó. Lần lượt hợp, giao, hiệu, hiệu đối xứng và phần bù: chấm sáng lên đúng bằng các bit 1 vừa tính.",
                  FadeIn(uni), FadeIn(ca), FadeIn(cb), FadeIn(la), FadeIn(lb), FadeIn(lu), FadeIn(tokg),
                  title="Đối chiếu Venn")
        ops = [("A ∪ B", A_SET | B_SET, LIME), ("A ∩ B", A_SET & B_SET, SKY), ("A \\ B", A_SET - B_SET, PEACH),
               ("A △ B", A_SET ^ B_SET, PINK), ("Aᶜ", U - A_SET, GOLD)]
        lab = None
        for name, S, col in ops:
            new = VGroup(txt(name, 30, col), txt("=", 26, SOFT), txt(set_str(S), 30, col)).arrange(RIGHT, buff=0.3)
            new.move_to([0, -1.5, 0])
            self.adv(0.4, FadeIn(new) if lab is None else FadeTransform(lab, new))
            lab = new
            pts = [toks[i].get_center() for i in sorted(S)]
            if len(pts) == 1:
                pts = [pts[0] + UP * 0.6, pts[0]]
            self.pen(pts, 0.25 + 0.35 * len(pts), col, trail=0.5, lit_opacity=0.5, lit_width=1.8)
            for i in sorted(S):
                self.pulse(toks[i].get_center(), col, r=0.6, at=0.0)
            self.adv(0.25 + 0.35 * len(pts) + 0.9)
            self.sweep(dur=0.3)
        self.later(uni, ca, cb, la, lb, lu, tokg, lab)

        # 9 ---- chmod 755
        groups = [("user", "111", "7", "rwx"), ("group", "101", "5", "r-x"), ("other", "101", "5", "r-x")]
        blocks = VGroup()
        for g, (who, b3, d, rwx) in enumerate(groups):
            gx = -2.9 + 2.9 * g
            cs = VGroup(*[cell(b3[k], [gx - 0.75 + 0.75 * k, 2.3, 0], w=0.66, h=0.66, color=MINT, size=26,
                               label_color=MINT if b3[k] == "1" else DIM) for k in range(3)])
            blocks.add(VGroup(cs, txt(who, 20, SOFT).move_to([gx, 3.05, 0]),
                              txt(rwx, 24, INK, font=MONO).move_to([gx, 1.55, 0]),
                              txt(d, 40, GOLD).move_to([gx, 0.6, 0])))
        cmd = mono("chmod 755 file", 34, GOLD).move_to([0, 4.25, 0])
        self.beat("chmod", "chmod 755: 9 bit, ba tập quyền",
                  "Linux làm đúng như vậy. Lệnh chmod 755 là ba nhóm 3 bit: chủ sở hữu 111 là đọc, ghi, chạy; nhóm và người khác 101 là đọc và chạy. Kiểm tra quyền chỉ là một phép AND trên CPU.",
                  FadeIn(cmd), title="Bitmask trong Linux")
        for g in range(3):
            self.adv(0.4, FadeIn(blocks[g][1]))
            for k in range(3):
                self.adv(0.3, FadeIn(blocks[g][0][k], scale=0.7))
            self.pen([blocks[g][0][0].get_bottom() + DOWN * 0.1, blocks[g][0][2].get_bottom() + DOWN * 0.1,
                      blocks[g][3].get_top()], 1.0, MINT, lit=False, pulse_end=True, pulse_r=0.6)
            self.adv(1.0, FadeIn(blocks[g][2]))
            self.adv(0.4, FadeIn(blocks[g][3], scale=0.7))
        chk = mono("(perm & WRITE) != 0", 28, LIME).move_to([0, -0.7, 0])
        self.adv(0.6, FadeIn(chk))
        self.orbit_box(chk, LIME, period=5.0)
        self.later(cmd, blocks, chk)

        # 10 ---- đố De Morgan
        q = VGroup(txt("Đố bạn (trên đúng 6 bit):", 26, GOLD), mono("~(A | B)  = ?", 34, INK),
                   mono("~A & ~B   = ?", 34, INK), txt("Hai kết quả có bằng nhau không?", 24, SOFT)).arrange(DOWN, buff=0.4)
        q.move_to([0, 2.0, 0])
        self.beat("puzzle", "Đố bạn: kiểm chứng luật De Morgan",
                  "Đố bạn: tính phần bù của A hợp B trên đúng 6 bit, rồi tính phần bù A giao phần bù B. Hai kết quả có bằng nhau không, và là tập quyền nào? Viết ra ở bình luận, mình sẽ đọc hết.",
                  FadeIn(q), title="Đố bạn")
        self.pen(rect_points(q[1], 0.25), 2.2, CYAN, trail=0.6)
        self.adv(2.6)
        self.pen(rect_points(q[2], 0.25), 2.2, PINK, trail=0.6)
        self.adv(2.6)
        self.orbit_box(q, GOLD, pad=0.35, period=7.0)
        self.end()
