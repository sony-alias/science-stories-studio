"""I010 v3 launch assets: the 16:9 thumbnail pair and the 20-35 s vertical Short / Reel (9:16 safe-zone master).

Imports the v3 episode (episodes/I010_propeller_twist_v3.py) for its blade, slice model and pronunciations, and
changes nothing in it. Every angle shown is computed and asserted there (56 degrees near the hub, 16 at the tip, for
about 30 mph and 340 turns a minute). The Reel uses only lines already checked for the episode.

Thumbs:  manim -qh -s -r 1920,1080 episodes/I010_launch.py PropellerThumbV3      (and PropellerThumbV3B)
Cover:   manim -qh -s -r 1080,1920 episodes/I010_launch.py PropellerReelCover
Reel:    manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I010_launch.py PropellerReel
Finish:  scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I010_launch/1920p30/PropellerReel.mp4 out/I010_v3_short.mp4
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from I010_propeller_twist_v3 import *  # noqa: E402,F401,F403  blade, slices, physics, PRONOUNCE (v3)
from I010_propeller_twist_v3 import (  # noqa: E402  explicit, for readers
    P, R_TIP, STATIONS, FLAT_BLADE, phi_deg, design_angle, thrust_of, twisted_blade, station_x, section_panel)
from shorts import *  # noqa: E402,F401,F403  safe zones, SafeCaptions, end_card


# ---------------------------------------------------------------- thumbnails (16:9, 1920 x 1080)
def _thumb(hook_lines, accent_idx):
    """Template A, Split Comparison (stacked): above, the flat blade with its thrust along the span (coral arrows
    pointing back near the hub, where the air strikes the back); below, the twisted blade with every arrow pointing
    forward (emerald). Thrust per slice from the episode's own model (thrust_of); arrow sizes schematic. Hook across
    the top with one gold underline; the bottom band and the right end stay dark (>= 35 % negative space)."""
    g = VGroup()
    rs = np.linspace(0.22, R_TIP * 0.97, 9)

    def row(y, angle_fn, name, col):
        blade = twisted_blade(x0=-4.2, x1=5.6, y0=y, chord=1.25, angle_fn=angle_fn, hatch=True,
                              depth=(0.45, -0.75))
        arrows = VGroup()
        for r in rs:
            x = station_x(r, -4.2, 5.6)
            t = float(np.clip(thrust_of(r, angle_fn(r)) * 1.2, -0.9, 0.95))
            if abs(t) < 0.06:
                t = 0.06 * np.sign(t if t != 0 else 1)
            c = EMERALD if t > 0 else CORAL
            base = P(x, y + (0.6 if t > 0 else -0.6))
            arrows.add(glow(Arrow(base, base + UP * t, buff=0, color=c, stroke_width=5, tip_length=0.18,
                                  max_tip_length_to_length_ratio=0.45), c))
        lab = Text(name, font=DARK_SERIF, font_size=40, color=col, weight=BOLD).move_to(P(-5.6, y))
        return VGroup(blade, arrows, lab)
    top = row(0.85, lambda r: FLAT_BLADE, "flat", CORAL)
    bot = row(-2.05, design_angle, "twisted", EMERALD)
    for part in (top, bot):
        part[0][-1].set_opacity(0)            # no hub circle: the label sits there
    div = Line(P(-6.4, -0.55), P(6.4, -0.55), color=STRUCT_DIM, stroke_width=1.2)
    g.add(top, bot, div)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=92, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(RIGHT, buff=0.45)
    words.scale_to_fit_width(min(words.width, 12.4)).move_to(P(0, 3.2))
    acc = words[accent_idx]
    ul = Line(acc.get_corner(DL), acc.get_corner(DR), color=GOLD, stroke_width=6).shift(DOWN * 0.14)
    g.add(words, ul)
    return g


class PropellerThumbV3(Scene):
    """A (recommended): template A, hook 'Flat Blades Push Back' (A/B variable: the hook). Pairs with the
    recommended title 'Why Is Every Propeller Twisted? Two Bicycle Makers Worked It Out by Hand'."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Flat Blades", "Push Back"], 1))


class PropellerThumbV3B(Scene):
    """B: template A, hook 'One Blade, Two Winds' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["One Blade,", "Two Winds"], 1))


# ---------------------------------------------------------------- the Short / Reel (9:16, 1080 x 1920)
def reel_hook(size=40):
    """The Reel's 3-word hook with one gold underline, centred at the top of the safe area."""
    words = VGroup(Text("FLAT BLADES", font=DARK_SERIF, font_size=size, color=FG, weight=BOLD),
                   Text("PUSH BACK", font=DARK_SERIF, font_size=size, color=FG, weight=BOLD)).arrange(DOWN, buff=0.12)
    if words.width > SAFE_W - 0.2:
        words.scale_to_fit_width(SAFE_W - 0.2)
    ul = Line(words[1].get_corner(DL), words[1].get_corner(DR), color=GOLD, stroke_width=4).shift(DOWN * 0.1)
    return VGroup(words, ul).move_to([0, 2.45, 0])


