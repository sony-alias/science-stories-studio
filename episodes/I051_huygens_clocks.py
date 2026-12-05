"""I051 Huygens' Clocks, a Science Stories episode.

After S. Strogatz, Sync: The Emerging Science of Spontaneous Order (2003).
Script and sources: episodes/I051_script.md

Render:  manim -qh --frame_rate 30 episodes/I051_huygens_clocks.py HuygensClocks
Then:    scripts/finish_video.sh media/videos/I051_huygens_clocks/1080p30/HuygensClocks.mp4 out/I051_huygens_clocks.mp4
Thumb:   manim -qh -s episodes/I051_huygens_clocks.py Thumbnail
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I051_huygens_clocks.py HuygensShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers
from scipy.integrate import solve_ivp  # noqa: E402

PRONOUNCE.update({
    "Huygens'": "hˈaɪɡənz",
    "Huygens": "hˈaɪɡənz",
    "Christiaan": "kɹˈɪstiən",
    "Pantaleone": "pæntəliˈoʊni",
    "Strogatz's": "stɹˈoʊɡæts",
    "Strogatz": "stɹˈoʊɡæts",
})


# ---------- a simple model, computed and asserted, so the pictures cannot disagree with it ----------
# Two self-sustained pendulums (van der Pol drive standing in for the escapement), small angles, hanging from one
# support of mass M that can move sideways against a spring K and a damper C. Units: pendulum mass and length 1,
# natural frequency 1, so one swing (a full period) takes 2*pi model time units. Clock 2 runs 0.2 % fast.
# This is an illustration of coupling through a moving support, not a reconstruction of Huygens' clocks.
M_B, K_B, C_B, MU, AMP_A, DW = 40.0, 20.0, 10.0, 0.02, 0.15, 0.002
T_END = 1500.0
SWING = 2 * np.pi


def clocks_model(phase0, T=T_END):
    def f(t, y):
        t1, t2, x, v1, v2, vx = y
        r1 = -t1 + MU * (1 - t1 ** 2 / AMP_A ** 2) * v1
        r2 = -(1 + DW) ** 2 * t2 + MU * (1 - t2 ** 2 / AMP_A ** 2) * v2
        xa = (-(r1 + r2) - C_B * vx - K_B * x) / M_B
        return [v1, v2, vx, r1 - xa, r2 - xa, xa]

    a0 = 2 * AMP_A
    y0 = [a0, a0 * np.cos(phase0), 0, 0, a0 * np.sin(phase0), 0]
    return solve_ivp(f, [0, T], y0, max_step=0.1, dense_output=True, rtol=1e-8, atol=1e-10).sol


def phase_gap(sol, ts):
    y = sol(ts)
    p1 = np.unwrap(np.arctan2(-y[3], y[0]))
    p2 = np.unwrap(np.arctan2(-y[4], y[1]))
    return np.degrees(np.abs(np.angle(np.exp(1j * (p1 - p2)))))


STARTS = [0.15, 0.6, 1.2, 2.0, 2.7]                 # starting gaps of about 9, 34, 69, 115 and 155 degrees
RUNS = [clocks_model(p) for p in STARTS]
TS = np.linspace(0, T_END, 3000)
GAPS = [phase_gap(s, TS) for s in RUNS]
for g in GAPS:                                     # from every start, the gap settles near 180 degrees
    assert abs(g[-300:].mean() - 180) < 4 and g[-300:].std() < 0.5, g[-300:].mean()
N_PLOT = int(np.searchsorted(TS, 120 * SWING))
KNOCK = RUNS[2]                                    # the run used for "knock one out of step"
assert GAPS[2][0] < 75 and GAPS[2][TS.searchsorted(300)] > 170
_late = KNOCK(np.linspace(1300, 1500, 2000))
assert np.abs(_late[2]).max() < 0.2 * np.abs(KNOCK(np.linspace(0, 60, 600))[2]).max()   # the beam all but stops
X_SCALE = 0.16 / np.abs(KNOCK(np.linspace(0, 60, 600))[2]).max()                         # beam motion exaggerated


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


# ---------- drawings ----------
def chair(scale=1.0):
    """A plain side-view chair, back on the left."""
    s = INK
    back = Line(P(0, 0), P(0, -2.3), color=s, stroke_width=4)
    seat = Line(P(0, -1.35), P(0.9, -1.35), color=s, stroke_width=4)
    leg = Line(P(0.9, -1.35), P(0.9, -2.3), color=s, stroke_width=4)
    rail = Line(P(0, -0.35), P(0, -1.0), color=SEPIA, stroke_width=2).shift(RIGHT * 0.12)
    return VGroup(back, seat, leg, rail).scale(scale, about_point=P(0, 0))


def clock_case(w=1.15, h=2.1):
    box = Rectangle(width=w, height=h, stroke_color=INK, stroke_width=3, fill_color=PAPER_DARK, fill_opacity=1)
    win = Rectangle(width=w - 0.22, height=h - 1.0, stroke_color=SEPIA, stroke_width=1.5, fill_color=PAPER,
                    fill_opacity=1).move_to(box.get_bottom() + UP * ((h - 1.0) / 2 + 0.12))
    dial = Circle(radius=0.3, stroke_color=INK, stroke_width=2, fill_color=PAPER, fill_opacity=1) \
        .move_to(box.get_top() + DOWN * 0.42)
    hands = VGroup(Line(dial.get_center(), dial.get_center() + UP * 0.2, color=INK, stroke_width=2),
                   Line(dial.get_center(), dial.get_center() + RIGHT * 0.14, color=INK, stroke_width=2))
    hook = Line(box.get_top(), box.get_top() + UP * 0.18, color=INK, stroke_width=3)
    return VGroup(box, win, dial, hands, hook)


class Rig:
    """Two clocks hanging from one beam that rests on two chairs. Driven by a model solution and a tracker."""

    def __init__(self, center=P(0, 0), scale=1.0, sep=2.2, chairs=True):
        self.scale = scale
        self.beam = Rectangle(width=5.6, height=0.2, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                              fill_opacity=0.85)
        grain = VGroup(*[Line(P(-2.7 + 0.5 * i, 0.04), P(-2.45 + 0.5 * i, 0.03), color=PAPER_DARK, stroke_width=1)
                         for i in range(11)])
        self.beam = VGroup(self.beam, grain)
        self.cases = VGroup(*[clock_case().next_to(self.beam, DOWN, buff=0.0).shift(RIGHT * sx * sep / 2 + DOWN * 0.18)
                              for sx in (-1, 1)])
        self.L = 1.0
        self.pivots0 = [c[2].get_center() + DOWN * 0.38 for c in self.cases]
        self.chairs = VGroup()
        if chairs:
            self.chairs = VGroup(chair(1.2).move_to(self.beam.get_left() + RIGHT * 0.25, aligned_edge=UP + LEFT)
                                 .shift(DOWN * 0.1),
                                 chair(1.2).flip(UP).move_to(self.beam.get_right() + LEFT * 0.25, aligned_edge=UP + RIGHT)
                                 .shift(DOWN * 0.1))
        self.body = VGroup(self.beam, self.cases)
        self.all = VGroup(self.chairs, self.body)
        self.all.scale(scale, about_point=ORIGIN).shift(center)
        self.pivots0 = [p * scale + center for p in self.pivots0]
        self.L *= scale
        self.origin = self.body.get_center().copy()
        self.sol = None
        self.t = ValueTracker(0)
        self.clock_colors = (INK, RED_INK)

    def state(self):
        return self.sol(self.t.get_value())

    def pendulums(self):
        def draw():
            y = self.state()
            dx = y[2] * X_SCALE * self.scale
            grp = VGroup()
            for i, th in enumerate(y[:2]):
                piv = self.pivots0[i] + RIGHT * dx
                bob = piv + self.L * np.array([np.sin(th), -np.cos(th), 0])
                grp.add(Line(piv, bob, color=INK, stroke_width=2.5 * self.scale + 0.5),
                        Circle(radius=0.13 * self.scale, color=self.clock_colors[i], fill_color=self.clock_colors[i],
                               fill_opacity=1, stroke_width=1).move_to(bob),
                        Dot(piv, radius=0.03 * self.scale, color=INK))
            return grp
        return always_redraw(draw)

    def attach(self, sol, t0=0.0):
        self.sol = sol
        self.t.set_value(t0)
        self.body.clear_updaters()

        def follow(m):
            dx = self.state()[2] * X_SCALE * self.scale
            m.move_to(self.origin + RIGHT * dx)
        self.body.add_updater(follow)


def ship(scale=1.0):
    hull = Polygon(P(-1.0, 0), P(1.0, 0), P(0.75, -0.4), P(-0.8, -0.4), stroke_color=INK, stroke_width=2,
                   fill_color=SEPIA, fill_opacity=0.8)
    mast = Line(P(0, 0), P(0, 1.3), color=INK, stroke_width=2)
    s1 = Polygon(P(0.05, 1.2), P(0.75, 0.2), P(0.05, 0.2), stroke_color=INK, stroke_width=1.5, fill_color=PAPER,
                 fill_opacity=1)
    s2 = Polygon(P(-0.05, 1.0), P(-0.6, 0.25), P(-0.05, 0.25), stroke_color=INK, stroke_width=1.5, fill_color=PAPER,
                 fill_opacity=1)
    waves = VGroup(*[FunctionGraph(lambda x: 0.05 * np.sin(5 * x), x_range=[-1.4, 1.4], color=BLUE_INK,
                                   stroke_width=1.5).shift(DOWN * (0.42 + 0.12 * k)) for k in range(2)])
    return VGroup(hull, mast, s1, s2, waves).scale(scale)


def metronome(scale=1.0):
    body = Polygon(P(-0.38, 0), P(0.38, 0), P(0.16, 1.4), P(-0.16, 1.4), stroke_color=INK, stroke_width=2.5,
                   fill_color=PAPER_DARK, fill_opacity=1)
    face = Polygon(P(-0.24, 0.12), P(0.24, 0.12), P(0.1, 1.25), P(-0.1, 1.25), stroke_color=SEPIA, stroke_width=1,
                   fill_color=PAPER, fill_opacity=1)
    return VGroup(body, face).scale(scale)


def huygens_cameo(scale):
    return cameo("wig", scale)


class HuygensClocks(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)

        caption = [None]

        def say(text):
            self.vo(text)
            lines = wrap_two(text) if NARRATE else [text]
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

        def line(text, *anims, run_time=0.8, **kw):
            self.play(say(text), *anims, run_time=run_time, **kw)

        def run_model(rig, seconds, speed=4.0):
            t0 = rig.t.get_value()
            self.play(rig.t.animate.set_value(t0 + speed * seconds), run_time=seconds, rate_func=linear)

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Huygens' Clocks", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("two clocks, one beam, and an odd sympathy", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after S. Strogatz, Sync: The Emerging Science of Spontaneous Order (2003)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. Huygens' clocks.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= The Hague, 1665 =================
        place = spaced("The Hague · February 1665", 18, SEPIA).move_to(P(0, 3.05))
        hy = huygens_cameo(0.95).move_to(P(-3.6, 0.6))
        hy_l = VGroup(serif("Christiaan Huygens", 26, INK), note("Dutch mathematician and physicist", 15)) \
            .arrange(DOWN, buff=0.05).next_to(hy, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(hy_l, DOWN, buff=0.08)
        room = VGroup(
            Rectangle(width=2.2, height=2.6, stroke_color=INK, stroke_width=2.5, fill_color=PAPER_DARK, fill_opacity=0.6),
            Line(P(0, 1.3), P(0, -1.3), color=INK, stroke_width=2), Line(P(-1.1, 0), P(1.1, 0), color=INK, stroke_width=2),
        ).move_to(P(2.6, 0.8))
        room_l = note("kept to his room for a few days by illness", 16, INK).next_to(room, DOWN, buff=0.2)
        line("The Hague, February 1665. Christiaan Huygens is stuck in his room, kept there by an illness for a few "
             "days.", FadeIn(place), FadeIn(hy), FadeIn(hy_l), FadeIn(sil_n), run_time=1.2)
        self.play(Create(room), FadeIn(room_l), run_time=1.0)
        self.vo_wait()

        # pendulum clock, longitude
        tl = NumberLine(x_range=[1655, 1667, 1], length=6.0, color=INK, include_numbers=False,
                        stroke_width=2).move_to(P(2.4, 1.6))
        y57 = VGroup(Dot(tl.n2p(1657), color=RED_INK), serif("1657", 18, RED_INK).next_to(tl.n2p(1657), DOWN, 0.15),
                     note("his first pendulum clock", 15, INK).next_to(tl.n2p(1657), UP, 0.2))
        y65 = VGroup(Dot(tl.n2p(1665), color=INK), serif("1665", 18, INK).next_to(tl.n2p(1665), DOWN, 0.15),
                     note("two clocks for the sea", 15, INK).next_to(tl.n2p(1665), UP, 0.2))
        sh = ship(0.8).move_to(P(2.4, -0.7))
        lon = note("the goal: a clock steady enough to find longitude at sea", 16, INK).next_to(sh, DOWN, buff=0.35)
        line("Eight years earlier, he had built the first pendulum clock. Now he is testing two new ones, made for the "
             "hardest problem of his age: finding longitude at sea.", FadeOut(VGroup(room, room_l)), Create(tl),
             FadeIn(y57), run_time=1.2)
        self.play(FadeIn(y65), run_time=0.8)
        self.play(FadeIn(sh, shift=RIGHT * 0.3), FadeIn(lon), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(place, hy, hy_l, sil_n, tl, y57, y65, sh, lon)), run_time=0.8)

        # ================= the rig =================
        rig = Rig(center=P(0, 1.95), scale=1.25)
        rig.attach(KNOCK, 1400.0)
        pends = rig.pendulums()
        tag = note("set-up sketched from his description · not to scale", 13).move_to(P(4.6, -2.6))
        gap_l = DoubleArrow(rig.cases[0].get_right() + DOWN * 0.3, rig.cases[1].get_left() + DOWN * 0.3, buff=0.05,
                            color=SEPIA, stroke_width=2, tip_length=0.12)
        apart = note("a foot or two apart", 16, SEPIA).move_to(P(0, 3.05))
        chairs_l = note("a wooden beam resting on two chairs", 16, SEPIA).next_to(rig.chairs[1], RIGHT, buff=0.15) \
            .shift(UP * 0.6)
        if chairs_l.get_right()[0] > 6.6:
            chairs_l.next_to(rig.chairs[1], DOWN, buff=0.05).shift(LEFT * 1.0)
        line("The two clocks hang side by side, a foot or two apart, from a wooden beam resting on two chairs.",
             FadeIn(rig.chairs), FadeIn(rig.beam), run_time=1.0)
        self.play(FadeIn(rig.cases), FadeIn(gap_l), FadeIn(pends), FadeIn(apart), FadeIn(tag), run_time=1.0)
        self.vo_wait()

        # the mirror dance
        mirror = DashedLine(P(0, 2.45), P(0, -1.6), color=RED_INK, stroke_width=2, dash_length=0.12)
        opp = note("always opposite: together, then apart", 18, RED_INK).move_to(P(0, 3.05))
        line("With nothing to do but watch, he notices something odd. The two pendulums always swing in opposite "
             "directions. Toward each other, then apart. Like a mirror.", FadeOut(apart), FadeOut(gap_l), run_time=0.6)
        run_model(rig, 3.0)
        self.play(FadeIn(mirror), FadeIn(opp), rig.t.animate.increment_value(4.0), run_time=1.0, rate_func=linear)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time))

        # the knock
        rig.attach(KNOCK, 0.0)
        knock = stamp(r"\text{knocked out of step}", size=30).move_to(P(-3.9, 2.95))
        line("He knocks one out of step. Within half an hour, they are back in the mirror dance.",
             FadeOut(opp), FadeIn(knock, scale=1.2), run_time=0.6)
        run_model(rig, 3.4)
        later = ink_card(serif("within half an hour", 22, INK), pad=0.15).move_to(P(3.9, 2.95))
        self.play(FadeOut(knock), FadeIn(later), run_time=0.5)
        rig.t.set_value(1400.0)
        run_model(rig, max(1.5, self._vo_end - self.renderer.time))

        # sympathy
        sym = serif("sympathy", 64, RED_INK, italic=True).move_to(P(0, 3.0))
        sym_bg = BackgroundRectangle(sym, color=PAPER, fill_opacity=0.9, buff=0.1)
        line("He called it a sympathy of the clocks. And he wanted to know what carried it.",
             FadeOut(later), FadeOut(mirror), FadeIn(sym_bg), Write(sym), run_time=1.2)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time))

        # first guess: air
        airs = VGroup(*[FunctionGraph(lambda x, k=k: 0.08 * np.sin(4 * x + k), x_range=[-0.8, 0.8], color=BLUE_INK,
                                      stroke_width=2).move_to(P(0, rig.pivots0[0][1] - 0.35 - 0.3 * k)) for k in range(4)])
        air_l = note("air stirred by the swings?", 18, BLUE_INK).move_to(P(0, 3.05))
        line("The obvious answer: air. Each swinging pendulum stirs the air, and perhaps the air pushes the other one. "
             "That was his first guess.", FadeOut(VGroup(sym, sym_bg)), FadeIn(airs), FadeIn(air_l), run_time=1.0)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time - 1.2))
        cross = VGroup(Line(P(-0.9, 0.7), P(0.9, -0.8), color=RED_INK, stroke_width=6),
                       Line(P(-0.9, -0.8), P(0.9, 0.7), color=RED_INK, stroke_width=6)).move_to(airs)
        self.play(Create(cross), rig.t.animate.increment_value(4.0), run_time=1.0, rate_func=linear)
        self.vo_wait()

        # the beam
        glow = SurroundingRectangle(rig.beam, color=RED_INK, buff=0.08, stroke_width=3)
        beam_l = note("“imperceptible movements” of the shared support", 18, RED_INK).move_to(P(0, 3.05))
        line("But he settled on something else: tiny movements of the beam itself, too small to see.",
             FadeOut(VGroup(airs, cross, air_l)), FadeIn(beam_l), Create(glow), rig.t.animate.increment_value(3.2),
             run_time=0.8, rate_func=linear)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time))
        self.play(clear(), FadeOut(VGroup(glow, beam_l, tag, rig.all)), FadeOut(pends), run_time=0.8)
        rig.body.clear_updaters()
        self.remove(pends)

        # ================= the mechanism =================
        head = spaced("How a beam can carry a message", 18, SEPIA).move_to(P(0, 3.05))
        # one pendulum on a free support: displacement of the support is opposite to the bob's
        sup0 = P(-3.4, 1.6)
        amp = ValueTracker(0.0)

        def one_pend():
            th = 0.42 * np.sin(amp.get_value())
            dx = -0.22 * np.sin(amp.get_value())
            beam = Rectangle(width=2.4, height=0.18, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                             fill_opacity=0.85).move_to(sup0 + RIGHT * dx)
            piv = sup0 + RIGHT * dx + DOWN * 0.09
            bob = piv + 1.7 * np.array([np.sin(th), -np.cos(th), 0])
            rollers = VGroup(*[Circle(radius=0.1, color=INK, stroke_width=1.5).move_to(sup0 + RIGHT * (dx + s) + UP * 0.19)
                               for s in (-0.9, 0.9)])
            rail = Line(sup0 + LEFT * 1.6 + UP * 0.3, sup0 + RIGHT * 1.6 + UP * 0.3, color=INK, stroke_width=2)
            push = Arrow(sup0 + RIGHT * dx + UP * 0.55, sup0 + RIGHT * (dx - 0.8 * np.sign(th + 1e-9) * min(1, abs(th) / 0.3))
                         + UP * 0.55, buff=0, color=RED_INK, stroke_width=4, max_tip_length_to_length_ratio=0.35)
            g = VGroup(rail, rollers, beam, Line(piv, bob, color=INK, stroke_width=2.5),
                       Circle(radius=0.14, color=INK, fill_color=INK, fill_opacity=1).move_to(bob))
            if abs(th) > 0.08:
                g.add(push)
            return g

        p1 = always_redraw(one_pend)
        p1_l = note("bob swings one way, the support moves the other (exaggerated)", 15, INK) \
            .move_to(P(-3.4, -1.15))
        line("Here is how that works. When a pendulum swings one way, it pushes its support a little the other way.",
             FadeIn(head), FadeIn(p1), FadeIn(p1_l), run_time=0.8)
        self.play(amp.animate.set_value(3 * TAU), run_time=max(2.0, self._vo_end - self.renderer.time),
                  rate_func=linear)

        # two pendulums on one beam
        sup2 = P(3.0, 1.6)
        ph = ValueTracker(0.0)          # phase of clock 1
        lag = ValueTracker(PI / 2)      # how far clock 2 lags behind

        def two_pend():
            a1 = 0.38 * np.sin(ph.get_value())
            a2 = 0.38 * np.sin(ph.get_value() - lag.get_value())
            net = -(np.sin(ph.get_value()) + np.sin(ph.get_value() - lag.get_value())) / 2
            dx = 0.22 * net
            beam = Rectangle(width=3.4, height=0.18, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                             fill_opacity=0.85).move_to(sup2 + RIGHT * dx)
            g = VGroup(beam)
            for sx, th, col in ((-0.8, a1, INK), (0.8, a2, RED_INK)):
                piv = sup2 + RIGHT * (dx + sx) + DOWN * 0.09
                bob = piv + 1.6 * np.array([np.sin(th), -np.cos(th), 0])
                g.add(Line(piv, bob, color=INK, stroke_width=2.5),
                      Circle(radius=0.14, color=col, fill_color=col, fill_opacity=1).move_to(bob))
            if abs(net) > 0.15:
                g.add(Arrow(sup2 + UP * 0.6 + RIGHT * dx, sup2 + UP * 0.6 + RIGHT * (dx + 1.0 * net), buff=0,
                            color=RED_INK, stroke_width=4, max_tip_length_to_length_ratio=0.35))
            return g

        p2 = always_redraw(two_pend)
        state = always_redraw(lambda: note(
            "in opposite step: the pushes cancel, the beam stays still" if abs(lag.get_value() - PI) < 0.05
            else "out of step: the pushes add, the beam wobbles", 15, RED_INK if abs(lag.get_value() - PI) >= 0.05
            else INK).move_to(P(3.0, -1.15)))
        line("Both clocks hang from the same beam. So each pendulum is gently shaking the other one's support.",
             FadeIn(p2), ph.animate.set_value(1.5 * TAU), amp.animate.increment_value(1.5 * TAU), run_time=3.0,
             rate_func=linear)
        self.play(ph.animate.increment_value(1.5 * TAU), amp.animate.increment_value(1.5 * TAU),
                  run_time=max(1.0, self._vo_end - self.renderer.time), rate_func=linear)
        line("If the two swing in opposite directions, their pushes cancel, and the beam can stay still.",
             FadeOut(VGroup(p1, p1_l)), run_time=0.5)
        self.play(lag.animate.set_value(PI), ph.animate.increment_value(0.5 * TAU), run_time=1.0, rate_func=linear)
        self.add(state)
        self.play(ph.animate.increment_value(2 * TAU), run_time=max(1.5, self._vo_end - self.renderer.time),
                  rate_func=linear)
        line("If they are out of step, the beam wobbles, and the wobble nudges the timing of each pendulum, swing "
             "after swing.", lag.animate.set_value(PI / 3), ph.animate.increment_value(0.4 * TAU), run_time=1.0,
             rate_func=linear)
        self.play(ph.animate.increment_value(3 * TAU), run_time=max(1.5, self._vo_end - self.renderer.time),
                  rate_func=linear)
        self.play(clear(), FadeOut(VGroup(head, p2, state)), run_time=0.7)

        # ================= the model: the gap settles =================
        head2 = spaced("A simple model", 18, SEPIA).move_to(P(0, 3.05))
        rig2 = Rig(center=P(-3.75, 1.3), scale=0.62, sep=2.2)
        rig2.attach(RUNS[1], 0.0)
        pends2 = rig2.pendulums()
        ax = Axes(x_range=[0, 120, 30], y_range=[0, 180, 45], x_length=6.0, y_length=3.8, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(2.9, 0.2))
        ylab = VGroup(*[note(f"{v}°", 13, INK).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 90, 180)])
        xlab = VGroup(*[note(f"{v}", 13, INK).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 30, 60, 90, 120)])
        xn = note("swings", 14, INK).next_to(ax.c2p(60, 0), DOWN, buff=0.4)
        yn = note("gap between the two swings", 14, INK).rotate(PI / 2).next_to(ax, LEFT, buff=0.55)
        ref = DashedLine(ax.c2p(0, 180), ax.c2p(120, 180), color=RED_INK, stroke_width=1.5, dash_length=0.1)
        ref_l = note("exactly opposite", 13, RED_INK).next_to(ax.c2p(120, 180), UP, buff=0.08).shift(LEFT * 0.6)
        mn = note("model, not data: two driven pendulums on a beam that soaks up energy · beam motion exaggerated · one clock 0.2% fast", 13).move_to(P(0, -2.55))
        prog = ValueTracker(0.001)
        cols = [SEPIA, INK, RED_INK, BLUE_INK, FADED]

        def curves():
            g = VGroup()
            n = max(2, int(prog.get_value() * N_PLOT))
            for k, gp in enumerate(GAPS):
                pts = [ax.c2p(TS[i] / SWING, gp[i]) for i in range(0, n, 6)]
                if len(pts) >= 2:
                    g.add(VMobject(stroke_color=cols[k], stroke_width=2.2).set_points_as_corners(pts))
            return g

        cv = always_redraw(curves)
        line("Watch the gap between the two swings, measured as an angle. In a simple model of two clocks on a beam "
             "that soaks up energy, the gap wanders, then settles at one hundred and eighty degrees: exactly opposite.",
             FadeIn(head2), FadeIn(rig2.all), FadeIn(pends2), FadeIn(ax), FadeIn(ylab), FadeIn(xlab), FadeIn(xn),
             FadeIn(yn), FadeIn(mn), run_time=1.0)
        self.add(cv)
        dur = max(4.0, self._vo_end - self.renderer.time - 1.2)
        self.play(prog.animate.set_value(1.0), rig2.t.animate.set_value(T_END - 60), run_time=dur, rate_func=linear)
        self.play(Create(ref), FadeIn(ref_l), rig2.t.animate.increment_value(4.0), run_time=1.0, rate_func=linear)
        self.vo_wait()
        cv.clear_updaters()
        rig2.body.clear_updaters()
        pends2.clear_updaters()
        self.play(clear(), FadeOut(VGroup(head2, rig2.all, pends2, ax, ylab, xlab, xn, yn, ref, ref_l, mn, cv)),
                  run_time=0.8)

        # ================= 2002: Georgia Tech =================
        place3 = spaced("Georgia Tech · 2002", 18, SEPIA).move_to(P(0, 3.05))
        track = Line(P(-2.8, -0.9), P(2.8, -0.9), color=INK, stroke_width=3)
        cart = VGroup(Rectangle(width=4.0, height=0.35, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                                fill_opacity=1).move_to(P(0, -0.55)),
                      *[Circle(radius=0.14, color=INK, stroke_width=2).move_to(P(s, -0.78)) for s in (-1.5, 1.5)])
        posts = VGroup(*[Line(P(s, -0.38), P(s, 2.2), color=INK, stroke_width=3) for s in (-1.8, 1.8)])
        bar = Rectangle(width=4.0, height=0.18, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                        fill_opacity=0.85).move_to(P(0, 2.25))
        clocks = VGroup(*[clock_case(0.8, 1.7).next_to(bar, DOWN, buff=0.12).shift(RIGHT * s) for s in (-0.9, 0.9)])
        rig3 = VGroup(track, cart, posts, bar, clocks).scale(0.85).move_to(P(-3.2, 0.5))
        rig3_l = note("two clocks on a beam on a cart that slides on a track (sketch)", 14).next_to(rig3, DOWN, 0.2)
        cite = note("Bennett, Schatz, Rockwood & Wiesenfeld, Proc. R. Soc. A (2002)", 14, INK).move_to(P(3.0, 2.3))
        line("In 2002, physicists at Georgia Tech rebuilt the experiment, with two clocks on a beam that could slide "
             "on a cart.", FadeIn(place3), FadeIn(rig3), FadeIn(rig3_l), FadeIn(cite), run_time=1.0)
        self.vo_wait()
        heavy = ink_card(VGroup(serif("heavy beam and cart", 20, INK), note("weak coupling", 14),
                                serif("opposite swings", 22, RED_INK)).arrange(DOWN, buff=0.08), pad=0.18) \
            .move_to(P(3.0, 0.95))
        light = ink_card(VGroup(serif("lighter beam and cart", 20, INK), note("strong coupling", 14),
                                serif("the clocks can stop", 22, RED_INK)).arrange(DOWN, buff=0.08), pad=0.18) \
            .move_to(P(3.0, -0.75))
        line("With a heavy beam, the clocks fell into opposite swings, as Huygens saw. Made lighter, the coupling grew "
             "so strong that the clocks could stop altogether.", FadeIn(heavy, shift=LEFT * 0.2), run_time=0.8)
        self.wait(2.5)
        self.play(FadeIn(light, shift=LEFT * 0.2), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(place3, rig3, rig3_l, cite, heavy, light)), run_time=0.8)

        # ================= Sync =================
        book = ink_card(VGroup(serif("Sync", 40, INK, italic=True), note("Steven Strogatz, 2003", 16, INK))
                        .arrange(DOWN, buff=0.1), pad=0.3).move_to(P(-3.6, 0.6))
        rng = np.random.default_rng(1665)
        flies = VGroup(*[Dot(P(rng.uniform(0.6, 5.6), rng.uniform(-0.8, 2.4)), radius=0.07, color="#a87a12")
                         for _ in range(40)])
        fl_l = note("fireflies flashing together (illustration)", 14).move_to(P(3.1, -1.3))
        line("Huygens' sympathy turned out to be one example of something found far and wide: rhythms pulling each "
             "other into step. Steven Strogatz's book Sync follows it from fireflies to a wobbling London bridge.",
             FadeIn(book), FadeIn(flies.set_opacity(0.3)), FadeIn(fl_l), run_time=1.0)
        for _ in range(4):
            self.play(flies.animate.set_opacity(1.0), run_time=0.35)
            self.play(flies.animate.set_opacity(0.3), run_time=0.75)
        self.vo_wait()
        why = VGroup(serif("Anything that swings and shares a support", 28, INK),
                     serif("can pull its neighbours into step.", 28, INK)).arrange(DOWN, buff=0.12).move_to(P(0, 0.5))
        line("Why does it matter now? Anything that swings and shares a support can pull its neighbours into step, "
             "whether the designer wants it or not.", FadeOut(VGroup(book, flies, fl_l)), FadeIn(why), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(why), run_time=0.7)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        table = Line(P(-5.5, -1.6), P(5.5, -1.6), color=INK, stroke_width=3)
        cans = VGroup(*[VGroup(Circle(radius=0.35, stroke_color=INK, stroke_width=2.5, fill_color="#b9b2a2",
                                      fill_opacity=1), Circle(radius=0.12, color=FADED, stroke_width=1.5))
                        .move_to(P(s, -1.25)) for s in (-1.6, 1.6)])
        board = Rectangle(width=5.4, height=0.16, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                          fill_opacity=0.85).move_to(P(0, -0.82))
        mets = VGroup(*[metronome(1.0).next_to(board, UP, buff=0).shift(RIGHT * s) for s in (-1.3, 1.3)])
        labels = VGroup(note("light board", 15, INK).next_to(board, RIGHT, buff=0.15),
                        note("two empty cans, on their sides", 15, INK).next_to(cans[1], RIGHT, buff=0.3))
        line("Try it yourself. Put two metronomes on a light board, and rest the board on two empty drink cans, "
             "lying on their sides, so it can roll.", FadeIn(tiy), FadeIn(table), FadeIn(cans), FadeIn(board),
             FadeIn(mets), FadeIn(labels), run_time=1.2)
        self.vo_wait()

        mph = ValueTracker(0.0)
        mlag = ValueTracker(2.2)
        stack = VGroup(board, mets)
        base0 = stack.get_center().copy()

        def rods():
            g = VGroup()
            a1 = 0.45 * np.sin(mph.get_value())
            a2 = 0.45 * np.sin(mph.get_value() - mlag.get_value())
            for m, a in zip(mets, (a1, a2)):
                piv = m.get_bottom() + UP * 0.3
                tip = piv + 1.35 * np.array([-np.sin(a), np.cos(a), 0])
                g.add(Line(piv, tip, color=INK, stroke_width=3),
                      Square(0.16, color=RED_INK, fill_color=RED_INK, fill_opacity=1).move_to(piv + 0.95 * (tip - piv)))
            return g

        def roll(m):
            net = (np.sin(mph.get_value()) + np.sin(mph.get_value() - mlag.get_value())) / 2
            m.move_to(base0 + RIGHT * 0.12 * net)

        rd = always_redraw(rods)
        stack.add_updater(roll)
        sch = note("schematic, motion exaggerated", 13).move_to(P(4.9, -2.55))
        line("Set both to the same tempo, and start them out of step.", FadeIn(rd), FadeIn(sch), run_time=0.6)
        self.play(mph.animate.increment_value(3 * TAU), run_time=max(2.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        res = ink_card(VGroup(note("Pantaleone, Am. J. Phys. (2002)", 14, INK),
                              serif("in step within tens of seconds", 20, RED_INK)).arrange(DOWN, buff=0.06),
                       pad=0.15).move_to(P(-3.6, 2.2))
        line("In 2002, James Pantaleone tried exactly this. Within tens of seconds, the metronomes were ticking "
             "together.", FadeIn(res), mlag.animate.set_value(0.0), mph.animate.increment_value(2 * TAU),
             run_time=3.0, rate_func=linear)
        self.play(mph.animate.increment_value(3 * TAU), run_time=max(1.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        same = note("same direction, not opposite", 18, RED_INK).move_to(P(3.2, 2.2))
        line("But they swing in the same direction, not opposite like Huygens' clocks.", FadeIn(same),
             mph.animate.increment_value(0.6 * TAU), run_time=0.8, rate_func=linear)
        self.play(mph.animate.increment_value(2 * TAU), run_time=max(1.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        wet = VGroup(*[Line(P(x, -1.66), P(x + 0.5, -1.66), color=BLUE_INK, stroke_width=3) for x in
                       np.arange(-5.2, 5.2, 0.9)])
        wet_l = note("a wet table soaks up the board's motion", 15, BLUE_INK).move_to(P(0, -2.1))
        line("He found that opposite swings appeared only under special conditions, such as a wet table that soaks "
             "up the board's motion.", FadeOut(same), FadeIn(wet), FadeIn(wet_l), mph.animate.increment_value(0.6 * TAU),
             run_time=0.8, rate_func=linear)
        self.play(mph.animate.increment_value(1.5 * TAU), mlag.animate.set_value(PI), run_time=2.0, rate_func=linear)
        self.play(mph.animate.increment_value(2 * TAU), run_time=max(1.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        chal = ink_card(serif("Change the surface, the board or the tempo. Which way do yours choose?", 20, INK),
                        pad=0.18).move_to(P(0, 2.2))
        line("So here is your challenge. Change the surface, the board, or the tempo, and find out which way your "
             "metronomes choose.", FadeOut(res), FadeIn(chal), mph.animate.increment_value(0.6 * TAU), run_time=0.8,
             rate_func=linear)
        self.play(mph.animate.increment_value(3 * TAU), run_time=max(1.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        stack.clear_updaters()
        rd.clear_updaters()
        self.play(clear(), FadeOut(VGroup(tiy, table, cans, stack, rd, labels, sch, wet, wet_l, chal)), run_time=0.8)

        # ================= close =================
        rig4 = Rig(center=P(0, 2.05), scale=0.95)
        rig4.attach(KNOCK, 1400.0)
        pends4 = rig4.pendulums()
        last = serif("A man kept in his room, two clocks,", 28, INK)
        last2 = serif("and a beam that moved too little to see.", 28, INK)
        lastg = VGroup(last, last2).arrange(DOWN, buff=0.12).move_to(P(0, -1.95))
        line("A man kept in his room, two clocks, and a beam that moved too little to see.",
             FadeIn(rig4.all), FadeIn(pends4), FadeIn(lastg), run_time=1.2)
        run_model(rig4, max(1.5, self._vo_end - self.renderer.time + 1.0))
        rig4.body.clear_updaters()
        pends4.clear_updaters()
        self.play(clear(), FadeOut(VGroup(rig4.all, pends4, lastg)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after S. Strogatz, Sync (2003) · sources in the episode notes", 17),
                     note("facts checked against Huygens' 1665 letter (Oeuvres complètes, vol. 5), Bennett et al., "
                          "Proc. R. Soc. A (2002), Pantaleone, Am. J. Phys. (2002), and Physics World (2020)", 16),
                     note("silhouette stylised · set-ups sketched · pendulum plot from a simple model, not data · "
                          "Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


def strobe_pair(sol, t_end, center, scale=1.0, n=8, span=np.pi, gain=1.6, L=2.2, sep=2.7):
    """Two pendulums on one beam, drawn as a strobe: faint ghosts of the last `span` model time units, then the
    pendulums now (from the model solution; swing angles multiplied by `gain` so they read at thumbnail size)."""
    beam = Rectangle(width=sep + 1.9, height=0.2, stroke_color=INK, stroke_width=2.5, fill_color=SEPIA,
                     fill_opacity=0.9)
    g = VGroup(beam)
    pivs = [P(-sep / 2, -0.1), P(sep / 2, -0.1)]
    for piv in pivs:
        g.add(Circle(radius=0.3, stroke_color=INK, stroke_width=2.5, fill_color=PAPER, fill_opacity=1)
              .move_to(piv + DOWN * 0.32),
              Line(piv + DOWN * 0.32, piv + DOWN * 0.12, color=INK, stroke_width=2.5),
              Line(piv + DOWN * 0.32, piv + DOWN * 0.32 + RIGHT * 0.16, color=INK, stroke_width=2.5))
    for k, t in enumerate(np.linspace(t_end - span, t_end, n)):
        y = sol(t)
        a = 0.12 + 0.88 * (k / (n - 1)) ** 2
        for i, col in enumerate((INK, RED_INK)):
            th = gain * y[i]
            top = pivs[i] + DOWN * 0.62
            bob = top + L * np.array([np.sin(th), -np.cos(th), 0])
            g.add(Line(top, bob, color=INK, stroke_width=4 if k == n - 1 else 2.5, stroke_opacity=a),
                  Circle(radius=0.2, color=col, fill_color=col, fill_opacity=a, stroke_width=0).move_to(bob))
    return g.scale(scale).move_to(center)


def widest(sol, t0, t1):
    ts = np.linspace(t0, t1, 800)
    return ts[int(np.argmin(sol(ts)[0]))]       # clock 1 at its left-most (outward) point


class Thumbnail(Scene):
    """Still for the thumbnail, in the channel's style (picture of a change on the left, red hook, title block):
    manim -qh -s episodes/I051_huygens_clocks.py Thumbnail"""
    HOOK = "out of step → mirror"

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # left: just after the knock (the model's gap is about 69 degrees) -> red arrow -> half an hour later (180)
        t_b = widest(KNOCK, 6.0, 12.5)
        t_a = widest(KNOCK, 1400.0, 1406.3)
        gb = phase_gap(KNOCK, np.array([t_b]))[0]
        ga = phase_gap(KNOCK, np.array([t_a]))[0]
        assert 40 < gb < 100 and ga > 170, (gb, ga)
        before = strobe_pair(KNOCK, t_b, P(-4.95, 1.95), scale=0.56)
        after = strobe_pair(KNOCK, t_a, P(-1.95, -0.95), scale=0.86)
        mirror = DashedLine(after.get_top() + DOWN * 0.15, after.get_bottom() + UP * 0.05, color=RED_INK,
                            stroke_width=3, dash_length=0.14)
        b_l = serif("knocked out of step", 24, INK, italic=True).next_to(before, UP, buff=0.12)
        a_l = serif("half an hour later: a mirror", 24, BLUE_INK, italic=True).next_to(after, DOWN, buff=0.18)
        arrow = CurvedArrow(before.get_right() + RIGHT * 0.15 + UP * 0.5, after.get_top() + UP * 0.15 + RIGHT * 0.6,
                            angle=-PI / 3, color=RED_INK, stroke_width=7, tip_length=0.3)
        # right: title block
        t1 = serif("Huygens'", 74, INK, bold=True)
        t2 = serif("Clocks", 74, INK, bold=True)
        hook = serif(self.HOOK, 46, RED_INK, bold=True)
        s1 = serif("two clocks, one beam, a hidden link", 24, INK, italic=True)
        s2 = serif("what a sick man noticed", 24, SEPIA, italic=True)
        s3 = serif("The Hague, 1665", 22, FADED, italic=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.28,
                                                                                     aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.1))
        block.move_to([4.0, 0.15, 0]).align_to(np.array([1.3, 0, 0]), LEFT)
        self.add(before, b_l, arrow, mirror, after, a_l, block)


class ThumbnailNumbers(Thumbnail):
    """Alternative hook with the model's numbers: manim -qh -s episodes/I051_huygens_clocks.py ThumbnailNumbers"""
    HOOK = "69° → 180°"


