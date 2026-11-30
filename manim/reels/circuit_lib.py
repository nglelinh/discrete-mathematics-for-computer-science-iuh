"""Cổng logic, bảng chân trị và mốc thời gian cho các reel mạch tổ hợp (9:16)."""
import common as _common
_common.FONT = "Arial"
from common import *
FONT = "Arial"

ON = GOLD
OFF = "#8b9098"
WIRE_W = 3.5
GATE_W = 3.2


class Marks:
    """Ghi mốc thời gian từng cảnh để viết lời dẫn."""

    def __init__(self, scene):
        self.scene = scene
        self.items = []

    def add(self, key):
        t = float(getattr(self.scene, "time", 0.0) or 0.0)
        self.items.append((key, round(t, 2)))
        print(f"  MARK {t:7.2f}  {key}", flush=True)

    def dump(self, path):
        from pathlib import Path
        lines = [f"{t:.2f}\t{k}" for k, t in self.items]
        Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def bit_color(v):
    return ON if int(v) else OFF


def bit_label(v, size=28, pos=None):
    t = Text(str(int(v)), font=FONT, font_size=size, color=bit_color(v), weight=BOLD)
    if pos is not None:
        t.move_to(pos)
    return t


def and_gate(h=1.15, color=WHITE, stroke=GATE_W):
    """Cổng AND kiểu ANSI, gốc ở tâm, ngõ ra bên phải."""
    w = h * 1.15
    r = h / 2
    x_arc = w / 2 - r
    pts_top = [np.array([-w / 2, h / 2, 0]), np.array([x_arc, h / 2, 0])]
    pts_bot = [np.array([x_arc, -h / 2, 0]), np.array([-w / 2, -h / 2, 0]), np.array([-w / 2, h / 2, 0])]
    body = VMobject(color=color, stroke_width=stroke)
    body.set_fill(opacity=0)
    body.append_vectorized_mobject(Line(pts_top[0], pts_top[1], color=color, stroke_width=stroke))
    arc = Arc(radius=r, start_angle=PI / 2, angle=-PI, color=color, stroke_width=stroke)
    arc.shift([x_arc, 0, 0])
    body.append_vectorized_mobject(arc)
    body.append_vectorized_mobject(Line(pts_bot[0], pts_bot[1], color=color, stroke_width=stroke))
    body.append_vectorized_mobject(Line(pts_bot[1], pts_bot[2], color=color, stroke_width=stroke))
    g = VGroup(body)
    g.h, g.w = h, w
    g.in_y = (h / 4, -h / 4)
    return g


def or_gate(h=1.15, color=WHITE, stroke=GATE_W):
    w = h * 1.25
    # input bulge + pointed output
    left = -w / 2
    right = w / 2

    def _bez():
        m = VMobject(color=color, stroke_width=stroke)
        m.set_fill(opacity=0)
        # top curve from left-top to tip
        m.set_points_as_corners([
            [left, h / 2, 0],
        ])
        return m

    # Use two cubic-ish arcs via ArcBetweenPoints + input crescent
    tip = np.array([right, 0, 0])
    top_l = np.array([left + 0.08 * h, h / 2, 0])
    bot_l = np.array([left + 0.08 * h, -h / 2, 0])
    mid_l = np.array([left + 0.28 * h, 0, 0])  # concave input
    top = CubicBezier(top_l, top_l + [0.55 * w, 0, 0], tip + [-0.12 * w, 0.22 * h, 0], tip)
    bot = CubicBezier(tip, tip + [-0.12 * w, -0.22 * h, 0], bot_l + [0.55 * w, 0, 0], bot_l)
    inn = CubicBezier(bot_l, bot_l + [0.22 * h, 0.15 * h, 0], top_l + [0.22 * h, -0.15 * h, 0], top_l)
    for p in (top, bot, inn):
        p.set_color(color).set_stroke(width=stroke).set_fill(opacity=0)
    g = VGroup(top, bot, inn)
    g.h, g.w = h, w
    g.in_y = (h / 4, -h / 4)
    return g


