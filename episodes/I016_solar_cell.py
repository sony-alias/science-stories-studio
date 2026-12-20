"""I016 The First Practical Solar Cell (v2 dark-mode engine, kit/dark_mode.py).

Daryl Chapin, Calvin Fuller and Gerald Pearson at Bell Labs (1953-54): Chapin needs power for telephone equipment in
remote, humid places where dry cells fail; selenium cells keep about one percent of the sunlight; Russell Ohl's
cracked silicon (1940) had shown a p-n junction; Fuller's gallium silicon dipped in lithium makes the meter jump;
lithium wanders, so arsenic silicon with a thin boron layer; announced in April 1954 at about six percent.
The physics: one photon, the band gap, the hole, recombination, and the junction's field as a one-way slope.

Story after Jon Gertner, The Idea Factory: Bell Labs and the Great Age of American Innovation (2012), credited for
the story; the book was not consulted directly. Facts are checked against APS News (2009), Wikipedia, Scientific
American (June 1954, reprinted), the Smithsonian, PVEducation, EBSCO and TU Graz: see episodes/I016_script.md.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I016_solar_cell.py SolarCell
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I016_solar_cell/1080p30/SolarCell.mp4 out/I016_solar_cell.mp4
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I016_solar_cell.py SolarCellShort
Cover:   manim -qh -s -r 1080,1920 episodes/I016_solar_cell.py SolarCellReelCover
Thumbs:  manim -qh -s -r 1920,1080 episodes/I016_solar_cell.py SolarCellThumb   (and SolarCellThumbB)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker
from shorts import *  # noqa: E402,F401,F403  Shorts safe area, SafeCaptions, end_card

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    "Edmond Becquerel": "ɛdmˈɔ̃ bɛkəɹˈɛl",
    "Becquerel": "bɛkəɹˈɛl",
    "French": "French",
    "Bell Labs": "Bell Labs",
    "Bell's": "bˈɛlz",
    "Daryl Chapin": "dˈæɹəl tʃˈeɪpɪn",
    "Chapin": "tʃˈeɪpɪn",
    "Calvin Fuller": "kˈælvɪn fˈʊlɚ",
    "Fuller": "fˈʊlɚ",
    "Gerald Pearson": "dʒˈɛɹəld pˈɪɹsən",
    "Pearson": "pˈɪɹsən",
    "Russell Ohl": "ɹˈʌsəl ˈoʊl",
    "Ohl": "ˈoʊl",
    "Murray Hill": "Murray Hill",
    "New Jersey": "New Jersey",
    "New York Times": "New York Times",
    "Ferris": "fˈɛɹɪs",
    "Americus": "əmˈɛɹɪkəs",
    "Georgia": "Georgia",
    "Vanguard": "vˈæŋɡɑːɹd",
    "Vanguard 1": "vˈæŋɡɑːɹd wˈʌn",
    "p-n junction": "pˈiː ˈɛn dʒˈʌŋkʃən",
    "n-type": "ˈɛn tˌaɪp",
    "p-type": "pˈiː tˌaɪp",
    "the n side": "ðə ˈɛn sˌaɪd",
    "the p side": "ðə pˈiː sˌaɪd",
    "close to the surface": "klˈoʊs tə ðə sˈɜːɹfɪs",
    "Sun": "Sun",
    "April": "April",
    "Selenium": "Selenium",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.


def P(x, y):
    return np.array([x, y, 0.0])


# ---------------------------------------------------------------- the numbers, checked at render time
BECQUEREL_YEAR = 1839        # two metal plates in a conducting fluid, small voltage (EBSCO)
CHAPIN_YEAR = 1953           # Chapin on remote, humid telephone power (APS 2009)
SELENIUM_PCT = 1             # "less than one percent" (APS, Fritts) / "about 1 percent" (EBSCO). Narrated
#                              "about one percent, or less"
OHL_YEAR, OHL_PCT = 1940, 1  # cracked silicon, an accidental p-n junction, "about one percent efficient" (APS)
SILICON_PCT = 6              # "about 6 percent" (APS; SciAm 1954; PVEducation)
TIMES_BETTER = 15            # "about 15 times that of earlier devices" (PVEducation). Narrated "roughly fifteen"
HOPED_PCT = 10               # "can be raised to 10 per cent" (SciAm, June 1954)
SQ_YARD_W = 50               # "a square yard could turn out 50 watts" (SciAm, June 1954)
assert abs(SQ_YARD_W / 0.836127 / 1000 - 0.06) < 0.001          # ~60 W/m^2 = 6 % of ~1 kW/m^2 (Wikipedia: 60 W/m2)
LAYER_INCH = 1 / 10000       # boron layer "less than one 10,000th of an inch thick" (SciAm 1954)
assert LAYER_INCH * 25.4e3 < 3   # about 2.5 micrometres: "far thinner than a human hair"
ANNOUNCE = "April 1954"      # announced April 25, 1954, Murray Hill (APS; Wikipedia)
VANGUARD_YEAR = 1958         # first solar-powered satellite (Wikipedia)
BEST_TODAY_PCT = 40          # "over 40 percent efficiency" (APS 2009)
E_GAP = 1.12                 # silicon band gap, eV (Wikipedia, Theory of solar cells)
HC_EV_NM = 1239.84           # photon energy (eV) = 1239.84 / wavelength (nm)


def photon_ev(nm):
    return HC_EV_NM / nm


CUTOFF_NM = HC_EV_NM / E_GAP
assert 1100 < CUTOFF_NM < 1110      # infrared, "just beyond what our eyes can see" (visible ends near 700-750 nm)
RED_NM, BLUE_NM, IR_NM = 700, 450, 1500
assert photon_ev(IR_NM) < E_GAP < photon_ev(RED_NM) < photon_ev(BLUE_NM)
assert photon_ev(RED_NM) - E_GAP < photon_ev(BLUE_NM) - E_GAP   # red: "a little to spare"; blue: wastes more
EV_UNIT = 1.15               # drawing scale on the energy diagram: units per eV


def planck_nm(nm, T=5778.0):
    """Blackbody brightness per unit wavelength (arbitrary units); the Sun drawn as a 5,778 K blackbody."""
    lam = nm * 1e-9
    return lam ** -5 / np.expm1(1.438777e-2 / (lam * T))


# ---------------------------------------------------------------- type helpers
def serif(text, size=24, color=FG, italic=False, bold=False):
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC if italic else NORMAL,
                weight=BOLD if bold else NORMAL)


def person(name, sub, scale=0.5):
    sil = dark_silhouette(scale)
    nm = serif(name, 20, FG).next_to(sil, DOWN, buff=0.14)
    sb = caps(sub, 10, FAINT).next_to(nm, DOWN, buff=0.07)
    return VGroup(sil, nm, sb)


def strike(mob, color=CORAL):
    return Line(mob.get_left() + LEFT * 0.08, mob.get_right() + RIGHT * 0.08, color=color, stroke_width=2.2)


def hatch_rect(rect, step=0.16, color=STRUCT_ACTIVE, opacity=0.22, width=0.8):
    """Diagonal hatching inside an axis-aligned rectangle."""
    x0, x1 = rect.get_left()[0], rect.get_right()[0]
    y0, y1 = rect.get_bottom()[1], rect.get_top()[1]
    lines = VGroup()
    c = y0 - x1
    while c < y1 - x0:
        pts = []
        for x in (x0, x1):
            y = x + c
            if y0 <= y <= y1:
                pts.append(P(x, y))
        for y in (y0, y1):
            x = y - c
            if x0 <= x <= x1:
                pts.append(P(x, y))
        if len(pts) >= 2:
            pts.sort(key=lambda p: p[0])
            if np.linalg.norm(pts[-1] - pts[0]) > 1e-3:
                lines.add(Line(pts[0], pts[-1], color=color, stroke_width=width, stroke_opacity=opacity))
        c += step
    return lines


# ---------------------------------------------------------------- blueprint drawings (schematic)
def cell_strip(w=3.0, h=0.7):
    """A silicon strip about the size of a razor blade, blueprint style: [0] body, [1] hatching, [2] contact fingers."""
    body = Rectangle(width=w, height=h, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_DIM,
                     fill_opacity=0.55)
    hat = hatch_rect(body)
    fingers = VGroup(*[Line(P(x, -h / 2 + 0.06), P(x, h / 2 - 0.06), color=FG, stroke_width=0.8, stroke_opacity=0.5)
                       for x in np.linspace(-w / 2 + 0.25, w / 2 - 0.25, 7)])
    return VGroup(body, hat, fingers)


def panel(nx=4, ny=3, cw=0.55, ch=0.4):
    cells = VGroup(*[cell_strip(cw, ch) for _ in range(nx * ny)]).arrange_in_grid(ny, nx, buff=0.05)
    frame = SurroundingRectangle(cells, buff=0.06, color=STRUCT_ACTIVE, stroke_width=1.4)
    return VGroup(frame, cells)


def ferris(r=0.9):
    """Toy Ferris wheel: [0] stand, [1] wheel (rim, hub, spokes, cars)."""
    rim = Circle(radius=r, stroke_color=STRUCT_ACTIVE, stroke_width=1.6)
    hub = Dot(ORIGIN, radius=0.05, color=STRUCT_ACTIVE)
    spokes = VGroup(*[Line(ORIGIN, r * np.array([np.cos(a), np.sin(a), 0]), color=STRUCT_ACTIVE, stroke_width=1)
                      for a in np.linspace(0, TAU, 8, endpoint=False)])
    cars = VGroup(*[Square(0.16, stroke_color=FG, stroke_width=1.2, fill_color=DARK_BG, fill_opacity=1)
                    .move_to(r * np.array([np.cos(a), np.sin(a), 0])) for a in np.linspace(0, TAU, 8, endpoint=False)])
    wheel = VGroup(rim, spokes, hub, cars)
    stand = VGroup(Line(ORIGIN, P(-0.6 * r, -1.35 * r), color=STRUCT_ACTIVE, stroke_width=1.6),
                   Line(ORIGIN, P(0.6 * r, -1.35 * r), color=STRUCT_ACTIVE, stroke_width=1.6),
                   Line(P(-0.9 * r, -1.35 * r), P(0.9 * r, -1.35 * r), color=STRUCT_ACTIVE, stroke_width=1.8))
    return VGroup(stand, wheel)


def spin(wheel_group, rate=0.6):
    """Updater: turn the wheel (index 1) about its hub."""
    def upd(m, dt):
        m[1].rotate(rate * dt, about_point=m[1][2].get_center())
    wheel_group.add_updater(upd)
    return wheel_group


def sun_icon(r=0.45, color=FG):
    disc = Circle(radius=r, stroke_color=color, stroke_width=1.6)
    rays = VGroup(*[Line(1.35 * r * np.array([np.cos(a), np.sin(a), 0]), 1.8 * r * np.array([np.cos(a), np.sin(a), 0]),
                         color=color, stroke_width=1.4) for a in np.linspace(0, TAU, 12, endpoint=False)])
    return VGroup(disc, rays)


def wave(p0, p1, color=GOLD, waves=4, amp=0.09, width=2.0):
    """A photon drawn as a short sine wave from p0 to p1."""
    p0, p1 = np.asarray(p0, dtype=float), np.asarray(p1, dtype=float)
    d = p1 - p0
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0], 0])
    return ParametricFunction(lambda t: p0 + u * t * L + n * amp * np.sin(TAU * waves * t), t_range=[0, 1],
                              color=color, stroke_width=width)


def hundred(kept=1, size=0.17, buff=0.04):
    """A 10 x 10 grid of sunlight units, the first `kept` emerald and the rest dim."""
    sq = VGroup(*[Square(size, stroke_width=0.6, stroke_color=STRUCT_DIM, fill_color=STRUCT_ACTIVE, fill_opacity=0.35)
                  for _ in range(100)]).arrange_in_grid(10, 10, buff=buff)
    for i in range(kept):
        sq[i].set_fill(EMERALD, 0.9).set_stroke(EMERALD, 0.8)
    return sq


def pole(h=2.0):
    post = Line(P(0, 0), P(0, h), color=STRUCT_ACTIVE, stroke_width=1.8)
    arm = Line(P(-0.35, h - 0.25), P(0.35, h - 0.25), color=STRUCT_ACTIVE, stroke_width=1.6)
    return VGroup(post, arm)


def battery(level=1.0, color=EMERALD):
    case = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.95, stroke_color=STRUCT_ACTIVE, stroke_width=1.4)
    cap = Rectangle(width=0.2, height=0.08, stroke_color=STRUCT_ACTIVE, stroke_width=1.2, fill_color=STRUCT_ACTIVE,
                    fill_opacity=1).next_to(case, UP, buff=0)
    fill = Rectangle(width=0.38, height=0.82 * level, stroke_width=0, fill_color=color, fill_opacity=0.8)
    fill.align_to(case, DOWN).shift(UP * 0.065)
    return VGroup(case, cap, fill)


def satellite(r=0.35):
    body = Circle(radius=r, stroke_color=STRUCT_ACTIVE, stroke_width=1.5, fill_color=STRUCT_DIM, fill_opacity=0.6)
    ants = VGroup(*[Line(r * np.array([np.cos(a), np.sin(a), 0]), 2.6 * r * np.array([np.cos(a), np.sin(a), 0]),
                         color=FG, stroke_width=1) for a in (0.35, 1.2, 2.3, 3.6, 4.4, 5.4)])
    return VGroup(ants, body)


def radio_set(s=1.0):
    body = RoundedRectangle(corner_radius=0.1, width=1.5, height=0.95, stroke_color=STRUCT_ACTIVE, stroke_width=1.4,
                            fill_color=STRUCT_DIM, fill_opacity=0.5)
    grille = VGroup(*[Circle(radius=0.03, stroke_width=0, fill_color=FAINT, fill_opacity=1)
                      .move_to(P(-0.5 + 0.12 * i, -0.22 + 0.12 * j)) for i in range(5) for j in range(4)])
    dial = Circle(radius=0.17, stroke_color=STRUCT_ACTIVE, stroke_width=1.2).move_to(P(0.38, 0.0))
    return VGroup(body, grille, dial).scale(s)


def transmitter(s=1.0):
    box = Rectangle(width=0.8, height=0.55, stroke_color=STRUCT_ACTIVE, stroke_width=1.4, fill_color=STRUCT_DIM,
                    fill_opacity=0.5)
    mast = Line(box.get_top(), box.get_top() + UP * 0.9, color=STRUCT_ACTIVE, stroke_width=1.5)
    arcs = VGroup(*[Arc(radius=0.18 + 0.16 * k, start_angle=-PI / 4, angle=PI / 2, color=EMERALD, stroke_width=1.4)
                    .move_arc_center_to(mast.get_end()) for k in range(3)])
    return VGroup(box, mast, arcs).scale(s)


def meter(s=1.0):
    """A schematic multimeter with two bar readouts: [0] body, [1] labels, [2] voltage bar, [3] current bar."""
    body = RoundedRectangle(corner_radius=0.1, width=1.7, height=2.1, stroke_color=STRUCT_ACTIVE, stroke_width=1.4,
                            fill_color=STRUCT_DIM, fill_opacity=0.45)
    lv = caps("volts", 9, FG).move_to(P(-0.4, -0.78))
    li = caps("amps", 9, FG).move_to(P(0.4, -0.78))
    bv = Rectangle(width=0.32, height=1.0, stroke_width=0, fill_color=STRUCT_ACTIVE, fill_opacity=0.85)
    bv.move_to(P(-0.4, -0.6), aligned_edge=DOWN)
    bi = Rectangle(width=0.32, height=1.0, stroke_width=0, fill_color=EMERALD, fill_opacity=0.85)
    bi.move_to(P(0.4, -0.6), aligned_edge=DOWN)
    return VGroup(body, VGroup(lv, li), bv, bi).scale(s)


# ---------------------------------------------------------------- the energy picture
def bands(x0=-1.2, x1=3.4, y_top_val=-1.5):
    """Valence band (floor) and conduction band (shelf), E_GAP apart. Returns group and the two edge heights."""
    gap = E_GAP * EV_UNIT
    val = Rectangle(width=x1 - x0, height=0.7, stroke_color=STRUCT_ACTIVE, stroke_width=1.3, fill_color=STRUCT_DIM,
                    fill_opacity=0.6).move_to(P((x0 + x1) / 2, y_top_val - 0.35))
    con = Rectangle(width=x1 - x0, height=0.7, stroke_color=STRUCT_ACTIVE, stroke_width=1.3, fill_color=DARK_BG,
                    fill_opacity=1).move_to(P((x0 + x1) / 2, y_top_val + gap + 0.35))
    lv = caps("bound electrons", 10, FG).move_to(val).align_to(val, LEFT).shift(RIGHT * 0.2)
    lc = caps("free to move", 10, FAINT).move_to(con).align_to(con, RIGHT).shift(LEFT * 0.2)
    return VGroup(val, con, lv, lc), y_top_val, y_top_val + gap


def lattice(nx=7, ny=4, step=0.8, center=ORIGIN):
    atoms = VGroup(*[Circle(radius=0.12, stroke_color=STRUCT_ACTIVE, stroke_width=1.3, fill_color=DARK_BG,
                            fill_opacity=1).move_to(P(i * step, j * step))
                     for j in range(ny) for i in range(nx)])
    bonds = VGroup()
    for j in range(ny):
        for i in range(nx):
            if i < nx - 1:
                bonds.add(Line(P(i * step + 0.12, j * step), P((i + 1) * step - 0.12, j * step), color=STRUCT_DIM,
                               stroke_width=2))
            if j < ny - 1:
                bonds.add(Line(P(i * step, j * step + 0.12), P(i * step, (j + 1) * step - 0.12), color=STRUCT_DIM,
                               stroke_width=2))
    g = VGroup(bonds, atoms)
    g.move_to(center)
    return g


def electron(p, color=STRUCT_ACTIVE):
    return glow_dot(p, color, r=0.07)


def hole(p, color=FG):
    return Circle(radius=0.08, stroke_color=color, stroke_width=1.6).move_to(p)


# ---------------------------------------------------------------- the junction block
JX0, JX1, JMID, JY0, JY1 = -4.2, 1.8, -1.2, -1.1, 1.1
DEP = 0.55      # half-width of the depletion region


def junction_block():
    n = Rectangle(width=JMID - JX0, height=JY1 - JY0, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                  fill_color=STRUCT_DIM, fill_opacity=0.35).move_to(P((JX0 + JMID) / 2, 0))
    p = Rectangle(width=JX1 - JMID, height=JY1 - JY0, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                  fill_color=STRUCT_DIM, fill_opacity=0.18).move_to(P((JMID + JX1) / 2, 0))
    ln = VGroup(caps("n-type", 14, FG), caps("arsenic: spare electrons", 9, FAINT)).arrange(DOWN, buff=0.08) \
        .next_to(n, UP, buff=0.18)
    lp = VGroup(caps("p-type", 14, FG), caps("boron: holes", 9, FAINT)).arrange(DOWN, buff=0.08) \
        .next_to(p, UP, buff=0.18)
    return n, p, ln, lp


def scatter_points(xa, xb, k, seed):
    rng = np.random.default_rng(seed)
    return [P(rng.uniform(xa + 0.2, xb - 0.2), rng.uniform(JY0 + 0.2, JY1 - 0.2)) for _ in range(k)]


# ================================================================ the episode
class SolarCell(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Strip", "One Percent", "One Photon", "The Junction", "The Recipe", "The Unveiling",
                "The Limits", "Try It", "The Sky"]

    # NIGHTLY.md 4b: the 0.7 s breath alone runs far above 145 WPM paced at speed 0.93, so each line waits a
    # longer default silence (counted from the previous clip's end, animations included), as in I015 and I024 v4.
    LONG_GAP = 1.75
    DATE_GAP = 2.0

    def say(self, text, gap=None):
        import re
        if gap is None:
            gap = self.DATE_GAP if getattr(self, "_last_had_year", False) else self.LONG_GAP
        self._last_had_year = bool(re.search(r"\b(18|19|20)\d\d\b", text))
        super().say(text, gap=gap)

    def clear(self, *keep, run_time=0.7):
        fam = set()
        for k in keep:
            fam |= set(k.get_family())
        gone = [m for m in self.mobjects if m is not self.dots and m is not self.tracker and m not in fam]
        for m in gone:
            m.clear_updaters()
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.dark_setup()
        self.the_strip()
        self.one_percent()
        self.one_photon()
        self.the_junction()
        self.the_recipe()
        self.the_unveiling()
        self.the_limits()
        self.try_it()
        self.the_sky()

    # 0 ---------------------------------------------------------------- the puzzle first
    def the_strip(self):
        self.chapter(0)
        strip = cell_strip(3.0, 0.7).move_to(P(-1.8, -0.6))
        size_t = tag("about the size of a razor blade (schematic)", 11).next_to(strip, DOWN, buff=0.25)
        self.say("Here's a strip of silicon about the size of a razor blade. It has no fuel, no moving parts, and no "
                 "wire running back to a power station.")
        self.play(FadeIn(strip, shift=UP * 0.1), run_time=1.2)
        self.fill(FadeIn(size_t))

        sun = sun_icon(0.45).move_to(P(-5.6, 2.8))
        rays = VGroup(*[wave(P(-5.0 + 0.15 * k, 2.3 - 0.1 * k), P(-2.8 + 0.6 * k, -0.2), GOLD, waves=5)
                        for k in range(4)])
        fw = ferris(0.85).move_to(P(3.6, 0.2))
        wire = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.5).set_points_as_corners(
            [strip.get_right(), P(1.5, -0.6), P(1.5, -1.25), P(3.6, -1.25), P(3.6, -0.78)])
        flow = ValueTracker(0.0)
        dots = VGroup(*[Dot(radius=0.045, color=EMERALD) for _ in range(6)])

        def ride(m):
            for k, d in enumerate(m):
                d.move_to(wire.point_from_proportion((flow.get_value() + k / 6) % 1))
        dots.add_updater(ride)
        self.say("Put it in the sunlight, and an electric current flows out of it. It's enough to keep a small toy "
                 "wheel turning, all on its own.")
        self.play(FadeIn(sun), LaggedStart(*[Create(r) for r in rays], lag_ratio=0.2), run_time=1.4)
        self.play(Create(wire), FadeIn(fw), run_time=1.0)
        self.add(dots)
        spin(fw, 0.7)
        self.fill(flow.animate.set_value(2.0), rate_func=linear)

        q = MathTex(r"?", font_size=96, color=GOLD).move_to(P(0.4, 2.2))
        self.say("So how does a sliver of crystal turn light into electricity?")
        self.fill(FadeIn(q, scale=1.3), flow.animate.set_value(3.0), rate_func=linear)
        self.beat()
        dots.clear_updaters()
        fw.clear_updaters()
        self.section_pause()

        # Becquerel, 1839
        self.clear(run_time=0.7)
        beaker = VGroup(Line(P(-1.0, 0.9), P(-1.0, -1.0), color=STRUCT_ACTIVE, stroke_width=1.6),
                        Line(P(-1.0, -1.0), P(1.0, -1.0), color=STRUCT_ACTIVE, stroke_width=1.6),
                        Line(P(1.0, -1.0), P(1.0, 0.9), color=STRUCT_ACTIVE, stroke_width=1.6))
        liquid = Rectangle(width=1.96, height=1.3, stroke_width=0, fill_color=STRUCT_DIM, fill_opacity=0.6) \
            .move_to(P(0, -0.33))
        plates = VGroup(Rectangle(width=0.1, height=1.4, stroke_color=FG, stroke_width=1.2).move_to(P(-0.45, -0.1)),
                        Rectangle(width=0.1, height=1.4, stroke_color=FG, stroke_width=1.2).move_to(P(0.45, -0.1)))
        vm_body = Circle(radius=0.45, stroke_color=STRUCT_ACTIVE, stroke_width=1.4).move_to(P(0, 2.1))
        needle = Line(P(0, 2.0), P(-0.3, 2.3), color=FG, stroke_width=1.6)
        leads = VGroup(Line(plates[0].get_top(), vm_body.get_left(), color=STRUCT_ACTIVE, stroke_width=1.2),
                       Line(plates[1].get_top(), vm_body.get_right(), color=STRUCT_ACTIVE, stroke_width=1.2))
        app = VGroup(liquid, beaker, plates, leads, vm_body, needle).move_to(P(2.6, 0.2))
        yr = MathTex(r"1839", font_size=44, color=FG).move_to(P(-3.6, 1.6))
        who = serif("Edmond Becquerel", 26, FG).next_to(yr, DOWN, buff=0.25)
        light = VGroup(*[wave(P(-1.2, 2.6 - 0.3 * k), app[2][0].get_center() + P(-0.1, 0.3 - 0.25 * k), GOLD,
                              waves=5) for k in range(3)])
        self.say("People had known for more than a century that light can make a little electricity. In 1839, the "
                 "French physicist Edmond Becquerel saw a small voltage appear when light fell on metal plates in a "
                 "liquid.")
        self.play(FadeIn(app), run_time=1.0)
        self.cue("People had known for more than a century that light can make a little electricity.")
        self.play(FadeIn(yr), FadeIn(who), run_time=0.9)
        self.play(LaggedStart(*[Create(l_) for l_ in light], lag_ratio=0.2), run_time=1.2)
        self.fill(Rotate(needle, -0.25, about_point=needle.get_start()))

        how_much = callout("how much?", GOLD, 30).move_to(P(-0.4, -2.4))
        self.say("The trouble was never whether light could make a current. It was how much. And in 1953, at Bell "
                 "Labs, that question landed on the desk of an engineer named Daryl Chapin.")
        self.play(FadeIn(how_much), run_time=0.8)
        self.cue("The trouble was never whether light could make a current. It was how much.")
        ch = person("Daryl Chapin", "Bell Labs, 1953", 0.55).move_to(P(-3.6, 0.4))
        tg = tag("silhouette stylised, not a likeness", 11).next_to(ch, DOWN, buff=0.15)
        self.ch = ch
        self.fill(FadeOut(VGroup(yr, who), shift=UP * 0.1), FadeOut(light), FadeIn(ch), FadeIn(tg),
                  how_much.animate.set_opacity(0.4))
        self.section_pause()

    # 1 ---------------------------------------------------------------- the need and one percent
    def one_percent(self):
        self.chapter(1)
        ch = self.ch
        self.clear(ch, run_time=0.7)
        self.play(ch.animate.scale(0.8).move_to(P(-5.4, 1.6)), run_time=0.8)
        poles = VGroup(*[pole(1.6).move_to(P(-2.4 + 2.0 * k, -0.6)) for k in range(4)])
        line_w = VGroup(*[Line(poles[k][1].get_center(), poles[k + 1][1].get_center(), color=FG, stroke_width=1.2)
                          for k in range(3)])
        box = Rectangle(width=0.7, height=0.5, stroke_color=STRUCT_ACTIVE, stroke_width=1.4, fill_color=STRUCT_DIM,
                        fill_opacity=0.5).move_to(P(1.6, -1.9))
        bat = battery(1.0).next_to(box, RIGHT, buff=0.35)
        rain = VGroup(*[Line(P(x, 2.6), P(x - 0.12, 2.25), color=STRUCT_ACTIVE, stroke_width=1, stroke_opacity=0.6)
                        for x in np.linspace(-2.6, 4.4, 14)])
        hum = caps("remote and humid", 12, FAINT).move_to(P(1.0, 3.0))
        self.say("Chapin was trying to power telephone equipment in remote, humid places. Out there, ordinary dry "
                 "cell batteries degraded far too quickly.")
        self.play(Create(poles), Create(line_w), FadeIn(box), FadeIn(bat), run_time=1.4)
        self.play(FadeIn(rain, lag_ratio=0.1), FadeIn(hum), run_time=0.8)
        low = battery(0.15, CORAL).move_to(bat)
        self.fill(Transform(bat, low), rain.animate.shift(DOWN * 0.3))

        opts = VGroup(caps("thermoelectric generator", 13, FG), caps("small steam engine", 13, FG),
                      caps("sunlight", 15, EMERALD)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(P(4.4, 1.0))
        self.say("He weighed other options, from small thermoelectric generators to tiny steam engines. Then he tried "
                 "sunlight.")
        self.play(FadeOut(rain), FadeOut(hum), FadeIn(opts[0]), run_time=0.8)
        self.play(FadeIn(opts[1]), Create(strike(opts[0])), run_time=0.8)
        self.cue("He weighed other options, from small thermoelectric generators to tiny steam engines.")
        s1 = strike(opts[1])
        self.fill(Create(s1), FadeIn(opts[2], shift=RIGHT * 0.1))
        self.section_pause()

        # selenium: a hundred units in, about one out
        self.clear(ch, run_time=0.7)
        grid = hundred(0).move_to(P(1.6, 0.2))
        se = VGroup(caps("selenium cell", 16, FG), MathTex(r"\lesssim 1\%", font_size=40, color=CORAL)) \
            .arrange(DOWN, buff=0.2).move_to(P(-2.6, 0.2))
        self.say("The best light-to-electricity devices of the day were selenium cells. At best, they turned about "
                 "one percent of the sunlight that hit them into electrical power.")
        self.play(FadeIn(se[0]), FadeIn(grid, lag_ratio=0.01), run_time=1.4)
        self.fill(Write(se[1]))

        hundred_t = caps("100 units of sunlight", 12, FAINT).next_to(grid, UP, buff=0.25)
        self.say("Let's see what that means. Picture a hundred units of sunlight landing on the cell. Ninety-nine of "
                 "them never become electricity at all.")
        self.play(FadeIn(hundred_t), run_time=0.7)
        self.cue("Let's see what that means. Picture a hundred units of sunlight landing on the cell.")
        self.play(grid[0].animate.set_fill(EMERALD, 0.9).set_stroke(EMERALD), run_time=0.6)
        self.fill(LaggedStart(*[grid[i].animate.set_fill(CORAL, 0.55) for i in range(1, 100)], lag_ratio=0.02))

        big = Square(3.6, stroke_color=CORAL, stroke_width=1.4).move_to(P(4.6, 0.2))
        small = Square(0.36, stroke_color=STRUCT_ACTIVE, stroke_width=1.4).move_to(big.get_corner(DL) + P(0.18, 0.18))
        big_t = tag("panel area needed: schematic", 11).next_to(big, DOWN, buff=0.15)
        self.say("Chapin worked to make a better selenium cell, and it didn't work. At that rate, a panel big enough "
                 "to run his equipment would have to be very large.")
        self.play(VGroup(grid, hundred_t).animate.scale(0.7).move_to(P(0.4, 0.4)), FadeOut(se, shift=LEFT * 0.2),
                  run_time=1.0)
        self.play(FadeIn(small), run_time=0.5)
        self.fill(ReplacementTransform(small.copy(), big), FadeIn(big_t))

        q = MathTex(r"99\%\ ?", font_size=72, color=GOLD).move_to(P(-3.8, 0.4))
        self.say("So what happens to the other ninety-nine units of sunlight?")
        self.fill(FadeIn(q, scale=1.2))
        self.beat()
        self.section_pause()

    # 2 ---------------------------------------------------------------- one photon, one electron
    def one_photon(self):
        self.chapter(2)
        self.clear(run_time=0.7)
        lat = lattice(7, 4, 0.8, P(1.6, 0.0))
        e0 = electron(lat[0][10].get_center())
        self.say("To answer that, let's shrink the problem down to one particle of light, called a photon, and one "
                 "electron inside the crystal.")
        self.play(FadeIn(lat), run_time=1.0)
        self.add(e0)
        ph = wave(P(-5.0, 2.6), lat[0][10].get_center() + P(-0.05, 0.05), GOLD, waves=7)
        ph_t = callout("photon", GOLD, 26).move_to(P(-4.2, 3.1))
        self.fill(Create(ph), FadeIn(ph_t))

        bonds_t = caps("electrons held in the bonds", 11, FAINT).next_to(lat, DOWN, buff=0.3)
        self.say("In silicon, each electron is held in the bonds between atoms. To carry a current, it has to be "
                 "knocked loose, up to a higher energy, where it's free to move.")
        self.play(FadeOut(ph), FadeOut(ph_t), FadeIn(bonds_t), Indicate(lat[0], color=STRUCT_ACTIVE, scale_factor=1.0),
                  run_time=1.2)
        self.cue("In silicon, each electron is held in the bonds between atoms.")
        self.fill(e0.animate.shift(UP * 0.4 + RIGHT * 0.4))

        # the shelf: an energy diagram
        bd, y_val, y_con = bands(-1.2, 3.6, -1.6)
        self.play(FadeOut(lat), FadeOut(bonds_t), FadeOut(e0), run_time=0.6)
        gap_br = BraceBetweenPoints(P(3.8, y_con), P(3.8, y_val), direction=RIGHT, color=FG)
        gap_t = MathTex(r"E_g = 1.12\ \text{eV}", font_size=30, color=FG).next_to(gap_br, RIGHT, buff=0.15)
        e = electron(P(0.2, y_val), STRUCT_ACTIVE)
        self.say("Picture it as lifting a heavy ball up onto a shelf. The height of that shelf is a fixed amount of "
                 "energy. It's called the band gap.")
        self.play(FadeIn(bd), FadeIn(e), run_time=1.0)
        self.cue("Picture it as lifting a heavy ball up onto a shelf.")
        gap_c = callout("band gap", GOLD, 28).move_to(P(-4.4, 2.6))
        self.fill(GrowFromCenter(gap_br), Write(gap_t), FadeIn(gap_c))

        x_ir = 0.2
        ir = wave(P(-5.6, y_val + 0.2), P(x_ir - 0.1, y_val + 0.05), STRUCT_ACTIVE, waves=4, amp=0.08)
        ir_t = MathTex(r"\text{infrared}\ 0.83\ \text{eV}", font_size=24, color=STRUCT_ACTIVE).move_to(P(-4.2, y_val + 0.65))
        ir_up = Arrow(P(x_ir, y_val), P(x_ir, y_val + photon_ev(IR_NM) * EV_UNIT), buff=0, color=CORAL,
                      stroke_width=3, max_tip_length_to_length_ratio=0.15)
        ir_through = wave(P(x_ir + 0.1, y_val + 0.05), P(6.2, y_val + 0.2), STRUCT_ACTIVE, waves=5, amp=0.08)
        self.say("If a photon has less energy than the gap, it can't lift the electron at all. It passes straight "
                 "through the silicon.")
        self.play(FadeOut(gap_c), Create(ir), FadeIn(ir_t), run_time=1.0)
        self.play(GrowArrow(ir_up), run_time=0.6)
        self.play(FadeOut(ir_up), run_time=0.4)
        self.fill(FadeOut(ir), Create(ir_through))

        x_b = 1.5
        e_b = electron(P(x_b, y_val), STRUCT_ACTIVE)
        b_ph = wave(P(-5.6, y_val + 1.2), P(x_b - 0.1, y_val + 0.05), "#7FA7FF", waves=7, amp=0.08)
        b_t = MathTex(r"\text{blue}\ 2.76\ \text{eV}", font_size=24, color="#7FA7FF").move_to(P(-4.2, y_val + 1.65))
        top = y_val + photon_ev(BLUE_NM) * EV_UNIT
        heat = VMobject(stroke_color=CORAL, stroke_width=2).set_points_smoothly(
            [P(x_b + 0.25 + 0.12 * np.sin(k * 1.7), top - (top - y_con) * k / 8) for k in range(9)])
        heat_t = caps("heat", 12, CORAL).next_to(heat, RIGHT, buff=0.15)
        self.say("If it has more, the electron jumps up, and the extra energy is shaken off as heat. Only the height "
                 "of the shelf is ever kept.")
        self.play(FadeOut(ir_through), FadeOut(ir_t), FadeIn(e_b), Create(b_ph), FadeIn(b_t), run_time=1.0)
        self.play(e_b.animate.move_to(P(x_b, top)), FadeOut(b_ph), run_time=0.8)
        self.cue("If it has more, the electron jumps up, and the extra energy is shaken off as heat.")
        self.play(e_b.animate.move_to(P(x_b, y_con + 0.12)), Create(heat), FadeIn(heat_t), run_time=1.0)
        self.fill(e_b[1].animate.set_color(EMERALD), Indicate(gap_br, color=GOLD, scale_factor=1.03))

        ir_word = VGroup(MathTex(r"\lambda \approx 1100\ \text{nm}", font_size=26, color=FG),
                         caps("infrared, just past visible", 10, FAINT)).arrange(DOWN, buff=0.08)
        ir_word.next_to(gap_t, DOWN, buff=0.35)
        self.say("In silicon, that shelf is about as high as the energy of infrared light, just beyond what our eyes "
                 "can see.")
        self.fill(FadeIn(ir_word, shift=UP * 0.1), FadeOut(heat), FadeOut(heat_t), FadeOut(b_t))

        x_r = 2.7
        e_r = electron(P(x_r, y_val), STRUCT_ACTIVE)
        r_ph = wave(P(-5.6, y_val + 0.9), P(x_r - 0.1, y_val + 0.05), CORAL, waves=6, amp=0.08)
        r_t = MathTex(r"\text{red}\ 1.77\ \text{eV}", font_size=24, color=CORAL).move_to(P(-4.2, y_val + 1.35))
        r_top = y_val + photon_ev(RED_NM) * EV_UNIT
        self.say("Red light clears the shelf with a little to spare. Blue light clears it easily, and wastes the rest "
                 "as heat.")
        self.play(FadeIn(e_r), Create(r_ph), FadeIn(r_t), run_time=0.9)
        self.play(e_r.animate.move_to(P(x_r, r_top)), FadeOut(r_ph), run_time=0.7)
        self.play(e_r.animate.move_to(P(x_r, y_con + 0.12)), run_time=0.6)
        self.cue("Red light clears the shelf with a little to spare.")
        spare_r = Line(P(x_r + 0.25, r_top), P(x_r + 0.25, y_con), color=CORAL, stroke_width=3)
        spare_b = Line(P(x_b + 0.25, top), P(x_b + 0.25, y_con), color=CORAL, stroke_width=3)
        self.fill(Create(spare_r), Create(spare_b), e_r[1].animate.set_color(EMERALD))
        self.section_pause()

        # the hole and recombination
        self.clear(run_time=0.7)
        lat = lattice(8, 4, 0.8, P(0.6, -0.2))
        p_h = lat[0][13].get_center()
        e1 = electron(p_h, STRUCT_ACTIVE)
        h1 = hole(p_h)
        self.say("But here's the real catch. Even once the electron is free, it leaves a gap behind in the bonds, a "
                 "missing electron called a hole.")
        self.play(FadeIn(lat), FadeIn(e1), run_time=1.0)
        self.cue("But here's the real catch. Even once the electron is free, it leaves a gap behind in the bonds,")
        self.play(e1.animate.shift(UP * 0.4 + RIGHT * 0.4), FadeIn(h1), run_time=0.8)
        hole_c = callout("hole", FG, 28).next_to(h1, DOWN, buff=0.35)
        self.fill(FadeIn(hole_c))

        path = VMobject().set_points_smoothly([e1.get_center(), P(2.6, 0.9), P(3.4, -0.6), P(1.6, -1.2),
                                               P(-0.2, -0.6), p_h + P(0.3, 0.35), p_h])
        flash = Circle(radius=0.35, stroke_color=CORAL, stroke_width=3.5).move_to(p_h)
        heat2 = caps("heat", 14, CORAL).next_to(lat, RIGHT, buff=0.35)
        self.say("The free electron wanders, and sooner or later it falls back into a hole. Its energy turns into "
                 "heat, and no current ever leaves the crystal.")
        self.play(FadeOut(hole_c), MoveAlongPath(e1, path), run_time=3.2, rate_func=smooth)
        self.play(FadeOut(e1), FadeOut(h1), GrowFromCenter(flash), FadeIn(heat2), run_time=0.6)
        self.fill(flash.animate.scale(1.8).set_opacity(0), heat2.animate.set_opacity(0.4))

        bott = VGroup(caps("freeing electrons: easy", 14, EMERALD),
                      caps("getting them out: hard", 14, CORAL)).arrange(DOWN, buff=0.25, aligned_edge=LEFT) \
            .move_to(P(-4.4, 2.6))
        self.say("That's the bottleneck. Light can free electrons easily. What's hard is getting them out before they "
                 "fall back.")
        self.play(FadeIn(bott[0]), run_time=0.8)
        self.cue("That's the bottleneck. Light can free electrons easily.")
        self.fill(FadeIn(bott[1]), lat.animate.set_opacity(0.4))
        self.section_pause()

    # 3 ---------------------------------------------------------------- the junction
    def the_junction(self):
        self.chapter(3)
        self.clear(run_time=0.7)
        rod = RoundedRectangle(corner_radius=0.15, width=5.0, height=1.1, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                               fill_color=STRUCT_DIM, fill_opacity=0.45).move_to(P(1.4, 0.0))
        crack = VMobject(stroke_color=FG, stroke_width=2).set_points_as_corners(
            [P(1.4 + 0.12 * ((-1) ** k), 0.55 - 0.11 * k) for k in range(11)])
        yr = MathTex(r"1940", font_size=44, color=FG).move_to(P(-4.0, 1.9))
        oh = person("Russell Ohl", "Bell Labs", 0.45).move_to(P(-4.0, -0.2))
        self.say("The way out had turned up by accident, in 1940. A Bell Labs researcher, Russell Ohl, was testing a "
                 "silicon sample with a crack in the middle.")
        self.play(FadeIn(yr), FadeIn(oh), run_time=1.0)
        self.play(FadeIn(rod), run_time=0.8)
        self.fill(Create(crack))

        lp = caps("doped positive", 12, FG).next_to(rod, UP, buff=0.25).shift(LEFT * 1.3)
        ln = caps("doped negative", 12, FG).next_to(rod, UP, buff=0.25).shift(RIGHT * 1.3)
        self.say("The crack marked a border between two regions with different impurities. On one side the silicon "
                 "was doped positive, and on the other, negative.")
        self.play(Indicate(crack, color=GOLD, scale_factor=1.05), run_time=1.0)
        self.cue("The crack marked a border between two regions with different impurities.")
        self.play(FadeIn(lp), run_time=0.6)
        self.fill(FadeIn(ln))

        pn = callout("p-n junction", GOLD, 30).move_to(P(1.4, -1.6))
        one = MathTex(r"\approx 1\%", font_size=34, color=CORAL).next_to(pn, DOWN, buff=0.3)
        self.say("Ohl had made a p-n junction without meaning to. His cell was about one percent efficient, no better "
                 "than selenium.")
        self.play(FadeIn(pn), run_time=0.8)
        self.fill(Write(one))

        q = serif("What does a junction do?", 30, GOLD, italic=True).move_to(P(1.4, 2.6))
        self.say("So what does a junction actually do inside the crystal?")
        self.fill(FadeIn(q))
        self.beat()

        # build one
        self.clear(run_time=0.7)
        n, p, ln_, lp_ = junction_block()
        e_pts = scatter_points(JX0, JMID, 10, 1)
        h_pts = scatter_points(JMID, JX1, 10, 2)
        es = VGroup(*[Dot(pt, radius=0.06, color=STRUCT_ACTIVE) for pt in e_pts])
        hs = VGroup(*[hole(pt) for pt in h_pts])
        self.say("Let's build one. Add a trace of an element like arsenic to silicon, and you get spare electrons "
                 "that can move around. That's called n-type.")
        self.play(FadeIn(n), run_time=0.8)
        self.cue("Let's build one. Add a trace of an element like arsenic to silicon, and you get spare electrons "
                 "that can move around.")
        self.play(LaggedStart(*[FadeIn(d) for d in es], lag_ratio=0.1), run_time=1.0)
        self.fill(FadeIn(ln_))

        self.say("Add a trace of boron instead, and you get missing electrons, holes, that can move too. That's "
                 "p-type.")
        self.play(FadeIn(p), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(h) for h in hs], lag_ratio=0.1), run_time=1.0)
        self.fill(FadeIn(lp_))

        dep = Rectangle(width=2 * DEP, height=JY1 - JY0, stroke_width=0, fill_color=DARK_BG, fill_opacity=0.85) \
            .move_to(P(JMID, 0))
        near_e = [k for k, pt in enumerate(e_pts) if pt[0] > JMID - DEP - 0.4][:3]
        near_h = [k for k, pt in enumerate(h_pts) if pt[0] < JMID + DEP + 0.4][:3]
        while len(near_e) < 3:
            near_e.append([k for k in range(10) if k not in near_e][0])
        while len(near_h) < 3:
            near_h.append([k for k in range(10) if k not in near_h][0])
        meets = [P(JMID + 0.05, -0.7 + 0.7 * k) for k in range(3)]
        self.say("Now press the two together. Near the border, spare electrons drift across and fill holes, and the "
                 "region between empties out.")
        self.play(*[es[i].animate.move_to(meets[k]) for k, i in enumerate(near_e)],
                  *[hs[i].animate.move_to(meets[k]) for k, i in enumerate(near_h)], run_time=1.6)
        self.play(*[FadeOut(es[i]) for i in near_e], *[FadeOut(hs[i]) for i in near_h], run_time=0.5)
        for k, pt in enumerate(e_pts):
            if k not in near_e and pt[0] > JMID - DEP:
                es[k].move_to(P(JMID - DEP - 0.3, pt[1]))
        for k, pt in enumerate(h_pts):
            if k not in near_h and pt[0] < JMID + DEP:
                hs[k].move_to(P(JMID + DEP + 0.3, pt[1]))
        self.fill(FadeIn(dep))

        plus = VGroup(*[MathTex(r"+", font_size=26, color=STRUCT_ACTIVE).move_to(P(JMID - DEP / 2, y))
                        for y in (-0.7, 0, 0.7)])
        minus = VGroup(*[MathTex(r"-", font_size=26, color=FG).move_to(P(JMID + DEP / 2, y)) for y in (-0.7, 0, 0.7)])
        field = glow(Arrow(P(JMID - DEP - 0.1, -1.55), P(JMID + DEP + 0.1, -1.55), buff=0, color=STRUCT_ACTIVE,
                           stroke_width=3), STRUCT_ACTIVE)
        field_t = MathTex(r"\vec{E}", font_size=30, color=STRUCT_ACTIVE).next_to(field, DOWN, buff=0.1)
        self.say("That leaves a fixed charge on each side, and between them an electric field. It acts like a slope, "
                 "always pointing the same way.")
        self.play(FadeIn(plus), FadeIn(minus), run_time=0.9)
        self.cue("That leaves a fixed charge on each side, and between them an electric field.")
        self.play(GrowArrow(field[2]), FadeIn(field[:2]), FadeIn(field_t), run_time=0.8)
        self.fill(Indicate(field, color=STRUCT_ACTIVE, scale_factor=1.05))

        hit = P(JMID, 0.35)
        ph = wave(P(JMID + 0.3, 3.0), hit, GOLD, waves=6)
        ne = electron(hit, EMERALD)
        nh = hole(hit, FG)
        self.say("Now let a photon free an electron near that border. The field sweeps the electron to the n side, "
                 "and the hole to the p side, before they can meet again.")
        self.play(Create(ph), run_time=0.9)
        self.play(FadeOut(ph), FadeIn(ne), FadeIn(nh), run_time=0.4)
        self.cue("Now let a photon free an electron near that border.")
        self.fill(ne.animate.move_to(P(JX0 + 0.9, 0.35)), nh.animate.move_to(P(JX1 - 0.7, 0.35)))

        wire = VMobject(stroke_color=FG, stroke_width=1.6).set_points_as_corners(
            [P(JX0 + 0.5, JY1), P(JX0 + 0.5, 2.6), P(JX1 - 0.5, 2.6), P(JX1 - 0.5, JY1)])
        bulb = VGroup(Circle(radius=0.22, stroke_color=FG, stroke_width=1.4, fill_color=DARK_BG, fill_opacity=1))\
            .move_to(P((JX0 + JX1) / 2, 2.6))
        flow = ValueTracker(0.0)
        cdots = VGroup(*[Dot(radius=0.05, color=EMERALD) for _ in range(8)])

        def ride(m):
            for k, d in enumerate(m):
                d.move_to(wire.point_from_proportion((flow.get_value() + k / 8) % 1))
        cdots.add_updater(ride)
        self.say("Connect a wire from one side to the other, and the electrons flow around it, back to the holes. "
                 "That flow is the current.")
        self.play(FadeOut(ln_), FadeOut(lp_), Create(wire), FadeIn(bulb), run_time=1.0)
        self.add(cdots)
        glow_b = glow(Circle(radius=0.22, stroke_color=EMERALD, stroke_width=2).move_to(bulb), EMERALD)
        self.play(FadeIn(glow_b), flow.animate.set_value(0.5), run_time=1.0, rate_func=linear)
        self.fill(flow.animate.set_value(1.6), FadeOut(ne), FadeOut(nh), rate_func=linear)

        gate = callout("a one-way gate", EMERALD, 28).move_to(P(4.8, 0.0))
        self.say("So the junction is the one-way gate the crystal was missing. And it has to sit close to the "
                 "surface, because light fades as it goes deeper into the silicon.")
        self.play(FadeIn(gate), flow.animate.set_value(2.2), run_time=1.0, rate_func=linear)
        self.cue("So the junction is the one-way gate the crystal was missing.")
        self.fill(flow.animate.set_value(3.6), gate.animate.set_opacity(0.5), rate_func=linear)
        cdots.clear_updaters()
        self.section_pause()

    # 4 ---------------------------------------------------------------- Fuller and Pearson; the recipe
    def the_recipe(self):
        self.chapter(4)
        self.clear(run_time=0.7)
        fu = person("Calvin Fuller", "chemist", 0.5).move_to(P(-4.6, 0.8))
        pe = person("Gerald Pearson", "physicist", 0.5).move_to(P(-1.8, 0.8))
        tg = tag("silhouettes stylised, not likenesses", 11).move_to(P(-3.2, -1.15))
        self.say("Meanwhile, two other Bell Labs scientists were working with silicon. They were Calvin Fuller, a "
                 "chemist, and Gerald Pearson, a physicist.")
        self.play(FadeIn(fu), FadeIn(tg), run_time=0.9)
        self.cue("Meanwhile, two other Bell Labs scientists were working with silicon.")
        self.fill(FadeIn(pe))

        piece = cell_strip(1.8, 0.6).move_to(P(2.8, 1.4))
        ga = caps("silicon with gallium", 11, FG).next_to(piece, UP, buff=0.15)
        dip = VGroup(Line(P(1.6, 0.2), P(1.6, -1.6), color=STRUCT_ACTIVE, stroke_width=1.5),
                     Line(P(1.6, -1.6), P(4.0, -1.6), color=STRUCT_ACTIVE, stroke_width=1.5),
                     Line(P(4.0, -1.6), P(4.0, 0.2), color=STRUCT_ACTIVE, stroke_width=1.5))
        li = Rectangle(width=2.36, height=1.1, stroke_width=0, fill_color=VIOLET, fill_opacity=0.25).move_to(P(2.8, -1.03))
        li_t = caps("lithium", 11, FG).move_to(P(2.8, -1.85))
        self.say("Fuller gave Pearson a piece of silicon containing gallium. Pearson dipped it in lithium, which made "
                 "a junction close to the surface.")
        self.play(FadeIn(piece), FadeIn(ga), run_time=0.9)
        self.play(FadeIn(dip), FadeIn(li), FadeIn(li_t), run_time=0.7)
        self.play(piece.animate.move_to(P(2.8, -1.0)), FadeOut(ga), run_time=0.9)
        self.fill(piece.animate.move_to(P(2.8, 1.0)))

        mbody = Circle(radius=0.6, stroke_color=STRUCT_ACTIVE, stroke_width=1.5).move_to(P(5.4, 1.0))
        scale_arc = Arc(radius=0.45, start_angle=PI * 0.8, angle=-PI * 0.6, color=STRUCT_DIM, stroke_width=1.4) \
            .move_arc_center_to(mbody.get_center() + DOWN * 0.15)
        needle = Line(mbody.get_center() + DOWN * 0.15, mbody.get_center() + DOWN * 0.15 + P(-0.32, 0.32),
                      color=FG, stroke_width=1.8)
        leads = VGroup(Line(piece.get_right(), mbody.get_left(), color=STRUCT_ACTIVE, stroke_width=1.2))
        lamp_ = sun_icon(0.25).move_to(P(2.8, 2.8))
        beams = VGroup(*[wave(P(2.6 + 0.2 * k, 2.4), P(2.4 + 0.4 * k, 1.35), GOLD, waves=3, amp=0.06)
                         for k in range(3)])
        self.say("Then he connected a meter and shone a light on it. To their surprise, the needle jumped.")
        self.play(FadeOut(VGroup(dip, li, li_t)), FadeIn(mbody), FadeIn(scale_arc), FadeIn(needle), Create(leads),
                  run_time=1.0)
        self.play(FadeIn(lamp_), LaggedStart(*[Create(b) for b in beams], lag_ratio=0.2), run_time=0.9)
        self.fill(Rotate(needle, -PI * 0.45, about_point=needle.get_start()), rate_func=rush_from)

        ch = person("Daryl Chapin", "selenium", 0.42).move_to(P(-3.2, -2.3)).shift(UP * 0.2)
        ch_small = ch.scale(0.85)
        arrow = Arrow(pe[0].get_bottom() + DOWN * 0.6, ch_small[0].get_top() + UP * 0.05, buff=0.05, color=FG,
                      stroke_width=2, max_tip_length_to_length_ratio=0.12)
        self.say("Pearson went to Chapin and told him to stop working on selenium. Chapin switched to silicon.")
        self.play(FadeOut(tg), FadeIn(ch_small), GrowArrow(arrow), run_time=1.0)
        self.cue("Pearson went to Chapin and told him to stop working on selenium.")
        new_sub = caps("silicon", 10, EMERALD).move_to(ch_small[2])
        self.fill(Transform(ch_small[2], new_sub))
        self.section_pause()

        # lithium wanders: a cross-section
        self.clear(run_time=0.7)
        sx0, sx1, sy0, sy1 = -2.2, 2.2, -2.5, 1.7
        slab = Rectangle(width=sx1 - sx0, height=sy1 - sy0, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                         fill_color=DARK_BG, fill_opacity=1).move_to(P(0, (sy0 + sy1) / 2))
        slices = VGroup(*[Rectangle(width=sx1 - sx0 - 0.04, height=(sy1 - sy0) / 12, stroke_width=0,
                                    fill_color=GOLD, fill_opacity=0.32 * np.exp(-k / 2.2))
                          .move_to(P(0, sy1 - (k + 0.5) * (sy1 - sy0) / 12)) for k in range(12)])
        rays = VGroup(*[wave(P(x, 3.2), P(x, sy1 + 0.02), GOLD, waves=4, amp=0.07) for x in np.linspace(-1.6, 1.6, 5)])
        jy = ValueTracker(sy1 - 0.45)
        jline = always_redraw(lambda: DashedLine(P(sx0, jy.get_value()), P(sx1, jy.get_value()), dash_length=0.12,
                                                 color=EMERALD if jy.get_value() > sy1 - 1.0 else CORAL,
                                                 stroke_width=2.2))
        jlab = always_redraw(lambda: caps("junction", 11, EMERALD if jy.get_value() > sy1 - 1.0 else CORAL)
                             .next_to(P(sx1, jy.get_value()), RIGHT, buff=0.2))
        cs_t = tag("cross-section, schematic", 11).next_to(slab, DOWN, buff=0.2)
        light_t = caps("light fades with depth", 11, FAINT).next_to(slab, LEFT, buff=0.3).shift(UP * 1.2)
        self.say("Their first problem was that lithium wouldn't stay put. Even at room temperature, it crept deeper "
                 "into the silicon, and it carried the junction away from the light.")
        self.play(FadeIn(slab), FadeIn(slices), FadeIn(cs_t), LaggedStart(*[Create(r) for r in rays], lag_ratio=0.1),
                  run_time=1.2)
        self.add(jline, jlab)
        self.play(FadeIn(light_t), run_time=0.6)
        self.cue("Their first problem was that lithium wouldn't stay put.")
        self.fill(jy.animate.set_value(sy0 + 0.5), rate_func=linear)

        # the new recipe
        jline.clear_updaters()
        jlab.clear_updaters()
        layer = Rectangle(width=sx1 - sx0, height=0.16, stroke_color=EMERALD, stroke_width=1.2, fill_color=EMERALD,
                          fill_opacity=0.25).move_to(P(0, sy1 - 0.08))
        base_t = VGroup(caps("silicon with arsenic", 12, FG), caps("n-type", 10, FAINT)).arrange(DOWN, buff=0.06) \
            .move_to(P(0, -0.6))
        gas = VGroup(*[Dot(P(x, 2.5 + 0.25 * np.sin(3 * x)), radius=0.04, color=FG) for x in np.linspace(-1.9, 1.9, 14)])
        gas_t = caps("boron gas", 11, FG).next_to(gas, UP, buff=0.15)
        self.say("So they changed the recipe. They started with silicon containing arsenic, and they treated its "
                 "surface with boron gas.")
        self.play(FadeOut(jline), FadeOut(jlab), FadeOut(rays), FadeOut(light_t), FadeIn(base_t), run_time=0.9)
        self.play(FadeIn(gas), FadeIn(gas_t), run_time=0.7)
        self.fill(gas.animate.shift(DOWN * (2.5 - sy1 - 0.05)).set_opacity(0), FadeIn(layer), FadeOut(gas_t))

        thin = MathTex(r"< \tfrac{1}{10\,000}\ \text{inch}", font_size=30, color=EMERALD).next_to(layer, RIGHT, buff=0.3) \
            .shift(UP * 0.1)
        hair = Rectangle(width=0.55, height=2.6, stroke_color=FG, stroke_width=1.2, fill_color=FG, fill_opacity=0.12) \
            .move_to(P(4.8, -0.6))
        hair_t = VGroup(caps("a human hair", 11, FG), tag("not to scale", 10)).arrange(DOWN, buff=0.06) \
            .next_to(hair, DOWN, buff=0.15)
        self.say("The boron formed a layer less than one ten-thousandth of an inch thick. That's far thinner than a "
                 "human hair.")
        self.play(Indicate(layer, color=EMERALD, scale_factor=1.02), Write(thin), run_time=1.2)
        self.fill(FadeIn(hair), FadeIn(hair_t))

        top_c = Rectangle(width=0.5, height=0.12, stroke_width=0, fill_color=FG, fill_opacity=0.9) \
            .move_to(P(-1.4, sy1 + 0.06))
        bot_c = Rectangle(width=sx1 - sx0, height=0.12, stroke_width=0, fill_color=FG, fill_opacity=0.9) \
            .move_to(P(0, sy0 - 0.06))
        contact_t = caps("electrical contacts", 11, FG).next_to(top_c, UP, buff=0.18)
        self.say("Getting good electrical contacts onto the silicon was another struggle. But with the arsenic and "
                 "boron cells, they finally managed it.")
        self.play(FadeOut(hair), FadeOut(hair_t), FadeOut(thin), FadeIn(top_c), FadeIn(bot_c), FadeIn(contact_t),
                  run_time=1.0)
        self.cue("Getting good electrical contacts onto the silicon was another struggle.")
        jfinal = glow(DashedLine(P(sx0, sy1 - 0.16), P(sx1, sy1 - 0.16), dash_length=0.12, color=EMERALD,
                                 stroke_width=2.2), EMERALD)
        self.fill(FadeIn(jfinal), cs_t.animate.set_opacity(0.6))
        self.section_pause()

    # 5 ---------------------------------------------------------------- April 1954
    def the_unveiling(self):
        self.chapter(5)
        self.clear(run_time=0.7)
        when = VGroup(MathTex(r"\text{April}\ 1954", font_size=36, color=FG),
                      caps("Murray Hill, New Jersey", 13, FAINT)).arrange(DOWN, buff=0.15).move_to(P(-4.4, 2.6))
        pan = panel(4, 3).move_to(P(-3.4, -0.2))
        fw = ferris(0.8).move_to(P(1.0, 0.3))
        tx = transmitter(1.0).move_to(P(4.4, -0.2))
        w1 = Line(pan.get_right(), fw[0][2].get_left(), color=STRUCT_ACTIVE, stroke_width=1.2)
        self.say("Bell Labs announced the solar cell in April 1954, at Murray Hill, New Jersey.")
        self.play(FadeIn(when), FadeIn(pan, lag_ratio=0.05), run_time=1.3)
        self.fill(Indicate(pan[0], color=STRUCT_ACTIVE, scale_factor=1.02))

        w2 = Line(fw[0][2].get_right(), tx[0].get_left(), color=STRUCT_ACTIVE, stroke_width=1.2)
        self.say("A panel of the new cells turned a small toy Ferris wheel. It also powered a radio transmitter.")
        self.play(Create(w1), FadeIn(fw), run_time=0.9)
        spin(fw, 0.7)
        self.cue("A panel of the new cells turned a small toy Ferris wheel.")
        self.play(Create(w2), FadeIn(tx[:2]), run_time=0.8)
        self.fill(LaggedStart(*[Create(a) for a in tx[2]], lag_ratio=0.3))

        six = MathTex(r"\approx 6\%", font_size=56, color=EMERALD).move_to(P(1.0, 2.5))
        fifteen = MathTex(r"\approx 15\times\ \text{earlier devices}", font_size=28, color=FG).next_to(six, RIGHT,
                                                                                                    buff=0.4)
        self.say("The cells turned about six percent of the sunlight into electrical power. That's roughly fifteen "
                 "times better than the earlier devices.")
        self.play(FadeOut(when), Write(six), run_time=1.0)
        self.cue("The cells turned about six percent of the sunlight into electrical power.")
        self.fill(FadeIn(fifteen))
        fw.clear_updaters()

        # a hundred units again
        self.clear(run_time=0.7)
        g1 = hundred(SELENIUM_PCT).move_to(P(-3.2, -0.2))
        g2 = hundred(SILICON_PCT).move_to(P(3.2, -0.2))
        for i in range(SELENIUM_PCT, 100):
            g1[i].set_fill(CORAL, 0.45)
        for i in range(SILICON_PCT, 100):
            g2[i].set_fill(STRUCT_DIM, 0.6)
        div = Line(P(0, 2.4), P(0, -2.6), color=STRUCT_DIM, stroke_width=1.2)
        l1 = VGroup(caps("selenium", 14, CORAL), MathTex(r"1", font_size=40, color=CORAL)).arrange(RIGHT, buff=0.3) \
            .next_to(g1, UP, buff=0.3)
        l2 = VGroup(caps("silicon, 1954", 14, EMERALD), MathTex(r"6", font_size=40, color=EMERALD)) \
            .arrange(RIGHT, buff=0.3).next_to(g2, UP, buff=0.3)
        self.say("Back to our hundred units of sunlight. Selenium kept about one of them. The silicon cell kept six.")
        self.play(FadeIn(g1, lag_ratio=0.01), Create(div), run_time=1.0)
        self.play(FadeIn(l1), run_time=0.6)
        self.cue("Back to our hundred units of sunlight. Selenium kept about one of them.")
        self.fill(FadeIn(g2, lag_ratio=0.01), FadeIn(l2))

        gone = [m for m in self.mobjects if m is not self.dots and m is not self.tracker]
        qt = serif("\u201cmay mark the beginning of a new era\u201d", 34, FG, italic=True).move_to(P(0, 0.6))
        rule = Line(qt.get_corner(DL), qt.get_corner(DR), color=GOLD, stroke_width=1.5).shift(DOWN * 0.15)
        src = caps("The New York Times, 1954", 12, FAINT).next_to(rule, DOWN, buff=0.35)
        self.say("The New York Times carried the story on its front page. The paper wrote that the silicon cell may mark the beginning of a new era.")
        self.play(*[FadeOut(m) for m in gone], run_time=0.6)
        self.play(FadeIn(qt), run_time=1.0)
        self.fill(Create(rule), FadeIn(src))

        sq = Square(2.2, stroke_color=STRUCT_ACTIVE, stroke_width=1.5, fill_color=STRUCT_DIM, fill_opacity=0.35) \
            .move_to(P(3.6, -0.6))
        sq_t = caps("one square yard", 11, FG).next_to(sq, DOWN, buff=0.2)
        fifty = MathTex(r"\approx 50\ \text{W}", font_size=36, color=EMERALD).move_to(sq)
        ten = VGroup(caps("hoped for", 12, FAINT), MathTex(r"10\%", font_size=40, color=FG)).arrange(DOWN, buff=0.15) \
            .move_to(P(-3.6, -0.6))
        est = tag("Bell Labs estimates reported in 1954", 11).move_to(P(0, -2.8))
        self.say("Bell's scientists believed the figure could be raised to ten percent. By one estimate, cells "
                 "covering a square yard could produce about fifty watts.")
        self.play(VGroup(qt, rule, src).animate.scale(0.7).move_to(P(0, 2.6)), FadeIn(ten), FadeIn(est), run_time=1.0)
        self.cue("Bell's scientists believed the figure could be raised to ten percent.")
        self.fill(FadeIn(sq), FadeIn(sq_t), Write(fifty))
        self.section_pause()

    # 6 ---------------------------------------------------------------- where it worked first, and the limit
    def the_limits(self):
        self.chapter(6)
        self.clear(run_time=0.7)
        cost = callout("expensive", CORAL, 30).move_to(P(0, 2.7))
        self.say("But the cells were expensive to make. For years, they made sense only in places with no other "
                 "practical way to get electrical power.")
        self.play(FadeIn(cost), run_time=0.9)
        p1 = pole(1.7).move_to(P(-4.6, -0.6))
        pan1 = panel(2, 2, 0.4, 0.3).scale(0.8).next_to(p1, RIGHT, buff=0.0).shift(UP * 0.6)
        orbit = Ellipse(width=2.6, height=1.0, stroke_color=STRUCT_DIM, stroke_width=1.2).move_to(P(0, -0.1))
        sat = satellite(0.3).move_to(orbit.point_from_proportion(0))
        rad = radio_set(0.9).move_to(P(4.6, -0.4))
        self.fill(FadeIn(p1), FadeIn(pan1), cost.animate.set_opacity(0.6))

        t1 = VGroup(caps("rural telephone relay", 11, FG), caps("Americus, Georgia", 10, FAINT)) \
            .arrange(DOWN, buff=0.08).next_to(p1, DOWN, buff=0.3)
        self.say("One of the first field trials powered a rural telephone relay in Americus, Georgia. That was "
                 "exactly the kind of job Chapin had in mind.")
        self.play(FadeIn(t1), run_time=0.8)
        self.fill(Indicate(pan1, color=EMERALD, scale_factor=1.05))

        t2 = VGroup(caps("Vanguard 1", 11, FG), MathTex(r"1958", font_size=26, color=FAINT)).arrange(DOWN, buff=0.08) \
            .next_to(orbit, DOWN, buff=0.95)
        self.say("In 1958, Vanguard 1 became the first satellite powered by sunlight. Within a few years, solar cells "
                 "were common on satellites.")
        self.play(Create(orbit), FadeIn(sat), FadeIn(t2), run_time=1.0)
        self.fill(MoveAlongPath(sat, orbit.copy()), rate_func=linear)

        t3 = caps("small electronics", 11, FG).next_to(rad, DOWN, buff=0.3)
        self.say("They also found a niche in small electronics, like transistor radios.")
        self.play(FadeIn(rad), FadeIn(t3), run_time=0.8)
        self.fill(Indicate(rad[2], color=EMERALD, scale_factor=1.1))

        q = serif("Why not keep all hundred?", 30, GOLD, italic=True).move_to(P(0, 2.7))
        self.say("So why not keep improving silicon until it keeps all hundred units?")
        self.fill(FadeOut(cost), FadeIn(q))
        self.beat()

        # the Sun's colours against silicon's gap (Planck at 5,778 K: an illustration, not measured sunlight)
        gone = [m for m in self.mobjects if m is not self.dots and m is not self.tracker]
        ax = Axes(x_range=[250, 2500, 250], y_range=[0, 1.1, 0.5], x_length=9.0, y_length=4.0, tips=False,
                  axis_config={"color": STRUCT_DIM, "stroke_width": 1.4, "include_ticks": False}).move_to(P(0.6, -0.3))
        peak = max(planck_nm(x) for x in np.linspace(250, 2500, 400))
        curve = ax.plot(lambda x: planck_nm(x) / peak, x_range=[250, 2500, 5], color=FG, stroke_width=2.2)
        xl = caps("wavelength", 10, FAINT).next_to(ax.x_axis, DOWN, buff=0.2)
        cut = DashedLine(ax.c2p(CUTOFF_NM, 0), ax.c2p(CUTOFF_NM, 1.05), dash_length=0.1, color=GOLD, stroke_width=2)
        cut_t = MathTex(r"E_g:\ \approx 1100\ \text{nm}", font_size=26, color=GOLD).next_to(cut.get_end(), RIGHT, buff=0.15)
        through = ax.get_area(curve, x_range=[CUTOFF_NM, 2500], color=CORAL, opacity=0.35)
        absorbed = ax.get_area(curve, x_range=[250, CUTOFF_NM], color=STRUCT_ACTIVE, opacity=0.3)
        thr_t = caps("passes straight through", 11, CORAL).move_to(ax.c2p(1850, 0.55))
        abs_t = caps("absorbed, extra lost as heat", 11, STRUCT_ACTIVE).move_to(ax.c2p(620, 1.13))
        ill = tag("sunlight drawn as a 5,800-degree glow: illustration", 11).next_to(xl, DOWN, buff=0.12)
        self.say("Go back to the shelf. Photons below the gap pass straight through, and photons above it waste their "
                 "extra energy as heat.")
        self.play(*[FadeOut(m) for m in gone], run_time=0.6)
        self.play(Create(ax), FadeIn(xl), FadeIn(ill), run_time=0.8)
        self.play(Create(curve), run_time=1.2)
        self.play(Create(cut), FadeIn(cut_t), run_time=0.7)
        self.cue("Go back to the shelf. Photons below the gap pass straight through,")
        self.play(FadeIn(through), FadeIn(thr_t), run_time=0.8)
        self.fill(FadeIn(absorbed), FadeIn(abs_t))

        forty = VGroup(caps("best research cells today", 12, FG), MathTex(r"> 40\%", font_size=44, color=EMERALD)) \
            .arrange(DOWN, buff=0.15).move_to(P(4.6, 2.4))
        self.say("Sunlight is a mix of every color, so a single junction always loses some at both ends. Today, the "
                 "best research cells have passed forty percent.")
        self.play(Indicate(through, color=CORAL, scale_factor=1.0), Indicate(absorbed, color=STRUCT_ACTIVE,
                                                                             scale_factor=1.0), run_time=1.2)
        self.cue("Sunlight is a mix of every color, so a single junction always loses some at both ends.")
        self.fill(FadeIn(forty, shift=UP * 0.1))
        self.section_pause()

    # 7 ---------------------------------------------------------------- try it yourself
    def try_it(self):
        self.chapter(7)
        self.clear(run_time=0.7)
        head = caps("try it yourself", 14, EMERALD).move_to(P(0, 3.1))
        pan = panel(3, 2).move_to(P(-3.0, 0.0))
        m = meter(1.0).move_to(P(2.6, -0.2))
        leads = VGroup(Line(pan.get_right() + UP * 0.2, m[0].get_left() + UP * 0.3, color=CORAL, stroke_width=1.4),
                       Line(pan.get_right() + DOWN * 0.2, m[0].get_left() + DOWN * 0.3, color=FG, stroke_width=1.4))
        sun = sun_icon(0.35).move_to(P(-5.6, 2.4))
        ill = tag("readings drawn as bars: illustration", 11).next_to(m, DOWN, buff=0.2)
        self.say("You can test the junction yourself, with a small solar panel and a cheap multimeter. Measure its "
                 "voltage and its current in full sun, in shade, and under a desk lamp.")
        self.play(FadeIn(head), FadeIn(pan), FadeIn(m), Create(leads), FadeIn(ill), run_time=1.2)
        self.cue("You can test the junction yourself, with a small solar panel and a cheap multimeter.")
        self.play(FadeIn(sun), run_time=0.5)
        self.play(m[2].animate.stretch_to_fit_height(1.05, about_edge=DOWN),
                  m[3].animate.stretch_to_fit_height(1.05, about_edge=DOWN), run_time=0.8)
        self.play(sun.animate.set_stroke(opacity=0.25), m[2].animate.stretch_to_fit_height(0.85, about_edge=DOWN),
                  m[3].animate.stretch_to_fit_height(0.3, about_edge=DOWN), run_time=1.0)
        self.fill(sun.animate.set_stroke(opacity=1))

        card = Rectangle(width=pan.width / 2 + 0.05, height=pan.height + 0.1, stroke_color=FG, stroke_width=1.2,
                         fill_color=FAINT, fill_opacity=0.95).move_to(pan.get_left() + RIGHT * (pan.width / 4))
        self.say("Then cover part of it with card, or tilt it away from the light, one step at a time. Write down both "
                 "readings, and see which one changes most.")
        self.play(FadeIn(card, shift=RIGHT * 0.3), run_time=0.9)
        self.play(FadeOut(card), run_time=0.6)
        self.play(Rotate(pan, 0.6, axis=UP), run_time=1.0)
        rows = VGroup(*[caps(t, 10, FG) for t in ("full sun", "shade", "desk lamp", "half covered", "tilted")]) \
            .arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P(5.6, 0.4))
        self.fill(Rotate(pan, -0.6, axis=UP), FadeIn(rows, lag_ratio=0.2))

        ph = wave(P(-4.6, 2.2), pan.get_center() + UP * 0.3, GOLD, waves=6)
        self.say("Every reading tells the same story. Each photon that clears the gap near the junction can push one "
                 "electron around your circuit.")
        self.play(Create(ph), run_time=0.9)
        self.fill(FadeOut(ph), Indicate(m[3], color=EMERALD, scale_factor=1.05))
        self.section_pause()

    # 8 ---------------------------------------------------------------- the close
    def the_sky(self):
        self.chapter(8)
        self.clear(run_time=0.8)
        poles = VGroup(*[pole(1.7).move_to(P(-5.0 + 2.6 * k, -1.0)) for k in range(4)])
        wires = VGroup(*[Line(poles[k][1].get_center(), poles[k + 1][1].get_center(), color=FG, stroke_width=1.1)
                         for k in range(3)])
        pan = panel(2, 2, 0.45, 0.32).next_to(poles[1][0], RIGHT, buff=0.02).shift(UP * 0.45)
        sun = sun_icon(0.45).move_to(P(4.4, 2.6))
        self.say("Chapin wanted a power source for telephone equipment far from any wire, in places where batteries "
                 "failed. What he got was a strip of silicon that only needed the sky.")
        self.play(Create(poles), Create(wires), run_time=1.4)
        self.cue("Chapin wanted a power source for telephone equipment far from any wire, in places where batteries "
                 "failed.")
        self.fill(FadeIn(pan), FadeIn(sun))

        rays = VGroup(*[wave(sun.get_center() + P(-0.5 - 0.2 * k, -0.3 - 0.2 * k), pan.get_center() + P(0.4, 0.4 - 0.1 * k),
                             GOLD, waves=8, amp=0.07) for k in range(3)])
        jn = glow(Line(pan.get_corner(UL) + DOWN * 0.08, pan.get_corner(UR) + DOWN * 0.08, color=EMERALD,
                       stroke_width=2), EMERALD)
        self.say("Most solar panels on roofs today still work the same way. A junction sits close to "
                 "the surface, waiting for the next photon.")
        self.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.25), run_time=1.4)
        self.fill(FadeIn(jn))
        self.section_pause()

        final = VGroup(pan, jn, rays, sun)
        self.say("If this breakdown earned a like, subscribe for more engineering stories from first principles.")
        self.fill(FadeOut(poles), FadeOut(wires), rays.animate.set_opacity(0.7))
        self.end_screen_hold(keep=final)


# ---------------------------------------------------------------- the Short (9:16)
HOOK_Y, HERO_Y = 2.45, 0.2


class SolarCellShort(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels. Tease, don't resolve: it stops on the question.
    Safe-zone captions are burnt in (Reels have no caption upload); the full episode has none."""

    GUIDES = False

    def construct(self):
        self.dark_setup(vertical=True)
        if self.GUIDES:
            self.add(safe_guides().set_z_index(50))
        cap = SafeCaptions(self)
        l1 = Text("One percent", font=DARK_SERIF, font_size=28, color=FG)
        l2 = Text("of the sunlight", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.12)
        ul = Line(l1.get_corner(DL), l1.get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.08)
        hook = VGroup(g, ul)
        if hook.width > SAFE_W - 0.3:
            hook.scale_to_fit_width(SAFE_W - 0.3)
        hook.move_to([SAFE_CENTER_X, HOOK_Y, 0])
        grid = hundred(0, size=0.2, buff=0.05)
        grid.scale_to_fit_width(SAFE_W - 0.6).move_to([SAFE_CENTER_X, HERO_Y, 0])
        self.add(hook, grid)

        strip = cell_strip(2.6, 0.6).move_to([SAFE_CENTER_X, HERO_Y + 0.4, 0])
        mb = Circle(radius=0.45, stroke_color=STRUCT_ACTIVE, stroke_width=1.5).move_to([SAFE_CENTER_X, HERO_Y - 0.85, 0])
        nd = Line(mb.get_center() + DOWN * 0.1, mb.get_center() + DOWN * 0.1 + P(-0.25, 0.25), color=FG,
                  stroke_width=1.8)
        beams = VGroup(*[wave(P(-1.0 + 0.5 * k, HERO_Y + 1.75), P(-0.8 + 0.5 * k, HERO_Y + 0.75), GOLD, waves=3,
                              amp=0.06) for k in range(4)])
        q = MathTex(r"?", font_size=80, color=GOLD).move_to([SAFE_CENTER_X, HERO_Y - 0.85, 0])

        cap.say("In 1953, Daryl Chapin at Bell Labs needed power for telephone equipment in remote places. The best solar "
                "cells of the day kept only about one percent of the sunlight.",
                on={"The best solar": [grid[0].animate.set_fill(EMERALD, 0.9).set_stroke(EMERALD)],
                    "percent of the": [LaggedStart(*[grid[i].animate.set_fill(CORAL, 0.5) for i in range(1, 100)],
                                                   lag_ratio=0.01)]})
        self.play(Indicate(grid[0], color=EMERALD, scale_factor=1.6), run_time=0.8)
        self.vo_wait()
        self.wait(1.2)

        cap.say("Then two colleagues tried a sliver of silicon treated with lithium. Under a light, the meter jumped.",
                on={"Then two": [FadeOut(grid), FadeIn(strip), FadeIn(mb), FadeIn(nd)],
                    "Under a light": [LaggedStart(*[Create(b) for b in beams], lag_ratio=0.2)]})
        self.play(Rotate(nd, -PI * 0.45, about_point=nd.get_start()), rate_func=rush_from, run_time=0.6)
        self.vo_wait()
        self.wait(1.2)

        cap.say("What was hiding inside that crystal? The full story is on the channel.",
                on={"What was": [FadeOut(VGroup(mb, nd)), FadeIn(q, scale=1.3)]})
        self.play(beams.animate.set_opacity(0.4), run_time=0.6)
        self.vo_wait()
        self.wait(1.0)
        self.play(FadeOut(VGroup(hook, strip, q, beams)), run_time=0.5)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class SolarCellShortSafeCheck(SolarCellShort):
    """The same Short with kit/shorts.py's safe area drawn on top, for checking stills (never shipped)."""
    GUIDES = True


