"""glow_reel.py - khung reel "bút phát sáng" cho khóa Toán rời rạc (9:16, không tiếng).

Một ValueTracker `self.t` chạy theo đúng thời gian của cảnh (mọi play đều đẩy t), nên các bút sáng,
vệt sao chổi và chớp sáng (fx_glow) luôn chuyển động đều và khớp nhau. Mỗi beat có đúng AFTER giây
sau mốc, nên mốc lời dẫn đều đặn (1.05, 18.50, 35.95, ...).

Nền: gradient navy được dither (nhiễu tam giác) và thêm hạt rất nhẹ để chống banding khi nén.
"""
import common as _common
_common.FONT = "Arial"

from pathlib import Path

import numpy as np
from manim import *  # noqa: F401,F403
from PIL import Image

from fx_glow import (  # noqa: F401
    PathFollower, TimedPulse, comet_trail, flash, glow_dot, lit_path, smooth, spectral, spectral_n,
)
from theme import (  # noqa: F401
    BODY_FONT, CELL, DIM, GOLD, INK, NAVY_EDGE, SAFE_BOTTOM, SOFT, TITLE_FONT, WARN, make_title,
    make_takeaway,
)

AFTER = 16.5          # giây sau mỗi mốc trước khi đổi tiêu đề (beat ~17.45 s)
MONO = "Menlo"
CYAN = spectral(0.17)
MINT = spectral(0.33)
LIME = spectral(0.5)
PEACH = spectral(0.83)
PINK = spectral(1.0)
SKY = spectral(0.0)


def dither_backdrop_path():
    out = Path("/tmp/circuit_reels/navy_vignette_dither_v1.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 100000:
        return str(out)
    w, h = 1080, 1920
    yy, xx = np.ogrid[:h, :w]
    nx = (xx - (w - 1) / 2) / ((w - 1) / 2)
    ny = (yy - (h - 1) / 2) / ((h - 1) / 2)
    r = np.sqrt(nx ** 2 + 0.85 * ny ** 2)
    c0 = np.array([16, 28, 48], dtype=np.float64)
    c1 = np.array([4, 7, 14], dtype=np.float64)
    t = np.clip((r - 0.05) / 1.25, 0, 1) ** 1.15
    img = c0 * (1.0 - t[..., None]) + c1 * t[..., None]
    rng = np.random.default_rng(7)
    # dither tam giác (cùng cho 3 kênh) + hạt rất nhẹ
    img = img + (rng.uniform(-0.5, 0.5, (h, w, 1)) + rng.uniform(-0.5, 0.5, (h, w, 1)))
    img = img + rng.normal(0.0, 0.9, (h, w, 1))
    Image.fromarray(np.clip(np.round(img), 0, 255).astype(np.uint8), "RGB").save(out)
    return str(out)


def txt(s, size=24, color=INK, font=BODY_FONT, **kw):
    return Text(s, font=font, font_size=size, color=color, **kw)


def mono(s, size=24, color=INK, **kw):
    return Text(s, font=MONO, font_size=size, color=color, **kw)


def node(label, pos, color=GOLD, r=0.34, size=24, fill=CELL, label_color=None):
    c = Circle(radius=r, stroke_color=color, stroke_width=2.6, fill_color=fill, fill_opacity=1)
    c.move_to(pos)
    lab = txt(str(label), size=size, color=label_color or INK).move_to(pos)
    return VGroup(c, lab)


def cell(label, pos, w=0.62, h=0.62, color=SOFT, size=24, font=MONO, fill=CELL, label_color=INK):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=color, stroke_width=2.0,
                         fill_color=fill, fill_opacity=1).move_to(pos)
    lab = Text(str(label), font=font, font_size=size, color=label_color).move_to(pos)
    return VGroup(r, lab)


