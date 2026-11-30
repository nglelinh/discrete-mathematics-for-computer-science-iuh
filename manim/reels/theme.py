"""Navy vignette theme for new course reels (layout / pacing).

Fixed frame: serif title at the top, one-line takeaway under it, visual in
the centre, bottom third of the 9:16 frame kept clear. One accent (gold),
one soft secondary, red only for warnings. Do not change common.py defaults
so older reels stay as they are.
"""
from pathlib import Path

import numpy as np
from manim import *
from PIL import Image

NAVY = "#101c30"
NAVY_EDGE = "#04070e"
GOLD = "#f5c542"
SOFT = "#9bb0c8"
INK = "#e8eef6"
DIM = "#7b8798"
CELL = "#152033"
WARN = "#ff6b6b"

TITLE_FONT = "Georgia"
BODY_FONT = "Arial"

TITLE_Y = 6.95
TAKE_Y = 5.88
SAFE_BOTTOM = -2.45  # bottom third of a 16-unit frame starts near -2.67


def vignette_path():
    out = Path("/tmp/circuit_reels/navy_vignette.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 1000:
        return str(out)
    w, h = 1080, 1920
    yy, xx = np.ogrid[:h, :w]
    nx = (xx - (w - 1) / 2) / ((w - 1) / 2)
    ny = (yy - (h - 1) / 2) / ((h - 1) / 2)
    r = np.sqrt(nx ** 2 + 0.85 * ny ** 2)
    c0 = np.array([16, 28, 48], dtype=np.float64)
    c1 = np.array([4, 7, 14], dtype=np.float64)
    t = np.clip((r - 0.05) / 1.25, 0, 1) ** 1.15
    img = (c0 * (1.0 - t[..., None]) + c1 * t[..., None]).astype(np.uint8)
    Image.fromarray(img, "RGB").save(out)
    return str(out)


def add_backdrop(scene):
    scene.camera.background_color = NAVY_EDGE
    bg = ImageMobject(vignette_path())
    bg.set_height(config.frame_height)
    bg.set_z_index(-100)
    scene.add(bg)
    return bg


def make_title(text, size=38):
    t = Text(text, font=TITLE_FONT, font_size=size, color=GOLD)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t.move_to([0, TITLE_Y, 0])


def make_takeaway(text, size=22):
    t = Text(text, font=BODY_FONT, font_size=size, color=SOFT)
    if t.width > 8.15:
        t.scale_to_fit_width(8.15)
    return t.move_to([0, TAKE_Y, 0])


def swap_take(scene, old, text, extra=(), rt=0.5):
    new = make_takeaway(text)
    anims = [FadeIn(new) if old is None else FadeTransform(old, new)]
    anims.extend(extra)
    scene.play(*anims, run_time=rt)
    return new