class HuygensShort(ShortScene):
    """Vertical Short (about 45 s).
    Render:  manim -qh -r 1080,1920 --frame_rate 30 episodes/I051_huygens_clocks.py HuygensShort
    """

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text, 25)]).arrange(DOWN, buff=0.07)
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

        def run_model(rig, seconds, speed=4.0):
            t0 = rig.t.get_value()
            self.play(rig.t.animate.set_value(t0 + speed * seconds), run_time=seconds, rate_func=linear)

        rig = Rig(center=P(0, 1.95), scale=0.6, sep=2.2)
        rig.attach(KNOCK, 1400.0)
        pends = rig.pendulums()
        top = VGroup(serif("1665", 30, RED_INK, bold=True), note("Christiaan Huygens", 16, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        line("In 1665, Christiaan Huygens, kept in his room by illness, noticed that his two pendulum clocks always "
             "swung in opposite directions.", FadeIn(top), FadeIn(rig.all), FadeIn(pends), run_time=1.0)
        run_model(rig, max(1.0, self._vo_end - self.renderer.time))

        rig.attach(KNOCK, 0.0)
        kn = note("knocked out of step", 15, RED_INK).move_to(P(0, 2.95))
        line("He knocked one out of step. Within half an hour, they were back.", FadeOut(top), FadeIn(kn),
             run_time=0.5)
        run_model(rig, 2.0)
        hh = note("within half an hour", 15, RED_INK).move_to(P(0, 2.95))
        rig.t.set_value(1400.0)
        self.play(FadeOut(kn), FadeIn(hh), rig.t.animate.increment_value(2.0), run_time=0.5, rate_func=linear)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time))

        glow = SurroundingRectangle(rig.beam, color=RED_INK, buff=0.06, stroke_width=3)
        bl = note("one shared wooden beam", 15, RED_INK).move_to(P(0, 2.95))
        line("Both hung from the same wooden beam. Each swing gives the beam a tiny push, too small to see. And the beam "
             "pushes back on both clocks.",
             FadeOut(hh), FadeIn(bl), Create(glow), run_time=0.8)
        run_model(rig, max(0.5, self._vo_end - self.renderer.time))
        rig.body.clear_updaters()
        pends.clear_updaters()

        # metronomes on cans, in step
        table = Line(P(-2.0, -0.55), P(2.0, -0.55), color=INK, stroke_width=3)
        cans = VGroup(*[Circle(radius=0.2, stroke_color=INK, stroke_width=2, fill_color="#b9b2a2", fill_opacity=1)
                        .move_to(P(s, -0.35)) for s in (-1.0, 1.0)])
        board = Rectangle(width=3.2, height=0.1, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                          fill_opacity=0.85).move_to(P(0, -0.1))
        mets = VGroup(*[metronome(0.65).next_to(board, UP, buff=0).shift(RIGHT * s) for s in (-0.8, 0.8)])
        mph = ValueTracker(0.0)
        mlag = ValueTracker(2.0)

        def rods():
            g = VGroup()
            for m, a in zip(mets, (0.45 * np.sin(mph.get_value()), 0.45 * np.sin(mph.get_value() - mlag.get_value()))):
                piv = m.get_bottom() + UP * 0.2
                tip = piv + 0.9 * np.array([-np.sin(a), np.cos(a), 0])
                g.add(Line(piv, tip, color=INK, stroke_width=2.5),
                      Square(0.11, color=RED_INK, fill_color=RED_INK, fill_opacity=1).move_to(piv + 0.95 * (tip - piv)))
            return g

        rd = always_redraw(rods)
        ml = note("metronomes on a board on cans (schematic)", 12, INK).move_to(P(0, 2.95))
        line("Put two metronomes on a board resting on cans, and they fall into step too. But in the same direction.",
             FadeOut(VGroup(rig.all, pends, glow, bl)), FadeIn(VGroup(table, cans, board, mets, rd, ml)),
             run_time=0.8)
        self.play(mph.animate.increment_value(2 * TAU), run_time=2.0, rate_func=linear)
        self.play(mph.animate.increment_value(2 * TAU), mlag.animate.set_value(0.0), run_time=2.5, rate_func=linear)
        self.play(mph.animate.increment_value(2 * TAU), run_time=max(1.0, self._vo_end - self.renderer.time),
                  rate_func=linear)
        rd.clear_updaters()

        q = VGroup(serif("So why did Huygens'", 24, INK), serif("clocks choose opposite?", 24, INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 2.7))
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA), serif("Huygens' Clocks", 24, INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, 1.3))
        line("So why did Huygens' clocks choose opposite? The full story is on the channel.",
             FadeOut(VGroup(table, cans, board, mets, rd, ml)), FadeIn(q), run_time=1.0)
        self.play(FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
