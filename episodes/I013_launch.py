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
# Layout (units; the frame is 4.5 x 8, centred on 0): everything on the centre line, inside kit/shorts.py's
# symmetric safe area. Hook headline 2.95 .. 2.2, maze 2.0 .. -0.9, counter about -1.2, captions about -1.75.
HOOK_Y, MAZE_Y, COUNT_Y = 2.45, 0.5, -1.2


def reel_hook(size=26):
    """The Short's headline (also its first frame): 'The mouse that / learned to forget', one gold underline."""
    l1 = Text("The mouse that", font=DARK_SERIF, font_size=size, color=FG)
    l2 = Text("learned to forget", font=DARK_SERIF, font_size=size, color=FG, weight=BOLD)
    g = VGroup(l1, l2).arrange(DOWN, buff=0.12)
    ul = Line(l2[-6:].get_corner(DL), l2[-6:].get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.08)
    hook = VGroup(g, ul)
    if hook.width > SAFE_W - 0.3:
        hook.scale_to_fit_width(SAFE_W - 0.3)
    return hook.move_to([0, HOOK_Y, 0])


def ring_view(s=0.72, top_rows_only=False):
    """The vicious-circle maze. top_rows_only keeps just rows 0-1 (the ring, the exit and the goal), whose bottom edge
    is already a full wall, so the hero picture can be drawn bigger."""
    rz = MazeView(RING_WALLS, RING_N, s=s, center=P(0, MAZE_Y), goal=RING_GOAL)
    for c, d in RING_D.items():
        rz.arrows[c].become(arrow_glyph(rz.c(c), d, s, color=STRUCT_ACTIVE))
    for c, a in rz.arrows.items():
        if c not in RING_D:
            a.set_opacity(0.3)
    if top_rows_only:
        y_cut = rz.lp((0, 2))[1] - 0.06           # everything wholly below the row-1 / row-2 wall goes
        for grp in (rz.floor, rz.parts, rz.arrow_grp):
            for mob in grp:
                if mob.get_center()[1] < y_cut:
                    mob.set_opacity(0)
    return rz


class TheseusReel(TheseusBase, DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels: the 8-move second run, the shifted-wall loop
    and the 24-count breakout. Everything centred and inside kit/shorts.py's safe area; the opening frame (hook +
    maze + mouse) doubles as the in-app thumbnail frame."""

    def construct(self):
        self.dark_setup(vertical=True)
        cap = SafeCaptions(self)
        s = 0.58
        mz = MazeView(BIG, BIG_N, s=s, center=P(0, MAZE_Y), goal=GOAL, arrows=False)
        hook = reel_hook()
        m = mouse_mob(0.62).move_to(mz.c(START))
        self.add(mz, m, hook)

        cap.say("In 1950, Claude Shannon built a mouse whose brain was about seventy-five relays.")
        self.play(Indicate(m, color=STRUCT_ACTIVE, scale_factor=1.3), run_time=0.4)
        self.run_events(mz, m, EV1, t=0.05, arrows=False)
        self.vo_wait()
        self.wait(0.55)   # breather between beats (NIGHTLY.md 4b pacing)

        cap.say("On its second run, it headed straight for the goal, without one false move.")
        self.play(m.animate.move_to(mz.c(START)), run_time=0.4)
        self.turn_to(m, E_, rt=0.1)
        self.run_events(mz, m, EV2, t=0.26, arrows=False)
        path = glow(VMobject(stroke_color=EMERALD, stroke_width=4).set_points_as_corners(
            [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2]), EMERALD)
        self.fill(Create(path))

        rz = ring_view()
        m2 = mouse_mob(0.7).move_to(rz.c(RING[0]))
        cnum = Integer(0, font_size=40, color=FG).move_to([0, COUNT_Y, 0])
        cap.say("Then Shannon moved the walls, and its memory sent it round in a circle.")
        self.play(FadeOut(VGroup(mz, m, path)), FadeIn(rz), FadeIn(m2), FadeIn(cnum), run_time=0.6)
        lap = [("move", c, RING_D[c]) for c in RING]
        for _ in range(3):
            self.run_events(rz, m2, lap, t=0.12, counters={"move": cnum}, arrows=False)
        self.vo_wait()
        self.wait(0.55)   # breather between beats (NIGHTLY.md 4b pacing)

        cap.say("So he built in a counter. At the twenty-fourth count, it gave up on its memory and explored its "
                "way out.")
        for _ in range(3):
            self.run_events(rz, m2, lap, t=0.1, counters={"move": cnum}, arrows=False)
        self.play(cnum.animate.set_color(EMERALD).scale(1.2), *[rz.arrows[c].animate.set_color(STRUCT_DIM) for c in RING],
                  run_time=0.35)
        self.run_events(rz, m2, REV, t=0.12)
        self.play(Flash(rz.c(RING_GOAL), color=EMERALD, line_length=0.18), run_time=0.4)
        self.vo_wait()
        self.wait(0.55)   # breather between beats (NIGHTLY.md 4b pacing)

        cap.say("Why does forgetting matter so much? The full story is on the channel.")
        self.play(FadeOut(VGroup(rz, m2, cnum, hook)), run_time=0.4)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class TheseusReelCover(ShortScene):
    """The Short's cover / custom thumbnail (1080 x 1920), for YouTube's Shorts thumbnail and Instagram's Reel cover.
    Jet black, faint dot grid, one hero picture (the vicious circle: arrows in a ring, the mouse in it, a coral
    glowing loop and the emerald way out), a 3-word hook with one gold underline, all inside the safe area and
    centred, with the middle third readable when the feed crops it to a square-ish tile."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("TRAPPED BY", font=DARK_SERIF, font_size=46, color=FG, weight=BOLD)
        l2 = Text("ITS MEMORY", font=DARK_SERIF, font_size=46, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([0, 2.15, 0])
        rz = ring_view(s=0.8, top_rows_only=True)
        rz.shift(UP * (0.35 - rz.lp((0, 1))[1]))   # the two visible rows centred a little above the middle
        loop = glow(VMobject(stroke_color=CORAL, stroke_width=5).set_points_smoothly(
            [rz.c(c) for c in RING + [RING[0]]]), CORAL)
        out = glow(Arrow(rz.c((2, 1)), rz.c(RING_GOAL), buff=0.28, color=EMERALD, stroke_width=5,
                         max_tip_length_to_length_ratio=0.3), EMERALD)
        m = mouse_mob(0.85).move_to(rz.c((1, 0)))
        sub = Text("Claude Shannon\u2019s 1950 mouse", font=DARK_SERIF, font_size=16, color=STRUCT_ACTIVE,
                   slant=ITALIC)
        if sub.width > SAFE_W - 0.2:
            sub.scale_to_fit_width(SAFE_W - 0.2)
        sub.move_to([0, -1.25, 0])
        self.add(rz, loop, out, m, head, sub)
