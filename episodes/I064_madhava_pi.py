"""I064 Madhava's Pi, a Science Stories episode.

After George Gheverghese Joseph, The Crest of the Peacock: Non-European Roots of Mathematics (1991).
Script and sources: episodes/I064_script.md
Every number shown or said about the series is computed below (exact fractions, then mpmath) and checked with asserts.
The number line, the tail picture and the silhouette are illustrations; the formulas are the end corrections
attributed to Madhava, written in modern notation (pi/4 form, n = number of terms kept).

Render:  manim -qh --frame_rate 30 episodes/I064_madhava_pi.py MadhavaPi
Then:    scripts/finish_video.sh media/videos/I064_madhava_pi/1080p30/MadhavaPi.mp4 out/I064_madhava_pi.mp4
Thumb:   manim -qh -s episodes/I064_madhava_pi.py MadhavaPiThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I064_madhava_pi.py MadhavaPiShort
"""
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration (as in I043 v2 and I024 v2)

PRONOUNCE.update({
    "Madhava-Leibniz": "mˈɑːdəvə lˈaɪbnɪts",
    "Madhava's": "mˈɑːdəvəz",
    "Madhava": "mˈɑːdəvə",
    "Sangamagrama": "sˌʌŋɡəməɡɹˈɑːmə",
    "Nilakantha": "nˌiːləkˈʌntə",
    "Jyeshthadeva": "dʒˌeɪʃtədˈeɪvə",
    "Malayalam": "mˌæləjˈɑːləm",
    # owner's review (2026-12-08): "three point | one four..." paused after "point"; the number's own phonemes
    # (as the voice reads "3.14159", with "point" unstressed) run on without the gap
    "three point one four one five nine": "θɹˈiː pɔɪnt wˈʌn fˈɔːɹ wˈʌn fˈaɪv nˈaɪn",
})

# ---------------- the numbers, computed and checked ----------------
import mpmath as mpm  # noqa: E402

mpm.mp.dps = 40
MPI = mpm.pi


def S(n):
    """1 - 1/3 + 1/5 - ... with n terms, exactly."""
    return sum(Fr((-1) ** k, 2 * k + 1) for k in range(n))


def F1(n):
    return Fr(1, 4 * n)


def F2(n):
    return Fr(n, 4 * n * n + 1)


def F3(n):
    return Fr(n * n + 1, 4 * n ** 3 + 5 * n)


def est(n, F=None):
    """4 x (partial sum of n terms, plus the end correction with sign (-1)^n)."""
    s = S(n) + ((-1) ** n * F(n) if F else 0)
    return mpm.mpf(4 * s.numerator) / s.denominator


def good_decimals(x):
    """How many decimals of x agree with pi (digit by digit, no rounding)."""
    a, b = mpm.nstr(x, 30, strip_zeros=False)[2:], mpm.nstr(MPI, 30)[2:]
    if mpm.floor(x) != 3:
        return -1
    k = 0
    while k < len(a) and a[k] == b[k]:
        k += 1
    return k


def show(x, d):
    return mpm.nstr(x, d + 1, strip_zeros=False)


SUMS = [est(n) for n in range(1, 12)]
assert [show(SUMS[i], 3) for i in range(4)] == ["4.000", "2.667", "3.467", "2.895"]
E10 = [est(10), est(10, F1), est(10, F2), est(10, F3)]
assert show(E10[0], 4) == "3.0418" and good_decimals(E10[0]) == 0
assert [good_decimals(x) for x in E10[1:]] == [3, 5, 6]
assert abs(E10[3] - MPI) < 6e-8                        # "about five parts in a hundred million"
assert show(est(50), 2) == "3.12"
assert abs(est(50, F3) - MPI) < 1e-12                  # fifty terms, third correction: error below a trillionth
# the tail after n terms is about half of the first missing term
tail10 = MPI / 4 - mpm.mpf(S(10).numerator) / S(10).denominator
assert abs(tail10 / (mpm.mpf(1) / 21) - 0.5) < 0.03
# the number quoted as Madhava's: circumference of a circle 9 x 10^11 across
MAD_C = 2827433388233
MAD_D = 900_000_000_000
true_c = MPI * MAD_D
assert mpm.nint(true_c) == 2827433388231 and MAD_C - mpm.nint(true_c) == 2
assert good_decimals(mpm.mpf(MAD_C) / MAD_D) == 10
# digits read from the right: vibudha (gods) 33, netra (eyes) 2, gaja (elephants) 8, ahi (serpents) 8, hutasana (fires) 3
assert str(MAD_C)[::-1].startswith("33" "2" "8" "8" "3")
# the try-it table (first five rows)
TRY = [(n, est(n), est(n, F3)) for n in range(1, 6)]


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def kerala_cameo(scale=0.85):
    """Stylised silhouette (not a likeness; no portrait of Madhava exists): the kit's profile with short hair and a
    plain cloth draped over one shoulder."""
    oval_out = Ellipse(width=2.5, height=3.2, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=SEPIA,
                       stroke_width=4)
    oval_in = Ellipse(width=2.3, height=3.0, stroke_color=SEPIA, stroke_width=1.2)
    pts = [np.array([x, y, 0]) for x, y in PROFILE]
    head = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly(pts + [pts[0]])
    cloth = VMobject(fill_color=SEPIA, fill_opacity=1, stroke_width=0).set_points_smoothly([
        np.array(p) for p in [(-0.95, -1.45, 0), (-0.3, -1.12, 0), (0.35, -1.5, 0), (0.92, -1.62, 0),
                              (0.92, -1.75, 0), (-1.0, -1.75, 0), (-0.95, -1.45, 0)]])
    sil = VGroup(head, cloth).scale(0.95).move_to(oval_out.get_center() + DOWN * 0.08)
    return VGroup(oval_out, oval_in, sil).scale(scale)


