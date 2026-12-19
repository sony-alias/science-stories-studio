"""9:16 Shorts / Reels safe-zone master (1080 x 1920), drawn from kit/shorts.py's own numbers.

A reference frame for laying out any vertical Short or Reel: the safe area every word and key picture must stay in,
and the bands each app covers with its interface (top bar, bottom caption and buttons, right action rail). The
numbers come straight from kit/shorts.py, so the master can never disagree with the checks in that module.

Render:  manim -qh -s -r 1080,1920 templates/short_safe_zone_master.py ShortSafeZoneMaster
         (the PNG is kept as templates/short_safe_zone_master.png)
Overlay: use kit/shorts.py's safe_guides() in a check scene (see PropellerReelSafeCheck in episodes/I010_launch.py).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from manim import *  # noqa: E402,F401,F403
from dark_mode import DARK_BG, DARK_SERIF, FG, FAINT, CORAL, EMERALD, STRUCT_DIM, dot_grid  # noqa: E402
from shorts import (SHORT_FRAME_W, SHORT_FRAME_H, SAFE_TOP, SAFE_BOTTOM, SAFE_LEFT, SAFE_RIGHT, SAFE_W,  # noqa: E402
                    SAFE_CENTER_X, CAPTION_Y)


def _band(x0, x1, y0, y1, text, color=CORAL, vertical=False):
    r = Rectangle(width=x1 - x0, height=y1 - y0, stroke_width=0, fill_color=color, fill_opacity=0.16) \
        .move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    t = Text(text, font=DARK_SERIF, font_size=13, color=color)
    if vertical:
        t.rotate(PI / 2)
    t.move_to(r)
    if t.width > r.width - 0.1:
        t.scale_to_fit_width(r.width - 0.1)
    if t.height > r.height - 0.06:
        t.scale_to_fit_height(max(0.05, r.height - 0.06))
    return VGroup(r, t)


class ShortSafeZoneMaster(Scene):
    def construct(self):
        self.camera.frame_width = SHORT_FRAME_W
        self.camera.frame_height = SHORT_FRAME_H
        self.camera.background_color = DARK_BG
        L, R, T, B = -SHORT_FRAME_W / 2, SHORT_FRAME_W / 2, SHORT_FRAME_H / 2, -SHORT_FRAME_H / 2
        self.add(dot_grid(w=SHORT_FRAME_W + 0.1, h=SHORT_FRAME_H + 0.2, step=0.3))
        self.add(_band(L, R, SAFE_TOP, T, "top bar: title, account, search"))
        self.add(_band(L, R, B, SAFE_BOTTOM, "bottom: caption, music, buttons"))
        self.add(_band(SAFE_RIGHT, R, SAFE_BOTTOM, SAFE_TOP, "action rail: like, comment, share", CORAL, vertical=True))
        self.add(_band(L, SAFE_LEFT, SAFE_BOTTOM, SAFE_TOP, "margin", STRUCT_DIM))
        safe = Rectangle(width=SAFE_W, height=SAFE_TOP - SAFE_BOTTOM, color=EMERALD, stroke_width=2) \
            .move_to([SAFE_CENTER_X, (SAFE_TOP + SAFE_BOTTOM) / 2, 0])
        cap = DashedLine([SAFE_LEFT, CAPTION_Y, 0], [SAFE_RIGHT, CAPTION_Y, 0], color=FG, stroke_width=1,
                         dash_length=0.06)
        info = VGroup(Text("SAFE AREA", font=DARK_SERIF, font_size=18, color=EMERALD),
                      Text("every word and key picture", font=DARK_SERIF, font_size=12, color=FG),
                      Text(f"x {SAFE_LEFT:+.2f} to {SAFE_RIGHT:+.2f}, y {SAFE_BOTTOM:+.2f} to {SAFE_TOP:+.2f} units",
                           font=DARK_SERIF, font_size=10, color=FAINT),
                      Text("(4.5 x 8 frame; 240 px per unit)", font=DARK_SERIF, font_size=10, color=FAINT)) \
            .arrange(DOWN, buff=0.08).move_to([SAFE_CENTER_X, 0.6, 0])
        capl = Text("caption line (SafeCaptions)", font=DARK_SERIF, font_size=10, color=FG) \
            .next_to(cap, UP, buff=0.06)
        self.add(safe, cap, capl, info)
