"""Reel 9:16 - Transformer và ô-tô-mát: PARITY cho DFA 2 trạng thái, một lượt chú ý, chuỗi suy nghĩ như băng nháp, giải mã có ràng buộc bằng DFA (18-15)."""
from glow_reel import *  # noqa: F401,F403


def ends(pa, pb, r=0.4):
    d = (pb - pa) / np.linalg.norm(pb - pa)
    return pa + d * r, pb - d * r


def arrow(a, b, col=DIM, tip=0.2, w=2.6):
    return Arrow(a, b, buff=0, stroke_width=w, color=col, tip_length=tip, max_tip_length_to_length_ratio=0.25)


def box(label, pos, col=SOFT, w=2.2, h=0.7, size=18):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=col, stroke_width=2.4, fill_color=CELL, fill_opacity=1).move_to(pos)
    return VGroup(r, Text(label, font=BODY_FONT, font_size=size, color=INK).move_to(pos))


BITS = [1, 0, 1, 1, 0, 1]
PAR = [1, 1, 0, 1, 1, 0]   # chẵn lẻ số bit 1 sau mỗi bit (1 = lẻ)


def bits_row(y, n=6, x0=-1.75, dx=0.7):
    return VGroup(*[cell(str(BITS[k % 6]), [x0 + dx * k, y, 0], w=0.6, h=0.6, color=SOFT, size=24) for k in range(n)])


def bar_chart(vals, labels, cols, y0=1.6, hmax=2.6, xs=None, w=0.9):
    xs = xs or [-2.4 + 1.6 * k for k in range(len(vals))]
    bars, lb, vt = VGroup(), VGroup(), VGroup()
    for x, v, l, c in zip(xs, vals, labels, cols):
        h = hmax * v / 100.0
        bars.add(Rectangle(width=w, height=h, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x, y0, 0], aligned_edge=DOWN))
        lb.add(txt(l, 15, SOFT).move_to([x, y0 - 0.4, 0]))
        vt.add(mono(f"{v}%", 18, c).move_to([x, y0 + h + 0.3, 0]))
    return bars, lb, vt