def palm_leaf(w=3.2, h=0.42, lines=3, seed=0):
    """A palm-leaf manuscript strip (schematic): rounded leaf, a binding hole, rows of scribbled 'writing'."""
    rng = np.random.default_rng(seed)
    leaf = RoundedRectangle(corner_radius=0.18, width=w, height=h, fill_color="#d9c08a", fill_opacity=1,
                            stroke_color=SEPIA, stroke_width=1.4)
    hole = Circle(radius=0.045, fill_color=PAPER, fill_opacity=1, stroke_color=SEPIA, stroke_width=1) \
        .move_to(leaf.get_center() + LEFT * w * 0.3)
    rows = VGroup()
    for j in range(lines):
        y = (j - (lines - 1) / 2) * h / (lines + 1)
        x = -w / 2 + 0.2
        while x < w / 2 - 0.25:
            ln = rng.uniform(0.12, 0.35)
            if abs(x + ln / 2 - (-w * 0.3)) > 0.12:
                rows.add(Line(P(x, y), P(min(x + ln, w / 2 - 0.2), y), color=INK, stroke_width=1.1,
                              stroke_opacity=0.6))
            x += ln + rng.uniform(0.05, 0.12)
    rows.move_to(leaf.get_center(), coor_mask=np.array([0, 0, 0]))
    return VGroup(leaf, rows, hole)


def book_card(title, who, when, w=3.6):
    t = VGroup(serif(title, 24, INK, bold=True), note(who, 18, SEPIA), note(when, 17, FADED)) \
        .arrange(DOWN, buff=0.08)
    box = RoundedRectangle(corner_radius=0.06, width=max(w, t.width + 0.4), height=t.height + 0.4,
                           fill_color="#e6d3ad", fill_opacity=1, stroke_color=INK, stroke_width=1.2)
    return VGroup(box, t.move_to(box))


class NumLine(VGroup):
    """An engraved number line from a to b drawn between x0 and x1 at height y."""

    def __init__(self, a, b, x0=-6.0, x1=6.0, y=0.0, ticks=None, fmt="{:.1f}", size=20, **kw):
        super().__init__(**kw)
        self.a, self.b, self.x0, self.x1, self.y = a, b, x0, x1, y
        self.axis = Line(P(x0, y), P(x1, y), color=INK, stroke_width=2)
        self.add(self.axis)
        self.labels = VGroup()
        for t in (ticks or []):
            p = self.p(t)
            self.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=INK, stroke_width=1.5))
            lab = serif(fmt.format(t), size, FADED).next_to(p, DOWN, buff=0.14)
            self.labels.add(lab)
        self.add(self.labels)

    def x(self, v):
        return self.x0 + (float(v) - self.a) / (self.b - self.a) * (self.x1 - self.x0)

    def p(self, v, dy=0.0):
        return P(self.x(v), self.y + dy)


def pi_marker(nl, h=1.0, label=True, size=34):
    line = DashedLine(nl.p(MPI, -0.25), nl.p(MPI, h), color=RED_INK, stroke_width=2.5, dash_length=0.08)
    g = VGroup(line)
    if label:
        g.add(MathTex(r"\pi", font_size=size, color=RED_INK).next_to(line, UP, buff=0.06))
    return g


def digits_mob(x, d, size=40, color=INK, hi=RED_INK, bold=False):
    """x to d decimals; the decimals that agree with pi in red, the rest in ink."""
    s = show(x, d)
    k = good_decimals(x)
    head = s[:2 + max(k, 0)] if k >= 0 else ""
    tail = s[len(head):]
    parts = VGroup()
    if head:
        parts.add(serif(head, size, hi, bold=True))
    if tail:
        parts.add(serif(tail, size, color, bold=bold))
    return parts.arrange(RIGHT, buff=0.02, aligned_edge=DOWN)


SERIES_TEX = [r"\frac{\pi}{4}", "=", "1", r"-\frac{1}{3}", r"+\frac{1}{5}", r"-\frac{1}{7}", r"+\frac{1}{9}",
              r"-\cdots"]


