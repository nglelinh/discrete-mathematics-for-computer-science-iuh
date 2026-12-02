"""Reel 9:16 - GraphCast: lưới kinh-vĩ độ, lưới icosahedral, Grid2Mesh hai phía, truyền thông điệp đa tỷ lệ (12-05)."""
from collections import deque
from glow_reel import *  # noqa: F401,F403

GC = np.array([0.0, 3.1, 0])
GR = 2.15
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]


def rot(p, a, b):
    x, y, z = p
    x1, z1 = x * np.cos(a) + z * np.sin(a), -x * np.sin(a) + z * np.cos(a)
    y2, z2 = y * np.cos(b) - z1 * np.sin(b), y * np.sin(b) + z1 * np.cos(b)
    return np.array([x1, y2, z2])


def sph(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    return np.array([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)])


def icosphere(level):
    t = (1 + 5 ** 0.5) / 2
    V = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
         (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    V = [np.array(v) / np.linalg.norm(v) for v in V]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    for _ in range(level):
        cache, NF = {}, []

        def mid(i, j):
            k = (min(i, j), max(i, j))
            if k not in cache:
                m = V[i] + V[j]
                V.append(m / np.linalg.norm(m))
                cache[k] = len(V) - 1
            return cache[k]
        for a, b, c in F:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            NF += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        F = NF
    E = set()
    for a, b, c in F:
        for i, j in ((a, b), (b, c), (c, a)):
            E.add((min(i, j), max(i, j)))
    return V, sorted(E)


def wire(segs_fn, color, width=1.6, opacity=0.8):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)

    def upd(mob):
        mob.clear_points()
        for a, b in segs_fn():
            mob.start_new_path(a)
            mob.add_line_to(b)
    upd(m)
    m.add_updater(upd)
    return m


def hexpos(q, r, c, s=0.46):
    return c + s * np.array([q + r / 2, r * 3 ** 0.5 / 2, 0])


HEX = [(q, r) for q in range(-4, 5) for r in range(-4, 5) if abs(q + r) <= 4]


def bfs(src, coarse):
    S = set(HEX)
    dist = {src: 0}
    dq = deque([src])
    while dq:
        u = dq.popleft()
        steps = [(dq_, dr) for dq_, dr in DIRS]
        if coarse and u[0] % 2 == 0 and u[1] % 2 == 0:
            steps += [(2 * a, 2 * b) for a, b in DIRS]
        for a, b in steps:
            v = (u[0] + a, u[1] + b)
            if v in S and v not in dist:
                dist[v] = dist[u] + 1
                dq.append(v)
    return dist


