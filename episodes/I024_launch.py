"""I024 v4 launch assets: the 20-35 s vertical Short / Reel master, its cover, and a safe-zone check.

Imports the shipped episode (episodes/I024_apollo_1202_v4.py) for its drawings, numbers and pronunciations, and
changes nothing in it. Every line here is one already checked for the episode (ten percent spare, about thirteen
percent stolen, eight places for waiting jobs, Bales at twenty-six); the numbers are asserted in the episode file.
Layout follows kit/shorts.py: everything centred on the frame's middle line and inside its Shorts / Reels safe area,
safe-zone captions timed to the voice (SafeCaptions), and the dark channel card (end_card).

Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I024_launch.py Alarm1202Reel
Finish:  scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I024_launch/1920p30/Alarm1202Reel.mp4 out/I024_short.mp4
Cover:   manim -qh -s -r 1080,1920 episodes/I024_launch.py Alarm1202ReelCover   ->  out/I024_short_cover.png
Check:   manim -ql -r 540,960 --frame_rate 30 episodes/I024_launch.py Alarm1202ReelSafeCheck  (guides drawn on top)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from I024_apollo_1202_v4 import *  # noqa: E402,F401,F403  drawings, numbers, PRONOUNCE (v4)
from I024_apollo_1202_v4 import P, dsky, SPARE_1668, TEAM_FIGURE, CORE_SETS  # noqa: E402
from shorts import *  # noqa: E402,F401,F403  safe zones, SafeCaptions, end_card

assert SPARE_1668 == 0.10 and TEAM_FIGURE == 0.13 and CORE_SETS == 8   # "ten percent", "thirteen percent", eight

# Layout (units; the frame is 4.5 x 8, centred on 0). Hook 2.95 .. 2.2, hero band 2.0 .. -1.2, captions about -1.75.
HOOK_Y, HERO_Y = 2.5, 0.75


def reel_hook(size=28):
    """The Short's headline (also its first frame and the in-app thumbnail frame): 'Abort or / trust it?' with one
    gold underline under the second line (the same idea as thumbnail A)."""
    l1 = Text("Abort or", font=DARK_SERIF, font_size=size, color=FG)
    l2 = Text("trust it?", font=DARK_SERIF, font_size=size, color=FG, weight=BOLD)
    g = VGroup(l1, l2).arrange(DOWN, buff=0.12)
    ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.08)
    hook = VGroup(g, ul)
    if hook.width > SAFE_W - 0.3:
        hook.scale_to_fit_width(SAFE_W - 0.3)
    return hook.move_to([SAFE_CENTER_X, HOOK_Y, 0])


def hero_dsky(code="", alarm=False, width=2.9):
    k = dsky(code, alarm=alarm)
    return k.scale_to_fit_width(width).move_to([SAFE_CENTER_X, HERO_Y, 0])


def round_bar(width=3.0, y=HERO_Y + 0.35):
    """One two-second round, centred: SERVICER, other jobs, and the ten percent spare (proportions schematic)."""
    x0 = SAFE_CENTER_X - width / 2
    g = VGroup()
    x = x0
    for name, f, col, op in (("SERVICER", 0.58, STRUCT_ACTIVE, 0.3), ("other", 0.32, FAINT, 0.25),
                             ("spare", 0.10, EMERALD, 0.15)):
        r = Rectangle(width=width * f, height=0.42, stroke_color=col, stroke_width=1.4, fill_color=col,
                      fill_opacity=op).move_to([x + width * f / 2, y, 0])
        t = caps(name, 9, FG, spacing=0.02).move_to(r)
        if t.width > r.width - 0.08:
            t.scale_to_fit_width(max(r.width - 0.08, 0.05))
        g.add(VGroup(r, t))
        x += width * f
    return g


class Alarm1202Reel(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels. Tease, don't resolve: it stops on the decision.
    Safe-zone captions are burnt in (Reels have no caption upload); the full episode has none."""

    GUIDES = False

    def construct(self):
        self.dark_setup(vertical=True)
        if self.GUIDES:
            self.add(safe_guides().set_z_index(50))
        cap = SafeCaptions(self)
        hook = reel_hook()
        ky = hero_dsky()
        self.add(hook, ky)                 # the opening frame: headline plus hero

        cap.say("Five minutes from the Moon, Apollo 11's computer flashes a warning. Its code is 1202.")
        ky2 = hero_dsky("1202", alarm=True)
        self.play(Transform(ky, ky2), Flash(ky2[3], color=CORAL, line_length=0.2), run_time=0.6)
        self.fill(ky[6].animate.set_fill(opacity=0.25), rate_func=there_and_back)
        self.vo_wait()
        self.wait(0.4)

        bar = round_bar()
        spare = MathTex(r"\approx 10\%\ \text{spare}", font_size=26, color=EMERALD).next_to(bar, UP, buff=0.18)
        theft = Rectangle(width=3.0 * 0.13, height=0.42, stroke_color=CORAL, stroke_width=1.4, fill_color=CORAL,
                          fill_opacity=0.35).move_to([SAFE_CENTER_X - 1.5 + 3.0 * 0.065, HERO_Y - 0.35, 0])
        stolen = MathTex(r"\approx 13\%\ \text{stolen}", font_size=26, color=CORAL).next_to(bar, DOWN, buff=0.75)
        cap.say("It had about ten percent of its time to spare. A radar, left on just in case, was stealing about "
                "thirteen percent.")
        self.play(FadeOut(ky), run_time=0.4)
        self.play(LaggedStart(*[GrowFromEdge(s_, LEFT) for s_ in bar], lag_ratio=0.35), FadeIn(spare), run_time=1.3)
        self.play(FadeIn(theft), FadeIn(stolen), run_time=0.5)
        self.fill(theft.animate.shift(UP * 0.7), bar.animate.scale(0.88, about_edge=LEFT).shift(RIGHT * 3.0 * 0.13),
                  spare.animate.set_opacity(0.35))
        self.vo_wait()
        self.wait(0.4)

        chairs = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.32, height=0.32, stroke_color=STRUCT_DIM,
                                           stroke_width=1.3) for _ in range(CORE_SETS)]).arrange(RIGHT, buff=0.06) \
            .move_to([SAFE_CENTER_X, HERO_Y - 0.15, 0])
        ct = caps("eight places for waiting jobs", 9, FAINT)
        ct.scale_to_fit_width(min(ct.width, SAFE_W - 0.3)).next_to(chairs, UP, buff=0.14)
        fills = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.22, height=0.22, stroke_width=0,
                                          fill_color=STRUCT_ACTIVE if k >= 4 else FAINT, fill_opacity=0.5).move_to(c)
                         for k, c in enumerate(chairs)])
        cap.say("Unfinished jobs piled up until there was nowhere to put the next one.")
        self.play(FadeOut(VGroup(bar, spare, theft, stolen)), FadeIn(chairs), FadeIn(ct), run_time=0.5)
        self.fill(LaggedStart(*[FadeIn(f_) for f_ in fills], lag_ratio=0.2))
        self.vo_wait()
        self.wait(0.4)

        who = VGroup(dark_silhouette(0.4), caps("Houston, age 26", 10, FG)).arrange(DOWN, buff=0.1) \
            .move_to([SAFE_CENTER_X, HERO_Y + 0.25, 0])
        tg = tag("silhouette stylised, not a likeness", 9).next_to(who, DOWN, buff=0.08)
        cap.say("In Houston, a twenty-six-year-old had seconds to decide. Abort, or trust a computer that says it's "
                "overloaded?")
        self.play(FadeOut(VGroup(chairs, fills, ct)), FadeIn(who), FadeIn(tg), run_time=0.6)
        self.fill(Indicate(hook[1], color=GOLD, scale_factor=1.06))
        self.beat()

        cap.say("Find out what they decided. The full story is on the channel.")
        self.play(FadeOut(VGroup(who, tg, hook)), run_time=0.5)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class Alarm1202ReelSafeCheck(Alarm1202Reel):
    """The same Short with kit/shorts.py's safe area drawn on top, for checking stills (never shipped)."""
    GUIDES = True