class MadhavaPi(NarratedScene):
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
        title = serif("Madhava's Pi", 60).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how to stop an endless sum early, and still be right", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after George Gheverghese Joseph, The Crest of the Peacock (1991)", 17) \
            .next_to(orn2, DOWN, buff=0.3)
        head = VGroup(series, orn1, title, sub, orn2, credit)
        line("Science Stories. Madhava's Pi.", FadeIn(series), Create(orn1), Write(title), run_time=1.6)
        self.play(FadeIn(sub), Create(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.6)
        self.play(clear(), FadeOut(head), run_time=0.8)

        # ================= the person and the puzzle =================
        mad = kerala_cameo(0.95).move_to(P(-4.3, 0.75))
        sil = note("silhouette stylised: no portrait survives", 14).next_to(mad, DOWN, buff=0.12)
        name = VGroup(serif("Madhava", 44, INK, bold=True),
                      note("astronomer · Sangamagrama, Kerala · around 1400", 20, SEPIA)) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(P(1.2, 2.2))
        line("Around the year 1400, in Kerala, on the south-west coast of India, an astronomer named Madhava had "
             "a formula for pi that was perfect, and almost useless.", FadeIn(mad), FadeIn(sil), FadeIn(name),
             run_time=1.2)
        self.vo_wait()
        stex = MathTex(*SERIES_TEX, font_size=50, color=INK).move_to(P(1.2, 0.35))
        perfect = serif("perfect: exact", 26, SEPIA, italic=True).move_to(P(-0.3, -1.1))
        useless = serif("useless: it never ends, and it crawls", 26, RED_INK, italic=True).move_to(P(1.8, -1.7))
        line("Perfect, because it is exact. Useless, because it never ends, and it crawls.",
             FadeIn(stex, lag_ratio=0.1), run_time=1.4)
        part_wait(0.25)
        self.play(FadeIn(perfect, shift=UP * 0.1), run_time=0.6)
        part_wait(0.5)
        self.play(FadeIn(useless, shift=UP * 0.1), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(stex, perfect, useless)), run_time=0.6)

        village = note("Sangamagrama: often placed at Irinjalakuda; some historians argue for Kudallur", 19, SEPIA) \
            .move_to(P(1.6, 0.9))
        if village.width > 7.6:
            village.scale_to_fit_width(7.6)
        line("He lived in a village called Sangamagrama. Historians still argue about exactly where it was.",
             FadeIn(village), run_time=0.8)
        self.vo_wait()
        leaves = VGroup(*[palm_leaf(3.4, 0.42, 3, seed=s) for s in range(3)]).arrange(DOWN, buff=0.12) \
            .move_to(P(1.6, -0.5))
        lost = serif("lost", 40, RED_INK, bold=True).rotate(-8 * DEGREES).move_to(leaves.get_center())
        lnote = note("palm-leaf manuscripts, drawn schematically", 14).next_to(leaves, DOWN, buff=0.1)
        line("None of his own writing on this subject survives.", FadeIn(leaves, lag_ratio=0.2), FadeIn(lnote),
             run_time=1.0)
        part_wait(0.3)
        self.play(leaves.animate.set_opacity(0.25), FadeIn(lost, scale=1.3), run_time=0.8)
        self.vo_wait()
        line("We know it because later Kerala mathematicians wrote it down, and named him as its source.",
             FadeOut(VGroup(leaves, lost, lnote, village)), run_time=0.8)
        self.vo_wait()
        b1 = book_card("Tantrasangraha", "Nilakantha", "finished 1501").move_to(P(-0.6, -0.2))
        b2 = book_card("Yuktibhasa", "Jyeshthadeva", "in Malayalam, 16th century").move_to(P(3.7, -0.2))
        line("Nilakantha, in a book finished in 1501.", FadeIn(b1, shift=UP * 0.15), run_time=0.9)
        self.vo_wait()
        line("And Jyeshthadeva, a few decades later, who explained the proofs in Malayalam, the local language.",
             FadeIn(b2, shift=UP * 0.15), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(b1, b2, name, sil)), mad.animate.scale(0.6).move_to(P(-5.6, 2.3)),
                  run_time=0.8)

        # ================= the formula =================
        stex = MathTex(*SERIES_TEX, font_size=62, color=INK).move_to(P(0.6, 1.6))
        line("Here is the formula. Start with one, take away a third, add a fifth, take away a seventh, and keep "
             "going, forever.", FadeIn(stex[0:3]), run_time=0.9)
        for k in range(3, 8):
            self.play(FadeIn(stex[k], shift=LEFT * 0.1), run_time=max(0.35, (rest() - 0.6) / 5))
        self.vo_wait()
        four = MathTex(r"\pi", "=", r"4\times\left(1-\tfrac{1}{3}+\tfrac{1}{5}-\tfrac{1}{7}+\cdots\right)",
                       font_size=54, color=INK).move_to(P(0.6, 1.6))
        four[0].set_color(RED_INK)
        line("Multiply the total by four, and you get pi.", TransformMatchingTex(stex, four), run_time=1.2)
        self.vo_wait()

        # number line of partial sums
        nl = NumLine(2.5, 4.2, -6.0, 6.0, -0.6, ticks=[2.5, 3.0, 3.5, 4.0], fmt="{:.1f}")
        pim = pi_marker(nl, 1.2)
        self.play(Create(nl), FadeIn(pim), run_time=1.0)
        dots = VGroup()
        hops = VGroup()
        vals = VGroup()
        prev = None

        def drop(i, run_time=0.6):
            nonlocal prev
            v = SUMS[i]
            d = Dot(nl.p(v), radius=0.08, color=INK)
            anims = [FadeIn(d, scale=1.6)]
            if prev is not None:
                arc = ArcBetweenPoints(nl.p(prev, 0.1), nl.p(v, 0.1), angle=-PI / 2 if v < prev else PI / 2,
                                       color=SEPIA, stroke_width=2)
                hops.add(arc)
                anims.insert(0, Create(arc))
            dots.add(d)
            prev = v
            self.play(*anims, run_time=run_time)
            return d

        lab = []
        line("Let's try it. One term gives four.", run_time=0.6)
        part_wait(0.3)
        d = drop(0)
        lab.append(serif("1 term: 4", 22, INK).next_to(d, UP, buff=0.5))
        self.play(FadeIn(lab[-1]), run_time=0.4)
        self.vo_wait()
        line("Two terms give two point six seven.", run_time=0.5)
        d = drop(1)
        lab.append(serif("2 terms: 2.67", 22, INK).next_to(d, UP, buff=0.5))
        self.play(FadeIn(lab[-1]), run_time=0.4)
        self.vo_wait()
        line("Three terms give three point four seven.", run_time=0.5)
        d = drop(2)
        lab.append(serif("3 terms: 3.47", 22, INK).next_to(d, UP, buff=0.5))
        self.play(FadeIn(lab[-1]), run_time=0.4)
        self.vo_wait()
        line("Each new term jumps to the other side of pi, and the jumps shrink very slowly.",
             FadeOut(VGroup(*lab)), run_time=0.6)
        for i in range(3, 10):
            drop(i, run_time=max(0.3, (rest() - 0.2) / 7))
        self.vo_wait()
        ten = VGroup(serif("10 terms:", 30, INK), digits_mob(SUMS[9], 4, 34)).arrange(RIGHT, buff=0.2) \
            .move_to(P(-3.9, 0.45))
        line("After ten terms, we have three point zero four. It is still wrong in the first decimal place.",
             Indicate(dots[9], color=RED_INK, scale_factor=1.6), FadeIn(ten), run_time=1.0)
        self.vo_wait()
        fifty = VGroup(serif("50 terms:", 30, INK), digits_mob(est(50), 2, 34)).arrange(RIGHT, buff=0.2) \
            .move_to(P(3.4, 0.45))
        line("After fifty terms, three point one two.", FadeIn(fifty), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(nl, pim, dots, hops)), VGroup(ten, fifty).animate.move_to(P(0.6, 0.3)),
                  run_time=0.8)
        big = VGroup(serif("10 correct decimals:", 32, INK),
                     serif("more than 5,000,000,000 terms", 40, RED_INK, bold=True)).arrange(DOWN, buff=0.18) \
            .move_to(P(0.6, -1.4))
        line("To get ten decimal places right this way, you would need more than five billion terms.",
             FadeIn(big, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        hand = note("by hand", 30, SEPIA).next_to(mad, RIGHT, buff=0.3)
        line("For an astronomer working by hand, that was never an option.", FadeIn(hand), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(four, ten, fifty, big, hand)), run_time=0.7)

        # ================= the tail =================
        q = serif("If I stop here, how much am I missing?", 38, INK, italic=True).move_to(P(0.6, 2.3))
        line("So he asked a different question. If I stop here, how much am I missing?", FadeIn(q), run_time=1.0)
        self.vo_wait()
        # bars: kept terms (faded) and the missing tail after 10 terms, alternately up and down
        base_y, sc = -0.4, 7.0
        bars_keep, bars_tail = VGroup(), VGroup()
        cut = 10
        for k in range(16):
            v = 1 / (2 * k + 1)
            h = min(v * sc, 1.45)
            x = -5.6 + k * 0.62
            sign = 1 if k % 2 == 0 else -1
            r = Rectangle(width=0.42, height=h, stroke_color=INK, stroke_width=1.2,
                          fill_color=SEPIA if k < cut else RED_INK, fill_opacity=0.35 if k < cut else 0.7)
            r.move_to(P(x, base_y + sign * h / 2))
            (bars_keep if k < cut else bars_tail).add(r)
        axis = Line(P(-6.0, base_y), P(4.3, base_y), color=INK, stroke_width=1.5)
        cutline = DashedLine(P(-5.6 + (cut - 0.5) * 0.62, base_y - 1.4), P(-5.6 + (cut - 0.5) * 0.62, base_y + 1.6),
                             color=INK, stroke_width=2, dash_length=0.08)
        stop = serif("stop", 22, INK, bold=True).next_to(cutline, UP, buff=0.08)
        kept_l = note("the ten terms we kept", 18).move_to(P(-3.0, -2.25))
        tail_l = note("the tail we threw away", 18, RED_INK).move_to(P(2.6, -2.25))
        line("Look at what we threw away. The missing tail is the next term, minus the one after, plus the one after "
             "that, and so on.", Create(axis), FadeIn(bars_keep, lag_ratio=0.05), FadeIn(cutline), FadeIn(stop),
             FadeIn(kept_l), run_time=1.4)
        self.play(FadeIn(bars_tail, lag_ratio=0.25), FadeIn(tail_l), run_time=max(0.6, rest() - 0.3))
        self.vo_wait()
        # the tail's running total, plotted on a short ruler from 0 to the first missing term
        self.play(FadeOut(VGroup(bars_keep, bars_tail, axis, cutline, stop, kept_l, tail_l)), run_time=0.8)
        first = 1 / 21
        rl = NumLine(0, first, -4.8, 4.8, -0.6, ticks=[0, first / 2, first], fmt="{:.3f}", size=18)
        rl.labels[0].become(serif("0", 18, FADED).move_to(rl.labels[0]))
        rl.labels[1].become(serif("half", 18, RED_INK, bold=True).move_to(rl.labels[1]))
        rl.labels[2].become(serif("first missing term", 18, FADED).move_to(rl.labels[2]))
        run, pts = 0.0, []
        for k in range(10, 22):
            run += (1 if k % 2 == 0 else -1) / (2 * k + 1) * (-1)   # tail after 10 terms (sign of k=10 term is +)
            pts.append(abs(run))
        tail_dots = VGroup(*[Dot(rl.p(v, 0.0), radius=0.06, color=RED_INK) for v in pts])
        tail_hops = VGroup(*[ArcBetweenPoints(rl.p(a, 0.06), rl.p(b, 0.06), angle=-0.9 if b < a else 0.9,
                                              color=RED_INK, stroke_width=1.6)
                             for a, b in zip([0] + pts[:-1], pts)])
        line("Add the tail up, piece by piece, and it keeps landing closer to one place: about half of the first "
             "missing term.", Create(rl), run_time=0.9)
        for i in range(len(pts)):
            self.play(Create(tail_hops[i]), FadeIn(tail_dots[i]), run_time=max(0.2, (rest() - 0.4) / len(pts)))
        self.play(Indicate(rl.labels[1], color=RED_INK, scale_factor=1.4), run_time=0.6)
        self.vo_wait()
        line("So stop, and add half a step. That is the idea behind the first correction.",
             FadeOut(VGroup(rl, tail_dots, tail_hops)), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(q), run_time=0.5)

        # ================= the corrections =================
        gen = MathTex(r"\frac{\pi}{4}", r"\approx", r"1-\frac{1}{3}+\cdots\pm\frac{1}{2n-1}", r"\mp", r"F(n)",
                      font_size=44, color=INK).move_to(P(0.6, 2.55))
        gen[4].set_color(RED_INK)
        gnote = note("in modern notation: n terms kept, then the end correction F(n)", 17).next_to(gen, DOWN, buff=0.1)
        line("Written today, it looks like this. Keep n terms, then add or subtract a correction.",
             FadeIn(gen), FadeIn(gnote), run_time=1.0)
        self.vo_wait()
        rows = VGroup()
        tex = [r"\text{none}", r"F_1=\frac{1}{4n}", r"F_2=\frac{n}{4n^2+1}", r"F_3=\frac{n^2+1}{4n^3+5n}"]
        good = ["0", "3", "5", "6"]
        for i, (t, x) in enumerate(zip(tex, E10)):
            f = MathTex(t, font_size=36, color=INK if i == 0 else RED_INK)
            vals_m = digits_mob(x, 9 if i else 4, 34)
            g = serif(f"{good[i]} correct decimals", 22, FADED, italic=True)
            row = VGroup(f, vals_m, g)
            f.move_to(P(-3.6, 0)), vals_m.move_to(P(1.0, 0)), g.move_to(P(4.6, 0))
            row.move_to(P(0.6, 0.8 - i * 1.0), coor_mask=np.array([0, 1, 0]))
            rows.add(row)
        hdr = VGroup(note("correction", 18, SEPIA).move_to(P(-3.6, 1.45)),
                     note("with 10 terms, times 4", 18, SEPIA).move_to(P(1.0, 1.45)))
        line("With no correction, ten terms give three point zero four.", FadeOut(gnote), FadeIn(hdr),
             FadeIn(rows[0]), run_time=0.9)
        self.vo_wait()
        line("The first correction is one over four n. Now the same ten terms give three point one four one eight. "
             "Three correct decimals instead of none.", FadeIn(rows[1][0]), run_time=0.8)
        part_wait(0.35)
        self.play(FadeIn(rows[1][1:]), run_time=0.8)
        self.vo_wait()
        line("But half a step is only a guess. The Kerala texts go further. They correct the correction.",
             run_time=0.6)
        self.vo_wait()
        line("The second is n over four n squared plus one. Five correct decimals.", FadeIn(rows[2][0]), run_time=0.8)
        part_wait(0.45)
        self.play(FadeIn(rows[2][1:]), run_time=0.7)
        self.vo_wait()
        line("The third is n squared plus one, over four n cubed plus five n. Six correct decimals, from just ten "
             "terms.", FadeIn(rows[3][0]), run_time=0.8)
        part_wait(0.5)
        self.play(FadeIn(rows[3][1:]), run_time=0.7)
        self.vo_wait()
        bracket = SurroundingRectangle(rows[3], color=RED_INK, buff=0.12, stroke_width=2)
        line("The plain series would need millions of terms to do that.", Create(bracket), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(rows, hdr, bracket)), run_time=0.6)

        # error ladder: fifty terms
        ladder = VGroup()
        e50 = [abs(est(50) - MPI), abs(est(50, F1) - MPI), abs(est(50, F2) - MPI), abs(est(50, F3) - MPI)]
        names = ["no correction", "first", "second", "third"]
        for i, e in enumerate(e50):
            zeros = int(-mpm.floor(mpm.log10(e))) - 1
            w = 0.42 * (zeros + 1)
            bar = Rectangle(width=w, height=0.42, fill_color=RED_INK if i == 3 else SEPIA, fill_opacity=0.7,
                            stroke_color=INK, stroke_width=1)
            bar.move_to(P(-2.6 + w / 2, 0.9 - i * 0.72))
            lab_n = serif(names[i], 22, INK).next_to(bar, LEFT, buff=0.25).align_to(P(-2.85, 0), RIGHT)
            lab_e = serif(f"error {mpm.nstr(e, 2)}", 20, FADED, italic=True).next_to(bar, RIGHT, buff=0.2)
            ladder.add(VGroup(lab_n, bar, lab_e))
        lad_t = note("fifty terms: the longer the bar, the more zeros after the decimal point in the error", 18) \
            .move_to(P(0.6, 1.65))
        line("With fifty terms and the third correction, the error falls below one part in a trillion.",
             FadeIn(lad_t), FadeIn(ladder[0]), run_time=0.8)
        for i in range(1, 4):
            self.play(GrowFromEdge(ladder[i][1], LEFT), FadeIn(ladder[i][0]), FadeIn(ladder[i][2]),
                      run_time=max(0.4, (rest() - 0.3) / 3))
        self.vo_wait()
        self.play(FadeOut(VGroup(ladder, lad_t)), run_time=0.6)
        hm = serif("How were these found?", 36, INK, italic=True).move_to(P(0.6, 0.6))
        line("How did he find these formulas? Nobody is sure. The texts give a line of reasoning, but historians "
             "still debate how the exact forms were reached.", FadeIn(hm), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(hm, gen)), run_time=0.6)

        # ================= the number =================
        verse = VGroup(note("a verse quoted by later writers, digits written as words, read from the right:", 19),
                       serif("gods (33) · eyes (2) · elephants (8) · serpents (8) · fires (3) · …", 26, SEPIA,
                             italic=True)).arrange(DOWN, buff=0.15).move_to(P(0.6, 2.2))
        line("Later writers also quote one of Madhava's results as a verse, with its digits written as words, like "
             "gods for thirty-three and eyes for two.", FadeIn(verse[0]), run_time=0.8)
        part_wait(0.35)
        self.play(FadeIn(verse[1], lag_ratio=0.05), run_time=1.0)
        self.vo_wait()
        circ = Circle(radius=1.1, color=INK, stroke_width=2.5).move_to(P(-4.3, -0.2))
        diam = Line(circ.get_left(), circ.get_right(), color=SEPIA, stroke_width=2)
        dl = serif("900,000,000,000", 15, SEPIA).next_to(diam, DOWN, buff=0.08)
        cl = serif("around: 2,827,433,388,233", 22, INK, bold=True).next_to(circ, UP, buff=0.15)
        line("For a circle nine hundred billion units across, it gives the distance around as a thirteen-digit "
             "number.", Create(circ), Create(diam), FadeIn(dl), run_time=1.0)
        part_wait(0.3)
        self.play(FadeIn(cl), run_time=0.7)
        self.vo_wait()
        ratio = mpm.mpf(MAD_C) / MAD_D
        r1 = VGroup(serif("2,827,433,388,233 ÷ 900,000,000,000 =", 24, INK), digits_mob(ratio, 13, 30)) \
            .arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(P(2.2, 0.0))
        r2 = VGroup(MathTex(r"\pi =", font_size=36, color=RED_INK), serif(show(MPI, 13), 30, INK)) \
            .arrange(RIGHT, buff=0.2).next_to(r1, DOWN, buff=0.3, aligned_edge=LEFT)
        line("Divide, and you get pi correct to ten decimal places.", FadeIn(r1), run_time=0.9)
        part_wait(0.4)
        self.play(FadeIn(r2), run_time=0.7)
        self.vo_wait()
        slip = VGroup(serif("true value: …388,231", 22, INK), note("off by 2 in the last digit", 20, RED_INK)) \
            .arrange(DOWN, buff=0.06).next_to(circ, DOWN, buff=0.2)
        line("The last digit is off by two. Nobody knows why. One historian suggests a simple slip in a very long "
             "calculation.", FadeIn(slip), Indicate(cl, color=RED_INK, scale_factor=1.08), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(verse, circ, diam, dl, cl, r1, r2, slip)), run_time=0.7)

        # ================= why it matters =================
        tl = Line(P(-5.6, 0.2), P(5.8, 0.2), color=INK, stroke_width=2)

        def yx(y):
            return -5.6 + (y - 1380) / (1700 - 1380) * 11.4

        marks = VGroup()
        for y, t, col, up in [(1400, "Madhava, around 1400", RED_INK, True), (1501, "Nilakantha, 1501", INK, False),
                              (1671, "Gregory, 1671", SEPIA, True), (1673, "Leibniz, 1673", SEPIA, False)]:
            x = yx(y)
            tick = Line(P(x, 0.05), P(x, 0.35), color=col, stroke_width=3)
            lab = serif(t, 22, col, bold=(col == RED_INK)).next_to(tick, UP if up else DOWN, buff=0.15)
            if lab.get_right()[0] > 6.3:
                lab.shift(LEFT * (lab.get_right()[0] - 6.3))
            marks.add(VGroup(tick, lab))
        self.play(FadeOut(mad), run_time=0.4)
        line("In Europe, the same kind of series turned up much later. James Gregory found the general form in "
             "1671, and Leibniz found this one in 1673.", Create(tl), FadeIn(marks[0]), FadeIn(marks[1]),
             run_time=1.0)
        part_wait(0.4)
        self.play(FadeIn(marks[2]), FadeIn(marks[3]), run_time=0.8)
        self.vo_wait()
        nm = serif("the Madhava-Leibniz series", 34, RED_INK, italic=True).move_to(P(0.2, 2.2))
        line("Today it is often called the Madhava-Leibniz series. Whether any Kerala work reached Europe is still "
             "debated.", FadeIn(nm), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tl, marks, nm)), run_time=0.6)

        sumbox = MathTex(r"a_1+a_2+\cdots+a_n", r"\;+\;", r"\text{(estimate of the rest)}", font_size=44,
                         color=INK).move_to(P(0, 0.9))
        sumbox[2].set_color(RED_INK)
        stop2 = note("stop here", 20, INK).next_to(sumbox[0], DOWN, buff=0.2)
        line("His real trick is everywhere today. Whenever a computer adds up a series, it has to decide when to "
             "stop, and estimate what it left out.", FadeIn(sumbox[0]), FadeIn(stop2), run_time=0.9)
        part_wait(0.5)
        self.play(FadeIn(sumbox[1:]), run_time=0.7)
        self.vo_wait()
        slow = VGroup(serif("slow sum", 30, INK), Arrow(LEFT, RIGHT, color=RED_INK, stroke_width=5).scale(0.6),
                      serif("fast sum", 30, RED_INK, bold=True)).arrange(RIGHT, buff=0.3).move_to(P(0, -0.8))
        line("Guess the tail, correct for it, and a slow sum becomes a fast one.", FadeIn(slow, lag_ratio=0.3),
             run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(sumbox, stop2, slow)), run_time=0.6)

        # ================= try it yourself =================
        tiy = VGroup(spaced("Try it yourself", 24, RED_INK), ornament(3.0)).arrange(DOWN, buff=0.15) \
            .move_to(P(0, 2.7))
        heads = ["n", "running total × 4", "with F₃, × 4"]
        xs = [-3.6, -0.4, 3.4]
        grid = VGroup()
        for j, h in enumerate(heads):
            grid.add(serif(h, 22, SEPIA, bold=True).move_to(P(xs[j], 1.75)))
        cells = VGroup()
        for i, (n, a, b) in enumerate(TRY):
            y = 1.15 - i * 0.5
            cells.add(VGroup(serif(str(n), 22, INK).move_to(P(xs[0], y)),
                             serif(show(a, 6), 22, INK).move_to(P(xs[1], y)),
                             digits_mob(b, 6, 22).move_to(P(xs[2], y))))
        rules = VGroup(*[Line(P(-4.6, 1.45 - i * 0.5), P(4.6, 1.45 - i * 0.5), color=FADED, stroke_width=0.8)
                         for i in range(6)])
        line("Try it yourself. In a spreadsheet, put the terms of Madhava's series in one column, and the running "
             "total in the next.", FadeIn(tiy), FadeIn(grid), FadeIn(rules), run_time=1.0)
        for c in cells:
            self.play(FadeIn(c[:2]), run_time=max(0.3, (rest() - 0.3) / 5))
        self.vo_wait()
        line("Then add his three corrections, and count how many terms each one needs to reach three point one four "
             "one five nine.", run_time=0.6)
        for c in cells:
            self.play(FadeIn(c[2]), run_time=max(0.3, (rest() - 0.3) / 5))
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, grid, cells, rules)), run_time=0.6)

        # ================= close =================
        m3 = kerala_cameo(0.75).move_to(P(0, 1.2))
        last = VGroup(serif("An endless sum,", 32, INK),
                      serif("and a man who would not wait for the end.", 32, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.12).move_to(P(0, -1.5))
        line("An endless sum, and a man who would not wait for the end.", FadeIn(m3), FadeIn(last[0]), run_time=1.0)
        part_wait(0.45)
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(m3, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after George Gheverghese Joseph, The Crest of the Peacock (1991) · sources in the "
                          "episode notes", 17),
                     note("facts checked against MacTutor; Krishnachandran (arXiv, 2024, three papers); Wikipedia, "
                          "Madhava series, Madhava's correction term, Leibniz formula for pi", 16),
                     note("silhouette stylised · palm leaves, number lines and bars are illustrations · every value "
                          "computed in the scene file · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class MadhavaPiThumb(Scene):
    """Still: manim -qh -s episodes/I064_madhava_pi.py MadhavaPiThumb
    Left: the plain partial sums zigzagging slowly on a number line -> red arrow -> ten terms plus the correction
    landing on pi; the corrected formula in red beneath. Right: cameo, title, red hook, three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        nl = NumLine(2.8, 3.5, -6.2, -0.6, 1.7, ticks=[], size=22)
        nl.axis.set_stroke(width=4)
        dots, hops, prev = VGroup(), VGroup(), None
        for v in SUMS[2:10]:
            dots.add(Dot(nl.p(v), radius=0.09, color=INK))
            if prev is not None:
                hops.add(ArcBetweenPoints(nl.p(prev, 0.1), nl.p(v, 0.1), angle=-PI / 2 if v < prev else PI / 2,
                                          color=SEPIA, stroke_width=3.5))
            prev = v
        pim = pi_marker(nl, 1.1, size=44)
        slow = serif("10 terms: 3.04", 30, INK, bold=True).move_to(P(-3.4, 0.65))
        arrow = Arrow(P(-3.4, 0.35), P(-3.4, -0.55), color=RED_INK, stroke_width=9, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        fast = VGroup(serif("+ his correction:", 30, INK, bold=True), digits_mob(E10[3], 7, 44, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(-3.4, -1.2))
        eq = MathTex(r"\frac{\pi}{4}\approx 1-\frac{1}{3}+\cdots\mp\frac{n^2+1}{4n^3+5n}", font_size=46,
                     color=RED_INK).move_to(P(-3.4, -2.75))
        self.add(nl, hops, dots, pim, slow, arrow, fast, eq)

        mad = kerala_cameo(0.55).move_to([1.0, 2.4, 0])
        name = VGroup(serif("Madhava", 46, INK, bold=True),
                      serif("astronomer · Kerala", 26, SEPIA, italic=True)).arrange(DOWN, buff=0.06,
                                                                                   aligned_edge=LEFT)
        name.next_to(mad, RIGHT, buff=0.3)
        t1 = serif("Madhava's", 76, INK, bold=True)
        t2 = serif("Shortcut", 76, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook = VGroup(serif("10 terms", 48, INK, bold=True), MathTex(r"\rightarrow", font_size=74, color=RED_INK),
                      serif("π to 6 places", 48, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        subs = VGroup(serif("an endless series, cut short", 28, INK, italic=True),
                      serif("guess the missing tail, then correct it", 28, SEPIA, italic=True),
                      serif("Kerala, around 1400", 26, FADED, italic=True)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.34, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.3, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 6.0))
        block.move_to([3.4, -0.75, 0]).align_to(np.array([0.35, 0, 0]), LEFT)
        self.add(block, mad, name)


class MadhavaPiShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I064_madhava_pi.py MadhavaPiShort"""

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

        top = VGroup(serif("Madhava's Pi", 28, RED_INK, bold=True), note("Kerala · around 1400", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        mad = kerala_cameo(0.5).move_to(P(0, 1.45))
        sil = note("silhouette stylised", 11).next_to(mad, DOWN, buff=0.05)
        line("Around 1400, in Kerala, the astronomer Madhava had a formula for pi that never ends.",
             FadeIn(top), FadeIn(mad), FadeIn(sil), run_time=1.0)
        self.vo_wait()
        stex = MathTex(r"\pi = 4\Big(1-\tfrac{1}{3}+\tfrac{1}{5}", r"-\tfrac{1}{7}+\cdots\Big)", font_size=30,
                       color=INK).arrange(DOWN, buff=0.12).move_to(P(0, 1.6))
        line("Start with one, take away a third, add a fifth, take away a seventh, and never stop. Times four, it is "
             "pi.", FadeOut(mad), FadeOut(sil), FadeIn(stex, lag_ratio=0.2), run_time=1.2)
        self.vo_wait()
        nl = NumLine(2.5, 4.2, -1.9, 1.9, -0.05, ticks=[3.0, 4.0], fmt="{:.0f}", size=14)
        pim = pi_marker(nl, 0.5, size=24)
        dots, hops, prev = VGroup(), VGroup(), None
        for v in SUMS[:10]:
            dots.add(Dot(nl.p(v), radius=0.05, color=INK))
            if prev is not None:
                hops.add(ArcBetweenPoints(nl.p(prev, 0.05), nl.p(v, 0.05), angle=-PI / 2 if v < prev else PI / 2,
                                          color=SEPIA, stroke_width=1.6))
            prev = v
        ten = serif("10 terms: 3.04", 20, INK, bold=True).move_to(P(0, -0.9))
        line("But it crawls. Ten terms give three point zero four.", FadeIn(nl), FadeIn(pim), run_time=0.7)
        for i in range(10):
            anims = [FadeIn(dots[i])] + ([Create(hops[i - 1])] if i else [])
            self.play(*anims, run_time=max(0.15, (rest() - 0.6) / 10))
        self.play(FadeIn(ten), run_time=0.4)
        self.vo_wait()
        five = serif("10 decimals: 5,000,000,000+ terms", 17, RED_INK, bold=True).move_to(P(0, -0.9))
        line("For ten correct decimals, you would need more than five billion terms.", FadeOut(ten), FadeIn(five),
             run_time=0.8)
        self.vo_wait()
        six = VGroup(serif("10 terms", 22, INK, bold=True), serif("6 correct decimals", 22, RED_INK, bold=True),
                     serif("?", 40, RED_INK, bold=True)).arrange(DOWN, buff=0.08).move_to(P(0, -0.25))
        line("Yet Madhava could stop after ten terms, and still get six decimals right.",
             FadeOut(VGroup(nl, pim, dots, hops, five)), FadeIn(six[:2]), run_time=0.8)
        self.vo_wait()
        line("How do you add up something that never ends, without adding it all?", FadeIn(six[2], scale=1.4),
             run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Madhava's Pi", 18, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 0.4)).set_z_index(6)
        self.wait(0.6)
        line("The full story is on the channel.", FadeOut(six), FadeOut(stex), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.2)


# ---------------- thumbnail v2: the map of India (owner's request, 2026-12-08) ----------------
import json  # noqa: E402

_MAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "I064_india_map.json")))
# Natural Earth 1:10m, India's official boundaries (ne_10m_admin_0_countries_ind) and Kerala (admin-1); public domain


def _proj(lon, lat, k, c):
    return P(c[0] + (lon - 82.7) * np.cos(np.radians(22)) * k, c[1] + (lat - 22.0) * k)


def _hatch(poly, spacing, angle=40 * DEGREES):
    """Engraving: parallel line segments clipped to a polygon (even-odd scanlines)."""
    pts = np.array(poly)[:, :2]
    d = np.array([np.cos(angle), np.sin(angle)])
    nrm = np.array([-d[1], d[0]])
    proj = pts @ nrm
    segs = []
    for t in np.arange(proj.min() + spacing / 2, proj.max(), spacing):
        xs = []
        for a, b in zip(pts, np.roll(pts, -1, axis=0)):
            pa, pb = a @ nrm - t, b @ nrm - t
            if (pa < 0) != (pb < 0):
                q = a + (b - a) * pa / (pa - pb)
                xs.append(q @ d)
        xs.sort()
        for u0, u1 in zip(xs[0::2], xs[1::2]):
            p0, p1 = d * u0 + nrm * t, d * u1 + nrm * t
            segs.append((np.array([*p0, 0.0]), np.array([*p1, 0.0])))
    return segs


def india_map(height=7.0, centre=(0.0, 0.0), hatch=0.11, kerala_color=RED_INK):
    """India (official boundaries) as an engraved plate: parchment fill, diagonal hatching, double coastline;
    Kerala filled in red. Returns (group, kerala_centre)."""
    lat0, lat1 = 6.7, 37.1
    k = height / (lat1 - lat0)
    c = (centre[0], centre[1] - ((lat0 + lat1) / 2 - 22.0) * k)
    land = VGroup()
    for ring in _MAP["india"]:
        pts = [_proj(x, y, k, c) for x, y in ring]
        shp = Polygon(*pts, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=3.2)
        land.add(shp)
        if len(ring) > 50:
            land.add(VGroup(*[Line(a, b, color=SEPIA, stroke_width=1.1, stroke_opacity=0.55)
                              for a, b in _hatch(pts, hatch)]))
    kp = [_proj(x, y, k, c) for x, y in _MAP["kerala"]]
    ker = Polygon(*kp, fill_color=kerala_color, fill_opacity=0.95, stroke_color=INK, stroke_width=1.6)
    return VGroup(land, ker), ker.get_center()


def thumb_text(title_lines, hook, subs, x_left=0.45, width=6.2, y=-0.4, sizes=(80, 46, 28)):
    t = VGroup(*[serif(s, sizes[0], col, bold=True) for s, col in title_lines]).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
    h = hook if isinstance(hook, Mobject) else serif(hook, sizes[1], RED_INK, bold=True)
    s = VGroup(*[serif(a, sizes[2], col, italic=True) for a, col in subs]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    h.next_to(t, DOWN, buff=0.32, aligned_edge=LEFT)
    s.next_to(h, DOWN, buff=0.3, aligned_edge=LEFT)
    block = VGroup(t, h, s)
    block.scale_to_fit_width(min(block.width, width))
    block.move_to([x_left + block.width / 2, y, 0])
    return block


class MadhavaPiThumbMap(Scene):
    """Option A. Left: India, engraved, Kerala in red, a big red pi over the land, the series in the Bay of Bengal.
    Right: title, the '200+ years before Europe' hook (MacTutor: 'over two hundred years before'), three lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        m, kc = india_map(6.6, (-3.0, 0.05))
        self.add(m)
        pi = MathTex(r"\pi", font_size=260, color=RED_INK).move_to(P(-3.3, 0.6))
        halo = pi.copy().set_color(PAPER).set_stroke(PAPER, width=22)
        self.add(halo, pi)
        tag = serif("Kerala", 36, RED_INK, bold=True)
        tag.move_to(P(kc[0] - 0.42 - tag.width / 2, kc[1] - 0.05))
        lead = Line(tag.get_right() + RIGHT * 0.08, kc + LEFT * 0.12, color=RED_INK, stroke_width=3)
        self.add(lead, tag)
        block = thumb_text([("Madhava's", INK), ("Shortcut", RED_INK)], "200+ years before Europe",
                           [("an endless series for π, cut short", INK),
                            ("10 terms → 6 correct decimals", SEPIA),
                            ("Kerala, India · around 1400", FADED)])
        self.add(block)


class MadhavaPiThumbFirst(Scene):
    """Option B. Left: India with Kerala in red, and beneath it a two-date race: Kerala c.1400 vs Europe 1673.
    Right: 'Kerala Found It First' and the series."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        m, kc = india_map(5.9, (-3.7, 0.65))
        self.add(m)
        # the race: two bars on one time axis
        y0 = -2.95

        def tx(year):
            return -6.2 + (year - 1350) / (1700 - 1350) * 5.7

        axis = Line(P(tx(1350), y0), P(tx(1700), y0), color=INK, stroke_width=2)
        k1 = VGroup(Dot(P(tx(1400), y0), radius=0.14, color=RED_INK),
                    serif("~1400", 30, RED_INK, bold=True).move_to(P(tx(1400), y0 + 0.45)))
        e1 = VGroup(Dot(P(tx(1673), y0), radius=0.12, color=FADED),
                    serif("1673", 30, FADED, bold=True).move_to(P(tx(1673), y0 + 0.45)))
        lab = VGroup(serif("Kerala", 24, RED_INK, bold=True).next_to(k1[0], DOWN, buff=0.08),
                     serif("Leibniz", 24, FADED, bold=True).next_to(e1[0], DOWN, buff=0.08))
        kline = DashedLine(kc + DOWN * 0.15, k1[0].get_top() + UP * 0.55, color=RED_INK, stroke_width=2.5,
                           dash_length=0.08)
        self.add(axis, k1, e1, lab, kline)
        ser = MathTex(r"\frac{\pi}{4}=1-\frac{1}{3}+\frac{1}{5}-\cdots", font_size=60, color=RED_INK)
        block = thumb_text([("Kerala", INK), ("Found It First", RED_INK)], ser,
                           [("the same series for π, 200+ years earlier", INK),
                            ("Madhava's trick: stop early, then correct", SEPIA),
                            ("Kerala, India · around 1400", FADED)], y=-0.2)
        self.add(block)


class MadhavaPiThumbMech(Scene):
    """Option C. The v1 mechanism (zigzag -> correction -> 3.1415927), with the engraved map of India and Kerala
    in red replacing the cameo, top right."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        nl = NumLine(2.8, 3.5, -6.2, -0.6, 1.7, ticks=[], size=22)
        nl.axis.set_stroke(width=4)
        dots, hops, prev = VGroup(), VGroup(), None
        for v in SUMS[2:10]:
            dots.add(Dot(nl.p(v), radius=0.09, color=INK))
            if prev is not None:
                hops.add(ArcBetweenPoints(nl.p(prev, 0.1), nl.p(v, 0.1), angle=-PI / 2 if v < prev else PI / 2,
                                          color=SEPIA, stroke_width=3.5))
            prev = v
        pim = pi_marker(nl, 1.1, size=44)
        slow = serif("10 terms: 3.04", 30, INK, bold=True).move_to(P(-3.4, 0.65))
        arrow = Arrow(P(-3.4, 0.35), P(-3.4, -0.55), color=RED_INK, stroke_width=9, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        fast = VGroup(serif("+ his correction:", 30, INK, bold=True), digits_mob(E10[3], 7, 44, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(-3.4, -1.2))
        eq = MathTex(r"\frac{\pi}{4}\approx 1-\frac{1}{3}+\cdots\mp\frac{n^2+1}{4n^3+5n}", font_size=46,
                     color=RED_INK).move_to(P(-3.4, -2.75))
        self.add(nl, hops, dots, pim, slow, arrow, fast, eq)
        m, kc = india_map(3.4, (1.7, 1.95))
        tag = VGroup(serif("Kerala", 30, RED_INK, bold=True), serif("around 1400", 22, INK, italic=True)) \
            .arrange(DOWN, buff=0.02, aligned_edge=LEFT).move_to(P(3.85, 1.0))
        tag.align_to(P(3.35, 0), LEFT)
        self.add(m, tag, Line(tag.get_left() + LEFT * 0.06, kc + RIGHT * 0.08, color=RED_INK, stroke_width=2.5))
        block = thumb_text([("Madhava's", INK), ("Shortcut", RED_INK)],
                           VGroup(serif("10 terms", 46, INK, bold=True), MathTex(r"\rightarrow", font_size=70,
                                                                                  color=RED_INK),
                                  serif("π to 6 places", 46, RED_INK, bold=True)).arrange(RIGHT, buff=0.18),
                           [("an endless series, cut short", INK)], y=-1.45, sizes=(72, 46, 28))
        self.add(block)
