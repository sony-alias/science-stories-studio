"""I029 A Margin Too Small (Fermat's Last Theorem), a Science Stories episode. v2 dark-mode engine.

Story after Simon Singh, Fermat's Enigma (1997). Script and sources: episodes/I029_script.md
Built to NIGHTLY.md (dark-mode visual contract), SCRIPT_STYLE.md (five-part arc, grouped beats, one voice speed,
0.7 s breaths) and .claude/skills/dark-mode-math-thumbnail/SKILL.md. No burnt-in subtitles.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I029_fermat_margin.py FermatMargin
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
             media/videos/I029_fermat_margin/1080p30/FermatMargin.mp4 out/I029_fermat_margin.mp4
Thumbs:  manim -qh -s episodes/I029_fermat_margin.py I029Thumb   (and I029ThumbB)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene
import dark_mode as dm  # noqa: E402
from dark_mode import *  # noqa: E402,F401,F403

wof.VOICE_SPEED = 0.93          # one speed for the whole episode (SCRIPT_STYLE.md); no LINE_SPEED overrides
TURN = 1.2                      # section turn (NIGHTLY.md 4b); beats get DarkScene.BREATH = 0.7 s

PRONOUNCE.update({
    "Pierre de Fermat": "pjˈɛɹ də fɛɹmˈɑː",
    "Diophantus's": "daɪˈɑːfəntəsᵻz",
    "Ernst Kummer": "ˈɛɹnst kˈʊmɚ",
    "Ken Ribet": "kˈɛn ɹɪbˈeɪ",
    "it wouldn't close": "ɪt wˈʊdənt klˈoʊz",      # heteronym: the voice said the adjective "kloʊs"
    # checked in the phonemes and said right as is (identity entries record the check, no audio change)
    "Fermat's": "Fermat's", "Fermat": "Fermat", "Arithmetica": "Arithmetica", "Euler": "Euler",
    "Yutaka Taniyama": "Yutaka Taniyama", "Goro Shimura": "Goro Shimura", "Japanese": "Japanese",
    "Gerhard Frey": "Gerhard Frey", "Frey": "Frey", "Andrew Wiles": "Andrew Wiles", "Wiles": "Wiles",
    "Isaac Newton Institute": "Isaac Newton Institute", "Cambridge": "Cambridge", "Richard Taylor": "Richard Taylor",
    "Annals of Mathematics": "Annals of Mathematics", "Eric Temple Bell": "Eric Temple Bell",
    "The Last Problem": "The Last Problem", "Greek": "Greek", "French": "French", "June": "June",
    "September": "September", "May": "May", "Last Theorem": "Last Theorem",
})

FG, DIM, ACT = dm.FG, dm.STRUCT_DIM, dm.STRUCT_ACTIVE
CORAL, EMER, GOLD, BG, VIOLET = dm.CORAL, dm.EMERALD, dm.GOLD, dm.DARK_BG, dm.VIOLET
SERIF = dm.DARK_SERIF
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (12, 35, 37), (9, 40, 41),
           (28, 45, 53), (11, 60, 61), (33, 56, 65), (16, 63, 65), (48, 55, 73), (13, 84, 85), (36, 77, 85)]
for _a, _b, _c in TRIPLES:
    assert _a * _a + _b * _b == _c * _c
assert 6 ** 3 + 8 ** 3 == 9 ** 3 - 1 == 728 and 9 ** 3 + 10 ** 3 == 12 ** 3 + 1 == 1729
REGULAR = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 43, 47, 53, 61, 71, 73, 79, 83, 89, 97]
IRREGULAR = [37, 59, 67]          # the irregular primes below 100 (MacTutor)
assert sorted(REGULAR + IRREGULAR) == [p for p in range(3, 100) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def P(x, y):
    return np.array([x, y, 0.0])


def plain_silhouette(scale=1.0):
    """dark_silhouette() without its glow: historical figures stay un-glowed (NIGHTLY.md step 5)."""
    s = dark_silhouette(scale)
    return VGroup(s[0], s[1][-1])


def fermat_curve(axes, n, color=ACT, width=3):
    """x^n + y^n = 1 in the first quadrant (rational points <-> whole-number solutions)."""
    return ParametricFunction(lambda t: axes.c2p(np.cos(t) ** (2 / n), np.sin(t) ** (2 / n)),
                              t_range=[0, PI / 2], color=color, stroke_width=width)


def page(w=3.6, h=4.6):
    """A blueprint book page: dim outline, text rows, and a narrow margin on the right."""
    box = Rectangle(width=w, height=h, stroke_color=DIM, stroke_width=1.6, fill_color=BG, fill_opacity=1)
    rows = VGroup(*[Line(P(-w / 2 + 0.3, h / 2 - 0.55 - 0.28 * i), P(w / 2 - 1.0 - (0.4 if i % 5 == 4 else 0),
                                                                     h / 2 - 0.55 - 0.28 * i),
                         stroke_color=DIM, stroke_width=1.4) for i in range(14)])
    rule = DashedLine(P(w / 2 - 0.82, h / 2 - 0.3), P(w / 2 - 0.82, -h / 2 + 0.3), color=DIM, stroke_width=1,
                      dash_length=0.06)
    return VGroup(box, rows, rule)


def scribble(center, rows=5, width=0.55):
    """Fermat's note as a few tiny hand-written strokes in the margin."""
    rng = np.random.default_rng(1637)
    g = VGroup()
    for r in range(rows):
        xs = np.linspace(-width / 2, width / 2, 14)
        pts = [center + P(x, -0.13 * r + 0.03 * np.sin(9 * x + r) + rng.uniform(-0.01, 0.01)) for x in xs]
        g.add(VMobject(stroke_color=ACT, stroke_width=1.6).set_points_smoothly(pts))
    return g