class Alarm1202ReelCover(ShortScene):
    """The Short's cover / custom thumbnail (1080 x 1920): jet black, faint dot grid, a 2-4 word hook with one gold
    underline, one hero picture (the display-keyboard with the glowing 1202), centred inside the safe area; the lower
    third is left clear for the apps' own text."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("ABORT OR", font=DARK_SERIF, font_size=46, color=FG, weight=BOLD)
        l2 = Text("TRUST IT?", font=DARK_SERIF, font_size=46, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([SAFE_CENTER_X, 2.2, 0])
        ky = dsky("1202", alarm=True).scale_to_fit_width(SAFE_W - 0.1).move_to([SAFE_CENTER_X, 0.25, 0])
        ky[0].set_fill("#15171D", opacity=1)
        for lamp in ky[1]:
            if lamp[0].get_fill_color().to_hex().upper() != CORAL.upper():
                lamp.set_opacity(0.45)
        ky[5].set_opacity(0.5)
        d = ky[3]
        halo = VGroup(*[RoundedRectangle(corner_radius=0.08, width=min(d.width + 0.12 + 0.06 * k, ky[2].width - 0.03),
                                         height=d.height + 0.16 + 0.1 * k, stroke_width=0, fill_color=CORAL,
                                         fill_opacity=0.16 - 0.035 * k).move_to(d) for k in range(4)])
        sub = Text("Apollo 11, five minutes from the Moon", font=DARK_SERIF, font_size=15, color=STRUCT_ACTIVE,
                   slant=ITALIC)
        if sub.width > SAFE_W - 0.2:
            sub.scale_to_fit_width(SAFE_W - 0.2)
        sub.next_to(ky, DOWN, buff=0.25)
        self.add(ky, halo, d.copy(), head, sub)
