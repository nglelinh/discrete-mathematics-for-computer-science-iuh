"""fx_glow.py - hiệu ứng "bút phát sáng" dùng lại cho reel Manim (1080x1920, nền tối).

Học theo phong cách reel hình học của matheorems (chỉ học hiệu ứng/chuyển động, không dùng lại hình/âm thanh):
chấm sáng có quầng mềm, vệt sao chổi mờ dần theo độ đục + độ dày, chuyển động đều theo độ dài cung,
bảng màu phổ trên nền tối, chớp sáng ở các thời điểm đồng bộ.

Cách dùng: một ValueTracker `t` (giây) điều khiển mọi thứ bằng updater, rồi
    self.play(t.animate.set_value(T), run_time=T, rate_func=linear)
nên tốc độ luôn đều và mọi hiệu ứng khớp nhau theo thời gian (không lệch pha khi dựng lại).

API (đều chỉ dùng Cairo của Manim CE, không cần LaTeX):
  spectral(x)                      màu phổ, x trong [0,1] (xanh dương -> lục -> vàng -> cam -> hồng)
  spectral_n(i, n)                 màu thứ i trong n màu rải đều
  PathFollower(points, closed)     đi theo đường gấp khúc đều theo độ dài cung: point_at(u), subpath(u0,u1), vertex_index(u)
  glow_dot(point, color, ...)      chấm: lõi trắng + quầng mềm nhiều lớp (xấp xỉ Gauss)
  comet_trail(pos_at, t, ...)      vệt đuôi độ dài cố định, mờ dần và mảnh dần, cập nhật bằng updater
  lit_path(follower, u_fn, ...)    đoạn đường "đã được vẽ sáng" từ u0 đến u(t)
  TimedPulse(t, times, point, ...) vòng thu vào + chớp + vòng toả ra tại các thời điểm cho trước (theo t)
  flash(point, ...)                phiên bản Animation (dùng với self.play) của chớp sáng
  pulse_group(group, ...)          nhấp nháy nhẹ cả nhóm (phóng to + sáng lên) bằng Animation
  typewriter(text, t, t0, dur)     chữ hiện dần kèm con trỏ nhấp nháy, trả về mobject con trỏ
  smooth(x)                        smoothstep 0..1
Mẹo: để quầng sáng trông "toả" thật hơn, có thể thêm bloom khi nén bằng ffmpeg, xem BLOOM_VF.
"""
import numpy as np
from manim import *

# Bảng màu lấy mẫu từ reel tham khảo (pastel sáng, hợp nền tối): xanh dương, cyan, bạc hà, vàng chanh, vàng, cam, hồng.
SPECTRAL_STOPS = ["#8fc4ff", "#8cfff7", "#8dffbd", "#dbff9a", "#fffeb0", "#f3b28d", "#ec738f"]

# (bản topology: thêm format=gbrp; blend screen trên yuv420p làm ám tím toàn khung)
# Bloom tuỳ chọn khi nén (chạy trên máy dựng): cộng một bản mờ vào chính nó ở chế độ screen.
BLOOM_VF = "format=gbrp,split[a][b];[b]gblur=sigma=14[bl];[a][bl]blend=all_mode=screen:all_opacity=0.35"


def smooth(x):
    """smoothstep: 0 khi x<=0, 1 khi x>=1."""
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def spectral(x):
    """Màu phổ (hex) cho x trong [0,1], nội suy giữa SPECTRAL_STOPS."""
    x = min(max(float(x), 0.0), 1.0) * (len(SPECTRAL_STOPS) - 1)
    i = min(int(x), len(SPECTRAL_STOPS) - 2)
    return interpolate_color(ManimColor(SPECTRAL_STOPS[i]), ManimColor(SPECTRAL_STOPS[i + 1]), x - i).to_hex()


def spectral_n(i, n):
    """Màu của phần tử thứ i trong n phần tử (i = 0..n-1) trên cùng bảng phổ."""
    return spectral(i / max(n - 1, 1))


