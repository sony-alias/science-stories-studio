"""I094 Easy One Way, Hard the Other, Science Stories series S01 (The Lock With a Public Key), Part 2 of 5.

Script and sources: episodes/I094_script.md · series bible: episodes/S01_public_key_series.md

Render:  manim -qh --frame_rate 30 episodes/I094_easy_hard.py EasyHard
Then:    scripts/finish_video.sh media/videos/I094_easy_hard/1080p30/EasyHard.mp4 out/I094_easy_hard.mp4
Thumb:   manim -qh -s episodes/I094_easy_hard.py Thumbnail
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

# ---------- every number on screen, checked ----------
JEV, JA, JB = 8616460799, 89681, 96079
assert JA * JB == JEV


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


P3233 = [p for p in primes_upto(53)]
assert len(P3233) == 16 and P3233[-1] == 53 and 3233 == 53 * 61
assert all(3233 % p for p in P3233[:-1])
N_JEV = len(primes_upto(JA))
assert N_JEV == 8687
assert 5.9 < N_JEV / 60 / 24 < 6.1                      # "about six days" at one a minute
M67 = 2 ** 67 - 1
C1, C2 = 193707721, 761838257287
assert C1 * C2 == M67 and len(str(M67)) == 21 and M67 == 147573952589676412927
N_COLE = 10749692                                        # primes up to 193,707,721 (computed with sympy.primepi)
assert 300 * 300 == 90000
# 617-digit n: primes up to sqrt(n) ~ 10^308.5 / ln(10^308.5)
LOG_PRIMES_617 = 308.5 - math.log10(308.5 * math.log(10))
LOG_TIMES_UNIVERSE = LOG_PRIMES_617 - 24 - math.log10(4.35e17)  # at 10^24 tests per second
assert 305 < LOG_PRIMES_617 < 306 and 263.5 < LOG_TIMES_UNIVERSE < 264.5
FA, FB = (JA + JB) // 2, (JB - JA) // 2
assert FA * FA - FB * FB == JEV and (FA, FB) == (92880, 3199)  # Fermat's two squares for Jevons's number
assert 101 * 113 == 11413
PARTIALS = [JA * int(d) for d in reversed(str(JB))]     # 89681 x 9, 7, 0, 6, 9 (right to left)
assert sum(p * 10 ** i for i, p in enumerate(PARTIALS)) == JEV


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def fmt(n):
    return f"{n:,}"


def digits(text, size=30, color=INK, step=None):
    """A number set digit by digit on a fixed grid, right-aligned, for long multiplication."""
    step = step or size * 0.0125
    g = VGroup()
    for i, ch in enumerate(reversed(text)):
        if ch == " ":
            continue
        g.add(serif(ch, size, color).move_to(P(-i * step, 0)))
    return g


def barrel(scale=1.0):
    body = RoundedRectangle(corner_radius=0.25, width=1.0, height=1.3, stroke_color=INK, stroke_width=3,
                            fill_color=SEPIA, fill_opacity=0.45)
    hoops = VGroup(*[Line(P(-0.5, y), P(0.5, y), color=INK, stroke_width=3) for y in (-0.4, 0.4)])
    return VGroup(body, hoops).scale(scale)


def key_sheet(scale=1.0):
    sheet = Rectangle(width=1.1, height=1.4, stroke_color=INK, stroke_width=2, fill_color=PAPER, fill_opacity=1)
    rows = VGroup(*[Line(P(-0.42, 0.5 - 0.17 * i), P(0.42, 0.5 - 0.17 * i), color=FADED, stroke_width=1.5)
                    for i in range(7)])
    return VGroup(sheet, rows).scale(scale)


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


def person(name, sub, kind="plain", scale=0.7):
    c = cameo(kind, scale)
    if kind == "plain":
        c[2][1][0].set_opacity(0)
    lab = VGroup(serif(name, 20, INK), note(sub, 13)).arrange(DOWN, buff=0.03).next_to(c, DOWN, buff=0.12)
    return VGroup(c, lab)


def card(*lines, pad=0.22):
    return ink_card(VGroup(*lines).arrange(DOWN, buff=0.07), pad=pad)


class EasyHard(NarratedScene):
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def wipe(*mobs, run_time=0.6):
            self.play(clear(), *[FadeOut(m) for m in mobs], run_time=run_time)

        # ================= title =================
        series = spaced("Science Stories", 20).move_to(P(0, 2.2))
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        part = note("The Lock With a Public Key · Part 2 of 5", 22, SEPIA).next_to(orn1, DOWN, buff=0.25)
        title = serif("Easy One Way, Hard the Other", 54).next_to(part, DOWN, buff=0.25)
        orn2 = ornament(2.2).next_to(title, DOWN, buff=0.35)
        credit = note("series after S. Singh, The Code Book (1999) and the sources in the episode notes", 15) \
            .move_to(P(0, -2.5))
        self.vo("Science Stories. The lock with a public key. Part two: easy one way, hard the other.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), FadeIn(part), run_time=1.0)
        self.play(Write(title), run_time=1.3)
        self.play(GrowFromCenter(orn2), FadeIn(credit), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(series, orn1, part, title, orn2, credit)), run_time=0.7)

        # ================= so far =================
        sofar = spaced("so far", 18, SEPIA).move_to(P(0, 3.05))
        br = barrel(1.1).move_to(P(-3.0, 0.9))
        br_l = note("1586: Mary's letters, carried by a double agent", 15).next_to(br, DOWN, buff=0.2)
        ks = key_sheet(1.0).move_to(P(3.0, 0.9))
        ks_l = note("1941: Enigma key sheets, carried by courier", 15).next_to(ks, DOWN, buff=0.2)
        line("So far: for two thousand years, every secret message needed a shared key. And the key had to be carried, "
             "by a courier who could be bribed, followed or captured.", FadeIn(sofar), FadeIn(br), FadeIn(br_l),
             run_time=0.9)
        self.play(FadeIn(ks), FadeIn(ks_l), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(br, br_l, ks, ks_l)), run_time=0.5)
        lk = padlock(False, 1.3).move_to(P(-2.6, 0.7))
        lk2 = padlock(True, 1.3).move_to(P(-2.6, 0.7))
        anyone = note("anyone can snap it shut", 17, INK).next_to(lk2, DOWN, buff=0.3)
        only = note("only one person can open it", 17, RED_INK).move_to(P(2.6, 0.2))
        line("To get rid of the courier, we need something strange: a lock that anyone can snap shut, but only one "
             "person can open.", FadeIn(lk), run_time=0.8)
        self.play(Transform(lk, lk2), FadeIn(anyone), run_time=0.8)
        self.play(FadeIn(only), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(lk, anyone, only)), run_time=0.4)
        easy = Arrow(P(-3, 0.7), P(3, 0.7), buff=0, color=INK, stroke_width=6)
        hard = Arrow(P(3, -0.6), P(-3, -0.6), buff=0, color=RED_INK, stroke_width=6)
        e_l = note("easy to do", 20, INK).next_to(easy, UP, buff=0.12)
        h_l = note("very hard to undo", 20, RED_INK).next_to(hard, DOWN, buff=0.12)
        line("That needs a step that is easy to do, [pause] and very hard to undo.", GrowArrow(easy), FadeIn(e_l),
             run_time=0.8)
        self.wait(0.6)
        self.play(GrowArrow(hard), FadeIn(h_l), run_time=0.8)
        self.vo_wait()
        wipe(sofar, easy, hard, e_l, h_l)

        # ================= Jevons =================
        jev = person("William Stanley Jevons", "economist and logician, 1835–1882", "beard", 0.8).move_to(P(-4.3, 0.6))
        sil = note("silhouette stylised, not a likeness", 12).next_to(jev, DOWN, buff=0.08)
        cover = RoundedRectangle(corner_radius=0.05, width=2.0, height=2.7, stroke_color=INK, stroke_width=2.5,
                                 fill_color=SEPIA, fill_opacity=0.55)
        spine = Rectangle(width=0.14, height=2.7, stroke_width=0, fill_color=INK, fill_opacity=0.6) \
            .align_to(cover, LEFT)
        ctext = VGroup(serif("THE", 15, PAPER), serif("PRINCIPLES", 15, PAPER), serif("OF SCIENCE", 15, PAPER),
                       ornament(1.0, PAPER), serif("W. S. Jevons", 13, PAPER, italic=True),
                       serif("1874", 14, PAPER)).arrange(DOWN, buff=0.12).move_to(cover).shift(RIGHT * 0.06)
        book = VGroup(cover, spine, ctext).move_to(P(-1.3, 0.6))
        line("In 1874, an English economist and logician, William Stanley Jevons, published a book called The "
             "Principles of Science.", FadeIn(jev), FadeIn(sil), FadeIn(book, shift=UP * 0.2), run_time=1.0)
        self.vo_wait()
        big = serif(fmt(JEV), 60, INK).move_to(P(2.6, 1.4))
        q = MathTex(r"= \;?\; \times \;?", color=RED_INK, font_size=60).next_to(big, DOWN, buff=0.3)
        line("In it he asked his readers a question. Which two numbers, multiplied together, make eight billion, six "
             "hundred and sixteen million, four hundred and sixty thousand, seven hundred and ninety-nine?",
             Write(big), run_time=1.2)
        self.play(FadeIn(q), run_time=0.6)
        self.vo_wait()
        quote = card(serif("“I think it unlikely that anyone", 21, INK),
                     serif("but myself will ever know.”", 21, INK),
                     note("Jevons, The Principles of Science (1874), as quoted by MathWorld", 12)) \
            .move_to(P(2.6, -1.3))
        line("And he added that he thought it unlikely anyone but himself would ever know.", FadeIn(quote, shift=UP * 0.1),
             run_time=0.8)
        self.vo_wait()
        line("He was making a point about direction. Some things are easy to do and hard to undo.", run_time=0.5)
        self.vo_wait()
        wipe(jev, sil, book, big, q, quote)

        # ================= the easy direction: long multiplication =================
        step = 0.42
        right = 3.4
        top = digits(str(JA), 34, INK, step).shift(P(right, 2.55))
        bot = digits(str(JB), 34, INK, step).shift(P(right, 2.0))
        times = MathTex(r"\times", color=INK, font_size=40).next_to(bot, LEFT, buff=0.35)
        bar1 = Line(P(right - 10 * step, 1.68), P(right + 0.2, 1.68), color=INK, stroke_width=2)
        rows = VGroup()
        for i, pp in enumerate(PARTIALS):
            rows.add(digits(str(pp), 28, SEPIA if pp else FADED, step).shift(P(right - i * step, 1.33 - 0.42 * i)))
        bar2 = Line(P(right - 10 * step, -0.6), P(right + 0.2, -0.6), color=INK, stroke_width=2)
        total = digits(str(JEV), 34, RED_INK, step).shift(P(right, -1.0))
        count = VGroup(note("5 digits × 5 digits", 17, INK), note("= 25 small multiplications,", 17, INK),
                       note("then some adding", 17, INK)).arrange(DOWN, buff=0.06).move_to(P(-3.9, 0.6))
        line("Here is the easy direction. [pause] Jevons's two numbers were 89,681 and 96,079.", FadeIn(top),
             FadeIn(bot), FadeIn(times), Create(bar1), run_time=1.0)
        self.vo_wait()
        line("Multiply them with pencil and paper. Five digits times five digits is twenty-five little multiplications, "
             "and some adding. A patient student finishes in a few minutes.", FadeIn(count), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.05) for r in rows], lag_ratio=0.5), run_time=3.0)
        self.play(Create(bar2), FadeIn(total, shift=DOWN * 0.05), run_time=1.0)
        self.vo_wait()
        total2 = serif(fmt(JEV), 56, RED_INK).move_to(P(0, 1.6))
        self.play(FadeOut(VGroup(top, bot, times, bar1, rows, bar2, count)), ReplacementTransform(total, total2),
                  run_time=0.8)
        total = total2
        hq = MathTex(r"= \;?\; \times \;?", color=RED_INK, font_size=56).next_to(total, DOWN, buff=0.3)
        line("Now the hard direction. You are handed only the answer: 8,616,460,799.", FadeIn(hq), run_time=0.8)
        self.vo_wait()
        line("Where do you start?", Indicate(hq, color=RED_INK), run_time=1.0)
        self.vo_wait()
        self.play(clear(), run_time=0.3)

        # ================= no road back: seams, paint, last digit =================
        no_seam = note("nothing in it points to 89,681", 18, INK).next_to(hq, DOWN, buff=0.3)
        line("Multiplying mixes two numbers into one, and the result keeps no seams. Nothing in 8,616,460,799 points "
             "to 89,681.", FadeIn(no_seam), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(total, hq, no_seam)), run_time=0.5)
        blue = Circle(0.9, fill_color=BLUE_INK, fill_opacity=0.75, stroke_width=0).move_to(P(-2.2, 0.7))
        yel = Circle(0.9, fill_color="#d0a030", fill_opacity=0.75, stroke_width=0).move_to(P(2.2, 0.7))
        green = Circle(1.15, fill_color="#5f8a4a", fill_opacity=0.85, stroke_width=0).move_to(P(0, 0.7))
        mix_l = note("mixing: a second", 18, INK).move_to(P(0, -0.9))
        unmix_l = note("un-mixing: ?", 18, RED_INK).next_to(mix_l, DOWN, buff=0.15)
        line("It's like stirring two paints together. Mixing takes a second. Getting the two colours back out is another "
             "matter.", FadeIn(blue), FadeIn(yel), run_time=0.6)
        self.play(blue.animate.move_to(P(0, 0.7)), yel.animate.move_to(P(0, 0.7)), run_time=1.0)
        self.play(FadeOut(blue), FadeOut(yel), FadeIn(green), FadeIn(mix_l), run_time=0.6)
        self.play(FadeIn(unmix_l), run_time=0.5)
        self.vo_wait()
        self.play(FadeOut(VGroup(green, mix_l, unmix_l)), run_time=0.4)
        endnine = serif("…799", 46, INK).move_to(P(-3.5, 0.8))
        pairs = VGroup(*[serif(t, 26, INK) for t in ("…1 × …9", "…3 × …3", "…7 × …7", "…9 × …1")]) \
            .arrange(DOWN, buff=0.18).move_to(P(1.2, 0.8))
        arr = Arrow(endnine.get_right(), pairs.get_left(), buff=0.3, color=SEPIA, stroke_width=3)
        still = note("rules a little out — leaves a huge number of possibilities", 17, RED_INK).move_to(P(0, -1.3))
        line("The last digit gives a small clue. A number ending in nine must come from two factors ending in one and "
             "nine, three and three, or seven and seven. That rules some things out, but it leaves a huge number of "
             "possibilities.", FadeIn(endnine), run_time=0.6)
        self.play(GrowArrow(arr), LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.3), run_time=1.6)
        self.play(FadeIn(still), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(endnine, pairs, arr, still)), run_time=0.5)

        # ================= trial division of 3233 =================
        target = serif("3233", 56, INK).move_to(P(0, 2.55))
        tiles = VGroup()
        for p in P3233:
            t = VGroup(RoundedRectangle(corner_radius=0.06, width=1.15, height=0.95, stroke_color=INK, stroke_width=1.5,
                                        fill_color=PAPER_DARK, fill_opacity=1),
                       serif(str(p), 26, INK))
            tiles.add(t)
        tiles.arrange_in_grid(2, 8, buff=0.18).move_to(P(0, 0.4))
        for t in tiles:
            t[1].move_to(t[0].get_center() + UP * 0.12)
        rems = VGroup(*[note(f"rem {3233 % p}", 13, FADED).move_to(t[0].get_center() + DOWN * 0.27)
                        for t, p in zip(tiles, P3233)])
        line("So the only sure method is the slow one. [pause] Try dividing by every prime, one at a time, and see "
             "which one goes in exactly.", FadeIn(target), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.05), run_time=1.2)
        self.vo_wait()
        line("Let's do it with a small number first, one we'll meet again: 3233.", Indicate(target, color=SEPIA),
             run_time=1.0)
        self.vo_wait()
        line("Two doesn't go in. Nor does three, or five, or seven. So we keep going, one prime after another.",
             run_time=0.3)
        for i in range(15):
            self.play(FadeIn(rems[i]), tiles[i][0].animate.set_fill(PAPER).set_stroke(opacity=0.4),
                      tiles[i][1].animate.set_opacity(0.4), run_time=0.45 if i < 4 else 0.3)
        self.vo_wait()
        win = VGroup(tiles[15][0].copy().set_fill(RED_INK, 0.25).set_stroke(RED_INK, 3), tiles[15][1].copy())
        eq = MathTex(r"3233 = 53 \times 61", color=RED_INK, font_size=52).move_to(P(0, -1.7))
        line("On the sixteenth prime, fifty-three, it divides exactly. 3233 is 53 times 61.", Transform(tiles[15], win),
             FadeIn(rems[15].set_color(RED_INK)), run_time=0.8)
        self.play(Write(eq), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(target, tiles, rems, eq)), run_time=0.5)

        # ================= Jevons's number by trial division =================
        jn = serif(fmt(JEV), 44, INK).move_to(P(0, 2.5))
        cnt = ValueTracker(0)
        counter = always_redraw(lambda: VGroup(serif(f"{int(cnt.get_value()):,}", 64, RED_INK),
                                               note("primes tried", 18, INK)).arrange(DOWN, buff=0.1)
                                .move_to(P(-2.6, 0.5)))
        clock = VGroup(Circle(1.0, color=INK, stroke_width=3),
                       *[Line(P(0, 0.85), P(0, 1.0), color=INK, stroke_width=2).rotate(i * TAU / 12, about_point=ORIGIN)
                         for i in range(12)]).move_to(P(3.0, 0.5))
        hand = Line(clock.get_center(), clock.get_center() + UP * 0.8, color=RED_INK, stroke_width=4)
        days = ValueTracker(0)
        days_l = always_redraw(lambda: note(f"day {min(6, int(days.get_value()) + 1)}", 18, INK)
                               .next_to(clock, DOWN, buff=0.2))
        line("Now Jevons's number. To reach his smaller factor, you would have to try 8,687 primes.", FadeIn(jn),
             FadeIn(counter), run_time=0.6)
        self.play(cnt.animate.set_value(N_JEV), run_time=3.0, rate_func=rush_into)
        self.vo_wait()
        pace = note("at one trial division a minute: about 6 days, non-stop", 17, INK).move_to(P(0, -1.6))
        line("If each trial division took you a minute, that's about six days of work, without stopping to sleep.",
             FadeIn(clock), FadeIn(hand), FadeIn(days_l), FadeIn(pace), run_time=0.6)
        self.play(Rotate(hand, -6 * TAU, about_point=clock.get_center()), days.animate.set_value(5.99), run_time=3.5,
                  rate_func=linear)
        self.vo_wait()
        counter.clear_updaters()
        days_l.clear_updaters()
        self.play(FadeOut(VGroup(counter, clock, hand, days_l, pace)), run_time=0.4)
        leh = card(note("1903", 16, SEPIA), serif("Derrick Norman Lehmer", 22, INK),
                   serif(f"{fmt(JEV)} = {fmt(JA)} × {fmt(JB)}", 22, RED_INK)).move_to(P(0, 0.9))
        gol = card(note("1996", 16, SEPIA), serif("Solomon Golomb", 22, INK),
                   note("shows it could have been done by hand, with a few tricks", 15)).move_to(P(0, -1.2))
        line("Jevons wasn't wrong that it was hard. He was only wrong about \"ever\". In 1903, the mathematician Derrick "
             "Norman Lehmer published the factors.", FadeIn(leh, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        line("And in 1996, Solomon Golomb showed that a clever person could have done it by hand, with a few tricks.",
             FadeIn(gol, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(jn, leh, gol)

        # ================= Mersenne, Lucas, Cole =================
        m67 = MathTex(r"2^{67} - 1", color=INK, font_size=60).move_to(P(-3.2, 2.0))
        m67v = serif(fmt(M67), 30, INK).next_to(m67, RIGHT, buff=0.5)
        mer = card(note("1644", 16, SEPIA), serif("Marin Mersenne lists it as prime", 21, INK)).move_to(P(-3.0, 0.2))
        line("Here's a harder one. In 1644, the French mathematician Marin Mersenne listed two to the power sixty-seven, "
             "minus one, as a prime number.", Write(m67), FadeIn(m67v), run_time=1.0)
        self.play(FadeIn(mer, shift=UP * 0.1), run_time=0.6)
        self.vo_wait()
        d21 = note("21 digits", 17, RED_INK).next_to(m67v, DOWN, buff=0.15)
        line("It's twenty-one digits long. For more than two centuries, nobody could check.", FadeIn(d21), run_time=0.6)
        self.vo_wait()
        luc = card(note("1876", 16, SEPIA), serif("Édouard Lucas: not prime", 21, RED_INK),
                   note("but which two numbers? unknown", 15)).move_to(P(2.8, 0.2))
        line("In 1876, Édouard Lucas proved it was not prime. It had to split into two smaller numbers. [pause] But his "
             "method couldn't say what they were.", FadeIn(luc, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(m67, m67v, mer, d21, luc)

        cole = person("Frank Nelson Cole", "mathematician", "plain", 0.75).move_to(P(-4.8, 0.7))
        talk = note("American Mathematical Society, New York, 1903 · “On the factoring of large numbers”", 15, INK) \
            .move_to(P(0, 3.05))
        board = Rectangle(width=8.6, height=4.2, stroke_color=INK, stroke_width=4, fill_color="#2f3a33",
                          fill_opacity=1).move_to(P(1.6, 0.35))
        chalk = "#ece6d6"
        bc = board.get_center()
        lhs = VGroup(MathTex(r"2^{67} - 1 =", color=chalk, font_size=42),
                     serif(fmt(M67), 28, chalk)).arrange(RIGHT, buff=0.25).move_to(bc + P(0, 1.45))
        rhs = VGroup(serif(fmt(C1) + "  ×  " + fmt(C2), 28, chalk).move_to(bc + P(0, 0.6)),
                     MathTex(r"\times", color=chalk, font_size=1).set_opacity(0),
                     VGroup(MathTex(r"=", color=chalk, font_size=42), serif(fmt(M67), 28, chalk))
                     .arrange(RIGHT, buff=0.25).move_to(bc + P(0, -0.15)))
        rhs[2].align_to(lhs, RIGHT)
        rbar = Line(bc + P(-3.6, 1.05), bc + P(3.6, 1.05), color=chalk, stroke_width=1.5, stroke_opacity=0.5)
        line("Then, in 1903, Frank Nelson Cole gave a talk to the American Mathematical Society in New York. Its title "
             "was \"On the factoring of large numbers\".", FadeIn(cole), FadeIn(talk), FadeIn(board), run_time=1.0)
        self.vo_wait()
        bell = note("as told by E. T. Bell, decades later", 14, SEPIA).next_to(board, DOWN, buff=0.12)
        line("The story, as the mathematician E. T. Bell told it decades later, goes like this. Cole spoke not a word. "
             "He worked out two to the sixty-seventh, and subtracted one.", FadeIn(bell), run_time=0.6)
        self.play(Write(lhs), run_time=2.5)
        self.vo_wait()
        line("Then he multiplied two numbers together, by hand: 193,707,721 times 761,838,257,287.",
             FadeIn(rhs[0]), FadeIn(rhs[1]), Create(rbar), run_time=1.0)
        self.vo_wait()
        line("The two results matched. He sat down, to applause.", Write(rhs[2]), run_time=1.2)
        match = VGroup(SurroundingRectangle(lhs[1], color="#e8c87a", buff=0.08),
                       SurroundingRectangle(rhs[2][1], color="#e8c87a", buff=0.08))
        self.play(Create(match), run_time=0.6)
        self.vo_wait()
        sund = card(serif("“Three years of Sundays.”", 26, INK), note("Cole's reply, according to Bell", 13)) \
            .move_to(bc + P(0, -1.15))
        line("Bell said he later asked Cole how long it had taken to find those factors. Cole's answer: \"Three years of "
             "Sundays.\"", FadeIn(sund, scale=0.9), run_time=0.8)
        self.vo_wait()
        caveat = note("historians treat Bell's stories with caution · the factors are exact: check them", 15, RED_INK) \
            .move_to(P(1.6, -2.15))
        line("Historians are wary of Bell's stories, and this one may have grown in the telling. But the factors are "
             "real, and you can check them yourself.", FadeOut(bell), FadeIn(caveat), run_time=0.8)
        self.vo_wait()
        wipe(cole, talk, board, lhs, rhs, rbar, match, sund, caveat)

        chk = VGroup(note("checking", 20, INK), Rectangle(width=0.5, height=0.35, stroke_width=0, fill_color=SEPIA,
                                                          fill_opacity=0.9), note("an afternoon", 17, INK)) \
            .arrange(RIGHT, buff=0.3).move_to(P(-3.3, 0.9), aligned_edge=LEFT)
        fnd = VGroup(note("finding", 20, INK), Rectangle(width=7.5, height=0.35, stroke_width=0, fill_color=RED_INK,
                                                         fill_opacity=0.85), note("years", 17, RED_INK)) \
            .arrange(RIGHT, buff=0.3).move_to(P(-3.3, 0.0), aligned_edge=LEFT)
        fnd[1].align_to(chk[1], LEFT)
        fnd[2].next_to(fnd[1], RIGHT, buff=0.3)
        bars_n = note("bar lengths not to scale", 12).move_to(P(0, -0.8))
        line("Checking takes an afternoon. [pause] Finding took years.", FadeIn(chk), run_time=0.6)
        self.wait(0.4)
        self.play(FadeIn(fnd[0]), GrowFromEdge(fnd[1], LEFT), FadeIn(fnd[2]), FadeIn(bars_n), run_time=1.2)
        self.vo_wait()
        line("That gap is the whole story of this series.", Indicate(fnd[1], color=RED_INK, scale_factor=1.03),
             run_time=1.0)
        self.vo_wait()
        wipe(chk, fnd, bars_n)

        # ================= how fast the gap grows =================
        hdr = spaced("how fast the gap grows", 18, SEPIA).move_to(P(0, 3.05))
        line("Here is why the gap matters, and why it gets worse as the numbers grow.", FadeIn(hdr), run_time=0.5)
        self.vo_wait()
        n1 = Rectangle(width=9.0, height=0.3, stroke_width=0, fill_color=FADED, fill_opacity=0.7).move_to(P(0, 2.2))
        n2 = n1.copy().move_to(P(0, 1.6))
        n_l = note("two 300-digit numbers", 16, INK).next_to(n1, UP, buff=0.1)
        prod = VGroup(serif("300 × 300 = 90,000", 30, INK), note("small digit multiplications", 16, INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 0.4))
        fast = note("a computer: faster than a blink", 18, SEPIA).next_to(prod, DOWN, buff=0.25)
        line("Multiplying: every extra digit adds a little more work. Two 300-digit numbers take about ninety thousand "
             "small multiplications. A computer does that faster than you can blink.", FadeIn(n1), FadeIn(n2),
             FadeIn(n_l), run_time=0.8)
        self.play(FadeIn(prod), run_time=0.8)
        self.play(FadeIn(fast), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(n1, n2, n_l, prod, fast)), run_time=0.4)

        head = VGroup(note("digits in the number", 17, INK), note("primes to try (trial division)", 17, INK)) \
            .arrange(RIGHT, buff=1.6).move_to(P(0, 2.45))
        data = [("4", "16", "3233"), ("10", "8,687", "Jevons"), ("21", "10,749,692", "Cole"),
                ("617", "about 10³⁰⁵", "an RSA key")]
        trows = VGroup()
        for i, (d, n, who) in enumerate(data):
            r = VGroup(serif(d, 28, INK), serif(n, 28, RED_INK if i == 3 else INK), note(who, 15)).move_to(P(0, 0))
            r[0].move_to(P(head[0].get_center()[0], 1.75 - 0.7 * i))
            r[1].move_to(P(head[1].get_center()[0], 1.75 - 0.7 * i))
            r[2].next_to(r[1], RIGHT, buff=0.45)
            trows.add(r)
        rule = note("each two extra digits: about ten times more work", 17, RED_INK).move_to(P(0, -1.1))
        line("Undoing it by trial division: every two extra digits make the search about ten times longer.",
             FadeIn(head), FadeIn(rule), run_time=0.8)
        self.vo_wait()
        line("Four digits, like 3233: sixteen tries. Ten digits, like Jevons's number: thousands. Twenty-one digits, "
             "like Cole's: more than ten million.", FadeIn(trows[0]), run_time=0.6)
        self.play(FadeIn(trows[1]), run_time=0.8)
        self.play(FadeIn(trows[2]), run_time=0.8)
        self.vo_wait()
        line("And a number with six hundred and seventeen digits? Even if a computer could test a trillion trillion "
             "candidates every second, it would need far longer than the age of the universe.", FadeIn(trows[3]),
             run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(head, trows, rule)), run_time=0.4)
        uni = Line(P(-5.5, 0.8), P(-5.0, 0.8), color=INK, stroke_width=10)
        uni_l = note("age of the universe", 16, INK).next_to(uni, UP, buff=0.15).align_to(uni, LEFT)
        td = Arrow(P(-5.5, -0.4), P(6.4, -0.4), buff=0, color=RED_INK, stroke_width=10,
                   max_tip_length_to_length_ratio=0.03)
        td_l = note("trial division of a 617-digit number, at 10²⁴ tests a second", 16, RED_INK) \
            .next_to(td, UP, buff=0.15).align_to(td, LEFT)
        times_u = serif("≈ 10²⁶⁴ × the age of the universe", 30, RED_INK).move_to(P(0, -1.5))
        line("Not twice as long. Not a million times as long. A number of times that is itself more than two hundred "
             "and sixty digits long.", FadeIn(uni), FadeIn(uni_l), run_time=0.6)
        self.play(GrowArrow(td), FadeIn(td_l), run_time=1.8)
        self.play(FadeIn(times_u), run_time=0.6)
        self.vo_wait()
        wipe(uni, uni_l, td, td_l, times_u)

        # ================= cleverer methods =================
        self.play(FadeOut(hdr), run_time=0.3)
        hdr = spaced("cleverer than trial division", 18, SEPIA).move_to(P(0, 3.05))
        line("Of course, mathematicians did not stop at trial division.", FadeIn(hdr), run_time=0.5)
        self.vo_wait()
        fer = card(note("Pierre de Fermat · 1600s", 16, SEPIA), serif("look for two squares", 22, INK),
                   MathTex(r"8\,616\,460\,799 = 92\,880^2 - 3\,199^2", color=RED_INK, font_size=34)) \
            .move_to(P(0, 1.0))
        fer_n = note("then the factors are 92,880 − 3,199 and 92,880 + 3,199", 15).next_to(fer, DOWN, buff=0.15)
        line("Pierre de Fermat, in the 1600s, had a method that hunts for two square numbers instead of one divisor.",
             FadeIn(fer, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(fer_n), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(fer, fer_n)), run_time=0.4)
        grid = VGroup(*[serif(str(k), 17, INK) for k in range(2, 101)]).arrange_in_grid(9, 11, buff=(0.42, 0.18)) \
            .move_to(P(-2.4, 0.5))
        pom = person("Carl Pomerance", "quadratic sieve, 1981", "plain", 0.6).move_to(P(4.2, 0.9))
        line("In 1981, Carl Pomerance had the idea of using something like the ancient sieve of Eratosthenes, which "
             "crosses out multiples to find primes. His quadratic sieve gathered many small clues at once.",
             FadeIn(grid), FadeIn(pom), run_time=0.8)
        for p in (2, 3, 5, 7):
            self.play(*[grid[k - 2].animate.set_opacity(0.18) for k in range(2 * p, 101, p)], run_time=0.5)
        self.vo_wait()
        pol = card(note("1988", 16, SEPIA), serif("John Pollard's letter:", 21, INK),
                   serif("the number field sieve", 21, RED_INK)).move_to(P(4.2, -1.5))
        line("In 1988, John Pollard circulated a letter with the idea behind an even faster method, the number field "
             "sieve.", FadeIn(pol, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(grid, pom, pol)), run_time=0.4)

        # growth curves (standard heuristic estimates, constants ignored)
        def lg_trial(d):
            return d / 2

        def lg_qs(d):
            ln = d * math.log(10)
            return math.sqrt(ln * math.log(ln)) / math.log(10)

        def lg_nfs(d):
            ln = d * math.log(10)
            return (64 / 9) ** (1 / 3) * ln ** (1 / 3) * math.log(ln) ** (2 / 3) / math.log(10)

        def lg_mul(d):
            return 2 * math.log10(d)

        ax = Axes(x_range=[10, 620, 100], y_range=[0, 160, 40], x_length=8.6, y_length=4.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(0.5, 0.15))
        xl = note("digits in the number →", 15, INK).next_to(ax, DOWN, buff=0.4).align_to(ax, RIGHT)
        yl = note("work (number of digits in the step count)", 14, INK).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        xt = VGroup(*[note(str(v), 13).next_to(ax.c2p(v, 0), DOWN, buff=0.08) for v in (100, 300, 617)])
        c_tr = ax.plot(lg_trial, x_range=[10, 320], color=RED_INK, stroke_width=4)
        c_qs = ax.plot(lg_qs, x_range=[10, 620], color=SEPIA, stroke_width=4)
        c_nf = ax.plot(lg_nfs, x_range=[10, 620], color=BLUE_INK, stroke_width=4)
        c_mu = ax.plot(lg_mul, x_range=[10, 620], color=INK, stroke_width=4)
        l_tr = note("trial division", 15, RED_INK).next_to(ax.c2p(320, 160), LEFT, buff=0.15)
        l_qs = note("quadratic sieve", 15, SEPIA).next_to(ax.c2p(620, lg_qs(620)), UP, buff=0.1).shift(LEFT * 0.9)
        l_nf = note("number field sieve", 15, BLUE_INK).next_to(ax.c2p(620, lg_nfs(620)), DOWN, buff=0.12) \
            .shift(LEFT * 0.9)
        l_mu = note("multiplying", 15, INK).next_to(ax.c2p(620, lg_mul(620)), UP, buff=0.1).shift(LEFT * 0.6)
        est = note("standard rough estimates, constants ignored", 12).next_to(ax, UP, buff=0.08).align_to(ax, RIGHT)
        line("These methods are enormously faster than trying primes one by one. [pause] But they share the same curse.",
             FadeIn(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(est), Create(c_tr), FadeIn(l_tr), run_time=1.2)
        self.play(Create(c_qs), FadeIn(l_qs), Create(c_nf), FadeIn(l_nf), run_time=1.5)
        self.vo_wait()
        line("Each added digit still costs more than the one before. They make the climb shallower. They don't remove "
             "the mountain.", Create(c_mu), FadeIn(l_mu), run_time=1.2)
        self.vo_wait()
        wipe(ax, xl, yl, xt, est, c_tr, c_qs, c_nf, c_mu, l_tr, l_qs, l_nf, l_mu)

        # ================= what we have =================
        self.play(FadeOut(hdr), run_time=0.3)
        hdr = spaced("what we have found", 18, SEPIA).move_to(P(0, 3.05))
        line("Here is what we have found.", FadeIn(hdr), run_time=0.5)
        self.vo_wait()
        st = VGroup(Arrow(P(-4, 0.9), P(4, 0.9), buff=0, color=INK, stroke_width=8),
                    serif("multiply two large primes: easy", 24, INK).move_to(P(0, 1.35)))
        bk = VGroup(DashedLine(P(4, -0.3), P(-4, -0.3), color=RED_INK, stroke_width=5, dash_length=0.15),
                    serif("split the product: extraordinarily hard", 24, RED_INK).move_to(P(0, -0.75)))
        afk = note("as far as anyone knows · no proof that a fast method can't exist", 16, RED_INK).move_to(P(0, -1.5))
        line("Multiplying two large primes is easy. [pause] Splitting their product back apart is extraordinarily "
             "hard.", GrowArrow(st[0]), FadeIn(st[1]), run_time=0.8)
        self.wait(0.6)
        self.play(Create(bk[0]), FadeIn(bk[1]), run_time=1.0)
        self.vo_wait()
        line("At least, as far as anyone knows. No one has proved that a fast method can't exist. People have just "
             "tried very hard, for a very long time.", FadeIn(afk), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(bk, afk)), st.animate.shift(UP * 0.8), run_time=0.6)
        sign = VGroup(RoundedRectangle(corner_radius=0.08, width=3.2, height=0.9, stroke_color=INK, stroke_width=3,
                                       fill_color="#e8dcc0", fill_opacity=1),
                      serif("ONE WAY →", 30, INK, bold=True)).move_to(P(0, -0.4))
        line("So we have a one-way street. Anyone can drive down it.", FadeIn(sign, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        owner = note("the person the message is for needs a way back", 18, RED_INK).move_to(P(0, -1.5))
        line("But a lock that nobody can open is useless. The person the message is for has to be able to get back.",
             FadeIn(owner), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(st, sign, owner)), run_time=0.5)
        self.play(FadeOut(hdr), run_time=0.3)
        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        a = card(note("you", 15, SEPIA), serif("101 × 113 = 11,413", 30, INK), note("time yourself", 15)) \
            .move_to(P(-3.2, 0.9))
        b = card(note("a friend", 15, SEPIA), serif("11,413 = ? × ?", 30, RED_INK), note("time them", 15)) \
            .move_to(P(3.2, 0.9))
        line("Try it yourself, before we go on. Take two three-digit primes, say 101 and 113, and multiply them. "
             "Time yourself.",
             FadeIn(tiy), FadeIn(a, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        more = note("then try four-digit primes, then five: watch the two times pull apart", 17, INK).move_to(P(0, -1.2))
        line("Then give the answer to a friend, and time how long it takes them to find your two primes. Try again with "
             "bigger ones, and watch the gap grow.", FadeIn(b, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(more), run_time=0.6)
        self.vo_wait()
        wipe(tiy, a, b, more)

        # ================= the way back (teaser for Part 3) =================
        hdr = spaced("next: the way back", 18, SEPIA).move_to(P(0, 3.05))
        self.play(FadeIn(hdr), run_time=0.4)

        clk = VGroup(Circle(1.3, color=INK, stroke_width=4),
                     *[Dot(P(1.15 * math.sin(i * TAU / 12), 1.15 * math.cos(i * TAU / 12)), radius=0.04, color=INK)
                       for i in range(12)],
                     Line(ORIGIN, P(0, 0.9), color=INK, stroke_width=5),
                     Line(ORIGIN, P(0.6, 0), color=INK, stroke_width=5)).move_to(P(0, 0.6))
        y77 = note("1977", 22, SEPIA).next_to(clk, DOWN, buff=0.35)
        line("In 1977, three researchers found the way back. And the secret road home goes through a clock.",
             FadeIn(clk, scale=0.8), FadeIn(y77), run_time=1.0)
        self.vo_wait()
        line("That's the next part.", Rotate(clk[-1], -TAU / 3, about_point=clk[0].get_center()), run_time=1.0)
        self.vo_wait()
        wipe(clk, y77)

        self.play(FadeOut(hdr), run_time=0.3)
        end = VGroup(serif("Science Stories", 40, INK), ornament(2.6),
                     note("The Lock With a Public Key · Part 2 of 5 · next, Part 3: the way back, through a clock", 17),
                     note("facts checked against MathWorld, MacTutor, the MAA, L. Corry (Rutherford Journal), and "
                          "C. Pomerance, A Tale of Two Sieves (1996)", 15),
                     note("silhouettes stylised · every number computed and checked · growth curves are standard rough "
                          "estimates · Manim · synthetic narration", 14)).arrange(DOWN, buff=0.22).move_to(P(0, 0.3))
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.0)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class Thumbnail(Scene):
    """Still for the thumbnail: manim -qh -s episodes/I094_easy_hard.py Thumbnail"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        e = VGroup(serif("89,681 × 96,079", 44, INK), Arrow(P(-2.6, 0), P(2.6, 0), buff=0, color=INK, stroke_width=8),
                   note("easy", 30, INK)).arrange(DOWN, buff=0.2).move_to(P(-3.0, 1.6))
        h = VGroup(note("hard", 30, RED_INK), Arrow(P(2.6, 0), P(-2.6, 0), buff=0, color=RED_INK, stroke_width=8),
                   serif("8,616,460,799", 44, RED_INK)).arrange(DOWN, buff=0.2).move_to(P(-3.0, -1.4))
        t = VGroup(serif("Easy One Way,", 64, INK, bold=True), serif("Hard the", 64, INK, bold=True),
                   serif("Other", 64, RED_INK, bold=True), note("The Lock With a Public Key · Part 2", 26, SEPIA)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        if t.width > 6.0:
            t.scale_to_fit_width(6.0)
        t.move_to(P(3.4, 0))
        self.add(e, h, t)
