"""I076 Ulam's Solitaire (the Monte Carlo idea), a Science Stories episode.

Story after Stanislaw Ulam, Adventures of a Mathematician (1976); facts checked against Eckhardt and Metropolis,
Los Alamos Science 15 (1987), MacTutor, LANL (2023) and Wolter (2013). Script and sources: episodes/I076_script.md
The darts are a real pseudo-random sample, and every number said or shown about them is computed below.

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I076_ulam_monte_carlo.py UlamMonteCarlo
Then:    scripts/finish_video.sh media/videos/I076_ulam_monte_carlo/1080p30/UlamMonteCarlo.mp4 out/I076_ulam_monte_carlo.mp4
Thumb:   manim -qh -s episodes/I076_ulam_monte_carlo.py UlamThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I076_ulam_monte_carlo.py UlamShort
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Stanislaw Ulam": "stˈænɪslɑːf ˈuːlɑːm",
    "Ulam's": "ˈuːlɑːmz",
    "Ulam": "ˈuːlɑːm",
    "Von Neumann's": "vɑːn nˈɔɪmɑːnz",
    "von Neumann": "vɑːn nˈɔɪmɑːn",
    "Klára": "klˈɑːɹə",
    "ENIAC": "ˈɛniæk",
    "MCNP": "ˌɛmsˌiːˌɛnpˈiː",
    "Pixar's": "pˈɪksɑːɹz",
    "Fermi": "fˈɜːɹmi",
})

# ---------------- every number said or shown ----------------
FACT52 = math.factorial(52)
assert len(str(FACT52)) == 68                                  # "a number with sixty-eight digits"

SEED = 7
_rng = np.random.default_rng(SEED)
DARTS = _rng.uniform(-1, 1, (10000, 2))
INSIDE = (DARTS ** 2).sum(axis=1) <= 1
CUM = np.cumsum(INSIDE)


def est(n):
    return 4 * CUM[n - 1] / n


assert (CUM[9], CUM[99], CUM[999]) == (7, 78, 779)            # 10 -> 2.8, 100 -> 3.12, 1000 -> 3.116
assert abs(est(10) - 2.8) < 1e-9 and abs(est(100) - 3.12) < 1e-9 and abs(est(1000) - 3.116) < 1e-9
SHOWN = 3000                                                   # darts drawn on screen
P_IN = math.pi / 4
SIGMA = 4 * math.sqrt(P_IN * (1 - P_IN))                      # 1.642...: typical error = SIGMA / sqrt(N)
assert abs(SIGMA - 1.642) < 1e-3
NS = [10, 30, 100, 300, 1000, 3000, 10000]
_runs = np.random.default_rng(2024).uniform(-1, 1, (200, 10000, 2))
_cin = np.cumsum((_runs ** 2).sum(axis=2) <= 1, axis=1)
RMS = [float(np.sqrt(np.mean((4 * _cin[:, n - 1] / n - math.pi) ** 2))) for n in NS]
for n, r in zip(NS, RMS):                                      # the computed errors follow SIGMA / sqrt(N)
    assert 0.75 < r / (SIGMA / math.sqrt(n)) < 1.25, (n, r)
del _runs, _cin

# illustrative tally of a hundred games (not real games): three come out
TALLY_WINS = {11, 47, 83}


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def ulam_cameo(scale=0.85):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)          # no moustache: a plain 1940s profile, stylised
    return c


SUITS = {"S": ("♠", INK), "H": ("♥", RED_INK), "D": ("♦", RED_INK), "C": ("♣", INK)}


def card(rank="", suit="S", w=0.62, h=0.88, face_up=True):
    body = RoundedRectangle(corner_radius=0.06, width=w, height=h, stroke_color=INK, stroke_width=1.6,
                            fill_color="#f7efdc" if face_up else SEPIA, fill_opacity=1)
    g = VGroup(body)
    if face_up and rank:
        sym, col = SUITS[suit]
        r = Text(rank, font=SERIF, font_size=int(30 * w / 0.62), color=col)
        s = Text(sym, font="DejaVu Sans", font_size=int(30 * w / 0.62), color=col)
        VGroup(r, s).arrange(DOWN, buff=0.04).move_to(body)
        g.add(r, s)
    elif not face_up:
        g.add(RoundedRectangle(corner_radius=0.04, width=w - 0.12, height=h - 0.12, stroke_color=PAPER,
                               stroke_width=1.2).move_to(body))
    return g


def canfield_layout(center=P(0, 0), s=1.0):
    """A schematic Canfield deal: reserve pile of 13, one foundation card, four tableau piles, the stock."""
    g = VGroup()
    reserve = VGroup(*[card(face_up=False).shift(P(0.015 * k, -0.015 * k)) for k in range(6)])
    reserve.add(card("7", "H").shift(P(0.09, -0.09)))
    found = VGroup(card("5", "C"), *[RoundedRectangle(corner_radius=0.06, width=0.62, height=0.88, stroke_color=FADED,
                                                       stroke_width=1.2).set_fill(opacity=0) for _ in range(3)]) \
        .arrange(RIGHT, buff=0.18)
    tab = VGroup(card("Q", "D"), card("9", "S"), card("2", "H"), card("J", "C")).arrange(RIGHT, buff=0.18)
    stock = VGroup(*[card(face_up=False).shift(P(0.015 * k, -0.015 * k)) for k in range(5)])
    waste = card("K", "S")
    top = VGroup(reserve, found).arrange(RIGHT, buff=0.5)
    bottom = VGroup(VGroup(stock, waste).arrange(RIGHT, buff=0.2), tab).arrange(RIGHT, buff=0.5)
    VGroup(top, bottom).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
    labels = VGroup(note("reserve (13)", 13).next_to(reserve, UP, buff=0.06),
                    note("foundations", 13).next_to(found, UP, buff=0.06),
                    note("stock", 13).next_to(stock, DOWN, buff=0.06),
                    note("tableau", 13).next_to(tab, DOWN, buff=0.06))
    g.add(top, bottom, labels)
    return g.scale(s).move_to(center)


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


class DartBoard(VGroup):
    """Square of side 2 (drawn at size `side`) with the inscribed circle."""

    def __init__(self, side=4.2, center=P(-3.4, 0.25)):
        super().__init__()
        self.side, self.c = side, center
        self.sq = Square(side, stroke_color=INK, stroke_width=2.4, fill_color="#f7efdc", fill_opacity=0.6).move_to(center)
        self.circ = Circle(radius=side / 2, stroke_color=RED_INK, stroke_width=2.6).move_to(center)
        self.add(self.sq, self.circ)

    def pt(self, xy):
        return self.c + P(xy[0] * self.side / 2, xy[1] * self.side / 2)

    def dots(self, a, b, r=0.03):
        g = VGroup()
        for k in range(a, b):
            col = RED_INK if INSIDE[k] else INK
            g.add(Dot(self.pt(DARTS[k]), radius=r, color=col, fill_opacity=0.9))
        return g


def fmt_est(n):
    return f"{est(n):.3f}".rstrip("0").rstrip(".") if n < 1000 else f"{est(n):.3f}"


class UlamMonteCarlo(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)
        caption = [None]

        def say(text):
            self.vo(text)
            new = subtitle_group(text)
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

        def done():
            self.vo_wait()

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Ulam’s Solitaire", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how a card game became the Monte Carlo method", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Stanislaw Ulam, Adventures of a Mathematician (1976)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Ulam's solitaire.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Los Angeles, 1946 =================
        um = ulam_cameo(0.9).move_to(P(-4.4, 0.9))
        um_l = VGroup(serif("Stanislaw Ulam", 26, INK), note("mathematician", 15)).arrange(DOWN, buff=0.05) \
            .next_to(um, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(um_l, DOWN, buff=0.08)
        place = ink_card(VGroup(spaced("1946", 16, SEPIA), serif("Los Angeles", 30, INK),
                                note("one morning, he could not speak", 18, RED_INK)).arrange(DOWN, buff=0.1),
                         pad=0.3).move_to(P(1.9, 1.5))
        line("One morning in 1946, in Los Angeles, a mathematician named Stanislaw Ulam woke up and found that he "
             "could not speak.", FadeIn(um), FadeIn(um_l), FadeIn(sil_n), run_time=1.0)
        self.play(FadeIn(place, shift=UP * 0.1), run_time=0.8)
        done()
        usc = note("newly appointed professor, University of Southern California", 17, INK).next_to(place, DOWN, buff=0.3)
        line("He had just become a professor at the University of Southern California.", FadeIn(usc), run_time=0.8)
        done()
        diag = ink_card(VGroup(serif("encephalitis", 30, RED_INK, bold=True),
                               note("an inflammation of the brain", 17, INK),
                               note("emergency surgery within hours", 17, INK)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(1.9, -1.0))
        line("Doctors found encephalitis, an inflammation of the brain. Within hours, he was in emergency surgery.",
             FadeIn(diag, shift=UP * 0.1), run_time=0.9)
        done()
        self.wait(0.3)
        line("He survived. And while he recovered, he passed the time playing solitaire.",
             FadeOut(place), FadeOut(usc), FadeOut(diag), run_time=0.9)
        done()
        lay = canfield_layout(P(1.9, 0.4), 1.0)
        cf_t = VGroup(serif("Canfield", 32, INK, bold=True), note("52 cards · strict rules · rarely comes out", 16)) \
            .arrange(DOWN, buff=0.06).next_to(lay, UP, buff=0.3)
        line("His game was called Canfield. Fifty-two cards are laid out by strict rules, and most of the time, the "
             "game does not come out.", FadeIn(cf_t), LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in lay],
                                                                 lag_ratio=0.3), run_time=1.6)
        done()
        sch = note("a schematic deal", 12).next_to(lay, DOWN, buff=0.15)
        q = serif("What are the chances it comes out?", 28, RED_INK, bold=True).move_to(P(1.9, -2.55))
        line("So Ulam asked himself a simple question. What are the chances that a game of Canfield comes out?",
             FadeIn(sch), run_time=0.8)
        self.wait(max(0.3, rest() - 2.6))
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(lay, cf_t, sch)), q.animate.scale(0.7).move_to(P(1.9, 2.75)), run_time=0.8)

        # ================= counting =================
        line("He was a superb mathematician, so first he tried to work it out exactly, by counting.", run_time=0.8)
        done()
        deck = VGroup(*[card(face_up=False, w=0.5, h=0.7).rotate((k - 2) * 12 * DEGREES, about_point=P(0, -0.6))
                        for k in range(5)]).move_to(P(1.9, 1.6))
        line("But think about how many ways a deck of fifty-two cards can be shuffled.", FadeIn(deck), run_time=0.8)
        self.play(LaggedStart(*[c.animate.shift(UP * 0.15).set_opacity(1) for c in deck], lag_ratio=0.15),
                  run_time=0.6)
        self.play(LaggedStart(*[c.animate.shift(DOWN * 0.15) for c in deck], lag_ratio=0.15), run_time=0.6)
        done()
        prod = MathTex(r"52", r"\times", r"51", r"\times", r"50", r"\times", r"\cdots", r"\times", r"1",
                       font_size=50, color=INK).move_to(P(1.9, 0.5))
        lbls = VGroup(note("first card", 14).next_to(prod[0], DOWN, buff=0.15),
                      note("second", 14).next_to(prod[2], DOWN, buff=0.15),
                      note("third", 14).next_to(prod[4], DOWN, buff=0.15))
        line("There are fifty-two choices for the first card. Then fifty-one for the second. Then fifty for the third.",
             FadeIn(prod[0]), FadeIn(lbls[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 4.2))
        self.play(FadeIn(prod[1:3]), FadeIn(lbls[1]), run_time=0.6)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(prod[3:5]), FadeIn(lbls[2]), run_time=0.6)
        done()
        s = str(FACT52)
        big = VGroup(serif(s[:34], 24, RED_INK), serif(s[34:], 24, RED_INK)).arrange(DOWN, buff=0.08) \
            .move_to(P(1.9, -1.0))
        bign = note("52! · 68 digits · about 8 × 10⁶⁷", 15, INK).next_to(big, DOWN, buff=0.15)
        line("Multiply them all the way down to one, and you get a number with sixty-eight digits.",
             FadeIn(prod[5:]), run_time=0.7)
        self.play(Write(big), run_time=max(1.0, rest() - 1.0))
        self.play(FadeIn(bign), run_time=0.5)
        done()
        line("And every one of those deals can be played in many different ways.", run_time=0.8)
        done()
        hard = note("“...a lot of time trying to estimate them by pure combinatorial calculations”", 17, INK) \
            .move_to(P(0.2, -2.55))
        line("He later wrote that he spent a lot of time trying, with pure combinatorial calculations.",
             FadeIn(hard), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(deck, prod, lbls, big, bign, hard)), run_time=0.7)

        # ================= the idea =================
        line("Then he had a more practical thought.", run_time=0.7)
        done()
        quote = ink_card(VGroup(note("“lay it out say one hundred times", 22, INK),
                                note("and simply observe and count", 22, INK),
                                note("the number of successful plays”", 22, RED_INK),
                                note("Ulam, 1983, quoted in Eckhardt, Los Alamos Science (1987)", 12, SEPIA))
                         .arrange(DOWN, buff=0.07), pad=0.25).move_to(P(1.9, 1.3))
        line("Why not lay the game out, say, a hundred times, and simply count how many times it comes out?",
             FadeIn(quote, shift=UP * 0.1), run_time=0.9)
        done()
        tally = VGroup()
        for k in range(100):
            c = Rectangle(width=0.2, height=0.28, stroke_color=INK, stroke_width=1,
                          fill_color=RED_INK if k in TALLY_WINS else "#f7efdc", fill_opacity=1)
            tally.add(c)
        tally.arrange_in_grid(5, 20, buff=0.07).move_to(P(1.9, -1.15))
        t_n = VGroup(note("an illustration, not real games:", 14), serif("3 out of 100 came out", 20, RED_INK)) \
            .arrange(RIGHT, buff=0.2).next_to(tally, DOWN, buff=0.15)
        line("If it came out in three games of a hundred, the chance would be about three in a hundred.",
             LaggedStart(*[FadeIn(c) for c in tally], lag_ratio=0.02), run_time=2.0)
        self.play(FadeIn(t_n), *[Indicate(tally[k], color=RED_INK, scale_factor=1.6) for k in TALLY_WINS],
                  run_time=0.9)
        done()
        motto = serif("Don’t calculate it. Sample it.", 34, RED_INK, bold=True).move_to(P(1.9, 1.3))
        line("You don't calculate the answer. You sample it.", FadeOut(quote), FadeIn(motto, shift=UP * 0.1),
             run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(motto, tally, t_n, q, um, um_l, sil_n)), run_time=0.8)

        # ================= darts and pi =================
        db = DartBoard()
        known = VGroup(note("a test whose answer we already know:", 20, INK), serif("π = 3.14159…", 48, RED_INK)) \
            .arrange(DOWN, buff=0.2).move_to(P(0, 0.4))
        line("To see why this works, let's try it on a question whose answer we already know.", FadeIn(known),
             run_time=0.8)
        done()
        self.play(FadeOut(known), run_time=0.5)
        dim = VGroup(
            BraceBetweenPoints(db.sq.get_corner(DL), db.sq.get_corner(DR), DOWN, color=SEPIA),
            Line(db.c, db.c + P(db.side / 2, 0), color=RED_INK, stroke_width=3))
        dim_t = VGroup(note("2", 18, SEPIA).next_to(dim[0], DOWN, buff=0.05),
                       note("1", 18, RED_INK).next_to(dim[1], UP, buff=0.05))
        line("Draw a square, two units across, and fit a circle inside it, one unit in radius.",
             Create(db.sq), run_time=0.9)
        self.play(Create(db.circ), FadeIn(dim), FadeIn(dim_t), run_time=1.0)
        done()
        areas = VGroup(MathTex(r"\text{square: } 2 \times 2 = 4", font_size=38, color=INK),
                       MathTex(r"\text{circle: } \pi \times 1^2 = \pi", font_size=38, color=RED_INK)) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(P(2.9, 2.0))
        line("The square's area is four. The circle's area is pi.", FadeIn(areas[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 1.4))
        self.play(FadeIn(areas[1]), run_time=0.6)
        done()
        frac = MathTex(r"\frac{\text{darts inside}}{\text{all darts}} \approx \frac{\pi}{4}", font_size=40,
                       color=INK).move_to(P(2.9, 0.45))
        demo = db.dots(0, 10, r=0.06)
        line("So if you throw darts at random into the square, the share that land inside the circle should be pi "
             "over four.", FadeIn(frac), FadeOut(dim), FadeOut(dim_t), run_time=0.9)
        done()
        frac2 = MathTex(r"\pi \approx 4 \times \frac{\text{inside}}{\text{all}}", font_size=44, color=RED_INK) \
            .move_to(P(2.9, 0.45))
        line("Multiply that share by four, and you have an estimate of pi.", Transform(frac, frac2), run_time=0.9)
        done()
        # counter
        hdr = VGroup(serif("darts", 20, SEPIA), serif("inside", 20, SEPIA), serif("estimate of π", 20, SEPIA))
        for m, x in zip(hdr, (1.3, 2.8, 4.6)):
            m.move_to(P(x, -0.9))
        row = [None]

        def show_row(n, rt=0.5):
            new = VGroup(serif(f"{n:,}", 28, INK), serif(f"{int(CUM[n - 1]):,}", 28, RED_INK),
                         serif(fmt_est(n), 30, INK, bold=True))
            for m, x in zip(new, (1.3, 2.8, 4.6)):
                m.move_to(P(x, -1.5))
            if row[0] is None:
                self.play(FadeIn(new), run_time=rt)
            else:
                self.play(*[Transform(a, b) for a, b in zip(row[0], new)], run_time=rt)
                return
            row[0] = new

        line("Ten darts give only a rough guess.", FadeOut(areas), frac.animate.move_to(P(2.9, 1.9)), FadeIn(hdr),
             run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in demo], lag_ratio=0.3), run_time=1.4)
        show_row(10)
        done()
        d2 = db.dots(10, 100, r=0.045)
        line("A hundred darts do better. A thousand, better still.", run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=0.05), run_time=1.3)
        show_row(100, 0.4)
        d3 = db.dots(100, 1000, r=0.035)
        self.play(LaggedStart(*[FadeIn(d) for d in d3], lag_ratio=0.01), run_time=1.6)
        show_row(1000, 0.4)
        done()
        d4 = db.dots(1000, SHOWN, r=0.03)
        true_pi = VGroup(note("true value", 16), serif("3.14159…", 26, SEPIA)).arrange(RIGHT, buff=0.2) \
            .move_to(P(3.0, -2.3))
        line("But notice how slowly it improves.", LaggedStart(*[FadeIn(d) for d in d4], lag_ratio=0.003),
             run_time=2.0)
        show_row(SHOWN, 0.4)
        self.play(FadeIn(true_pi), run_time=0.5)
        done()
        self.play(clear(), FadeOut(VGroup(hdr, row[0], true_pi, frac)), run_time=0.6)
        # error plot (log-log)
        ax = Axes(x_range=[1, 4.2, 1], y_range=[-2.5, 0, 1], x_length=5.6, y_length=3.6,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "include_tip": False}) \
            .move_to(P(2.9, 0.3))
        xl = VGroup(*[serif(t, 16, INK).next_to(ax.c2p(k, -2.5), DOWN, buff=0.15)
                      for k, t in zip((1, 2, 3, 4), ("10", "100", "1,000", "10,000"))])
        yl = VGroup(*[serif(t, 16, INK).next_to(ax.c2p(1, k), LEFT, buff=0.15)
                      for k, t in zip((0, -1, -2), ("1", "0.1", "0.01"))])
        ax_t = VGroup(note("number of darts", 15).next_to(xl, DOWN, buff=0.1),
                      note("typical error", 15).rotate(PI / 2).next_to(yl, LEFT, buff=0.12))
        pts = VGroup(*[Dot(ax.c2p(math.log10(n), math.log10(r)), radius=0.07, color=RED_INK) for n, r in zip(NS, RMS)])
        curve = ax.plot(lambda x: math.log10(SIGMA) - x / 2, x_range=[1, 4.2], color=INK, stroke_width=2.5)
        c_l = MathTex(r"\text{error} \approx \frac{1.64}{\sqrt{N}}", font_size=34, color=INK) \
            .move_to(ax.c2p(1.75, -1.95))
        pl_n = note("root-mean-square error of 200 separate runs, computed", 13).next_to(ax, UP, buff=0.1)
        line("Here is the error, averaged over two hundred separate runs.", FadeIn(ax), FadeIn(xl), FadeIn(yl),
             FadeIn(ax_t), FadeIn(pl_n), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.25), run_time=1.5)
        done()
        tenx = VGroup(DashedLine(ax.c2p(2, math.log10(SIGMA) - 1), ax.c2p(4, math.log10(SIGMA) - 1), color=SEPIA),
                      DashedLine(ax.c2p(4, math.log10(SIGMA) - 1), ax.c2p(4, math.log10(SIGMA) - 2), color=SEPIA))
        tenx_l = VGroup(note("× 100 darts", 15, SEPIA).next_to(tenx[0], UP, buff=0.05),
                        note("error ÷ 10", 15, SEPIA).next_to(tenx[1], RIGHT, buff=0.08))
        line("It shrinks with the square root of the number of darts. To make the error ten times smaller, you need "
             "a hundred times more darts.", Create(curve), FadeIn(c_l), run_time=1.2)
        self.wait(max(0.3, rest() - 4.0))
        self.play(Create(tenx), FadeIn(tenx_l), run_time=1.0)
        done()
        line("That's the price. The reward is that the method doesn't care how complicated the game is.",
             run_time=0.8)
        done()
        motto2 = serif("If you can play it, you can sample it.", 30, RED_INK, bold=True).move_to(P(0, -2.45))
        line("If you can play it, you can sample it.", FadeIn(motto2, shift=UP * 0.1), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(ax, xl, yl, ax_t, pts, curve, c_l, pl_n, tenx, tenx_l, motto2, db, demo,
                                          d2, d3, d4)), run_time=0.9)

        # ================= neutrons =================
        comp = ink_card(VGroup(note("“the beginning of the new era of fast computers”", 18, INK),
                               note("Ulam, 1983", 12, SEPIA)).arrange(DOWN, buff=0.06), pad=0.22).move_to(P(0, 2.4))
        line("Ulam saw that the new electronic computers could play such games thousands of times.",
             FadeIn(comp, shift=DOWN * 0.1), run_time=0.9)
        done()
        line("And he thought at once of a far more serious game. Neutrons.", run_time=0.8)
        done()
        la = VGroup(spaced("Los Alamos", 18, SEPIA), note("the wartime atomic bomb laboratory", 15)) \
            .arrange(DOWN, buff=0.06).move_to(P(3.6, 1.2))
        line("During the war, Ulam had worked at Los Alamos, on the atomic bomb.", FadeOut(comp), FadeIn(la),
             run_time=0.8)
        done()
        core = Circle(radius=2.1, stroke_color=INK, stroke_width=2.5, fill_color=PAPER_DARK, fill_opacity=0.5) \
            .move_to(P(-2.6, 0.1))
        rng = np.random.default_rng(1946)
        nuclei = VGroup(*[Dot(core.get_center() + P(r * math.cos(a), r * math.sin(a)), radius=0.05, color=SEPIA)
                          for r, a in zip(2.0 * np.sqrt(rng.uniform(0, 1, 70)), rng.uniform(0, 2 * PI, 70))])
        core_l = note("a lump of uranium (schematic)", 15).next_to(core, DOWN, buff=0.12)
        line("Physicists there needed to know what neutrons do inside a lump of uranium.", FadeIn(core),
             FadeIn(nuclei), FadeIn(core_l), run_time=0.9)
        done()
        # the three fates, with icons
        fates = VGroup(
            VGroup(Arrow(P(0, 0), P(0.5, 0.3), color=INK, buff=0, stroke_width=4), note("bounces off", 17, INK)),
            VGroup(Cross(Square(0.3), stroke_color=INK, stroke_width=4), note("is swallowed", 17, INK)),
            VGroup(VGroup(Arrow(P(0, 0), P(0.5, 0.25), color=RED_INK, buff=0, stroke_width=4),
                          Arrow(P(0, 0), P(0.5, -0.25), color=RED_INK, buff=0, stroke_width=4)),
                   note("splits it: new neutrons", 17, RED_INK)),
        )
        for f in fates:
            f.arrange(RIGHT, buff=0.25)
        fates.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(P(3.4, -0.6))
        line("A neutron flies until it hits a nucleus. Then it may bounce off, or be swallowed, or split the nucleus "
             "and set new neutrons free.", run_time=0.6)
        self.wait(max(0.3, rest() - 6.0))
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.1) for f in fates], lag_ratio=0.7), run_time=3.0)
        done()
        line("Every step is a matter of chance, and the possibilities branch without end.", run_time=0.8)
        done()

        # random histories (schematic), each step's fate drawn from the same rng
        def history(start, rng, maxsteps=9):
            pts_ = [start]
            p = start.copy()
            fate = "escape"
            for _ in range(maxsteps):
                a = rng.uniform(0, 2 * PI)
                L = rng.exponential(0.6)
                p = p + P(L * math.cos(a), L * math.sin(a))
                if np.linalg.norm(p - core.get_center()) > 2.1:
                    d = p - pts_[-1]
                    # clip to the edge
                    lo, hi = 0.0, 1.0
                    for _ in range(30):
                        mid = (lo + hi) / 2
                        if np.linalg.norm(pts_[-1] + mid * d - core.get_center()) > 2.1:
                            hi = mid
                        else:
                            lo = mid
                    pts_.append(pts_[-1] + hi * d)
                    fate = "escape"
                    break
                pts_.append(p.copy())
                u = rng.uniform()
                if u < 0.15:
                    fate = "absorb"
                    break
                if u < 0.3:
                    fate = "fission"
                    break
            return pts_, fate

        hrng = np.random.default_rng(48)
        paths = VGroup()
        marks = VGroup()
        counts = {"escape": 0, "absorb": 0, "fission": 0}
        for k in range(8):
            ptsk, fate = history(core.get_center() + P(hrng.uniform(-0.6, 0.6), hrng.uniform(-0.6, 0.6)), hrng)
            counts[fate] += 1
            pa = VMobject(stroke_color=INK if k else RED_INK, stroke_width=2.5 if k else 3.5).set_points_as_corners(ptsk)
            paths.add(pa)
            end = ptsk[-1]
            if fate == "absorb":
                marks.add(Cross(Square(0.18).move_to(end), stroke_color=INK, stroke_width=3))
            elif fate == "fission":
                marks.add(VGroup(Arrow(end, end + P(0.35, 0.2), color=RED_INK, buff=0, stroke_width=3,
                                       max_tip_length_to_length_ratio=0.4),
                                 Arrow(end, end + P(0.35, -0.2), color=RED_INK, buff=0, stroke_width=3,
                                       max_tip_length_to_length_ratio=0.4)))
            else:
                marks.add(Dot(end, radius=0.06, color=SEPIA))
        tally2 = VGroup(note("8 neutrons followed (schematic):", 15, INK),
                        serif(f"escaped {counts['escape']} · swallowed {counts['absorb']} · split {counts['fission']}",
                              18, RED_INK)).arrange(DOWN, buff=0.05).move_to(P(-2.6, -2.55))
        line("But you can follow one neutron at a time, rolling dice at every collision, and count what happens.",
             FadeOut(la), Create(paths[0]), run_time=1.6)
        self.play(FadeIn(marks[0]), run_time=0.3)
        self.play(LaggedStart(*[Create(p) for p in paths[1:]], lag_ratio=0.3), run_time=max(1.5, rest() - 1.6))
        self.play(FadeIn(marks[1:]), FadeOut(core_l), FadeIn(tally2), run_time=0.8)
        done()
        self.play(clear(), FadeOut(fates), run_time=0.5)
        # timeline
        tl = NumberLine(x_range=[1946, 1949, 1], length=5.6, color=INK, include_numbers=False, stroke_width=2) \
            .move_to(P(3.2, 1.6))
        yrs = VGroup(*[serif(str(y), 18, INK).next_to(tl.n2p(y), DOWN, buff=0.15) for y in range(1946, 1950)])
        e1 = VGroup(Dot(tl.n2p(1946.5), color=SEPIA), note("Ulam tells von Neumann", 14, SEPIA))
        e1[1].next_to(e1[0], UP, buff=0.15)
        e2 = VGroup(Dot(tl.n2p(1947.2), color=INK), note("March 1947: the plan", 14, INK))
        e2[1].next_to(e2[0], DOWN, buff=0.55)
        e3 = VGroup(Dot(tl.n2p(1948.33), color=RED_INK), note("spring 1948: ENIAC runs", 14, RED_INK))
        e3[1].next_to(e3[0], UP, buff=0.15)
        line("Ulam described the idea to his colleague John von Neumann.", Create(tl), FadeIn(yrs), FadeIn(e1),
             run_time=0.9)
        done()
        plan = ink_card(VGroup(note("von Neumann to Robert Richtmyer, March 1947:", 14, SEPIA),
                               serif("follow 100 neutrons", 22, INK),
                               serif("through their collisions", 22, INK),
                               note("one punched card per neutron", 14, INK)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(3.2, -0.6))
        line("In March 1947, von Neumann wrote out a plan for a computer to follow a hundred neutrons through their "
             "collisions.", FadeIn(e2), FadeIn(plan, shift=UP * 0.1), run_time=0.9)
        done()
        line("In the spring of 1948, the first of these calculations ran on the ENIAC, one of the first electronic "
             "computers.", FadeIn(e3), FadeOut(plan), run_time=0.9)
        eniac = VGroup()
        for k in range(6):
            pnl = Rectangle(width=0.55, height=1.4, stroke_color=INK, stroke_width=1.6, fill_color=PAPER_DARK,
                            fill_opacity=0.8)
            knobs = VGroup(*[Circle(radius=0.05, stroke_color=INK, stroke_width=1).move_to(pnl.get_center() +
                                                                                           P(-0.12 + 0.12 * (j % 3), 0.45 - 0.22 * (j // 3)))
                             for j in range(15)])
            eniac.add(VGroup(pnl, knobs))
        eniac.arrange(RIGHT, buff=0.06).move_to(P(3.2, -0.75))
        eniac_l = note("the ENIAC (schematic)", 14).next_to(eniac, DOWN, buff=0.1)
        self.play(FadeIn(eniac), FadeIn(eniac_l), run_time=0.8)
        done()
        kv = note("Klára von Neumann and Nicholas Metropolis prepared the machine", 15, INK) \
            .next_to(eniac_l, DOWN, buff=0.15)
        line("Von Neumann's wife, Klára, helped prepare the machine, with the physicist Nicholas Metropolis.",
             FadeIn(kv), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(core, nuclei, paths, marks, tally2, tl, yrs, e1, e2, e3, eniac, eniac_l, kv)),
                  run_time=0.8)
        # the name
        met = VGroup(serif("Nicholas Metropolis", 30, INK), note("physicist, Los Alamos", 16)).arrange(DOWN, buff=0.06) \
            .move_to(P(0, 2.6))
        line("Metropolis also suggested the method's name.", FadeIn(met), run_time=0.7)
        done()
        uncle = ink_card(VGroup(note("Ulam’s uncle would borrow money from relatives,", 20, INK),
                                note("because he “just had to go to Monte Carlo”", 20, RED_INK),
                                note("Metropolis, Los Alamos Science (1987)", 12, SEPIA)).arrange(DOWN, buff=0.08),
                         pad=0.25).move_to(P(0, 0.9))
        line("Ulam had an uncle who would borrow money from relatives, because he just had to go to Monte Carlo.",
             FadeIn(uncle, shift=UP * 0.1), run_time=0.9)
        done()
        mc = serif("The Monte Carlo method", 50, RED_INK, bold=True).move_to(P(0, -0.9))
        line("So the method was named after the casino town. The Monte Carlo method.", run_time=0.8)
        self.wait(max(0.3, rest() - 2.2))
        self.play(Write(mc), run_time=1.2)
        done()
        fermi = note("Enrico Fermi, Rome, 1930s: the same trick, unpublished", 18, SEPIA).move_to(P(0, -2.1))
        line("Ulam was not quite the first. In the nineteen-thirties, Enrico Fermi had used the same trick in Rome, but he never "
             "published it.", FadeIn(fermi), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(uncle, mc, fermi, met)), run_time=0.8)

        # ================= payoff: Canfield today =================
        lay2 = canfield_layout(P(-3.6, 0.5), 0.75)
        line("And Ulam's solitaire question? It is still answered his way.", FadeIn(lay2), run_time=0.9)
        done()
        bar_w = 6.0
        base = P(0.3, 0.9)
        frame_bar = Rectangle(width=bar_w, height=0.55, stroke_color=INK, stroke_width=2).move_to(base + P(bar_w / 2, 0))
        win = Rectangle(width=bar_w * 35606 / 50000, height=0.55, stroke_width=0, fill_color=RED_INK, fill_opacity=0.8) \
            .align_to(frame_bar, LEFT).align_to(frame_bar, DOWN)
        b_t = VGroup(serif("50,000 random deals", 22, INK), note("J. Wolter’s computer solver, 2013", 15)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(frame_bar, UP, buff=0.15, aligned_edge=LEFT)
        line("In 2013, a programmer named Jan Wolter had a computer solver play fifty thousand random deals of "
             "Canfield.", FadeIn(frame_bar), FadeIn(b_t), run_time=0.9)
        done()
        w_l = serif("solver won 35,606: about 71%", 22, RED_INK, bold=True).next_to(frame_bar, DOWN, buff=0.15,
                                                                                    aligned_edge=LEFT)
        line("It found a way to win about seventy-one percent of them.", GrowFromEdge(win, LEFT), FadeIn(w_l),
             run_time=1.2)
        done()
        hum = Rectangle(width=bar_w * 0.35, height=0.55, stroke_width=0, fill_color=SEPIA, fill_opacity=0.7)
        hum_f = Rectangle(width=bar_w, height=0.55, stroke_color=INK, stroke_width=2).move_to(base + P(bar_w / 2, -2.0))
        hum.align_to(hum_f, LEFT).align_to(hum_f, DOWN)
        h_l = VGroup(serif("skilled players: about a third", 22, SEPIA, bold=True),
                     note("claims Wolter reports as credible (around 35%)", 14)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(hum_f, DOWN, buff=0.15, aligned_edge=LEFT)
        line("Skilled human players, he reports, win something like a third of their games.", FadeIn(hum_f),
             GrowFromEdge(hum, LEFT), FadeIn(h_l), run_time=1.2)
        done()
        line("Ulam's question was answered by Ulam's method. Lay it out many times, and count.",
             Indicate(win, color=RED_INK, scale_factor=1.05), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(lay2, frame_bar, win, b_t, w_l, hum, hum_f, h_l)), run_time=0.8)

        # ================= where it works today =================
        head = spaced("Where it works today", 20).move_to(P(0, 3.05))
        line("That idea now works in many fields.", FadeIn(head), run_time=0.8)
        done()
        xs = [-4.4, 0.0, 4.4]
        # 1. shielding: particle tracks stopped in a wall
        wall = Rectangle(width=0.6, height=2.0, stroke_color=INK, stroke_width=2, fill_color=FADED, fill_opacity=0.4) \
            .move_to(P(xs[0] + 0.6, 0.9))
        srng = np.random.default_rng(3)
        tracks = VGroup()
        for _ in range(7):
            y0 = srng.uniform(0.2, 1.6)
            pts_ = [P(xs[0] - 1.6, y0), P(xs[0] + 0.3 + srng.uniform(0, 0.4), y0 + srng.uniform(-0.3, 0.3))]
            pts_.append(pts_[-1] + P(srng.uniform(-0.3, 0.1), srng.uniform(-0.3, 0.3)))
            tracks.add(VMobject(stroke_color=RED_INK, stroke_width=2).set_points_as_corners(pts_))
        p1 = VGroup(serif("Radiation", 22, INK, bold=True), note("MCNP, Los Alamos: shielding,", 15, INK),
                    note("reactor design, medical physics", 15, INK)).arrange(DOWN, buff=0.04) \
            .move_to(P(xs[0], -0.8))
        line("Los Alamos still develops a Monte Carlo code called MCNP. It is used for radiation shielding, reactor "
             "design and medical physics.", FadeIn(wall), FadeIn(p1), run_time=0.9)
        self.play(LaggedStart(*[Create(t) for t in tracks], lag_ratio=0.2), run_time=max(1.0, rest() - 0.3))
        done()
        # 2. weather ensemble
        wax = Axes(x_range=[0, 5, 1], y_range=[0, 3, 1], x_length=3.0, y_length=2.0,
                   axis_config={"color": INK, "stroke_width": 1.5, "include_ticks": False, "include_tip": False}) \
            .move_to(P(xs[1], 0.9))
        wrng = np.random.default_rng(11)
        ens = VGroup()
        for k in range(12):
            y = 1.5 + wrng.normal(0, 0.03)
            ys = [y]
            for t in range(50):
                y += wrng.normal(0, 0.03 + 0.004 * t)
                ys.append(y)
            xs_ = np.linspace(0, 5, 51)
            ens.add(VMobject(stroke_color=RED_INK if k == 0 else SEPIA, stroke_width=2 if k == 0 else 1.3,
                             stroke_opacity=1 if k == 0 else 0.7)
                    .set_points_smoothly([wax.c2p(a, min(2.9, max(0.1, b))) for a, b in zip(xs_, ys)]))
        p2 = VGroup(serif("Weather", 22, INK, bold=True), note("many runs from slightly", 15, INK),
                    note("different starts (schematic)", 15, INK)).arrange(DOWN, buff=0.04).move_to(P(xs[1], -0.8))
        line("Weather forecasters run their models many times from slightly different starts, to see how sure a "
             "forecast is.", FadeIn(wax), FadeIn(p2), run_time=0.8)
        self.play(LaggedStart(*[Create(e) for e in ens], lag_ratio=0.1), run_time=max(1.0, rest() - 0.3))
        done()
        # 3. light paths
        lamp = Circle(radius=0.18, color=SEPIA, fill_color="#e8c46a", fill_opacity=1).move_to(P(xs[2] - 1.2, 1.7))
        cam = Polygon(P(xs[2] + 1.4, 0.6), P(xs[2] + 1.0, 0.85), P(xs[2] + 1.0, 0.35), color=INK, fill_color=INK,
                      fill_opacity=1)
        floor_ = Line(P(xs[2] - 1.6, 0.0), P(xs[2] + 1.6, 0.0), color=INK, stroke_width=2)
        ball = Circle(radius=0.35, color=INK, fill_color=PAPER_DARK, fill_opacity=1).move_to(P(xs[2] - 0.1, 0.35))
        lrng = np.random.default_rng(5)
        rays = VGroup()
        for _ in range(6):
            b1 = P(lrng.uniform(-1.4, 0.9) + xs[2], 0.0)
            rays.add(VMobject(stroke_color=RED_INK, stroke_width=1.6, stroke_opacity=0.8).set_points_as_corners(
                [cam.get_left(), b1, P(lrng.uniform(-1.2, 1.0) + xs[2], 1.3 + lrng.uniform(0, 0.4)), lamp.get_center()]))
        p3 = VGroup(serif("Film", 22, INK, bold=True), note("random paths of light;", 15, INK),
                    note("Finding Dory, Pixar, 2016", 15, INK)).arrange(DOWN, buff=0.04).move_to(P(xs[2], -0.8))
        line("And animated films are lit by tracing random paths of light. Pixar's first feature film made this way "
             "was Finding Dory, in 2016.", FadeIn(VGroup(lamp, cam, floor_, ball)), FadeIn(p3), run_time=0.8)
        self.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.25), run_time=max(1.0, rest() - 0.3))
        done()
        self.play(clear(), FadeOut(VGroup(head, wall, tracks, p1, wax, ens, p2, lamp, cam, floor_, ball, rays, p3)),
                  run_time=0.8)

        # ================= try it yourself =================
        ty = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        side = 3.6
        o = P(-5.4, -1.75)
        sq = Square(side, stroke_color=INK, stroke_width=2.4, fill_color="#f7efdc", fill_opacity=0.6) \
            .move_to(o + P(side / 2, side / 2))
        arc = Arc(radius=side, start_angle=0, angle=PI / 2, arc_center=o, color=RED_INK, stroke_width=3)
        rrng = np.random.default_rng(76)
        grains = rrng.uniform(0, 1, (160, 2))
        rice = VGroup(*[Ellipse(width=0.09, height=0.04, stroke_width=0,
                                fill_color=RED_INK if (g ** 2).sum() <= 1 else INK, fill_opacity=0.9)
                        .rotate(rrng.uniform(0, PI)).move_to(o + P(g[0] * side, g[1] * side)) for g in grains])
        n_in = int(((grains ** 2).sum(axis=1) <= 1).sum())
        rice_l = note(f"160 grains, {n_in} inside: 4 × {n_in}/160 = {4 * n_in / 160:.2f}", 15, INK) \
            .next_to(sq, DOWN, buff=0.12)
        steps = VGroup(
            serif("1.  Draw a square and a quarter circle", 24, INK),
            serif("     from one corner, radius = the side.", 24, INK),
            serif("2.  Drop rice over it from a height.", 24, INK),
            serif("3.  Count grains inside the curve,", 24, INK),
            serif("     and grains in the whole square.", 24, INK),
            serif("4.  π ≈ 4 × inside ÷ all", 26, RED_INK, bold=True),
            serif("5.  Double the rice. Does it improve fast?", 24, INK),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P(2.5, 0.25))
        steps.scale_to_fit_width(min(steps.width, 7.0)).set_x(2.5)
        line("Try it yourself. Draw a square on paper, and a quarter circle from one corner, with the square's side "
             "as its radius.", FadeIn(ty), Create(sq), FadeIn(steps[:2]), run_time=1.0)
        self.play(Create(arc), run_time=0.9)
        done()
        line("Drop a handful of rice over it, and count the grains inside the curve, and the grains in the whole "
             "square.", FadeIn(steps[2:5]), LaggedStart(*[FadeIn(g) for g in rice], lag_ratio=0.02), run_time=2.0)
        done()
        line("Four times the share inside is your estimate of pi. Then use twice as much rice, and see how slowly it "
             "improves.", FadeIn(steps[5]), FadeIn(rice_l), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(steps[6]), run_time=0.6)
        done()
        line("Ulam's lesson fits in one line. When a problem is too hard to calculate, play it many times, and count.",
             run_time=0.8)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(ty, sq, arc, rice, rice_l, steps)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Stanislaw Ulam, Adventures of a Mathematician (1976) · sources in the episode "
                          "notes", 17),
                     note("facts checked against Eckhardt and Metropolis, Los Alamos Science (1987); MacTutor; "
                          "LANL (2023); Wolter (2013); Wikipedia", 16),
                     note("silhouette stylised · card deal, tally, neutrons, ENIAC and today’s uses schematic · darts "
                          "a real random sample · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class UlamThumb(Scene):
    """Still: manim -qh -s episodes/I076_ulam_monte_carlo.py UlamThumb
    Channel style: left, the dart square with the real sample (red inside) and the formula beneath;
    right, big serif title, red hook, short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        db = DartBoard(side=4.4, center=P(-3.6, 0.45))
        dots = db.dots(0, 1500, r=0.035)
        c1 = card("A", "S", w=0.9, h=1.28).rotate(-12 * DEGREES).move_to(P(-1.55, 2.25))
        form = MathTex(r"\pi \approx 4 \times \frac{\text{inside}}{\text{all}}", font_size=52, color=RED_INK) \
            .next_to(db, DOWN, buff=0.2)
        self.add(db, dots, c1, form)
        title = VGroup(serif("Ulam’s", 92, INK, bold=True), serif("Solitaire", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = serif("play it 100 times", 46, RED_INK, italic=True)
        s1 = serif("the card game that became", 26, INK, italic=True)
        s2 = serif("the Monte Carlo method", 26, INK, italic=True)
        s3 = serif("Los Angeles, 1946", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.6)).move_to([3.4, 0.1, 0]).align_to(P(0.4, 0), LEFT)
        self.add(blk)


class UlamShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I076_ulam_monte_carlo.py UlamShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text.replace("'", "’"), 25)]) \
                .arrange(DOWN, buff=0.07)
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

        done = self.vo_wait
        top = VGroup(serif("Stanislaw Ulam", 24, RED_INK, bold=True), note("Los Angeles · 1946", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        um = ulam_cameo(0.7).move_to(P(0, 1.35))
        sil = note("silhouette stylised", 11).next_to(um, DOWN, buff=0.1)
        line("In 1946, while recovering from brain surgery, the mathematician Stanislaw Ulam played solitaire, and "
             "asked a question.", FadeIn(top), FadeIn(um), FadeIn(sil), run_time=0.8)
        done()
        lay = canfield_layout(P(0, 1.1), 0.6)
        q = serif("What are the chances it comes out?", 17, RED_INK, bold=True)
        q.scale_to_fit_width(min(q.width, 3.6)).move_to(P(0, -0.35))
        line("What are the chances that a game comes out?", FadeOut(um), FadeOut(sil), FadeIn(lay), FadeIn(q),
             run_time=0.8)
        done()
        s = str(FACT52)
        big = VGroup(*[serif(s[k:k + 17], 17, RED_INK) for k in range(0, 68, 17)]).arrange(DOWN, buff=0.05) \
            .move_to(P(0, 1.1))
        bl = note("ways to shuffle 52 cards: 68 digits", 13, INK).next_to(big, DOWN, buff=0.12)
        line("Counting was hopeless. Fifty-two cards can be shuffled in a number of ways with sixty-eight digits.",
             FadeOut(lay), FadeOut(q), run_time=0.6)
        self.play(Write(big), FadeIn(bl), run_time=max(1.0, rest() - 0.3))
        done()
        idea = serif("Play it 100 times. Count.", 22, RED_INK, bold=True).move_to(P(0, 1.1))
        line("So he had another idea. Play it a hundred times, and count.", FadeOut(big), FadeOut(bl),
             FadeIn(idea, shift=UP * 0.1), run_time=0.8)
        done()
        db = DartBoard(side=3.0, center=P(0, 1.0))
        cnt = [None]

        def cnt_at(n):
            return VGroup(serif(f"{n:,} darts", 16, INK), serif(f"π ≈ {fmt_est(n)}", 20, RED_INK, bold=True)) \
                .arrange(RIGHT, buff=0.3).move_to(P(0, -0.85))

        line("Here's the same trick on a circle. Throw random darts into a square, count the ones inside, and pi "
             "appears.", FadeOut(idea), FadeIn(db), run_time=0.8)
        first = True
        for a, b, rt in ((0, 10, 0.8), (10, 100, 1.0), (100, 1000, 1.4)):
            d = db.dots(a, b, r=0.03)
            new = cnt_at(b)
            if first:
                self.play(LaggedStart(*[FadeIn(x) for x in d], lag_ratio=0.02), FadeIn(new), run_time=rt)
                cnt[0] = new
                first = False
            else:
                self.play(LaggedStart(*[FadeIn(x) for x in d], lag_ratio=0.005), Transform(cnt[0], new), run_time=rt)
        done()
        tease = serif("How did a card game get there?", 16, INK, bold=True).move_to(P(0, 2.95))
        line("Within two years, this trick was running on one of the first electronic computers, following neutrons. "
             "How did a card game get there?", FadeOut(top), run_time=0.6)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(tease), run_time=0.6)
        done()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Ulam’s Solitaire", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, -0.85)).set_z_index(6)
        line("The full story is on the channel.", FadeOut(cnt[0]), FadeIn(full, shift=UP * 0.1), run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
