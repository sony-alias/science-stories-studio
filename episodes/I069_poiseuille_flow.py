"""I069 Blood in the Veins: Poiseuille's Fourth Power, a Science Stories episode.

After Olivier Darrigol, Worlds of Flow: A History of Hydrodynamics from the Bernoullis to Prandtl (2005).
Script and sources: episodes/I069_script.md
The mercury gauge, the capillary rig, the vessels and the syringe are schematics. Every flow profile and every
ratio on screen is computed from the law itself: u(r) = u_max (1 - r^2/R^2), Q proportional to P D^4 / L.

Render:  manim -qh --frame_rate 30 episodes/I069_poiseuille_flow.py PoiseuilleFlow
Then:    scripts/finish_video.sh media/videos/I069_poiseuille_flow/1080p30/PoiseuilleFlow.mp4 out/I069_poiseuille_flow.mp4
Thumb:   manim -qh -s episodes/I069_poiseuille_flow.py PoiseuilleThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I069_poiseuille_flow.py PoiseuilleShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Poiseuille's": "pwɑːzˈɔɪz",
    "Poiseuille": "pwɑːzˈɔɪ",
    "Jean": "ʒˈɑːn",
    "Hagen-Poiseuille": "hˈɑːɡənpwɑːzˈɔɪ",
    "Gotthilf": "ɡˈɔthɪlf",
    "Hagenbach": "hˈɑːɡənbɑːx",
    "Hagen": "hˈɑːɡən",
    "Eduard": "ˈeɪduɑːɹt",
    "Neumann": "nˈɔɪmɑːn",
    "arterioles": "ɑːɹtˈɪɹioʊlz",
    "poise": "pwˈɑːz",
})

# ---------------- the law, checked ----------------
assert abs(2 ** 4 - 16) < 1e-12
assert abs(0.5 ** 4 - 1 / 16) < 1e-12
NARROW = 0.84                                  # 'about a sixth' narrower
assert abs(NARROW ** 4 - 0.5) < 0.01           # flow roughly halves
# Try it: a tube draining under its own weight falls at mean speed rho g r^2 / (8 mu)
assert abs((0.5 ** 2) - 0.25) < 1e-12 and abs(0.5 ** 2 * 0.5 ** 2 - 1 / 16) < 1e-12


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


WATER = "#b9cbc6"
WATER_DEEP = "#8fb0aa"
BLOOD = "#a2483a"
MERCURY = "#8d8f94"


class FlowTube(VGroup):
    """A straight tube drawn along x, centre c, length L, inner radius R. Particles move with the Poiseuille
    profile u(y) = vmax (1 - y^2/R^2) while self.on is 1."""

    def __init__(self, c=P(0, 0), L=8.0, R=0.8, n=40, vmax=1.6, fill=WATER, seed=3, wall=4, **kw):
        super().__init__(**kw)
        self.c, self.L, self.R, self.vmax = np.array(c, dtype=float), L, R, vmax
        self.on = ValueTracker(0.0)
        x0, x1 = self.c[0] - L / 2, self.c[0] + L / 2
        self.x0, self.x1 = x0, x1
        self.water = Rectangle(width=L, height=2 * R, fill_color=fill, fill_opacity=0.75, stroke_width=0).move_to(c)
        self.walls = VGroup(Line(P(x0, c[1] + R), P(x1, c[1] + R), color=INK, stroke_width=wall),
                            Line(P(x0, c[1] - R), P(x1, c[1] - R), color=INK, stroke_width=wall))
        rng = np.random.default_rng(seed)
        self.ph = list(rng.uniform(0, 1, n))
        self.yy = list(rng.uniform(-0.95, 0.95, n))
        self.dots = VGroup(*[Dot(radius=0.035, color=BLUE_INK) for _ in range(n)])
        for i, d in enumerate(self.dots):
            d.move_to(P(x0 + self.ph[i] * L, c[1] + self.yy[i] * R))
        self.dots.add_updater(self._move)
        self.add(self.water, self.dots, self.walls)

    def _move(self, g, dt):
        on = self.on.get_value()
        for i, d in enumerate(g):
            u = self.vmax * (1 - self.yy[i] ** 2) * on
            self.ph[i] = (self.ph[i] + dt * u / self.L) % 1.0
            d.move_to(P(self.x0 + self.ph[i] * self.L, self.c[1] + self.yy[i] * self.R))

    def stop(self):
        self.dots.clear_updaters()

    def profile(self, x, scale=1.0, n=9, color=RED_INK):
        """Arrows of the parabolic profile at x, length scale * (1 - y^2/R^2), plus the curve through their tips."""
        g = VGroup()
        ys = np.linspace(-1, 1, n)
        for t in ys:
            u = scale * (1 - t * t)
            y = self.c[1] + t * self.R
            if u > 0.04:
                g.add(Arrow(P(x, y), P(x + u, y), buff=0, color=color, stroke_width=3,
                            max_tip_length_to_length_ratio=0.25, max_stroke_width_to_length_ratio=8))
        curve = ParametricFunction(lambda t: P(x + scale * (1 - t * t), self.c[1] + t * self.R), t_range=[-1, 1],
                                   color=color, stroke_width=2.5)
        return VGroup(g, curve)


def u_gauge(c=P(0, 0), h=2.6, w=0.9):
    """U-shaped glass tube with mercury; returns (group, left level tracker). Levels move opposite ways."""
    x0, x1 = c[0] - w / 2, c[0] + w / 2
    yb = c[1] - h / 2
    tw = 0.09
    glass = VGroup(
        Line(P(x0 - tw, c[1] + h / 2), P(x0 - tw, yb), color=INK, stroke_width=2.5),
        Line(P(x0 + tw, c[1] + h / 2), P(x0 + tw, yb + 2 * tw), color=INK, stroke_width=2.5),
        Line(P(x1 - tw, c[1] + h / 2), P(x1 - tw, yb + 2 * tw), color=INK, stroke_width=2.5),
        Line(P(x1 + tw, c[1] + h / 2), P(x1 + tw, yb), color=INK, stroke_width=2.5),
        Line(P(x0 - tw, yb), P(x1 + tw, yb), color=INK, stroke_width=2.5),
        Line(P(x0 + tw, yb + 2 * tw), P(x1 - tw, yb + 2 * tw), color=INK, stroke_width=2.5),
    )
    d = ValueTracker(0.0)            # how far the left column is pushed down

    def merc():
        mid = c[1] - 0.1
        yl, yr = mid - d.get_value(), mid + d.get_value()
        return VGroup(
            Polygon(P(x0 - tw, yb), P(x1 + tw, yb), P(x1 + tw, yb + 2 * tw), P(x0 - tw, yb + 2 * tw),
                    fill_color=MERCURY, fill_opacity=1, stroke_width=0),
            Rectangle(width=2 * tw, height=yl - yb, fill_color=MERCURY, fill_opacity=1, stroke_width=0)
            .move_to(P(x0, (yl + yb) / 2)),
            Rectangle(width=2 * tw, height=yr - yb, fill_color=MERCURY, fill_opacity=1, stroke_width=0)
            .move_to(P(x1, (yr + yb) / 2)),
            Rectangle(width=2 * tw, height=max(0.01, c[1] + h / 2 - 0.05 - yl), fill_color=BLOOD,
                      fill_opacity=0.85, stroke_width=0).move_to(P(x0, (yl + c[1] + h / 2 - 0.05) / 2)),
        )
    m = always_redraw(merc)
    return VGroup(m, glass), d


def vessel_tree(origin=P(-5.6, 0.0), depth=5):
    """A branching tree of vessels, each generation narrower (schematic)."""
    g = VGroup()

    def branch(p, ang, length, width, k):
        q = p + length * np.array([np.cos(ang), np.sin(ang), 0])
        g.add(Line(p, q, color=BLOOD, stroke_width=width))
        if k < depth:
            for s in (-1, 1):
                branch(q, ang + s * 0.42, length * 0.72, width * 0.62, k + 1)
    branch(origin, 0.0, 2.2, 22, 1)
    return g


def silhouette(scale=0.85):
    c = cameo("plain", scale)
    return c


class PoiseuilleFlow(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)
        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text)
            lines = wrap_two(shown) if NARRATE else [shown]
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

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        def part_wait(frac):
            self.wait(max(0.25, rest() * frac))

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Poiseuille's Fourth Power", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("blood, water, and tubes as thin as a hair", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Olivier Darrigol, Worlds of Flow (2005)", 17).next_to(orn2, DOWN, buff=0.3)
        head = VGroup(series, orn1, title, sub, orn2, credit)
        line("Science Stories. Poiseuille's Fourth Power.", FadeIn(series), Create(orn1), Write(title), run_time=1.6)
        self.play(FadeIn(sub), Create(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.6)
        self.play(clear(), FadeOut(head), run_time=0.8)

        # ================= hook: the force of the heart =================
        jp = silhouette(0.9).move_to(P(-4.6, 0.7))
        sil = note("silhouette stylised", 14).next_to(jp, DOWN, buff=0.1)
        name = VGroup(serif("Jean Poiseuille", 44, INK, bold=True),
                      note("1797–1869 · Paris · trained in physics and mathematics", 20, SEPIA)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(P(1.0, 1.9))
        line("Paris, 1828. A young scientist named Jean Poiseuille wants to measure something no one can see. The "
             "force of the heart.", FadeIn(jp), FadeIn(sil), FadeIn(name), run_time=1.2)
        self.vo_wait()
        q = serif("How hard does the heart push?", 36, RED_INK, italic=True).move_to(P(1.0, 0.3))
        line("He had trained in physics and mathematics, but what fascinated him was the body, and how the heart "
             "drives the blood around it.", FadeIn(q), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(q, name)), jp.animate.scale(0.7).move_to(P(-5.3, 2.0)),
                  FadeOut(sil), run_time=0.8)

        # the mercury gauge
        gauge, dd = u_gauge(P(1.6, 0.2), h=3.0, w=1.0)
        artery = VGroup(
            Rectangle(width=4.2, height=0.5, fill_color=BLOOD, fill_opacity=0.7, stroke_color=INK, stroke_width=2.5)
            .move_to(P(-2.6, -1.0)),
        )
        conn = VGroup(Line(P(-1.1, -0.75), P(-1.1, 1.85), color=INK, stroke_width=2.5),
                      Line(P(-0.95, -0.75), P(-0.95, 1.7), color=INK, stroke_width=2.5),
                      Line(P(-1.1, 1.85), P(1.2, 1.85), color=INK, stroke_width=2.5),
                      Line(P(-0.95, 1.7), P(1.0, 1.7), color=INK, stroke_width=2.5),
                      Rectangle(width=0.15, height=2.5, fill_color=BLOOD, fill_opacity=0.6, stroke_width=0)
                      .move_to(P(-1.025, 0.475)),
                      Rectangle(width=2.15, height=0.15, fill_color=BLOOD, fill_opacity=0.6, stroke_width=0)
                      .move_to(P(0.1, 1.775)))
        # join to the left limb of the gauge (x = 1.1)
        conn.add(Line(P(1.2, 1.85), P(1.2, 1.7), color=INK, stroke_width=2.5))
        lab_a = note("artery (horse or dog)", 18, INK).next_to(artery, DOWN, buff=0.15)
        lab_g = note("U-tube of mercury", 18, INK).next_to(gauge, RIGHT, buff=0.25).shift(DOWN * 0.6)
        line("To find out, he connected an artery of an animal, a horse or a dog, to a U-shaped glass tube with "
             "mercury in it.", FadeIn(artery), FadeIn(lab_a), run_time=1.0)
        part_wait(0.4)
        self.play(FadeIn(conn), FadeIn(gauge), FadeIn(lab_g), run_time=1.0)
        self.vo_wait()
        old = VGroup(DashedLine(P(-3.4, -0.75), P(-3.4, 3.3), color=FADED, stroke_width=3, dash_length=0.12),
                     note("earlier: a long open tube", 17).move_to(P(-2.0, 2.95)))
        heavy = note("mercury: over 13 times as heavy as water", 18, RED_INK).move_to(P(4.0, 2.4))
        line("Earlier experimenters had let blood climb a long open tube. Mercury is more than thirteen times as "
             "heavy as water, so a short tube was enough.", FadeIn(old), run_time=0.9)
        part_wait(0.45)
        self.play(FadeIn(heavy), run_time=0.6)
        self.vo_wait()
        salt = VGroup(note("potassium carbonate in the link:", 18, SEPIA), note("no clotting", 18, SEPIA)) \
            .arrange(DOWN, buff=0.06).move_to(P(-3.3, 0.3))
        line("He also filled the connection with a salt, potassium carbonate, to stop the blood from clotting.",
             FadeOut(old), FadeIn(salt), run_time=0.9)
        self.vo_wait()
        line("Now the pressure in the artery could be read off the mercury. It jumped with every heartbeat, and it "
             "rose and fell as the animal breathed.", run_time=0.6)
        beats = []
        for k in range(7):
            breath = 0.12 * np.sin(k * 0.9)
            beats += [dd.animate(run_time=0.22).set_value(0.55 + breath),
                      dd.animate(run_time=0.38).set_value(0.32 + breath)]
        self.play(Succession(*beats))
        self.vo_wait()
        line("This was his doctoral thesis, in 1828. But it left him with a bigger question.",
             FadeOut(salt), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(gauge, artery, conn, lab_a, lab_g, heavy)), run_time=0.8)

        # ================= the puzzle =================
        tree = vessel_tree(P(-5.2, 0.2)).scale(0.72).move_to(P(-1.2, 0.75))
        hair = note("smallest vessels: finer than a hair", 18, RED_INK).move_to(P(4.2, 2.6))
        line("From the heart, blood flows into narrower and narrower vessels, until it reaches the finest of all, "
             "thinner than a hair.", Create(tree, lag_ratio=0.05), run_time=2.5)
        self.play(FadeIn(hair), run_time=0.5)
        self.vo_wait()
        q2 = serif("What does it take to push a liquid through a tube that thin?", 30, INK, italic=True) \
            .move_to(P(0, -2.35))
        line("What does it take to push a liquid through a tube that thin?", FadeIn(q2), run_time=0.8)
        self.vo_wait()
        line("No one had a reliable answer. Earlier experiments had used wider pipes, where the flow turned turbulent, "
             "and the results were hard to read.", run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tree, hair, q2, jp)), run_time=0.8)

        # the guess
        t1 = FlowTube(P(-2.5, 1.3), L=5.0, R=0.6, n=24, vmax=1.6)
        t2 = FlowTube(P(-2.5, -1.2), L=5.0, R=0.3, n=12, vmax=0.4, seed=5)
        lab1 = note("a tube", 20, INK).next_to(t1, UP, buff=0.12)
        lab2 = note("half as wide, same push", 20, RED_INK).next_to(t2, UP, buff=0.12)
        line("Here is the puzzle in its simplest form. Take a tube, and make it half as wide. Push with the same "
             "pressure. How much water comes through now?", FadeIn(t1), FadeIn(lab1), run_time=1.0)
        self.play(t1.on.animate.set_value(1.0), run_time=0.5)
        part_wait(0.3)
        self.play(FadeIn(t2), FadeIn(lab2), run_time=0.8)
        self.vo_wait()
        g1 = serif("½ ?", 44, INK, bold=True).move_to(P(3.2, 0.9))
        g2 = serif("¼ ?", 44, INK, bold=True).move_to(P(4.9, 0.9))
        g2n = note("a quarter of the area", 18).next_to(g2, DOWN, buff=0.12)
        line("Half as much seems natural. Or perhaps a quarter, since the opening has a quarter of the area. Keep "
             "your guess in mind.", FadeIn(g1), run_time=0.8)
        part_wait(0.45)
        self.play(FadeIn(g2), FadeIn(g2n), run_time=0.6)
        self.vo_wait()
        t1.on.set_value(0)
        self.play(clear(), FadeOut(VGroup(t1, t2, lab1, lab2, g1, g2, g2n)), run_time=0.8)
        t1.stop()
        t2.stop()

        # ================= the experiment =================
        # schematic rig: air reservoir -> bulb -> capillary in a water bath -> drip
        air = VGroup(RoundedRectangle(corner_radius=0.2, width=1.4, height=1.9, fill_color=PAPER_DARK,
                                      fill_opacity=1, stroke_color=INK, stroke_width=2.5).move_to(P(-5.0, 0.6)),
                     note("compressed air", 16, INK).move_to(P(-5.0, 1.9)))
        mano, md = u_gauge(P(-5.0, -1.4), h=1.3, w=0.5)
        md.set_value(0.25)
        mano_l = note("mercury gauge", 16, INK).move_to(P(-5.0, -2.45))
        bulb = VGroup(Circle(radius=0.55, fill_color=WATER, fill_opacity=0.8, stroke_color=INK, stroke_width=2.5)
                      .move_to(P(-2.8, 0.6)), note("water", 16, INK).move_to(P(-2.8, 1.45)))
        pipe = VGroup(Line(P(-4.3, 0.6), P(-3.35, 0.6), color=INK, stroke_width=3),
                      Line(P(-5.0, -0.35), P(-5.0, -0.75), color=INK, stroke_width=2.5))
        bath = Rectangle(width=4.6, height=1.5, fill_color=WATER, fill_opacity=0.25, stroke_color=INK,
                         stroke_width=2).move_to(P(0.3, 0.6))
        bath_l = note("temperature watched", 16, INK).next_to(bath, UP, buff=0.1)
        cap = Line(P(-2.25, 0.6), P(2.9, 0.6), color=INK, stroke_width=2.6)
        cap_l = note("glass capillary", 16, INK).next_to(bath, DOWN, buff=0.1)
        drop = Dot(P(3.0, 0.4), radius=0.06, color=BLUE_INK)
        jar = VGroup(Line(P(2.65, -1.0), P(2.75, -2.0), color=INK, stroke_width=2.5),
                     Line(P(3.35, -1.0), P(3.25, -2.0), color=INK, stroke_width=2.5),
                     Line(P(2.75, -2.0), P(3.25, -2.0), color=INK, stroke_width=2.5))
        jar_w = ValueTracker(0.02)
        jar_fill = always_redraw(lambda: Rectangle(width=0.48, height=jar_w.get_value(), fill_color=WATER_DEEP,
                                                   fill_opacity=0.9, stroke_width=0)
                                 .move_to(P(3.0, -2.0 + jar_w.get_value() / 2)))
        rig = VGroup(air, mano, mano_l, bulb, pipe, bath, bath_l, cap, cap_l, jar)
        schem = note("schematic", 15).move_to(P(5.3, 2.9))
        line("Poiseuille could not use blood here. It clots. So for these experiments he used pure water instead.",
             FadeIn(bulb), FadeIn(cap), FadeIn(schem), run_time=0.9)
        self.vo_wait()
        size = VGroup(serif("0.03 mm", 30, RED_INK, bold=True), note("to 0.14 mm across", 18, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(4.9, 1.5))
        line("He used glass tubes so fine that the thinnest were only three hundredths of a millimetre across. "
             "About as thin as a human hair.", FadeIn(size), Indicate(cap, color=RED_INK), run_time=1.2)
        self.vo_wait()
        line("He pushed the water through with compressed air, read the pressure on a mercury gauge, and measured "
             "how much water came out in a set time.", FadeIn(air), FadeIn(pipe), FadeIn(mano), FadeIn(mano_l),
             FadeIn(jar), FadeIn(jar_fill), run_time=1.0)
        part_wait(0.5)
        self.play(drop.animate.move_to(P(3.0, -1.7)), jar_w.animate.set_value(0.25), run_time=1.2)
        self.remove(drop)
        self.vo_wait()
        temp = note("tested from 0 °C to 45 °C", 18, SEPIA).move_to(P(4.9, 0.4))
        line("He also had to watch the temperature, because warm water flows faster than cold. He tested "
             "it from freezing up to forty-five degrees.", FadeIn(bath), FadeIn(bath_l), FadeIn(cap_l),
             FadeIn(temp), run_time=1.0)
        self.vo_wait()
        line("Then he changed one thing at a time.", run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(rig, bulb, size, temp, schem, jar_fill)), run_time=0.8)
        jar_fill.clear_updaters()
        self.remove(jar_fill)

        # ================= three changes =================
        hd = VGroup(serif("change", 24, SEPIA, bold=True).move_to(P(-3.6, 2.6)),
                    serif("water through", 24, SEPIA, bold=True).move_to(P(2.8, 2.6)))
        rl = Line(P(-6.0, 2.25), P(6.0, 2.25), color=FADED, stroke_width=0.8)

        def bars(y, ratio, color=BLUE_INK):
            base = Rectangle(width=0.8, height=0.32, fill_color=FADED, fill_opacity=0.5, stroke_color=INK,
                             stroke_width=1).move_to(P(1.2, y), aligned_edge=LEFT)
            new = Rectangle(width=0.8 * ratio, height=0.32, fill_color=color, fill_opacity=0.85, stroke_color=INK,
                            stroke_width=1).move_to(P(1.2, y - 0.38), aligned_edge=LEFT)
            return VGroup(base, new)

        r1 = VGroup(serif("pressure × 2", 28, INK).move_to(P(-3.6, 1.55)), bars(1.75, 2),
                    serif("× 2", 28, RED_INK, bold=True).move_to(P(4.8, 1.55)))
        r2 = VGroup(serif("length × 2", 28, INK).move_to(P(-3.6, 0.35)), bars(0.55, 0.5),
                    serif("× ½", 28, RED_INK, bold=True).move_to(P(4.8, 0.35)))
        line("Double the pressure, and twice as much water came through.", FadeIn(hd), Create(rl), FadeIn(r1[0]),
             run_time=0.8)
        part_wait(0.35)
        self.play(GrowFromEdge(r1[1], LEFT), FadeIn(r1[2]), run_time=0.8)
        self.vo_wait()
        line("Make the tube twice as long, and only half as much came through.", FadeIn(r2[0]), run_time=0.8)
        part_wait(0.35)
        self.play(GrowFromEdge(r2[1], LEFT), FadeIn(r2[2]), run_time=0.8)
        self.vo_wait()
        line("Then he changed the width. And here the numbers grew astonishingly fast.", run_time=0.7)
        self.vo_wait()
        r3 = VGroup(serif("width × 2", 28, INK).move_to(P(-3.6, -0.85)), bars(-0.65, 1, RED_INK),
                    serif("× 16", 34, RED_INK, bold=True).move_to(P(5.75, -0.85)))
        big = Rectangle(width=0.8 * 16 * 0.3, height=0.32, fill_color=RED_INK, fill_opacity=0.85, stroke_color=INK,
                        stroke_width=1).move_to(P(1.2, -1.03), aligned_edge=LEFT)
        scale_n = note("(this bar drawn at 0.3 scale)", 14).next_to(big, DOWN, buff=0.08)
        line("Make the tube twice as wide, and sixteen times as much water came through.", FadeIn(r3[0]),
             run_time=0.8)
        part_wait(0.3)
        self.play(FadeIn(r3[1][0]), GrowFromEdge(big, LEFT), FadeIn(r3[2]), FadeIn(scale_n), run_time=1.2)
        self.vo_wait()
        pw = MathTex(r"2 \times 2 \times 2 \times 2 = 2^4 = 16", font_size=44, color=INK).move_to(P(0, -2.2))
        line("Sixteen is two, multiplied by itself four times. The flow grows with the fourth power of the width.",
             Write(pw), run_time=1.2)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(hd, rl, r1, r2, r3[0], r3[1][0], r3[2], big, scale_n, pw)), run_time=0.8)

        # back to the guess
        g = VGroup(serif("½ ?", 44, FADED).move_to(P(-3.6, 1.0)), serif("¼ ?", 44, FADED).move_to(P(-1.2, 1.0)),
                   serif("1/16", 60, RED_INK, bold=True).move_to(P(2.4, 1.0)))
        crosses = VGroup(Cross(g[0], stroke_color=RED_INK, stroke_width=4),
                         Cross(g[1], stroke_color=RED_INK, stroke_width=4))
        line("So back to our half-width tube. Not half the water. Not a quarter. One sixteenth.", FadeIn(g[0]),
             FadeIn(g[1]), run_time=0.8)
        part_wait(0.3)
        self.play(Create(crosses[0]), run_time=0.4)
        part_wait(0.3)
        self.play(Create(crosses[1]), run_time=0.4)
        part_wait(0.4)
        self.play(FadeIn(g[2], scale=1.3), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(g, crosses)), run_time=0.6)

        law = MathTex(r"Q", r"=", r"k", r"\,\frac{P\,D^{4}}{L}", font_size=72, color=INK).move_to(P(0, 1.2))
        law[0].set_color(BLUE_INK)
        legend = VGroup(note("Q: water through per second", 19, BLUE_INK), note("P: pressure", 19, INK),
                        note("D: diameter · L: length", 19, INK),
                        note("k: a constant (it depends on the temperature)", 19, SEPIA)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(law, DOWN, buff=0.4)
        line("Poiseuille wrote it as a law. The flow equals a constant, times the pressure, times the diameter to the "
             "fourth power, divided by the length.", Write(law), run_time=1.4)
        part_wait(0.3)
        self.play(FadeIn(legend), run_time=0.8)
        self.vo_wait()
        self.play(clear(), law.animate.scale(0.6).move_to(P(4.6, 2.7)), FadeOut(legend), run_time=0.8)

        # ================= the Academy, and Hagen =================
        acad = VGroup(spaced("Paris Academy of Sciences", 15, SEPIA), serif("1840 and 1841", 32, INK, bold=True),
                      note("reviewers: Arago, Piobert, Regnault", 18)).arrange(DOWN, buff=0.1).move_to(P(-3.0, 0.9))
        line("He reported it to the Paris Academy of Sciences in 1840 and 1841. The Academy's reviewers asked him for "
             "more tests, with ether and with mercury.", FadeIn(acad), run_time=1.0)
        self.vo_wait()
        eth = VGroup(serif("ether: same law", 26, INK), serif("mercury: a different law", 26, RED_INK)) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(P(-3.2, -0.9))
        line("Ether obeyed the same law as water. Mercury did not.", FadeIn(eth), run_time=0.8)
        self.vo_wait()
        hag = VGroup(serif("Gotthilf Hagen", 32, INK, bold=True), note("German engineer · 1839", 19, SEPIA),
                     note("brass pipes 2.5 to 6 mm wide: the same law", 19, INK)).arrange(DOWN, buff=0.1) \
            .move_to(P(3.2, 0.3))
        line("He was not quite alone. In 1839, the German engineer Gotthilf Hagen had found the same law, with brass "
             "pipes a few millimetres wide.", FadeIn(hag), run_time=1.0)
        self.vo_wait()
        line("Poiseuille's papers show no sign that he knew. Today it is often called the Hagen-Poiseuille law.",
             run_time=0.8)
        self.vo_wait()
        both = note("both found it by measuring, not by reasoning", 20, RED_INK).move_to(P(0, -2.3))
        line("But both men had found it by measuring, not by reasoning. Neither could say why the fourth power.",
             FadeIn(both), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(acad, eth, hag, both, law)), run_time=0.8)

        # ================= why the fourth power =================
        why = serif("Why the fourth power?", 34, RED_INK, bold=True).move_to(P(0, 2.95))
        tube = FlowTube(P(0, 0.4), L=11.0, R=1.25, n=70, vmax=2.4)
        line("To find out why, let's work it out ourselves, from the beginning.", FadeIn(why), FadeIn(tube),
             run_time=1.0)
        self.vo_wait()
        wall_l = note("at the wall: speed zero", 20, RED_INK).move_to(P(3.6, 2.05))
        wall_d = VGroup(*[Dot(P(x, 0.4 + s * 1.2), radius=0.06, color=RED_INK) for x in (-3, -1, 1, 3) for s in (-1, 1)])
        line("First, water touching the glass does not slide along it. It clings. At the wall, its speed is zero.",
             FadeIn(wall_l), FadeIn(wall_d), run_time=0.8)
        self.vo_wait()
        line("Second, water is slightly sticky inside too. Each thin layer drags on its neighbour, so the layers near "
             "the wall hold back the ones further in.", FadeOut(wall_d), tube.on.animate.set_value(1.0),
             run_time=1.6)
        self.vo_wait()
        prof = tube.profile(-2.0, scale=2.4, n=11)
        para = note("a parabola: u = umax (1 − r²/R²)", 20, RED_INK).move_to(P(3.6, -1.35))
        line("So the water moves fastest along the centre line, and slower and slower towards the wall. Drawn out, "
             "the speeds make a curve called a parabola.", FadeOut(wall_l), run_time=0.8)
        part_wait(0.35)
        self.play(LaggedStart(*[GrowArrow(a) for a in prof[0]], lag_ratio=0.08), run_time=1.4)
        self.play(Create(prof[1]), FadeIn(para), run_time=0.8)
        self.vo_wait()
        tube.on.set_value(0.0)
        self.play(FadeOut(tube.dots), run_time=0.4)
        tube.stop()
        # third: a rod of water
        rod_r = 0.6
        rod = Rectangle(width=4.0, height=2 * rod_r, fill_color=BLUE_INK, fill_opacity=0.25, stroke_color=BLUE_INK,
                        stroke_width=3).move_to(P(1.0, 0.4))
        push = Arrow(P(-2.3, 0.4), P(-1.05, 0.4), buff=0, color=INK, stroke_width=6)
        push_l = note("push on the end ∝ r²", 19, INK).move_to(P(-3.2, -0.3))
        drag = VGroup(*[Arrow(P(x + 0.5, 0.4 + s * rod_r), P(x - 0.2, 0.4 + s * rod_r), buff=0, color=RED_INK,
                              stroke_width=3, max_tip_length_to_length_ratio=0.3) for x in (0, 1, 2) for s in (-1, 1)])
        drag_l = note("drag on the side ∝ r × (drag per bit)", 19, RED_INK).move_to(P(3.7, -1.35))
        line("Third, why that shape? Picture a rod of water running down the middle. The pressure pushes on its end. "
             "The water around it drags on its side.", FadeOut(prof), FadeOut(para), FadeIn(rod), run_time=0.8)
        part_wait(0.3)
        self.play(GrowArrow(push), FadeIn(push_l), run_time=0.7)
        part_wait(0.3)
        self.play(LaggedStart(*[GrowArrow(a) for a in drag], lag_ratio=0.1), FadeIn(drag_l), run_time=0.9)
        self.vo_wait()
        rod2 = Rectangle(width=4.0, height=2 * 1.1, fill_color=BLUE_INK, fill_opacity=0.18, stroke_color=BLUE_INK,
                         stroke_width=3).move_to(P(1.0, 0.4))
        concl = note("so the drag per bit of side must grow ∝ r", 20, RED_INK).move_to(P(0, -2.35))
        line("For the rod to move steadily, the drag must balance the push. The end's area grows with the radius "
             "squared, but the side grows only with the radius.", Transform(rod, rod2), run_time=1.4)
        part_wait(0.4)
        self.play(Transform(rod, Rectangle(width=4.0, height=2 * rod_r, fill_color=BLUE_INK, fill_opacity=0.25,
                                           stroke_color=BLUE_INK, stroke_width=3).move_to(P(1.0, 0.4))), run_time=1.0)
        self.vo_wait()
        line("So the drag on each bit of side must grow in step with the radius. The further out you go, the more "
             "steeply the speed must change.", FadeIn(concl), run_time=0.8)
        self.vo_wait()
        prof2 = tube.profile(-2.0, scale=2.4, n=11)
        line("Speed zero at the wall, changing more and more steeply as you go out from the middle. That is exactly a "
             "parabola.", FadeOut(VGroup(rod, push, push_l, drag, drag_l, concl)), run_time=0.8)
        part_wait(0.3)
        self.play(Create(prof2[1]), LaggedStart(*[GrowArrow(a) for a in prof2[0]], lag_ratio=0.06), run_time=1.4)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tube.water, tube.walls, prof2, why)), run_time=0.8)

        # ================= twice as wide =================
        ta = FlowTube(P(-3.0, 1.6), L=5.2, R=0.45, n=10, vmax=0.5)
        tb = FlowTube(P(-3.0, -1.0), L=5.2, R=0.9, n=26, vmax=2.0, seed=9)
        pa = ta.profile(-4.6, scale=0.6, n=7)
        pb = tb.profile(-4.6, scale=2.4, n=11)
        la = note("width 1", 20, INK).next_to(ta, LEFT, buff=0.2)
        lb = note("width 2", 20, INK).next_to(tb, LEFT, buff=0.2)
        line("Now make the tube twice as wide. The wall is twice as far from the centre, and the speed keeps building "
             "over that whole distance, twice as steeply by the end.", FadeIn(ta.water), FadeIn(ta.walls),
             FadeIn(la), FadeIn(pa), run_time=1.0)
        part_wait(0.3)
        self.play(FadeIn(tb.water), FadeIn(tb.walls), FadeIn(lb), run_time=0.7)
        self.play(Create(pb[1]), LaggedStart(*[GrowArrow(a) for a in pb[0]], lag_ratio=0.06), run_time=1.4)
        self.vo_wait()
        sp = VGroup(serif("centre speed", 24, SEPIA, bold=True), serif("× 4", 40, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(2.4, 0.3))
        line("So the water in the middle runs four times as fast.", FadeIn(sp), run_time=0.8)
        self.vo_wait()
        ar = VGroup(serif("area", 24, SEPIA, bold=True), serif("× 4", 40, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(4.6, 0.3))
        line("And the opening has four times the area.", FadeIn(ar), run_time=0.8)
        self.vo_wait()
        tot = MathTex(r"4 \times 4 = 16", font_size=60, color=RED_INK).move_to(P(3.5, -1.5))
        line("Four times as fast, through four times the area. Sixteen times the flow.", Write(tot),
             ta.on.animate.set_value(1.0), tb.on.animate.set_value(1.0), FadeIn(ta.dots), FadeIn(tb.dots),
             run_time=1.2)
        self.vo_wait()
        half = MathTex(r"\tfrac14 \times \tfrac14 = \tfrac{1}{16}", font_size=52, color=INK).move_to(P(3.5, 2.5))
        line("Halve the width, and it is a quarter of the speed through a quarter of the area. One sixteenth.",
             FadeIn(half), run_time=0.8)
        self.vo_wait()
        ta.on.set_value(0)
        tb.on.set_value(0)
        self.play(FadeOut(ta.dots), FadeOut(tb.dots), run_time=0.4)
        ta.stop()
        tb.stop()
        self.play(clear(), FadeOut(VGroup(ta.water, ta.walls, tb.water, tb.walls, pa, pb, la, lb, sp, ar, tot,
                                          half)), run_time=0.8)

        # ================= the theory, the name =================
        th = VGroup(serif("1860", 40, INK, bold=True),
                    serif("Eduard Hagenbach  ·  Franz Neumann", 30, INK),
                    note("each derived the law from the equations of flow", 19, SEPIA),
                    note("Hagenbach named it after Poiseuille", 19, RED_INK)).arrange(DOWN, buff=0.14) \
            .move_to(P(0, 1.3))
        line("The full calculation came in 1860, when Eduard Hagenbach and Franz Neumann each derived the law from "
             "the equations of fluid flow. It was Hagenbach who named it after Poiseuille.", FadeIn(th[0:3]),
             run_time=1.0)
        part_wait(0.6)
        self.play(FadeIn(th[3]), run_time=0.6)
        self.vo_wait()
        visc = VGroup(MathTex(r"k = \frac{\pi}{128\,\mu}", r"\quad \mu:\ \text{viscosity}", font_size=44, color=INK),
                      serif("unit: the poise", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.16).move_to(P(0, -1.3))
        line("In their calculation, the constant comes from how sticky the liquid is. Its viscosity. And the old unit "
             "of viscosity, the poise, is named after him.", FadeIn(visc[0]), run_time=0.8)
        part_wait(0.5)
        self.play(FadeIn(visc[1]), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(th, visc)), run_time=0.8)

        # ================= why it matters now: arterioles =================
        tree2 = vessel_tree(P(-5.2, 0.2)).scale(0.72).move_to(P(0, 0.75))
        line("Now back to blood. Your body leans on this law every second.", FadeIn(tree2), run_time=0.9)
        self.vo_wait()
        self.play(FadeOut(tree2), run_time=0.5)
        rad = ValueTracker(1.0)
        cx, cy = -3.2, 0.3

        def vessel():
            r = rad.get_value()
            out = Circle(radius=1.6, color=INK, stroke_width=2)
            muscle = VGroup(*[Circle(radius=1.15 * r + 0.25 + 0.09 * k, color=RED_INK, stroke_width=2.2,
                                     stroke_opacity=0.8) for k in range(3)])
            lumen = Circle(radius=1.15 * r, fill_color=BLOOD, fill_opacity=0.65, stroke_color=INK, stroke_width=2)
            return VGroup(lumen, muscle).move_to(P(cx, cy))
        ves = always_redraw(vessel)
        ml = note("ring of muscle", 18, RED_INK).move_to(P(cx, cy + 2.05))
        vl = note("an arteriole in cross-section (schematic)", 17).move_to(P(cx, cy - 2.0))
        line("The smallest arteries, the arterioles, are wrapped in muscle. They are where the circulation meets the "
             "greatest share of its resistance.", FadeIn(ves), FadeIn(ml), FadeIn(vl), run_time=1.0)
        self.vo_wait()
        bx = 1.2

        def flowbar():
            q = rad.get_value() ** 4
            return VGroup(Rectangle(width=4.0, height=0.5, stroke_color=INK, stroke_width=1.5)
                          .move_to(P(bx, 0.3), aligned_edge=LEFT),
                          Rectangle(width=max(0.01, 4.0 * q), height=0.5, fill_color=BLUE_INK, fill_opacity=0.8,
                                    stroke_width=0).move_to(P(bx, 0.3), aligned_edge=LEFT))
        fb = always_redraw(flowbar)
        rdec = always_redraw(lambda: VGroup(
            serif(f"radius {rad.get_value() * 100:.0f}%", 26, INK).move_to(P(bx + 2.0, 1.25)),
            serif(f"flow {rad.get_value() ** 4 * 100:.0f}%", 26, BLUE_INK, bold=True).move_to(P(bx + 2.0, -0.6))))
        line("By the fourth power, a small squeeze goes a long way. By this law, narrow a vessel by about a sixth, and "
             "the flow falls by half.", FadeIn(fb), FadeIn(rdec), run_time=0.8)
        part_wait(0.35)
        self.play(rad.animate.set_value(NARROW), run_time=2.2)
        self.vo_wait()
        line("So by tightening and relaxing those tiny muscles, the body sends more blood to where it is needed, and "
             "less to where it is not.", run_time=0.6)
        self.play(rad.animate.set_value(1.0), run_time=1.6)
        self.play(rad.animate.set_value(0.9), run_time=1.2)
        self.vo_wait()
        cav = VGroup(note("real vessels stretch", 20, INK), note("the flow pulses with each beat", 20, INK),
                     note("blood is full of cells", 20, INK), serif("a guide, not an exact rule", 24, RED_INK,
                                                                     bold=True)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(P(3.3, -1.9))
        line("Real blood is not water, though. Vessels stretch, the flow pulses with each heartbeat, and blood is full "
             "of cells. So here, Poiseuille's law is a guide, not an exact rule.",
             FadeOut(rdec), FadeOut(fb), run_time=0.8)
        part_wait(0.2)
        self.play(FadeIn(cav, lag_ratio=0.3), run_time=1.4)
        self.vo_wait()
        ves.clear_updaters()
        self.play(clear(), FadeOut(VGroup(ves, ml, vl, cav)), run_time=0.8)

        # ================= try it yourself =================
        # A tube full of a thick liquid, held upright, empties under its own weight. The weight of the column and the
        # drag along it both grow with its height, so it drains at a steady mean speed u = rho g r^2 / (8 mu):
        # half the radius, a quarter of the speed, four times as long to empty (and a sixteenth of the flow).
        tiy = VGroup(spaced("Try it yourself", 24, RED_INK), ornament(3.0)).arrange(DOWN, buff=0.15) \
            .move_to(P(0, 2.85))
        SOAP = "#c9b25a"
        H, ytop = 3.4, 1.9
        drained = ValueTracker(0.0)          # how far the wide straw has drained, in units of H

        def straw_col(x, w, speed):
            def f():
                d = min(1.0, drained.get_value() * speed)
                h = max(0.01, H * (1 - d))
                return Rectangle(width=w - 0.04, height=h, fill_color=SOAP, fill_opacity=0.9, stroke_width=0) \
                    .move_to(P(x, ytop - H + h / 2))
            return always_redraw(f)
        wide = VGroup(Line(P(-5.2, ytop), P(-5.2, ytop - H), color=INK, stroke_width=3),
                      Line(P(-4.6, ytop), P(-4.6, ytop - H), color=INK, stroke_width=3))
        thin = VGroup(Line(P(-3.45, ytop), P(-3.45, ytop - H), color=INK, stroke_width=3),
                      Line(P(-3.15, ytop), P(-3.15, ytop - H), color=INK, stroke_width=3))
        c1, c2 = straw_col(-4.9, 0.6, 1.0), straw_col(-3.3, 0.3, 0.25)
        cups = VGroup(*[VGroup(Line(P(x - 0.5, -1.75), P(x - 0.4, -2.55), color=INK, stroke_width=2.5),
                               Line(P(x + 0.5, -1.75), P(x + 0.4, -2.55), color=INK, stroke_width=2.5),
                               Line(P(x - 0.4, -2.55), P(x + 0.4, -2.55), color=INK, stroke_width=2.5))
                        for x in (-4.9, -3.3)])
        lw = note("straw", 17, INK).next_to(wide, UP, buff=0.1)
        lt = note("stirrer", 17, INK).next_to(thin, UP, buff=0.1)
        steps = VGroup(
            note("1. A wide straw and a thin stirrer, about half as wide", 22, INK),
            note("2. Cut both to the same length", 22, INK),
            note("3. Dip in liquid soap, finger on top, lift out full", 22, INK),
            note("4. Hold upright over a cup, lift your finger", 22, INK),
            note("5. Time how long each takes to empty", 22, INK),
            note("6. Half the width: a quarter of the speed, about 4× as long", 22, RED_INK),
            note("7. A quarter of the area at a quarter of the speed: 1/16 of the flow", 22, SEPIA),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        if steps.width > 7.8:
            steps.scale_to_fit_width(7.8)
        steps.move_to(P(1.8, 0.1)).align_to(P(-2.3, 0), LEFT)
        line("Try it yourself. Water rushes through a drinking straw far too fast for Poiseuille's law to hold. So use "
             "something thick and slow, like clear liquid hand soap.", FadeIn(tiy), run_time=0.9)
        self.vo_wait()
        line("Take a wide drinking straw and a thin coffee stirrer, about half as wide, and cut them to the same "
             "length.", FadeIn(wide), FadeIn(thin), FadeIn(lw), FadeIn(lt), FadeIn(steps[0]), FadeIn(steps[1]),
             run_time=0.9)
        self.vo_wait()
        line("Dip each one in the soap, put a finger over the top, and lift it out full. Hold it upright over a cup, "
             "and lift your finger.", FadeIn(c1), FadeIn(c2), FadeIn(cups), FadeIn(steps[2]), FadeIn(steps[3]),
             run_time=0.9)
        self.vo_wait()
        line("Time how long each one takes to empty.", FadeIn(steps[4]), run_time=0.6)
        self.play(drained.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        self.vo_wait()
        line("In each tube, the soap pushes itself through by its own weight. By our reasoning, half the width means a "
             "quarter of the speed. So the thin one should take about four times as long.", FadeIn(steps[5]),
             drained.animate.set_value(2.5), run_time=3.0, rate_func=linear)
        self.vo_wait()
        line("And a quarter of the area, at a quarter of the speed, is one sixteenth of the flow.",
             FadeIn(steps[6]), drained.animate.set_value(4.0), run_time=2.4, rate_func=linear)
        self.vo_wait()
        caveat = note("drawn from the law; real straws and soap will be rougher", 17, FADED).move_to(P(1.8, -2.45))
        line("Expect rough numbers. Soap clings to the ends, and straws are not perfect tubes. But the difference "
             "should be easy to see.", FadeIn(caveat), run_time=0.8)
        self.vo_wait()
        for m in (c1, c2):
            m.clear_updaters()
        self.play(clear(), FadeOut(VGroup(tiy, wide, thin, c1, c2, cups, lw, lt, steps, caveat)), run_time=0.8)

        # ================= close =================
        jp = silhouette(0.75).move_to(P(-4.4, 0.6))
        last = VGroup(serif("He set out to measure the heart,", 32, INK),
                      serif("and found his law in water", 32, INK),
                      serif("flowing through tubes as thin as a hair.", 32, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(P(1.4, 0.6))
        line("Poiseuille set out to measure the force of the heart. He found his law by stepping away from blood "
             "altogether, and timing water through tubes as thin as a hair.", FadeIn(jp), FadeIn(last[0:2]),
             run_time=1.0)
        part_wait(0.5)
        self.play(FadeIn(last[2]), run_time=0.8)
        self.vo_wait()
        line("And that law is at work in every one of us.", run_time=0.7)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(jp, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Olivier Darrigol, Worlds of Flow (2005) · sources in the episode notes", 17),
                     note("facts checked against the Dictionary of Scientific Biography (Encyclopedia.com); Wikipedia;", 16),
                     note("University of Arizona, Mathematics and Biology; StatPearls; University of Minnesota, "
                          "Atlas of Human Cardiac Anatomy", 16),
                     note("silhouettes stylised · gauge, capillary rig, vessels and straws are schematics · profiles "
                          "and ratios computed from the law · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class PoiseuilleThumb(Scene):
    """Still: manim -qh -s episodes/I069_poiseuille_flow.py PoiseuilleThumb
    Left: a wide tube with its tall parabolic profile -> red arrow -> a half-width tube with its small one;
    the law in red beneath. Right: title, red hook, three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        t1 = FlowTube(P(-3.6, 1.55), L=5.0, R=0.8, n=0)
        t2 = FlowTube(P(-3.6, -1.35), L=5.0, R=0.4, n=0)
        p1 = t1.profile(-5.6, scale=3.6, n=11)
        p2 = t2.profile(-5.6, scale=0.9, n=7)
        for p in (p1, p2):
            p[1].set_stroke(width=5)
        l1 = serif("width 2", 26, INK, bold=True).move_to(P(-1.9, 2.75))
        l2 = serif("width 1", 26, INK, bold=True).move_to(P(-1.9, -0.62))
        arrow = Arrow(P(-4.4, 0.55), P(-4.4, -0.55), color=RED_INK, stroke_width=9, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        q16 = serif("flow ÷ 16", 34, RED_INK, bold=True).move_to(P(-2.6, 0.3))
        self.add(t1, t2, p1, p2, l1, l2, arrow, q16)
        eq = MathTex(r"Q = k\,\frac{P\,D^{4}}{L}", font_size=52, color=RED_INK).move_to(P(-3.6, -2.75))
        self.add(eq)
        title = VGroup(serif("Poiseuille's", 72, INK, bold=True), serif("Fourth Power", 72, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook = serif("half as wide → 1/16 the flow", 40, RED_INK, bold=True)
        subs = VGroup(serif("why thin tubes choke a flow", 28, INK, italic=True),
                      serif("he measured the heart, then timed water", 28, SEPIA, italic=True),
                      serif("Paris, 1828–1841", 26, FADED, italic=True)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.34, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.3, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 6.0))
        block.move_to([3.4, 0, 0]).align_to(np.array([0.45, 0, 0]), LEFT)
        self.add(block)


class PoiseuilleShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I069_poiseuille_flow.py PoiseuilleShort"""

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

        top = VGroup(serif("Poiseuille's Puzzle", 26, RED_INK, bold=True),
                     note("Paris · 1828 to 1841", 15, INK)).arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        jp = silhouette(0.5).move_to(P(0, 1.2))
        sil = note("silhouette stylised", 11).next_to(jp, DOWN, buff=0.05)
        line("In 1828, Jean Poiseuille measured the force of the heart with a tube of mercury.", FadeIn(top),
             FadeIn(jp), FadeIn(sil), run_time=1.0)
        self.vo_wait()
        line("Then he wondered how blood gets through vessels finer than a hair.", run_time=0.7)
        self.vo_wait()
        line("So he timed water flowing through glass tubes about as thin as a hair.", run_time=0.8)
        self.vo_wait()
        t1 = FlowTube(P(0, 1.55), L=3.4, R=0.38, n=14, vmax=1.2)
        t2 = FlowTube(P(0, 0.15), L=3.4, R=0.19, n=7, vmax=0.3, seed=5)
        l1 = note("a tube", 14, INK).next_to(t1, UP, buff=0.08)
        l2 = note("half as wide, same push", 14, RED_INK).next_to(t2, UP, buff=0.08)
        line("Here is the puzzle. Make a tube half as wide, and push just as hard. How much less water comes "
             "through?", FadeOut(jp), FadeOut(sil), FadeIn(t1), FadeIn(l1), run_time=1.0)
        self.play(t1.on.animate.set_value(1.0), FadeIn(t2), FadeIn(l2), run_time=0.8)
        self.play(t2.on.animate.set_value(1.0), run_time=0.4)
        self.vo_wait()
        g = VGroup(serif("½ ?", 30, INK, bold=True), serif("¼ ?", 30, INK, bold=True)).arrange(RIGHT, buff=0.9) \
            .move_to(P(0, -0.75))
        line("Half as much? A quarter, because the opening is a quarter of the size?", FadeIn(g), run_time=0.8)
        self.vo_wait()
        cr = VGroup(*[Cross(m, stroke_color=RED_INK, stroke_width=4) for m in g])
        line("Poiseuille's answer was far smaller than either. And the reason hides in how water moves inside the "
             "tube.", Create(cr), run_time=0.9)
        self.vo_wait()
        q = serif("?", 44, RED_INK, bold=True).move_to(P(0, -0.75))
        line("So how much less? And why?", FadeOut(g), FadeOut(cr), FadeIn(q, scale=1.4), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Poiseuille's Fourth Power", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, -0.75)).set_z_index(6)
        self.wait(0.4)
        line("The full story is on the channel.", FadeOut(q), FadeIn(full, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        t1.on.set_value(0)
        t2.on.set_value(0)
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.2)