class SolarCellReelCover(ShortScene):
    """The Short's cover (1080 x 1920): 2-4 word hook with one gold underline, the strip with light arriving and a
    glowing current, centred inside the safe area; the lower third left clear."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("LIGHT IN,", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        l2 = Text("CURRENT OUT", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([SAFE_CENTER_X, 2.3, 0])
        strip = cell_strip(2.8, 0.6).move_to([SAFE_CENTER_X, -0.3, 0])
        beams = VGroup(*[wave(P(-1.2 + 0.55 * k, 1.2), P(-1.0 + 0.55 * k, 0.05), STRUCT_ACTIVE, waves=3, amp=0.07)
                         for k in range(4)])
        cur = VMobject(stroke_color=EMERALD, stroke_width=2.4).set_points_as_corners(
            [P(1.4, -0.3), P(1.5, -0.3), P(1.5, -1.0), P(-1.5, -1.0), P(-1.5, -0.3), P(-1.4, -0.3)])
        self.add(strip, beams, glow(cur, EMERALD), head)


# ---------------------------------------------------------------- thumbnails (template A: split comparison)
def _thumb(hook_lines, accent_word):
    """Selenium's hundred units on the left (one kept, coral), silicon's on the right (six kept, emerald), split by a
    thin divider; the hook across the top with one gold underline. Material from the first half of the script."""
    g = VGroup()
    g1 = hundred(1, size=0.26, buff=0.06).move_to(P(-3.3, -0.9))
    g2 = hundred(6, size=0.26, buff=0.06).move_to(P(3.3, -0.9))
    for i in range(1, 100):
        g1[i].set_fill(CORAL, 0.4)
    for i in range(6, 100):
        g2[i].set_fill(STRUCT_DIM, 0.55)
    glow6 = VGroup(*[glow(g2[i].copy().set_fill(opacity=0).set_stroke(EMERALD, 2), EMERALD) for i in range(6)])
    div = Line(P(0, 1.3), P(0, -3.3), color=STRUCT_DIM, stroke_width=1.5)
    m1 = MathTex(r"1\%", font_size=80, color=CORAL).next_to(g1, LEFT, buff=0.35)
    m2 = MathTex(r"6\%", font_size=80, color=EMERALD).next_to(g2, RIGHT, buff=0.35)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=92, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(RIGHT, buff=0.4)
    words.scale_to_fit_width(min(words.width, 12.0)).move_to(P(0, 2.6))
    tgt = next(w for w in words if w.text.replace(" ", "") == accent_word.replace(" ", ""))
    ul = Line(tgt.get_corner(DL), tgt.get_corner(DR), color=GOLD, stroke_width=6).shift(DOWN * 0.16)
    g.add(div, g1, g2, glow6, m1, m2, words, ul)
    return g


class SolarCellThumb(Scene):
    """A: template A (split comparison, selenium 1 % vs silicon 6 %), hook 'Same Sun, Six Times' (A/B variable:
    the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Same Sun,", "Six Times"], "Six Times"))


class SolarCellThumbB(Scene):
    """B: template A, hook 'Six, Not One' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Six,", "Not One"], "Six,"))