def elliptic_curve(ax, a=1.0, b=2.0, color=ACT, width=3):
    """y^2 = x(x - a)(x + b): the oval between -b and 0, and the branch from x = a."""
    def f(x):
        return x * (x - a) * (x + b)
    oval_x = np.linspace(-b, 0, 120)
    top = [ax.c2p(x, np.sqrt(max(f(x), 0))) for x in oval_x]
    oval = VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        top + [ax.c2p(x, -np.sqrt(max(f(x), 0))) for x in oval_x[::-1]])
    br_x = np.linspace(a, ax.x_range[1], 120)
    br_x = br_x[[f(x) <= ax.y_range[1] ** 2 for x in br_x]]
    branch = VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(
        [ax.c2p(x, -np.sqrt(f(x))) for x in br_x[::-1]] + [ax.c2p(x, np.sqrt(f(x))) for x in br_x])
    return VGroup(oval, branch)


def symmetry_disc(center, r=1.0):
    """An illustration of a modular form's symmetry: nested, rotated polygons (not a real plot)."""
    g = VGroup()
    for k in range(7):
        poly = RegularPolygon(n=6 + k, radius=r * (1 - 0.12 * k), stroke_color=VIOLET, stroke_width=1.3,
                              stroke_opacity=0.9 - 0.1 * k).rotate(k * PI / 11)
        g.add(poly)
    return g.move_to(center)


