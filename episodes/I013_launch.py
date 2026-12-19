"""I013 v3 launch assets: the 16:9 thumbnail pair and the 20-35 s vertical Short / Reel.

Imports the shipped episode (episodes/I013_theseus_mouse_v3.py) for its maze, Shannon's rules and pronunciations,
and changes nothing in it. Every number shown is computed and asserted there (26 moves / 22 bumps / 8 on our
reconstructed maze; the 24-count from Shannon's 1951 transcript). The Short uses only lines already checked for v3.

Thumbs:  manim -qh -s -r 1920,1080 episodes/I013_launch.py TheseusThumbV3      (and TheseusThumbV3B)
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I013_launch.py TheseusReel
Finish:  scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I013_launch/1920p30/TheseusReel.mp4 out/I013_v3_short.mp4
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from I013_theseus_mouse_v3 import *  # noqa: E402,F401,F403  maze data, rules, MazeView, mouse, PRONOUNCE (v3)
from I013_theseus_mouse_v3 import (  # noqa: E402  names starting with capitals that * also brings, made explicit
    BIG, BIG_N, START, GOAL, EV1, EV2, D1, LAST1, ISLAND, RING_WALLS, RING_N, RING, RING_D, RING_GOAL, REV,
    MazeView, TheseusBase, mouse_mob, arrow_glyph, step, P)
from shorts import *  # noqa: E402,F401,F403  safe zones, SafeCaptions, end_card


# ---------------------------------------------------------------- thumbnails (16:9, 1920 x 1080)
def _thumb(hook, accent_idx, sub):
    """Template D (pure visual): jet black, faint dot grid, the reconstructed maze on the right with only the second
    run glowing (emerald) and the mouse at its start; a 2-line, 3-4 word hook on the left with one gold underline.
    Left-centre and the whole top band stay empty (>= 35 % negative space, checked on the PNG)."""
    g = VGroup()
    mz = MazeView(BIG, BIG_N, s=1.02, center=P(3.35, -0.1), goal=GOAL, arrows=False)
    path = VMobject(stroke_color=EMERALD, stroke_width=7).set_points_smoothly(
        [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2])
    m = mouse_mob(1.45).move_to(mz.c(START) + RIGHT * 0.06)
    island = VGroup(*[mz.wall_mobs[k] for k in ISLAND])
    island.set_stroke(STRUCT_ACTIVE, width=2.4)
    g.add(mz, glow(path, EMERALD), m)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=104, color=FG, weight=BOLD) for t in hook]) \
        .arrange(DOWN, buff=0.34, aligned_edge=LEFT)
    ul = Line(words[accent_idx].get_corner(DL), words[accent_idx].get_corner(DR), color=GOLD, stroke_width=7) \
        .shift(DOWN * 0.18)
    small = Text(sub, font=DARK_SERIF, font_size=30, color=STRUCT_ACTIVE, slant=ITALIC)
    left = VGroup(VGroup(words, ul), small).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
    left.scale_to_fit_width(min(left.width, 5.4)).move_to(P(-3.75, -0.1))
    g.add(left)
    return g


class TheseusThumbV3(Scene):
    """A (recommended): hook '75 RELAYS / NO CODE' (A/B variable: the hook). Pairs with the recommended title
    'How a Pile of Switches Learned to Solve a Maze (and Forget)'."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["75 RELAYS", "NO CODE"], 1, "Claude Shannon, 1950"))


class TheseusThumbV3B(Scene):
    """B: hook 'ZERO WRONG / TURNS' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["ZERO WRONG", "TURNS"], 1, "a 1950 mouse of relays"))


# ---------------------------------------------------------------- the Short / Reel (9:16, 1080 x 1920)
class TheseusReel(TheseusBase, DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels: the 8-move second run, the shifted-wall loop
    and the 24-count breakout. Captions and labels stay inside kit/shorts.py's safe area."""

    def construct(self):
        self.dark_setup(vertical=True)
        cap = SafeCaptions(self)
        s = 0.68
        mz = MazeView(BIG, BIG_N, s=s, center=P(SAFE_CENTER_X, 1.0), goal=GOAL, arrows=False)
        top = caps("Claude Shannon \u00b7 1950", 13, FAINT).move_to([SAFE_CENTER_X, 2.83, 0])
        m = mouse_mob(0.7).move_to(mz.c(START))
        self.add(mz, m, top)

        cap.say("In 1950, Claude Shannon built a mouse whose brain was about seventy-five relays.")
        self.play(Indicate(m, color=STRUCT_ACTIVE, scale_factor=1.3), run_time=0.4)
        self.run_events(mz, m, EV1, t=0.05, arrows=False)
        self.vo_wait()

        cap.say("On its second run, it headed straight for the goal, without one false move.")
        self.play(m.animate.move_to(mz.c(START)), run_time=0.4)
        self.turn_to(m, E_, rt=0.1)
        self.run_events(mz, m, EV2, t=0.26, arrows=False)
        path = glow(VMobject(stroke_color=EMERALD, stroke_width=4).set_points_as_corners(
            [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2]), EMERALD)
        self.fill(Create(path))

        rz = MazeView(RING_WALLS, RING_N, s=0.8, center=P(SAFE_CENTER_X, 1.0), goal=RING_GOAL)
        for c, d in RING_D.items():
            rz.arrows[c].become(arrow_glyph(rz.c(c), d, 0.8, color=STRUCT_ACTIVE))
        for c, a in rz.arrows.items():
            if c not in RING_D:
                a.set_opacity(0.3)
        m2 = mouse_mob(0.8).move_to(rz.c(RING[0]))
        cnum = Integer(0, font_size=40, color=FG).move_to([SAFE_CENTER_X, -0.92, 0])
        cap.say("Then Shannon moved the walls, and its memory sent it round in a circle.")
        self.play(FadeOut(VGroup(mz, m, path)), FadeIn(rz), FadeIn(m2), FadeIn(cnum), run_time=0.6)
        lap = [("move", c, RING_D[c]) for c in RING]
        for _ in range(3):
            self.run_events(rz, m2, lap, t=0.12, counters={"move": cnum}, arrows=False)
        self.vo_wait()

        cap.say("So he built in a counter. At the twenty-fourth count, it gave up on its memory and explored its "
                "way out.")
        for _ in range(3):
            self.run_events(rz, m2, lap, t=0.1, counters={"move": cnum}, arrows=False)
        self.play(cnum.animate.set_color(GOLD).scale(1.2), *[rz.arrows[c].animate.set_color(STRUCT_DIM) for c in RING],
                  run_time=0.35)
        self.run_events(rz, m2, REV, t=0.12)
        self.play(Flash(rz.c(RING_GOAL), color=EMERALD, line_length=0.18), run_time=0.4)
        self.vo_wait()

        cap.say("Why does forgetting matter so much? The full story is on the channel.")
        self.play(FadeOut(VGroup(rz, m2, cnum, top)), run_time=0.4)
        cap.clear()
        end_card(self)
        self.wait(0.8)
