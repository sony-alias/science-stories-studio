"""I043 Nature Cannot Be Fooled (Feynman's Ice Water Test), a Science Stories episode. Version 2, after review.

After J. Gleick, Genius: The Life and Science of Richard Feynman (1992). Script and sources: episodes/I043_script.md

Render:  manim -qh --frame_rate 30 episodes/I043_ice_water_oring.py NatureCannotBeFooled
Then:    scripts/finish_video.sh media/videos/I043_ice_water_oring/1080p30/NatureCannotBeFooled.mp4 out/I043_ice_water_oring.mp4
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I043_ice_water_oring.py IceWaterShort
Thumb:   manim -qh -s episodes/I043_ice_water_oring.py IceWaterThumb
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # review: slower, clearer narration for this episode

ICE = "#9fb8c8"
STEEL = "#8a8f94"
STEEL_L = "#b4b8bb"
PROP = "#a98a63"               # propellant
PUTTY = "#d9c27a"
FLAME = "#d9822b"
TANK = "#b8693a"               # external tank foam
WHITE = "#f6f1e6"


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def sub(text):
    return strip_pauses(text)


# ---------- the numbers, computed and checked at render time ----------
def f_to_c(f):
    return (f - 32) * 5 / 9


assert round(f_to_c(53)) == 12 and round(f_to_c(36)) == 2 and round(f_to_c(28)) == -2
assert round(f_to_c(75)) == 24 and round(f_to_c(50)) == 10
SRB_D_M, SRB_L_M = 3.71, 45.46              # Wikipedia, Space Shuttle Solid Rocket Booster
assert round(SRB_D_M, 1) == 3.7 and round(SRB_L_M) == 45
CIRC_M = np.pi * SRB_D_M
assert 11.5 < CIRC_M < 12.0                  # "a circle almost twelve metres long"
CHAMBER_PSI, AIR_PSI = 906.8, 14.7           # nominal chamber pressure (Wikipedia)
assert 55 < CHAMBER_PSI / AIR_PSI < 65       # "around sixty times the pressure of the air"
ORING_IN = 0.280                             # O-ring cross-section, inches (Commission ch. 4)
assert round(ORING_IN * 25.4) == 7           # "about seven millimetres thick"
GAP_PRIMARY_IN = 0.029                       # gap increase at the primary O-ring (Commission ch. 4)
assert 0.70 < GAP_PRIMARY_IN * 25.4 < 0.78   # "about three quarters of a millimetre"
DAYS_300Y = 300 * 365
assert 100_000 < DAYS_300Y < 110_000


# ---------- drawings ----------
def cup(scale=1.0):
    body = Polygon(P(-0.55, 0.7), P(0.55, 0.7), P(0.42, -0.7), P(-0.42, -0.7), fill_color=ICE, fill_opacity=0.25,
                   stroke_color=INK, stroke_width=2.5)
    water = Polygon(P(-0.51, 0.4), P(0.51, 0.4), P(0.42, -0.68), P(-0.42, -0.68), fill_color=ICE, fill_opacity=0.55,
                    stroke_width=0)
    cubes = VGroup(*[Square(0.26, fill_color=PAPER, fill_opacity=0.85, stroke_color=BLUE_INK, stroke_width=1.2)
                     .rotate(a).move_to(P(x, y)) for x, y, a in [(-0.18, 0.32, 0.3), (0.16, 0.38, -0.2),
                                                                  (0.0, 0.1, 0.6)]])
    return VGroup(water, cubes, body).scale(scale)


def ogive_poly(x0, x1, y_base, y_tip, y_bottom, n=24, **kw):
    """A tube from y_bottom to y_base with a smooth pointed nose up to y_tip."""
    half = (x1 - x0) / 2
    xc = (x0 + x1) / 2
    pts = [P(x0, y_bottom), P(x0, y_base)]
    for s in np.linspace(-1, 1, n):
        pts.append(P(xc + half * s, y_base + (y_tip - y_base) * (1 - s * s) ** 0.6))
    pts += [P(x1, y_base), P(x1, y_bottom)]
    return Polygon(*pts, **kw)


def shuttle_stack():
    """Side view at launch: booster (left), external tank (middle), orbiter (right). Unit height about 5."""
    tank = ogive_poly(-0.42, 0.42, 1.5, 2.35, -2.0, fill_color=TANK, fill_opacity=1, stroke_color=INK,
                      stroke_width=2)
    srb = ogive_poly(-0.86, -0.5, 1.2, 1.75, -2.2, fill_color=WHITE, fill_opacity=1, stroke_color=INK,
                     stroke_width=2)
    nozzle = Polygon(P(-0.8, -2.2), P(-0.56, -2.2), P(-0.5, -2.55), P(-0.86, -2.55), fill_color=STEEL,
                     fill_opacity=1, stroke_color=INK, stroke_width=1.5)
    joints = VGroup(*[Line(P(-0.86, y), P(-0.5, y), color=INK, stroke_width=1.5) for y in (-1.35, -0.5, 0.35)])
    orb_pts = [P(0.44, -1.75), P(0.44, 0.9), P(0.5, 1.25), P(0.62, 1.5), P(0.78, 1.6), P(0.95, 1.5), P(1.1, 1.2),
               P(1.16, 0.9), P(1.16, -0.95), P(1.8, -1.45), P(1.8, -1.75)]
    orbiter = Polygon(*orb_pts, fill_color=WHITE, fill_opacity=1, stroke_color=INK, stroke_width=2)
    belly = Polygon(P(0.44, -1.75), P(0.44, 0.9), P(0.5, 1.25), P(0.56, 1.25), P(0.54, 0.9), P(0.54, -1.75),
                    fill_color=INK, fill_opacity=0.85, stroke_width=0)
    windows = VGroup(*[Polygon(P(0.9 + 0.07 * i, 1.32 - 0.05 * i), P(0.96 + 0.07 * i, 1.27 - 0.05 * i),
                               P(0.96 + 0.07 * i, 1.19 - 0.05 * i), P(0.9 + 0.07 * i, 1.24 - 0.05 * i),
                               fill_color=INK, fill_opacity=1, stroke_width=0) for i in range(3)])
    bay = DashedLine(P(1.16, 0.75), P(1.16, -0.8), color=INK, stroke_width=1.2, dash_length=0.06)
    engines = VGroup(*[Polygon(P(x - 0.06, -1.75), P(x + 0.06, -1.75), P(x + 0.1, -1.98), P(x - 0.1, -1.98),
                               fill_color=STEEL, fill_opacity=1, stroke_color=INK, stroke_width=1)
                       for x in (0.62, 0.86, 1.1)])
    g = VGroup(srb, nozzle, joints, tank, orbiter, belly, windows, bay, engines)
    g.parts = dict(srb=VGroup(srb, nozzle, joints), tank=tank, orbiter=VGroup(orbiter, belly, windows, bay, engines),
                   joints=joints)
    return g


class JointSection:
    """Cross-section of a field joint, upright as on the pad: inside of the motor on the left, outside on the right.
    Built in 'joint units' and mapped by M(x, y) = origin + S * (x, y). The gap is drawn far wider than in reality."""

    D_OPEN = 0.22      # how far the inner leg pulls away from the tang when the joint rotates (drawing units)

    def __init__(self, origin=P(-1.6, 0.25), S=1.15):
        self.O, self.S = origin, S
        R = self.rect
        self.prop_lo = R(-2.2, -2.1, -1.0, 0.9, PROP, 1.0)
        self.prop_hi = R(-2.2, 1.05, -1.0, 2.5, PROP, 1.0)
        self.core = R(-2.75, -2.1, -2.2, 2.5, PAPER_DARK, 1.0)
        self.base = R(-1.0, -2.1, 0.6, -1.6, STEEL, 1.0)
        self.inner_leg = R(-1.0, -1.6, -0.55, 0.9, STEEL, 1.0)
        self.outer_leg = R(0.15, -1.6, 0.6, 0.9, STEEL, 1.0)
        self.upper = R(-1.0, 1.05, 0.6, 2.5, STEEL_L, 1.0)
        self.tang = R(-0.45, -1.45, 0.05, 1.05, STEEL_L, 1.0)
        self.tang_join = R(-0.44, 1.0, 0.04, 1.1, STEEL_L, 1.0).set_stroke(width=0)
        self.putty = R(-1.0, 0.9, -0.45, 1.05, PUTTY, 1.0)
        self.grooves = VGroup(R(-0.74, 0.25, -0.55, 0.55, PAPER, 1.0), R(-0.74, -0.55, -0.55, -0.25, PAPER, 1.0))
        for g in self.grooves:
            g.set_stroke(INK, 1.2)
        self.pin = R(-1.0, -1.15, 0.6, -0.97, "#5d6266", 1.0)
        self.ring_c = [P(-0.57, 0.4), P(-0.57, -0.4)]
        self.ring_w0, self.ring_h0 = 0.24, 0.28
        self.open = ValueTracker(0.0)       # 0..1, how far the joint has opened
        self.follow = [ValueTracker(0.0), ValueTracker(0.0)]   # 0..1, how far each ring has expanded into the gap
        self.squash = [ValueTracker(0.0), ValueTracker(0.0)]   # 0..1, pushed down into the gap corner by pressure
        self.ring_color = [INK, INK]
        self.inner_group = VGroup(self.prop_lo, self.inner_leg, self.grooves)
        self.rings = VGroup(*[self._ring(i) for i in (0, 1)])
        self.all = VGroup(self.core, self.prop_lo, self.prop_hi, self.base, self.inner_leg, self.outer_leg, self.upper,
                          self.tang, self.tang_join, self.putty, self.grooves, self.pin, self.rings)

    def M(self, x, y):
        return self.O + self.S * P(x, y)

    def rect(self, x0, y0, x1, y1, color, op):
        return Polygon(self.M(x0, y0), self.M(x1, y0), self.M(x1, y1), self.M(x0, y1), fill_color=color,
                       fill_opacity=op, stroke_color=INK, stroke_width=1.6)

    def _ring(self, i):
        def make():
            d = self.D_OPEN * self.open.get_value()
            r = self.D_OPEN * min(self.follow[i].get_value(), 1.0)
            left = self.ring_c[i][0] - self.ring_w0 / 2 - d
            w = self.ring_w0 + r
            sq = self.squash[i].get_value()
            h = self.ring_h0 * (1 - 0.28 * sq)
            cy = self.ring_c[i][1] - 0.06 * sq
            w = w + 0.05 * sq
            return Ellipse(width=self.S * w, height=self.S * h, fill_color=self.ring_color[i], fill_opacity=1,
                           stroke_width=0).move_to(self.M(left + w / 2, cy))
        return always_redraw(make)

    def attach_inner(self):
        for m in self.inner_group:
            c0 = m.get_center().copy()
            m.add_updater(lambda mob, c0=c0: mob.move_to(c0 + LEFT * self.S * self.D_OPEN * self.open.get_value()))

    def detach(self):
        for m in self.inner_group:
            m.clear_updaters()


def rubber_box(center, w=3.2, h=2.2, n=9, seed=3):
    """A block of rubber drawn as tangled chain molecules. Returns (box, chains, squash tracker, jiggle tracker)."""
    rng = np.random.default_rng(seed)
    base = []
    for _ in range(n):
        p = np.array([rng.uniform(0.1, 0.9), rng.uniform(0.1, 0.9)])
        pts = [p.copy()]
        for _ in range(14):
            p = np.clip(p + rng.normal(0, 0.12, 2), 0.04, 0.96)
            pts.append(p.copy())
        base.append(np.array(pts))
    sq = ValueTracker(0.0)
    jig = ValueTracker(0.0)
    box = always_redraw(lambda: Rectangle(width=w, height=h * (1 - 0.5 * sq.get_value()), fill_color=PAPER_DARK,
                                          fill_opacity=0.7, stroke_color=INK, stroke_width=2)
                        .move_to(center + DOWN * h * 0.25 * sq.get_value()))
    cols = [INK, SEPIA, RED_INK, BLUE_INK]

    def chains():
        hh = h * (1 - 0.5 * sq.get_value())
        y0 = center[1] - h / 2
        x0 = center[0] - w / 2
        a = jig.get_value()
        out = VGroup()
        for k, b in enumerate(base):
            noise = rng.normal(0, 1, b.shape) * a * 0.025
            pts = [P(x0 + w * np.clip(u + nx, 0.02, 0.98), y0 + hh * np.clip(v + ny, 0.02, 0.98))
                   for (u, v), (nx, ny) in zip(b, noise)]
            out.add(VMobject(stroke_color=cols[k % 4], stroke_width=2.2).set_points_smoothly(pts))
        return out
    ch = always_redraw(chains)
    return box, ch, sq, jig


class NatureCannotBeFooled(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)

        caption = [None]

        def say(text):
            self.vo(text)
            t = sub(text)
            lines = wrap_two(t) if NARRATE else [t]
            new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
            if new.width > 12.6:
                new.scale_to_fit_width(12.6)
            new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
            if caption[0] is None:
                anim = FadeIn(new, shift=UP * 0.1)
            else:
                anim = AnimationGroup(FadeOut(caption[0], shift=UP * 0.1, run_time=0.3), FadeIn(new, shift=UP * 0.1),
                                      lag_ratio=0.55)
            caption[0] = new
            return anim

        def clear():
            self.vo_wait()
            if caption[0] is None:
                return Wait(0.01)
            old, caption[0] = caption[0], None
            return FadeOut(old)

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        def hold(extra=0.5):
            self.vo_wait()
            self.wait(extra)

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Nature Cannot Be Fooled", 56).next_to(orn1, DOWN, buff=0.35)
        subt = serif("Feynman, a cup of ice water, and the Challenger seal", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(subt, DOWN, buff=0.35)
        credit = note("story after J. Gleick, Genius: The Life and Science of Richard Feynman (1992)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. [pause] Nature cannot be fooled.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subt, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        hold(0.6)
        self.play(FadeOut(VGroup(series, orn1, title, subt, orn2, credit)), run_time=0.8)

        # ================= the hearing =================
        place = spaced("Washington · 11 February 1986", 18, SEPIA).move_to(P(0, 3.05))
        table = Line(P(-4.5, -1.0), P(4.5, -1.0), color=INK, stroke_width=4)
        table2 = Line(P(-4.3, -1.12), P(4.3, -1.12), color=INK, stroke_width=1.2)
        glass = cup(1.0).move_to(P(1.6, -0.28))
        glass_l = note("a cup of ice water", 15, INK).next_to(glass, RIGHT, buff=0.25)
        fey = cameo("plain", 0.7).move_to(P(-2.6, 0.75))
        fey_l = VGroup(serif("Richard Feynman", 20, INK), note("physicist, 1918–1988", 14)
                       ).arrange(DOWN, buff=0.04).next_to(fey, LEFT, buff=0.3)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(fey_l, DOWN, buff=0.1)
        line("Washington, the eleventh of February, 1986. [pause] At a public hearing, a physicist sits with a cup "
             "of ice water in front of him.", FadeIn(place), Create(table), Create(table2), run_time=1.0)
        self.play(FadeIn(glass, shift=DOWN * 0.15), FadeIn(glass_l), run_time=1.0)
        self.play(FadeIn(fey), FadeIn(fey_l), FadeIn(sil_n), run_time=1.0)
        hold(0.3)
        comm = ink_card(VGroup(serif("Presidential Commission", 20, INK),
                               note("on the Space Shuttle Challenger Accident", 15)).arrange(DOWN, buff=0.06),
                        pad=0.18).move_to(P(3.6, 2.0))
        line("His name is Richard Feynman. [pause] He is one of the people asked by the President to find out why "
             "the space shuttle Challenger was lost.", FadeIn(comm, shift=DOWN * 0.1), run_time=1.0)
        hold(0.3)
        self.play(clear(), FadeOut(VGroup(place, table, table2, glass, glass_l, fey, fey_l, sil_n, comm)),
                  run_time=0.7)

        # ================= the loss, told quietly =================
        st0 = shuttle_stack().scale(0.95).move_to(P(-3.2, 0.2))
        memo = VGroup(spaced("28 January 1986", 18, SEPIA),
                      serif("Challenger, flight 51-L", 26, INK),
                      serif("lost 73 seconds after launch", 24, INK),
                      serif("seven crew", 24, RED_INK)).arrange(DOWN, buff=0.18).move_to(P(2.4, 0.4))
        line("Two weeks earlier, on the twenty-eighth of January, Challenger broke apart seventy-three seconds "
             "after launch. [pause] All seven of its crew were killed.", FadeIn(st0), FadeIn(memo[:3], lag_ratio=0.3),
             run_time=1.4)
        self.wait(max(0.3, rest() - 2.2))
        self.play(FadeIn(memo[3]), run_time=0.8)
        hold(1.0)
        q = serif("What did a cup of ice water have to do with it?", 28, INK, italic=True).move_to(P(2.4, -1.6))
        line("To see what Feynman showed with that cup of water, we first need to understand the machine, "
             "and one small part of it.", FadeOut(memo), FadeIn(q), run_time=0.8)
        hold(0.3)
        self.play(clear(), FadeOut(q), st0.animate.move_to(P(-1.2, 0.2)).scale(1.12), run_time=0.9)

        # ================= the stack, labelled =================
        st = st0
        parts = st.parts

        def lab(text, subtext, pos):
            return VGroup(serif(text, 22, INK), note(subtext, 14)).arrange(DOWN, buff=0.04,
                                                                          aligned_edge=LEFT).move_to(pos,
                                                                                                    aligned_edge=LEFT)
        l_orb = lab("orbiter", "the winged craft that carries the crew", P(1.6, 1.6))
        l_tank = lab("external tank", "liquid fuel for the orbiter's engines", P(1.6, 0.1))
        l_srb = lab("solid rocket booster", "one on each side (the other is hidden behind)", P(-6.3, -2.2))
        ln_orb = Line(l_orb.get_left() + LEFT * 0.05, parts["orbiter"][0].get_center() + RIGHT * 0.2 + UP * 0.6,
                      color=INK, stroke_width=1.2)
        ln_tank = Line(l_tank.get_left() + LEFT * 0.05, parts["tank"].get_center() + RIGHT * 0.1, color=INK,
                       stroke_width=1.2)
        ln_srb = Line(l_srb.get_top() + UP * 0.05 + RIGHT * 0.8, parts["srb"][0].get_center() + DOWN * 1.2,
                      color=INK, stroke_width=1.2)
        line("At launch, the shuttle is three things strapped together.", run_time=0.6)
        hold(0.2)
        line("The orbiter, the winged craft that carries the crew.", Indicate(parts["orbiter"], scale_factor=1.03,
                                                                              color=SEPIA),
             FadeIn(l_orb), Create(ln_orb), run_time=1.2)
        hold(0.2)
        line("The external tank, full of liquid fuel for the orbiter's own engines.",
             Indicate(parts["tank"], scale_factor=1.03, color=SEPIA), FadeIn(l_tank), Create(ln_tank), run_time=1.2)
        hold(0.2)
        line("And two solid rocket boosters, one on each side. [pause] For the first two minutes, they do most of "
             "the pushing.", Indicate(parts["srb"], scale_factor=1.03, color=RED_INK), FadeIn(l_srb), Create(ln_srb),
             run_time=1.2)
        up = Arrow(P(-4.2, -1.0), P(-4.2, 1.6), color=RED_INK, stroke_width=8, buff=0)
        up_l = note("most of the thrust", 15, RED_INK).next_to(up, LEFT, buff=0.1)
        self.play(GrowArrow(up), FadeIn(up_l), run_time=0.8)
        hold(0.5)
        self.play(clear(), FadeOut(VGroup(l_orb, l_tank, l_srb, ln_orb, ln_tank, ln_srb, up, up_l, st)),
                  run_time=0.7)

        # ================= what a solid rocket is =================
        # a booster cut open lengthways, lying on its side so it is big enough to read: nose left, nozzle right
        BX0, BX1, BY = -5.6, 2.2, 0.6
        wall_t, rad, core_r = 0.08, 1.05, 0.32
        wall_top = Rectangle(width=BX1 - BX0, height=wall_t, fill_color=STEEL, fill_opacity=1, stroke_color=INK,
                             stroke_width=1.2).move_to(P((BX0 + BX1) / 2, BY + rad))
        wall_bot = wall_top.copy().move_to(P((BX0 + BX1) / 2, BY - rad))
        nose = ArcBetweenPoints(P(BX0, BY + rad), P(BX0, BY - rad), angle=PI / 1.6, color=INK, stroke_width=3)
        prop_t = Rectangle(width=BX1 - BX0 - 0.3, height=rad - core_r - wall_t / 2, fill_color=PROP, fill_opacity=1,
                           stroke_width=0).move_to(P((BX0 + BX1) / 2 + 0.1, BY + (rad + core_r) / 2 - 0.02))
        prop_b = prop_t.copy().move_to(P((BX0 + BX1) / 2 + 0.1, BY - (rad + core_r) / 2 + 0.02))
        core = Rectangle(width=BX1 - BX0 - 0.3, height=2 * core_r, fill_color=PAPER_DARK, fill_opacity=1,
                         stroke_width=0).move_to(P((BX0 + BX1) / 2 + 0.1, BY))
        nozzle = Polygon(P(BX1, BY + 0.3), P(BX1 + 0.9, BY + 0.75), P(BX1 + 0.9, BY - 0.75), P(BX1, BY - 0.3),
                         fill_color=STEEL, fill_opacity=0.9, stroke_color=INK, stroke_width=2)
        rocket = VGroup(core, prop_t, prop_b, wall_top, wall_bot, nose, nozzle)
        lab_w = note("steel case", 15, INK).next_to(wall_top, UP, buff=0.12).shift(LEFT * 2.6)
        lab_p = note("solid propellant", 15, INK).move_to(P(-1.2, BY + 0.66))
        lab_c = note("hollow channel", 15, INK).move_to(P(-1.2, BY))
        lab_n = note("nozzle", 15, INK).next_to(nozzle, UP, buff=0.1)
        dims = VGroup(note("3.7 m wide", 15, SEPIA).rotate(PI / 2).next_to(nose, LEFT, buff=0.2),
                      note("45 m long (drawn much shorter)", 15, SEPIA).next_to(wall_bot, DOWN, buff=0.15))
        orient = note("drawn lying on its side: nose left, nozzle right", 13).move_to(P(0, 3.15))
        line("Each booster is a steel tube, three point seven metres wide and forty-five metres tall.",
             FadeIn(orient), FadeIn(VGroup(wall_top, wall_bot, nose, nozzle)), FadeIn(lab_w), FadeIn(lab_n),
             FadeIn(dims), run_time=1.2)
        hold(0.2)
        line("Inside, it is packed with solid propellant, with a hollow channel down the middle.",
             FadeIn(VGroup(prop_t, prop_b, core)), FadeIn(lab_p), FadeIn(lab_c), run_time=1.2)
        hold(0.3)
        burn = VGroup(Rectangle(width=core.width, height=0.07, fill_color=FLAME, fill_opacity=1, stroke_width=0)
                      .move_to(core.get_top()),
                      Rectangle(width=core.width, height=0.07, fill_color=FLAME, fill_opacity=1, stroke_width=0)
                      .move_to(core.get_bottom()))
        line("Light it, and the whole inner surface burns at once. [pause] The hot gas has only one way out: the "
             "nozzle at the end.", FadeIn(burn), core.animate.set_fill(FLAME, opacity=0.35), FadeOut(lab_c),
             run_time=1.2)
        flow = VGroup(*[Arrow(P(x, BY + dy), P(x + 0.8, BY + dy), color=RED_INK, stroke_width=4, buff=0,
                              max_tip_length_to_length_ratio=0.3) for x in (-4.4, -2.6, -0.8, 1.0)
                        for dy in (-0.12, 0.12)])
        self.play(LaggedStart(*[GrowArrow(a) for a in flow], lag_ratio=0.08), run_time=1.6)
        hold(0.2)
        plume = VGroup(*[Line(P(BX1 + 0.9, BY + s * 0.5), P(BX1 + 2.6, BY + s * 1.2), color=FLAME, stroke_width=3,
                              stroke_opacity=0.8) for s in np.linspace(-1, 1, 7)])
        thrust = Arrow(P(-4.0, -1.55), P(-5.9, -1.55), color=INK, stroke_width=7, buff=0)
        thrust_l = note("the rocket is pushed this way", 15, INK).next_to(thrust, RIGHT, buff=0.15)
        line("Gas rushing out of the back pushes the rocket forward.", FadeIn(plume, lag_ratio=0.1),
             GrowArrow(thrust), FadeIn(thrust_l), run_time=1.2)
        hold(0.4)
        press = VGroup(*[Arrow(P(x, BY + core_r + 0.05), P(x, BY + rad - 0.08), color=RED_INK, stroke_width=3,
                               buff=0, max_tip_length_to_length_ratio=0.25) for x in np.linspace(-4.8, 1.6, 9)]
                       + [Arrow(P(x, BY - core_r - 0.05), P(x, BY - rad + 0.08), color=RED_INK, stroke_width=3,
                                buff=0, max_tip_length_to_length_ratio=0.25) for x in np.linspace(-4.8, 1.6, 9)])
        pcard = ink_card(VGroup(serif("about 900 psi", 24, RED_INK),
                                note("pounds of force on every square inch", 14),
                                note("≈ 60 × the pressure of the air around us", 14)).arrange(DOWN, buff=0.06),
                         pad=0.16).move_to(P(4.6, -1.6))
        line("So the steel tube is really a pressure vessel. [pause] The gas inside pushes on every square inch of "
             "the wall with about nine hundred pounds of force.", FadeOut(lab_p), FadeOut(flow),
             LaggedStart(*[GrowArrow(a) for a in press], lag_ratio=0.03), run_time=1.6)
        self.play(FadeIn(pcard, shift=UP * 0.1), run_time=0.6)
        hold(0.2)
        line("That's around sixty times the pressure of the air around us. [pause] Any gap in that wall would let "
             "out a jet of burning gas.", Indicate(pcard[2][2]), run_time=1.0)
        hold(0.5)
        self.play(clear(), FadeOut(VGroup(rocket, burn, plume, thrust, thrust_l, press, pcard, lab_w, lab_n, dims,
                                          orient)), run_time=0.7)

        # ================= segments and joints =================
        segs = VGroup(*[Rectangle(width=0.9, height=1.15, fill_color=WHITE, fill_opacity=1, stroke_color=INK,
                                  stroke_width=2) for _ in range(4)])
        segs.arrange(RIGHT, buff=0.45).move_to(P(-2.7, 1.7))
        seg_l = note("four segments, made by Morton Thiokol in Utah", 15, INK).next_to(segs, UP, buff=0.2)
        line("A tube that long is too big to make and ship in one piece.", FadeIn(segs, lag_ratio=0.2),
             FadeIn(seg_l), run_time=1.0)
        hold(0.2)
        rail = Line(P(-6.2, -0.75), P(0.8, -0.75), color=INK, stroke_width=3)
        ties = VGroup(*[Line(P(x, -0.82), P(x, -0.68), color=INK, stroke_width=2) for x in np.arange(-6.1, 0.8, 0.3)])
        car = VGroup(Rectangle(width=1.8, height=0.18, fill_color=INK, fill_opacity=1, stroke_width=0),
                     Circle(radius=0.12, fill_color=INK, fill_opacity=1, stroke_width=0).shift(LEFT * 0.6 + DOWN * 0.18),
                     Circle(radius=0.12, fill_color=INK, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.6 + DOWN * 0.18))
        car.move_to(P(-5.0, -0.42))
        load = Rectangle(width=1.6, height=0.55, fill_color=WHITE, fill_opacity=1, stroke_color=INK, stroke_width=2) \
            .next_to(car, UP, buff=0)
        rail_l = note("by rail to Florida", 15, INK).next_to(rail, DOWN, buff=0.2)
        line("So each motor was built in four segments by Morton Thiokol in Utah, carried by rail to Florida, and "
             "stacked at the launch site.", FadeIn(rail), FadeIn(ties), FadeIn(car), FadeIn(load), FadeIn(rail_l),
             run_time=1.0)
        self.play(VGroup(car, load).animate.shift(RIGHT * 4.6), run_time=max(1.0, rest() - 2.5), rate_func=smooth)
        stack = VGroup(*[Rectangle(width=0.9, height=1.15, fill_color=WHITE, fill_opacity=1, stroke_color=INK,
                                   stroke_width=2) for _ in range(4)]).arrange(UP, buff=0).move_to(P(3.6, 0.35))
        nosec = ogive_poly(3.15, 4.05, 2.65, 3.3, 2.65, fill_color=WHITE, fill_opacity=1, stroke_color=INK,
                           stroke_width=2)
        self.play(*[ReplacementTransform(segs[i], stack[i]) for i in range(4)], FadeIn(nosec), FadeOut(seg_l),
                  run_time=1.4)
        hold(0.1)
        jl = VGroup(*[Line(stack[i].get_top() + LEFT * 0.5, stack[i].get_top() + RIGHT * 0.5, color=RED_INK,
                           stroke_width=6) for i in range(3)])
        jl_l = VGroup(serif("field joints", 22, RED_INK), note("three on each booster", 14, RED_INK)) \
            .arrange(DOWN, buff=0.04).next_to(jl[1], RIGHT, buff=0.4)
        line("Where two segments meet, there is a joint. [pause] Three on each booster. [pause] And every one of "
             "them must hold in that pressure.", Create(jl), FadeIn(jl_l), run_time=1.0)
        hold(0.4)
        self.play(clear(), FadeOut(VGroup(rail, ties, car, load, rail_l, jl_l)),
                  VGroup(stack, nosec, jl).animate.move_to(P(-4.6, 0.3)), run_time=0.9)

        # ================= the joint is a ring =================
        cyl_c = P(-0.2, 0.6)
        body = Rectangle(width=2.6, height=3.2, fill_color=WHITE, fill_opacity=1, stroke_color=INK, stroke_width=2) \
            .move_to(cyl_c)
        top_e = Ellipse(width=2.6, height=0.7, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK,
                        stroke_width=2).move_to(body.get_top())
        bot_e = Arc(radius=1.3, start_angle=PI, angle=PI, color=INK, stroke_width=2).stretch(0.27, 1) \
            .move_to(body.get_bottom() + DOWN * 0.17)
        ring_front = Arc(radius=1.3, start_angle=PI, angle=PI, color=RED_INK, stroke_width=7).stretch(0.27, 1) \
            .move_to(cyl_c + DOWN * 0.17)
        ring_back = Arc(radius=1.3, start_angle=0, angle=PI, color=RED_INK, stroke_width=3,
                        stroke_opacity=0.4).stretch(0.27, 1).move_to(cyl_c + UP * 0.17)
        ring_l = VGroup(serif("the joint runs all the way round", 20, RED_INK),
                        note("a circle almost 12 metres long", 15, RED_INK)).arrange(DOWN, buff=0.04) \
            .next_to(body, RIGHT, buff=0.4)
        zoom = DashedLine(jl[1].get_right(), body.get_left(), color=RED_INK, stroke_width=1.5)
        line("Let's look closely at one joint. [pause] It runs all the way around the booster, a circle almost "
             "twelve metres long.", Create(zoom), FadeIn(VGroup(body, top_e, bot_e)), run_time=1.0)
        self.play(Create(ring_back), Create(ring_front), FadeIn(ring_l), run_time=1.4)
        hold(0.2)
        cut = Polygon(cyl_c + P(0.75, 1.75), cyl_c + P(1.3, 1.75), cyl_c + P(1.3, -1.75), cyl_c + P(0.75, -1.75),
                      fill_color=RED_INK, fill_opacity=0.18, stroke_color=RED_INK, stroke_width=2)
        knife = DashedLine(cyl_c + P(1.05, 2.3), cyl_c + P(1.05, -2.2), color=INK, stroke_width=2)
        line("Now slice through the wall, and look at the cut edge from the side.", Create(knife), FadeIn(cut),
             run_time=1.2)
        hold(0.3)
        self.play(clear(), FadeOut(VGroup(stack, nosec, jl, zoom, body, top_e, bot_e, ring_front, ring_back, ring_l,
                                          knife)),
                  cut.animate.move_to(P(-1.6, 0.25)).stretch_to_fit_height(5.5).stretch_to_fit_width(1.9)
                  .set_fill(opacity=0.0).set_stroke(opacity=0.0), run_time=1.0)
        self.remove(cut)

        # ================= the cross-section, piece by piece =================
        J = JointSection()
        side_l = VGroup(note("inside the motor", 14, INK), note("outside", 14, INK))
        side_l[0].move_to(J.M(-2.45, 2.75))
        side_l[1].move_to(J.M(1.15, 2.75))
        scale_n = note("cross-section, stylised: gaps drawn far wider than real", 12).move_to(P(-1.6, -2.75))

        def rlab(text, subtext, y, target, color=INK):
            g = VGroup(serif(text, 21, color), note(subtext, 14)).arrange(DOWN, buff=0.03, aligned_edge=LEFT)
            g.move_to(P(1.55, y), aligned_edge=LEFT)
            ln = Line(g.get_left() + LEFT * 0.08, target, color=color, stroke_width=1.2)
            return VGroup(g, ln)

        self.play(FadeIn(J.upper), FadeIn(J.tang), FadeIn(J.tang_join), FadeIn(J.prop_hi), FadeIn(side_l),
                  FadeIn(scale_n), run_time=0.8)
        L_tang = rlab("tang", "the upper segment ends in one tongue", 2.0, J.M(0.05, 1.5))
        line("The upper segment ends in a single tongue of steel, called the tang.", FadeIn(L_tang),
             Indicate(J.tang, color=SEPIA, scale_factor=1.02), run_time=1.2)
        hold(0.2)
        L_clev = rlab("clevis", "the lower segment ends in a fork", -1.85, J.M(0.6, -1.85))
        line("The lower segment ends in a fork, called the clevis.", FadeIn(VGroup(J.base, J.inner_leg, J.outer_leg,
                                                                                   J.prop_lo, J.core)),
             FadeIn(L_clev), run_time=1.2)
        hold(0.2)
        L_pin = rlab("pin", "one of a ring of steel pins", -0.75, J.M(0.6, -1.06))
        line("The tang slides down into the clevis, and a ring of steel pins holds them together.", FadeIn(J.pin),
             FadeIn(L_pin), run_time=1.2)
        hold(0.2)
        L_ring = rlab("two O-rings", "rubber, about 7 mm thick, all the way round", 0.75, J.M(-0.45, 0.4),
                      RED_INK)
        ln2 = Line(L_ring[1].get_start(), J.M(-0.45, -0.4), color=RED_INK, stroke_width=1.2)
        line("On the inner leg of the clevis are two grooves. [pause] In each one sits a rubber O-ring, about seven "
             "millimetres thick, running all the way around the booster.", FadeIn(J.grooves), run_time=1.0)
        self.wait(max(0.3, rest() - 4.5))
        self.play(FadeIn(J.rings), FadeIn(L_ring), Create(ln2), run_time=1.0)
        hold(0.2)
        pr_l = VGroup(note("primary", 14, RED_INK).next_to(J.M(-0.57, 0.4), LEFT, buff=0.55),
                      note("secondary (backup)", 14, RED_INK).next_to(J.M(-0.57, -0.4), LEFT, buff=0.55))
        line("The first is the primary seal. [pause] The second is a backup.", FadeIn(pr_l), run_time=0.8)
        hold(0.2)
        L_put = rlab("putty", "a heat shield for the rings", 2.85, J.M(-0.7, 0.98))
        line("Between the joint and the burning propellant, a layer of putty is packed in, to shield the rings "
             "from the heat.", FadeIn(J.putty), FadeIn(L_put), run_time=1.0)
        hold(0.6)

        # ================= how it is meant to seal =================
        labels = VGroup(L_tang, L_clev, L_pin, L_ring, ln2, L_put)
        line("Here is how the seal is meant to work.", FadeOut(labels), run_time=0.8)
        hold(0.1)
        gas_core = J.core.copy().set_fill(FLAME, opacity=0.55).set_stroke(width=0)
        g1 = Arrow(J.M(-2.6, 0.975), J.M(-1.05, 0.975), color=RED_INK, stroke_width=5, buff=0,
                   max_tip_length_to_length_ratio=0.15)
        line("When the motor lights, hot gas forces its way into the joint and pushes on the putty.",
             FadeIn(gas_core), run_time=0.8)
        self.play(GrowArrow(g1), run_time=1.0)
        hold(0.1)
        g2 = Arrow(J.M(-0.5, 0.95), J.M(-0.5, 0.62), color=RED_INK, stroke_width=4, buff=0,
                   max_tip_length_to_length_ratio=0.35)
        line("The putty acts like a piston. [pause] It squeezes the air ahead of it, and that pressure shoves the "
             "O-ring across its groove, into the narrow gap.", J.putty.animate.shift(RIGHT * 0.05), run_time=0.8)
        self.wait(max(0.3, rest() - 3.0))
        self.play(GrowArrow(g2), J.squash[0].animate.set_value(1.0), J.follow[0].animate.set_value(0.25),
                  run_time=1.6)
        hold(0.1)
        wedge = note("pushed into the gap: the seal tightens", 14, RED_INK).move_to(P(3.2, 0.7))
        wedge_ln = Line(wedge.get_left() + LEFT * 0.05, J.M(-0.42, 0.33), color=RED_INK, stroke_width=1.2)
        line("The harder the gas pushes, the tighter the ring is wedged in. [pause] The pressure itself makes the "
             "seal. [pause] Engineers call this pressure actuation.", FadeIn(wedge), Create(wedge_ln), run_time=0.8)
        hold(0.6)

        # ================= the catch: the steel moves =================
        self.play(FadeOut(VGroup(wedge, wedge_ln, g1, g2)), J.squash[0].animate.set_value(0),
                  J.follow[0].animate.set_value(0), J.putty.animate.shift(LEFT * 0.05), run_time=0.6)
        sec = VGroup(J.all, gas_core, pr_l, side_l, scale_n)
        self.play(FadeOut(sec), run_time=0.6)
        # the whole booster, stood up as before, then turned on its side so the wall can be drawn large
        X0, X1, YC, RB = -5.3, 0.9, 0.0, 0.85
        joints_x = [X0 + (X1 - X0) * k / 4 for k in range(5)]
        xs = np.linspace(X0, X1, 320)
        amp = ValueTracker(0.0)

        def bulge(x):
            for a, b in zip(joints_x[:-1], joints_x[1:]):
                if a <= x <= b:
                    return np.sin(PI * (x - a) / (b - a)) ** 1.2
            return 0.0

        def nose_pts(A=0.0):
            return [P(X0 - 1.0 * (1 - s * s) ** 0.7, YC + RB * s) for s in np.linspace(1, -1, 31)]

        def booster_side(A=0.0, redraw=False):
            top = VMobject(stroke_color=INK, stroke_width=4).set_points_smoothly(
                [P(x, YC + RB + 0.5 * A * bulge(x)) for x in xs])
            bot = VMobject(stroke_color=INK, stroke_width=4).set_points_smoothly(
                [P(x, YC - RB - 0.5 * A * bulge(x)) for x in xs])
            nose = VMobject(stroke_color=INK, stroke_width=4).set_points_smoothly(nose_pts())
            noz = Polygon(P(X1, YC + 0.35), P(X1 + 0.7, YC + 0.75), P(X1 + 0.7, YC - 0.75), P(X1, YC - 0.35),
                          fill_color=STEEL, fill_opacity=1, stroke_color=INK, stroke_width=2)
            aft = Line(P(X1, YC + RB), P(X1, YC - RB), color=INK, stroke_width=3)
            js = VGroup(*[Line(P(x, YC + RB + 0.14), P(x, YC - RB - 0.14), color=RED_INK, stroke_width=5)
                          for x in joints_x[1:-1]])
            ghost = VGroup(Line(P(X0, YC + RB), P(X1, YC + RB), color=FADED, stroke_width=1.5),
                           Line(P(X0, YC - RB), P(X1, YC - RB), color=FADED, stroke_width=1.5)) \
                .set_stroke(opacity=0.8 * min(1, A * 3))
            return VGroup(ghost, top, bot, nose, aft, noz, js)

        upright = booster_side().scale(0.62).rotate(-PI / 2).move_to(P(-4.6, 0.2))
        up_l = VGroup(serif("one booster", 20, INK), note("as it stands on the pad", 14)).arrange(DOWN, buff=0.04) \
            .next_to(upright, RIGHT, buff=0.35)
        line("But there is a catch. [pause] The steel moves.", FadeIn(upright), FadeIn(up_l), run_time=0.8)
        flat = booster_side()
        self.play(FadeOut(up_l), run_time=0.4)
        self.play(Rotate(upright, angle=PI / 2), run_time=1.2)
        self.play(Transform(upright, flat), run_time=0.9)
        self.remove(upright)
        wv = always_redraw(lambda: booster_side(amp.get_value()))
        self.add(wv)
        side_l = VGroup(note("the same booster, turned on its side", 15, INK).move_to(P(-2.2, 2.55)),
                        note("nose", 14, INK).next_to(P(X0 - 1.0, YC), LEFT, buff=0.12),
                        note("nozzle", 14, INK).next_to(P(X1 + 0.7, YC), RIGHT, buff=0.12),
                        VGroup(*[note("joint", 13, RED_INK).move_to(P(x, YC + RB + 0.45)) for x in joints_x[1:-1]]))
        self.play(FadeIn(side_l), run_time=0.8)
        hold(0.1)
        arrows = VGroup()
        for x in np.linspace(X0 + 0.3, X1 - 0.3, 8):
            arrows.add(Arrow(P(x, YC + 0.12), P(x, YC + RB - 0.12), color=RED_INK, stroke_width=3, buff=0,
                             max_tip_length_to_length_ratio=0.25))
            arrows.add(Arrow(P(x, YC - 0.12), P(x, YC - RB + 0.12), color=RED_INK, stroke_width=3, buff=0,
                             max_tip_length_to_length_ratio=0.25))
        for dy in (-0.4, 0.0, 0.4):
            arrows.add(Arrow(P(X0 + 0.2, YC + dy), P(X0 - 0.55 * (1 - abs(dy) / RB) ** 0.6, YC + dy * 1.2),
                             color=RED_INK, stroke_width=3, buff=0, max_tip_length_to_length_ratio=0.25))
        p_l = note("gas pressure pushes outward on every part of the wall", 15, RED_INK).move_to(P(-2.2, -2.3))
        side_card = ink_card(VGroup(serif("the swelling", 22, INK),
                                    note("drawn hugely exaggerated", 14),
                                    note("in reality, fractions of a millimetre", 14)).arrange(DOWN, buff=0.05),
                             pad=0.16).move_to(P(4.6, 0.0))
        line("Under all that pressure, the tube swells outward, a little, like a balloon.",
             LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.03), FadeIn(p_l), run_time=1.2)
        self.play(amp.animate.set_value(1.0), FadeIn(side_card), side_l[3].animate.shift(UP * 0.35), run_time=2.0)
        hold(0.1)
        bend = VGroup()
        for x in joints_x[1:-1]:
            for sgn in (1, -1):
                bend.add(CurvedArrow(P(x - 0.4, YC + sgn * (RB + 0.3)), P(x + 0.4, YC + sgn * (RB + 0.3)),
                                     angle=-sgn * PI / 2.2, color=RED_INK, stroke_width=3, tip_length=0.14))
        line("The walls bulge between the joints, but each joint is thick and stiff, so instead it bends. "
             "[pause] This is called joint rotation.", FadeOut(side_l[3]), run_time=0.8)
        self.play(Create(bend), run_time=1.0)
        hold(0.4)
        self.play(FadeOut(VGroup(wv, side_l[:3], bend, arrows, p_l, side_card)), run_time=0.6)
        amp.set_value(0)
        self.play(FadeIn(sec), run_time=0.8)
        J.attach_inner()
        gap_l = note("the gap opens", 15, RED_INK).move_to(P(3.0, 0.0))
        gap_ln = Line(gap_l.get_left() + LEFT * 0.05, J.M(-0.5, 0.0), color=RED_INK, stroke_width=1.2)
        line("And that bending pulls the inner leg of the clevis away from the tang, right where the "
             "O-rings sit.", run_time=0.8)
        self.wait(max(0.3, rest() - 2.6))
        self.play(J.open.animate.set_value(1.0), FadeIn(gap_l), Create(gap_ln), run_time=1.8)
        hold(0.2)
        gcard = ink_card(VGroup(serif("about 0.74 mm", 24, RED_INK),
                                note("at the primary O-ring (0.029 inch)", 14),
                                note("opening in a fraction of a second", 14)).arrange(DOWN, buff=0.05),
                         pad=0.16).move_to(P(4.5, -1.6))
        line("At the primary O-ring, the gap grows by about three quarters of a millimetre, within a fraction of "
             "a second.", FadeIn(gcard, shift=UP * 0.1), run_time=0.8)
        hold(0.3)
        line("That sounds tiny. [pause] But the rubber ring has to spring out and fill that gap, before the hot gas "
             "finds its way through.", Indicate(J.rings[0], color=RED_INK), run_time=1.2)
        hold(0.3)
        self.play(J.open.animate.set_value(0.0), FadeOut(VGroup(gap_l, gap_ln)), run_time=0.8)

        # warm: the ring follows
        ok_l = VGroup(serif("warm rubber", 22, SEPIA), note("the ring follows the steel", 14, SEPIA)) \
            .arrange(DOWN, buff=0.04).move_to(P(4.5, 2.3))
        gw1 = Arrow(J.M(-2.6, 0.975), J.M(-0.6, 0.975), color=RED_INK, stroke_width=5, buff=0,
                    max_tip_length_to_length_ratio=0.12)
        gw2 = Arrow(J.M(-0.5, 0.95), J.M(-0.5, 0.62), color=RED_INK, stroke_width=4, buff=0,
                    max_tip_length_to_length_ratio=0.35)
        stop = Cross(scale_factor=0.12, stroke_color=SEPIA, stroke_width=5).move_to(J.M(-0.5, 0.62))
        line("If the ring follows the steel, the gas is stopped, and the seal holds.", FadeIn(ok_l), run_time=0.8)
        self.play(J.open.animate.set_value(1.0), J.follow[0].animate.set_value(1.0),
                  J.follow[1].animate.set_value(1.0), run_time=1.6)
        self.play(GrowArrow(gw1), run_time=0.6)
        self.play(GrowArrow(gw2), FadeIn(stop), run_time=0.6)
        hold(0.4)
        self.play(FadeOut(VGroup(gw1, gw2, stop, ok_l)), J.open.animate.set_value(0.0),
                  J.follow[0].animate.set_value(0.0), J.follow[1].animate.set_value(0.0), run_time=0.8)

        # cold: the ring lags and gas blows by
        bad_l = VGroup(serif("cold rubber", 22, BLUE_INK), note("the ring is too slow", 14, BLUE_INK)) \
            .arrange(DOWN, buff=0.04).move_to(P(4.5, 2.3))
        line("If the ring is too slow, there is a moment when the gap is open. [pause] Hot gas blows past the "
             "ring, and starts to burn it away.", FadeIn(bad_l), run_time=0.8)
        self.play(J.open.animate.set_value(1.0), J.follow[0].animate.set_value(0.12),
                  J.follow[1].animate.set_value(0.12), run_time=1.6)
        path = VMobject(stroke_color=RED_INK, stroke_width=5).set_points_as_corners(
            [J.M(-2.6, 0.975), J.M(-0.6, 0.975), J.M(-0.6, -1.52), J.M(0.1, -1.52), J.M(0.1, 1.0)])
        jet = VGroup(*[Line(J.M(0.1, 1.0), J.M(0.1, 1.0) + P(0.3 * np.cos(a), 0.45 * np.sin(a)), color=FLAME,
                            stroke_width=4) for a in np.linspace(PI / 4, 3 * PI / 4, 4)])
        self.play(Create(path), run_time=1.8, rate_func=linear)
        J.ring_color[0] = RED_INK
        self.play(FadeIn(jet), run_time=0.6)
        blow_l = note("blow-by: hot gas past the seal", 15, RED_INK).move_to(P(4.5, 1.4))
        self.play(FadeIn(blow_l), run_time=0.4)
        hold(0.6)
        J.detach()
        self.play(clear(), FadeOut(VGroup(sec, path, jet, bad_l, blow_l, gcard)), run_time=0.8)

        # ================= resilience: what rubber is =================
        head = serif("Resilience: how quickly rubber springs back", 28, INK).move_to(P(0, 3.0))
        boxW, chW, sqW, jgW = rubber_box(P(-3.0, 0.55), seed=3)
        boxC, chC, sqC, jgC = rubber_box(P(3.0, 0.55), seed=5)
        line("So everything depends on how quickly the rubber springs back. [pause] That property is called "
             "resilience.", FadeIn(head), run_time=0.8)
        hold(0.1)
        line("Rubber is made of long, tangled chain molecules. [pause] Squeeze it, and the chains are forced out "
             "of shape.", FadeIn(boxW), FadeIn(chW), run_time=1.0)
        self.wait(max(0.3, rest() - 2.6))
        pressW = Arrow(P(-3.0, 2.6), P(-3.0, 1.75), color=INK, stroke_width=6, buff=0)
        self.play(GrowArrow(pressW), sqW.animate.set_value(1.0), run_time=1.2)
        hold(0.1)
        wl = VGroup(serif("warm", 24, SEPIA), note("the chains jiggle quickly", 14, SEPIA)).arrange(DOWN, buff=0.04) \
            .move_to(P(-3.0, -1.0))
        line("When it's warm, the chains jiggle about quickly, and the rubber springs back almost at once.",
             FadeIn(wl), jgW.animate.set_value(1.0), run_time=0.8)
        self.wait(1.0)
        self.play(FadeOut(pressW), sqW.animate.set_value(0.0), run_time=0.35, rate_func=rate_functions.ease_out_back)
        hold(0.2)
        cl = VGroup(serif("cold", 24, BLUE_INK), note("the jiggling slows down", 14, BLUE_INK)).arrange(DOWN, buff=0.04) \
            .move_to(P(3.0, -1.0))
        pressC = Arrow(P(3.0, 2.6), P(3.0, 1.75), color=INK, stroke_width=6, buff=0)
        jgC.set_value(0.12)
        line("When it's cold, the jiggling slows down. [pause] The rubber stays squashed, and creeps back slowly.",
             FadeIn(boxC), FadeIn(chC), FadeIn(cl), run_time=0.8)
        self.play(GrowArrow(pressC), sqC.animate.set_value(1.0), run_time=1.0)
        self.play(FadeOut(pressC), run_time=0.3)
        self.play(sqC.animate.set_value(0.6), run_time=max(1.0, rest()), rate_func=linear)
        qual = note("molecules drawn schematically", 12).move_to(P(0, -2.6))
        self.play(FadeIn(qual), sqC.animate.set_value(0.45), run_time=1.2, rate_func=linear)
        hold(0.3)
        self.play(clear(), FadeOut(VGroup(head, boxW, chW, boxC, chC, wl, cl, qual)), run_time=0.7)

        # ================= the 1985 bench test =================
        ax = Axes(x_range=[0, 30, 5], y_range=[0, 2, 1], x_length=8.4, y_length=2.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(0.9, 0.2))
        xt = VGroup(*[serif(str(v), 14, FADED).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 10, 20, 30)])
        xl = note("seconds that the ring was out of contact with the steel", 15, INK).next_to(xt, DOWN, buff=0.12)
        b75 = Rectangle(width=ax.c2p(2.4, 0)[0] - ax.c2p(0, 0)[0], height=0.45, fill_color=SEPIA, fill_opacity=0.9,
                        stroke_width=0).move_to(ax.c2p(0, 1.45), aligned_edge=LEFT)
        b50 = Rectangle(width=ax.c2p(30, 0)[0] - ax.c2p(0, 0)[0], height=0.45, fill_color=BLUE_INK, fill_opacity=0.9,
                        stroke_width=0).move_to(ax.c2p(0, 0.55), aligned_edge=LEFT)
        a50 = Arrow(ax.c2p(29, 0.55), ax.c2p(33, 0.55), color=BLUE_INK, stroke_width=6, buff=0)
        l75 = note("2.4 seconds", 16, SEPIA).next_to(b75, RIGHT, buff=0.2)
        l50y = serif("50°F (10°C)", 20, BLUE_INK).next_to(ax.c2p(0, 0.55), LEFT, buff=0.2)
        l75y = serif("75°F (24°C)", 20, SEPIA).next_to(ax.c2p(0, 1.45), LEFT, buff=0.2)
        l50 = note("no contact after 10 minutes, when the test was stopped", 15, PAPER).move_to(b50)
        src = note("bench test reported to NASA in 1985 · Commission report, chapter 6", 13).move_to(P(0, 2.45))
        head2 = serif("Engineers had measured this", 28, INK).move_to(P(0, 3.05))
        line("Engineers had measured this. [pause] In a 1985 bench test of the seal, at seventy-five degrees "
             "Fahrenheit, the O-ring lost contact with the steel for two point four seconds.", FadeIn(head2),
             FadeIn(src), FadeIn(ax), FadeIn(xt), FadeIn(xl), run_time=1.0)
        self.wait(max(0.3, rest() - 2.5))
        self.play(GrowFromEdge(b75, LEFT), FadeIn(l75y), FadeIn(l75), run_time=1.0)
        hold(0.2)
        line("At fifty degrees, it had not regained contact after ten minutes, when the test was stopped.",
             GrowFromEdge(b50, LEFT), FadeIn(l50y), run_time=2.0)
        self.play(GrowArrow(a50), FadeIn(l50), run_time=0.8)
        hold(0.8)
        self.play(clear(), FadeOut(VGroup(ax, xt, xl, b75, b50, a50, l75, l75y, l50, l50y, src, head2)),
                  run_time=0.7)

        # ================= warnings: earlier flights and the night before =================
        TX, TB, TT = -4.9, -1.75, 2.55
        F_LO, F_HI = 20, 80

        def fy(f):
            return TB + (f - F_LO) / (F_HI - F_LO) * (TT - TB)

        tube = RoundedRectangle(corner_radius=0.18, width=0.36, height=TT - TB + 0.3, stroke_color=INK,
                                stroke_width=2.5, fill_color=PAPER, fill_opacity=1).move_to(P(TX, (TT + TB) / 2))
        bulb = Circle(radius=0.3, fill_color=RED_INK, fill_opacity=1, stroke_color=INK, stroke_width=2.5) \
            .move_to(P(TX, TB - 0.3))
        ticks = VGroup()
        for f in range(20, 81, 10):
            ticks.add(Line(P(TX - 0.18, fy(f)), P(TX - 0.34, fy(f)), color=INK, stroke_width=1.5))
            ticks.add(serif(f"{f}°F", 13, FADED).next_to(P(TX - 0.36, fy(f)), LEFT, buff=0.06))
        merc = Rectangle(width=0.16, height=fy(53) - TB, fill_color=RED_INK, fill_opacity=1, stroke_width=0) \
            .move_to(P(TX, TB), aligned_edge=DOWN)
        thermo = VGroup(tube, bulb, ticks, merc)

        def mark(f, text, sub_text, color):
            ln = Line(P(TX + 0.2, fy(f)), P(TX + 0.8, fy(f)), color=color, stroke_width=3)
            lb = VGroup(serif(text, 19, color), note(sub_text, 13)).arrange(RIGHT, buff=0.15) \
                .next_to(ln, RIGHT, buff=0.12)
            return VGroup(ln, lb)

        hist = VGroup(
            VGroup(spaced("November 1981 · second flight", 12, SEPIA),
                   serif("a primary O-ring comes back partly burned away", 20, INK)).arrange(DOWN, buff=0.05,
                                                                                         aligned_edge=LEFT),
            VGroup(spaced("January 1985 · coldest launch so far", 12, SEPIA),
                   serif("O-rings at 53°F: eroded in both boosters,", 20, INK),
                   serif("black soot behind a primary ring", 20, INK)).arrange(DOWN, buff=0.05, aligned_edge=LEFT),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(P(1.9, 1.6))
        line("The joints had been giving warnings for years. [pause] After only the second shuttle flight, in 1981, "
             "a primary O-ring came back partly burned away.", FadeIn(hist[0], shift=UP * 0.1), run_time=1.0)
        hold(0.2)
        m53 = mark(53, "53°F (12°C)", "coldest launch before", INK)
        line("The coldest launch so far came in January 1985, with the O-rings at fifty-three degrees. [pause] Rings "
             "in both boosters were eroded, and in one joint, black soot showed hot gas had got past the primary "
             "seal.", FadeIn(thermo), FadeIn(m53), FadeIn(hist[1], shift=UP * 0.1), run_time=1.2)
        hold(0.4)
        tk = ink_card(VGroup(serif("Morton Thiokol engineers, 27 January 1986", 18, INK),
                             note("recommended no launch below 53°F", 15)).arrange(DOWN, buff=0.05),
                      pad=0.16).move_to(P(2.6, -0.4))
        line("On the night before the launch, engineers at Thiokol argued against flying below fifty-three "
             "degrees.", hist.animate.set_opacity(0.35), FadeIn(tk, shift=UP * 0.1), run_time=1.0)
        hold(0.2)
        boi = cameo("plain", 0.42).move_to(P(0.3, -1.85))
        quote = ink_card(VGroup(note("Roger Boisjoly, Thiokol engineer", 13),
                                serif("“we should not fly outside of our data base”", 19, INK))
                         .arrange(DOWN, buff=0.04), pad=0.14).next_to(boi, RIGHT, buff=0.2)
        line("One of them, Roger Boisjoly, put it simply: we should not fly outside of our data base.",
             FadeIn(boi), FadeIn(quote, shift=LEFT * 0.1), run_time=1.0)
        hold(0.5)
        line("The launch went ahead.", FadeOut(VGroup(hist, tk, boi, quote)), run_time=1.0)
        hold(0.8)

        frz = DashedLine(P(TX - 0.2, fy(32)), P(TX + 4.6, fy(32)), color=BLUE_INK, stroke_width=1.5)
        frz_l = note("freezing", 13, BLUE_INK).next_to(frz, RIGHT, buff=0.1)
        m36 = mark(36, "36°F (2°C)", "air at launch", RED_INK)
        band = Rectangle(width=0.5, height=fy(33) - fy(23), fill_color=BLUE_INK, fill_opacity=0.25,
                         stroke_color=BLUE_INK, stroke_width=1.5).move_to(P(TX + 0.55, (fy(23) + fy(33)) / 2))
        m28 = VGroup(Line(P(TX + 0.2, fy(28)), P(TX + 0.8, fy(28)), color=BLUE_INK, stroke_width=3), band,
                     VGroup(serif("28°F ± 5 (−2°C)", 19, BLUE_INK), note("the joints, as calculated later", 13))
                     .arrange(RIGHT, buff=0.15).next_to(P(TX + 0.8, fy(28)), RIGHT, buff=0.35))
        line("That morning, the air at the pad was thirty-six degrees Fahrenheit, about two Celsius.",
             FadeIn(frz), FadeIn(frz_l), merc.animate.stretch_to_fit_height(fy(36) - TB, about_edge=DOWN),
             FadeIn(m36), run_time=1.4)
        hold(0.2)
        line("The commission later calculated that the joints may have been even colder, around twenty-eight "
             "degrees. [pause] Below freezing.",
             merc.animate.stretch_to_fit_height(fy(28) - TB, about_edge=DOWN), FadeIn(m28), run_time=1.4)
        hold(0.6)
        self.play(clear(), FadeOut(VGroup(thermo, frz, frz_l, m53, m36, m28)), run_time=0.7)

        # ================= 28 January: what happened, told plainly =================
        st2 = shuttle_stack().scale(0.9).move_to(P(-4.9, 0.5))
        aft = st2.parts["joints"][0]
        hl = Circle(radius=0.3, color=RED_INK, stroke_width=4).move_to(aft.get_center())
        hl_l = VGroup(serif("right booster", 17, RED_INK), note("lowest field joint", 13, RED_INK)) \
            .arrange(DOWN, buff=0.03).next_to(st2, DOWN, buff=0.15)
        tl = NumberLine(x_range=[0, 75, 15], length=8.0, color=INK, include_numbers=False,
                        stroke_width=2).move_to(P(2.2, -1.0))
        tnums = VGroup(*[serif(f"{v} s", 13, FADED).next_to(tl.n2p(v), DOWN, buff=0.12) for v in (0, 15, 30, 45, 60,
                                                                                               75)])

        def ev(t, text, sub_text, y, color=INK):
            tick = Line(tl.n2p(t), tl.n2p(t) + UP * (y + 0.4), color=color, stroke_width=2)
            lb = VGroup(serif(text, 17, color), note(sub_text, 13)).arrange(DOWN, buff=0.03)
            lb.next_to(tick.get_end(), UP, buff=0.05)
            return VGroup(tick, lb)

        e1 = ev(0.678, "0.678 s", "puffs of grey smoke", 2.6)
        e1[1].shift(RIGHT * 0.6)
        e2 = ev(58.788, "58.8 s", "a small flame", 0.5, RED_INK)
        e2[1].shift(LEFT * 0.45)
        e3 = ev(64.66, "64.7 s", "flame reaches the tank", 1.6, RED_INK)
        e3[1].shift(LEFT * 0.4)
        e4 = ev(73, "about 73 s", "the vehicle breaks apart", 2.6, INK)
        e4[1].shift(LEFT * 0.75)
        tl_src = note("times from the Commission report, chapter 3", 12).move_to(P(2.2, -1.95))
        line("Just over half a second after liftoff, cameras recorded puffs of grey smoke from the lowest joint of "
             "the right booster. [pause] The seal had not fully closed.", FadeIn(st2), Create(hl), FadeIn(hl_l),
             FadeIn(tl), FadeIn(tnums), FadeIn(tl_src), run_time=1.2)
        self.play(FadeIn(e1), run_time=0.8)
        hold(0.2)
        plug = VGroup(Line(tl.n2p(0.678), tl.n2p(2.733), color=INK, stroke_width=8),
                      note("smoke stops by 2.7 s", 13).next_to(tl.n2p(14), UP, buff=0.15))
        line("The smoke stopped within about three seconds. [pause] Burnt material from the propellant seems to "
             "have plugged the gap, for a while.", FadeIn(plug), run_time=1.0)
        hold(0.2)
        line("At fifty-nine seconds, a small flame appeared at the same joint.", FadeIn(e2), run_time=1.0)
        hold(0.2)
        line("It grew, burned through into the external tank, and at seventy-three seconds the vehicle broke apart.",
             FadeIn(e3), run_time=1.0)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(e4), run_time=0.8)
        hold(1.2)
        self.play(clear(), FadeOut(VGroup(st2, hl, hl_l, tl, tnums, tl_src, e1, e2, e3, e4, plug)), run_time=0.8)

        # ================= the ice water =================
        place2 = spaced("the hearing · 11 February 1986", 18, SEPIA).move_to(P(0, 3.05))
        glass = cup(1.6).move_to(P(-3.6, 0.4))

        def piece(x, y):
            smp = Circle(radius=0.5, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(x, y))
            jt = Rectangle(width=1.5, height=0.18, fill_color=STEEL, fill_opacity=1, stroke_color=INK,
                           stroke_width=1.5).next_to(smp, UP, buff=0)
            jb = jt.copy().next_to(smp, DOWN, buff=0)
            return smp, jt, jb

        sample, jaw_t, jaw_b = piece(-0.6, 1.6)
        s_l = note("piece of the seal rubber, squeezed", 15, INK).next_to(jaw_t, UP, buff=0.15)
        line("Back at the hearing, Feynman had a piece of the seal's rubber. [pause] He squeezed it, and put it in "
             "his ice water.", FadeIn(place2), FadeIn(glass), FadeIn(sample), FadeIn(jaw_t), FadeIn(jaw_b),
             FadeIn(s_l), run_time=1.0)
        self.play(sample.animate.stretch_to_fit_height(0.4), jaw_t.animate.shift(DOWN * 0.3),
                  jaw_b.animate.shift(UP * 0.3), run_time=0.9)
        grp = VGroup(sample, jaw_t, jaw_b)
        self.play(FadeOut(s_l), grp.animate.move_to(glass.get_center() + DOWN * 0.2).scale(0.55), run_time=1.2)
        hold(0.6)
        w_s, w_t, w_b = piece(4.2, 0.9)
        w_s.stretch_to_fit_height(0.4)
        w_t.next_to(w_s, UP, buff=0)
        w_b.next_to(w_s, DOWN, buff=0)
        line("Then he took it out, and let it go.", grp.animate.move_to(P(1.2, 0.9)).scale(1 / 0.55),
             FadeIn(VGroup(w_s, w_t, w_b)), run_time=1.0)
        for m in (jaw_t, w_t):
            m.generate_target()
            m.target.shift(UP * 0.7).set_opacity(0)
        for m in (jaw_b, w_b):
            m.generate_target()
            m.target.shift(DOWN * 0.7).set_opacity(0)
        self.play(*[MoveToTarget(m) for m in (jaw_t, jaw_b, w_t, w_b)], run_time=0.6)
        self.remove(jaw_t, jaw_b, w_t, w_b)
        self.play(w_s.animate.stretch_to_fit_height(1.0), run_time=0.5, rate_func=rate_functions.ease_out_back)
        self.play(sample.animate.stretch_to_fit_height(0.46), run_time=1.6, rate_func=rate_functions.ease_out_sine)
        still = VGroup(serif("from the ice water", 18, BLUE_INK), note("stays flattened", 15, BLUE_INK)) \
            .arrange(DOWN, buff=0.04).next_to(P(1.2, 0.9), DOWN, buff=0.75)
        warm_t = VGroup(serif("at room temperature", 18, SEPIA), note("springs back at once", 15, SEPIA)) \
            .arrange(DOWN, buff=0.04).next_to(P(4.2, 0.9), DOWN, buff=0.75)
        ill = note("comparison piece added as an illustration", 12).next_to(warm_t, DOWN, buff=0.1)
        self.play(FadeIn(still), FadeIn(warm_t), FadeIn(ill), run_time=0.5)
        hold(0.3)
        fq = ink_card(VGroup(note("Feynman, hearing transcript, 11 February 1986", 13),
                             serif("“the stuff looked as if it was less resilient", 20, INK),
                             serif("at lower temperatures, in ice”", 20, INK)).arrange(DOWN, buff=0.06),
                      pad=0.18).move_to(P(0.2, -2.25))
        line("In his words, the stuff looked as if it was less resilient at lower temperatures.",
             FadeIn(fq, shift=UP * 0.1), run_time=1.0)
        hold(0.3)
        line("He admitted that this was not the way to do such experiments. [pause] But in a few seconds, with a "
             "cup of ice water, anyone watching could see what the engineers had been trying to say.", run_time=0.6)
        self.play(sample.animate.stretch_to_fit_height(0.56), run_time=3.0, rate_func=linear)
        hold(0.6)
        self.play(clear(), FadeOut(VGroup(place2, glass, sample, w_s, still, warm_t, ill, fq)), run_time=0.7)

        # ================= why it matters: the odds =================
        head3 = serif("How likely is a shuttle to be lost?", 28, INK).move_to(P(0, 3.0))
        g100 = VGroup(*[Dot(radius=0.075, color=INK) for _ in range(100)]).arrange_in_grid(10, 10, buff=0.12) \
            .move_to(P(-3.3, 0.5))
        g100[0].set_color(RED_INK).scale(1.4)
        l100 = VGroup(serif("about 1 in 100", 24, RED_INK), note("working engineers", 15)) \
            .arrange(DOWN, buff=0.06).next_to(g100, DOWN, buff=0.25)
        l1e5 = VGroup(serif("1 in 100,000", 24, BLUE_INK), note("management", 15),
                      note("a thousand times lower", 15, BLUE_INK)).arrange(DOWN, buff=0.06)
        days = note("= a launch every day for 300 years, losing only one", 15, INK)
        right_side = VGroup(l1e5, days).arrange(DOWN, buff=0.2).move_to(P(3.0, 0.5))
        src3 = note("Feynman, Appendix F of the Commission report", 13).move_to(P(0, -2.45))
        line("In his own part of the report, Feynman asked how likely a shuttle was to fail. [pause] Working "
             "engineers said roughly one flight in a hundred.", FadeIn(head3), FadeIn(g100, lag_ratio=0.01),
             FadeIn(l100), FadeIn(src3), run_time=1.6)
        hold(0.2)
        line("But management put the risk a thousand times lower. [pause] One in a hundred thousand. [pause] That's "
             "a launch every day for three hundred years, losing only one.", FadeIn(right_side, shift=LEFT * 0.1), run_time=1.0)
        hold(0.5)
        self.play(clear(), FadeOut(VGroup(head3, g100, l100, right_side, src3)), run_time=0.7)

        fin = VGroup(serif("“For a successful technology,", 32, INK),
                     serif("reality must take precedence over public relations,", 32, INK),
                     serif("for nature cannot be fooled.”", 32, RED_INK),
                     note("Richard Feynman, Appendix F, 1986", 16)).arrange(DOWN, buff=0.22).move_to(P(0, 0.4))
        line("He ended with a sentence engineers still quote. [pause] For a successful technology, reality must take "
             "precedence over public relations, for nature cannot be fooled.", run_time=0.4)
        self.wait(max(0.3, rest() - 7.5))
        self.play(FadeIn(fin[0]), run_time=1.0)
        self.play(FadeIn(fin[1]), run_time=1.0)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(fin[2]), FadeIn(fin[3]), run_time=1.0)
        hold(1.0)
        self.play(clear(), FadeOut(fin), run_time=0.7)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 20, RED_INK).move_to(P(0, 3.05))
        steps = VGroup(
            serif("1. Two small rubber O-rings or tap washers,", 19, INK),
            serif("and two binder clips.", 19, INK),
            serif("2. Squeeze each ring flat in a clip.", 19, INK),
            serif("3. One in ice water, one at room temperature,", 19, INK),
            serif("for ten minutes.", 19, INK),
            serif("4. Release both; measure thickness at once,", 19, INK),
            serif("then every few seconds.", 19, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(P(-3.2, 0.9))
        for i in (1, 4, 6):
            steps[i].shift(RIGHT * 0.3)
        line("Try it yourself. [pause] Get two small rubber O-rings or tap washers from a hardware shop, and two "
             "binder clips.", FadeIn(tiy), FadeIn(steps[0:2]), run_time=0.8)
        hold(0.1)
        c_ring = Ellipse(width=0.9, height=0.3, fill_color=INK, fill_opacity=1, stroke_width=0)
        c_top = Rectangle(width=1.4, height=0.14, fill_color=INK, fill_opacity=1, stroke_width=0) \
            .next_to(c_ring, UP, buff=0)
        c_bot = c_top.copy().next_to(c_ring, DOWN, buff=0)
        c_h = VGroup(Line(c_top.get_left(), c_top.get_left() + P(-0.4, 0.35), color=STEEL, stroke_width=4),
                     Line(c_bot.get_left(), c_bot.get_left() + P(-0.4, -0.35), color=STEEL, stroke_width=4))
        c_l = note("ring squeezed in a binder clip", 14, INK).next_to(c_bot, DOWN, buff=0.45)
        clip = VGroup(c_ring, c_top, c_bot, c_h, c_l).move_to(P(3.6, 2.0))
        line("Squeeze each ring flat in a clip. [pause] Put one in ice water, and leave the other at room "
             "temperature, for ten minutes.", FadeIn(steps[2]), FadeIn(clip), run_time=0.8)
        self.play(FadeIn(steps[3:5]), run_time=0.8)
        hold(0.1)
        ax2 = Axes(x_range=[0, 30, 10], y_range=[0, 1.1, 0.5], x_length=4.6, y_length=2.2, tips=False,
                   axis_config={"color": INK, "stroke_width": 2, "tick_size": 0.05}).move_to(P(3.6, -0.6))
        ax2_x = note("seconds after release", 14, INK).next_to(ax2.x_axis, DOWN, buff=0.32)
        ax2_y = note("thickness", 14, INK).rotate(PI / 2).next_to(ax2.y_axis, LEFT, buff=0.1)
        tk2 = VGroup(*[serif(str(v), 12, FADED).next_to(ax2.c2p(v, 0), DOWN, buff=0.06) for v in (10, 20, 30)])
        wr = ax2.plot(lambda t: 1 - 0.55 * np.exp(-t / 1.5), x_range=[0, 30], color=SEPIA, stroke_width=4)
        cr = ax2.plot(lambda t: 1 - 0.55 * np.exp(-t / 14), x_range=[0, 30], color=BLUE_INK, stroke_width=4)
        wr_l = note("room temperature", 13, SEPIA).next_to(ax2.c2p(20, 1.0), UP, buff=0.05)
        cr_l = note("ice water", 13, BLUE_INK).next_to(ax2.c2p(16, 0.7), DOWN, buff=0.08)
        ex_n = note("the shape you may see; your numbers will differ", 12).next_to(ax2_x, DOWN, buff=0.08)
        line("Release both, and measure their thickness with a ruler or a caliper, straight away, and then every "
             "few seconds.", FadeIn(steps[5:]), FadeIn(ax2), FadeIn(ax2_x), FadeIn(ax2_y), FadeIn(tk2), run_time=0.8)
        hold(0.1)
        line("Plot thickness against time. [pause] The warm ring should recover faster. [pause] Try other kinds of "
             "rubber too: some cope with cold far better than others.", Create(wr), FadeIn(wr_l), run_time=1.6)
        self.play(Create(cr), FadeIn(cr_l), FadeIn(ex_n), run_time=1.6)
        hold(0.5)
        self.play(clear(), FadeOut(VGroup(tiy, steps, clip, ax2, ax2_x, ax2_y, tk2, wr, cr, wr_l, cr_l, ex_n)),
                  run_time=0.7)

        # ================= close =================
        g3 = cup(1.1).move_to(P(0, 1.2))
        last = serif("A ring of rubber, a cup of ice water, and an honest question.", 30, INK).move_to(P(0, -0.4))
        if last.width > 12.4:
            last.scale_to_fit_width(12.4)
        mem = note("In memory of the crew of Challenger, flight 51-L", 18, SEPIA).next_to(last, DOWN, buff=0.5)
        line("A ring of rubber, a cup of ice water, and an honest question.", FadeIn(g3), FadeIn(last),
             run_time=1.0)
        hold(0.3)
        self.play(FadeIn(mem), run_time=1.0)
        self.wait(3.0)
        self.play(clear(), FadeOut(VGroup(g3, last, mem)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after J. Gleick, Genius (1992) · sources in the episode notes", 17),
                     note("facts checked against the Report of the Presidential Commission (vols. 1, 2 and 4), "
                          "APS News, CBS News and Wikipedia", 17),
                     note("silhouettes, shuttle, booster and joint stylised · gaps and swelling exaggerated · "
                          "molecules schematic · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(3.0)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


def plume_curves(start_xs, start_y, end, n_ctrl=(P(-5.2, 0.2), P(-3.2, -0.6)), seed=7, cols=(SEPIA, FADED, INK)):
    """A fan of smooth exhaust-trail curves from the bottom edge up to `end`."""
    rng = np.random.default_rng(seed)
    out = VGroup()
    for i, x in enumerate(start_xs):
        s = P(x, start_y)
        c1 = n_ctrl[0] + P(rng.normal(0, 0.5), rng.normal(0, 0.4)) + P((x - start_xs[0]) * 0.4, 0)
        c2 = n_ctrl[1] + P(rng.normal(0, 0.25), rng.normal(0, 0.25))
        e = end + P(rng.normal(0, 0.05), rng.normal(0, 0.05))
        curve = CubicBezier(s, c1, c2, e)
        k = abs(i - len(start_xs) / 2) / (len(start_xs) / 2)
        curve.set_stroke(cols[i % len(cols)], width=1.2 + 2.4 * (1 - k), opacity=0.25 + 0.55 * (1 - k))
        out.add(curve)
    return out


def mini_joint(center, S=0.42, gap_open=0.0):
    J = JointSection(origin=P(0, 0), S=S)
    J.open.set_value(gap_open)
    g = VGroup(J.base, J.inner_leg, J.outer_leg, J.upper, J.tang, J.tang_join, J.putty, J.grooves, J.pin,
               *[r.copy() for r in J.rings])
    g.move_to(center)
    return g


class IceWaterThumb(Scene):
    """Still: manim -qh -s episodes/I043_ice_water_oring.py IceWaterThumb
    Left: Challenger climbing on a fan of smooth exhaust curves; the lowest booster joint circled and magnified
    to show the O-rings; a cup of ice water. Right: Feynman's cameo and name, title, red hook, italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        nose_dir = np.array([np.sin(0.42), np.cos(0.42), 0])
        st = shuttle_stack().scale(0.62)
        st.rotate(-0.42).move_to(P(-1.55, 1.35))
        base = st.get_bottom() + LEFT * 0.35 + UP * 0.15
        trail = plume_curves(np.linspace(-6.9, -2.6, 34), -4.1, base, n_ctrl=(P(-5.0, -1.4), P(-3.0, -0.2)))
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=FLAME, fill_opacity=0.12).move_to(base)
                        for r in (0.42, 0.28, 0.16)])
        self.add(trail, glow, st)
        aft = st.parts["joints"][0]
        ring = Circle(radius=0.2, color=RED_INK, stroke_width=5).move_to(aft.get_center())
        mag_c = P(-4.75, 1.2)
        mag = Circle(radius=1.15, fill_color=PAPER, fill_opacity=1, stroke_color=RED_INK, stroke_width=5) \
            .move_to(mag_c)
        lnk = Line(ring.get_left(), mag.get_right() + DOWN * 0.25, color=RED_INK, stroke_width=3)
        mj = mini_joint(mag_c, S=0.4)
        mj.scale_to_fit_height(1.75).move_to(mag_c)
        o_lab = serif("O-rings", 22, RED_INK, bold=True).next_to(mag, DOWN, buff=0.1)
        self.add(lnk, ring, mag, mj, o_lab)
        tag = VGroup(spaced("NASA · STS 51-L", 16, SEPIA), serif("Challenger", 30, INK, bold=True),
                     note("28 January 1986", 18, FADED)).arrange(DOWN, buff=0.06, aligned_edge=LEFT) \
            .move_to(P(-6.35, 3.05), aligned_edge=LEFT)
        g = cup(1.0).move_to(P(-0.45, -2.75))
        g_l = note("ice water", 20, BLUE_INK).next_to(g, UP, buff=0.1)
        self.add(tag, g, g_l)

        fe = cameo("plain", 0.5).move_to([1.15, 2.45, 0])
        name = VGroup(serif("Richard", 40, INK, bold=True), serif("Feynman", 40, INK, bold=True),
                      serif("physicist · Challenger inquiry", 22, SEPIA, italic=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT).next_to(fe, RIGHT, buff=0.25)
        t1 = serif("The Ice", 74, INK, bold=True)
        t2 = serif("Water Test", 74, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook = VGroup(serif("53°F", 50, INK, bold=True), MathTex(r"\rightarrow", font_size=74, color=RED_INK),
                      serif("36°F", 50, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        subs = VGroup(serif("the coldest launch before → launch day", 27, INK, italic=True),
                      serif("one rubber ring, too cold to spring back", 27, SEPIA, italic=True),
                      serif("Space Shuttle Challenger, 1986", 25, FADED, italic=True)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.26, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.24, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.9))
        block.move_to([3.4, -0.85, 0]).align_to(np.array([0.55, 0, 0]), LEFT)
        self.add(block, fe, name)


class IceWaterShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I043_ice_water_oring.py IceWaterShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            t = sub(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(t, 25)]).arrange(DOWN, buff=0.07)
            if new.width > 3.8:
                new.scale_to_fit_width(3.8)
            new.move_to([0, -1.85, 0])
            if new.get_top()[1] > -1.3:
                new.shift(DOWN * (new.get_top()[1] + 1.3))
            bg = BackgroundRectangle(new, color=PAPER, fill_opacity=0.85, buff=0.08)
            new = VGroup(bg, new)
            anim = FadeIn(new, shift=UP * 0.08) if caption[0] is None else \
                AnimationGroup(FadeOut(caption[0], run_time=0.25), FadeIn(new, shift=UP * 0.08), lag_ratio=0.5)
            caption[0] = new
            return anim

        def line(text, *anims, run_time=0.8, **kw):
            self.play(say(text), *anims, run_time=run_time, **kw)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        top = VGroup(serif("Feynman's Ice Water Test", 21, RED_INK, bold=True),
                     note("Space Shuttle Challenger · 1986", 15, INK)).arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        g = cup(1.0).move_to(P(0.9, 1.0))
        fe = cameo("plain", 0.5).move_to(P(-0.9, 1.1))
        line("In 1986, Richard Feynman showed what went wrong on the space shuttle Challenger, with a cup of ice "
             "water.", FadeIn(top), FadeIn(fe), FadeIn(g), run_time=1.0)
        self.vo_wait()
        # the stack and the joint
        st = shuttle_stack().scale(0.55).move_to(P(-1.1, 1.0))
        aft = st.parts["joints"][0]
        hl = Circle(radius=0.17, color=RED_INK, stroke_width=4).move_to(aft.get_center())
        bl = VGroup(serif("booster", 17, INK), note("steel segments,", 13), note("joined in rings", 13),
                    serif("2 O-rings", 17, RED_INK), note("seal each joint", 13)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT).move_to(P(0.95, 1.0))
        line("Its boosters were steel tubes, built in segments. [pause] At each joint, two rubber O-rings held in "
             "the burning gas.", FadeOut(fe), FadeOut(g), FadeIn(st), run_time=1.0)
        self.play(Create(hl), FadeIn(bl, lag_ratio=0.15), run_time=1.2)
        self.vo_wait()
        J = JointSection(origin=P(0, 0), S=0.6)
        parts = VGroup(J.base, J.inner_leg, J.outer_leg, J.upper, J.tang, J.tang_join, J.putty, J.grooves, J.pin,
                       J.rings, J.prop_lo, J.prop_hi)
        shift = P(-0.35, 0.85) - VGroup(J.base, J.upper, J.prop_lo).get_center()
        J.O = J.O + shift
        parts2 = VGroup(J.base, J.inner_leg, J.outer_leg, J.upper, J.tang, J.tang_join, J.putty, J.grooves, J.pin,
                        J.prop_lo, J.prop_hi)
        parts2.shift(shift)
        J.ring_c = [c for c in J.ring_c]
        labs = VGroup(note("tang", 13, INK).move_to(J.M(-0.2, 2.0)),
                      note("clevis", 13, INK).move_to(J.M(0.75, -1.85)).shift(RIGHT * 0.1),
                      note("O-rings", 14, RED_INK).move_to(J.M(1.55, 0.0)),
                      note("joint, cut open (stylised, gap exaggerated)", 11).move_to(P(0, -0.85)))
        labs[2].set_z_index(5)
        labs.add(Line(labs[2].get_left() + LEFT * 0.04, J.M(-0.45, 0.4), color=RED_INK, stroke_width=1.2),
                 Line(labs[2].get_left() + LEFT * 0.04, J.M(-0.45, -0.4), color=RED_INK, stroke_width=1.2))
        J.attach_inner()
        line("When the rocket fired, the steel swelled, and each joint opened by less than a millimetre.",
             FadeOut(st), FadeOut(hl), FadeOut(bl), FadeIn(parts2), FadeIn(J.rings), FadeIn(labs), run_time=1.0)
        self.wait(max(0.3, rest() - 1.8))
        self.play(J.open.animate.set_value(1.0), run_time=1.4)
        self.vo_wait()
        line("The rubber had to spring out and seal that gap, in a fraction of a second. [pause] Warm rubber does "
             "that. Cold rubber is slow.", J.follow[0].animate.set_value(1.0), J.follow[1].animate.set_value(1.0),
             run_time=1.2)
        self.wait(max(0.3, rest() - 2.2))
        self.play(J.follow[0].animate.set_value(0.1), J.follow[1].animate.set_value(0.1), run_time=1.0)
        gas = VMobject(stroke_color=RED_INK, stroke_width=5).set_points_as_corners(
            [J.M(-1.0, 0.975), J.M(-0.6, 0.975), J.M(-0.6, -1.52), J.M(0.1, -1.52), J.M(0.1, 1.0)])
        self.play(Create(gas), run_time=1.0, rate_func=linear)
        self.vo_wait()
        J.detach()
        # the bench test
        bars = VGroup(
            VGroup(serif("75°F", 20, SEPIA), Rectangle(width=0.32, height=0.3, fill_color=SEPIA, fill_opacity=1,
                                                       stroke_width=0), note("2.4 s", 15, SEPIA))
            .arrange(RIGHT, buff=0.12),
            VGroup(serif("50°F", 20, BLUE_INK), Rectangle(width=2.4, height=0.3, fill_color=BLUE_INK,
                                                          fill_opacity=1, stroke_width=0),
                   Arrow(LEFT * 0.2, RIGHT * 0.2, color=BLUE_INK, buff=0, stroke_width=5))
            .arrange(RIGHT, buff=0.1),
            note("not back after 10 minutes", 15, BLUE_INK)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        bars.move_to(P(0, 1.05))
        bt = VGroup(serif("1985 bench test", 18, INK), note("time the ring lost contact", 13)) \
            .arrange(DOWN, buff=0.03).next_to(bars, UP, buff=0.3)
        line("In a 1985 test, at seventy-five degrees Fahrenheit, the ring lost contact for two point four "
             "seconds. [pause] At fifty degrees, it was still out of contact after ten minutes.",
             FadeOut(VGroup(parts2, J.rings, labs, gas)), FadeIn(bt), FadeIn(bars[0]), run_time=1.0)
        self.wait(max(0.3, rest() - 3.4))
        self.play(FadeIn(bars[1:], lag_ratio=0.3), run_time=1.2)
        self.vo_wait()
        th = VGroup(serif("36°F", 60, RED_INK, bold=True), note("launch morning, 28 January 1986", 15, INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 1.1))
        line("On launch morning, the air was thirty-six degrees.", FadeOut(VGroup(bars, bt)), FadeIn(th),
             run_time=0.9)
        self.vo_wait()
        g2 = cup(1.0).move_to(P(-0.95, 1.0))
        flat = Ellipse(width=0.95, height=0.36, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0.95, 1.0))
        fl = note("stays squashed", 14, BLUE_INK).next_to(flat, DOWN, buff=0.15)
        line("At the hearing, Feynman squeezed the rubber, chilled it in ice water, and let go. [pause] It stayed "
             "squashed.", FadeOut(th), FadeIn(g2), run_time=0.9)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(flat), FadeIn(fl), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Feynman's Ice Water Test", 18, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 0.6)).set_z_index(6)
        line("The full story is on the channel.", FadeOut(VGroup(g2, flat, fl)), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)


class IceWaterThumbBold(Scene):
    """Still, v4 for mobile feeds: manim -qh -s episodes/I043_ice_water_oring.py IceWaterThumbBold
    Same paper-and-ink style, but heavier lines, higher contrast and only three words: 36°F, ICE WATER."""

    def construct(self):
        DARK = "#24180e"
        RED = "#a3200f"
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        frame.set_stroke(DARK, width=5)
        self.add(paper, frame)
        # thick, smooth exhaust trail
        st = shuttle_stack().scale(0.92)
        st.set_stroke(DARK, width=5)
        st.parts["joints"].set_stroke(DARK, width=4)
        st.rotate(-0.42).move_to(P(-1.75, 1.05))
        base = st.get_bottom() + LEFT * 0.5 + UP * 0.22
        trail = plume_curves(np.linspace(-7.2, -2.4, 16), -4.3, base, n_ctrl=(P(-5.2, -1.8), P(-3.0, -0.5)),
                             cols=(DARK, SEPIA, FADED))
        for c in trail:
            c.set_stroke(width=c.get_stroke_width() * 2.6, opacity=min(1, c.get_stroke_opacity() * 1.25))
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=FLAME, fill_opacity=0.25).move_to(base)
                        for r in (0.6, 0.4, 0.22)])
        self.add(trail, glow, st)
        # the failed joint, circled, and a magnifier: the O-ring sitting in ice water
        aft = st.parts["joints"][0]
        ring = Circle(radius=0.3, color=RED, stroke_width=10).move_to(aft.get_center())
        mag_c = P(-4.75, 1.55)
        mag = Circle(radius=1.55, fill_color=PAPER, fill_opacity=1, stroke_color=RED, stroke_width=14).move_to(mag_c)
        lnk = Line(ring.get_left(), mag.get_right() + DOWN * 0.35, color=RED, stroke_width=9)
        water = Intersection(Circle(radius=1.45).move_to(mag_c),
                             Rectangle(width=3.2, height=1.6).move_to(mag_c + DOWN * 0.8),
                             fill_color=ICE, fill_opacity=0.9, stroke_width=0)
        surf = Line(mag_c + P(-1.45, 0), mag_c + P(1.45, 0), color=BLUE_INK, stroke_width=5)
        oring = Annulus(inner_radius=0.55, outer_radius=0.92, fill_color=DARK, fill_opacity=1, stroke_width=0) \
            .stretch(0.62, 1).move_to(mag_c + DOWN * 0.15)
        cubes = VGroup(*[Square(0.42, fill_color=WHITE, fill_opacity=0.95, stroke_color=BLUE_INK, stroke_width=4)
                         .rotate(a).move_to(mag_c + P(x, y)) for x, y, a in [(-0.95, 0.15, 0.4), (0.95, 0.2, -0.3)]])
        self.add(lnk, ring, mag, water, surf, oring, cubes)
        # right: Feynman, then three words
        fe = cameo("plain", 0.7).move_to(P(1.6, 1.95))
        fe[0].set_stroke(DARK, width=7)
        temp = serif("36°F", 150, RED, bold=True)
        temp.scale_to_fit_width(3.55).next_to(fe, RIGHT, buff=0.3)
        w1 = VGroup(serif("ICE", 150, BLUE_INK, bold=True), serif("WATER", 150, DARK, bold=True)) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        w1.scale_to_fit_height(2.55).move_to(P(3.5, -1.15))
        if w1.width > 5.95:
            w1.scale_to_fit_width(5.95)
        w1.align_to(P(0.55, 0), LEFT)
        bar = Rectangle(width=w1.width, height=0.16, fill_color=RED, fill_opacity=1, stroke_width=0) \
            .next_to(w1, DOWN, buff=0.2)
        self.add(fe, temp, w1, bar)