class TransformerAutomata(GlowReel):
    REEL_TITLE = "Transformer và ô-tô-mát"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel Transformer và ô-tô-mát: PARITY, chuỗi suy nghĩ, giải mã ràng buộc (18-15)."

    def construct(self):
        self.setup_reel()

        # 1 ---- hook: bậc thang Chomsky
        rg = [("DFA: ngôn ngữ chính quy", [-1.3, 2.3, 0], CYAN), ("PDA: phi ngữ cảnh", [-1.3, 3.4, 0], PEACH), ("máy Turing: RE", [-1.3, 4.5, 0], LIME)]
        rb = [box(t, p, c, w=3.6, h=0.75, size=17) for t, p, c in rg]
        up = [arrow([-1.3, 2.7, 0], [-1.3, 3.0, 0], DIM, 0.12, 2.2), arrow([-1.3, 3.8, 0], [-1.3, 4.1, 0], DIM, 0.12, 2.2)]
        tr = box("Transformer ?", [2.6, 3.4, 0], GOLD, w=1.9, h=0.9, size=17)
        q = VGroup(txt("LLM 'biết tính toán' như máy Turing,", 20, INK), txt("hay chỉ là máy trạng thái hữu hạn khổng lồ?", 21, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.9, 0])
        self.beat("hook", "Transformer nằm ở bậc nào của bậc thang?",
                  "Một câu hỏi hấp dẫn thời mô hình ngôn ngữ lớn: nếu một mạng Transformer có độ sâu cố định và số học hữu hạn, nó thật sự biết tính toán như máy Turing, hay chỉ là một máy trạng thái hữu hạn khổng lồ? Các nghiên cứu từ hai nghìn không trăm hai mươi hai dùng chính công cụ của Chương mười tám để đo trần năng lực này.",
                  *[FadeIn(m) for m in rb])
        self.adv(1.0, *[Create(m) for m in up], FadeIn(tr))
        self.pen([[2.6, 2.3, 0], [2.6, 4.5, 0], [2.6, 2.3, 0], [2.6, 3.4, 0]], 6.0, GOLD, lit=False, trail=0.8)
        self.adv(6.5)
        self.adv(0.8, FadeIn(q))
        self.orbit_box(q, GOLD, period=6.0)
        self.adv(2.0)
        self.later(*rb, *up, tr, q)

        # 2 ---- PARITY với DFA
        c0, c1 = np.array([-1.6, 4.3, 0]), np.array([1.6, 4.3, 0])
        d0, d1 = node("chẵn", c0, CYAN, r=0.55, size=17), node("lẻ", c1, PEACH, r=0.55, size=17)
        ac = Circle(radius=0.64, stroke_color=CYAN, stroke_width=2.4).move_to(c0)
        f1 = arrow(*ends(c0 + [0, 0.17, 0], c1 + [0, 0.17, 0], 0.55), GOLD)
        f2 = arrow(*ends(c1 + [0, -0.17, 0], c0 + [0, -0.17, 0], 0.55), GOLD)
        lp0 = CurvedArrow(c0 + [-0.25, 0.55, 0], c0 + [0.25, 0.55, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lp1 = CurvedArrow(c1 + [-0.25, 0.55, 0], c1 + [0.25, 0.55, 0], angle=-4.7, stroke_width=2.6, color=GOLD, tip_length=0.2)
        lbs = [mono("0", 17, GOLD).move_to(c0 + [0, 1.3, 0]), mono("0", 17, GOLD).move_to(c1 + [0, 1.3, 0]), mono("1", 17, GOLD).move_to([0, 4.85, 0]), mono("1", 17, GOLD).move_to([0, 3.75, 0])]
        br = bits_row(2.3)
        sr = VGroup(*[txt("lẻ" if PAR[k] else "chẵn", 16, PEACH if PAR[k] else CYAN).move_to([-1.75 + 0.7 * k, 1.6, 0]) for k in range(6)])
        n2 = txt("PARITY: số bit 1 là chẵn", 20, GOLD).move_to([0, 0.6, 0])
        self.beat("parity", "PARITY: DFA 2 trạng thái giải gọn",
                  "Xét bài toán parity: chuỗi nhị phân có số bit một chẵn hay không. Ô-tô-mát chỉ cần hai trạng thái, chẵn và lẻ. Đọc bit một thì đổi trạng thái, đọc bit không thì giữ nguyên. Cứ mỗi bit, máy nhớ đúng một điều: số bit một đến giờ chẵn hay lẻ. Hàng chữ bên dưới ghi lại trạng thái sau từng bit.",
                  title="Bài toán PARITY", *[FadeIn(m) for m in (d0, d1, ac)])
        self.adv(1.2, *[Create(m) for m in (f1, f2, lp0, lp1)], *[FadeIn(m) for m in lbs], FadeIn(br), FadeIn(n2))
        pos_state = [c0, c1]
        cur = 0
        for k in range(6):
            nxt = PAR[k]
            self.pulse(br[k].get_center(), GOLD, r=0.5)
            if nxt != cur:
                self.pen([pos_state[cur], pos_state[nxt]], 0.9, GOLD, lit=False, pulse_end=True, pulse_r=0.5)
            else:
                self.pulse(pos_state[cur], GOLD, r=0.7, at=0.3)
            self.adv(1.4, FadeIn(sr[k]))
            cur = nxt
            self.adv(0.8)
        self.adv(1.0)
        self.later(d0, d1, ac, f1, f2, lp0, lp1, *lbs, br, sr, n2)

        # 3 ---- bộ nhớ không đổi
        rows = [10, 100, 1000, 10000]
        bars3, lab3 = VGroup(), VGroup()
        for k, n in enumerate(rows):
            y = 4.4 - 0.95 * k
            lab3.add(mono(f"n = {n}", 19, INK).move_to([-2.6, y, 0]))
            bars3.add(Rectangle(width=0.7 * np.log10(n), height=0.4, stroke_width=0, fill_color=spectral_n(k, 4), fill_opacity=0.85).move_to([-1.3, y, 0], aligned_edge=LEFT))
        rt = VGroup(*[txt("2 trạng thái, đúng 100%", 17, LIME).move_to([2.0, 4.4 - 0.95 * k, 0]) for k in range(4)])
        n3 = txt("bộ nhớ O(1): dài hay ngắn đều chỉ 2 trạng thái", 19, GOLD).move_to([0, 0.5, 0])
        self.beat("const", "Dài 10 hay 10.000 bit: vẫn 2 trạng thái",
                  "Điểm mạnh của ô-tô-mát: chuỗi dài mười bit hay mười nghìn bit đều dùng đúng hai trạng thái và đúng một trăm phần trăm. Bộ nhớ không phụ thuộc độ dài, vì máy xử lý tuần tự và chỉ cần nhớ kết quả hiện tại. Hãy giữ ý này, vì Transformer xử lý rất khác.",
                  title="Bộ nhớ hằng số")
        for k in range(4):
            self.adv(0.4, FadeIn(lab3[k]))
            self.pen([bars3[k].get_left(), bars3[k].get_left() + [0.7 * np.log10(rows[k]), 0, 0]], 1.2, spectral_n(k, 4), lit=False, pulse_end=True, pulse_r=0.3)
            self.adv(1.3, GrowFromEdge(bars3[k], LEFT))
            self.adv(0.5, FadeIn(rt[k]))
            self.adv(1.0)
        self.adv(1.0, FadeIn(n3))
        self.orbit_box(n3, GOLD, pad=0.2, period=5.0)
        self.adv(2.0)
        self.later(lab3, bars3, rt, n3)

        # 4 ---- Transformer một lượt
        N = 8
        xs = [-2.45 + 0.7 * k for k in range(N)]
        cb = VGroup(*[cell(str(1 if k in (0, 2, 3, 5, 7) else 0), [xs[k], 1.8, 0], w=0.6, h=0.6, color=SOFT, size=22) for k in range(N)])
        attn = box("attention (độ sâu cố định)", [0, 3.4, 0], PEACH, w=5.2, h=0.8, size=18)
        outn = box("chẵn hay lẻ ?", [0, 4.8, 0], GOLD, w=2.6, h=0.6, size=17)
        lines = VGroup(*[Line([xs[k], 2.15, 0], [xs[k] * 0.35, 3.0, 0], color=DIM, stroke_width=2.0) for k in range(N)])
        up4 = arrow([0, 3.85, 0], [0, 4.45, 0], PEACH, 0.15, 2.4)
        n4 = VGroup(txt("phải gộp đồng thời toàn bộ n vị trí qua vài tầng", 18, INK), txt("≈ mạch song song độ sâu hằng số (TC⁰)", 19, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 0.5, 0])
        self.beat("onepass", "Transformer một lượt: gộp n vị trí cùng lúc",
                  "Transformer một lượt không sinh token trung gian thì khác hẳn. Để trả lời chẵn hay lẻ, các lớp attention phải tổng hợp đồng thời tất cả n vị trí chỉ qua vài tầng cộng trọng số dấu phẩy động. Về mặt lý thuyết, đó là mạch song song độ sâu hằng số, thuộc lớp T C không, nên bài toán chuỗi tuần tự như parity là điểm yếu.",
                  FadeIn(cb), FadeIn(attn), FadeIn(outn), title="Một lượt suy luận")
        self.adv(1.0, *[Create(l) for l in lines], Create(up4))
        for k in range(N):
            self.pen([[xs[k], 2.15, 0], [xs[k] * 0.35, 3.0, 0]], 0.6, PEACH, lit=False, delay=0.25 * k)
        self.adv(2.8)
        self.pen([[0, 3.85, 0], [0, 4.45, 0]], 1.0, GOLD, lit=False, pulse_end=True, pulse_r=0.6)
        self.adv(1.6, FadeIn(n4[0]))
        self.adv(1.6, FadeIn(n4[1]))
        self.orbit_box(n4[1], GOLD, pad=0.2, period=5.0)
        self.adv(4.0)
        self.later(cb, attn, outn, lines, up4, n4)

        # 5 ---- tổng quát hoá độ dài
        bars5, lb5, vt5 = bar_chart([100, 100, 50], ["n=10 (train)", "n=20 (train)", "n=100 (test)"], [LIME, LIME, WARN], xs=[-2.3, 0.0, 2.3])
        dash = DashedLine([-3.4, 1.6 + 2.6 * 0.5, 0], [3.4, 1.6 + 2.6 * 0.5, 0], color=GOLD, stroke_width=2.2)
        dl = txt("đoán ngẫu nhiên", 15, GOLD).move_to([2.6, 3.2, 0])
        n5 = VGroup(txt("huấn luyện ở n ≤ 20, thử ở n = 100", 19, INK), txt("sai số cộng dồn ⇒ rơi xuống mức đoán mò", 19, WARN)).arrange(DOWN, buff=0.22).move_to([0, 0.4, 0])
        self.beat("length", "Huấn luyện ngắn, thử dài: rơi về đoán mò",
                  "Hậu quả là khả năng khái quát theo độ dài. Huấn luyện ở độ dài tối đa hai mươi bit thì đạt gần như tuyệt đối. Nhưng thử ở một trăm bit, sai số cộng dồn làm mô hình rơi về mức năm mươi phần trăm, tương đương tung đồng xu. Số liệu này là minh hoạ theo bài học, không phải kết quả của một mô hình cụ thể.",
                  title="Khái quát theo độ dài")
        self.adv(1.0, FadeIn(lb5), Create(dash), FadeIn(dl))
        for k in range(3):
            c = [LIME, LIME, WARN][k]
            self.pen([bars5[k].get_corner(DL), bars5[k].get_corner(DL) + [0, [2.6, 2.6, 1.3][k], 0]], 1.4, c, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.6, GrowFromEdge(bars5[k], DOWN))
            self.adv(0.4, FadeIn(vt5[k]))
            self.adv(0.6)
        self.adv(1.0, FadeIn(n5[0]))
        self.adv(1.5, FadeIn(n5[1]))
        self.pen(rect_points(n5[1], 0.2), 2.5, WARN, trail=0.6)
        self.adv(2.0)
        self.later(bars5, lb5, vt5, dash, dl, n5)

        # 6 ---- chuỗi suy nghĩ như băng nháp
        br6 = bits_row(4.4)
        sc6 = VGroup(*[cell(str(PAR[k]), [-1.75 + 0.7 * k, 3.2, 0], w=0.6, h=0.6, color=PEACH, size=24, label_color=PEACH) for k in range(6)])
        t6 = VGroup(txt("bit vào", 15, SOFT).move_to([-3.4, 4.4, 0]), txt("token nháp", 15, PEACH).move_to([-3.4, 3.2, 0]))
        n6 = VGroup(txt("token nháp = (token nháp trước) kết hợp (bit hiện tại)", 18, INK), txt("chính là hàm chuyển δ của DFA, viết ra trên băng văn bản", 18, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 1.8, 0])
        self.beat("cot", "Chuỗi suy nghĩ: băng nháp của máy Turing",
                  "Bật chuỗi suy nghĩ thì mọi thứ đổi khác. Mô hình viết ra trạng thái tích luỹ sau từng bit: không, một, một, không. Mỗi token nháp chỉ phụ thuộc token nháp trước và một bit hiện tại, đó chính là hàm chuyển delta của ô-tô-mát hai trạng thái, được chạy ngay trên băng văn bản. Ngữ cảnh đóng vai trò băng đọc ghi của máy Turing.",
                  FadeIn(br6), FadeIn(t6), title="Chain-of-Thought")
        for k in range(6):
            if k:
                self.pen([sc6[k - 1].get_center() + [0.2, 0, 0], sc6[k].get_center()], 0.6, PEACH, lit=False)
            self.pen([br6[k].get_center() + [0, -0.3, 0], sc6[k].get_center()], 0.7, GOLD, lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(1.7, FadeIn(sc6[k]))
            self.adv(0.4)
        self.adv(1.0, FadeIn(n6[0]))
        self.adv(1.5, FadeIn(n6[1]))
        self.orbit_box(n6[1], GOLD, pad=0.2, period=5.0)
        self.adv(3.0)
        self.later(br6, sc6, t6, n6)

        # 7 ---- biểu đồ có CoT
        xs7 = [-2.3, 0.0, 2.3]
        b7a, l7, v7a = bar_chart([100, 100, 50], ["n=10", "n=20", "n=100"], [WARN, WARN, WARN], xs=[x - 0.5 for x in xs7], w=0.8)
        for b, v in zip(b7a, [100, 100, 50]):
            b.set_fill(LIME if v == 100 else WARN, 0.85)
        b7b, _, v7b = bar_chart([100, 100, 100], ["", "", ""], [PEACH] * 3, xs=[x + 0.5 for x in xs7], w=0.8)
        for lb in l7:
            lb.shift([0.5, 0, 0])
        lg = VGroup(txt("không CoT", 16, WARN).move_to([-1.4, 5.0, 0]), txt("có CoT", 16, PEACH).move_to([1.4, 5.0, 0]))
        n7 = VGroup(txt("viết ra từng bước ⇒ khôi phục khả năng xử lý chuỗi dài", 18, INK), txt("vượt xa độ dài lúc huấn luyện", 19, GOLD)).arrange(DOWN, buff=0.22).move_to([0, 0.4, 0])
        self.beat("cotchart", "Có CoT: chuỗi dài vẫn đúng",
                  "So sánh hai chế độ. Không có chuỗi suy nghĩ, độ chính xác sụp xuống năm mươi phần trăm khi chuỗi dài. Có chuỗi suy nghĩ, mô hình đi từng bước như ô-tô-mát, và độ chính xác giữ nguyên một trăm phần trăm ngay cả với chuỗi dài hơn nhiều lúc huấn luyện. Khả năng tính toán tăng vì có băng nháp, không phải vì mô hình to hơn.",
                  FadeIn(lg), FadeIn(l7), title="Có và không có CoT")
        self.adv(1.0, GrowFromEdge(b7a[0], DOWN), GrowFromEdge(b7a[1], DOWN), GrowFromEdge(b7a[2], DOWN), FadeIn(v7a))
        self.adv(1.4, GrowFromEdge(b7b[0], DOWN), GrowFromEdge(b7b[1], DOWN), GrowFromEdge(b7b[2], DOWN), FadeIn(v7b))
        self.pen([b7b[2].get_corner(DL), b7b[2].get_corner(UL)], 1.5, PEACH, lit=False, pulse_end=True, pulse_r=0.5)
        self.adv(2.0)
        self.adv(1.0, FadeIn(n7[0]))
        self.adv(1.5, FadeIn(n7[1]))
        self.pen(rect_points(n7[1], 0.2), 2.5, GOLD, trail=0.6)
        self.adv(3.0)
        self.later(lg, l7, b7a, b7b, v7a, v7b, n7)

        # 8 ---- giải mã ràng buộc bằng DFA
        rx = mono("[0-9]+(\\.[0-9]+)?", 21, GOLD).move_to([0, 5.05, 0])
        steps = [("3", [("7", True), (".", True), ("a", False), ("}", False)], "sau chữ số"), (".", [("1", True), (".", False), ("x", False), ("5", True)], "sau dấu chấm"),
                 ("1", [("4", True), (".", False), ("a", False), ("0", True)], "đã có dấu chấm")]
        st_txt = txt("DFA: trạng thái ban đầu", 18, CYAN).move_to([0, 2.0, 0])
        gline = mono("▍", 30, SOFT).move_to([-0.9, 4.3, 0])
        n8 = txt("chỉ giữ token mà DFA còn cho đi tiếp", 19, GOLD).move_to([0, 0.6, 0])
        self.beat("constrain", "Giải mã ràng buộc: DFA che token sai",
                  "Ứng dụng thực tế: ép mô hình xuất đúng định dạng, chẳng hạn một số hợp lệ trong JSON. Người ta biên dịch biểu thức chính quy thành DFA, rồi ở mỗi bước sinh token chỉ giữ lại các token mà DFA cho phép đi tiếp. Sau chữ số thì chữ cái bị che. Sau dấu chấm thì không được thêm dấu chấm thứ hai. Kết quả luôn là một chuỗi hợp lệ.",
                  FadeIn(rx), FadeIn(gline), FadeIn(st_txt), title="Giải mã có ràng buộc")
        done = []
        cur_chips = None
        for idx, (ch, cands, nm) in enumerate(steps):
            if cur_chips is not None:
                self.adv(0.4, FadeOut(cur_chips))
                self.remove(*cur_chips.get_family())
            chips = VGroup()
            for k, (t, ok) in enumerate(cands):
                x = -2.4 + 1.6 * k
                r = RoundedRectangle(width=1.1, height=0.7, corner_radius=0.12, stroke_color=LIME if ok else WARN, stroke_width=2.4, fill_color=CELL, fill_opacity=1).move_to([x, 3.0, 0])
                chips.add(VGroup(r, mono(t, 24, INK if ok else DIM).move_to([x, 3.0, 0]), txt("✓" if ok else "✗", 18, LIME if ok else WARN).move_to([x, 2.5, 0])))
            newst = txt(f"DFA: {nm}", 18, CYAN).move_to([0, 2.0, 0])
            self.adv(0.8, FadeIn(chips), FadeTransform(st_txt, newst))
            st_txt = newst
            for k, (t, ok) in enumerate(cands):
                self.pulse([-2.4 + 1.6 * k, 3.0, 0], LIME if ok else WARN, r=0.5, at=0.25 * k)
            self.adv(1.8)
            chm = mono(ch, 30, GOLD).move_to([-0.9 + 0.5 * idx, 4.3, 0])
            done.append(chm)
            self.adv(1.0, FadeIn(chm), gline.animate.move_to([-0.9 + 0.5 * (idx + 1), 4.3, 0]))
            cur_chips = chips
            self.adv(0.6)
        self.adv(1.0, FadeIn(n8))
        self.adv(2.0)
        self.later(rx, gline, st_txt, cur_chips, n8, *done)

        # 9 ---- giả thiết quyết định kết luận
        rows9 = [("encoder, chú ý hạn chế", "mạch nhỏ: AC⁰ hoặc TC⁰", CYAN), ("decoder + chuỗi suy nghĩ", "mô phỏng lớp máy mạnh hơn", PEACH),
                 ("token nháp không giới hạn", "gần với băng của máy Turing", LIME)]
        t9 = VGroup()
        for k, (a, b, c) in enumerate(rows9):
            y = 4.4 - 1.05 * k
            t9.add(VGroup(box(a, [-1.8, y, 0], c, w=3.4, h=0.8, size=16), arrow([0.05, y, 0], [0.75, y, 0], c, 0.16, 2.4), box(b, [2.6, y, 0], SOFT, w=3.0, h=0.8, size=15)))
        n9 = VGroup(txt("khảo sát Strobl, Merrill, Weiss, Chiang, Angluin (TACL 2024)", 16, INK),
                    txt("kết luận phụ thuộc giả thiết: softmax hay hard attention, độ chính xác số", 16, GOLD)).arrange(DOWN, buff=0.2).move_to([0, 0.9, 0])
        self.beat("survey", "Mỗi định lý đi kèm giả thiết",
                  "Cần thận trọng khi trích dẫn. Khảo sát của Strobl, Merrill, Weiss, Chiang và Angluin năm hai nghìn không trăm hai mươi tư cho thấy các kết quả nghe như mâu thuẫn vì mỗi bài giả định khác nhau: kiểu chú ý, độ chính xác số học, encoder hay decoder. Mô hình chỉ có encoder thường nằm trong mạch nhỏ, còn decoder có chuỗi suy nghĩ mô phỏng được lớp máy mạnh hơn.",
                  title="Đọc định lý cho cẩn thận")
        for r in t9:
            self.adv(0.6, FadeIn(r[0]))
            self.pen([r[0].get_right() + [0.05, 0, 0], r[2].get_left() + [-0.05, 0, 0]], 0.8, r[1].get_color(), lit=False, pulse_end=True, pulse_r=0.4)
            self.adv(2.4, FadeIn(r[1]), FadeIn(r[2]))
        self.adv(1.0, FadeIn(n9[0]))
        self.adv(1.5, FadeIn(n9[1]))
        self.pen(rect_points(n9[1], 0.2), 3.0, GOLD, trail=0.6)
        self.adv(2.0)
        self.later(t9, n9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("một lượt: gần TC⁰, khó với PARITY ở chuỗi dài", 19, CYAN),
                   txt("CoT = băng nháp: chạy δ của DFA trên văn bản", 19, LIME),
                   txt("giải mã ràng buộc = biên dịch regex thành DFA", 19, GOLD)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Cho phép số token nháp không giới hạn:", 21, INK),
                    txt("mô hình tương ứng loại máy nào của Chương 18?", 21, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: Transformer một lượt gần với mạch song song nông nên khó theo dõi trạng thái tuần tự, chuỗi suy nghĩ biến văn bản thành băng nháp chạy hàm chuyển của ô-tô-mát, và giải mã có ràng buộc dùng DFA để ép đúng định dạng. Đố bạn: nếu cho phép số token nháp không giới hạn, mô hình tương ứng với loại máy nào trong Chương mười tám?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.3, period=7.0)
        self.end()