class PathFollower:
    """Đi dọc đường gấp khúc với tốc độ đều theo độ dài cung.
    u trong [0,1] là tỉ lệ độ dài đã đi (u*length là quãng đường thật), nên nội suy tuyến tính theo u
    cho vận tốc không đổi, kể cả khi đi qua các đỉnh. closed=True: u được lấy modulo 1."""

    def __init__(self, points, closed=False):
        P = np.array([np.pad(np.asarray(p, float), (0, 3 - len(p))) for p in points])
        if closed and not np.allclose(P[0], P[-1]):
            P = np.vstack([P, P[:1]])
        self.P = P
        seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
        self.cum = np.concatenate([[0.0], np.cumsum(seg)])
        self.length = float(self.cum[-1])
        self.closed = closed

    def _s(self, u):
        if self.closed:
            u = u % 1.0 if u not in (1.0,) else 1.0
        return min(max(u, 0.0), 1.0) * self.length

    def point_at(self, u):
        s = self._s(u)
        return np.array([np.interp(s, self.cum, self.P[:, k]) for k in range(3)])

    def subpath(self, u0, u1):
        """Các điểm của đường từ u0 đến u1 (0<=u0<=u1<=1), gồm cả các đỉnh ở giữa."""
        s0, s1 = min(max(u0, 0.0), 1.0) * self.length, min(max(u1, 0.0), 1.0) * self.length
        mid = self.P[(self.cum > s0 + 1e-9) & (self.cum < s1 - 1e-9)]
        return [self.point_at(u0), *mid, self.point_at(u1)]

    def vertex_index(self, u):
        """Chỉ số đỉnh gần nhất đã đi qua (0 = điểm xuất phát)."""
        s = self._s(u)
        return int(np.searchsorted(self.cum, s + 1e-9, side="right") - 1)


def glow_dot(point=ORIGIN, color=WHITE, radius=0.035, halo=0.17, layers=7, peak=0.55, core_color=WHITE):
    """Chấm sáng: lõi `core_color` bán kính `radius`, quầng màu `color` bán kính ~halo gồm `layers` lớp
    sắp theo hình Gauss (đỉnh độ đục = peak ở tâm). Trả về VGroup; dùng .move_to(p) để dịch chuyển."""
    sigma = halo / np.sqrt(np.log(2 * layers))
    alpha = 1 - (1 - peak) ** (1.0 / layers)
    g = VGroup()
    for j in range(1, layers + 1):
        r = max(sigma * np.sqrt(np.log(layers / (j - 0.5))), radius * 1.15)
        g.add(Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=alpha))
    g.add(Circle(radius=radius, stroke_width=0, fill_color=core_color, fill_opacity=1.0))
    return g.move_to(point)


def comet_trail(pos_at, t, color=WHITE, length=0.5, n=14, width=(4.0, 0.3), opacity=(0.95, 0.0),
                t_min=0.0, power=1.5):
    """Vệt đuôi độ dài cố định `length` giây phía sau điểm pos_at(t). Gồm n đoạn thẳng, đoạn càng xa đầu
    càng mờ (opacity head->tail, theo luỹ thừa `power`) và càng mảnh (width head->tail).
    pos_at(giây) -> toạ độ; trước t_min vệt bị cắt ở điểm đầu. Rất nhẹ: n đoạn, mỗi khung chỉ đặt lại 2 điểm."""
    g = VGroup(*[VMobject() for _ in range(n)])
    for k, seg in enumerate(g):
        f = k / max(n - 1, 1)
        seg.set_stroke(color, width[0] + (width[1] - width[0]) * f, opacity[0] + (opacity[1] - opacity[0]) * f ** power)
        seg._w = seg.get_stroke_width()
        seg._o = seg.get_stroke_opacity()

    def upd(m):
        now = t.get_value()
        for k, seg in enumerate(m):
            a = pos_at(max(now - length * k / n, t_min))
            b = pos_at(max(now - length * (k + 1) / n, t_min))
            if np.linalg.norm(a - b) < 1e-6:
                seg.set_stroke(opacity=0)
            else:
                seg.set_points_as_corners([a, b])
                seg.set_stroke(color, seg._w, seg._o)
    g.add_updater(upd)
    upd(g)
    return g


def lit_path(follower, u_fn, color, width=2.6, opacity=1.0, u0=0.0):
    """Đoạn đường sáng từ u0 đến u_fn() (u_fn gọi mỗi khung, thường dựa trên t)."""
    m = VMobject().set_stroke(color, width, opacity)

    def upd(mob):
        u = u_fn()
        if u <= u0 + 1e-6:
            mob.set_stroke(opacity=0)
        else:
            mob.set_points_as_corners(follower.subpath(u0, min(u, 1.0)))
            mob.set_stroke(color, width, opacity)
    m.add_updater(upd)
    upd(m)
    return m


