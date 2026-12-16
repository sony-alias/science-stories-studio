"""I068 The Bernoulli Family Feud, a Science Stories episode.

After Olivier Darrigol, Worlds of Flow: A History of Hydrodynamics from the Bernoullis to Prandtl (2005).
Script and sources: episodes/I068_script.md
The rig is Daniel Bernoulli's experiment of about 1729 (Commentarii Acad. Petropolitanae IV, translated by
S. R. Bistafa, arXiv:1902.08643), drawn schematically. The water level in the glass tube is always his formula,
h = a (1 - (n/m)^2), with n/m the ratio of the opening's area to the pipe's; his three measured drops are checked
against the formula below.

Render:  manim -qh --frame_rate 30 episodes/I068_bernoulli_feud.py BernoulliFeud
Then:    scripts/finish_video.sh media/videos/I068_bernoulli_feud/1080p30/BernoulliFeud.mp4 out/I068_bernoulli_feud.mp4
Thumb:   manim -qh -s episodes/I068_bernoulli_feud.py BernoulliFeudThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I068_bernoulli_feud.py BernoulliFeudShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Hydrodynamica": "hˌaɪdɹoʊdaɪnˈæmɪkə",
    "Hydraulica": "haɪdɹˈɔːlɪkə",
    "Johann's": "jˈoʊhɑːnz",
    "Johann": "jˈoʊhɑːn",
    "Basel": "bˈɑːzəl",
    "live force": "lˈaɪv fˈɔːɹs",
    "Venturi": "vɛntˈʊɹi",
    "pitot": "pˈiːtoʊ",
    "Leonhard": "lˈeɪɔnhɑːɹt",
})

# ---------------- Daniel's numbers, checked ----------------
# Box water height AF = 9 pollicares 7 lines = 115 lines (12 lines to the inch); pipe diameter 7 lines.
A_LINES = 9 * 12 + 7
PIPE_D = 7.0


def drop(hole_d):
    """Predicted fall of the water in the glass tube, in lines: a (n/m)^2, areas from diameters."""
    return A_LINES * (hole_d / PIPE_D) ** 4


EXPS = [(2.2, "just over 1 line", drop(2.2)), (3.4, "6 2/3 lines", drop(3.4)), (5.0, "28 lines", drop(5.0))]
assert 1.0 < drop(2.2) < 1.2                  # observed 'a little more than one line'
assert 6.2 < drop(3.4) < 6.6                  # observed 6 2/3 (hole '3 2/5 lines or a little greater')
assert 29 < drop(5.0) < 30.5                  # observed 28; Daniel predicted 'around 29' (hole 'five lines, or somewhat less')


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


WATER = "#b9cbc6"
WATER_DEEP = "#8fb0aa"


class Rig(VGroup):
    """Daniel's apparatus, schematic: a box of water, a horizontal pipe near its bottom, a glass tube standing on the
    pipe, a cap with an opening at the pipe's end. Local units, mapped by origin + s * (x, y).
    self.r is the area ratio n/m of the opening (0 = covered). The glass level is a (1 - r^2) above the pipe's axis."""

    def __init__(self, origin=P(0, 0), s=1.0, budget=False, particles=True, glass_top=3.6, gw=0.09, **kw):
        super().__init__(**kw)
        self.o, self.s = np.array(origin, dtype=float), s
        self.r = ValueTracker(0.0)
        self.axis_y, self.surface_y, self.half = 0.2, 3.0, 0.16
        self.a = self.surface_y - self.axis_y
        self.gx, self.gw = 2.2, gw
        self.end_x = 4.6
        L = self.L
        sw = 2.2 * s + 0.4
        box = VGroup(
            Polygon(L(-3.6, 3.7), L(-3.6, -0.3), L(0, -0.3), L(0, 0.04), L(-0.12, 0.04), L(-0.12, -0.18),
                    L(-3.48, -0.18), L(-3.48, 3.7), fill_color=SEPIA, fill_opacity=0.55, stroke_color=INK,
                    stroke_width=sw),
            Polygon(L(-0.12, 0.36), L(-0.12, 3.7), L(0, 3.7), L(0, 0.36), fill_color=SEPIA, fill_opacity=0.55,
                    stroke_color=INK, stroke_width=sw),
        )
        water = Polygon(L(-3.48, -0.18), L(-3.48, self.surface_y), L(-0.12, self.surface_y), L(-0.12, -0.18),
                        fill_color=WATER, fill_opacity=0.85, stroke_width=0)
        ripples = VGroup(*[Line(L(x, self.surface_y), L(x + 0.5, self.surface_y), color=BLUE_INK,
                                stroke_width=sw * 0.6) for x in (-3.3, -2.4, -1.5, -0.7)])
        pipe_water = Polygon(L(-0.12, self.axis_y - self.half), L(self.end_x, self.axis_y - self.half),
                             L(self.end_x, self.axis_y + self.half), L(-0.12, self.axis_y + self.half),
                             fill_color=WATER, fill_opacity=0.85, stroke_width=0)
        pipe = VGroup(
            Line(L(0, self.axis_y + self.half), L(self.gx - self.gw, self.axis_y + self.half), color=INK,
                 stroke_width=sw * 1.3),
            Line(L(self.gx + self.gw, self.axis_y + self.half), L(self.end_x, self.axis_y + self.half), color=INK,
                 stroke_width=sw * 1.3),
            Line(L(0, self.axis_y - self.half), L(self.end_x, self.axis_y - self.half), color=INK,
                 stroke_width=sw * 1.3),
        )
        top = glass_top
        glass = VGroup(Line(L(self.gx - self.gw, self.axis_y + self.half), L(self.gx - self.gw, top), color=INK,
                            stroke_width=sw * 0.8),
                       Line(L(self.gx + self.gw, self.axis_y + self.half), L(self.gx + self.gw, top), color=INK,
                            stroke_width=sw * 0.8))
        self.level_line = DashedLine(L(-0.05, self.surface_y), L(self.gx + 0.5, self.surface_y), color=FADED,
                                     stroke_width=sw * 0.6, dash_length=0.08 * s)

        def column():
            h = self.level()
            y0 = self.axis_y + self.half
            y1 = self.axis_y + h
            if y1 <= y0 + 0.005:
                return VMobject()
            return Polygon(L(self.gx - self.gw, y0), L(self.gx - self.gw, y1), L(self.gx + self.gw, y1),
                           L(self.gx + self.gw, y0), fill_color=WATER_DEEP, fill_opacity=1, stroke_width=0)

        def meniscus():
            y1 = self.axis_y + self.level()
            return Line(L(self.gx - self.gw - 0.12, y1), L(self.gx + self.gw + 0.12, y1), color=BLUE_INK,
                        stroke_width=sw * 1.2)

        def cap():
            op = self.half * np.sqrt(max(self.r.get_value(), 0.0))
            x0, x1 = self.end_x, self.end_x + 0.1
            g = VGroup()
            for lo, hi in ((self.axis_y - self.half - 0.06, self.axis_y - op),
                           (self.axis_y + op, self.axis_y + self.half + 0.06)):
                if hi - lo > 0.004:
                    g.add(Polygon(L(x0, lo), L(x1, lo), L(x1, hi), L(x0, hi), fill_color=INK, fill_opacity=1,
                                  stroke_width=0))
            return g

        def jet():
            r = self.r.get_value()
            if r < 0.005:
                return VMobject()
            op = self.half * np.sqrt(r)
            us = np.linspace(0, 1, 30)
            top_pts = [L(self.end_x + 0.1 + 1.5 * u, self.axis_y + op - 1.2 * u * u) for u in us]
            bot_pts = [L(self.end_x + 0.1 + 1.5 * u, self.axis_y - op - 1.2 * u * u) for u in us]
            return Polygon(*top_pts, *bot_pts[::-1], fill_color=WATER_DEEP, fill_opacity=0.8, stroke_width=0)

        self.column = always_redraw(column)
        self.meniscus = always_redraw(meniscus)
        self.cap = always_redraw(cap)
        self.jet = always_redraw(jet)
        self.add(water, ripples, pipe_water, self.column, box, pipe, glass, self.meniscus, self.cap, self.jet)
        self.box, self.water, self.pipe, self.glass = box, water, pipe, glass

        # flow particles: in the pipe at speed r * v, in the jet at speed v
        self.dots = VGroup()
        if particles:
            rng = np.random.default_rng(7)
            self.ph = list(rng.uniform(0, 1, 14))
            self.yo = list(rng.uniform(-0.6, 0.6, 14))
            self.jph = list(np.linspace(0, 1, 7, endpoint=False))
            for _ in range(14 + 7):
                self.dots.add(Dot(self.o, radius=0.035 * s + 0.01, color=BLUE_INK))
            self.dots.add_updater(self._move)
            self.add(self.dots)
        self.budget = VGroup()
        if budget:
            bx = 2.95

            def bar():
                h = self.level()
                g = VGroup(Polygon(L(bx, self.axis_y), L(bx + 0.26, self.axis_y), L(bx + 0.26, self.axis_y + h),
                                   L(bx, self.axis_y + h), fill_color=SEPIA, fill_opacity=0.75, stroke_color=INK,
                                   stroke_width=1.2))
                if self.a - h > 0.01:
                    g.add(Polygon(L(bx, self.axis_y + h), L(bx + 0.26, self.axis_y + h),
                                  L(bx + 0.26, self.surface_y), L(bx, self.surface_y), fill_color=RED_INK,
                                  fill_opacity=0.75, stroke_color=INK, stroke_width=1.2))
                return g
            self.budget = always_redraw(bar)
        self.bx = 2.95

    def L(self, x, y):
        return self.o + self.s * P(x, y)

    def level(self):
        r = self.r.get_value()
        return self.a * (1 - r * r)

    def _move(self, g, dt):
        r = self.r.get_value()
        v = 0.9
        for i in range(14):
            self.ph[i] = (self.ph[i] + dt * v * r * 1.4 / 4.6 * 3) % 1.0
            x = -0.1 + self.ph[i] * (self.end_x + 0.05)
            g[i].move_to(self.L(x, self.axis_y + self.yo[i] * self.half * 0.9))
            g[i].set_opacity(1 if r > 0.01 else 0.0)
        op = self.half * np.sqrt(max(r, 0))
        for j in range(7):
            k = 14 + j
            self.jph[j] = (self.jph[j] + dt * 1.3) % 1.0
            u = self.jph[j]
            g[k].move_to(self.L(self.end_x + 0.1 + 1.5 * u, self.axis_y - 1.2 * u * u))
            g[k].set_opacity((1 - u) if r > 0.01 else 0.0)

    def gp(self, y_local):
        """A point beside the glass tube at local height y above the axis."""
        return self.L(self.gx, self.axis_y + y_local)