class FermatMargin(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Anomaly", "Brute Force", "Descent", "The Bridge", "Full Circle"]

    def turn(self):
        self.vo_wait()
        self.wait(max(0.0, TURN - self.VO_GAP))

    def construct(self):
        self.dark_setup()
        self.chapter(0)

        # ================= 1. COLD OPEN: a circle full of perfect points, a cube curve with none =================
        ax = Axes(x_range=[0, 1.15, 0.5], y_range=[0, 1.15, 0.5], x_length=4.4, y_length=4.4,
                  axis_config={"color": DIM, "stroke_width": 1.5, "include_ticks": False}).move_to(P(-3.0, 0.1))
        n_val = ValueTracker(2.0)
        curve = always_redraw(lambda: fermat_curve(ax, n_val.get_value()))
        pts = VGroup(*[glow_dot(ax.c2p(a / c, b / c), EMER, r=0.055) for a, b, c in TRIPLES]
                     + [glow_dot(ax.c2p(b / c, a / c), EMER, r=0.055) for a, b, c in TRIPLES])
        tri = VGroup(Line(ax.c2p(0, 0), ax.c2p(0.6, 0), color=FG, stroke_width=2),
                     Line(ax.c2p(0.6, 0), ax.c2p(0.6, 0.8), color=FG, stroke_width=2),
                     Line(ax.c2p(0, 0), ax.c2p(0.6, 0.8), color=FG, stroke_width=2))
        tri_l = VGroup(MathTex("3", font_size=30, color=FG).next_to(tri[0], DOWN, buff=0.12),
                       MathTex("4", font_size=30, color=FG).next_to(tri[1], RIGHT, buff=0.12),
                       MathTex("5", font_size=30, color=FG).move_to(ax.c2p(0.22, 0.5)))
        intro = "Here's a curve that's full of perfect points."
        self.say(intro + " Every dot on this circle comes from a right triangle with whole-number sides, like "
                 "three, four and five.")
        self.play(Create(ax), run_time=0.6)
        self.add(curve)
        self.play(LaggedStart(*[FadeIn(p, scale=1.8) for p in pts], lag_ratio=0.06), run_time=1.2)
        self.cue(intro)
        self.play(Create(tri), run_time=1.0)
        self.play(FadeIn(tri_l, lag_ratio=0.3), Indicate(pts[0], color=EMER, scale_factor=1.6), run_time=1.0)

        eq2 = MathTex("x^2", "+", "y^2", "=", "z^2", font_size=64, color=FG).move_to(P(3.3, 1.4))
        inf = VGroup(MathTex(r"\infty", font_size=60, color=EMER), dm.caps("whole-number answers", 14, EMER))\
            .arrange(RIGHT, buff=0.25).next_to(eq2, DOWN, buff=0.5)
        self.say("That's the equation x squared plus y squared equals z squared. It has infinitely many "
                 "whole-number answers.")
        self.play(Write(eq2), FadeOut(tri), FadeOut(tri_l), run_time=1.2)
        self.cue("That's the equation x squared plus y squared equals z squared.")
        self.play(FadeIn(inf, shift=UP * 0.1), run_time=0.8)

        eq3 = MathTex("x^3", "+", "y^3", "=", "z^3", font_size=64, color=FG).move_to(eq2)
        zero = VGroup(MathTex("0", font_size=60, color=CORAL), dm.caps("whole-number answers", 14, CORAL))\
            .arrange(RIGHT, buff=0.25).move_to(inf)
        self.say("Now change one number. Make the squares into cubes.")
        self.play(TransformMatchingTex(eq2, eq3), FadeOut(inf), run_time=1.0)
        self.vo_wait()                                    # wordless: watch the circle bend into the cube curve
        self.play(n_val.animate.set_value(3.0),
                  *[p.animate.set_color(CORAL).set_opacity(0.35) for p in pts], run_time=2.2, rate_func=smooth)

        self.say("Every single point falls off the curve. Search as far as you like, and you won't find one.")
        self.play(LaggedStart(*[p.animate.shift(DOWN * 0.12).set_opacity(0) for p in pts], lag_ratio=0.04),
                  FadeIn(zero, shift=UP * 0.1), run_time=2.0)
        self.play(Indicate(curve, color=ACT, scale_factor=1.0), run_time=1.0)
        self.turn()

        # Fermat and the margin
        sil = plain_silhouette(0.75).move_to(P(-5.0, 0.4))
        who = VGroup(dm.caps("Pierre de Fermat", 15, FG), dm.caps("Toulouse · 1630s", 12, ACT))\
            .arrange(DOWN, buff=0.1).next_to(sil, DOWN, buff=0.25)
        stl = dm.tag("silhouette stylised, not a likeness", 11).next_to(who, DOWN, buff=0.08)
        self.remove(curve)
        cube_curve = fermat_curve(ax, 3.0)
        self.add(cube_curve)
        fermat_s = ("In the sixteen-thirties, a French lawyer named Pierre de Fermat claimed it's never possible, "
                    "for cubes or for any higher power.")
        self.say(fermat_s)
        self.play(VGroup(ax, cube_curve).animate.scale(0.55).move_to(P(4.6, 2.2)).set_stroke(opacity=0.5),
                  FadeOut(zero), eq3.animate.scale(0.6).move_to(P(4.6, 0.35)), run_time=1.2)
        self.play(Create(sil), FadeIn(who), FadeIn(stl), run_time=1.4)
        gen = MathTex(r"x^n + y^n = z^n,\quad n > 2", font_size=40, color=FG).move_to(P(4.6, 0.35))
        self.play(ReplacementTransform(eq3, gen), run_time=1.0)

        book = page().move_to(P(-0.6, 0.3))
        btitle = dm.caps("Diophantus · Arithmetica", 12, dm.FAINT).next_to(book, UP, buff=0.15)
        note = scribble(book.get_right() + P(-0.42, 1.3))
        margin_s = "He wrote it in the margin of an ancient Greek book on numbers, Diophantus's Arithmetica."
        self.say(margin_s + " Then he added one infuriating line.")
        self.play(FadeIn(book), FadeIn(btitle), run_time=1.0)
        self.cue(margin_s)
        self.play(Create(note, lag_ratio=0.3), run_time=1.4)

        quote = VGroup(*[Text(t, font=SERIF, font_size=28, color=FG, slant=ITALIC)
                         for t in ("“I have a truly marvellous demonstration", "of this proposition, which this margin",
                                   "is too narrow to contain.”")]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        q_src = dm.tag("Fermat's note, in English translation", 12).next_to(quote, DOWN, buff=0.25, aligned_edge=LEFT)
        qcard = VGroup(quote, q_src).move_to(P(2.9, -2.0))
        narrow = quote[2][len("is"):len("istoonarrow")]
        accent = Line(narrow.get_corner(DL), narrow.get_corner(DR), color=GOLD, stroke_width=4).shift(DOWN * 0.08)
        self.say("His note said, I have a truly marvellous demonstration of this proposition, which this margin is "
                 "too narrow to contain.")
        self.play(note.animate.set_color(GOLD), run_time=0.4)
        self.play(TransformFromCopy(note, quote), FadeIn(q_src), run_time=1.6)
        self.play(Create(accent), note.animate.set_color(ACT), run_time=0.8)
        self.vo_wait()
        self.play(Indicate(quote[2], color=FG, scale_factor=1.04), run_time=1.0)

        title = Text("A Margin Too Small", font=SERIF, font_size=60, color=FG, weight=BOLD)
        t_rule = Line(LEFT * 3.4, RIGHT * 3.4, color=GOLD, stroke_width=2).next_to(title, DOWN, buff=0.3)
        t_sub = dm.caps("Fermat · 1630s   →   Wiles · 1995", 15, ACT).next_to(t_rule, DOWN, buff=0.3)
        tblock = VGroup(title, t_rule, t_sub).move_to(P(0, 0.3))
        self.say("Finding out what really fitted in that margin would take mathematicians more than three and a "
                 "half centuries.")
        self.play(FadeOut(VGroup(sil, who, stl, book, btitle, note, qcard, accent, ax, cube_curve, gen)),
                  run_time=1.0)
        self.play(Write(title), run_time=1.4)
        self.play(Create(dm.glow(t_rule, GOLD)), FadeIn(t_sub, shift=UP * 0.1), run_time=1.0)
        self.turn()
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (self.dots, self.tracker)], run_time=0.8)

        # ================= 2. THE NAIVE FIX: just search =================
        self.chapter(1)
        grid = VGroup(*[Dot(P(-5.6 + 0.36 * a, -2.6 + 0.36 * b), radius=0.04, color=DIM)
                        for a in range(1, 14) for b in range(1, 14) if b >= a])
        g_lab = VGroup(dm.caps("pairs tried", 12, dm.FAINT).move_to(P(-3.3, 2.4)))
        search_s = "So why not just search? Let's try cubes."
        self.say(search_s + " Pick two whole numbers, cube them, add them, and see if the total's a cube.")
        self.play(FadeIn(g_lab), run_time=0.4)
        self.play(LaggedStart(*[d.animate.set_color(ACT).scale(1.3) for d in grid], lag_ratio=0.01), run_time=1.5)
        self.cue(search_s)
        self.play(LaggedStart(*[d.animate.set_color(DIM).scale(1 / 1.3) for d in grid], lag_ratio=0.01),
                  run_time=1.6)

        def at(a, b):
            return P(-5.6 + 0.36 * a, -2.6 + 0.36 * b)

        m1 = VGroup(MathTex(r"6^3 + 8^3", "=", "728", font_size=44, color=FG),
                    MathTex(r"9^3", "=", "729", font_size=44, color=FG)).arrange(DOWN, buff=0.3, aligned_edge=RIGHT)
        m1.move_to(P(2.4, 1.2))
        off1 = MathTex(r"-1", font_size=44, color=CORAL).next_to(m1, RIGHT, buff=0.5)
        hit1 = glow_dot(at(6, 8), CORAL, r=0.07)
        six = "Six cubed plus eight cubed is seven hundred and twenty-eight."
        self.say(six + " Nine cubed is seven hundred and twenty-nine.")
        self.play(FadeIn(hit1, scale=2), FadeIn(m1[0]), run_time=1.0)
        self.cue(six)
        self.play(FadeIn(m1[1]), run_time=0.6)
        self.play(FadeIn(off1, scale=1.4), run_time=0.6)

        m2 = VGroup(MathTex(r"9^3 + 10^3", "=", "1729", font_size=44, color=FG),
                    MathTex(r"12^3", "=", "1728", font_size=44, color=FG)).arrange(DOWN, buff=0.3, aligned_edge=RIGHT)
        m2.move_to(P(2.4, -1.2))
        off2 = MathTex(r"+1", font_size=44, color=CORAL).next_to(m2, RIGHT, buff=0.5)
        hit2 = glow_dot(at(9, 10), CORAL, r=0.07)
        missed = "Missed by one."
        self.say(missed + " And nine cubed plus ten cubed makes one thousand, seven hundred and twenty-nine. Twelve "
                 "cubed is just one less.")
        self.play(Indicate(off1, color=CORAL), run_time=0.6)
        self.cue(missed)
        self.play(FadeIn(hit2, scale=2), FadeIn(m2[0]), run_time=1.0)
        self.cue(missed + " And nine cubed plus ten cubed makes one thousand, seven hundred and twenty-nine.")
        self.play(FadeIn(m2[1]), FadeIn(off2, scale=1.4), run_time=0.8)
        self.vo_wait()
        self.play(Indicate(VGroup(off1, off2), color=CORAL, scale_factor=1.3), run_time=1.0)
        self.turn()

        exp_line = Line(P(-5.6, -0.4), P(5.0, -0.4), color=DIM, stroke_width=2)
        done = Line(P(-5.6, -0.4), P(1.6, -0.4), color=EMER, stroke_width=6)
        done_g = dm.glow(done, EMER)
        ticks = VGroup(*[Line(P(x, -0.5), P(x, -0.3), color=DIM, stroke_width=1.5) for x in np.linspace(-5.6, 1.6, 7)])
        four_m = VGroup(MathTex(r"4{,}000{,}000", font_size=40, color=EMER),
                        dm.caps("every prime exponent proved, by 1993", 12, EMER)).arrange(DOWN, buff=0.15)\
            .move_to(P(-2.0, 0.6))
        infl = VGroup(Arrow(P(4.2, -0.4), P(5.6, -0.4), buff=0, color=DIM, stroke_width=2),
                      MathTex(r"\infty", font_size=44, color=DIM).move_to(P(5.8, 0.1)))
        lab_n = dm.caps("exponent n", 12, dm.FAINT).move_to(P(-5.1, -0.9))
        exp_s = ("By the early nineteen-nineties, the theorem had been proved, exponent by exponent, for every prime "
                 "up to four million.")
        self.say(exp_s + " But a search can't prove a never. There's always a bigger number you haven't tried.")
        self.play(FadeOut(VGroup(grid, g_lab, hit1, hit2, m1, m2, off1, off2)), run_time=0.8)
        self.play(Create(exp_line), FadeIn(ticks), FadeIn(lab_n), run_time=0.8)
        self.play(Create(done_g), FadeIn(four_m, shift=UP * 0.1), run_time=1.6)
        self.cue(exp_s)
        self.play(GrowArrow(infl[0]), FadeIn(infl[1]), run_time=1.0)
        self.play(Indicate(infl[1], color=CORAL, scale_factor=1.3), run_time=1.2)
        self.turn()
        self.play(FadeOut(VGroup(exp_line, done_g, ticks, four_m, infl, lab_n)), run_time=0.7)

        # ================= 3. TOY MODEL: Fermat's own proof for fourth powers =================
        self.chapter(2)
        eq4 = MathTex(r"x^4 + y^4 = z^4", font_size=52, color=FG).move_to(P(3.4, 2.3))
        floor = Line(P(-6.0, -2.4), P(1.6, -2.4), color=FG, stroke_width=2)
        floor_l = dm.caps("whole numbers stop at one", 12, dm.FAINT).next_to(floor, DOWN, buff=0.15)
        heights = [4.1, 3.2, 2.5, 1.9, 1.4, 1.0, 0.7, 0.45]
        bars = VGroup(*[Rectangle(width=0.62, height=h, stroke_color=ACT, stroke_width=2, fill_color=ACT,
                                  fill_opacity=0.12).move_to(P(-5.4 + 0.9 * i, -2.4 + h / 2))
                        for i, h in enumerate(heights)])
        labs = VGroup(*[MathTex("z" if i == 0 else f"z_{i}", font_size=28, color=FG).next_to(b, UP, buff=0.1)
                        for i, b in enumerate(bars)])
        four_s = "Fermat did leave one real proof, for fourth powers."
        self.say(four_s + " It uses a trick now called infinite descent.")
        self.play(Write(eq4), run_time=1.0)
        self.cue(four_s)
        self.play(Create(floor), FadeIn(floor_l), run_time=0.8)

        sup = "Suppose a closely related equation had a whole-number solution."
        self.say(sup + " Fermat showed it would always hand you a smaller one.")
        self.play(FadeIn(bars[0], shift=UP * 0.2), FadeIn(labs[0]), run_time=0.9)
        self.cue(sup)
        arrow0 = CurvedArrow(bars[0].get_top() + RIGHT * 0.2, bars[1].get_top() + LEFT * 0.05, color=ACT,
                             stroke_width=2, angle=-PI / 3)
        self.play(Create(arrow0), FadeIn(bars[1], shift=UP * 0.2), FadeIn(labs[1]), run_time=1.0)

        again = "And that smaller one hands you a smaller one again, forever."
        self.say(again + " But whole numbers can't shrink forever. Sooner or later they'd have to go below one.")
        steps = VGroup()
        for i in range(2, len(bars)):
            a = CurvedArrow(bars[i - 1].get_top() + RIGHT * 0.2, bars[i].get_top() + LEFT * 0.05, color=ACT,
                            stroke_width=2, angle=-PI / 3)
            steps.add(a)
            self.play(Create(a), FadeIn(bars[i], shift=UP * 0.2), FadeIn(labs[i]), run_time=0.45)
        self.cue(again)
        ghost = DashedVMobject(Rectangle(width=0.62, height=0.6, stroke_color=CORAL, stroke_width=2)
                               .move_to(P(-5.4 + 0.9 * len(bars), -2.7)), num_dashes=14)
        cross = VGroup(Line(ghost.get_corner(UL), ghost.get_corner(DR), color=CORAL, stroke_width=4),
                       Line(ghost.get_corner(UR), ghost.get_corner(DL), color=CORAL, stroke_width=4))
        self.play(Create(ghost), run_time=0.7)
        self.play(Create(cross), floor.animate.set_color(CORAL), run_time=0.7)
        self.vo_wait()
        self.play(Wiggle(cross, scale_value=1.3), run_time=1.0)

        mults = VGroup(*[MathTex(str(n), font_size=34, color=DIM) for n in range(3, 25)]).arrange(RIGHT, buff=0.3)
        mults.move_to(P(0, -2.6))
        so = "So the first solution never existed."
        self.say(so + " That settles fourth powers, and with them every exponent divisible by four.")
        self.play(FadeOut(VGroup(bars, labs, arrow0, steps)), FadeOut(ghost), FadeOut(cross),
                  floor.animate.set_color(FG), run_time=0.8)
        self.play(eq4.animate.set_color(EMER), run_time=0.6)
        self.cue(so)
        self.play(FadeOut(floor), FadeOut(floor_l), FadeIn(mults), run_time=0.8)
        self.play(*[mults[n - 3].animate.set_color(EMER) for n in range(4, 25, 4)], run_time=0.9)

        primes = [p for p in range(3, 100) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
        pgrid = VGroup(*[MathTex(str(p), font_size=34, color=DIM) for p in primes]).arrange_in_grid(rows=3, buff=(0.45, 0.4))
        pgrid.move_to(P(0, -0.6))
        pidx = {p: i for i, p in enumerate(primes)}
        self.turn()
        euler_s = "Euler handled cubes in 1770, though his proof needed patching."
        self.say(euler_s + " Then, in 1847, Ernst Kummer proved it for a whole family he called regular primes.")
        self.play(FadeOut(mults), FadeOut(eq4), FadeIn(pgrid), run_time=1.0)
        self.play(pgrid[pidx[3]].animate.set_color(EMER), run_time=0.6)
        self.cue(euler_s)
        self.play(LaggedStart(*[pgrid[pidx[p]].animate.set_color(EMER) for p in REGULAR if p != 3], lag_ratio=0.08),
                  run_time=2.2)

        broke = "But his method broke on thirty-seven, fifty-nine and sixty-seven, and on infinitely many primes beyond."
        self.say(broke + " Case by case, the job could never end.")
        self.play(*[pgrid[pidx[p]].animate.set_color(CORAL).scale(1.25) for p in IRREGULAR], run_time=1.0)
        more = VGroup(MathTex(r"\cdots", font_size=48, color=DIM), MathTex(r"\infty", font_size=44, color=DIM))\
            .arrange(RIGHT, buff=0.3).next_to(pgrid, RIGHT, buff=0.4)
        self.cue(broke)
        self.play(FadeIn(more), run_time=0.8)
        self.turn()
        self.play(FadeOut(VGroup(pgrid, more)), run_time=0.7)

        # ================= 4. TURNING POINT: the bridge =================
        self.chapter(3)
        left = RoundedRectangle(width=4.2, height=3.0, corner_radius=0.2, stroke_color=DIM, stroke_width=1.5)\
            .move_to(P(-3.7, 0.9))
        right = left.copy().move_to(P(3.7, 0.9))
        l_lab = dm.caps("elliptic curves", 14, ACT).next_to(left, UP, buff=0.12)
        r_lab = dm.caps("modular forms", 14, VIOLET).next_to(right, UP, buff=0.12)
        eax = Axes(x_range=[-2.4, 2.6], y_range=[-2.6, 2.6], x_length=3.4, y_length=2.4,
                   axis_config={"color": DIM, "stroke_width": 1, "include_ticks": False}).move_to(left)
        ec = elliptic_curve(eax, 1.0, 2.0)
        disc = symmetry_disc(right.get_center(), 1.1)
        illus = dm.tag("illustration", 11).next_to(right, DOWN, buff=0.08)
        bridge = DashedVMobject(ArcBetweenPoints(left.get_right(), right.get_left(), angle=-PI / 5,
                                                 color=DIM, stroke_width=2), num_dashes=22)
        b_lab = dm.caps("Taniyama–Shimura · about 1955", 12, dm.FAINT).next_to(bridge, UP, buff=0.12)
        way = "The way through came from a direction nobody expected."
        self.say(way + " Around 1955, two Japanese mathematicians, Yutaka Taniyama and Goro Shimura, suspected a "
                 "hidden bridge between two distant worlds of mathematics.")
        self.play(Create(left), Create(right), run_time=0.9)
        self.cue(way)
        self.play(FadeIn(l_lab), FadeIn(r_lab), run_time=0.6)
        self.play(Create(bridge), FadeIn(b_lab), run_time=1.6)

        side = "On one side are elliptic curves, smooth loops like this one."
        self.say(side + " On the other are modular forms, functions with an almost impossible amount of symmetry.")
        self.play(Create(eax), Create(ec), run_time=1.6)
        self.cue(side)
        self.play(Create(disc, lag_ratio=0.15), FadeIn(illus), run_time=1.6)
        self.play(Rotate(disc, angle=PI / 6), run_time=1.2)

        frey_eq = MathTex(r"y^2 = x\,(x - a^n)\,(x + b^n)", font_size=40, color=CORAL).move_to(P(-3.7, -1.55))
        fax = Axes(x_range=[-2.4, 2.6], y_range=[-2.6, 2.6], x_length=3.4, y_length=2.4,
                   axis_config={"color": DIM, "stroke_width": 0}).move_to(P(-3.7, -2.75))
        frey_c = elliptic_curve(fax, 1.6, 0.4, color=CORAL, width=2.5).scale(0.6)
        f_lab = dm.caps("Frey, 1984", 12, CORAL).next_to(frey_eq, DOWN, buff=0.15)
        frey_s = "In 1984, Gerhard Frey noticed something strange."
        self.say(frey_s + " If Fermat's equation had a solution, you could build an elliptic curve so odd that it "
                 "couldn't sit on that bridge at all.")
        self.play(FadeIn(frey_eq, shift=UP * 0.1), FadeIn(f_lab), run_time=1.0)
        self.cue(frey_s)
        self.play(Create(frey_c), run_time=1.2)
        self.play(frey_c.animate.shift(RIGHT * 2.8), run_time=1.6)

        x_mark = VGroup(Line(P(-0.25, -0.25), P(0.25, 0.25), color=CORAL, stroke_width=5),
                        Line(P(-0.25, 0.25), P(0.25, -0.25), color=CORAL, stroke_width=5)).move_to(frey_c)
        rib = dm.caps("Ribet, 1986", 12, CORAL).next_to(x_mark, DOWN, buff=0.2)
        ribet_s = "In 1986, Ken Ribet proved Frey right."
        self.say(ribet_s + " So if the bridge really held for curves like these, Fermat's solutions couldn't exist.")
        self.play(Create(x_mark), FadeIn(rib), run_time=0.9)
        self.cue(ribet_s)
        self.play(Indicate(bridge, color=FG, scale_factor=1.0), run_time=1.4)

        wsil = plain_silhouette(0.55).move_to(P(5.6, -2.3))
        wtag = dm.caps("Andrew Wiles", 12, FG).next_to(wsil, LEFT, buff=0.2)
        yrs = ValueTracker(1986)
        ycount = always_redraw(lambda: MathTex(str(int(yrs.get_value())), font_size=40, color=ACT)
                               .next_to(wtag, UP, buff=0.25))
        self.turn()
        self.say("Andrew Wiles heard the news and went to work, in secret, for seven years.")
        self.play(FadeOut(VGroup(frey_eq, f_lab, rib)), Create(wsil), FadeIn(wtag), run_time=1.0)
        self.add(ycount)
        self.play(yrs.animate.set_value(1993), run_time=max(1.5, self.rest() - 0.2), rate_func=linear)

        solid = ArcBetweenPoints(left.get_right(), right.get_left(), angle=-PI / 5, color=EMER, stroke_width=4)
        solid_g = dm.glow(solid, EMER)
        june = ("On the twenty-third of June 1993, at the Isaac Newton Institute in Cambridge, he ended a series of "
                "lectures by announcing a proof.")
        self.say(june)
        self.play(Create(solid_g), FadeOut(b_lab), run_time=2.0)
        self.play(Indicate(frey_c, color=CORAL, scale_factor=1.1), run_time=1.0)
        self.vo_wait()
        self.play(Indicate(solid_g, color=EMER, scale_factor=1.0), run_time=1.2)

        crack = VGroup(Line(solid.point_from_proportion(0.47), solid.point_from_proportion(0.53), color=CORAL,
                            stroke_width=8))
        gap = "Then, during checking, a gap turned up."
        self.say(gap + " For about a year, it wouldn't close.")
        self.play(FadeIn(crack, scale=1.5), solid_g.animate.set_stroke(opacity=0.35), run_time=0.9)
        self.cue(gap)
        self.play(Wiggle(crack), run_time=1.2)

        taylor = VGroup(plain_silhouette(0.45), dm.caps("Richard Taylor", 11, FG)).arrange(DOWN, buff=0.1)\
            .move_to(P(2.0, -2.3))
        sept = ("On the nineteenth of September 1994, working with Richard Taylor, Wiles saw how to repair it.")
        self.say(sept)
        self.play(FadeIn(taylor), run_time=0.8)
        self.play(FadeOut(crack), solid_g.animate.set_stroke(opacity=1), run_time=1.0)
        self.play(FadeOut(VGroup(x_mark)), frey_c.animate.set_opacity(0), run_time=0.8)

        stack = VGroup(*[Rectangle(width=1.6, height=2.1, stroke_color=DIM, stroke_width=1.2, fill_color=BG,
                                   fill_opacity=1).shift(P(0.03 * i, 0.03 * i)) for i in range(14)])
        stack.move_to(P(0, -2.0))
        pages_t = VGroup(MathTex(r"100{+}\ \text{pages}", font_size=36, color=FG),
                         dm.caps("Annals of Mathematics · May 1995", 12, ACT)).arrange(DOWN, buff=0.12)\
            .next_to(stack, LEFT, buff=0.4)
        self.turn()
        annals = "The proof filled the whole May 1995 issue of the Annals of Mathematics."
        self.say(annals + " It runs to more than a hundred pages.")
        self.play(FadeOut(VGroup(taylor, wsil, wtag, ycount)), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.05) for s in stack], lag_ratio=0.08), run_time=1.4)
        self.cue(annals)
        self.play(FadeIn(pages_t), run_time=0.8)
        self.vo_wait()
        self.play(Circumscribe(stack, color=FG, buff=0.1), run_time=1.2)

        fooled = "And it rests on mathematics that didn't exist in Fermat's day."
        self.say(fooled + " Wiles has said Fermat couldn't possibly have had this proof, and that he probably fooled "
                 "himself.")
        self.play(FadeOut(VGroup(left, right, l_lab, r_lab, eax, ec, disc, illus, bridge, solid_g)),
                  VGroup(stack, pages_t).animate.move_to(P(2.6, 0.3)), run_time=1.2)
        self.cue(fooled)
        fsil = plain_silhouette(0.6).move_to(P(-3.6, 0.5)).set_stroke(opacity=0.5)
        qmark = MathTex("?", font_size=80, color=dm.FAINT).next_to(fsil, RIGHT, buff=0.4)
        self.play(FadeIn(fsil), FadeIn(qmark), run_time=1.0)
        self.turn()
        self.play(FadeOut(VGroup(fsil, qmark)), run_time=0.6)

        # ================= 5. CALLBACK: one line against a hundred pages =================
        self.chapter(4)
        book2 = page(2.6, 3.4).move_to(P(-3.6, 0.4))
        note2 = scribble(book2.get_right() + P(-0.4, 0.9), rows=4, width=0.45)
        span = VGroup(Text("1630s", font=SERIF, font_size=40, color=FG),
                      MathTex(r"\longrightarrow", font_size=50, color=DIM),
                      Text("1995", font=SERIF, font_size=40, color=FG)).arrange(RIGHT, buff=0.35).move_to(P(-0.4, 2.7))
        under = Line(span[2].get_corner(DL), span[2].get_corner(DR), color=GOLD, stroke_width=4).shift(DOWN * 0.12)
        scale_s = "So here's the scale of it."
        self.say(scale_s + " One line in a margin, and more than a hundred pages to answer it, three and a half "
                 "centuries later.")
        self.play(FadeIn(book2), Create(note2), run_time=1.0)
        self.cue(scale_s)
        self.play(Indicate(note2, color=ACT, scale_factor=1.4), Indicate(stack, color=FG, scale_factor=1.05),
                  run_time=1.4)
        self.play(FadeIn(span, lag_ratio=0.3), run_time=1.0)
        self.play(Create(under), run_time=0.6)

        boy = plain_silhouette(0.42).move_to(P(-4.6, -2.2))
        bk = Rectangle(width=0.55, height=0.4, stroke_color=ACT, stroke_width=1.6).next_to(boy, RIGHT, buff=0.12)
        bk_t = VGroup(dm.caps("The Last Problem", 12, FG), dm.caps("E. T. Bell", 11, ACT)).arrange(DOWN, buff=0.06)\
            .next_to(bk, RIGHT, buff=0.2)
        boy_s = "Wiles first met Fermat's note as a ten-year-old, in a library book in Cambridge."
        self.say(boy_s + " It was called The Last Problem, by Eric Temple Bell.")
        self.play(FadeOut(VGroup(stack, pages_t)), FadeIn(boy), run_time=1.0)
        self.cue(boy_s)
        self.play(FadeIn(bk), FadeIn(bk_t, shift=RIGHT * 0.1), run_time=0.9)

        ax2 = Axes(x_range=[0, 1.15, 0.5], y_range=[0, 1.15, 0.5], x_length=3.6, y_length=3.6,
                   axis_config={"color": DIM, "stroke_width": 1.5, "include_ticks": False}).move_to(P(3.4, -0.4))
        cube2 = fermat_curve(ax2, 3.0, color=EMER, width=3.5)
        ends = VGroup(Dot(ax2.c2p(1, 0), radius=0.05, color=DIM), Dot(ax2.c2p(0, 1), radius=0.05, color=DIM))
        self.say("About thirty years later, he proved why the curve from the start has no perfect points at all.")
        self.play(Create(ax2), run_time=0.8)
        self.play(Create(dm.glow(cube2, EMER)), FadeIn(ends), run_time=1.8)
        self.vo_wait()
        self.play(Indicate(cube2, color=EMER, scale_factor=1.0), run_time=1.4)
        self.turn()
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (self.dots, self.tracker)], run_time=0.8)

        # ================= try it yourself =================
        tiy = dm.caps("Try it yourself", 20, EMER).move_to(P(0, 3.0))
        code_lines = ["for a in range(1, 1001):",
                      "    for b in range(a, 1001):",
                      "        s = a**3 + b**3",
                      "        c = round(s ** (1/3))",
                      "        if c > b and abs(s - c**3) == 1:",
                      "            print(a, b, c)"]
        cw = Text("M" * 20, font="DejaVu Sans Mono", font_size=22).width / 20       # one monospace character
        code = VGroup(*[Text(l.strip(), font="DejaVu Sans Mono", font_size=22, color=FG if i else ACT)
                        for i, l in enumerate(code_lines)]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        for line_m, l in zip(code, code_lines):                                      # Text drops leading spaces
            line_m.shift(RIGHT * cw * (len(l) - len(l.lstrip())))
        code_box = SurroundingRectangle(code, buff=0.3, color=DIM, stroke_width=1.4, corner_radius=0.08)
        cblock = VGroup(code_box, code).move_to(P(-2.4, 0.2))
        tiy_s = "Try it yourself."
        self.say(tiy_s + " Write a short program that cubes every pair of whole numbers up to a thousand, and "
                 "looks for sums that miss a cube by exactly one.")
        self.play(FadeIn(tiy), run_time=0.6)
        self.cue(tiy_s)
        self.play(Create(code_box), LaggedStart(*[FadeIn(l, shift=RIGHT * 0.1) for l in code], lag_ratio=0.25),
                  run_time=2.4)
        out = VGroup(*[Text(t, font="DejaVu Sans Mono", font_size=24, color=EMER) for t in ("6 8 9", "9 10 12",
                                                                                         "…")])\
            .arrange(DOWN, buff=0.16, aligned_edge=LEFT).next_to(cblock, RIGHT, buff=0.8)
        never = VGroup(dm.caps("missed by zero", 13, CORAL), MathTex(r"\text{never}", font_size=36, color=CORAL))\
            .arrange(DOWN, buff=0.1).next_to(out, DOWN, buff=0.5)
        find_s = "You'll find six, eight and nine straight away, and nine, ten and twelve."
        self.say(find_s + " You'll never find a miss of zero.")
        self.play(FadeIn(out[0]), run_time=0.5)
        self.play(FadeIn(out[1]), FadeIn(out[2]), run_time=0.7)
        self.cue(find_s)
        self.play(FadeIn(never, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.wait(1.0)
        self.play(FadeOut(VGroup(tiy, cblock, out, never)), run_time=0.8)

        end = VGroup(Text("Ideas, Figured Out", font=SERIF, font_size=40, color=FG),
                     Line(LEFT * 1.6, RIGHT * 1.6, color=DIM, stroke_width=1.5),
                     dm.tag("story after Simon Singh, Fermat's Enigma (1997) · sources in the episode notes", 14),
                     dm.tag("A. Wiles, Modular elliptic curves and Fermat's Last Theorem, Annals of Mathematics 141 "
                            "(1995)", 14),
                     dm.tag("silhouettes stylised, not likenesses · modular-form picture is an illustration · "
                            "synthetic narration", 13)).arrange(DOWN, buff=0.22).move_to(P(0, 0.3))
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.5)
        self.play(FadeOut(end), run_time=1.0)


# ================= thumbnails: template B (Single Anomaly + Arrow), the next in the rotation =================
class I029Thumb(Scene):
    """A: template B. The cube curve x^3 + y^3 = 1, everything dim except one glowing coral near miss
    (9/12, 10/12), one gold arrow (the frame's single gold accent). Hook: 'Off by Exactly One'.
    Variable under test: the hook text only."""
    HOOK = ("Off by", "Exactly One")

    def construct(self):
        self.camera.background_color = dm.DARK_BG
        self.add(dm.dot_grid())
        ax = Axes(x_range=[0.55, 1.0, 0.1], y_range=[0.6, 1.0, 0.1], x_length=6.6, y_length=5.9,
                  axis_config={"color": DIM, "stroke_width": 1.2, "include_ticks": False}).move_to(P(3.0, -0.3))
        curve = ParametricFunction(lambda t: ax.c2p(np.cos(t) ** (2 / 3), np.sin(t) ** (2 / 3)),
                                   t_range=[0.62, 1.05], color=DIM, stroke_width=4)
        lab = MathTex(r"x^3 + y^3 = 1", font_size=40, color=DIM).move_to(ax.c2p(0.66, 0.66))
        miss = dm.glow_dot(ax.c2p(9 / 12, 10 / 12), CORAL, r=0.11)
        missg = dm.glow(Circle(radius=0.24, color=CORAL, stroke_width=3).move_to(miss), CORAL)
        eq = MathTex(r"9^3 + 10^3 = 12^3 + 1", font_size=46, color=FG).move_to(P(3.0, 2.85))
        arrow = Arrow(P(0.55, 1.75), miss.get_center() + P(-0.22, 0.2), buff=0.05, color=GOLD, stroke_width=7,
                      max_tip_length_to_length_ratio=0.18)
        hook = VGroup(*[Text(t, font=dm.DARK_SERIF, font_size=92, color=FG, weight=BOLD) for t in self.HOOK])\
            .arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        hook.scale_to_fit_width(min(hook.width, 5.4)).move_to(P(-3.6, 0.6))
        sub = dm.caps("cubes · Fermat · 1630s", 15, ACT).next_to(hook, DOWN, buff=0.45, aligned_edge=LEFT)
        self.add(ax, curve, lab, eq, missg, miss, arrow, hook, sub)


class I029ThumbB(I029Thumb):
    """B: identical composition; only the hook changes, to the stake: 'No Whole Numbers Fit'."""
    HOOK = ("No Whole", "Numbers Fit")