class TimedPulse(VGroup):
    """Chớp sáng theo thời gian tại `point` ở mỗi thời điểm trong `times` (giây của tracker t):
    `lead` giây trước đó một vòng thu vào, đúng lúc đó chớp đĩa sáng, rồi một vòng toả ra tắt dần trong `dur` giây.
    Dựa hoàn toàn vào t nên luôn khớp nhạc/lời. Lưu ý: chớp ở đúng cuối video chỉ thấy phần thu vào (lead)."""

    def __init__(self, t, times, point=ORIGIN, color=WHITE, r_max=0.9, r_core=0.3, dur=0.9, lead=0.45):
        super().__init__()
        self.disc = Circle(radius=r_core, stroke_width=0, fill_color=color, fill_opacity=0)  # đĩa lõi (mềm nhờ lớp quầng bên dưới)
        self.ring = Circle(radius=r_max, stroke_color=color, stroke_width=2.5, fill_opacity=0).set_stroke(opacity=0)
        self.glow = glow_dot(ORIGIN, color, radius=0.001, halo=r_core * 1.6, layers=6, peak=0.0)
        self.add(self.glow, self.disc, self.ring)
        self.move_to(point)
        c = np.array(point, float)

        def upd(_):
            now = t.get_value()
            cands = [now - T for T in times if -lead <= now - T <= dur]
            dt = cands[0] if cands else dur + 1.0
            disc_o = ring_o = 0.0
            ring_r = r_max
            if -lead <= dt < 0:                       # vòng thu vào
                x = (-dt) / lead
                ring_r, ring_o = 0.14 + (r_max * 0.7 - 0.14) * x ** 1.5, 0.55 * (1 - x)
            elif 0 <= dt <= dur:                      # chớp + vòng toả ra
                x = dt / dur
                disc_o, ring_r, ring_o = 0.38 * (1 - smooth(x * 1.4)) ** 2, 0.14 + (r_max - 0.14) * smooth(x) ** 0.6, 0.6 * (1 - x) ** 2
            self.disc.set_fill(opacity=disc_o)
            self.disc.scale_to_fit_width(2 * r_core * (1 + 0.6 * min(max(dt / dur, 0), 1)))
            ring_r = max(ring_r, 0.02)
            self.disc.move_to(c)
            self.ring.set_stroke(opacity=ring_o)
            self.ring.scale_to_fit_width(2 * ring_r)
            self.ring.move_to(c)
            for k, layer in enumerate(self.glow[:-1]):
                layer.set_fill(opacity=disc_o * 0.35)
            self.glow[-1].set_fill(opacity=disc_o * 0.9)
        self.add_updater(upd)
        upd(self)


def flash(point, color=WHITE, r_max=0.8, r_core=0.25, run_time=0.9):
    """Chớp sáng dạng Animation (dùng self.play(flash(p))): đĩa sáng tắt dần + vòng toả ra."""
    disc = Circle(radius=r_core, stroke_width=0, fill_color=color, fill_opacity=0.5).move_to(point)
    ring = Circle(radius=0.14, stroke_color=color, stroke_width=2.5, fill_opacity=0).move_to(point)
    grp = VGroup(disc, ring)

    def f(m, a):
        disc.set_fill(opacity=0.5 * (1 - a) ** 2)
        ring.become(Circle(radius=0.14 + (r_max - 0.14) * smooth(a) ** 0.6, stroke_color=color,
                           stroke_width=2.5, fill_opacity=0).move_to(point).set_stroke(opacity=0.6 * (1 - a) ** 2))
    return UpdateFromAlphaFunc(grp, f, run_time=run_time, rate_func=linear, remover=True)


def pulse_group(group, scale=1.06, run_time=0.5):
    """Nhấp nháy nhẹ cả nhóm: phóng to rồi về lại (Animation, dùng self.play(pulse_group(g)))."""
    base = group.copy()

    def f(m, a):
        m.become(base.copy().scale(1 + (scale - 1) * np.sin(np.pi * a), about_point=base.get_center()))
    return UpdateFromAlphaFunc(group, f, run_time=run_time, rate_func=linear)


def typewriter(text, t, t0=0.0, dur=1.5, cursor=True, blink_hz=3.0, hold=0.6):
    """Chữ hiện dần từ t0 trong dur giây theo t. Trả về mobject con trỏ (thêm vào scene); text được gắn updater.
    Con trỏ nhấp nháy rồi tắt sau `hold` giây khi gõ xong."""
    N = len(text.submobjects)
    cur = Rectangle(width=0.03, height=text.height * 1.15, stroke_width=0, fill_color=WHITE, fill_opacity=1)

    def upd(m):
        k = int(round(min(max((t.get_value() - t0) / dur, 0.0), 1.0) * N))
        for i, ch in enumerate(m.submobjects):
            ch.set_fill(opacity=1.0 if i < k else 0.0)
        x = m.submobjects[k - 1].get_right()[0] + 0.05 if k > 0 else m.get_left()[0] - 0.02
        cur.move_to([x, m.get_center()[1], 0])
        now = t.get_value()
        on = cursor and now >= t0 and now < t0 + dur + hold and (int(now * blink_hz * 2) % 2 == 0 or now < t0 + dur)
        cur.set_fill(opacity=1.0 if on else 0.0)
    text.add_updater(upd)
    upd(text)
    return cur