def wig_cameo(scale=0.85, older=False):
    """Stylised 18th-century silhouette (not a likeness)."""
    c = cameo("wig", scale)
    if older:
        c[0].set_fill(color="#d3bf98")
    return c


def book(title, by, year, w=3.4, year_color=INK):
    t = VGroup(serif(title, 30, INK, bold=True), note(by, 17, SEPIA), serif(year, 28, year_color, bold=True)) \
        .arrange(DOWN, buff=0.16)
    box = RoundedRectangle(corner_radius=0.05, width=max(w, t.width + 0.5), height=t.height + 0.7,
                           fill_color="#e6d3ad", fill_opacity=1, stroke_color=INK, stroke_width=1.6)
    inner = RoundedRectangle(corner_radius=0.04, width=box.width - 0.18, height=box.height - 0.18,
                             stroke_color=SEPIA, stroke_width=0.8)
    return VGroup(box, inner, t.move_to(box))


class BernoulliFeud(NarratedScene):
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
        title = serif("The Bernoulli Family Feud", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("a father, a son, and why running water pushes less", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Olivier Darrigol, Worlds of Flow (2005)", 17).next_to(orn2, DOWN, buff=0.3)
        head = VGroup(series, orn1, title, sub, orn2, credit)
        line("Science Stories. The Bernoulli Family Feud.", FadeIn(series), Create(orn1), Write(title), run_time=1.6)
        self.play(FadeIn(sub), Create(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.6)
        self.play(clear(), FadeOut(head), run_time=0.8)

        # ================= hook: two books =================
        b1 = book("Hydrodynamica", "Daniel Bernoulli, son of Johann", "1738").move_to(P(-3.2, 0.6))
        line("In 1738, a book about moving water came out with an unusual line on its title page.",
             FadeIn(b1, shift=UP * 0.15), run_time=1.0)
        self.vo_wait()
        line("Daniel Bernoulli. Son of Johann.", Indicate(b1[2][1], color=RED_INK, scale_factor=1.15), run_time=1.0)
        self.vo_wait()
        b2 = book("Hydraulica", "Johann Bernoulli", "1732", year_color=RED_INK).move_to(P(3.2, 0.6))
        line("Soon after, Daniel's father, Johann, published a book on the same subject. And he dated it 1732.",
             FadeIn(b2, shift=UP * 0.15), run_time=1.0)
        self.vo_wait()
        six = serif("six years earlier", 26, RED_INK, italic=True).next_to(b2, DOWN, buff=0.3)
        line("Six years before his son's.", FadeIn(six), Indicate(b2[2][2], color=RED_INK, scale_factor=1.3),
             run_time=1.0)
        self.vo_wait()
        real = note("printed date 1732 · really published after 1738 (sources give 1739 to 1743)", 19, INK) \
            .move_to(P(0, -1.75))
        line("Historians agree that the date was false. Johann's book really appeared after Daniel's, though the "
             "sources disagree on the exact year.", FadeOut(six), FadeIn(real), run_time=1.0)
        self.vo_wait()
        line("Why would a famous mathematician backdate his own book? To understand that, we need the idea that "
             "father and son were fighting over.", run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(b1, b2, real)), run_time=0.7)

        # ================= Daniel and the question =================
        dan = wig_cameo(0.9).move_to(P(-4.6, 0.7))
        sil = note("silhouette stylised", 14).next_to(dan, DOWN, buff=0.1)
        name = VGroup(serif("Daniel Bernoulli", 44, INK, bold=True),
                      note("born 1700 · Academy of Sciences, Saint Petersburg · around 1729", 20, SEPIA)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(P(1.0, 1.9))
        line("Go back to Saint Petersburg, in Russia, around 1729. Daniel is twenty-nine, working at the city's new "
             "Academy of Sciences.", FadeIn(dan), FadeIn(sil), FadeIn(name), run_time=1.2)
        self.vo_wait()
        q = serif("Water runs through a pipe.", 34, INK).move_to(P(1.0, 0.2))
        q2 = serif("How hard does it push on the walls?", 38, RED_INK, italic=True).move_to(P(1.0, -0.6))
        line("He asks a question that sounds simple. When water runs through a pipe, how hard does it push on the "
             "pipe's walls?", FadeIn(q), run_time=0.9)
        part_wait(0.35)
        self.play(FadeIn(q2, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(q, q2, name, sil, dan)), run_time=0.8)

        # still water: depth arrows
        tank = Rectangle(width=3.2, height=3.0, stroke_color=INK, stroke_width=3).move_to(P(0, 0.2))
        tw = Rectangle(width=3.2, height=2.5, fill_color=WATER, fill_opacity=0.85, stroke_width=0) \
            .align_to(tank, DOWN).align_to(tank, LEFT)
        arrows = VGroup()
        for i, d in enumerate([0.5, 1.2, 1.9, 2.4]):
            y = tw.get_top()[1] - d
            arrows.add(Arrow(P(-1.6 + 0.02, y), P(-1.6 - 0.25 - 0.32 * d, y), buff=0, color=RED_INK,
                             stroke_width=4, max_tip_length_to_length_ratio=0.3))
        deep = note("deeper, harder push", 20, RED_INK).next_to(arrows, LEFT, buff=0.2)
        line("When the water stands still, the answer is easy. The push on a wall depends only on how deep the water "
             "is.", FadeIn(tw), Create(tank), run_time=1.0)
        part_wait(0.4)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.25), FadeIn(deep), run_time=1.2)
        self.vo_wait()
        line("But what happens once the water starts to move?", run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tank, tw, arrows, deep)), run_time=0.6)

        # ================= the rig =================
        rig = Rig(origin=P(-2.4, -1.45), s=1.0, budget=True)
        lab_box = note("box of water, about 9½ inches deep", 18, INK).move_to(rig.L(-1.8, 3.95))
        lab_pipe = note("short iron pipe", 18, INK).next_to(rig.L(1.0, 0.2 - 0.16), DOWN, buff=0.15)
        line("So he built an experiment. A wooden box of water, about nine and a half inches deep. Near the bottom, a "
             "short iron pipe sticks out sideways.", FadeIn(rig), FadeIn(lab_box), run_time=1.2)
        part_wait(0.5)
        self.play(FadeIn(lab_pipe), run_time=0.5)
        self.vo_wait()
        lab_glass = note("glass tube", 18, INK).next_to(rig.L(rig.gx + 0.1, 3.6), RIGHT, buff=0.12)
        line("In the middle of the pipe, he made a tiny hole, and stood a glass tube upright over it. The height "
             "of the water in the glass shows how hard the water pushes on the wall.", FadeIn(lab_glass),
             run_time=0.8)
        self.vo_wait()
        lab_cap = note("end covered", 18, INK).next_to(rig.L(4.7, 0.2), RIGHT, buff=0.15)
        line("Cover the end of the pipe, and the water in the glass tube rises to the same level as the box. Still "
             "water, full push.", FadeIn(lab_cap), Create(rig.level_line), run_time=0.9)
        self.vo_wait()
        line("Now let the water run. What happens in the glass tube?", FadeOut(lab_cap), run_time=0.6)
        self.vo_wait()
        guess = VGroup(note("your guess?", 20, SEPIA), serif("runs faster → pushes harder?", 24, INK, italic=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(4.3, 2.5))
        line("You might guess that the push gets stronger. Running water hits things harder, after all.",
             FadeIn(guess), run_time=0.8)
        self.vo_wait()
        line("Daniel predicted the opposite. And when he opened the pipe, the water in the glass tube fell.",
             run_time=0.6)
        part_wait(0.45)
        self.play(rig.r.animate.set_value(0.55), FadeOut(lab_pipe), run_time=2.2)
        self.vo_wait()
        fell = serif("it falls", 30, RED_INK, bold=True).move_to(P(4.3, 1.5))
        cross = Cross(guess[1], stroke_color=RED_INK, stroke_width=4)
        self.play(FadeIn(fell), Create(cross), run_time=0.8)
        self.wait(0.6)
        line("Why would moving water push less? Here is his reasoning, one step at a time.",
             FadeOut(VGroup(guess, fell, cross)), run_time=0.7)
        self.vo_wait()
        self.play(clear(), rig.r.animate.set_value(0.0), FadeOut(lab_box), FadeOut(lab_glass), run_time=0.8)

        # ================= live force =================
        right = 4.3
        hb = Rectangle(width=0.5, height=2.4, fill_color=SEPIA, fill_opacity=0.75, stroke_color=INK,
                       stroke_width=1.4)
        sb = Rectangle(width=0.5, height=0.01, fill_color=RED_INK, fill_opacity=0.75, stroke_color=INK,
                       stroke_width=1.4)
        base = P(right - 0.6, -0.9)
        hb.move_to(base + UP * 1.2)
        sb.move_to(base + RIGHT * 1.2).align_to(hb, DOWN)
        hl = note("height", 20, SEPIA).next_to(hb, DOWN, buff=0.15)
        sl = note("speed", 20, RED_INK).next_to(sb, DOWN, buff=0.15)
        ttl = serif("live force", 32, INK, bold=True).move_to(P(right, 2.55))
        ttl2 = note("(today: energy)", 20).next_to(ttl, DOWN, buff=0.08)
        line("Daniel thought about motion the way his father had taught him, with something they called live force. "
             "Today we would call it energy.", FadeIn(ttl), run_time=0.8)
        part_wait(0.6)
        self.play(FadeIn(ttl2), run_time=0.5)
        self.vo_wait()
        bars = VGroup(hb, sb, hl, sl)
        line("Water that falls through a height gains just enough speed to climb back up that same height. Height "
             "can be traded for speed, and speed for height.", FadeIn(hb), FadeIn(hl), FadeIn(sb), FadeIn(sl),
             run_time=0.8)
        part_wait(0.35)
        tall = Rectangle(width=0.5, height=2.4, fill_color=RED_INK, fill_opacity=0.75, stroke_color=INK,
                         stroke_width=1.4).move_to(sb).align_to(hb, DOWN)
        flat = Rectangle(width=0.5, height=0.01, fill_color=SEPIA, fill_opacity=0.75, stroke_color=INK,
                         stroke_width=1.4).move_to(hb).align_to(hb, DOWN)
        self.play(Transform(hb, flat), Transform(sb, tall), run_time=1.4)
        part_wait(0.3)
        self.play(Transform(hb, hb.copy().stretch_to_fit_height(2.4).align_to(flat, DOWN)),
                  Transform(sb, sb.copy().stretch_to_fit_height(0.01).align_to(flat, DOWN)), run_time=1.4)
        self.vo_wait()
        self.play(FadeOut(bars), run_time=0.5)

        line("Water leaving the end of the pipe has fallen through the whole depth of the box. All of that height "
             "has become speed.", rig.r.animate.set_value(0.55), run_time=1.6)
        self.vo_wait()
        mlab = note("m: area of the pipe", 20, INK).move_to(P(right + 0.3, 1.2))
        nlab = note("n: area of the opening", 20, RED_INK).move_to(P(right + 0.3, 0.75))
        line("Now look inside the pipe, before the end. The opening at the end is smaller than the pipe.",
             FadeIn(mlab), FadeIn(nlab), run_time=0.8)
        self.vo_wait()
        line("The same amount of water must pass every point each second. So in the wide pipe the water moves "
             "slowly, and at the narrow opening it rushes.", run_time=0.6)
        slow_l = note("slow", 22, BLUE_INK).next_to(rig.L(1.0, 0.36), UP, buff=0.1)
        fast_l = note("fast", 22, RED_INK).next_to(rig.L(5.4, -0.2), RIGHT, buff=0.1)
        part_wait(0.3)
        self.play(FadeIn(slow_l), run_time=0.5)
        part_wait(0.4)
        self.play(FadeIn(fast_l), run_time=0.5)
        self.vo_wait()
        self.play(FadeOut(VGroup(slow_l, fast_l, ttl, ttl2)), run_time=0.5)
        self.add(rig.budget)
        bl1 = note("left to push on the wall", 18, SEPIA).next_to(rig.L(rig.bx + 0.3, 0.9), RIGHT, buff=0.1)
        bl2 = note("spent on speed", 18, RED_INK).next_to(rig.L(rig.bx + 0.3, 2.75), RIGHT, buff=0.1)
        line("Slow water has used up only a little of the height. The rest is still there, and that is what pushes "
             "on the wall.", FadeIn(bl1), FadeIn(bl2), FadeOut(VGroup(mlab, nlab)),
             run_time=1.0)
        self.vo_wait()
        line("Open the end wider. The water in the pipe speeds up, more of the height is spent on speed, and less is "
             "left to push.", run_time=0.6)
        part_wait(0.3)
        self.play(rig.r.animate.set_value(0.8), run_time=2.0)
        self.play(rig.r.animate.set_value(0.4), run_time=1.6)
        self.vo_wait()
        law = serif("Where the flow speeds up, the pressure falls.", 30, RED_INK, bold=True).move_to(P(0.2, 2.95))
        line("Where the flow speeds up, the pressure falls.", FadeIn(law), run_time=0.8)
        self.vo_wait()
        self.wait(0.5)

        # formula
        self.remove(rig.budget)
        f = MathTex(r"h", r"=", r"a", r"\left(1-\left(\tfrac{n}{m}\right)^{2}\right)", font_size=46, color=INK) \
            .move_to(P(4.5, 0.9))
        f[0].set_color(BLUE_INK)
        fnote = VGroup(note("h: height in the glass tube", 17, BLUE_INK), note("a: depth of the box", 17, INK),
                       note("n/m: opening over pipe, by area", 17, RED_INK)).arrange(DOWN, buff=0.06,
                                                                                    aligned_edge=LEFT) \
            .next_to(f, DOWN, buff=0.25)
        line("Daniel turned this into a formula. The height in the glass tube is the depth of the box, times one, "
             "minus the square of the opening's area over the pipe's.", FadeOut(VGroup(bl1, bl2, law)),
             FadeIn(f), run_time=1.0)
        part_wait(0.4)
        self.play(FadeIn(fnote), run_time=0.7)
        self.vo_wait()
        line("With the end covered, the ratio is zero, and the water stands at full height.",
             rig.r.animate.set_value(0.0), run_time=1.6)
        self.vo_wait()
        line("With the end wide open, the ratio is one, and the push on the wall disappears.",
             rig.r.animate.set_value(1.0), run_time=2.0)
        self.vo_wait()
        self.play(clear(), rig.r.animate.set_value(0.0), FadeOut(VGroup(f, fnote)), run_time=0.8)

        # ================= the test =================
        rig2 = Rig(origin=P(-4.0, -1.6), s=0.62)
        self.play(FadeOut(rig), FadeOut(rig.level_line), FadeIn(rig2), run_time=1.0)
        rig.dots.clear_updaters()
        self.remove(rig)
        caps = note("caps with holes of different sizes", 18, INK).move_to(P(-3.6, 1.2))
        line("Then he tested it in front of the Academy. He fitted the end of the pipe with caps that had holes of "
             "different sizes, and measured how far the water in the glass tube fell.", FadeIn(caps), run_time=0.9)
        self.vo_wait()
        xs = [1.0, 3.25, 5.35]
        heads = VGroup(serif("hole", 22, SEPIA, bold=True).move_to(P(xs[0], 2.3)),
                       serif("measured fall", 22, SEPIA, bold=True).move_to(P(xs[1], 2.3)),
                       serif("formula", 22, SEPIA, bold=True).move_to(P(xs[2], 2.3)))
        rules = VGroup(*[Line(P(0.05, 2.0 - i * 0.62), P(6.35, 2.0 - i * 0.62), color=FADED, stroke_width=0.8)
                         for i in range(4)])
        unit = note("1 line = 1/12 inch · pipe 7 lines wide · water 115 lines deep", 17).move_to(P(3.2, -0.75))
        line("He measured in lines. One line is a twelfth of an inch.", FadeIn(heads), FadeIn(rules), FadeIn(unit),
             run_time=0.8)
        self.vo_wait()
        preds = ["about 1.1", "about 6.4", "about 30"]
        holes = ["2 1/5 lines", "3 2/5 lines", "about 5 lines"]
        rvals = [(2.2 / 7) ** 2, (3.4 / 7) ** 2, (5.0 / 7) ** 2]

        def exp_row(i):
            y = 2.0 - (i + 0.5) * 0.62
            return VGroup(serif(holes[i], 22, INK).move_to(P(xs[0], y)),
                          serif(EXPS[i][1], 22, INK, bold=True).move_to(P(xs[1], y)),
                          serif(preds[i] if i < 2 else "his: about 29", 22, RED_INK).move_to(P(xs[2], y)))

        def show_row(row):
            part_wait(0.35)
            self.play(FadeIn(row[1]), run_time=0.5)
            part_wait(0.5)
            self.play(FadeIn(row[2]), run_time=0.5)
            self.vo_wait()

        rows = [exp_row(i) for i in range(3)]
        line("With the smallest hole, the water fell a little more than one line. The formula gives about one.",
             rig2.r.animate.set_value(rvals[0]), FadeIn(rows[0][0]), run_time=1.2)
        show_row(rows[0])
        line("With a middle hole, it fell six and two thirds lines. The formula gives a little over six.",
             rig2.r.animate.set_value(rvals[1]), FadeIn(rows[1][0]), run_time=1.2)
        show_row(rows[1])
        line("With the largest hole, it fell twenty-eight lines. Daniel's own prediction was about twenty-nine.",
             rig2.r.animate.set_value(rvals[2]), FadeIn(rows[2][0]), run_time=1.2)
        show_row(rows[2])
        line("Running water pushes on the walls less, not more. That is the heart of what we now call Bernoulli's "
             "principle.", run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(caps, heads, rules, unit, *rows)), rig2.r.animate.set_value(0.0),
                  run_time=0.8)
        self.play(FadeOut(rig2), run_time=0.6)
        rig2.dots.clear_updaters()
        self.remove(rig2)

        # ================= the book and the feud =================
        b1 = book("Hydrodynamica", "Daniel Bernoulli, son of Johann", "1738").move_to(P(0, 0.4))
        line("Daniel spent years turning this into a whole book about moving fluids. He called it Hydrodynamica, and "
             "the field still carries that name.", FadeIn(b1, shift=UP * 0.15), run_time=1.0)
        self.vo_wait()
        self.play(b1.animate.scale(0.6).move_to(P(-4.8, -1.4)), run_time=0.7)
        jo = wig_cameo(0.75, older=True).move_to(P(1.8, 0.9))
        jo[2].flip(UP)          # father and son face each other
        da = wig_cameo(0.75).move_to(P(-1.8, 0.9))
        jo_n = serif("Johann", 26, INK, bold=True).next_to(jo, DOWN, buff=0.12)
        da_n = serif("Daniel", 26, INK, bold=True).next_to(da, DOWN, buff=0.12)
        prize = VGroup(spaced("Paris Academy prize · 1734", 18, SEPIA),
                       serif("joint winners", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.1).move_to(P(0, 2.95))
        line("He had almost finished it in 1734, when father and son both entered the prize competition of the Paris "
             "Academy of Sciences. The two entries were declared joint winners.", FadeIn(da), FadeIn(jo),
             FadeIn(jo_n), FadeIn(da_n), run_time=1.0)
        part_wait(0.5)
        self.play(FadeIn(prize), run_time=0.7)
        self.vo_wait()
        door = VGroup(Rectangle(width=1.0, height=1.7, fill_color=SEPIA, fill_opacity=0.6, stroke_color=INK,
                                stroke_width=2),
                      Dot(radius=0.05, color=INK).shift(RIGHT * 0.3)).move_to(P(4.6, -0.9))
        house = note("his father's house: closed to him", 18, RED_INK).next_to(door, DOWN, buff=0.12)
        line("Johann was furious that his son had been ranked as his equal. Daniel, now back home in Basel, found "
             "himself banned from his father's house.", FadeIn(door), run_time=1.0)
        self.play(jo[2].animate.flip(UP), run_time=0.8)
        part_wait(0.5)
        self.play(FadeIn(house), run_time=0.6)
        self.vo_wait()
        self.wait(0.6)
        self.play(FadeOut(VGroup(prize, door, house)), b1.animate.scale(1 / 0.6).move_to(P(-3.2, -1.2)),
                  FadeOut(VGroup(da, jo, da_n, jo_n)), run_time=0.8)
        b2 = book("Hydraulica", "Johann Bernoulli", "1732", year_color=RED_INK).move_to(P(3.2, -1.2))
        arrow = Arrow(b2.get_left(), b1.get_right(), buff=0.2, color=RED_INK, stroke_width=5)
        looks = note("made to look first", 20, RED_INK).next_to(arrow, UP, buff=0.15)
        line("Then came Hydraulica, with its false date of 1732. It made it look as if Daniel had learned from his "
             "father, and not the other way round.", FadeIn(b2), run_time=0.9)
        part_wait(0.4)
        self.play(GrowArrow(arrow), FadeIn(looks), run_time=0.8)
        self.vo_wait()
        prog = note("Hydraulica still marked real progress, and it helped inspire Euler", 19, INK) \
            .move_to(P(0, 1.5))
        line("Still, Johann's book was not empty. Historians credit it with real progress, and it helped inspire "
             "Leonhard Euler.", FadeIn(prog), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(b1, b2, arrow, looks, prog)), run_time=0.7)

        # ================= Euler, 1752 =================
        eu = MathTex(r"p", r"+", r"\tfrac{1}{2}\rho v^{2}", r"+", r"\rho g z", r"=", r"\text{constant}",
                     font_size=60, color=INK).move_to(P(0, 1.1))
        eu[0].set_color(BLUE_INK)
        eu[2].set_color(RED_INK)
        yr = VGroup(serif("Leonhard Euler", 30, INK, bold=True), note("1752", 22, SEPIA)).arrange(RIGHT, buff=0.3) \
            .move_to(P(0, 2.6))
        cond = note("along the flow, for steady flow without friction", 19).next_to(eu, DOWN, buff=0.35)
        line("In 1752, Euler wrote the law in the form we use today. Pressure, plus half the density times the speed "
             "squared, stays the same along the flow.", FadeIn(yr), Write(eu), run_time=1.6)
        part_wait(0.5)
        self.play(FadeIn(cond), run_time=0.6)
        self.vo_wait()
        nm = serif("Bernoulli's equation", 36, RED_INK, italic=True).move_to(P(0, -1.0))
        line("But it is Daniel's name that it carries.", FadeIn(nm), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(eu, yr, cond, nm)), run_time=0.6)

        # ================= why it matters now: Venturi and pitot =================
        # Venturi: a pipe with a throat, two standing tubes (schematic)
        def vy(x):
            return 0.55 - 0.3 * np.exp(-((x + 3.2) / 0.55) ** 2)
        xsv = np.linspace(-6.0, -0.4, 60)
        top = VMobject(color=INK, stroke_width=3).set_points_smoothly([P(x, -0.4 + vy(x)) for x in xsv])
        bot = VMobject(color=INK, stroke_width=3).set_points_smoothly([P(x, -0.4 - vy(x)) for x in xsv])
        fill = Polygon(*[P(x, -0.4 + vy(x)) for x in xsv], *[P(x, -0.4 - vy(x)) for x in xsv[::-1]],
                       fill_color=WATER, fill_opacity=0.8, stroke_width=0)
        tubes = VGroup()
        for x, h in ((-5.0, 1.9), (-3.2, 0.9)):
            yb = -0.4 + vy(x)
            tubes.add(VGroup(Line(P(x - 0.08, yb), P(x - 0.08, 2.4), color=INK, stroke_width=2),
                             Line(P(x + 0.08, yb), P(x + 0.08, 2.4), color=INK, stroke_width=2),
                             Rectangle(width=0.16, height=h, fill_color=WATER_DEEP, fill_opacity=1, stroke_width=0)
                             .move_to(P(x, yb + h / 2))))
        dh = DoubleArrow(P(-4.4, -0.4 + vy(-5.0) + 1.9), P(-4.4, -0.4 + vy(-3.2) + 0.9), buff=0, color=RED_INK,
                         stroke_width=3, tip_length=0.15)
        vlab = VGroup(serif("Venturi meter", 26, INK, bold=True), note("the drop at the throat gives the flow", 18)) \
            .arrange(DOWN, buff=0.06).move_to(P(-3.2, -1.65))
        ven = VGroup(fill, top, bot, tubes, dh, vlab)
        line("And it is all around you. The Venturi meter measures the flow in a pipe from the pressure drop at a narrow "
             "throat.", FadeIn(ven, lag_ratio=0.1), run_time=1.4)
        self.vo_wait()
        # pitot: an aircraft nose with a forward-facing tube (schematic)
        nose = VMobject(fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=2.5) \
            .set_points_smoothly([P(6.2, 0.5), P(3.4, 0.45), P(2.2, 0.0), P(3.4, -0.45), P(6.2, -0.5)])
        tube = VGroup(Line(P(2.6, 0.32), P(1.6, 0.32), color=INK, stroke_width=4),
                      Line(P(3.0, 0.25), P(2.6, 0.32), color=INK, stroke_width=3))
        air = VGroup(*[Arrow(P(0.2, y), P(1.2, y), buff=0, color=BLUE_INK, stroke_width=2.5,
                             max_tip_length_to_length_ratio=0.2) for y in (0.9, 0.32, -0.3)])
        plab = VGroup(serif("pitot tube", 26, INK, bold=True),
                      note("moving air against still: the airspeed", 18)).arrange(DOWN, buff=0.06) \
            .move_to(P(3.3, -1.65))
        pit = VGroup(air, nose, tube, plab)
        line("And the small tube on an aircraft's nose, the pitot tube, compares the pressure of air rammed to a stop "
             "with the pressure of the air flowing past, to tell the pilots how fast they are flying.",
             FadeIn(pit, lag_ratio=0.1), run_time=1.4)
        self.vo_wait()
        schem = note("schematics", 15).move_to(P(0, 2.95))
        self.play(FadeIn(schem), run_time=0.3)
        self.wait(0.3)
        self.play(clear(), FadeOut(VGroup(ven, pit, schem)), run_time=0.7)

        # ================= try it yourself =================
        tiy = VGroup(spaced("Try it yourself", 24, RED_INK), ornament(3.0)).arrange(DOWN, buff=0.15) \
            .move_to(P(0, 2.8))
        # bottle (schematic)
        bo = P(-5.2, -0.4)
        bottle = VGroup(
            RoundedRectangle(corner_radius=0.25, width=1.8, height=3.2, stroke_color=INK, stroke_width=3)
            .move_to(bo + UP * 0.6),
            Rectangle(width=0.6, height=0.4, stroke_color=INK, stroke_width=3).move_to(bo + UP * 2.4),
        )
        bwater = RoundedRectangle(corner_radius=0.2, width=1.7, height=2.6, fill_color=WATER, fill_opacity=0.85,
                                  stroke_width=0).move_to(bo + UP * 0.3)
        sy = bo[1] - 0.75
        straw = VGroup(Rectangle(width=2.6, height=0.18, fill_color=WATER, fill_opacity=0.85, stroke_color=INK,
                                 stroke_width=2).move_to(P(bo[0] + 0.9 + 1.3, sy)))
        up_x = bo[0] + 2.0
        upstraw = VGroup(Line(P(up_x - 0.08, sy + 0.09), P(up_x - 0.08, sy + 2.8), color=INK, stroke_width=2),
                         Line(P(up_x + 0.08, sy + 0.09), P(up_x + 0.08, sy + 2.8), color=INK, stroke_width=2))
        lvl = ValueTracker(bwater.get_top()[1])
        upwater = always_redraw(lambda: Rectangle(width=0.16, height=max(0.01, lvl.get_value() - sy - 0.09),
                                                  fill_color=WATER_DEEP, fill_opacity=1, stroke_width=0)
                                .move_to(P(up_x, (lvl.get_value() + sy + 0.09) / 2)))
        finger = Circle(radius=0.17, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=2) \
            .move_to(P(bo[0] + 3.4, sy))
        glue = VGroup(Dot(P(bo[0] + 0.9, sy), radius=0.12, color=SEPIA), Dot(P(up_x, sy + 0.12), radius=0.1,
                                                                              color=SEPIA))
        steps = VGroup(
            note("1. Push a straw through the bottle, low down; seal it", 22, INK),
            note("2. Prick its top; seal a second straw upright over it", 22, INK),
            note("3. Fill over a sink. Finger on the end: levels match", 22, INK),
            note("4. Let it run: the upright straw drops", 22, RED_INK),
            note("5. Tape the end, prick a small hole: it drops less", 22, INK),
            note("6. Compare with h = a(1 − (n/m)²); friction adds a bit", 22, SEPIA),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        if steps.width > 6.5:
            steps.scale_to_fit_width(6.5)
        steps.move_to(P(0, 0.2)).align_to(P(-0.3, 0), LEFT)
        line("Try it yourself. You can rebuild Daniel's experiment with a plastic bottle and two clear drinking "
             "straws.", FadeIn(tiy), FadeIn(bottle), run_time=0.9)
        self.vo_wait()
        line("Push one straw through the side of the bottle near the bottom, so that it sticks out flat, and seal "
             "around it with glue or putty.", FadeIn(straw), FadeIn(glue[0]), FadeIn(steps[0]), run_time=0.9)
        self.vo_wait()
        line("Make a small hole in the top of that straw, stand the second straw upright over it, and seal that "
             "too.", FadeIn(upstraw), FadeIn(glue[1]), FadeIn(steps[1]), run_time=0.9)
        self.vo_wait()
        line("Fill the bottle over a sink. With a finger over the end of the flat straw, the water in the upright "
             "straw climbs to the level in the bottle.", FadeIn(bwater), FadeIn(finger), FadeIn(upwater),
             FadeIn(steps[2]), run_time=1.0)
        self.vo_wait()
        jet2 = VMobject(color=WATER_DEEP, stroke_width=6).set_points_smoothly(
            [P(bo[0] + 3.5 + 0.9 * u, sy - 1.2 * u * u) for u in np.linspace(0, 1, 12)])
        line("Take your finger away, and watch it fall.", FadeOut(finger), FadeIn(steps[3]), run_time=0.6)
        self.play(lvl.animate.set_value(sy + 0.35), Create(jet2), run_time=1.6)
        self.vo_wait()
        tape = Rectangle(width=0.08, height=0.26, fill_color=INK, fill_opacity=1, stroke_width=0) \
            .move_to(P(bo[0] + 3.42, sy))
        jet3 = VMobject(color=WATER_DEEP, stroke_width=2).set_points_smoothly(
            [P(bo[0] + 3.5 + 1.2 * u, sy - 1.0 * u * u) for u in np.linspace(0, 1, 12)])
        line("Then tape over the end, prick a small hole in the tape, and see how much less it falls.",
             FadeIn(tape), FadeIn(steps[4]), Transform(jet2, jet3), lvl.animate.set_value(bwater.get_top()[1] - 0.25),
             run_time=1.4)
        self.vo_wait()
        line("Compare your drops with Daniel's formula. Real straws have friction, so expect the water to fall a "
             "little more than the formula says.", FadeIn(steps[5]), run_time=0.8)
        self.vo_wait()
        upwater.clear_updaters()
        self.play(clear(), FadeOut(VGroup(tiy, bottle, bwater, straw, upstraw, upwater, glue, tape, jet2, steps)),
                  run_time=0.7)

        # ================= close =================
        da = wig_cameo(0.7).move_to(P(-1.6, 1.1))
        jo = wig_cameo(0.7, older=True).move_to(P(1.6, 1.1))
        last = VGroup(serif("A father and a son who never fully made peace,", 30, INK),
                      serif("and an idea that kept the son's name.", 32, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.14).move_to(P(0, -1.45))
        line("Here were a father and a son who never fully made peace, and an idea that kept the son's name.",
             FadeIn(da), FadeIn(jo), FadeIn(last[0]), run_time=1.0)
        part_wait(0.45)
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(da, jo, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Olivier Darrigol, Worlds of Flow (2005) · sources in the episode notes", 17),
                     note("facts checked against MacTutor; the Dictionary of Scientific Biography; APS News (2020); "
                          "Bistafa's translation of Daniel's 1729 paper (arXiv, 2019); Wikipedia", 16),
                     note("silhouettes stylised · apparatus, Venturi meter and pitot tube are schematics · the glass "
                          "level follows Daniel's formula · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class BernoulliFeudThumb(Scene):
    """Still: manim -qh -s episodes/I068_bernoulli_feud.py BernoulliFeudThumb
    Left: the rig covered (glass tube full) -> red arrow -> the rig running (glass tube low), formula in red beneath.
    Right: title, red hook (1738 vs 'dated 1732'), three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        r1 = Rig(origin=P(-5.0, 1.05), s=0.42, particles=False, gw=0.2)
        r2 = Rig(origin=P(-5.0, -2.15), s=0.42, particles=False, gw=0.2)
        r2.r.set_value(0.62)
        for rg in (r1, r2):
            rg.update()
            rg.level_line.set_stroke(width=2)
        l1 = serif("still: full push", 26, INK, bold=True).move_to(P(-1.55, 2.55))
        l2 = serif("running: it falls", 26, RED_INK, bold=True).move_to(P(-1.55, -0.65))
        arrow = Arrow(P(-3.5, 0.75), P(-3.5, -0.2), color=RED_INK, stroke_width=9, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        self.add(r1, r2, r1.level_line, r2.level_line, l1, l2, arrow)
        eq = MathTex(r"h = a\left(1-\left(\tfrac{n}{m}\right)^{2}\right)", font_size=44, color=RED_INK) \
            .move_to(P(-2.5, -3.05))
        self.add(eq)
        t1 = serif("Bernoulli", 76, INK, bold=True)
        t2 = serif("vs Bernoulli", 76, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook = VGroup(serif("dated “1732”", 46, RED_INK, bold=True),
                      serif("printed after 1738", 36, INK, bold=True)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        subs = VGroup(serif("why running water pushes less", 28, INK, italic=True),
                      serif("a backdated book, a banned son", 28, SEPIA, italic=True),
                      serif("Saint Petersburg and Basel, 1729–1738", 26, FADED, italic=True)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.34, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.3, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 6.0))
        block.move_to([3.4, 0, 0]).align_to(np.array([0.45, 0, 0]), LEFT)
        self.add(block)


class BernoulliFeudShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I068_bernoulli_feud.py BernoulliFeudShort"""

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

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        top = VGroup(serif("The Bernoulli Feud", 26, RED_INK, bold=True),
                     note("Saint Petersburg · around 1729", 15, INK)).arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        dan = wig_cameo(0.5).move_to(P(0, 1.3))
        sil = note("silhouette stylised", 11).next_to(dan, DOWN, buff=0.05)
        line("Around 1729, Daniel Bernoulli asked a simple question. When water runs through a pipe, how hard does it "
             "push on the walls?", FadeIn(top), FadeIn(dan), FadeIn(sil), run_time=1.0)
        self.vo_wait()
        rig = Rig(origin=P(-0.47, -0.45), s=0.37, gw=0.17)
        line("He stood a glass tube on a pipe. With the end covered, the water in the glass climbed to the level in "
             "the box.", FadeOut(dan), FadeOut(sil), FadeIn(rig), run_time=1.0)
        self.add(rig)
        self.play(Create(rig.level_line), run_time=0.6)
        self.vo_wait()
        line("Then he let the water run. You might guess the push gets stronger.", run_time=0.7)
        self.vo_wait()
        line("Instead, the water in the glass tube fell.", rig.r.animate.set_value(0.6), run_time=2.0)
        self.vo_wait()
        b2 = VGroup(serif("Hydraulica", 22, INK, bold=True), serif("dated 1732", 22, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.05)
        b2 = VGroup(RoundedRectangle(corner_radius=0.04, width=b2.width + 0.4, height=b2.height + 0.3,
                                     fill_color="#e6d3ad", fill_opacity=1, stroke_color=INK, stroke_width=1.2),
                    b2).move_to(P(0, 1.75))
        b2[1].move_to(b2[0])
        line("Years later, his father published a book on the same subject, and dated it six years before his son's.",
             FadeIn(b2, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        q = serif("?", 44, RED_INK, bold=True).move_to(P(1.6, 1.75))
        line("Why does running water push less? And why would a father backdate a book?", FadeIn(q, scale=1.4),
             run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("The Bernoulli Family Feud", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 1.75)).set_z_index(6)
        self.wait(0.5)
        line("The full story is on the channel.", FadeOut(b2), FadeOut(q), FadeIn(full, shift=UP * 0.1),
             rig.r.animate.set_value(0.0), run_time=0.9)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.2)


# ---------------- thumbnail v2: engraved streamlines (owner's request, 2026-12-16: more artsy and curvy) ----------------
def _w(x):
    """Pipe half-width: wide on the left, narrowing smoothly to the opening at x = -1.2."""
    t = np.clip((x + 5.2) / 4.0, 0, 1)
    t = t * t * (3 - 2 * t)
    return 1.15 - (1.15 - 0.2) * t


class BernoulliFeudThumbFlow(Scene):
    """Still: manim -qh -s episodes/I068_bernoulli_feud.py BernoulliFeudThumbFlow
    Left: engraved streamlines bunching into the pipe's opening and arcing out as a jet; a glass tube on the pipe whose
    water sits below the still level (dashed), with p + 1/2 rho v^2 = constant beneath. Right: father and son facing
    each other, title, red hook, three italic lines. Schematic: the drop in the tube is drawn larger than to scale."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        yc, x0, xn = 0.15, -6.5, -1.2
        xs = np.linspace(x0, xn, 90)
        lines = VGroup()
        n = 17
        for i in range(n):
            s = -0.88 + 1.76 * i / (n - 1)
            pts = [P(x, yc + s * _w(x)) for x in xs]
            u_end = 1.05 + 0.22 * np.cos(2.3 * i) ** 2          # ragged spray: lines end at different points
            us = np.linspace(0, u_end, 40)[1:]
            pts += [P(xn + 1.45 * u, yc + s * 0.2 * (1 + 2.2 * u * u) - 0.95 * u * u) for u in us]
            mid = abs(s) < 0.06
            col = RED_INK if mid else (SEPIA if i % 2 else INK)
            ln = VMobject(stroke_color=col, stroke_width=3.2 if mid else 1.6, stroke_opacity=0.95 if mid else 0.75)
            ln.set_points_smoothly(pts)
            lines.add(ln)
        # the jet fades as it falls: overlay paper-coloured gradient strokes
        walls = VGroup()
        for sg in (1, -1):
            wall = VMobject(stroke_color=INK, stroke_width=4.5).set_points_smoothly(
                [P(x, yc + sg * (_w(x) + 0.06)) for x in xs])
            hatch = VGroup(*[Line(P(x, yc + sg * (_w(x) + 0.06)), P(x - 0.12, yc + sg * (_w(x) + 0.2)),
                                  color=INK, stroke_width=1.1, stroke_opacity=0.6)
                             for x in np.linspace(x0 + 0.1, xn - 0.05, 34)])
            walls.add(wall, hatch)
        lip = VGroup(Line(P(xn, yc + 0.26), P(xn, yc + 0.52), color=INK, stroke_width=4.5),
                     Line(P(xn, yc - 0.26), P(xn, yc - 0.52), color=INK, stroke_width=4.5))
        # glass tube standing on the pipe over the narrowing part
        gx = -3.6
        top_y = yc + _w(gx) + 0.06
        still_y, run_y = 3.15, 2.05
        gw = 0.13
        glass = VGroup(Line(P(gx - gw, top_y), P(gx - gw, 3.4), color=INK, stroke_width=2.4),
                       Line(P(gx + gw, top_y), P(gx + gw, 3.4), color=INK, stroke_width=2.4))
        col = Rectangle(width=2 * gw - 0.03, height=run_y - top_y, fill_color=BLUE_INK, fill_opacity=0.55,
                        stroke_width=0).move_to(P(gx, (run_y + top_y) / 2))
        men = Line(P(gx - gw - 0.1, run_y), P(gx + gw + 0.1, run_y), color=RED_INK, stroke_width=4)
        still = DashedLine(P(gx - 1.9, still_y), P(gx + 0.6, still_y), color=FADED, stroke_width=2,
                           dash_length=0.1)
        drop = Arrow(P(gx + 0.42, still_y - 0.02), P(gx + 0.42, run_y + 0.02), buff=0, color=RED_INK, stroke_width=6,
                     max_tip_length_to_length_ratio=0.3)
        l_still = serif("still water", 22, FADED, italic=True).next_to(still, UP, buff=0.08).align_to(still, LEFT)
        l_run = serif("running: it falls", 26, RED_INK, italic=True, bold=True).next_to(drop, RIGHT, buff=0.15) \
            .shift(DOWN * 0.15)
        slow = serif("slow", 24, INK, italic=True).move_to(P(-5.6, yc + 1.55))
        fast = serif("fast", 26, RED_INK, italic=True, bold=True).move_to(P(-0.2, yc + 0.55))
        eq = MathTex(r"p + \tfrac{1}{2}\rho v^{2} = \text{const}", font_size=50, color=RED_INK).move_to(P(-4.4, -2.65))
        self.add(lines, walls, lip, col, glass, men, still, drop, l_still, l_run, slow, fast, eq)

        # right: father and son, facing each other
        son = wig_cameo(0.42).move_to(P(1.55, 2.45))
        dad = wig_cameo(0.42, older=True).move_to(P(2.85, 2.45))
        dad[2].stretch(-1, 0)
        names = VGroup(serif("Daniel", 20, INK, bold=True).next_to(son, DOWN, buff=0.06),
                       serif("Johann", 20, INK, bold=True).next_to(dad, DOWN, buff=0.06))
        t1 = serif("Bernoulli", 76, INK, bold=True)
        t2 = serif("vs Bernoulli", 76, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook = VGroup(serif("son 1738", 40, INK, bold=True), serif("·", 40, FADED, bold=True),
                      serif("father “1732”", 40, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        subs = VGroup(serif("why running water pushes less", 28, INK, italic=True),
                      serif("a backdated book, a banned son", 28, SEPIA, italic=True),
                      serif("St Petersburg and Basel, 1729–1738", 26, FADED, italic=True)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.28, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.7))
        block.move_to([3.6, -0.75, 0]).align_to(P(0.85, 0), LEFT)
        VGroup(son, dad, names).align_to(block, LEFT)
        self.add(son, dad, names, block)