def xor_gate(h=1.15, color=WHITE, stroke=GATE_W):
    base = or_gate(h=h, color=color, stroke=stroke)
    # extra input arc, slightly to the left
    gap = 0.16 * h
    left = -base.w / 2
    top_l = np.array([left + 0.08 * h - gap, h / 2, 0])
    bot_l = np.array([left + 0.08 * h - gap, -h / 2, 0])
    extra = CubicBezier(bot_l, bot_l + [0.22 * h, 0.15 * h, 0], top_l + [0.22 * h, -0.15 * h, 0], top_l)
    extra.set_color(color).set_stroke(width=stroke).set_fill(opacity=0)
    g = VGroup(*base, extra)
    g.h, g.w = h, base.w + gap
    g.shift([gap / 2, 0, 0])  # keep visual center
    g.in_y = (h / 4, -h / 4)
    return g


def not_gate(h=0.85, color=WHITE, stroke=GATE_W):
    w = h * 1.05
    bubble_r = 0.11 * h + 0.05
    tri = Polygon(
        [-w / 2, h / 2, 0],
        [-w / 2, -h / 2, 0],
        [w / 2 - 2 * bubble_r, 0, 0],
        color=color, stroke_width=stroke, fill_opacity=0,
    )
    bub = Circle(radius=bubble_r, color=color, stroke_width=stroke).move_to([w / 2 - bubble_r, 0, 0])
    g = VGroup(tri, bub)
    g.h, g.w = h, w
    g.in_y = (0,)
    return g


def gate_in(gate, k=0, n=None):
    """Điểm ngõ vào thứ k (0 = trên)."""
    n = n or len(getattr(gate, "in_y", (0,)))
    ys = getattr(gate, "in_y", (0,))
    y = ys[k] if k < len(ys) else 0
    return gate.get_left() + np.array([0, y, 0])


def gate_out(gate):
    return gate.get_right()


def io_pin(text, size=30, color=WHITE):
    t = Text(text, font=FONT, font_size=size, color=color)
    return t


def truth_table(headers, rows, col_w=0.85, row_h=0.52, head_color=GOLD, font_size=26):
    """Bảng chân trị đơn giản, căn giữa."""
    n, m = len(rows), len(headers)
    w, h = m * col_w, (n + 1) * row_h
    left, top = -w / 2, h / 2
    cells = VGroup()
    bg = Rectangle(width=w, height=h, stroke_width=0, fill_color=CELL, fill_opacity=1)
    grid = VGroup(bg)
    # header bar
    head_bg = Rectangle(width=w, height=row_h, stroke_width=0, fill_color="#25262c", fill_opacity=1)
    head_bg.move_to([0, top - row_h / 2, 0])
    grid.add(head_bg)
    for j, htxt in enumerate(headers):
        x = left + (j + 0.5) * col_w
        t = Text(str(htxt), font=FONT, font_size=font_size, color=head_color)
        if t.width > col_w * 0.88:
            t.scale_to_fit_width(col_w * 0.88)
        t.move_to([x, top - row_h / 2, 0])
        cells.add(t)
    body = []
    for i, row in enumerate(rows):
        y = top - (i + 1.5) * row_h
        row_mobs = []
        for j, val in enumerate(row):
            x = left + (j + 0.5) * col_w
            t = Text(str(val), font=FONT, font_size=font_size, color=WHITE)
            t.move_to([x, y, 0])
            cells.add(t)
            row_mobs.append(t)
        body.append(row_mobs)
    # lines
    for i in range(n + 2):
        y = top - i * row_h
        grid.add(Line([left, y, 0], [left + w, y, 0], color="#3a3b42", stroke_width=1.2))
    for j in range(m + 1):
        x = left + j * col_w
        grid.add(Line([x, top, 0], [x, top - h, 0], color="#3a3b42", stroke_width=1.2))
    g = VGroup(grid, cells)
    g.headers = headers
    g.rows = body
    g.box = bg
    g.col_w, g.row_h, g.left, g.top = col_w, row_h, left, top
    return g


def highlight_row(table, i, color=GOLD):
    n_cols = len(table.headers)
    # table.top is the local value from construction; after move_to, use the box.
    top = table.box.get_top()[1]
    y = top - (i + 1.5) * table.row_h
    x = table.box.get_center()[0]
    r = Rectangle(
        width=n_cols * table.col_w - 0.06,
        height=table.row_h - 0.06,
        color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.12,
    ).move_to([x, y, 0])
    return r


def wire(a, b, color=DIM, **kw):
    return Line(a, b, color=color, stroke_width=WIRE_W, **kw)