class PropellerReel(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels: the blade twisting from flat, then the two
    slices with their computed angles, ending on the open question. Centred, every word and picture inside
    kit/shorts.py's safe area; the opening frame (hook + blade) doubles as the in-app thumbnail frame. Captions
    through SafeCaptions (Reels have no caption upload)."""
    LONG_GAP = 2.7           # paced rate inside 135-145 WPM (2.3 gave 146); about 40 s in all

    def say(self, text, gap=None):
        super().say(text, gap=self.LONG_GAP if gap is None else gap)

    def construct(self):
        self.dark_setup(vertical=True)
        cap = SafeCaptions(self)
        hook = reel_hook()
        x0, x1 = SAFE_LEFT + 0.8, SAFE_RIGHT - 0.35        # hub circle and tip chord stay inside the safe area
        flat = twisted_blade(x0=x0, x1=x1, y0=1.2, chord=0.85, angle_fn=lambda r: 2.0)
        blade = twisted_blade(x0=x0, x1=x1, y0=1.2, chord=0.85)
        self.add(hook, flat)
        cap.say("Look along a propeller blade, and you'll see it twist, steep near the hub and almost flat at the "
                "tip. In 1903, the Wright brothers had to work out that shape on paper.",
                on={"steep near the hub": [Transform(flat, blade)]})
        self.vo_wait()

        hub = section_panel(STATIONS[0], design_angle(STATIONS[0]), P(0, 0), show_motion=False).scale(0.54) \
            .move_to([SAFE_LEFT + 0.82, -0.25, 0])
        tip = section_panel(R_TIP, design_angle(R_TIP), P(0, 0), show_motion=False).scale(0.54) \
            .move_to([SAFE_RIGHT - 0.84, -0.25, 0])
        ah = MathTex(rf"\text{{hub}}\ {phi_deg(STATIONS[0]):.0f}^\circ", font_size=30, color=FG) \
            .next_to(hub, UP, buff=0.1)
        at = MathTex(rf"\text{{tip}}\ {phi_deg(R_TIP):.0f}^\circ", font_size=30, color=GOLD) \
            .next_to(tip, UP, buff=0.1)
        leads = VGroup(DashedLine(P(x0 + 0.2, 0.85), ah.get_top() + UP * 0.05, color=STRUCT_DIM, stroke_width=1,
                                  dash_length=0.06),
                       DashedLine(P(x1 - 0.2, 1.05), at.get_top() + UP * 0.05, color=STRUCT_DIM, stroke_width=1,
                                  dash_length=0.06))
        cap.say("So near the hub, the air arrives steeply, about fifty-six degrees off the plane the blade turns in. "
                "At the tip, it arrives almost side-on, at about sixteen degrees.",
                on={"So near the hub": [FadeIn(hub), FadeIn(ah), Create(leads[0])],
                    "At the tip": [FadeIn(tip), FadeIn(at), Create(leads[1])]})
        self.vo_wait()
        self.wait(0.3)

        cap.say("So how does one blade, carved by hand from glued-up spruce, handle both of those angles?",
                on={"handle both": [Indicate(VGroup(ah, at), color=GOLD, scale_factor=1.08)]})
        self.vo_wait()
        self.wait(0.4)

        cap.say("The Wrights found the answer with careful arithmetic. The full story is on the channel.",
                on={"The full story": [FadeOut(VGroup(flat, hub, tip, ah, at, leads))]})
        self.play(FadeOut(hook), run_time=0.4)
        cap.clear()
        end_card(self)
        self.wait(1.0)


class PropellerReelCover(ShortScene):
    """The Short's cover / custom thumbnail (1080 x 1920) for YouTube Shorts and the Instagram Reel cover: jet black,
    faint dot grid, the 3-word hook with one gold underline, one hero picture (the flat blade above the twisted one,
    with the episode's computed thrust arrows: coral pointing back near the flat blade's hub, emerald forward all
    along the twisted one), centred inside the safe area, the lower third left clear for the apps' own text."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        head = reel_hook(46).move_to([0, 2.3, 0])
        rs = np.linspace(0.22, R_TIP * 0.97, 6)
        x0, x1 = SAFE_LEFT + 0.55, SAFE_RIGHT - 0.35
        hero = VGroup()
        for y, fn, name, col in ((0.95, lambda r: FLAT_BLADE, "flat", CORAL), (-0.45, design_angle, "twisted",
                                                                                 EMERALD)):
            b = twisted_blade(x0=x0, x1=x1, y0=y, chord=0.7, angle_fn=fn, depth=(0.45, -0.75))
            b[-1].set_opacity(0)
            arrows = VGroup()
            for r in rs:
                x = station_x(r, x0, x1)
                t = float(np.clip(thrust_of(r, fn(r)) * 0.55, -0.42, 0.45))
                if abs(t) < 0.05:
                    t = 0.05 * np.sign(t if t != 0 else 1)
                c = EMERALD if t > 0 else CORAL
                base = P(x, y + (0.32 if t > 0 else -0.32))
                arrows.add(glow(Arrow(base, base + UP * t, buff=0, color=c, stroke_width=3.5, tip_length=0.1,
                                      max_tip_length_to_length_ratio=0.45), c))
            lab = Text(name, font=DARK_SERIF, font_size=20, color=col, weight=BOLD)
            lab.move_to([SAFE_LEFT + 0.08 + lab.width / 2, y + 0.68, 0])
            hero.add(b, arrows, lab)
        sub = Text("why every propeller is twisted", font=DARK_SERIF, font_size=16, color=STRUCT_ACTIVE,
                   slant=ITALIC)
        if sub.width > SAFE_W - 0.2:
            sub.scale_to_fit_width(SAFE_W - 0.2)
        sub.move_to([0, -1.35, 0])
        self.add(hero, head, sub)


# ---------------------------------------------------------------- safe-zone check (stills only, never rendered in)
class PropellerReelSafeCheck(PropellerReel):
    """Same as PropellerReel with kit/shorts.py's safe_guides() drawn on top, for checking stills."""

    def construct(self):
        self.add(safe_guides())
        super().construct()