class ORingThumb(Scene):
    """Still, v5 (owner's choice: back to the v3 style, no ice water): manim -qh -s episodes/I043_ice_water_oring.py ORingThumb
    Left: Challenger climbing on smooth exhaust curves; the lowest booster joint circled and magnified to show the
    O-rings; below, the 1985 bench test as smooth recovery curves. Right: Feynman's cameo and name, title, red hook."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        st = shuttle_stack().scale(0.62)
        st.rotate(-0.42).move_to(P(-1.55, 1.35))
        base = st.get_bottom() + LEFT * 0.35 + UP * 0.15
        trail = plume_curves(np.linspace(-6.9, -2.6, 34), -4.1, base, n_ctrl=(P(-5.0, -1.4), P(-3.0, -0.2)))
        glow = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=FLAME, fill_opacity=0.12).move_to(base)
                        for r in (0.42, 0.28, 0.16)])
        self.add(trail, glow, st)
        aft = st.parts["joints"][0]
        ring = Circle(radius=0.2, color=RED_INK, stroke_width=5).move_to(aft.get_center())
        mag_c = P(-4.75, 1.2)
        mag = Circle(radius=1.15, fill_color=PAPER, fill_opacity=1, stroke_color=RED_INK, stroke_width=5) \
            .move_to(mag_c)
        lnk = Line(ring.get_left(), mag.get_right() + DOWN * 0.25, color=RED_INK, stroke_width=3)
        mj = mini_joint(mag_c, S=0.4, gap_open=0.6)
        for r in mj[-2:]:
            r.set_fill(RED_INK)
        mj.scale_to_fit_height(1.75).move_to(mag_c)
        o_lab = serif("O-rings", 22, RED_INK, bold=True).next_to(mag, DOWN, buff=0.1)
        self.add(lnk, ring, mag, mj, o_lab)
        tag = VGroup(spaced("NASA · STS 51-L", 16, SEPIA), serif("Challenger", 30, INK, bold=True),
                     note("28 January 1986", 18, FADED)).arrange(DOWN, buff=0.06, aligned_edge=LEFT) \
            .move_to(P(-6.35, 3.05), aligned_edge=LEFT)
        self.add(tag)
        # the 1985 bench test as two smooth recovery curves (shape illustrative, times from the report)
        ax = Axes(x_range=[0, 10, 5], y_range=[0, 1.1, 1], x_length=3.0, y_length=1.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(-1.45, -2.45))
        warm = ax.plot(lambda t: 1 - np.exp(-t / 0.8), x_range=[0, 10], color=SEPIA, stroke_width=4)
        cold = ax.plot(lambda t: 0.45 * (1 - np.exp(-t / 9)), x_range=[0, 10], color=BLUE_INK, stroke_width=4)
        wl = note("75°F · 2.4 s", 16, SEPIA).next_to(ax.c2p(10, 1.0), DOWN, buff=0.1).align_to(ax.c2p(10, 0), RIGHT)
        cl = note("50°F · over 10 min", 16, BLUE_INK).next_to(ax.c2p(10, 0.32), UP, buff=0.12) \
            .align_to(ax.c2p(10, 0), RIGHT)
        al = note("O-ring recovery, 1985 test", 14, INK).next_to(ax, UP, buff=0.06).align_to(ax, LEFT)
        self.add(ax, warm, cold, wl, cl, al)

        fe = cameo("plain", 0.55).move_to([1.15, 2.45, 0])
        name = VGroup(serif("Richard", 40, INK, bold=True), serif("Feynman", 40, INK, bold=True),
                      serif("physicist · Challenger inquiry", 22, SEPIA, italic=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT).next_to(fe, RIGHT, buff=0.25)
        t1 = serif("The O-Ring", 74, INK, bold=True)
        t2 = serif("That Failed", 74, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook = VGroup(serif("53°F", 50, INK, bold=True), MathTex(r"\rightarrow", font_size=74, color=RED_INK),
                      serif("36°F", 50, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        subs = VGroup(serif("the coldest launch before → launch day", 27, INK, italic=True),
                      serif("a seal too cold to spring back", 27, SEPIA, italic=True),
                      serif("Space Shuttle Challenger, 1986", 25, FADED, italic=True)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.26, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.24, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.9))
        block.move_to([3.4, -0.85, 0]).align_to(np.array([0.55, 0, 0]), LEFT)
        self.add(block, fe, name)


class ORingHook(ShortScene):
    """Short hook (~25 s) for the full episode.
    Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I043_ice_water_oring.py ORingHook"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            t = sub(text)
            new = VGroup(*[serif(l, 20, INK, italic=True) for l in wrap_lines(t, 24)]).arrange(DOWN, buff=0.07)
            if new.width > 3.8:
                new.scale_to_fit_width(3.8)
            new.move_to([0, -1.75, 0])
            if new.get_top()[1] > -1.2:
                new.shift(DOWN * (new.get_top()[1] + 1.2))
            anim = FadeIn(new, shift=UP * 0.08) if caption[0] is None else \
                AnimationGroup(FadeOut(caption[0], run_time=0.25), FadeIn(new, shift=UP * 0.08), lag_ratio=0.5)
            caption[0] = new
            return anim

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        top = VGroup(spaced("NASA · STS 51-L", 13, SEPIA), serif("Challenger, 1986", 22, INK, bold=True)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.15))
        # 1: the ring
        ring = Annulus(inner_radius=1.05, outer_radius=1.3, fill_color=INK, fill_opacity=1, stroke_width=0) \
            .stretch(0.42, 1).move_to(P(0, 1.4))
        r_l = VGroup(serif("one rubber O-ring", 22, RED_INK, bold=True), note("about 7 mm thick", 16, INK)) \
            .arrange(DOWN, buff=0.06).next_to(ring, DOWN, buff=0.3)
        line("One ring of rubber, about seven millimetres thick.", FadeIn(top), GrowFromCenter(ring), run_time=1.0)
        self.play(FadeIn(r_l, shift=UP * 0.08), run_time=0.6)
        self.vo_wait()
        st = shuttle_stack().scale(0.68).move_to(P(-1.0, 1.15))
        hl = Circle(radius=0.2, color=RED_INK, stroke_width=4).move_to(st.parts["joints"][0].get_center())
        s_l = VGroup(serif("rubber seals", 19, RED_INK, bold=True), note("in every joint", 16, INK), note("of the boosters", 16, INK)) \
            .arrange(DOWN, buff=0.04).move_to(P(1.15, 1.15))
        line("Rings like this sealed every joint of the rocket boosters.",
             FadeOut(r_l), ring.animate.scale(0.18).move_to(hl.get_center()), FadeIn(st), run_time=1.0)
        self.play(Create(hl), FadeIn(s_l), FadeOut(ring), run_time=0.7)
        self.vo_wait()
        # 2: the cold
        t36 = serif("36°F", 96, RED_INK, bold=True).move_to(P(0, 1.65))
        t53 = VGroup(note("the coldest launch before:", 16, INK), serif("53°F", 30, INK, bold=True)) \
            .arrange(RIGHT, buff=0.12).next_to(t36, DOWN, buff=0.3)
        line("On launch morning, it was thirty-six degrees. [pause] The coldest launch before had been fifty-three.",
             FadeOut(VGroup(st, hl, s_l)), FadeIn(t36, scale=1.15), run_time=0.9)
        self.wait(max(0.3, rest() - 2.4))
        self.play(FadeIn(t53, shift=UP * 0.08), run_time=0.6)
        self.vo_wait()
        # 3: the question
        fe = cameo("plain", 0.7).move_to(P(-0.7, 1.4))
        q = serif("?", 110, RED_INK, bold=True).move_to(P(1.05, 1.4))
        fe_l = serif("Richard Feynman", 20, INK, bold=True).next_to(fe, DOWN, buff=0.15).shift(RIGHT * 0.75)
        line("Why did a few degrees matter? [pause] Richard Feynman found out.",
             FadeOut(VGroup(t36, t53)), FadeIn(fe), FadeIn(fe_l), run_time=0.9)
        self.play(FadeIn(q, scale=1.3), run_time=0.5)
        self.vo_wait()
        full = ink_card(VGroup(note("full video on the channel", 15, SEPIA),
                               serif("The O-Ring That Failed", 22, INK, bold=True)).arrange(DOWN, buff=0.08),
                        pad=0.2).move_to(P(0, 1.3))
        line("The full story is on the channel.", FadeOut(VGroup(fe, fe_l, q)), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 24, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.75))
        self.play(FadeOut(caption[0]), FadeIn(chan), run_time=0.6)
        self.wait(2.0)