def elbow(a, b, color=DIM, mid_x=None):
    """Đường gãy: ngang-dọc-ngang từ a tới b."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    if mid_x is None:
        mid_x = (a[0] + b[0]) / 2
    p1 = np.array([mid_x, a[1], 0])
    p2 = np.array([mid_x, b[1], 0])
    return VMobject(color=color, stroke_width=WIRE_W).set_points_as_corners([a, p1, p2, b])


def pulse(scene, path, color=ON, rt=0.7):
    """Chấm sáng chạy dọc dây."""
    d = Dot(radius=0.07, color=color)
    scene.add(d)
    scene.play(MoveAlongPath(d, path), run_time=rt, rate_func=linear)
    scene.remove(d)


def set_stroke_tree(mob, color, width=None):
    mob.set_color(color)
    if width is not None:
        mob.set_stroke(width=width)
    for sm in mob.submobjects:
        set_stroke_tree(sm, color, width)


# ---------- Mô phỏng tín hiệu trên mạch ----------
GLOW = "#ffe566"  # chấm 1, sáng hơn GOLD
BADGE_R = 0.17


def bit_badge(v, size=20):
    """Huy hiệu 0/1 nhỏ, gắn lên dây."""
    col = bit_color(v)
    circ = Circle(
        radius=BADGE_R, color=col, stroke_width=2.2,
        fill_color="#0e0e10", fill_opacity=0.9,
    )
    t = Text(str(int(v)), font=FONT, font_size=size, color=col, weight=BOLD)
    return VGroup(circ, t)


def polyline(*pts, color=DIM):
    """Một đường gãy (một VMobject) để chạy chấm dọc dây."""
    pts = [np.array(p, dtype=float) for p in pts]
    return VMobject(color=color, stroke_width=WIRE_W).set_points_as_corners(pts)


def junction(pos, color=WHITE, r=0.06):
    return Dot(pos, radius=r, color=color)


def style_tree(mob, stroke=None, width=None, fill=None, fill_opacity=None):
    if stroke is not None or width is not None:
        kwargs = {}
        if stroke is not None:
            kwargs["color"] = stroke
        if width is not None:
            kwargs["width"] = width
        mob.set_stroke(**kwargs) if kwargs else None
        if stroke is not None:
            mob.set_color(stroke)
    if fill is not None or fill_opacity is not None:
        mob.set_fill(
            color=fill if fill is not None else mob.get_color(),
            opacity=0 if fill_opacity is None else fill_opacity,
        )
    for sm in mob.submobjects:
        style_tree(sm, stroke=stroke, width=width, fill=fill, fill_opacity=fill_opacity)


def travel(scene, path, value, rt=0.7, badge=None, badge_at=0.6, badge_nudge=None):
    """Chấm sáng chạy dọc dây (cả bit 0 lẫn 1), rồi tô màu dây theo giá trị.

    path: một VMobject (Line, elbow, polyline). Không dùng VGroup.
    badge: nếu truyền một list/dict holder, huy hiệu 0/1 được gắn/cập nhật trên dây.
           holder[0] là mobject hiện tại (hoặc None).
    """
    v = int(value)
    col = bit_color(v)
    glow = Dot(radius=0.10, color=col)
    glow.set_fill(col, 1)
    glow.move_to(path.point_from_proportion(0.0))
    scene.add(glow)
    scene.play(MoveAlongPath(glow, path), run_time=rt, rate_func=linear)
    scene.remove(glow)
    set_stroke_tree(path, col, WIRE_W)
    if badge is not None:
        nudge = badge_nudge if badge_nudge is not None else np.array([0, 0.24, 0])
        pos = path.point_from_proportion(badge_at) + nudge
        new = bit_badge(v).move_to(pos)
        if badge[0] is None:
            scene.play(FadeIn(new), run_time=0.2)
        else:
            scene.play(ReplacementTransform(badge[0], new), run_time=0.2)
        badge[0] = new
    return col


def travel_many(scene, pairs, rt=0.7):
    """Chạy song song nhiều dây: pairs = [(path, value), ...]. Không gắn badge."""
    glows = []
    anims = []
    for path, value in pairs:
        col = bit_color(value)
        d = Dot(radius=0.10, color=col)
        d.set_fill(col, 1)
        d.move_to(path.point_from_proportion(0.0))
        scene.add(d)
        glows.append(d)
        anims.append(MoveAlongPath(d, path))
    scene.play(*anims, run_time=rt, rate_func=linear)
    for d in glows:
        scene.remove(d)
    for path, value in pairs:
        set_stroke_tree(path, bit_color(value), WIRE_W)


def flash_gate(scene, gate, color=GOLD, rt=0.4):
    """Nhấn cổng đang được tính, rồi trả về nét trắng."""
    scene.play(
        gate.animate.set_stroke(color, width=GATE_W + 1.8).set_fill(color, 0.28),
        run_time=rt,
    )
    scene.play(
        gate.animate.set_stroke(WHITE, width=GATE_W).set_fill(color, 0.0),
        run_time=rt * 0.65,
    )


def reset_paths(scene, *paths, rt=0.3):
    """Đưa dây về màu DIM (chưa có tín hiệu)."""
    anims = []
    for p in paths:
        anims.append(p.animate.set_color(DIM).set_stroke(width=WIRE_W))
    if anims:
        scene.play(*anims, run_time=rt)


class Switch(VGroup):
    """Công tắc ngõ vào: bật/tắt 0/1, màu rõ, cổng nối bên phải."""

    def __init__(self, name, value=0, font_size=28, box=0.72):
        super().__init__()
        self.value = int(value)
        col = bit_color(self.value)
        self.body = RoundedRectangle(
            width=box, height=box, corner_radius=0.10,
            color=col, stroke_width=2.6,
            fill_color=col, fill_opacity=0.20,
        )
        self.digits = Text(
            str(self.value), font=FONT, font_size=font_size,
            color=col, weight=BOLD,
        ).move_to(self.body)
        self.label = Text(name, font=FONT, font_size=24, color=WHITE)
        self.label.next_to(self.body, UP, buff=0.10)
        self.add(self.body, self.digits, self.label)

    def port(self):
        return self.body.get_right()

    def set(self, scene, value, rt=0.3):
        value = int(value)
        col = bit_color(value)
        new = Text(
            str(value), font=FONT, font_size=self.digits.font_size,
            color=col, weight=BOLD,
        ).move_to(self.body.get_center())
        scene.play(
            self.body.animate.set_stroke(col, 2.6).set_fill(col, 0.20),
            ReplacementTransform(self.digits, new),
            run_time=rt,
        )
        self.remove(self.digits)
        self.digits = new
        self.add(self.digits)
        self.value = value


class Lamp(VGroup):
    """Đèn ngõ ra: sáng khi = 1, tối khi = 0."""

    def __init__(self, name, value=0, font_size=28, r=0.34, name_side=RIGHT):
        super().__init__()
        self.value = int(value)
        col = bit_color(self.value)
        self.body = Circle(
            radius=r, color=col, stroke_width=2.6,
            fill_color=col, fill_opacity=0.16 if self.value else 0.04,
        )
        self.digits = Text(
            str(self.value), font=FONT, font_size=font_size,
            color=col, weight=BOLD,
        ).move_to(self.body)
        self.label = Text(name, font=FONT, font_size=24, color=WHITE)
        self.label.next_to(self.body, name_side, buff=0.12)
        self.add(self.body, self.digits, self.label)

    def port(self):
        return self.body.get_left()

    def set(self, scene, value, rt=0.3):
        value = int(value)
        col = bit_color(value)
        opac = 0.45 if value else 0.04
        new = Text(
            str(value), font=FONT, font_size=self.digits.font_size,
            color=col, weight=BOLD,
        ).move_to(self.body.get_center())
        scene.play(
            self.body.animate.set_stroke(col, 2.6).set_fill(col, opac),
            ReplacementTransform(self.digits, new),
            run_time=rt,
        )
        self.remove(self.digits)
        self.digits = new
        self.add(self.digits)
        self.value = value


class LiveTable:
    """Bảng chân trị: hàng hiện tại sáng đồng bộ với tín hiệu trên mạch."""

    def __init__(self, table):
        self.table = table
        self.hl = None
        self.idx = None

    def select(self, scene, i, rt=0.3):
        new = highlight_row(self.table, i)
        if self.hl is None:
            scene.play(FadeIn(new), run_time=rt)
        else:
            scene.play(ReplacementTransform(self.hl, new), run_time=rt)
        self.hl = new
        self.idx = i

    def clear(self, scene, rt=0.2):
        if self.hl is not None:
            scene.play(FadeOut(self.hl), run_time=rt)
            self.hl = None
            self.idx = None