class GraphcastMesh(GlowReel):
    REEL_TITLE = "Dự báo thời tiết bằng đồ thị"
    VO_HEADER = "Lời dẫn tiếng Việt cho reel GraphCast, lưới đa tỷ lệ và truyền thông điệp (12-05)."

    def spin(self, b=0.35, w=0.18):
        return lambda: (self.t.get_value() * w, b)

    def globe(self, ang, color=SKY):
        def segs():
            a, b = ang()
            out = []
            for lat in range(-75, 90, 15):
                pts = [rot(sph(lat, lo), a, b) for lo in range(0, 361, 6)]
                out += [(GC + GR * np.array([p[0], p[1], 0]), GC + GR * np.array([q[0], q[1], 0]))
                        for p, q in zip(pts, pts[1:]) if p[2] > 0 and q[2] > 0]
            for lo in range(0, 360, 15):
                pts = [rot(sph(la, lo), a, b) for la in range(-90, 91, 6)]
                out += [(GC + GR * np.array([p[0], p[1], 0]), GC + GR * np.array([q[0], q[1], 0]))
                        for p, q in zip(pts, pts[1:]) if p[2] > 0 and q[2] > 0]
            return out
        return wire(segs, color, 1.3, 0.55)

    def mesh(self, level, ang, color=CYAN):
        V, E = icosphere(level)

        def segs():
            a, b = ang()
            P = [rot(v, a, b) for v in V]
            return [(GC + GR * np.array([P[i][0], P[i][1], 0]), GC + GR * np.array([P[j][0], P[j][1], 0]))
                    for i, j in E if P[i][2] > -0.05 and P[j][2] > -0.05]
        return wire(segs, color, 1.4, 0.8)

    def counter(self, tr, pos, size=30, color=GOLD, fmt="{:,}"):
        m = always_redraw(lambda: mono(fmt.format(int(round(tr.get_value()))).replace(",", "."), size, color).move_to(pos))
        return m

    def construct(self):
        self.setup_reel()
        ang = self.spin()
        rim = Circle(radius=GR, color=SKY, stroke_width=2).move_to(GC)

        # 1 ---- hook
        g = self.globe(ang)
        q = VGroup(txt("Dự báo 10 ngày cho cả Trái Đất", 26, INK),
                   txt("trong chưa tới 1 phút. Làm sao?", 26, GOLD)).arrange(DOWN, buff=0.2).move_to([0, -0.2, 0])
        self.beat("hook", "GraphCast: dự báo thời tiết bằng mạng nơ-ron đồ thị",
                  "Năm 2023, mô hình GraphCast của Google DeepMind dự báo thời tiết mười ngày cho cả Trái Đất trong chưa tới một phút. Bí mật nằm ở lý thuyết đồ thị của chương 12: đỉnh, cạnh và đường đi.",
                  FadeIn(rim), FadeIn(g))
        self.orbit(ring_points(GC, GR + 0.08, GR + 0.08), 6.0, SKY)
        self.adv(1.0, FadeIn(q))
        self.adv(4.0)
        self.later(q)

        # 2 ---- lưới kinh vĩ
        cnt = ValueTracker(0)
        num = self.counter(cnt, [0, -0.1, 0], 34)
        f2 = mono("1.440 × 721 điểm lưới", 26, INK).move_to([0, 0.6, 0])
        n2 = txt("mỗi điểm lưới = một đỉnh của đồ thị", 22, SOFT).move_to([0, -0.8, 0])
        self.beat("grid", "Lưới 0,25°: hơn một triệu đỉnh",
                  "Dữ liệu thời tiết đặt trên lưới kinh vĩ độ, mỗi ô một phần tư độ. Theo kinh độ có 1440 điểm, theo vĩ độ có 721 điểm. Nhân lại được hơn một triệu điểm lưới, mỗi điểm là một đỉnh của đồ thị.",
                  FadeIn(f2), title="Lưới kinh–vĩ độ")
        self.add(num)
        self.adv(4.0, cnt.animate(rate_func=smooth).set_value(1440 * 721))
        self.pulse(num.get_center(), GOLD, r=1.0)
        self.adv(0.6, FadeIn(n2))
        self.later(f2, n2, num)

        # 3 ---- dồn ở cực
        ang3 = lambda: (self.t.get_value() * 0.18, 0.35 + min(max(self.t.get_value() - 37.5, 0), 3) * 0.25)
        g3 = self.globe(ang3)
        dens = VGroup(txt("bề ngang một ô ở xích đạo: 27,8 km", 22, LIME),
                      txt("bề ngang một ô sát cực: 0,12 km", 22, WARN)).arrange(DOWN, buff=0.25).move_to([0, -0.2, 0])
        b1 = Rectangle(width=6.0, height=0.18, fill_color=LIME, fill_opacity=0.9, stroke_width=0).move_to([0, -1.2, 0])
        b2 = Rectangle(width=0.04, height=0.18, fill_color=WARN, fill_opacity=0.9, stroke_width=0).move_to([-3.0, -1.55, 0], aligned_edge=LEFT)
        self.beat("poles", "Ở hai cực, các ô bị bóp nhỏ gần 230 lần",
                  "Nhưng lưới kinh vĩ độ có một tật: các đường kinh tuyến chụm lại ở hai cực. Ô ở xích đạo rộng gần 28 ki lô mét, còn ô sát cực chỉ rộng hơn một trăm mét. Đỉnh bị dồn cục ở cực, rất phí.",
                  FadeOut(g), FadeIn(g3), title="Cái giá của lưới vuông")
        self.adv(3.5)
        self.pulse(GC + UP * GR * 0.75, WARN, r=0.9)
        self.adv(0.8, FadeIn(dens))
        self.adv(1.0, FadeIn(b1), b1.animate.move_to([0, -1.2, 0]))
        self.adv(0.8, FadeIn(b2))
        self.pulse(b2.get_center(), WARN, r=0.4)
        self.adv(1.0)
        self.later(dens, b1, b2, g3)

        # 4 ---- lưới icosahedral
        lv = ValueTracker(12)
        m0 = self.mesh(0, ang)
        num4 = self.counter(lv, [0, 0.1, 0], 34, CYAN)
        cap = txt("số đỉnh = 10·4ᵏ + 2", 24, INK).move_to([0, -0.7, 0])
        self.beat("ico", "Khối 20 mặt chia nhỏ dần: phủ đều cả cầu",
                  "Lời giải là một khối hai mươi mặt. Mười hai đỉnh. Chia mỗi tam giác thành bốn, đẩy đỉnh mới lên mặt cầu: 42 đỉnh, rồi 162, rồi 642. Chia tới cấp sáu được 40962 đỉnh phủ đều Trái Đất, không còn dồn ở cực.",
                  FadeIn(m0), FadeIn(num4), title="Lưới khối 20 mặt")
        cur = m0
        for k, n in [(1, 42), (2, 162), (3, 642)]:
            self.adv(1.6)
            nm = self.mesh(k, ang)
            self.adv(1.0, FadeOut(cur), FadeIn(nm), lv.animate.set_value(n))
            cur = nm
        self.adv(1.0, lv.animate.set_value(40962), FadeIn(cap))
        self.pulse(num4.get_center(), CYAN, r=1.0)
        self.adv(0.5)
        self.later(num4, cap, cur, rim)

        # 5 ---- Grid2Mesh hai phía
        gx = np.linspace(-3.4, 3.4, 13)
        mx = np.linspace(-2.7, 2.7, 4)
        gd = VGroup(*[Dot([x, 4.6, 0], radius=0.09, color=GOLD) for x in gx])
        md = VGroup(*[node("M", [x, 2.0, 0], CYAN, r=0.3, size=18) for x in mx])
        lab = VGroup(txt("lưới kinh–vĩ (1.038.240 đỉnh)", 20, GOLD).move_to([0, 5.1, 0]),
                     txt("lưới mesh (40.962 đỉnh)", 20, CYAN).move_to([0, 1.35, 0]))
        edges = VGroup()
        pairs = []
        for i, x in enumerate(gx):
            near = sorted(range(4), key=lambda j: abs(mx[j] - x))[:2 if i % 3 == 1 else 1]
            for j in near:
                pairs.append((i, j))
                edges.add(Line([x, 4.5, 0], [mx[j], 2.3, 0], color=DIM, stroke_width=1.6))
        n5 = txt("cạnh chỉ nối hai phía → đồ thị hai phía", 22, LIME).move_to([0, 0.5, 0])
        self.beat("g2m", "Grid2Mesh: đồ thị hai phía nối lưới cũ sang lưới mới",
                  "Muốn chuyển dữ liệu từ lưới kinh vĩ sang lưới mới, GraphCast dùng một đồ thị hai phía. Một phía là các điểm lưới cũ, phía kia là các đỉnh mesh. Cạnh chỉ nối điểm lưới với đỉnh mesh gần nó, không bao giờ nối hai điểm cùng phía.",
                  FadeIn(gd, lag_ratio=0.05), FadeIn(md), FadeIn(lab), title="Grid2Mesh")
        self.adv(1.0, Create(edges, lag_ratio=0.05))
        for rep in range(2):
            for k, (i, j) in enumerate(pairs):
                self.pen([[gx[i], 4.5, 0], [mx[j], 2.3, 0]], 1.2, spectral_n(j, 4), lit=False, trail=0.5,
                         delay=0.12 * k, pulse_end=True, pulse_r=0.3)
            self.adv(3.4)
            if rep == 0:
                self.adv(0.5, FadeIn(n5))
        self.later(gd, md, lab, edges, n5)

        # 6 ---- truyền thông điệp
        HC = np.array([0, 3.1, 0])
        hn = {h: Dot(hexpos(*h, HC), radius=0.1, color=SOFT) for h in HEX}
        S = set(HEX)
        fine = [(h, (h[0] + a, h[1] + b)) for h in HEX for a, b in DIRS[::2] + [(1, -1)]
                if (h[0] + a, h[1] + b) in S]
        fl = VGroup(*[Line(hexpos(*u, HC), hexpos(*v, HC), color=DIM, stroke_width=1.2) for u, v in fine])
        hg = VGroup(*hn.values())
        d0 = bfs((0, 0), False)
        n6 = txt("K tầng GNN = thông tin lan xa K bước, như BFS", 22, LIME).move_to([0, -0.2, 0])
        self.beat("mp", "Mỗi tầng: mỗi đỉnh nghe hàng xóm cách 1 bước",
                  "Trên lưới mesh, mỗi tầng của mạng nơ-ron đồ thị cho mỗi đỉnh nghe hàng xóm sát bên. Một tầng, thông tin lan một bước. Hai tầng, hai bước. Ba tầng, ba bước, đúng như duyệt BFS từng lớp của chương này.",
                  FadeIn(fl), FadeIn(hg), title="Truyền thông điệp")
        cols = [GOLD, PEACH, PINK, SKY]
        for k in range(4):
            ring = [h for h in HEX if d0[h] == k]
            for h in ring[:8]:
                self.pulse(hexpos(*h, HC), cols[k], r=0.3)
            self.adv(1.6, *[hn[h].animate.set_color(cols[k]).scale(1.4) for h in ring])
            self.adv(0.8)
        self.adv(0.6, FadeIn(n6))
        self.later(n6)

        # 7 ---- đa tỷ lệ
        coarse = [(h, (h[0] + 2 * a, h[1] + 2 * b)) for h in HEX if h[0] % 2 == 0 and h[1] % 2 == 0
                  for a, b in DIRS[::2] + [(1, -1)] if (h[0] + 2 * a, h[1] + 2 * b) in S]
        cl = VGroup(*[Line(hexpos(*u, HC), hexpos(*v, HC), color=CYAN, stroke_width=2.2, stroke_opacity=0.8) for u, v in coarse])
        df, dc = bfs((-4, 0), False), bfs((-4, 0), True)
        ef, ec = max(df.values()), max(dc.values())
        n7 = VGroup(mono(f"chỉ cạnh ngắn: {ef} bước để tới mọi nơi", 22, SOFT),
                    mono(f"thêm cạnh dài:  {ec} bước", 22, CYAN)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, -0.4, 0])
        self.beat("multi", "Cạnh dài từ lưới thô = đường cao tốc",
                  "GraphCast còn chồng các lưới thô lên lưới mịn. Lưới thô cho thêm những cạnh dài, như đường cao tốc xuyên lục địa. Từ góc trái, chỉ đi cạnh ngắn phải mất tám bước mới phủ hết lưới; có cạnh dài, chỉ cần năm bước.",
                  *[hn[h].animate.set_color(SOFT).scale(1 / 1.4) for h in HEX], title="Đa lưới, đa tỷ lệ")
        self.adv(1.0, Create(cl, lag_ratio=0.05))
        a0 = hexpos(-4, 0, HC)
        self.pen([a0, hexpos(4, 0, HC)], 4.0, SOFT, lit=False, trail=0.4)
        self.pen([hexpos(q, 0, HC) for q in range(-4, 5, 2)], 2.0, CYAN, lit=False, trail=0.8, width=4.0)
        self.adv(4.2)
        for k in range(ec + 1):
            ring = [h for h in HEX if dc[h] == k]
            self.adv(0.9, *[hn[h].animate.set_color(cols[k % 4]) for h in ring])
        self.adv(0.6, FadeIn(n7))
        self.later(n7, cl, fl, hg)

        # 8 ---- bộ nhớ
        l1 = txt("Ma trận kề: 40.962² ≈ 1,68 tỷ ô ≈ 6,7 GB", 22, GOLD).move_to([0, 4.6, 0])
        l2 = txt("CSR: ≈ 490.000 cạnh ≈ 4 MB", 22, PEACH).move_to([0, 2.9, 0])
        bb1 = Rectangle(width=0.02, height=0.45, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_to([-3.4, 4.0, 0], aligned_edge=LEFT)
        bb2 = Rectangle(width=0.02, height=0.45, fill_color=PEACH, fill_opacity=0.9, stroke_width=0).move_to([-3.4, 2.3, 0], aligned_edge=LEFT)
        ticks = VGroup(*[Line([-3.4 + 0.68 * d, 1.75, 0], [-3.4 + 0.68 * d, 1.85, 0], color=DIM) for d in range(11)])
        sc = txt("thang log: mỗi vạch = ×10 byte", 18, SOFT).move_to([0, 1.45, 0])
        n8 = txt("nhỏ hơn hơn 1.600 lần", 28, LIME).move_to([0, 0.4, 0])
        self.beat("mem", "Lưới thưa: lưu bằng CSR, không dùng ma trận",
                  "Lưới mesh rất thưa: mỗi đỉnh chỉ có khoảng mười hai hàng xóm. Nếu lưu bằng ma trận kề, cần một tỷ sáu trăm triệu ô, gần bảy gigabyte. Lưu bằng danh sách cạnh kiểu CSR chỉ khoảng bốn megabyte, nhỏ hơn hơn một nghìn sáu trăm lần.",
                  FadeIn(l1), FadeIn(l2), FadeIn(ticks), FadeIn(sc), title="Lưu lưới thế nào?")
        self.adv(3.0, bb1.animate.stretch_to_fit_width(0.68 * 9.83).move_to([-3.4, 4.0, 0], aligned_edge=LEFT),
                 bb2.animate.stretch_to_fit_width(0.68 * 6.6).move_to([-3.4, 2.3, 0], aligned_edge=LEFT))
        self.pulse(bb2.get_right(), PEACH, r=0.5)
        self.adv(0.8, FadeIn(n8))
        self.orbit_box(n8, LIME, period=5.0)
        self.later(l1, l2, bb1, bb2, ticks, sc, n8)

        # 9 ---- chạy dự báo
        tl = Line([-3.4, 3.4, 0], [3.4, 3.4, 0], color=DIM, stroke_width=2)
        tks = VGroup(*[Line([-3.4 + 6.8 * k / 40, 3.3, 0], [-3.4 + 6.8 * k / 40, 3.5 if k % 4 else 3.65, 0], color=SOFT,
                            stroke_width=1.5) for k in range(41)])
        dl = VGroup(*[mono(f"{d}", 16, SOFT).move_to([-3.4 + 6.8 * d / 10, 3.9, 0]) for d in range(0, 11, 2)])
        pipe = VGroup(txt("Grid2Mesh", 20, GOLD), txt("16 bước truyền thông điệp", 20, CYAN), txt("Mesh2Grid", 20, GOLD)).arrange(RIGHT, buff=0.35).move_to([0, 2.2, 0])
        st = ValueTracker(0)
        num9 = self.counter(st, [0, 1.2, 0], 26, LIME, fmt="bước {} / 40  (mỗi bước 6 giờ)")
        self.beat("roll", "Mỗi lần chạy đoán trước 6 giờ, lặp 40 lần = 10 ngày",
                  "Một lần chạy: Grid2Mesh, mười sáu bước truyền thông điệp trên mesh, rồi Mesh2Grid trả về lưới cũ. Kết quả là thời tiết sáu giờ sau. Lấy kết quả đó làm đầu vào, lặp bốn mươi lần là đủ mười ngày.",
                  FadeIn(tl), FadeIn(tks), FadeIn(dl), FadeIn(pipe), title="Chạy dự báo 10 ngày")
        self.add(num9)
        self.pen(rect_points(pipe, 0.2), 2.5, CYAN, trail=0.6, lit=False)
        self.adv(2.6)
        self.pen([[-3.4, 3.4, 0], [3.4, 3.4, 0]], 8.0, LIME, trail=0.8)
        self.adv(8.0, st.animate(rate_func=linear).set_value(40))
        self.pulse([3.4, 3.4, 0], LIME, r=0.8)
        self.adv(0.5)
        self.later(tl, tks, dl, pipe, num9)

        # 10 ---- tóm tắt + đố
        s = VGroup(txt("1,04 triệu đỉnh lưới → 40.962 đỉnh mesh", 22, GOLD),
                   txt("Grid2Mesh / Mesh2Grid: đồ thị hai phía", 22, CYAN),
                   txt("16 tầng GNN trên CSR → 10 ngày < 1 phút", 22, LIME)).arrange(DOWN, buff=0.28).move_to([0, 4.1, 0])
        qz = VGroup(txt("Đố bạn", 28, GOLD), txt("Chia khối 20 mặt thêm một cấp nữa (k = 7)", 22, INK),
                    txt("thì lưới có bao nhiêu đỉnh?", 22, INK)).arrange(DOWN, buff=0.25).move_to([0, 1.0, 0])
        self.beat("puzzle", "Đố bạn: viết đáp án ở bình luận",
                  "Tóm lại: hơn một triệu điểm lưới được dồn về bốn mươi nghìn đỉnh mesh qua đồ thị hai phía, rồi mười sáu tầng truyền thông điệp làm phần còn lại. Đố bạn: chia khối hai mươi mặt thêm một cấp nữa thì lưới có bao nhiêu đỉnh?",
                  FadeIn(s, lag_ratio=0.3), title="Tóm tắt")
        self.adv(2.0)
        self.adv(0.8, FadeIn(qz))
        self.pen(rect_points(qz, 0.3), 3.0, CYAN, trail=0.6)
        self.adv(3.2)
        self.orbit_box(qz, GOLD, pad=0.35, period=7.0)
        self.end()
