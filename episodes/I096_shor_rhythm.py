"""I096 The Machine That Hears the Rhythm, Science Stories series S01, Part 4 of 5.

Script and sources: episodes/I096_script.md · series bible: episodes/S01_public_key_series.md

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I096_shor_rhythm.py ShorRhythm
Then:    scripts/finish_video.sh media/videos/I096_shor_rhythm/1080p30/ShorRhythm.mp4 out/I096_shor_rhythm.mp4
Thumb:   manim -qh -s episodes/I096_shor_rhythm.py ShorThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I096_shor_rhythm.py ShorShort
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, ShortScene, helpers

wof.VOICE_SPEED = 0.9          # Style Notes: slower, clearer narration
PRONOUNCE.update({"a real key's clock": "ɐ ɹˈiːl kˈiːz klˈɑːk"})

# ---------------- every number said or shown, checked ----------------
N, MSG = 3233, 65
assert N == 61 * 53


def order(a, n):
    k, x = 1, a % n
    while x != 1:
        x = x * a % n
        k += 1
    return k


R15 = [pow(7, x, 15) for x in range(16)]
assert R15 == [1, 7, 4, 13] * 4 and order(7, 15) == 4 and pow(7, 2, 15) == 4 and (4 - 1) * (4 + 1) == 15
ORD65 = order(MSG, N)
HALF = pow(MSG, ORD65 // 2, N)
assert ORD65 == 780 and HALF == 794 and 793 == 13 * 61 and 795 == 15 * 53
assert math.gcd(793, N) == 61 and math.gcd(795, N) == 53
CYCLE65 = [pow(MSG, k, N) for k in range(ORD65 + 1)]         # 65^0 .. 65^780 on the 3233-clock
assert CYCLE65[0] == 1 and CYCLE65[-1] == 1 and CYCLE65[390] == 794
assert len(str(2 ** 300)) == 91
# Fourier picture: the positions with value 1 (one rhythm class) through a 16-slot transform
XS = [x for x in range(16) if R15[x] == 4]
PROB = [abs(sum(cmath.exp(2j * math.pi * x * k / 16) for x in XS)) ** 2 / (len(XS) * 16) for k in range(16)]
assert all(abs(PROB[k] - (0.25 if k % 4 == 0 else 0.0)) < 1e-9 for k in range(16))
assert [pow(11, k, 21) for k in range(1, 7)] == [11, 16, 8, 4, 2, 1] and math.gcd(7, 21) == 7 and math.gcd(9, 21) == 3


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def padlock(closed=True, scale=1.0, color=INK, body=PAPER_DARK):
    b = RoundedRectangle(corner_radius=0.12, width=1.2, height=0.95, stroke_color=color, stroke_width=4,
                         fill_color=body, fill_opacity=1)
    hole = VGroup(Circle(0.09, fill_color=color, fill_opacity=1, stroke_width=0).move_to(P(0, 0.06)),
                  Rectangle(width=0.07, height=0.22, fill_color=color, fill_opacity=1, stroke_width=0)
                  .move_to(P(0, -0.1)))
    shackle = Arc(radius=0.4, start_angle=0, angle=PI, color=color, stroke_width=9).move_to(P(0, 0.72))
    legs = VGroup(Line(P(-0.4, 0.72), P(-0.4, 0.47), color=color, stroke_width=9),
                  Line(P(0.4, 0.72), P(0.4, 0.47), color=color, stroke_width=9))
    sh = VGroup(shackle, legs)
    if not closed:
        sh.shift(UP * 0.28).rotate(-25 * DEGREES, about_point=P(-0.4, 0.75))
    return VGroup(sh, b, hole).scale(scale)


def person(name, sub, kind="plain", scale=0.65):
    c = cameo(kind, scale)
    if kind == "plain":
        c[2][1][0].set_opacity(0)
    lab = VGroup(serif(name, 19, INK), note(sub, 13)).arrange(DOWN, buff=0.03).next_to(c, DOWN, buff=0.1)
    return VGroup(c, lab)


def card(*lines, pad=0.22, buff=0.07):
    return ink_card(VGroup(*lines).arrange(DOWN, buff=buff), pad=pad)


class Clock(VGroup):
    """A remainder clock with n positions, 0 at the top, counting clockwise."""

    def __init__(self, n, radius=1.8, center=ORIGIN, labels=True, label_size=20, ticks=None, **kw):
        super().__init__(**kw)
        self.n, self.r, self.c = n, radius, np.array(center, dtype=float)
        self.face = Circle(radius, color=INK, stroke_width=3).move_to(self.c)
        self.add(self.face)
        self.labels = VGroup()
        for v in (range(n) if ticks is None else ticks):
            d = self.dir(v)
            self.add(Line(self.c + d * (radius - 0.1), self.c + d * radius, color=INK, stroke_width=2))
            if labels:
                self.labels.add(serif(str(v), label_size, INK).move_to(self.c + d * (radius + 0.3)))
        self.add(self.labels)

    def dir(self, v):
        a = TAU * v / self.n
        return np.array([math.sin(a), math.cos(a), 0.0])

    def pos(self, v, inset=0.0):
        return self.c + self.dir(v) * (self.r - inset)


def header(text):
    return spaced(text, 18, SEPIA).move_to(P(0, 3.05))


COLS = {1: INK, 7: BLUE_INK, 4: RED_INK, 13: "#5f8a4a"}


def wave(x0, x1, y, amp, phase=0.0, color=INK, k=2.2, width=3):
    return ParametricFunction(lambda t: P(t, y + amp * math.sin(k * t + phase)), t_range=[x0, x1], color=color,
                              stroke_width=width)


class ShorRhythm(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)
        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text).replace("'", "’")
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def wipe(*mobs, run_time=0.6):
            self.play(clear(), *[FadeOut(m) for m in mobs], run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        def later(anims, before=2.0, run_time=0.8):
            """Wait until `before` seconds before the current line ends, then play."""
            self.wait(max(0.2, rest() - before))
            self.play(*anims, run_time=run_time)

        # ================= title =================
        series = spaced("Science Stories", 20).move_to(P(0, 2.2))
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        part = note("The Lock With a Public Key · Part 4 of 5", 22, SEPIA).next_to(orn1, DOWN, buff=0.25)
        title = serif("The Machine That Hears the Rhythm", 52).next_to(part, DOWN, buff=0.25)
        orn2 = ornament(2.2).next_to(title, DOWN, buff=0.35)
        credit = note("series after S. Singh, The Code Book (1999) and the sources in the episode notes", 15) \
            .move_to(P(0, -2.5))
        self.vo("Science Stories. The lock with a public key. Part four.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), FadeIn(part), run_time=1.0)
        self.play(Write(title), run_time=1.3)
        self.play(GrowFromCenter(orn2), FadeIn(credit), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(series, orn1, part, title, orn2, credit)), run_time=0.7)

        # ================= so far =================
        hdr = header("so far")
        big = Clock(N, 2.1, P(-3.0, 0.3), labels=False, ticks=[0, 1000, 2000, 3000])
        blabs = VGroup(*[note(str(v), 12, FADED).move_to(big.c + big.dir(v) * (big.r + 0.3))
                         for v in (0, 1000, 2000, 3000)])
        keys = VGroup(MathTex(r"3233 = 61 \times 53", color=INK, font_size=42),
                      note("the clock from Part 3", 16)).arrange(DOWN, buff=0.1).move_to(P(2.8, 1.6))
        line("So far, we have built RSA's lock on a clock. Two secret primes, sixty-one and fifty-three, make a clock of "
             "3233.", FadeIn(hdr), Create(big.face), FadeIn(VGroup(*big[1:])), FadeIn(blabs), FadeIn(keys),
             run_time=1.2)
        self.vo_wait()
        hops = VGroup(*[Line(big.pos(a, 0.2), big.pos(b, 0.2), color=SEPIA, stroke_width=1.3, stroke_opacity=0.6)
                        for a, b in zip(CYCLE65[1:18], CYCLE65[2:19])])
        own = VGroup(padlock(True, 0.45), note("the owner knows the cycle lengths, so gets home", 16, INK)) \
            .arrange(RIGHT, buff=0.2).move_to(P(2.8, 0.4))
        line("Raise a number to a power on that clock, and it hops around in a cycle. The owner knows how long the cycles "
             "are, so the owner can get home.", LaggedStart(*[Create(h) for h in hops], lag_ratio=0.12), run_time=2.4)
        later([FadeIn(own)], before=3.0)
        self.vo_wait()
        hard = note("everyone else: split 3233, the hard direction", 16, RED_INK).move_to(P(2.8, -0.5))
        line("Anyone else would have to split the clock into its primes. And that's the hard direction.", FadeIn(hard),
             run_time=0.8)
        self.vo_wait()
        wipe(hdr, big, blabs, keys, hops, own, hard)

        # ================= the rhythm opens the lock =================
        hdr = header("a second way in")
        line("But there is a second way in, and it goes through the rhythm.", FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        c15 = Clock(15, 1.9, P(-3.0, 0.3), labels=True, label_size=22)
        dot = Dot(c15.pos(7, 0.35), radius=0.13, color=BLUE_INK)
        line("Go back to the small clock of fifteen. Take seven, and keep multiplying by seven.", Create(c15.face),
             FadeIn(VGroup(*c15[1:])), FadeIn(dot), run_time=1.0)
        self.vo_wait()
        trail = VGroup()
        tex = VGroup()
        steps = [(7, 4, r"7 \times 7 = 49 \;\to\; 4"), (4, 13, r"4 \times 7 = 28 \;\to\; 13"),
                 (13, 1, r"13 \times 7 = 91 \;\to\; 1"), (1, 7, r"1 \times 7 = 7")]
        line("You land on four. Then thirteen. Then one. Four steps, and then it repeats.", run_time=0.3)
        per = max(0.5, (rest() - 0.5) / 4)
        for i, (a, b, t) in enumerate(steps):
            arc = ArcBetweenPoints(c15.pos(a, 0.35), c15.pos(b, 0.35), angle=-0.9, color=BLUE_INK, stroke_width=3,
                                   stroke_opacity=0.7)
            m = MathTex(t, color=INK, font_size=34).move_to(P(2.6, 2.0 - 0.55 * i))
            trail.add(arc)
            tex.add(m)
            self.play(Create(arc), dot.animate.move_to(c15.pos(b, 0.35)), FadeIn(m), run_time=per)
        self.vo_wait()
        cyc = note("a cycle of four steps", 18, RED_INK).move_to(P(2.6, -0.3))
        half = Dot(c15.pos(4, 0.35), radius=0.15, color=RED_INK)
        half_l = note("halfway: two steps → 4", 16, RED_INK).next_to(cyc, DOWN, buff=0.15)
        line("So the cycle is four steps long. Go halfway round, two steps, and you land on four.", FadeIn(cyc),
             run_time=0.6)
        later([FadeIn(half), FadeIn(half_l), dot.animate.move_to(c15.pos(4, 0.35))], before=2.4)
        self.vo_wait()
        self.play(FadeOut(VGroup(tex, cyc, half_l)), run_time=0.4)
        pm = VGroup(MathTex(r"4 - 1 = 3", color=INK, font_size=50), MathTex(r"4 + 1 = 5", color=INK, font_size=50)) \
            .arrange(DOWN, buff=0.3).move_to(P(2.6, 1.0))
        line("Now take one off four, and add one to four. [pause] You get three and five.", FadeIn(pm[0]), run_time=0.8)
        later([FadeIn(pm[1])], before=1.6)
        self.vo_wait()
        prod = MathTex(r"3 \times 5 = 15", color=RED_INK, font_size=56).move_to(P(2.6, -0.6))
        sec = note("the secret primes", 18, RED_INK).next_to(prod, DOWN, buff=0.15)
        line("Three times five is fifteen. Those are the secret primes.", Write(prod), FadeIn(sec), run_time=1.0)
        self.vo_wait()
        wipe(c15, dot, trail, half, pm, prod, sec)

        big = Clock(N, 2.1, P(-3.0, 0.3), labels=False, ticks=[0, 1000, 2000, 3000])
        blabs = VGroup(*[note(str(v), 12, FADED).move_to(big.c + big.dir(v) * (big.r + 0.3))
                         for v in (0, 1000, 2000, 3000)])
        line("That's not luck. It works on Rivest's clock too.", Create(big.face), FadeIn(VGroup(*big[1:])),
             FadeIn(blabs), run_time=1.0)
        self.vo_wait()
        k = ValueTracker(1)
        pts = [big.pos(v, 0.2) for v in CYCLE65]
        path = always_redraw(lambda: VMobject(stroke_color=SEPIA, stroke_width=0.8, stroke_opacity=0.45)
                             .set_points_as_corners(pts[:max(2, int(k.get_value()) + 1)]))
        mdot = always_redraw(lambda: Dot(pts[int(k.get_value())], radius=0.09, color=RED_INK))
        cnt = always_redraw(lambda: VGroup(note("65 to the power", 15, INK),
                                           serif(f"{int(k.get_value())}", 34, RED_INK)).arrange(DOWN, buff=0.06)
                            .move_to(P(2.6, 1.9)))
        line("On the 3233-clock, sixty-five takes 780 steps to come back to one. Go halfway, 390 steps, and you land on "
             "794.", FadeIn(path), FadeIn(mdot), FadeIn(cnt), run_time=0.4)
        self.play(k.animate.set_value(780), run_time=max(2.0, rest() - 4.5), rate_func=linear)
        back = note("780 steps: back to 1", 16, INK).move_to(P(2.6, 1.0))
        self.play(FadeIn(back), run_time=0.4)
        self.play(k.animate.set_value(390), run_time=1.2)
        h_l = serif("794", 34, RED_INK).move_to(P(2.6, 0.2))
        h_n = note("halfway: 65 to the power 390", 15, INK).next_to(h_l, DOWN, buff=0.08)
        self.play(FadeIn(h_l), FadeIn(h_n), run_time=0.6)
        self.vo_wait()
        for m in (path, mdot, cnt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(cnt, back, h_n)), h_l.animate.move_to(P(2.6, 2.0)), run_time=0.5)
        nb = VGroup(serif("793", 34, INK), serif("795", 34, INK)).arrange(RIGHT, buff=1.6).move_to(P(2.6, 1.0))
        nb_l = VGroup(note("take one off", 14, INK).next_to(nb[0], UP, buff=0.08),
                      note("add one", 14, INK).next_to(nb[1], UP, buff=0.08))
        line("Take one off, and you get 793. Add one, and you get 795.", FadeIn(nb[0]), FadeIn(nb_l[0]), run_time=0.7)
        later([FadeIn(nb[1]), FadeIn(nb_l[1])], before=1.6, run_time=0.6)
        self.vo_wait()
        fac = VGroup(MathTex(r"793 = 13 \times", r"61", color=INK, font_size=38),
                     MathTex(r"795 = 15 \times", r"53", color=INK, font_size=38)).arrange(DOWN, buff=0.25) \
            .move_to(P(2.6, -0.1))
        line("793 is thirteen times sixty-one. And 795 is fifteen times fifty-three.", FadeIn(fac[0]), run_time=0.7)
        later([FadeIn(fac[1])], before=2.4)
        self.vo_wait()
        line("Out fall the two secret primes from the last episode. Sixty-one and fifty-three.",
             fac[0][1].animate.set_color(RED_INK).scale(1.3), fac[1][1].animate.set_color(RED_INK).scale(1.3),
             run_time=1.0)
        self.vo_wait()
        gcd = note("finding the shared prime: a quick, standard calculation (the greatest common divisor)", 14) \
            .move_to(P(2.3, -1.3))
        if gcd.width > 6.4:
            gcd.scale_to_fit_width(6.4)
        retry = note("if it misses: try another starting number", 14, RED_INK).next_to(gcd, DOWN, buff=0.1)
        line("Pulling a shared prime out of two numbers is quick. Sometimes the trick misses, and you simply try another "
             "starting number.", FadeIn(gcd), run_time=0.6)
        later([FadeIn(retry)], before=3.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(h_l, nb, nb_l, fac, gcd, retry)), run_time=0.4)
        rule = card(serif("find the cycle length", 24, INK), serif("→ split the clock → open the lock", 22, RED_INK)) \
            .move_to(P(2.6, 0.8))
        line("So if you can find how long a cycle is, you can split the clock, and open the lock.", FadeIn(rule,
                                                                                                      shift=UP * 0.1),
             run_time=0.8)
        self.vo_wait()
        step = note("an ordinary computer: one hop at a time", 17, INK).move_to(P(2.6, -0.4))
        line("Here's the catch. For an ordinary computer, finding the cycle means stepping around the clock, one hop at "
             "a time.", FadeIn(step), Indicate(mdot, color=RED_INK, scale_factor=2), run_time=1.0)
        self.vo_wait()
        hund = note("a 600-digit clock: a cycle can be hundreds of digits long", 17, RED_INK).next_to(step, DOWN,
                                                                                                    buff=0.2)
        line("On a clock six hundred digits long, a cycle can be hundreds of digits long too. No computer could ever "
             "count that many hops.", FadeIn(hund), run_time=0.8)
        self.vo_wait()
        ear = note("…unless a machine could hear the rhythm", 20, SEPIA).next_to(hund, DOWN, buff=0.35)
        line("Unless there was a machine that didn't have to count. One that could, in a sense, hear the rhythm.",
             FadeIn(ear), run_time=0.8)
        self.vo_wait()
        wipe(hdr, big, blabs, path, mdot, rule, step, hund, ear)

        # ================= Feynman =================
        hdr = header("to find that machine")
        line("To find that machine, we have to go back to 1981.", FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        fey = person("Richard Feynman", "physicist", "plain", 0.75).move_to(P(-4.4, 0.6))
        sil = note("silhouette stylised, not a likeness", 12).next_to(fey, DOWN, buff=0.08)
        house = VGroup(Polygon(P(-1.3, 0), P(0, 0.9), P(1.3, 0), stroke_color=INK, stroke_width=2.5,
                               fill_color=PAPER_DARK, fill_opacity=1),
                       Rectangle(width=2.2, height=1.2, stroke_color=INK, stroke_width=2.5, fill_color=PAPER_DARK,
                                 fill_opacity=1).move_to(P(0, -0.6)),
                       *[Rectangle(width=0.32, height=0.36, stroke_color=INK, stroke_width=1.5).move_to(P(x, -0.45))
                         for x in (-0.65, 0, 0.65)]).move_to(P(1.4, 1.2))
        h_l = note("Physics of Computation conference · Endicott House, M.I.T. · May 1981", 15, INK) \
            .next_to(house, DOWN, buff=0.2)
        line("That May, at a conference at the Endicott House of M.I.T., Richard Feynman gave a talk about simulating "
             "physics with computers.", FadeIn(fey), FadeIn(sil), FadeIn(house), FadeIn(h_l), run_time=1.0)
        self.vo_wait()
        atoms = note("ordinary computers struggle to imitate the quantum world", 17, INK).move_to(P(1.4, -0.8))
        line("Ordinary computers, he argued, struggle to imitate the quantum world of atoms and light.", FadeIn(atoms),
             run_time=0.8)
        self.vo_wait()
        line("His conclusion became famous.", FadeOut(house), FadeOut(h_l), FadeOut(atoms), run_time=0.5)
        self.vo_wait()
        quote = card(serif("“Nature isn’t classical, dammit,", 25, INK),
                     serif("and if you want to make a simulation of nature,", 25, INK),
                     serif("you’d better make it quantum mechanical.”", 25, RED_INK),
                     note("Richard Feynman, 1981", 14, SEPIA)).move_to(P(1.4, 0.7))
        line("\"Nature isn't classical, dammit, and if you want to make a simulation of nature, you'd better make it "
             "quantum mechanical.\"", FadeIn(quote, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        line("In other words, build computers out of quantum physics itself.",
             Indicate(quote[2][2], color=RED_INK, scale_factor=1.03), run_time=1.0)
        self.vo_wait()
        wipe(hdr, fey, sil, quote)

        # ================= what a qubit is =================
        hdr = header("what a qubit is")
        line("So what is a quantum computer?", FadeIn(hdr), run_time=0.5)
        self.vo_wait()
        sw_off = VGroup(RoundedRectangle(corner_radius=0.3, width=1.3, height=0.6, stroke_color=INK, stroke_width=3),
                        Circle(0.22, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(-0.33, 0))) \
            .move_to(P(-4.0, 1.0))
        sw_on = VGroup(RoundedRectangle(corner_radius=0.3, width=1.3, height=0.6, stroke_color=RED_INK,
                                        stroke_width=3),
                       Circle(0.22, fill_color=RED_INK, fill_opacity=1, stroke_width=0).move_to(P(0.33, 0))) \
            .move_to(P(-4.0, 1.0))
        bit_l = VGroup(note("a bit", 18, INK), note("0 or 1", 16)).arrange(DOWN, buff=0.05).next_to(sw_off, DOWN,
                                                                                                    buff=0.25)
        line("An ordinary bit is either nought or one. Like a light switch, it is off or on.", FadeIn(sw_off),
             FadeIn(bit_l), run_time=0.7)
        self.play(Transform(sw_off, sw_on), run_time=0.5)
        self.vo_wait()
        qc = P(0.2, 0.9)
        a0 = Arrow(qc, qc + P(-1.0, 0.75), buff=0, color=BLUE_INK, stroke_width=6)
        a1 = Arrow(qc, qc + P(1.15, 0.45), buff=0, color=RED_INK, stroke_width=6)
        a_l = VGroup(note("arrow for 0", 15, BLUE_INK).next_to(a0.get_end(), UP, buff=0.08),
                     note("arrow for 1", 15, RED_INK).next_to(a1.get_end(), UP, buff=0.08))
        q_l = VGroup(note("a qubit", 18, INK), note("a blend of 0 and 1", 16)).arrange(DOWN, buff=0.05) \
            .move_to(P(0.2, -0.2))
        line("A qubit, a quantum bit, can be in a blend of nought and one at the same time.", GrowArrow(a0),
             GrowArrow(a1), FadeIn(q_l), run_time=1.0)
        self.vo_wait()
        amp = note("amplitudes: arrows with a length and a direction", 16, INK).move_to(P(0.2, -0.75))
        line("The blend is described by two numbers called amplitudes. Think of each one as an arrow, with a length and "
             "a direction.", FadeIn(a_l), FadeIn(amp), run_time=0.8)
        self.vo_wait()
        outc = VGroup(serif("look →", 22, INK), serif("1", 40, RED_INK)).arrange(RIGHT, buff=0.3).move_to(P(4.4, 0.9))
        likely = note("longer arrow, likelier answer", 15, INK).next_to(outc, DOWN, buff=0.15)
        line("When you look at the qubit, you see nought or one, never both. The longer the arrow, the likelier that "
             "answer.", FadeIn(outc), run_time=0.7)
        later([FadeIn(likely)], before=2.2)
        self.vo_wait()
        self.play(FadeOut(VGroup(sw_off, bit_l, a0, a1, a_l, q_l, amp, outc, likely)), run_time=0.4)
        grids = VGroup()
        for i, (nq, na) in enumerate([(1, 2), (2, 4), (3, 8)]):
            arrs = VGroup(*[Arrow(P(0, 0), P(0.0, 0.55), buff=0, color=SEPIA, stroke_width=4,
                                  max_tip_length_to_length_ratio=0.3) for _ in range(na)]).arrange(RIGHT, buff=0.12)
            lab = note(f"{nq} qubit{'s' if nq > 1 else ''}: {na} arrows", 16, INK).next_to(arrs, DOWN, buff=0.12)
            grids.add(VGroup(arrs, lab))
        grids.arrange(RIGHT, buff=0.9).move_to(P(0, 1.3))
        line("Add more qubits, and the number of arrows doubles each time. Three qubits carry eight arrows.",
             LaggedStart(*[FadeIn(g) for g in grids], lag_ratio=0.6), run_time=2.4)
        self.vo_wait()
        bigN = str(2 ** 300)
        num = VGroup(serif(bigN[:46], 21, RED_INK), serif(bigN[46:], 21, RED_INK)).arrange(DOWN, buff=0.06) \
            .move_to(P(0, -0.3))
        num_l = note("300 qubits: this many arrows (91 digits)", 16, INK).next_to(num, DOWN, buff=0.15)
        line("Three hundred qubits carry a number of arrows ninety-one digits long.", FadeIn(num), FadeIn(num_l),
             run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(grids, num, num_l)), run_time=0.4)
        myth = card(serif("not: “tries every answer at once”", 24, RED_INK)).move_to(P(0, 1.2))
        x_ = Cross(myth, stroke_color=RED_INK, stroke_width=4, scale_factor=0.9)
        line("Here's the part that is often told wrongly. [pause] A quantum computer does not simply try every answer at "
             "once and hand you the right one.", FadeIn(myth), run_time=0.6)
        later([Create(x_)], before=2.5)
        self.vo_wait()
        one = note("look: one answer, at random · the other arrows are gone", 17, INK).move_to(P(0, 0.0))
        line("When you look, you get one answer, at random. All the other arrows are gone.", FadeIn(one), run_time=0.7)
        self.vo_wait()
        self.play(FadeOut(VGroup(myth, x_, one)), run_time=0.4)
        wa = wave(-5.5, -0.8, 1.6, 0.35, 0, BLUE_INK)
        wb = wave(-5.5, -0.8, 0.8, 0.35, 0, BLUE_INK)
        ws = wave(-5.5, -0.8, -0.3, 0.7, 0, INK, width=4)
        wc = wave(0.8, 5.5, 1.6, 0.35, 0, RED_INK)
        wd = wave(0.8, 5.5, 0.8, 0.35, PI, RED_INK)
        we = Line(P(0.8, -0.3), P(5.5, -0.3), color=INK, stroke_width=4)
        l_add = note("in step: they add up", 16, INK).next_to(ws, DOWN, buff=0.2)
        l_can = note("out of step: they cancel", 16, RED_INK).next_to(we, DOWN, buff=0.55)
        plus = VGroup(MathTex("+", color=INK, font_size=34).move_to(P(-6.0, 1.2)),
                      MathTex("=", color=INK, font_size=34).move_to(P(-6.0, 0.25)),
                      MathTex("+", color=INK, font_size=34).move_to(P(0.4, 1.2)),
                      MathTex("=", color=INK, font_size=34).move_to(P(0.4, 0.25)))
        line("The real trick is that arrows can add up or cancel out, like ripples on a pond.", Create(wa), Create(wb),
             Create(wc), Create(wd), FadeIn(plus), run_time=1.4)
        later([Create(ws), Create(we), FadeIn(l_add), FadeIn(l_can)], before=1.5, run_time=1.0)
        self.vo_wait()
        line("A clever program arranges things so that the arrows for wrong answers cancel, and the arrows for useful "
             "answers pile up.", Indicate(ws, color=INK), Indicate(we, color=RED_INK), run_time=1.2)
        self.vo_wait()
        line("Then, when you look, you will very probably see something useful.", run_time=0.4)
        self.vo_wait()
        struct = note("it needs structure · a rhythm is structure", 18, RED_INK).move_to(P(0, -1.8))
        line("That only works for problems with a special kind of structure. And a rhythm is exactly that kind of "
             "structure.", FadeIn(struct), run_time=0.8)
        self.vo_wait()
        wipe(hdr, wa, wb, wc, wd, ws, we, l_add, l_can, plus, struct)

        # ================= Shor's week =================
        hdr = header("Shor's week")
        shor = person("Peter Shor", "mathematician, Bell Labs", "plain", 0.75).move_to(P(-4.5, 0.6))
        sil = note("silhouette stylised, not a likeness", 12).next_to(shor, DOWN, buff=0.08)
        line("In the early 1990s, Peter Shor was a mathematician at Bell Labs in New Jersey.", FadeIn(hdr), FadeIn(shor),
             FadeIn(sil), run_time=0.9)
        self.vo_wait()
        sim = card(note("Daniel Simon", 15, SEPIA), serif("a quantum computer finds a hidden", 20, INK),
                   serif("repeating pattern", 20, INK)).move_to(P(1.6, 1.9))
        line("He came across a paper by Daniel Simon, showing that a quantum computer could find a hidden repeating "
             "pattern in a certain puzzle.", FadeIn(sim, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        rej = stamp(r"\text{REJECTED}", RED_INK, -8 * DEGREES, 28).next_to(sim, RIGHT, buff=0.2)
        idea = note("Shor: the same idea could find the rhythm of a clock", 16, INK).move_to(P(1.6, 0.85))
        line("That paper had been rejected by a major conference. Shor saw that the same idea might find the rhythm of a "
             "clock.", FadeIn(rej, scale=1.3), run_time=0.6)
        later([FadeIn(idea)], before=3.0)
        self.vo_wait()
        tl = VGroup(card(note("April 1994 · a Tuesday", 14, SEPIA), serif("talk: the discrete logarithm", 18, INK)))
        tl.move_to(P(-0.6, -0.4))
        line("In April 1994, on a Tuesday, he gave a talk at Bell Labs on a related problem, called the discrete "
             "logarithm.", FadeIn(tl, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        chain_pts = [P(1.4 + 0.55 * i, -0.4 + 0.25 * math.sin(i * 1.3)) for i in range(7)]
        chain = VGroup(*[Dot(p, radius=0.06, color=SEPIA) for p in chain_pts])
        links = VGroup(*[DashedLine(a, b, color=SEPIA, stroke_width=2, dash_length=0.06)
                         for a, b in zip(chain_pts[:-1], chain_pts[1:])])
        vaz = note("Umesh Vazirani", 15, INK).next_to(chain_pts[-1], RIGHT, buff=0.15)
        line("Word spread. Rumours of the talk passed from person to person, like a game of telephone, all the way to "
             "the computer scientist Umesh Vazirani.", LaggedStart(*[FadeIn(d) for d in chain], lag_ratio=0.3),
             LaggedStart(*[Create(l_) for l_ in links], lag_ratio=0.3), run_time=3.0)
        self.play(FadeIn(vaz), run_time=0.5)
        self.vo_wait()
        fact = card(note("later that week", 14, SEPIA), serif("factoring", 22, RED_INK)).move_to(P(-0.6, -1.6))
        line("Later that same week, Shor solved factoring too.", FadeIn(fact, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        sf = card(note("autumn 1994 · Santa Fe", 14, SEPIA), serif("the paper", 20, INK)).move_to(P(3.2, -1.6))
        line("He presented the paper that autumn, at a conference in Santa Fe. Suddenly RSA had a theoretical enemy.",
             FadeIn(sf, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(hdr, shor, sil, sim, rej, idea, tl, chain, links, vaz, fact, sf)

        # ================= how the machine hears the rhythm =================
        hdr = header("how the machine hears the rhythm")
        line("Here is how his method works, on the clock of fifteen.", FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        xs = [-5.4 + 0.72 * i for i in range(16)]
        arrows = VGroup(*[Arrow(P(x, 1.2), P(x, 2.1), buff=0, color=INK, stroke_width=4,
                                max_tip_length_to_length_ratio=0.25) for x in xs])
        nums = VGroup(*[serif(str(i), 16, INK).move_to(P(x, 0.95)) for i, x in enumerate(xs)])
        n_l = note("16 arrows, all the same: every starting number from 0 to 15", 15, INK).move_to(P(0, 2.55))
        line("First, put a set of qubits into an equal blend of every starting number, from nought to fifteen. That "
             "makes sixteen arrows, all the same.", LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.05),
             FadeIn(nums), FadeIn(n_l), run_time=1.6)
        self.vo_wait()
        vals = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.05, width=0.6, height=0.45, stroke_width=0,
                                                fill_color=COLS[v], fill_opacity=0.25),
                               serif(str(v), 17, COLS[v])).move_to(P(x, 0.3)) for v, x in zip(R15, xs)])
        v_l = note("7 to the power of each number, on the 15-clock", 15, INK).move_to(P(0, -0.25))
        line("Then, in one sweep, compute seven to the power of each of those numbers, on the fifteen-clock.",
             LaggedStart(*[FadeIn(v, shift=DOWN * 0.1) for v in vals], lag_ratio=0.05), FadeIn(v_l), run_time=1.8)
        self.vo_wait()
        braces = VGroup(*[Brace(VGroup(vals[4 * j], vals[4 * j + 3]), DOWN, color=SEPIA, buff=0.05) for j in range(4)])
        b_l = note("a rhythm of four", 16, RED_INK).next_to(braces, DOWN, buff=0.1)
        line("Every arrow is now tied to a clock position. And those positions repeat in a rhythm of four. The rhythm "
             "is in there.", FadeOut(v_l), run_time=0.5)
        later([FadeIn(braces), FadeIn(b_l)], before=3.5)
        self.vo_wait()
        peek = SurroundingRectangle(VGroup(arrows[9], vals[9]), color=RED_INK, buff=0.06)
        lost = note("look now: one random number · the rhythm is lost", 16, RED_INK).move_to(P(0, -1.3))
        line("But you can't just look. Looking would give you one random number, and the rhythm would be lost.",
             Create(peek), FadeIn(lost), run_time=0.8)
        self.vo_wait()
        qft = card(serif("the quantum Fourier transform", 22, INK)).move_to(P(0, -1.3))
        line("So Shor's method does one more step, called the quantum Fourier transform.", FadeOut(peek), FadeOut(lost),
             FadeIn(qft), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(arrows, nums, n_l, vals, braces, b_l, qft)), run_time=0.5)

        # clapping picture
        beat_x = [-3.6 + 0.4 * i for i in range(21)]
        beats = VGroup(*[Line(P(x, 1.75), P(x, 2.15), color=INK, stroke_width=3 if i % 4 == 0 else 1,
                              stroke_opacity=1 if i % 4 == 0 else 0.3) for i, x in enumerate(beat_x)])
        beat_l = note("the drumbeat", 14, INK).next_to(beats, LEFT, buff=0.2)
        line("Here's one way to picture it. Clap along to a drumbeat.", FadeIn(beats), FadeIn(beat_l), run_time=0.8)
        self.vo_wait()
        good = VGroup(*[Dot(P(beat_x[i], 1.1), radius=0.08, color=INK) for i in range(0, 21, 4)])
        good_l = note("claps at its own pace", 14, INK).next_to(good, LEFT, buff=0.2)
        gsum = VGroup(*[Arrow(P(5.6, 0.0), P(5.6, 0.3 * (j + 1)), buff=0, color=INK,
                              stroke_width=5) for j in range(6)])
        g_tot = note("in step: they add up", 14, INK).next_to(gsum[-1], DOWN, buff=0.12)
        line("If you clap at the beat's own pace, every clap lands on a beat, and they all add up.",
             LaggedStart(*[FadeIn(d, scale=1.5) for d in good], lag_ratio=0.2), FadeIn(good_l), run_time=1.6)
        later([GrowArrow(gsum[-1]), FadeIn(g_tot)], before=1.6)
        self.vo_wait()
        bad = VGroup(*[Dot(P(beat_x[0] + 0.4 * 3 * i, 0.45), radius=0.08, color=RED_INK) for i in range(7)])
        bad_l = note("claps at a wrong pace", 14, RED_INK).next_to(bad, LEFT, buff=0.2)
        ang = [i * 3 / 4 * TAU for i in range(7)]
        tip = P(5.2, -1.4)
        segs = VGroup()
        for a in ang:
            d = P(0.45 * math.sin(a), 0.45 * math.cos(a))
            segs.add(Arrow(tip, tip + d, buff=0, color=RED_INK, stroke_width=4, max_tip_length_to_length_ratio=0.3))
            tip = tip + d
        b_tot = note("out of step: they go round and cancel", 14, RED_INK).move_to(P(4.6, -2.35))
        line("Clap at the wrong pace, and your claps drift in and out of step. Over a long song, they cancel out.",
             LaggedStart(*[FadeIn(d, scale=1.5) for d in bad], lag_ratio=0.2), FadeIn(bad_l), run_time=1.6)
        later([LaggedStart(*[GrowArrow(s_) for s_ in segs], lag_ratio=0.15), FadeIn(b_tot)], before=2.4, run_time=1.4)
        self.vo_wait()
        line("The quantum Fourier transform makes the arrows behave like those claps. Arrows for paces that don't fit "
             "the rhythm cancel out. Arrows for the true pace pile up.", run_time=0.4)
        self.vo_wait()
        self.play(FadeOut(VGroup(beats, beat_l, good, good_l, gsum[-1], g_tot, bad, bad_l, segs, b_tot)),
                  run_time=0.5)
        ax_y = -1.0
        slots = VGroup()
        for i, x in enumerate(xs):
            hgt = 3.0 * PROB[i] / 0.25
            bar = Rectangle(width=0.5, height=max(hgt, 0.02), stroke_width=0, fill_color=RED_INK,
                            fill_opacity=0.85 if hgt > 0.1 else 0.3).move_to(P(x, ax_y), aligned_edge=DOWN)
            slots.add(VGroup(bar, serif(str(i), 16, RED_INK if hgt > 0.1 else FADED).next_to(P(x, ax_y), DOWN,
                                                                                          buff=0.1)))
        base = Line(P(xs[0] - 0.4, ax_y), P(xs[-1] + 0.4, ax_y), color=INK, stroke_width=2)
        s_l = note("what you see when you look, after the transform (each peak: a 1 in 4 chance)", 14, INK) \
            .move_to(P(0, 2.5))
        line("On the fifteen-clock, all the weight lands on just four answers. Nought. Four. Eight. Twelve.",
             Create(base), FadeIn(s_l), run_time=0.6)
        self.play(LaggedStart(*[GrowFromEdge(s[0], DOWN) for s in slots], lag_ratio=0.04),
                  LaggedStart(*[FadeIn(s[1]) for s in slots], lag_ratio=0.04), run_time=max(1.0, rest() - 0.6))
        self.vo_wait()
        apart = VGroup(*[CurvedArrow(P(xs[4 * j], 2.2), P(xs[4 * j + 4], 2.2), angle=-0.8, color=SEPIA,
                                     stroke_width=2.5) for j in range(3)])
        ap_l = VGroup(*[note("4", 15, SEPIA).next_to(a, UP, buff=0.02) for a in apart])
        line("They are evenly spaced, four apart, so the rhythm is four. [pause] And four is the cycle we needed.",
             FadeOut(s_l), LaggedStart(*[Create(a) for a in apart], lag_ratio=0.3), FadeIn(ap_l), run_time=1.4)
        self.vo_wait()
        back = card(serif("cycle 4 → halfway → 4", 22, INK), serif("4 − 1 = 3,   4 + 1 = 5", 22, RED_INK)) \
            .move_to(P(0, -2.15))
        line("From there, it's the same as before. Halfway round lands on four, and four gives three and five.",
             FadeOut(apart), FadeOut(ap_l), FadeIn(back, shift=DOWN * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(slots, base, back)), run_time=0.4)
        cmp_ = VGroup(card(note("ordinary computer, counting hops", 15, SEPIA),
                           serif("longer than the age of the universe", 22, INK)),
                      card(note("a large enough quantum computer (estimate)", 15, SEPIA), serif("days", 26, RED_INK))) \
            .arrange(RIGHT, buff=0.6).move_to(P(0, 0.6))
        line("For a 617-digit clock, a large enough quantum computer would do the same thing in days, instead of longer "
             "than the age of the universe.", FadeIn(cmp_[1], shift=UP * 0.1), run_time=0.8)
        later([FadeIn(cmp_[0], shift=UP * 0.1)], before=3.0)
        self.vo_wait()
        wipe(hdr, cmp_)

        # ================= the machines we actually have =================
        hdr = header("the machines we actually have")
        line("So has anyone done it?", FadeIn(hdr), run_time=0.5)
        self.vo_wait()
        mol_c = P(-3.4, 0.6)
        ring = [mol_c + 1.1 * P(math.cos(a), math.sin(a)) for a in np.linspace(0, TAU, 8)[:-1]]
        bonds = VGroup(*[Line(a, b, color=INK, stroke_width=2) for a, b in zip(ring, ring[1:] + ring[:1])])
        nuclei = VGroup(*[Circle(0.17, fill_color=SEPIA, fill_opacity=0.9, stroke_color=INK, stroke_width=1.5)
                          .move_to(p) for p in ring])
        m_l = note("seven nuclei as qubits (stylised molecule)", 14).next_to(bonds, DOWN, buff=0.3)
        team = card(note("December 2001 · IBM Almaden Research Center and Stanford", 14, SEPIA),
                    serif("Lieven Vandersypen, Isaac Chuang et al.", 20, INK)).move_to(P(2.6, 1.7))
        line("In December 2001, a team at the IBM Almaden Research Center and Stanford, led by Lieven Vandersypen and "
             "Isaac Chuang, tried it on a quantum computer made of molecules.", FadeIn(team, shift=UP * 0.1),
             run_time=0.8)
        later([Create(bonds), FadeIn(nuclei)], before=2.5, run_time=1.0)
        self.vo_wait()
        fif = MathTex(r"15 = 3 \times 5", color=RED_INK, font_size=56).move_to(P(2.6, 0.5))
        line("Each molecule had seven atomic nuclei acting as qubits. And it found that fifteen is three times five.",
             FadeIn(m_l), Indicate(nuclei, color=RED_INK), run_time=1.0)
        later([Write(fif)], before=2.2)
        self.vo_wait()
        simp = note("simplified · “cannot easily be scaled up”", 16, INK).next_to(fif, DOWN, buff=0.25)
        line("It was a milestone. But it used simplifications, and as the researchers said, the method could not easily "
             "be scaled up.", FadeIn(simp), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(team, bonds, nuclei, m_l, fif, simp)), run_time=0.4)
        noisy = VGroup(*[Arrow(P(0, 0), P(0, 0.5), buff=0, color=SEPIA, stroke_width=4,
                               max_tip_length_to_length_ratio=0.3).rotate(np.random.default_rng(i).uniform(-0.7, 0.7))
                         for i in range(12)]).arrange_in_grid(3, 4, buff=0.25).move_to(P(-3.2, 0.6))
        fr = note("heat · vibration · stray light", 15, RED_INK).next_to(noisy, DOWN, buff=0.25)
        line("Qubits are fragile. Heat, vibration and stray light knock the arrows off course, and errors creep in.",
             FadeIn(noisy), run_time=0.6)
        self.play(*[a.animate.rotate(np.random.default_rng(100 + i).uniform(-0.5, 0.5)) for i, a in enumerate(noisy)],
                  FadeIn(fr), run_time=1.2)
        self.vo_wait()
        grp = SurroundingRectangle(noisy, color=INK, buff=0.2)
        one_q = VGroup(Arrow(P(0, 0), P(0, 1.0), buff=0, color=RED_INK, stroke_width=7), note("one reliable qubit", 16,
                                                                                             RED_INK)) \
            .arrange(DOWN, buff=0.15).move_to(P(0.6, 0.6))
        arr = Arrow(grp.get_right(), one_q.get_left(), buff=0.2, color=INK, stroke_width=3)
        line("To keep a big calculation on track, many noisy qubits have to work together as one reliable qubit, "
             "correcting errors as they go.", Create(grp), run_time=0.7)
        later([GrowArrow(arr), FadeIn(one_q)], before=3.0)
        self.vo_wait()
        wil = card(note("December 2024 · Google", 14, SEPIA), serif("a bigger group made", 19, INK),
                   serif("fewer errors, not more", 19, INK)).move_to(P(4.4, 0.6))
        line("In December 2024, Google showed that making such a group bigger can make it more reliable, not less. That "
             "was a key step.", FadeIn(wil, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(noisy, fr, grp, one_q, arr, wil)), run_time=0.4)
        ax = Axes(x_range=[0, 22, 5], y_range=[0, 3, 1], x_length=8.0, y_length=2.6, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(1.3, 0.8))
        xl = note("millions of noisy qubits needed (estimates for a 2048-bit key)", 14, INK) \
            .next_to(ax, DOWN, buff=0.12).align_to(ax, RIGHT)
        rows = [("2019 estimate · about 8 hours", 20, SEPIA), ("2025 estimate · under a week", 1, RED_INK),
                ("today's best machines", 0.001, INK)]
        bars, labs = VGroup(), VGroup()
        for i, (lab, val, col) in enumerate(rows):
            y = 2.5 - i
            r = Rectangle(width=max(0.04, ax.c2p(val, 0)[0] - ax.c2p(0, 0)[0]), height=0.45, stroke_width=0,
                          fill_color=col, fill_opacity=0.85).move_to(ax.c2p(0, y), aligned_edge=LEFT)
            bars.add(r)
            labs.add(note(lab, 14, INK).next_to(ax.c2p(0, y), LEFT, buff=0.15))
        vals_t = VGroup(serif("20 million", 18, SEPIA).next_to(bars[0], RIGHT, buff=0.12),
                        serif("under 1 million", 18, RED_INK).next_to(bars[1], RIGHT, buff=0.12),
                        serif("about 100 to 1,000", 18, INK).next_to(bars[2], RIGHT, buff=0.12))
        line("In 2019, one estimate for breaking a 2048-bit RSA key was eight hours, with twenty million noisy qubits.",
             FadeIn(ax), FadeIn(xl), GrowFromEdge(bars[0], LEFT), FadeIn(labs[0]), FadeIn(vals_t[0]), run_time=1.2)
        self.vo_wait()
        line("In May 2025, Craig Gidney of Google estimated it could be done in under a week, with under a million noisy "
             "qubits.", GrowFromEdge(bars[1], LEFT), FadeIn(labs[1]), FadeIn(vals_t[1]), run_time=1.0)
        self.vo_wait()
        err = note("assumes each operation fails only about 1 time in 1,000", 15, INK).move_to(P(1.3, -1.0))
        line("That assumes each operation goes wrong only about one time in a thousand.", FadeIn(err), run_time=0.7)
        self.vo_wait()
        line("Today's best machines, in Google's words, have on the order of only a hundred to a thousand qubits.",
             FadeIn(bars[2]), FadeIn(labs[2]), FadeIn(vals_t[2]), run_time=0.8)
        self.vo_wait()
        stat = card(note("as of 2026", 14, SEPIA), serif("no quantum computer has broken a key", 20, INK),
                    serif("of the size used in real life", 20, INK)).move_to(P(1.3, -1.6))
        line("As of 2026, no quantum computer has broken a key of the size used in real life. But the estimates keep "
             "falling.", FadeOut(err), FadeIn(stat, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(hdr, ax, xl, bars, labs, vals_t, stat)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        c21 = Clock(21, 1.8, P(-3.3, 0.4), labels=True, label_size=17)
        start = Dot(c21.pos(11, 0.3), radius=0.12, color=RED_INK)
        line("Try it yourself, before we go on. Take the clock of twenty-one, and start with eleven.", FadeIn(tiy),
             Create(c21.face), FadeIn(VGroup(*c21[1:])), FadeIn(start), run_time=1.0)
        self.vo_wait()
        st = VGroup(note("1. keep multiplying by 11, keep the remainders", 17, INK),
                    note("2. stop when you're back at 1, and count the steps", 17, INK),
                    note("3. go halfway round", 17, INK),
                    note("4. take one off, add one", 17, INK),
                    note("5. which share a factor with 21?", 17, RED_INK)).arrange(DOWN, aligned_edge=LEFT, buff=0.18) \
            .move_to(P(2.6, 0.5))
        line("Keep multiplying by eleven, and keep the remainders, until you get back to one. Count the steps.",
             FadeIn(st[0]), run_time=0.6)
        later([FadeIn(st[1])], before=1.8)
        self.vo_wait()
        line("Go halfway round. Take one off and add one, and see which of those numbers share a factor with "
             "twenty-one.", FadeIn(st[2]), run_time=0.6)
        later([FadeIn(st[3]), FadeIn(st[4])], before=3.0)
        self.vo_wait()
        wipe(tiy, c21, start, st)

        # ================= next: two ways forward =================
        hdr = header("next: two ways forward")
        line("Now, here's the uncomfortable part. A message doesn't have to be broken today to be in danger today.",
             FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        vault = VGroup(Rectangle(width=3.2, height=2.2, stroke_color=INK, stroke_width=3, fill_color=PAPER_DARK,
                                 fill_opacity=0.8),
                       *[Rectangle(width=0.7, height=0.45, stroke_color=SEPIA, stroke_width=1.5, fill_color=PAPER,
                                   fill_opacity=1).move_to(P(-1.0 + 0.8 * (i % 3), 0.55 - 0.6 * (i // 3)))
                         for i in range(9)]).move_to(P(-3.2, 0.4))
        lk = VGroup(*[padlock(True, 0.18).move_to(e.get_center()) for e in vault[1:]])
        v_l = note("collected today, kept for later", 15).next_to(vault, DOWN, buff=0.15)
        eu = card(note("Europol", 14, SEPIA), serif("“harvest now, decrypt later”", 22, INK)).move_to(P(2.4, 1.5))
        line("Europol calls it harvest now, decrypt later. Encrypted data is collected today, to be decrypted once "
             "quantum computers can.", FadeIn(eu, shift=UP * 0.1), run_time=0.7)
        later([FadeIn(vault), FadeIn(lk), FadeIn(v_l)], before=3.5, run_time=1.0)
        self.vo_wait()
        tw = note("a secret meant to last 20 years is already at risk", 17, RED_INK).move_to(P(2.4, 0.3))
        line("A secret that must stay secret for twenty years is already at risk, if it travels under RSA.", FadeIn(tw),
             run_time=0.8)
        self.vo_wait()
        q = serif("what do we lock things with instead?", 26, INK).move_to(P(2.4, -0.6))
        line("So if a quantum computer can hear the rhythm of the clock, what do we lock things with instead?",
             FadeIn(q), run_time=0.8)
        self.vo_wait()
        two = VGroup(card(serif("new mathematics", 22, INK)), card(serif("physics itself", 22, RED_INK))) \
            .arrange(RIGHT, buff=0.5).move_to(P(2.4, -1.7))
        line("There are two answers. One uses new mathematics. The other uses physics itself.", run_time=0.4)
        later([FadeIn(two[0], shift=UP * 0.1)], before=3.0, run_time=0.6)
        later([FadeIn(two[1], shift=UP * 0.1)], before=1.4, run_time=0.6)
        self.vo_wait()
        p5 = note("Part 5", 18, RED_INK).next_to(two, DOWN, buff=0.15)
        line("That's the last part.", FadeIn(p5), run_time=0.6)
        self.vo_wait()
        wipe(hdr, vault, lk, v_l, eu, tw, q, two, p5)

        end = VGroup(serif("Science Stories", 40, INK), ornament(2.6),
                     note("The Lock With a Public Key · Part 4 of 5 · next, Part 5: two ways forward", 17),
                     note("facts checked against Shor's own account (2022), Physics Today, IBM Research, Nature (2001), "
                          "Gidney (2025), Google, Quanta Magazine, Europol and Rieffel and Polak", 14),
                     note("silhouettes and the molecule stylised · the 15- and 3233-clocks, the transform's peaks and "
                          "every number computed and checked · clapping and ripples are analogies · Manim · synthetic "
                          "narration", 13)).arrange(DOWN, buff=0.22).move_to(P(0, 0.3))
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.0)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class ShorThumb(Scene):
    """Still: manim -qh -s episodes/I096_shor_rhythm.py ShorThumb
    Left: one engraved picture of the mechanism: a row of clock positions repeating in fours, a prism, and the four
    peaks it turns into, with 3233 = 61 x 53 beneath. Right: a short title and three plain italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        xs = [-6.2 + 0.36 * i for i in range(16)]
        row = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.3, height=0.42, stroke_width=0,
                                        fill_color=COLS[v], fill_opacity=0.75).move_to(P(x, 2.0))
                       for v, x in zip(R15, xs)])
        prism = Polygon(P(-4.4, 1.3), P(-3.4, 1.3), P(-3.9, 0.4), stroke_color=INK, stroke_width=4,
                        fill_color=BLUE_INK, fill_opacity=0.25)
        beam = VGroup(Line(P(-3.9, 1.7), P(-3.9, 1.3), color=INK, stroke_width=4),
                      *[Line(P(-3.9, 0.4), P(x, -0.2), color=RED_INK if i % 4 == 0 else FADED,
                             stroke_width=2.5 if i % 4 == 0 else 1, stroke_opacity=1 if i % 4 == 0 else 0.35)
                        for i, x in enumerate(xs)])
        peaks = VGroup(*[Rectangle(width=0.26, height=2.0 if i % 4 == 0 else 0.03, stroke_width=0,
                                   fill_color=RED_INK, fill_opacity=0.9 if i % 4 == 0 else 0.3)
                         .move_to(P(x, -2.25), aligned_edge=DOWN) for i, x in enumerate(xs)])
        base = Line(P(xs[0] - 0.2, -2.25), P(xs[-1] + 0.2, -2.25), color=INK, stroke_width=3)
        eq = MathTex(r"3233 = 61 \times 53", color=RED_INK, font_size=56).move_to(P(-3.5, -2.95))
        self.add(row, beam, prism, peaks, base, eq)
        t = VGroup(serif("Shor’s", 84, INK, bold=True), serif("Rhythm", 84, RED_INK, bold=True)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        subs = VGroup(serif("how a quantum computer", 30, INK, italic=True),
                      serif("would break RSA", 30, INK, italic=True),
                      serif("Bell Labs, 1994", 28, SEPIA, italic=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        block = VGroup(t, subs).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        block.scale_to_fit_width(min(block.width, 5.6))
        block.move_to(P(3.6, 0)).align_to(P(0.9, 0), LEFT)
        self.add(block)


class ShorShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 --disable_caching
    episodes/I096_shor_rhythm.py ShorShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text).replace("'", "’")
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(shown, 25)]).arrange(DOWN, buff=0.07)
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        top = VGroup(serif("Peter Shor", 26, INK, bold=True), note("Bell Labs · April 1994", 14, SEPIA)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 3.0))
        sh = VGroup(cameo("plain", 0.6)).move_to(P(0, 1.4))
        sh[0][2][1][0].set_opacity(0)
        sil = note("silhouette stylised", 11).next_to(sh[0], DOWN, buff=0.05)
        line("In April 1994, Peter Shor worked out how a computer that did not yet exist could break the lock that "
             "guards so many secrets.", FadeIn(top), FadeIn(sh[0]), FadeIn(sil), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(sh[0], sil)), run_time=0.3)
        c15 = Clock(15, 1.0, P(0, 1.35), labels=True, label_size=14)
        dot = Dot(c15.pos(7, 0.25), radius=0.09, color=BLUE_INK)
        line("The trick is a rhythm. On a clock of fifteen, powers of seven come back every four steps.",
             Create(c15.face), FadeIn(VGroup(*c15[1:])), FadeIn(dot), run_time=0.8)
        per = max(0.4, (rest() - 0.4) / 4)
        arcs = VGroup()
        for a, b in ((7, 4), (4, 13), (13, 1), (1, 7)):
            arc = ArcBetweenPoints(c15.pos(a, 0.25), c15.pos(b, 0.25), angle=-0.9, color=BLUE_INK, stroke_width=2.5,
                                   stroke_opacity=0.7)
            arcs.add(arc)
            self.play(Create(arc), dot.animate.move_to(c15.pos(b, 0.25)), run_time=per)
        self.vo_wait()
        pm = VGroup(MathTex(r"4-1=3", font_size=30, color=INK), MathTex(r"4+1=5", font_size=30, color=INK),
                    MathTex(r"3\times5=15", font_size=34, color=RED_INK)).arrange(DOWN, buff=0.1).move_to(P(0, -0.6))
        line("Halfway round lands on four. And four, one less and one more, gives three and five, the secret primes.",
             Indicate(dot, color=RED_INK, scale_factor=1.6), run_time=0.8)
        self.wait(max(0.2, rest() - 3.0))
        self.play(FadeIn(pm), run_time=0.8)
        self.vo_wait()
        qm = serif("?", 54, RED_INK, bold=True).move_to(P(0, 1.35))
        line("But on a real key's clock, the cycle is far too long to count. So how could a machine hear the rhythm "
             "without counting?", FadeOut(pm), FadeIn(qm, scale=0.7), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("The Lock With a Public Key", 17, INK), note("Part 4", 13, RED_INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, 0.6)).set_z_index(6)
        line("The full story is on the channel.", FadeOut(VGroup(c15, dot, qm, arcs)), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)