class GlowReel(Scene):
    REEL_TITLE = ""
    VO_HEADER = ""

    # ---------- khung ----------
    def setup_reel(self, title=None):
        self.camera.background_color = NAVY_EDGE
        bg = ImageMobject(dither_backdrop_path())
        bg.set_height(config.frame_height)
        bg.set_z_index(-100)
        self.add(bg)
        self.t = ValueTracker(0.0)
        self.add(self.t)
        self.beats = []
        self.take = None
        self._mark = None
        self.live = []
        self.pending = []
        self.title = make_title(title or self.REEL_TITLE)
        self.adv(0.55, FadeIn(self.title))

    def now(self):
        return self.t.get_value()

    def adv(self, dur, *anims):
        """Đẩy đồng hồ t thêm dur giây, chạy kèm các animation khác (cùng run_time)."""
        self.play(self.t.animate(rate_func=linear).increment_value(dur), *anims, run_time=dur)

    def beat(self, key, take, narr, *anims, title=None):
        self._pad()
        outs = []
        if self.pending:
            mobs = list(self.pending)
            self.freeze(*mobs)
            outs = [FadeOut(m) for m in mobs]
            self.pending = []
        if title or outs:
            tr = []
            if title:
                nxt = make_title(title)
                tr = [ReplacementTransform(self.title, nxt)]
                self.title = nxt
            self.adv(0.45, *tr, *outs)
            if outs:
                self._purge(mobs)
        new = make_takeaway(take, size=28)
        a = FadeIn(new) if self.take is None else FadeTransform(self.take, new)
        self.adv(0.5, a, *anims)
        self.take = new
        tm = float(self.renderer.time)
        self.beats.append((round(tm, 2), key, narr))
        print(f"  MARK {tm:7.2f}  {key}", flush=True)
        self._mark = tm

    def left(self):
        return self._mark + AFTER - float(self.renderer.time)

    def _pad(self):
        if self._mark is not None:
            rem = self.left()
            if rem > 0.01:
                self.adv(rem)

    def end(self):
        self._pad()
        fps = int(round(config.frame_rate))
        name = type(self).__name__
        lines = [f"# {self.VO_HEADER}", "# (start_sec, scene_key, narration)", "BEATS = ["]
        for tm, key, narr in self.beats:
            lines.append(f"    ({tm:.2f}, {key!r},\n     {narr!r}),")
        lines.append("]")
        p = Path(f"/tmp/circuit_reels/{name}_beats{fps}.py")
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"  BEATS -> {p}  end={float(self.renderer.time):.2f}", flush=True)

    # ---------- bút sáng ----------
    def pen(self, points, dur, color=GOLD, closed=False, trail=0.55, width=3.2, lit=True,
            lit_width=2.6, lit_opacity=0.9, radius=0.045, halo=0.2, pulse_end=False, pulse_r=0.7,
            delay=0.0, z=5, linger=0.35, fade=0.5):
        """Chấm sáng đi đều theo đường gấp khúc trong dur giây (bắt đầu sau delay giây),
        vệt sao chổi mờ dần, đường đã đi được thắp sáng; tuỳ chọn chớp sáng ở đích."""
        f = PathFollower(points, closed)
        t0 = self.now() + delay

        def uu(s):
            return min(max((s - t0) / dur, 0.0), 1.0)

        def pos(s):
            return f.point_at(uu(s))

        g = VGroup()
        if lit:
            g.add(lit_path(f, lambda: uu(self.t.get_value()), color, lit_width, lit_opacity))
        g.add(comet_trail(pos, self.t, color=color, length=trail, width=(width, 0.3), t_min=t0))
        dot = glow_dot(pos(t0), color, radius, halo)
        for sub in dot:
            sub._o0 = sub.get_fill_opacity()

        def dot_upd(m):
            now = self.t.get_value()
            m.move_to(pos(now))
            if linger is not None:
                k = 1.0 - min(max((now - (t0 + dur + linger)) / fade, 0.0), 1.0)
                for sub in m:
                    sub.set_fill(opacity=sub._o0 * k)
        dot.add_updater(dot_upd)
        g.add(dot)
        if pulse_end:
            g.add(TimedPulse(self.t, [t0 + dur], f.point_at(1.0), color=color, r_max=pulse_r))
        g.set_z_index(z)
        self.add(g)
        self.live.append(g)
        return g

    def orbit(self, points, period=5.0, color=GOLD, trail=0.9, width=3.0, radius=0.04, halo=0.18, z=5):
        """Chấm sáng chạy vòng mãi trên đường khép kín (chu kỳ period giây): giữ khung luôn có chuyển động."""
        f = PathFollower(points, closed=True)
        t0 = self.now()

        def pos(s):
            return f.point_at(((s - t0) / period) % 1.0)

        tr = comet_trail(pos, self.t, color=color, length=trail, width=(width, 0.3), t_min=t0)
        dot = glow_dot(pos(t0), color, radius, halo)
        dot.add_updater(lambda m: m.move_to(pos(self.t.get_value())))
        g = VGroup(tr, dot).set_z_index(z)
        self.add(g)
        self.live.append(g)
        return g

    def orbit_box(self, mob, color=GOLD, pad=0.22, period=5.0):
        l, r = mob.get_left()[0] - pad, mob.get_right()[0] + pad
        b, t = mob.get_bottom()[1] - pad, mob.get_top()[1] + pad
        return self.orbit([[l, t, 0], [r, t, 0], [r, b, 0], [l, b, 0]], period, color)

    def pulse(self, point, color=GOLD, r=0.8, at=0.0):
        p = TimedPulse(self.t, [self.now() + at], point, color=color, r_max=r)
        p.set_z_index(6)
        self.add(p)
        self.live.append(p)
        return p

    def freeze(self, *mobs):
        for m in mobs:
            m.clear_updaters()

    def drop(self, *mobs, dur=0.5):
        self.freeze(*mobs)
        self.adv(dur, *[FadeOut(m) for m in mobs])
        self._purge(mobs)

    def _purge(self, mobs):
        # FadeOut chỉ gỡ nhóm; con được add riêng (FadeIn từng phần tử) vẫn còn -> gỡ cả họ
        fam = [f for m in mobs for f in m.get_family()]
        self.remove(*fam)

    def later(self, *extra):
        """Hẹn làm mờ (cùng mọi bút đang sống) ở đầu beat kế tiếp, sau khi giữ khung đủ AFTER giây."""
        self.pending += self.live + [m for m in extra if m is not None]
        self.live = []

    def sweep(self, *extra, dur=0.5):
        """Tắt mọi bút/chớp đang sống và làm mờ thêm các mobject trong extra."""
        mobs = list(self.live) + [m for m in extra if m is not None]
        self.live = []
        if mobs:
            self.drop(*mobs, dur=dur)


def ring_points(center, rx, ry, n=72, start=PI / 2):
    cx, cy = center[0], center[1]
    return [[cx + rx * np.cos(start + 2 * PI * k / n), cy + ry * np.sin(start + 2 * PI * k / n), 0]
            for k in range(n + 1)]


def rect_points(mob, pad=0.15):
    l, r = mob.get_left()[0] - pad, mob.get_right()[0] + pad
    b, t = mob.get_bottom()[1] - pad, mob.get_top()[1] + pad
    return [[l, t, 0], [r, t, 0], [r, b, 0], [l, b, 0], [l, t, 0]]
