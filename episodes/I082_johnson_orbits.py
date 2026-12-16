"""I082 Katherine Johnson's Orbit Check (Counting Orbits by Hand), a Science Stories episode.

Story after Margot Lee Shetterly, Hidden Figures (2016). Facts checked against Shetterly's NASA biography of Katherine
Johnson, the MacTutor biography (St Andrews), the NTRS record of NASA TN D-233 (Skopinski and Johnson, 1960) and NASA's
Mercury-Atlas 6 mission page; orbit data from GPS.gov, NASA's ISS facts, the NSSDC Earth and Moon fact sheets and NASA's
Catalog of Earth Satellite Orbits; Kepler's third law from NASA's "Orbits and Kepler's Laws".
Script and sources: episodes/I082_script.md
Every period on screen is computed below from T = 2 pi sqrt(a^3 / GM) and checked against the sources at render time.
The cannonball paths and ground tracks are computed (simplified models, labelled). People and machines are stylised.

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I082_johnson_orbits.py JohnsonOrbits
Then:    scripts/finish_video.sh media/videos/I082_johnson_orbits/1080p30/JohnsonOrbits.mp4 out/I082_johnson_orbits.mp4
Thumb:   manim -qh -s episodes/I082_johnson_orbits.py JohnsonThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I082_johnson_orbits.py JohnsonShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Katherine Johnson's": "kˈæθɹɪn dʒˈɑːnsənz",
    "Katherine Johnson": "kˈæθɹɪn dʒˈɑːnsən",
    "Johnson's": "dʒˈɑːnsənz",
    "Glenn's": "ɡlˈɛnz",
    "NACA": "ˌɛnˌeɪˌsiːˈeɪ",
    "Skopinski": "skoʊpˈɪnski",
    "Vaughan": "vˈɔːn",
    "Langley": "lˈæŋli",
    "Kepler": "kˈɛplɚ",
    "Newton's": "nˈuːtənz",
    "Moon's": "mˈuːnz",
    "Earth's": "ˈɜːθs",
    "Canaveral": "kənˈævɚɹəl",
    "Sulphur": "sˈʌlfɚ",
    "She was a hundred and one.": "ʃiː wˈʌz ɐ hˈʌndɹɪd ænd wˈʌn.",
    "lap took eighty-eight minutes": "lˈæp tˈʊk ˈeɪti ˈeɪt mˈɪnɪts",     # Short: was run together as one word
    "Kepler's": "kˈɛplɚz",
    "orbit's": "ˈɔːɹbɪts",
    "capsule's": "kˈæpsəlz",
    "satellite's": "sˈæɾəlaɪts",
})

# =====================================================================
# Orbit numbers (sources: NSSDC Earth fact sheet; NASA MA-6 page; GPS.gov; NASA orbits catalog; NSSDC Moon)
# =====================================================================
GM = 398600.0                  # km^3/s^2  (NSSDC: 0.39860 x 10^6)
R_E = 6371.0                   # km, volumetric mean radius (NSSDC)
MILE = 1.609344
SIDEREAL_DAY_MIN = 23.9345 * 60


def period_min(a_km):
    return 2 * np.pi * np.sqrt(a_km ** 3 / GM) / 60


F7_LOW, F7_HIGH = 100 * MILE, 162.2 * MILE           # NASA: "Altitude: 162.2 x 100 statute miles"
F7_A = R_E + (F7_LOW + F7_HIGH) / 2                  # semi-major axis, km
F7_T = period_min(F7_A)                              # computed
F7_T_NASA = 88 + 29 / 60                             # NASA: "Period: 88 minutes, 29 seconds"
assert abs(F7_T - F7_T_NASA) < 0.25                  # the rule matches the flight to within 15 seconds
F7_SHIFT = F7_T_NASA / SIDEREAL_DAY_MIN * 360        # degrees the Earth turns in one of Glenn's laps
assert 21.5 < F7_SHIFT < 22.5
G_RATIO = (R_E / F7_A) ** 2                          # gravity at Glenn's average distance vs at the surface
assert 0.9 < G_RATIO < 0.95

# (name, semi-major axis km, measured period minutes, label for measured period)
ORBITS = [
    ("Glenn, 1962", F7_A, F7_T_NASA, "88 min 29 s"),
    ("Aqua, 705 km up", R_E + 705, 99.0, "about 99 min"),
    ("GPS", 26560, 12 * 60, "12 hours"),
    ("weather satellite", 42164, 23 * 60 + 56 + 4 / 60, "23 h 56 min"),
    ("Moon", 384400, 27.3217 * 24 * 60, "27.3 days"),
]
for _, a_, t_, _ in ORBITS[:4]:
    assert abs(period_min(a_) / t_ - 1) < 0.01, (a_, t_)          # Earth satellites: within 1 per cent
assert abs(period_min(384400) / ORBITS[4][2] - 1) < 0.01          # Moon: 27.45 vs 27.32 days, within 0.5 per cent
SHEET = [(705, period_min(R_E + 705)), (20200, period_min(R_E + 20200)), (35786, period_min(R_E + 35786))]
assert abs(SHEET[0][1] - 99) < 1 and abs(SHEET[2][1] - SIDEREAL_DAY_MIN) < 1


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def johnson_cameo(scale=0.85):
    """A plain profile with hair gathered at the back: stylised, not a likeness."""
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)                     # no moustache
    sil = c[2]
    bun = Circle(radius=0.3 * scale, fill_color=INK, fill_opacity=1, stroke_width=0)
    bun.move_to(sil.get_center() + np.array([-0.5, 0.45, 0]) * scale)
    wave = Circle(radius=0.42 * scale, fill_color=INK, fill_opacity=1, stroke_width=0)
    wave.move_to(sil.get_center() + np.array([-0.1, 0.78, 0]) * scale)
    c.add(bun, wave)
    return c


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


def earth(r=1.0, center=ORIGIN):
    disc = Circle(radius=r, fill_color="#c9d3c0", fill_opacity=1, stroke_color=INK, stroke_width=2).move_to(center)
    lines = VGroup(*[Ellipse(width=2 * r * np.cos(l), height=0.18 * r * np.cos(l), stroke_color=SEPIA,
                             stroke_width=0.8, stroke_opacity=0.6).move_to(center + UP * r * np.sin(l))
                     for l in np.radians([-60, -30, 0, 30, 60])])
    mer = VGroup(*[Ellipse(width=2 * r * abs(np.sin(m)), height=2 * r, stroke_color=SEPIA, stroke_width=0.8,
                           stroke_opacity=0.6).move_to(center) for m in np.radians([30, 60, 90])])
    return VGroup(disc, lines, mer)


def capsule(s=0.35, color=INK):
    """A cone-shaped capsule, stylised."""
    body = Polygon(P(-0.5, -0.35), P(0.5, -0.35), P(0.22, 0.45), P(-0.22, 0.45), stroke_color=color,
                   stroke_width=2, fill_color=PAPER_DARK, fill_opacity=1)
    neck = Rectangle(width=0.22, height=0.25, stroke_color=color, stroke_width=2, fill_color="#bba57d",
                     fill_opacity=1).next_to(body, UP, buff=0)
    shield = Line(P(-0.52, -0.38), P(0.52, -0.38), color=SEPIA, stroke_width=5)
    return VGroup(body, neck, shield).scale(s)


def computer_cabinet():
    """An early electronic computer: cabinets with tape reels (stylised)."""
    g = VGroup()
    for k in range(3):
        cab = Rectangle(width=0.95, height=2.0, stroke_color=INK, stroke_width=2, fill_color="#d8cdb4",
                        fill_opacity=1).move_to(P(-1.05 + 1.05 * k, 0))
        reels = VGroup(*[VGroup(Circle(radius=0.22, stroke_color=INK, stroke_width=1.6),
                                Dot(radius=0.04, color=INK)).move_to(cab.get_center() + UP * 0.45 + RIGHT * dx)
                         for dx in (-0.22, 0.22)]) if k != 1 else \
            VGroup(*[Dot(cab.get_center() + P(-0.3 + 0.15 * (i % 5), 0.6 - 0.15 * (i // 5)), radius=0.035,
                         color=RED_INK if (i * 7) % 3 == 0 else INK) for i in range(20)])
        g.add(cab, reels)
    return g


def calculator():
    """A desktop mechanical calculating machine (stylised): keyboard, result register, crank."""
    base = Polygon(P(-1.3, -0.6), P(1.3, -0.6), P(1.1, 0.35), P(-1.1, 0.35), stroke_color=INK, stroke_width=2,
                   fill_color="#cbbd9c", fill_opacity=1)
    keys = VGroup(*[Circle(radius=0.055, stroke_color=INK, stroke_width=1, fill_color=PAPER, fill_opacity=1)
                    .move_to(P(-0.85 + 0.19 * c, -0.45 + 0.13 * r)) for c in range(10) for r in range(5)])
    reg = Rectangle(width=2.0, height=0.22, stroke_color=INK, stroke_width=1.5, fill_color=PAPER,
                    fill_opacity=1).move_to(P(0, 0.52))
    crank = VGroup(Line(P(1.3, -0.1), P(1.6, 0.2), color=INK, stroke_width=3),
                   Circle(radius=0.07, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(1.6, 0.2)))
    return VGroup(base, keys, reg, crank)


def ring_dot(color=RED_INK, r=0.08):
    return Dot(radius=r, color=color)


class JohnsonOrbits(NarratedScene):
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
        title = serif("Katherine Johnson’s Orbit Check", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("the rule that times every orbit", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Margot Lee Shetterly, Hidden Figures (2016)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Katherine Johnson's orbit check.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= hook: February 1962 =================
        place = ink_card(VGroup(spaced("February 1962", 16, SEPIA), serif("Cape Canaveral, Florida", 26, INK))
                         .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(-3.9, 2.6))
        pad_g = VGroup(Rectangle(width=0.36, height=3.0, stroke_color=INK, stroke_width=2, fill_color="#f7efdc",
                                 fill_opacity=1).move_to(P(-4.2, -0.9)))
        cap0 = capsule(0.5).next_to(pad_g[0], UP, buff=0)
        tower = VGroup(Line(P(-3.6, -2.4), P(-3.6, 1.0), color=SEPIA, stroke_width=3),
                       *[Line(P(-3.6, y), P(-4.0, y), color=SEPIA, stroke_width=1.5) for y in (-1.6, -0.6, 0.4)])
        ground = Line(P(-6.2, -2.4), P(-1.8, -2.4), color=INK, stroke_width=2)
        sty = note("stylised", 13).move_to(P(-4.0, -2.65))
        line("In February 1962, John Glenn was about to become the first American to orbit the Earth.",
             FadeIn(place, shift=DOWN * 0.1), FadeIn(ground), FadeIn(pad_g), FadeIn(cap0), FadeIn(tower), FadeIn(sty),
             run_time=1.2)
        done()
        comp = computer_cabinet().scale(0.9).move_to(P(2.6, 0.7))
        comp_l = note("an electronic computer (stylised)", 15, INK).next_to(comp, DOWN, buff=0.15)
        eqs = MathTex(r"\ddot{\mathbf r} = -\frac{GM}{r^3}\,\mathbf r", font_size=34, color=SEPIA) \
            .next_to(comp, UP, buff=0.3)
        line("The equations for his flight had been programmed into an electronic computer.", FadeIn(comp),
             FadeIn(comp_l), Write(eqs), run_time=1.2)
        done()
        line("Before he flew, Glenn asked for one more check.", Indicate(cap0, color=RED_INK), run_time=0.8)
        done()
        calc = calculator().scale(0.85).move_to(P(2.6, -1.3))
        kj = johnson_cameo(0.5).move_to(P(5.6, -1.0))
        kj_l = note("silhouette stylised", 12).next_to(kj, DOWN, buff=0.08)
        line("He wanted a mathematician named Katherine Johnson to run the same numbers, by hand, on her desktop "
             "calculating machine.", comp.animate.scale(0.7).move_to(P(2.6, 1.3)), FadeOut(comp_l),
             eqs.animate.scale(0.8).move_to(P(2.6, 2.65)), FadeIn(calc, shift=UP * 0.1), FadeIn(kj), FadeIn(kj_l),
             run_time=1.2)
        self.play(Rotate(calc[3], -TAU, about_point=calc[3][0].get_start()), run_time=1.2)
        done()
        quote = ink_card(VGroup(serif("“If she says they’re good,", 30, INK),
                                serif("then I’m ready to go.”", 30, INK),
                                note("John Glenn, as Katherine Johnson remembered it", 16)).arrange(DOWN, buff=0.1),
                         pad=0.3).move_to(P(0, 0.2)).set_z_index(5)
        line("As Katherine Johnson remembered it, Glenn told them this.", FadeIn(quote, shift=UP * 0.1), run_time=0.9)
        done()
        line("If she says they're good, then I'm ready to go.", Indicate(quote[2][:2], color=RED_INK,
                                                                         scale_factor=1.03), run_time=1.0)
        done()
        line("So who was she? And what do the numbers of an orbit actually tell you?", run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(place, pad_g, cap0, tower, ground, sty, comp, eqs, calc, kj, kj_l, quote)),
                  run_time=0.9)

        # ================= who she was =================
        kj = johnson_cameo(0.85).move_to(P(-4.6, 0.6))
        kj_l = VGroup(serif("Katherine Johnson", 24, INK, bold=True), note("1918 to 2020", 15, INK),
                      note("silhouette stylised", 12)).arrange(DOWN, buff=0.04).next_to(kj, DOWN, buff=0.12)
        tl = Line(P(-2.2, -1.9), P(6.2, -1.9), color=SEPIA, stroke_width=2)
        ticks = {}
        for yr, x in ((1918, -1.8), (1937, 0.2), (1953, 2.4), (1960, 4.4), (1962, 5.8)):
            ticks[yr] = VGroup(Line(P(x, -1.98), P(x, -1.82), color=SEPIA, stroke_width=2),
                               serif(str(yr), 17, SEPIA).move_to(P(x, -2.25)))
        line("Katherine Johnson was born in 1918, in White Sulphur Springs, West Virginia.", FadeIn(kj), FadeIn(kj_l),
             Create(tl), FadeIn(ticks[1918]), run_time=1.0)
        born = note("born in White Sulphur Springs, West Virginia", 17, INK).move_to(P(1.6, 2.9))
        self.play(FadeIn(born), run_time=0.6)
        done()
        early = note("by 13: at the high school on the campus of West Virginia State College", 17, INK) \
            .next_to(born, DOWN, buff=0.18)
        line("By the age of thirteen, she was attending the high school on the campus of West Virginia State "
             "College.", FadeIn(early), run_time=0.9)
        done()
        grad = note("1937: graduates with highest honors, in mathematics and French", 17, INK) \
            .next_to(early, DOWN, buff=0.18)
        line("She graduated from that college in 1937, with highest honors, in mathematics and French.",
             FadeIn(grad), FadeIn(ticks[1937]), run_time=0.9)
        done()
        line("In 1953, she went to work at the Langley laboratory in Virginia.", FadeIn(ticks[1953]),
             FadeOut(VGroup(born, early, grad)), run_time=0.9)
        lab = ink_card(VGroup(spaced("1953", 15, SEPIA), serif("Langley laboratory, Virginia", 26, INK),
                              note("run by NACA, the agency that later became NASA", 16, INK)).arrange(DOWN, buff=0.07),
                       pad=0.25).move_to(P(1.8, 2.3))
        self.play(FadeIn(lab, shift=DOWN * 0.1), run_time=0.7)
        done()
        line("It was run by NACA, the agency that later became NASA.", Indicate(lab[2][2], color=RED_INK,
                                                                             scale_factor=1.04), run_time=0.8)
        done()
        line("In those days, a computer was a person, someone whose job was to do the calculations.",
             lab.animate.shift(UP * 0.2), run_time=0.8)
        desks = VGroup()
        for k in range(6):
            d = VGroup(Rectangle(width=0.8, height=0.1, fill_color=SEPIA, fill_opacity=1, stroke_width=0),
                       Rectangle(width=0.4, height=0.18, fill_color="#cbbd9c", fill_opacity=1, stroke_color=INK,
                                 stroke_width=1).shift(UP * 0.14),
                       Circle(radius=0.11, fill_color=INK, fill_opacity=1, stroke_width=0).shift(UP * 0.5 + LEFT * 0.2),
                       Polygon(P(-0.38, 0.0), P(-0.02, 0.0), P(-0.08, 0.38), P(-0.32, 0.38), fill_color=INK,
                               fill_opacity=1, stroke_width=0))
            desks.add(d.move_to(P(-0.4 + 1.25 * (k % 3), -0.1 - 0.85 * (k // 3))))
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.05) for d in desks], lag_ratio=0.12), run_time=1.2)
        done()
        wac = note("West Area Computing · an all-Black section, led by Dorothy Vaughan", 17, RED_INK) \
            .move_to(P(1.9, 0.95))
        line("She began in the West Area Computing section, an all-Black group in a segregated laboratory, led by "
             "Dorothy Vaughan.", FadeIn(wac), run_time=0.9)
        done()
        frd = note("two weeks later: sent to the Flight Research Division", 17, INK).move_to(P(1.9, 0.55))
        line("Just two weeks in, Vaughan sent her to the Flight Research Division. She stayed there.",
             FadeIn(frd), desks[2].animate.shift(RIGHT * 2.2).set_color(RED_INK), run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(lab, desks, wac, frd)), run_time=0.8)
        rep_txt = VGroup(spaced("NASA TN D-233 · 1960", 13, SEPIA),
                         serif("Determination of Azimuth Angle", 20, INK, bold=True),
                         serif("at Burnout for Placing a Satellite", 20, INK, bold=True),
                         serif("Over a Selected Earth Position", 20, INK, bold=True),
                         note("T. H. Skopinski and Katherine G. Johnson", 16, RED_INK)).arrange(DOWN, buff=0.12)
        rep = VGroup(Rectangle(width=rep_txt.width + 0.9, height=rep_txt.height + 0.8, stroke_color=INK,
                               stroke_width=2.2, fill_color="#f7efdc", fill_opacity=1), rep_txt).move_to(P(1.9, 0.75))
        rep[1].move_to(rep[0])                 # the text sits inside the page with a margin all round
        line("In 1960, she and the engineer Ted Skopinski wrote a report on how to launch a satellite so that it "
             "passes over a chosen place on Earth.", FadeIn(rep, shift=UP * 0.1), FadeIn(ticks[1960]), run_time=1.0)
        done()
        first = note("the first time a woman in her division was credited as an author", 17, RED_INK) \
            .next_to(rep, DOWN, buff=0.2)
        line("It was the first time a woman in her division had been credited as an author of a research report.",
             Indicate(rep[1][4], color=RED_INK), FadeIn(first), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(kj, kj_l, tl, *ticks.values(), rep, first)), run_time=0.9)

        # ================= the puzzle =================
        E = earth(1.5, P(-2.6, -0.3))
        orb = Ellipse(width=4.4, height=3.9, stroke_color=SEPIA, stroke_width=2).move_to(P(-2.6, -0.3))
        cap = capsule(0.22).move_to(orb.point_from_proportion(0.0))
        line("Here is the kind of puzzle she worked on. A capsule is fired into space.", FadeIn(E), Create(orb),
             FadeIn(cap), run_time=1.2)
        done()
        q1 = serif("Where will it be in an hour?", 30, INK, bold=True).move_to(P(3.2, 1.0))
        q2 = serif("Where will it come down?", 30, RED_INK, bold=True).move_to(P(3.2, 0.0))
        line("Where will it be in an hour? And where will it come down?", FadeIn(q1), MoveAlongPath(
            cap, orb.get_subcurve(0, 0.68)), run_time=2.0)
        self.play(FadeIn(q2), run_time=0.5)
        done()
        line("To answer that, you first need to know why it stays up at all.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(q1, q2)), run_time=0.6)

        # obvious answer: beyond gravity
        g_l = VGroup(note("strength of gravity", 18, INK))
        bar_axis = Line(P(1.2, -1.9), P(6.0, -1.9), color=INK, stroke_width=2)
        b1 = Rectangle(width=1.1, height=3.2, fill_color=SEPIA, fill_opacity=0.7, stroke_color=INK,
                       stroke_width=1.5).move_to(P(2.4, -1.9 + 1.6))
        b2 = Rectangle(width=1.1, height=3.2 * G_RATIO, fill_color=RED_INK, fill_opacity=0.7, stroke_color=INK,
                       stroke_width=1.5).move_to(P(4.6, -1.9 + 1.6 * G_RATIO))
        l1 = note("on the ground", 16, INK).next_to(b1, DOWN, buff=0.3)
        l2 = note("at Glenn’s height", 16, INK).next_to(b2, DOWN, buff=0.3)
        pct = serif(f"{G_RATIO * 100:.0f}%", 26, RED_INK, bold=True).next_to(b2, UP, buff=0.1)
        g_l.next_to(VGroup(b1, b2), UP, buff=0.6)
        line("You might think a spacecraft stays up because it is beyond the pull of gravity.", run_time=0.8)
        done()
        line("It isn't. At Glenn's height, gravity was still more than nine tenths as strong as on the ground.",
             FadeIn(bar_axis), GrowFromEdge(b1, DOWN), FadeIn(l1), FadeIn(g_l), run_time=1.0)
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), FadeIn(pct), run_time=1.0)
        done()
        line("So why doesn't it fall?", run_time=0.7)
        done()
        self.wait(0.4)
        line("It does fall.", Indicate(cap, color=RED_INK), run_time=0.7)
        done()
        line("It just never lands.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(E, orb, cap, bar_axis, b1, b2, l1, l2, pct, g_l)), run_time=0.8)

        # ================= the cannonball picture (computed) =================
        C = P(0, -0.45)
        Rs = 1.35
        r0 = Rs + 0.65                       # top of an (exaggerated) tower
        E2 = earth(Rs, C)
        twr = Polygon(C + UP * Rs + LEFT * 0.08, C + UP * Rs + RIGHT * 0.08, C + UP * r0 + RIGHT * 0.05,
                      C + UP * r0 + LEFT * 0.05, fill_color=SEPIA, fill_opacity=1, stroke_color=INK, stroke_width=1.2)
        tw_l = note("an impossibly tall tower: a thought experiment", 15).move_to(P(4.0, 3.2))

        def throw(v):
            mu = r0                                       # circular speed at r0 equals 1
            pos = np.array([0.0, r0])
            vel = np.array([v, 0.0])
            pts = [pos.copy()]
            dt = 0.004
            ang = 0.0
            for _ in range(20000):
                r = np.linalg.norm(pos)
                acc = -mu * pos / r ** 3
                vel = vel + acc * dt
                pos = pos + vel * dt
                pts.append(pos.copy())
                ang = np.arctan2(pos[0], pos[1]) % TAU
                if np.linalg.norm(pos) < Rs or (len(pts) > 200 and np.linalg.norm(pts[-1] - pts[0]) < 0.02):
                    break
                if len(pts) > 200 and abs(ang) < 0.01:
                    break
            return [C + P(p[0], p[1]) for p in pts[::6]] + [C + P(pts[-1][0], pts[-1][1])]

        line("Imagine throwing a ball sideways from the top of a very tall tower.", FadeIn(E2), FadeIn(twr),
             FadeIn(tw_l), run_time=0.9)
        done()
        paths = []
        for v in (0.45, 0.75):
            pts = throw(v)
            pth = VMobject(stroke_color=SEPIA, stroke_width=2.5).set_points_smoothly(pts)
            ball = ring_dot(RED_INK, 0.07).move_to(pts[0])
            if v == 0.45:
                line("Throw it faster, and it lands further away.", run_time=0.3)
            self.play(Create(pth), MoveAlongPath(ball, pth), run_time=1.6, rate_func=linear)
            self.play(FadeOut(ball), run_time=0.2)
            paths.append(pth)
        done()
        line("But the Earth is round. Throw it fast enough, and the ground curves away beneath the ball, as fast as the "
             "ball falls towards it.", run_time=0.6)
        pts = throw(1.0)
        circ = VMobject(stroke_color=RED_INK, stroke_width=3).set_points_smoothly(pts)
        ball = ring_dot(RED_INK, 0.08).move_to(pts[0])
        self.play(Create(circ), MoveAlongPath(ball, circ), run_time=max(3.0, rest() - 0.2), rate_func=linear)
        done()
        orb_l = serif("an orbit", 28, RED_INK, bold=True).move_to(C + P(3.4, 2.0))
        line("It falls all the way around, again and again. That is an orbit.", FadeIn(orb_l),
             MoveAlongPath(ball, circ), run_time=3.0, rate_func=linear)
        done()
        model_l = note("paths computed with gravity alone; tower and speeds not to scale", 14).move_to(P(-3.9, 3.2))
        self.play(FadeIn(model_l), run_time=0.4)
        self.play(clear(), FadeOut(VGroup(E2, twr, tw_l, *paths, circ, ball, orb_l, model_l)), run_time=0.8)

        # ================= how fast? =================
        C3 = P(-3.3, -0.4)
        E3 = earth(1.2, C3)
        r3 = 2.4
        ring = Circle(radius=r3, stroke_color=SEPIA, stroke_width=2).move_to(C3)
        sat = ring_dot(RED_INK, 0.09).move_to(C3 + UP * r3)
        vel = Arrow(sat.get_center(), sat.get_center() + RIGHT * 1.5, buff=0, color=INK, stroke_width=5,
                    tip_length=0.18)
        grav = Arrow(sat.get_center(), sat.get_center() + DOWN * 1.0, buff=0, color=RED_INK, stroke_width=5,
                     tip_length=0.18)
        vl = MathTex("v", font_size=36, color=INK).next_to(vel.get_end(), UP, buff=0.1)
        rl = DashedLine(C3, sat.get_center(), color=FADED, stroke_width=2)
        rlab = MathTex("r", font_size=36, color=FADED).next_to(rl, LEFT, buff=0.1)
        line("How fast is fast enough? Picture the satellite on a circle, a distance r from the centre of the Earth.",
             FadeIn(E3), Create(ring), FadeIn(sat), Create(rl), FadeIn(rlab), run_time=1.0)
        self.play(GrowArrow(vel), FadeIn(vl), run_time=0.6)
        done()
        eq1a = VGroup(note("pull of gravity", 18, RED_INK), MathTex(r"\frac{GM}{r^2}", font_size=46, color=RED_INK)) \
            .arrange(DOWN, buff=0.12).move_to(P(1.3, 2.1))
        eq1b = VGroup(VGroup(note("pull needed to bend", 18, INK), note("the path into a circle", 18, INK))
                      .arrange(DOWN, buff=0.04),
                      MathTex(r"\frac{v^2}{r}", font_size=46, color=INK)).arrange(DOWN, buff=0.12).move_to(P(4.5, 2.0))
        line("Gravity pulls it towards the centre. It gets weaker with distance, falling with the square of r.",
             GrowArrow(grav), FadeIn(eq1a), run_time=1.0)
        done()
        line("To bend a straight path into a circle, you need a pull that grows with the square of the speed.",
             FadeIn(eq1b), run_time=0.9)
        done()
        eq2 = MathTex(r"\frac{v^2}{r}", "=", r"\frac{GM}{r^2}", font_size=50, color=INK).move_to(P(3.0, 0.4))
        eq2[2].set_color(RED_INK)
        eq3 = MathTex("v", "=", r"\sqrt{\frac{GM}{r}}", font_size=50, color=INK).move_to(P(3.0, -1.2))
        line("In an orbit, the two are exactly equal. That fixes the speed.", TransformFromCopy(eq1b[1], eq2[0]),
             TransformFromCopy(eq1a[1], eq2[2]), FadeIn(eq2[1]), run_time=1.2)
        self.play(Write(eq3), run_time=1.0)
        done()
        spd = note("Glenn’s capsule: about 17,500 miles an hour (NASA: 17,544)", 17, RED_INK).move_to(P(3.0, -2.4))
        line("Low above the Earth, it comes to about seventeen and a half thousand miles an hour. Nearly eight "
             "kilometres every second.", FadeIn(spd), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(eq1a, eq1b, eq2, spd, grav)), eq3.animate.move_to(P(3.0, 2.3)),
                  run_time=0.8)

        # ================= the period =================
        eq4 = MathTex("T", "=", r"\frac{2\pi r}{v}", font_size=50, color=INK).move_to(P(3.0, 0.8))
        lap_l = note("time for one lap = distance around ÷ speed", 18, INK).next_to(eq4, DOWN, buff=0.25)
        line("Now the time for one lap. It is the distance around the circle, divided by the speed.", Write(eq4),
             FadeIn(lap_l), Rotate(sat, -TAU, about_point=C3), Rotate(vel, -TAU, about_point=C3),
             Rotate(vl, -TAU, about_point=C3), run_time=2.0)
        done()
        eq5 = MathTex("T", "=", r"2\pi\sqrt{\frac{r^3}{GM}}", font_size=56, color=RED_INK).move_to(P(3.0, -1.55))
        box5 = SurroundingRectangle(eq5, color=RED_INK, buff=0.18, stroke_width=2)
        line("Put in the speed, and the time for one lap depends on just one thing, the size of the orbit.",
             Write(eq5), run_time=1.2)
        self.play(Create(box5), run_time=0.6)
        done()
        line("Higher up, the satellite has further to go, and it also moves more slowly.",
             Indicate(eq4[2], color=RED_INK), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(eq3, eq4, lap_l, E3, ring, sat, vel, vl, rl, rlab)),
                  VGroup(eq5, box5).animate.scale(0.8).move_to(P(4.3, 2.6)), run_time=0.8)

        # double the orbit: the two laps, timed by the rule
        C4 = P(-2.2, -0.3)
        E4 = earth(0.7, C4)
        rin, rout = 1.25, 2.5
        ci = Circle(radius=rin, stroke_color=SEPIA, stroke_width=2).move_to(C4)
        co = Circle(radius=rout, stroke_color=SEPIA, stroke_width=2).move_to(C4)
        t = ValueTracker(0.0)
        T_IN = 2.4
        T_OUT = T_IN * (rout / rin) ** 1.5
        di = always_redraw(lambda: ring_dot(INK, 0.09).move_to(
            C4 + rin * P(np.sin(TAU * t.get_value() / T_IN), np.cos(TAU * t.get_value() / T_IN))))
        do = always_redraw(lambda: ring_dot(RED_INK, 0.1).move_to(
            C4 + rout * P(np.sin(TAU * t.get_value() / T_OUT), np.cos(TAU * t.get_value() / T_OUT))))
        cnt = always_redraw(lambda: VGroup(
            note(f"inner orbit: {t.get_value() / T_IN:.1f} laps", 19, INK),
            note(f"twice as big: {t.get_value() / T_OUT:.1f} laps", 19, RED_INK)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
            .move_to(P(3.9, 0.6)))
        line("Here is what that means. Make the orbit twice as big, and one lap takes nearly three times as long.",
             FadeIn(E4), Create(ci), Create(co), FadeIn(di), FadeIn(do), FadeIn(cnt), run_time=0.9)
        self.play(t.animate.set_value(T_OUT), run_time=T_OUT, rate_func=linear)
        done()
        ratio = MathTex(r"2^{3/2} \approx 2.83", font_size=40, color=RED_INK).move_to(P(3.9, -0.8))
        line("That is two, raised to the power of one and a half.", FadeIn(ratio), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(E4, ci, co, di, do, cnt, ratio)), run_time=0.8)
        self.remove(di, do, cnt)

        # ================= Kepler and Newton =================
        kep = ink_card(VGroup(spaced("1619", 15, SEPIA), serif("Johannes Kepler", 26, INK, bold=True),
                              note("Harmonices Mundi", 16, INK)).arrange(DOWN, buff=0.06), pad=0.25).move_to(P(-3.8, 1.4))
        law = MathTex(r"T^2 \propto a^3", font_size=60, color=INK).move_to(P(-3.8, -0.5))
        law_l = note("the square of the period goes with the cube of the orbit’s size", 17, INK) \
            .next_to(law, DOWN, buff=0.25)
        line("Johannes Kepler found this rule for the planets in 1619, long before anyone could explain it.",
             FadeIn(kep, shift=DOWN * 0.1), run_time=0.9)
        done()
        line("The square of the time for one lap goes up with the cube of the orbit's size.", Write(law),
             FadeIn(law_l), run_time=1.2)
        done()
        newt = ink_card(VGroup(serif("Isaac Newton", 26, INK, bold=True), note("theory of gravity", 16, INK))
                        .arrange(DOWN, buff=0.06), pad=0.25).move_to(P(1.8, 1.4))
        line("Kepler's laws helped Isaac Newton build his theory of gravity, and that theory gives the formula we "
             "just built.", FadeIn(newt, shift=DOWN * 0.1), Indicate(eq5, color=RED_INK), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(kep, law, law_l, newt)), run_time=0.8)

        # ================= ellipses =================
        C5 = P(-1.2, -0.2)
        E5 = earth(0.5, C5)
        a5, b5 = 3.0, 2.4
        c5 = np.sqrt(a5 ** 2 - b5 ** 2)
        ell = Ellipse(width=2 * a5, height=2 * b5, stroke_color=RED_INK, stroke_width=2.5).move_to(C5 + RIGHT * c5)
        lo = C5 + LEFT * (a5 - c5)
        hi = C5 + RIGHT * (a5 + c5)
        d_lo = DoubleArrow(C5, lo, buff=0, color=INK, stroke_width=2.5, tip_length=0.14)
        d_hi = DoubleArrow(C5, hi, buff=0, color=INK, stroke_width=2.5, tip_length=0.14).shift(DOWN * 0.0)
        lo_l = note("lowest", 17, INK).next_to(lo, LEFT, buff=0.15)
        hi_l = note("highest", 17, INK).next_to(hi, RIGHT, buff=0.15)
        line("Real orbits are usually not circles, but ellipses.", FadeIn(E5), Create(ell), run_time=1.2)
        done()
        line("Then the size that counts is the average of the lowest and the highest distances, both measured from "
             "the centre of the Earth.", GrowFromPoint(d_lo, C5), GrowFromPoint(d_hi, C5), FadeIn(lo_l), FadeIn(hi_l),
             run_time=1.2)
        semi = MathTex(r"a = \frac{\text{lowest} + \text{highest}}{2}", font_size=40, color=RED_INK) \
            .move_to(P(-1.2, 2.9))
        self.play(Write(semi), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(E5, ell, d_lo, d_hi, lo_l, hi_l, semi)), run_time=0.8)

        # ================= test it on Glenn's flight =================
        tab = VGroup(
            VGroup(note("lowest point", 20, INK), serif("100 miles up", 22, INK)),
            VGroup(note("highest point", 20, INK), serif("162 miles up", 22, INK)),
            VGroup(note("Earth’s radius", 20, INK), serif("6,371 km", 22, INK)),
            VGroup(note("average distance from the centre", 20, INK), serif(f"{F7_A:,.0f} km", 22, RED_INK, bold=True)),
        )
        for row in tab:
            row.arrange(RIGHT, buff=0.4)
        tab.arrange(DOWN, buff=0.22, aligned_edge=RIGHT).move_to(P(-2.4, 1.0))
        src = note("Friendship 7 altitude, NASA: 162.2 × 100 statute miles", 14).next_to(tab, DOWN, buff=0.25)
        line("Let's test it on Glenn's flight. His capsule's lowest point was about a hundred miles up.",
             FadeIn(tab[0]), FadeIn(src), run_time=0.9)
        done()
        line("Its highest was about a hundred and sixty-two miles.", FadeIn(tab[1]), run_time=0.8)
        done()
        line("Add the Earth's radius, and take the average. That is about six thousand five hundred and eighty "
             "kilometres from the centre.", FadeIn(tab[2]), run_time=0.8)
        self.play(FadeIn(tab[3]), run_time=0.7)
        done()
        calc_eq = MathTex(r"T = 2\pi\sqrt{\frac{(" + f"{F7_A:,.0f}".replace(",", "{,}") + r"\ \text{km})^3}{398{,}600\ "
                          r"\text{km}^3/\text{s}^2}}", font_size=36, color=INK).move_to(P(3.4, 0.7))
        res = serif(f"≈ {F7_T:.1f} minutes", 30, RED_INK, bold=True).next_to(calc_eq, DOWN, buff=0.3)
        line("Put that into the formula, and one lap comes out at just over eighty-eight and a half minutes.",
             Write(calc_eq), run_time=1.2)
        self.play(FadeIn(res), run_time=0.6)
        done()
        rec = ink_card(VGroup(note("NASA’s record of the flight", 17, INK), serif("period: 88 minutes, 29 seconds", 26,
                                                                                  INK, bold=True))
                       .arrange(DOWN, buff=0.08), pad=0.22).move_to(P(3.4, -1.6))
        line("NASA's record of the flight gives eighty-eight minutes and twenty-nine seconds.",
             FadeIn(rec, shift=UP * 0.1), run_time=0.9)
        done()
        line("A rule found from the planets, checked against a spacecraft, to within a few seconds.",
             Indicate(res, color=RED_INK), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(tab, src, calc_eq, res, rec)), run_time=0.8)

        # ================= one straight line: real orbits =================
        ax = Axes(x_range=[3.7, 5.8, 0.5], y_range=[1.8, 4.8, 0.5], x_length=7.2, y_length=4.6, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(-1.6, 0.25))
        xl = note("size of the orbit (km, from Earth’s centre), logarithmic scale", 15, INK) \
            .next_to(ax.x_axis, DOWN, buff=0.42)
        xt = VGroup(*[note(t_, 14, FADED).next_to(ax.c2p(np.log10(v_), 1.8), DOWN, buff=0.06)
                      for v_, t_ in ((10000, "10,000"), (100000, "100,000"))])
        yt = VGroup(*[note(t_, 14, FADED).next_to(ax.c2p(3.7, np.log10(v_)), LEFT, buff=0.06)
                      for v_, t_ in ((100, "100 min"), (1440, "1 day"), (14400, "10 days"))])
        yl = note("time for one lap, logarithmic scale", 15, INK).rotate(PI / 2).next_to(yt, LEFT, buff=0.15)
        rule = ax.plot(lambda lx: np.log10(period_min(10 ** lx)), x_range=[3.75, 5.75], color=RED_INK,
                       stroke_width=2.5)
        rule_l = MathTex(r"T = 2\pi\sqrt{a^3/GM}", font_size=30, color=RED_INK).move_to(ax.c2p(4.35, 4.2))
        line("Now let's try the same rule on some very different orbits.", Create(ax), FadeIn(xl), FadeIn(yl),
             FadeIn(xt), FadeIn(yt), run_time=1.2)
        done()
        dots, labs = VGroup(), VGroup()
        offs = [P(-0.1, 0.62), P(0.1, 0.06), P(0.1, -0.1), P(0.1, -0.1), P(0.1, -0.1)]
        for (nm, a_, t_, lab_), off in zip(ORBITS, offs):
            d = Dot(ax.c2p(np.log10(a_), np.log10(t_)), radius=0.08, color=INK)
            l_ = VGroup(note(nm, 15, INK), note(lab_, 14, SEPIA)).arrange(DOWN, buff=0.02, aligned_edge=LEFT)
            l_.next_to(d, RIGHT, buff=0.12).shift(off)
            l_ = VGroup(BackgroundRectangle(l_, color=PAPER, fill_opacity=0.92, buff=0.05), l_).set_z_index(3)
            dots.add(d)
            labs.add(l_)
        side = VGroup(note("measured periods (dots):", 15, INK),
                      note("Glenn: NASA · Aqua and weather satellite:", 13, FADED),
                      note("NASA orbits catalog · GPS: GPS.gov · Moon: NSSDC", 13, FADED),
                      note("red line: the formula", 15, RED_INK)).arrange(DOWN, buff=0.05, aligned_edge=LEFT) \
            .move_to(P(4.4, -1.25))
        line("Glenn's capsule. An Earth-watching satellite seven hundred and five kilometres up takes about "
             "ninety-nine minutes.", FadeIn(dots[0]), FadeIn(labs[0]), run_time=0.8)
        self.play(FadeIn(dots[1]), FadeIn(labs[1]), FadeIn(side), run_time=0.6)
        done()
        line("The GPS satellites circle the Earth twice a day.", FadeIn(dots[2]), FadeIn(labs[2]), run_time=0.8)
        done()
        line("Weather satellites far out, about thirty-six thousand kilometres up, take almost exactly a day.",
             FadeIn(dots[3]), FadeIn(labs[3]), run_time=0.8)
        done()
        line("And the Moon takes about twenty-seven days.", FadeIn(dots[4]), FadeIn(labs[4]), run_time=0.8)
        done()
        line("On a scale like this, they all fall on one straight line. And that line is the formula.",
             Create(rule), FadeIn(rule_l), run_time=1.6)
        done()
        moon_n = note("the Moon sits a hair below the line: its own mass adds to Earth’s pull", 14, FADED) \
            .move_to(P(-1.6, 3.15))
        self.play(FadeIn(moon_n), run_time=0.5)
        self.wait(1.0)
        self.play(clear(), FadeOut(VGroup(ax, xl, yl, xt, yt, rule, rule_l, dots, labs, side, moon_n)),
                  eq5.animate.set_opacity(0), box5.animate.set_opacity(0), run_time=0.8)
        self.remove(eq5, box5)

        # ================= the turning Earth (ground track, computed) =================
        mw, mh = 10.8, 4.4
        mc = P(0, 0.35)

        def mp(lon, lat):
            return mc + P(lon / 180 * mw / 2, lat / 90 * mh / 2)

        mapbox = Rectangle(width=mw, height=mh, stroke_color=INK, stroke_width=2, fill_color="#e6dcc3",
                           fill_opacity=1).move_to(mc)
        grid = VGroup(*[Line(mp(lo_, -90), mp(lo_, 90), color=SEPIA, stroke_width=0.8, stroke_opacity=0.5)
                        for lo_ in range(-150, 180, 30)],
                      *[Line(mp(-180, la), mp(180, la), color=SEPIA, stroke_width=0.8, stroke_opacity=0.5)
                        for la in (-60, -30, 0, 30, 60)])
        eqt = note("equator", 13, SEPIA).next_to(mp(180, 0), LEFT, buff=0.08).shift(DOWN * 0.14)
        cape = Dot(mp(-80.6, 28.5), radius=0.07, color=INK)
        cape_l = note("Cape Canaveral", 14, INK).next_to(cape, UP, buff=0.08)
        inc = np.radians(32.5)
        u0 = np.arcsin(np.sin(np.radians(28.5)) / np.sin(inc))
        we = 360 / SIDEREAL_DAY_MIN               # degrees per minute

        lam0 = np.degrees(np.arctan2(np.cos(inc) * np.sin(u0), np.cos(u0)))
        T7 = F7_T_NASA
        LAP_COL = [SEPIA, INK, RED_INK]

        def ground(tm):
            """Longitude and latitude (degrees) under the capsule tm minutes after it leaves the Cape (simplified)."""
            u = u0 + TAU * tm / T7
            lat = np.degrees(np.arcsin(np.sin(inc) * np.sin(u)))
            lon = np.degrees(np.arctan2(np.cos(inc) * np.sin(u), np.cos(u))) - lam0 - 80.6 - we * tm
            return (lon + 180) % 360 - 180, lat

        def track_upto(t_end):
            """The path flown so far, one colour per lap, split where it runs off the map's edge."""
            g = VGroup()
            for lap in range(3):
                a_, b_ = lap * T7, min((lap + 1) * T7, t_end)
                if b_ <= a_ + 0.05:
                    break
                pts, prev = [], None
                for tm in np.linspace(a_, b_, max(3, int(240 * (b_ - a_) / T7))):
                    lon, lat = ground(tm)
                    if prev is not None and abs(lon - prev) > 180:
                        if len(pts) > 1:
                            g.add(VMobject(stroke_color=LAP_COL[lap], stroke_width=3).set_points_as_corners(pts))
                        pts = []
                    pts.append(mp(lon, lat))
                    prev = lon
                if len(pts) > 1:
                    g.add(VMobject(stroke_color=LAP_COL[lap], stroke_width=3).set_points_as_corners(pts))
            return g

        tt = ValueTracker(0.0)
        path = always_redraw(lambda: track_upto(tt.get_value()))
        craft = always_redraw(lambda: Dot(mp(*ground(tt.get_value())), radius=0.08, color=RED_INK))
        lap_n = always_redraw(lambda: note(f"lap {min(3, int(tt.get_value() / T7) + 1)} of 3 · "
                                           f"{tt.get_value():.0f} minutes after launch (simplified)", 15, INK)
                              .move_to(P(-3.2, 2.95)))
        trk_l = note("simplified: circular orbit at 32.5° to the equator, Earth turning beneath; coastlines omitted",
                     14).move_to(P(0, -2.25))
        line("Now the part that made this work so hard. While the capsule goes around once, the Earth turns "
             "underneath it.", FadeIn(mapbox), FadeIn(grid), FadeIn(eqt), FadeIn(cape), FadeIn(cape_l),
             FadeIn(trk_l), run_time=1.0)
        self.add(path, craft, lap_n)
        self.play(tt.animate.set_value(T7), run_time=max(3.0, rest() - 0.1), rate_func=linear)
        done()
        shift_l = VGroup(serif(f"about {F7_SHIFT:.0f}° further west", 24, RED_INK, bold=True),
                         note("each lap: the Earth turns while the capsule circles", 15, INK)) \
            .arrange(DOWN, buff=0.05).move_to(P(3.2, 2.95))
        line("In each of Glenn's laps, the Earth turned by about twenty-two degrees. So every lap crossed the ground "
             "further west.", FadeIn(shift_l), run_time=0.8)
        self.play(tt.animate.set_value(3 * T7), run_time=max(4.0, rest() - 0.1), rate_func=linear)
        done()
        # where each lap crosses the equator heading south (mid-map): computed, about 22 degrees apart
        nodes = [(PI + TAU * k - u0) / TAU * T7 for k in (0, 1, 2)]
        node_lons = [ground(tm)[0] for tm in nodes]
        assert all(abs((node_lons[k] - node_lons[k + 1]) - F7_SHIFT) < 0.5 for k in range(2))    # no wrap
        ticks = VGroup(*[Dot(mp(lo_, 0), radius=0.07, color=LAP_COL[k]) for k, lo_ in enumerate(node_lons)])
        gaps = VGroup(*[DoubleArrow(mp(node_lons[k + 1], 0) + DOWN * 0.3, mp(node_lons[k], 0) + DOWN * 0.3, buff=0,
                                    color=RED_INK, stroke_width=2.5, tip_length=0.12,
                                    max_tip_length_to_length_ratio=0.3) for k in range(2)])
        gap_l = VGroup(*[note("22°", 15, RED_INK).next_to(g_, DOWN, buff=0.05) for g_ in gaps])
        gap_l = VGroup(*[VGroup(BackgroundRectangle(l_, color="#e6dcc3", fill_opacity=1, buff=0.04), l_)
                         for l_ in gap_l]).set_z_index(4)
        line("Her 1960 report dealt with exactly this. It turned a position in orbit into latitude and longitude on "
             "a rotating Earth.", LaggedStart(*[FadeIn(t_, scale=1.6) for t_ in ticks], lag_ratio=0.3),
             run_time=1.2)
        self.play(*[GrowFromCenter(g_) for g_ in gaps], FadeIn(gap_l), run_time=1.0)
        done()
        steps = VGroup(*[Dot(mp(*ground(tm)), radius=0.045, color=INK) for tm in np.arange(2 * T7, 3 * T7, 4.0)])
        step_l = note("one dot every 4 minutes of flight", 15, INK).move_to(P(3.2, -1.65))
        line("To say where a capsule would be, and where it would come down, you had to follow it around a turning "
             "planet, one step at a time.", FadeIn(step_l), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d_, scale=2) for d_ in steps], lag_ratio=0.25),
                  run_time=max(2.0, rest() - 0.1))
        done()
        self.play(clear(), FadeOut(VGroup(mapbox, grid, eqt, cape, cape_l, trk_l, shift_l, path, craft, lap_n, ticks,
                                          gaps, gap_l, steps, step_l)), run_time=0.8)
        self.remove(path, craft, lap_n)

        # ================= Glenn flies =================
        calc2 = calculator().scale(0.9).move_to(P(-3.6, -0.6))
        sheet = VGroup(Rectangle(width=2.6, height=3.0, stroke_color=INK, stroke_width=1.6, fill_color="#f7efdc",
                                 fill_opacity=1),
                       *[Line(P(-1.1, 1.2 - 0.3 * k), P(1.1 - 0.5 * (k % 3) * 0.4, 1.2 - 0.3 * k), color=SEPIA,
                              stroke_width=1.4) for k in range(9)]).move_to(P(-3.6, 1.9)).scale(0.8)
        line("For Glenn's flight, she worked through the same equations as the computer, step by step, on her "
             "calculating machine.", FadeIn(calc2), FadeIn(sheet), run_time=1.0)
        self.play(Rotate(calc2[3], -TAU, about_point=calc2[3][0].get_start()),
                  LaggedStart(*[Create(l_) for l_ in sheet[1:]], lag_ratio=0.2), run_time=2.0)
        done()
        E6 = earth(1.1, P(2.6, 0.3))
        o6 = Circle(radius=1.75, stroke_color=SEPIA, stroke_width=2).move_to(P(2.6, 0.3))
        cap6 = capsule(0.18).move_to(o6.point_from_proportion(0.25))
        f7 = ink_card(VGroup(spaced("20 February 1962", 14, SEPIA), serif("Friendship 7", 24, INK, bold=True),
                             note("3 orbits · 4 hours 55 minutes", 16, INK)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(2.6, 2.85))
        line("On the twentieth of February, 1962, Glenn flew. He circled the Earth three times, in four hours and "
             "fifty-five minutes.", FadeIn(E6), Create(o6), FadeIn(cap6), FadeIn(f7, shift=DOWN * 0.1), run_time=1.0)
        self.play(Rotate(cap6, -3 * TAU, about_point=P(2.6, 0.3)), run_time=max(2.0, rest() - 0.2),
                  rate_func=linear)
        done()
        splash = note("came down about 800 miles southeast of Bermuda; picked up by the USS Noa", 16, INK) \
            .move_to(P(1.0, -2.4))
        line("He came down in the Atlantic, about eight hundred miles southeast of Bermuda, and a navy destroyer "
             "picked him up.", FadeIn(splash), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(calc2, sheet, E6, o6, cap6, f7, splash)), run_time=0.8)

        # ================= later life =================
        apollo = ink_card(VGroup(serif("Apollo", 26, INK, bold=True),
                                 note("helped synchronise the lunar module", 16, INK),
                                 note("with the command module in lunar orbit", 16, INK)).arrange(DOWN, buff=0.06),
                          pad=0.25).move_to(P(-3.9, 1.2))
        line("Her later calculations helped the Apollo lunar module meet up with the command module, in orbit around "
             "the Moon.", FadeIn(apollo, shift=UP * 0.1), run_time=0.9)
        done()
        reps = ink_card(VGroup(serif("more than 20", 26, INK, bold=True), note("research reports", 16, INK),
                               note("retired from NASA in 1986", 16, INK)).arrange(DOWN, buff=0.06), pad=0.25) \
            .move_to(P(0, 1.2))
        line("She wrote or co-wrote more than twenty research reports, and retired from NASA in 1986.",
             FadeIn(reps, shift=UP * 0.1), run_time=0.9)
        done()
        medal = VGroup(Circle(radius=0.5, fill_color="#c9a24a", fill_opacity=1, stroke_color=INK, stroke_width=2),
                       Star(5, outer_radius=0.3, fill_color=PAPER, fill_opacity=1, stroke_color=INK, stroke_width=1),
                       Polygon(P(-0.3, 0.45), P(-0.05, 0.45), P(-0.25, 1.3), P(-0.55, 1.3), fill_color=BLUE_INK,
                               fill_opacity=0.8, stroke_width=0),
                       Polygon(P(0.3, 0.45), P(0.05, 0.45), P(0.25, 1.3), P(0.55, 1.3), fill_color=BLUE_INK,
                               fill_opacity=0.8, stroke_width=0)).move_to(P(3.9, 1.5))
        medal_l = VGroup(note("Presidential Medal of Freedom", 16, INK), note("2015, aged 97", 16, INK)) \
            .arrange(DOWN, buff=0.04).next_to(medal, DOWN, buff=0.2)
        line("In 2015, at the age of ninety-seven, she was awarded the Presidential Medal of Freedom.",
             FadeIn(medal), FadeIn(medal_l), run_time=0.9)
        done()
        self.play(clear(), run_time=0.5)
        self.wait(0.6)
        kj3 = johnson_cameo(0.8).move_to(P(0, 0.7))
        yrs = note("1918 to 2020", 18, INK).next_to(kj3, DOWN, buff=0.2)
        self.play(FadeOut(VGroup(apollo, reps, medal, medal_l)), run_time=1.0)
        self.play(FadeIn(kj3), FadeIn(yrs), run_time=1.0)
        line("Katherine Johnson died in February 2020.", run_time=0.8)
        done()
        line("She was a hundred and one.", run_time=0.8)
        done()
        self.wait(1.6)
        self.play(clear(), FadeOut(VGroup(kj3, yrs)), run_time=1.0)

        # ================= today =================
        def panel(x, head, l1, l2, pic):
            pic.move_to(P(x, 1.35))
            txt = VGroup(serif(head, 24, INK, bold=True), note(l1, 15, INK), note(l2, 15, INK)) \
                .arrange(DOWN, buff=0.12).move_to(P(x, -0.55))
            return VGroup(pic, txt)

        e_s = earth(0.45)
        gps_pic = VGroup(e_s, Circle(radius=0.95, stroke_color=SEPIA, stroke_width=2),
                         Dot(P(0.95, 0), radius=0.07, color=RED_INK))
        geo_pic = VGroup(earth(0.45), Circle(radius=1.0, stroke_color=SEPIA, stroke_width=2),
                         Dot(P(0, 1.0), radius=0.07, color=RED_INK),
                         DashedLine(P(0, 0.45), P(0, 0.93), color=RED_INK, stroke_width=1.5))
        star_pic = VGroup(Dot(P(0, 0), radius=0.16, color=INK), Dot(P(0.95, 0), radius=0.1, color=RED_INK),
                          Circle(radius=0.95, stroke_color=SEPIA, stroke_width=2))
        p1 = panel(-4.3, "GPS", "about 20,200 km up", "each satellite circles twice a day", gps_pic)
        p2 = panel(0, "weather satellites", "about 36,000 km up: one lap a day,", "so they hang over one spot", geo_pic)
        p3 = panel(4.3, "astronomy", "Newton’s version of the rule weighs", "moons, stars and black holes", star_pic)
        line("The same rule is at work all around us today.", run_time=0.6)
        done()
        line("GPS satellites fly about twenty thousand two hundred kilometres up, so each one circles the Earth twice "
             "a day.", FadeIn(p1, shift=UP * 0.1), run_time=0.8)
        self.play(Rotate(gps_pic[2], TAU, about_point=gps_pic[0].get_center()), run_time=2.0)
        done()
        line("Weather satellites that seem to hang over one spot sit at the height where one lap takes a day, so they "
             "turn with the Earth.", FadeIn(p2, shift=UP * 0.1), run_time=0.8)
        self.play(Rotate(geo_pic, TAU, about_point=geo_pic[0].get_center()), run_time=2.4)
        done()
        line("And astronomers use Newton's version of the same rule to weigh moons, stars that orbit each other, and "
             "even black holes.", FadeIn(p3, shift=UP * 0.1), run_time=0.8)
        self.play(Rotate(star_pic[1], TAU, about_point=star_pic[0].get_center()), run_time=2.0)
        done()
        self.play(clear(), FadeOut(VGroup(p1, p2, p3)), run_time=0.8)

        # ================= try it yourself =================
        ty = VGroup(spaced("Try it yourself", 20, RED_INK), ornament(3.0)).arrange(DOWN, buff=0.15).move_to(P(0, 3.0))
        line("Try it yourself. Open a spreadsheet.", FadeIn(ty), run_time=0.8)
        done()
        cols = ["A  height (km)", "B  distance from centre (km)", "C  one lap (minutes)"]
        widths = [2.4, 4.0, 5.0]
        xs_ = [-4.7, -1.5, 3.0]
        hdr = VGroup(*[VGroup(Rectangle(width=w_, height=0.55, stroke_color=INK, stroke_width=1.5,
                                        fill_color=PAPER_DARK, fill_opacity=1),
                              serif(c_, 17, INK, bold=True)).move_to(P(x_, 1.7))
                       for c_, w_, x_ in zip(cols, widths, xs_)])
        for h in hdr:
            h[1].move_to(h[0])
        frm = VGroup(*[VGroup(Rectangle(width=w_, height=0.55, stroke_color=INK, stroke_width=1.2, fill_color=PAPER,
                                        fill_opacity=1), serif(t_, 18, RED_INK)).move_to(P(x_, 1.15))
                       for t_, w_, x_ in zip(["705", "= A2 + 6371", "= 2*PI()*SQRT(B2^3/398600)/60"], widths, xs_)])
        for f in frm:
            f[1].move_to(f[0])
        line("In the first column, type the height of a satellite above the ground, in kilometres.",
             FadeIn(hdr[0]), FadeIn(frm[0]), run_time=0.9)
        done()
        line("In the next, add six thousand three hundred and seventy-one, the Earth's radius, to get the distance "
             "from the centre.", FadeIn(hdr[1]), FadeIn(frm[1]), run_time=0.9)
        done()
        line("In the third, cube that distance, and divide by three hundred and ninety-eight thousand six hundred.",
             FadeIn(hdr[2]), FadeIn(frm[2]), run_time=0.9)
        done()
        line("Take the square root, and multiply by two pi. That gives seconds. Divide by sixty for minutes.",
             Indicate(frm[2][1], color=INK, scale_factor=1.04), run_time=0.9)
        done()
        gm_n = note("398,600 km³/s² is the Earth’s GM, from NASA’s Earth fact sheet", 14).move_to(P(0, 0.5))
        rows = VGroup()
        for k, (h_, tmin) in enumerate(SHEET):
            vals = [f"{h_:,}", f"{h_ + 6371:,}", f"{tmin:,.1f}"]
            rows.add(VGroup(*[VGroup(Rectangle(width=w_, height=0.5, stroke_color=INK, stroke_width=1,
                                               fill_color=PAPER, fill_opacity=1), serif(v_, 19, INK))
                              .move_to(P(x_, -0.1 - 0.5 * k)) for v_, w_, x_ in zip(vals, widths, xs_)]))
        for r_ in rows:
            for c_ in r_:
                c_[1].move_to(c_[0])
        line("Check it on a satellite seven hundred and five kilometres up. You should get about ninety-nine minutes.",
             FadeIn(gm_n), FadeIn(rows[0]), run_time=0.9)
        done()
        chal = note("challenge: find the height where one lap takes a day (23 h 56 min = 1,436 min)", 17, RED_INK) \
            .move_to(P(0, -1.75))
        line("Then try twenty thousand two hundred, for GPS. And then hunt for the height where one lap takes a whole "
             "day.", FadeIn(rows[1]), FadeIn(chal), run_time=0.9)
        done()
        line("Your spreadsheet does in a blink what Katherine Johnson once worked out by hand.",
             FadeIn(rows[2]), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(ty, hdr, frm, gm_n, rows, chal)), run_time=0.8)

        # ================= close =================
        calc3 = calculator().scale(0.7).move_to(P(-3.2, -0.2))
        comp3 = computer_cabinet().scale(0.6).move_to(P(3.2, 0.0))
        eqm = MathTex(r"=", font_size=70, color=RED_INK).move_to(P(0, 0))
        line("In 1962, an electronic computer had worked out how to send a man around the Earth.", FadeIn(comp3),
             run_time=0.8)
        done()
        line("But the astronaut was ready to go only when Katherine Johnson said the numbers were good.",
             FadeIn(calc3), FadeIn(eqm), run_time=1.0)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(calc3, comp3, eqm)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Margot Lee Shetterly, Hidden Figures (2016) · sources in the episode notes", 17),
                     note("facts checked against Shetterly’s NASA biography of Katherine Johnson; MacTutor; NASA TN "
                          "D-233; NASA Mercury-Atlas 6; GPS.gov; NSSDC; NASA orbits catalog", 16),
                     note("people, machines and launch site stylised · periods and ground tracks computed · simplified "
                          "models labelled · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class JohnsonThumb(Scene):
    """Still: manim -qh -s episodes/I082_johnson_orbits.py JohnsonThumb
    Channel style: left, one engraved picture (Earth, Glenn's orbit, the lap clock) with the formula beneath;
    right, a short bold title, a red hook and short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        C = P(-4.3, 0.45)
        self.add(earth(0.9, C))
        aa, bb = 2.75, 2.3
        orb = Ellipse(width=2 * aa, height=2 * bb, stroke_color=RED_INK, stroke_width=4) \
            .move_to(C + RIGHT * np.sqrt(aa ** 2 - bb ** 2))          # Earth at a focus
        self.add(orb)
        cap = capsule(0.32).move_to(orb.point_from_proportion(0.1))
        self.add(cap)
        clock = VGroup(Circle(radius=0.48, stroke_color=INK, stroke_width=3, fill_color=PAPER, fill_opacity=1),
                       Line(ORIGIN, UP * 0.34, color=INK, stroke_width=3),
                       Line(ORIGIN, RIGHT * 0.26 + DOWN * 0.1, color=RED_INK, stroke_width=3)) \
            .move_to(orb.get_corner(UR) + P(0.2, 0.1))
        self.add(clock)
        self.add(MathTex(r"T = 2\pi\sqrt{a^3/GM}", font_size=56, color=RED_INK).move_to(P(-3.5, -2.75)))
        title = VGroup(serif("Johnson’s", 92, INK, bold=True), serif("Orbit Check", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        hook = serif("a computer’s orbit, checked by hand", 40, RED_INK, italic=True)
        s1 = serif("the rule that times every orbit", 26, INK, italic=True)
        s2 = serif("John Glenn asked for her check", 26, INK, italic=True)
        s3 = serif("NASA, 1962", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 6.1)).move_to([3.4, 0.1, 0]).align_to(P(0.4, 0), LEFT)
        self.add(blk)


class JohnsonShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I082_johnson_orbits.py JohnsonShort"""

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

        done = self.vo_wait
        top = VGroup(serif("Katherine Johnson", 24, RED_INK, bold=True), note("NASA Langley · 1962", 14, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        kj = johnson_cameo(0.6).move_to(P(0, 1.3))
        sil = note("silhouette stylised", 11).next_to(kj, DOWN, buff=0.1)
        line("In 1962, before John Glenn flew around the Earth, he asked for one mathematician to check the "
             "computer's numbers.", FadeIn(top), FadeIn(kj), FadeIn(sil), run_time=0.8)
        done()
        line("Her name was Katherine Johnson. She checked them by hand, on a desk calculator.",
             Indicate(top[0], color=RED_INK), run_time=0.8)
        done()
        C = P(0, 0.5)
        E = earth(0.4, C)
        rin, rout = 0.72, 1.44
        ci = Circle(radius=rin, stroke_color=SEPIA, stroke_width=2).move_to(C)
        co = Circle(radius=rout, stroke_color=SEPIA, stroke_width=2).move_to(C)
        t = ValueTracker(0.0)
        T_IN = 1.8
        T_OUT = T_IN * 2 ** 1.5
        di = always_redraw(lambda: Dot(radius=0.07, color=INK).move_to(
            C + rin * P(np.sin(TAU * t.get_value() / T_IN), np.cos(TAU * t.get_value() / T_IN))))
        do = always_redraw(lambda: Dot(radius=0.08, color=RED_INK).move_to(
            C + rout * P(np.sin(TAU * t.get_value() / T_OUT), np.cos(TAU * t.get_value() / T_OUT))))
        line("Behind those numbers is a hidden rule. The higher a satellite flies, the longer each lap takes.",
             FadeOut(kj), FadeOut(sil), FadeIn(E), Create(ci), Create(co), FadeIn(di), FadeIn(do), run_time=0.9)
        self.play(t.animate.set_value(T_OUT), run_time=T_OUT, rate_func=linear)
        done()
        laps = VGroup(note("Glenn: 88 minutes", 15, INK), note("the Moon: about 27 days", 15, RED_INK)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.32))
        line("Glenn's lap took eighty-eight minutes. The Moon's takes about twenty-seven days.", FadeIn(laps),
             run_time=0.6)
        self.play(t.animate.set_value(2 * T_OUT), run_time=max(2.0, T_OUT - 0.6), rate_func=linear)
        done()
        line("Same Earth, same gravity. Only the size of the orbit is different.", run_time=0.6)
        self.play(t.animate.set_value(2.25 * T_OUT), run_time=1.5, rate_func=linear)
        done()
        line("So what is the rule? And how do you check a computer with a desk calculator?", run_time=0.6)
        self.play(t.animate.set_value(2.6 * T_OUT), run_time=2.0, rate_func=linear)
        done()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Katherine Johnson’s Orbit Check", 15, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 1.0)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1),
             FadeOut(VGroup(E, ci, co, di, do, laps)), run_time=0.7)
        self.remove(di, do)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
