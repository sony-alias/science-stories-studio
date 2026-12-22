"""I020 One Changed Rod: The Hyatt Regency Walkways (v2 dark-mode engine, kit/dark_mode.py).

Kansas City, July 17, 1981: the fourth-floor walkway of the Hyatt Regency atrium falls onto the second-floor walkway
and both fall to the crowded floor. Wayne Lischka, an engineer working with the Kansas City Star, finds that the
hanger rods were changed during construction: one long rod per hanger became two shorter ones. The mechanism is the
load path and the free-body diagram: the change essentially doubled the load on the fourth-floor box beam-hanger rod
connection, which even as designed reached only about 60 percent of the strength the Kansas City code expected.

Story after Henry Petroski, To Engineer Is Human: The Role of Failure in Successful Design (1985), credited for the
story (chapter "Accidents Waiting to Happen"); the book itself was not consulted directly. Facts are checked against
NBS BSS 143 (1982), NIST, Wikipedia, ASCE Civil Engineering (2007), STRUCTURE (2014), the Online Ethics Center,
pulitzer.org and others: see episodes/I020_script.md. The victims are treated with care; the focus is the lesson.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I020_hyatt_walkways.py HyattWalkways
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I020_hyatt_walkways/1080p30/HyattWalkways.mp4 out/I020_hyatt_walkways.mp4
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I020_hyatt_walkways.py HyattShort
Cover:   manim -qh -s -r 1080,1920 episodes/I020_hyatt_walkways.py HyattReelCover
Thumbs:  manim -qh -s -r 1920,1080 episodes/I020_hyatt_walkways.py HyattThumb   (and HyattThumbB)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker
from proj3d import *  # noqa: E402,F401,F403  Cam3D, Model3D
from shorts import *  # noqa: E402,F401,F403  Shorts safe area, SafeCaptions, end_card

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    "Hyatt Regency": "hˈaɪət ɹˈiːdʒənsi",
    "Hyatt": "hˈaɪət",
    "Kansas City Star": "Kansas City Star",
    "Kansas City": "Kansas City",
    "Missouri": "mɪzˈʊɹi",
    "Missouri's": "mɪzˈʊɹiz",
    "Wayne Lischka": "wˈeɪn lˈɪʃkə",
    "Lischka": "lˈɪʃkə",
    "City Hall": "City Hall",
    "Pulitzer Prize": "pˈʊlɪtsɚ pɹˈaɪz",
    "National Bureau of Standards": "National Bureau of Standards",
    "Havens Steel": "hˈeɪvənz stˈiːl",
    "Jack Gillum's": "dʒˈæk ɡˈɪləmz",
    "Jack Gillum": "dʒˈæk ɡˈɪləm",
    "The Star": "The Star",
    "The Bureau": "The Bureau",
    "Gillum's": "ɡˈɪləmz",
    "Gillum": "ɡˈɪləm",
    "Daniel Duncan": "Daniel Duncan",
    "Henry Petroski": "hˈɛnɹi pətɹˈɑːski",
    "Petroski's": "pətɹˈɑːskiz",
    "Petroski": "pətɹˈɑːski",
    "To Engineer Is Human": "To Engineer Is Human",
    "July": "July",
    "Friday": "Friday",
    "American": "American",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.


def P(x, y):
    return np.array([x, y, 0.0])


# ---------------------------------------------------------------- the numbers, checked at render time
OPENED = "July 1980"           # hotel opened July 1, 1980 (Wikipedia; ASCE "July 1980"; OEC chronology)
COLLAPSE = "July 17, 1981"     # (NIST; Wikipedia; OEC). A Friday:
import datetime as _dt         # noqa: E402
assert _dt.date(1981, 7, 17).weekday() == 4
ATRIUM_FT = (117, 145, 50)     # about 117 ft x 145 ft, 50 ft high (OEC, quoting the investigation report)
CROWD = 1600                   # "about 1,600 people" in the atrium (Wikipedia, citing NBS)
DEAD = 114                     # Wikipedia; ASCE ("killing 114 people"); OEC ("114 dead"). NBS's 1982 summary
#                                gave 113, an early count; the narration follows the widely cited final figure.
INJURED_MIN = 200              # "in excess of 200" (OEC); 216 (Wikipedia). Narrated "more than two hundred"
ROD_IN = 1.25                  # 1 1/4 in hanger rods (NBS BSS 143, Table 5.10; Wikipedia)
OFFSET_IN = 4                  # upper rod segment offset about 4 in inward (OEC, quoting NBS). "a few inches"
DESIGN_KIPS = 20.3             # design load per second-floor hanger rod (OEC and Wikibooks, quoting NBS)
CODE_FACTOR = 1.67             # code-expected ultimate = 1.67 x design load = 33.9 kips (OEC, quoting NBS)
assert abs(CODE_FACTOR * DESIGN_KIPS - 33.9) < 0.05
ORIGINAL_PCT = 60              # original detail "approximately 60 percent" of code-expected (NBS BSS 143 abstract)
ASBUILT_PCT = 30               # as-built "an estimated 30 percent" of the mandated minimum (ASCE 2007; Wikipedia).
assert abs(ORIGINAL_PCT / 2 - ASBUILT_PCT) < 1     # doubling the load halves the ratio
COLLAPSE_LOAD_PCT = 31         # load at collapse "only 31 percent" of code-expected ultimate (NBS abstract): narrated
#                                "less than a third"
assert COLLAPSE_LOAD_PCT < 100 / 3
PULITZER = 1982                # Kansas City Star and Times, Local General or Spot News Reporting (pulitzer.org)
BOOK_YEAR = 1985               # St. Martin's Press first edition (CMU library record)

# ---------------------------------------------------------------- type helpers
def serif(text, size=24, color=FG, italic=False, bold=False):
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC if italic else NORMAL,
                weight=BOLD if bold else NORMAL)


def person(name, sub, scale=0.5):
    sil = dark_silhouette(scale)
    nm = serif(name, 20, FG).next_to(sil, DOWN, buff=0.14)
    sb = caps(sub, 10, FAINT).next_to(nm, DOWN, buff=0.07)
    return VGroup(sil, nm, sb)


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


def force(start, end, label, color=FG, size=30, side=RIGHT, glowing=False, width=3.0):
    """A force arrow with a MathTex label beside it."""
    a = Arrow(start, end, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.25,
              tip_length=0.18)
    t = MathTex(label, font_size=size, color=color).next_to(a, side, buff=0.14)
    body = glow(a, color) if glowing else a
    return VGroup(body, t)


# ---------------------------------------------------------------- blueprint parts
def channel(w=1.15, h=0.8, t=0.12, side=-1):
    """One C-channel seen end-on; side=-1 opens to the right (left channel), +1 opens to the left."""
    s = side
    pts = [(0, h), (s * w, h), (s * w, -h), (0, -h), (0, -h + t), (s * (w - t), -h + t), (s * (w - t), h - t),
           (0, h - t)]
    return Polygon(*[P(x, y) for x, y in pts], stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_DIM,
                   fill_opacity=0.85)


def box_beam_section(gap=0.1):
    """Two channels welded toe to toe (end-on), with weld beads where the toes meet. [0] left, [1] right, [2] top
    weld, [3] bottom weld."""
    left = channel(side=-1).shift(LEFT * gap / 2)
    right = channel(side=1).shift(RIGHT * gap / 2)
    wt = VGroup(Dot(P(0, 0.8), radius=0.07, color=FG), Dot(P(0, 0.68), radius=0.06, color=FG))
    wb = VGroup(Dot(P(0, -0.8), radius=0.07, color=FG), Dot(P(0, -0.68), radius=0.06, color=FG))
    return VGroup(left, right, wt, wb)


def nut(center, w=0.62, h=0.26, color=FG):
    body = Rectangle(width=w, height=h, stroke_color=color, stroke_width=1.6, fill_color=DARK_BG, fill_opacity=1)
    flats = VGroup(Line(P(-w / 6, h / 2), P(-w / 6, -h / 2), color=color, stroke_width=1),
                   Line(P(w / 6, h / 2), P(w / 6, -h / 2), color=color, stroke_width=1))
    return VGroup(body, flats).move_to(center)


def washer(center, w=0.95, h=0.08):
    return Rectangle(width=w, height=h, stroke_color=STRUCT_ACTIVE, stroke_width=1.2, fill_color=STRUCT_DIM,
                     fill_opacity=1).move_to(center)


def rod(top, bottom, w=0.16):
    """A threaded hanger rod between two points (vertical)."""
    r = Rectangle(width=w, height=abs(top[1] - bottom[1]), stroke_color=FG, stroke_width=1.2, fill_color=STRUCT_DIM,
                  fill_opacity=1).move_to((np.asarray(top) + np.asarray(bottom)) / 2)
    return r


ELEV_Y = {"ceiling": 2.55, "four": 0.55, "two": -1.75}


def elevation(kind="design", x=0.0, s=1.0):
    """A schematic side view of one hanger: ceiling, the fourth-floor and second-floor box beams, the rod(s), the nuts.
    kind 'design': one continuous rod; 'built': an upper rod to the fourth floor and a separate lower rod, offset.
    Returns a VGroup with named sub-parts as attributes."""
    bw, bh = 1.3, 0.34
    g = VGroup()
    ceil = VGroup(Line(P(x - 1.2, ELEV_Y["ceiling"]), P(x + 1.2, ELEV_Y["ceiling"]), color=STRUCT_ACTIVE,
                       stroke_width=2.2),
                  *[Line(P(x - 1.1 + 0.2 * k, ELEV_Y["ceiling"]), P(x - 0.95 + 0.2 * k, ELEV_Y["ceiling"] + 0.15),
                         color=STRUCT_ACTIVE, stroke_width=0.9, stroke_opacity=0.6) for k in range(12)])
    b4 = Rectangle(width=bw, height=bh, stroke_color=STRUCT_ACTIVE, stroke_width=1.5, fill_color=STRUCT_DIM,
                   fill_opacity=0.85).move_to(P(x, ELEV_Y["four"]))
    b2 = b4.copy().move_to(P(x, ELEV_Y["two"]))
    def deck(y):
        return VGroup(Line(P(x - 1.2, y + bh / 2 - 0.02), P(x - bw / 2, y + bh / 2 - 0.02), color=FG, stroke_width=2.4),
                      Line(P(x + bw / 2, y + bh / 2 - 0.02), P(x + 1.2, y + bh / 2 - 0.02), color=FG, stroke_width=2.4))
    d4 = deck(ELEV_Y["four"])
    d2 = deck(ELEV_Y["two"])
    if kind == "design":
        r_up = rod(P(x, ELEV_Y["ceiling"]), P(x, ELEV_Y["two"] - bh / 2 - 0.22))
        r_lo = VGroup()
        n4 = nut(P(x, ELEV_Y["four"] - bh / 2 - 0.08), 0.36, 0.14)
        n2 = nut(P(x, ELEV_Y["two"] - bh / 2 - 0.08), 0.36, 0.14)
        n4b = VGroup()
    else:
        dx = 0.22
        r_up = rod(P(x - dx, ELEV_Y["ceiling"]), P(x - dx, ELEV_Y["four"] - bh / 2 - 0.22))
        r_lo = rod(P(x + dx, ELEV_Y["four"] + bh / 2 + 0.22), P(x + dx, ELEV_Y["two"] - bh / 2 - 0.22))
        n4 = nut(P(x - dx, ELEV_Y["four"] - bh / 2 - 0.08), 0.36, 0.14)
        n4b = nut(P(x + dx, ELEV_Y["four"] + bh / 2 + 0.08), 0.36, 0.14)
        n2 = nut(P(x + dx, ELEV_Y["two"] - bh / 2 - 0.08), 0.36, 0.14)
    l4 = caps("4th floor", 10, FAINT).next_to(b4, LEFT, buff=0.18)
    l2 = caps("2nd floor", 10, FAINT).next_to(b2, LEFT, buff=0.18)
    g.add(ceil, d4, d2, b4, b2, r_up, r_lo, n4, n4b, n2, l4, l2)
    g.ceil, g.b4, g.b2, g.r_up, g.r_lo, g.n4, g.n4b, g.n2 = ceil, b4, b2, r_up, r_lo, n4, n4b, n2
    g.labels = VGroup(l4, l2)
    if s != 1.0:
        g.scale(s, about_point=P(x, 0))
    return g


# ---------------------------------------------------------------- the atrium in 3D (schematic)
# World units are feet: x along the walkways, y across the atrium, z up. Atrium about 117 x 145 ft and 50 ft high
# (OEC). Walkways about 120 ft long (Wikipedia). Floor heights and walkway width are NOT documented in the sources
# read, so they are drawn approximately and the picture is tagged "schematic, proportions approximate".
WALK_L, WALK_W = 120.0, 8.0
Z2, Z3, Z4, ROOF = 14.0, 24.0, 34.0, 50.0
HANG_X = (-40.0, 0.0, 40.0)      # three box beams, a rod at each end: "three pairs of rods" (Wikipedia)


def walkway(model, group, z, y0=0.0):
    hl, hw = WALK_L / 2, WALK_W / 2
    model.quad(group, [(-hl, y0 - hw, z), (hl, y0 - hw, z), (hl, y0 + hw, z), (-hl, y0 + hw, z)], width=1.6)
    model.line(group, (-hl, y0 - hw, z + 3.5), (hl, y0 - hw, z + 3.5), width=1.0)    # handrails
    model.line(group, (-hl, y0 + hw, z + 3.5), (hl, y0 + hw, z + 3.5), width=1.0)
    for xb in HANG_X:
        model.line(group, (xb, y0 - hw - 0.6, z - 0.7), (xb, y0 + hw + 0.6, z - 0.7), width=2.2)  # box beam


def atrium_model(z4, z2, falling=False):
    m = Model3D()
    m.quad("floor", [(-72, -58, 0), (72, -58, 0), (72, 58, 0), (-72, 58, 0)], width=1.0)
    for k in range(-3, 4):
        m.line("roof", (k * 20, -58, ROOF), (k * 20, 58, ROOF), width=0.8)
    m.line("roof", (-72, -58, ROOF), (72, -58, ROOF), width=0.8)
    m.line("roof", (-72, 58, ROOF), (72, 58, ROOF), width=0.8)
    for x, y in ((-72, -58), (72, -58), (72, 58), (-72, 58)):
        m.line("roof", (x, y, 0), (x, y, ROOF), width=0.6)
    walkway(m, "w3", Z3, y0=22.0)
    for xb in HANG_X:
        for sy in (-1, 1):
            m.line("w3rods", (xb, 22.0 + sy * (WALK_W / 2 + 0.6), Z3), (xb, 22.0 + sy * (WALK_W / 2 + 0.6), ROOF),
                   width=0.8)
    walkway(m, "w4", z4)
    walkway(m, "w2", z2)
    for xb in HANG_X:
        for sy in (-1, 1):
            yy = sy * (WALK_W / 2 + 0.6)
            # upper rods stay hanging from the roof after the fall (as built, they ended at the fourth floor)
            m.line("rods", (xb, yy, Z4 - 0.7), (xb, yy, ROOF), width=1.0)
            top = z4 - 0.7 if not falling else z4 - 0.7
            m.line("rods_lo", (xb, yy, z2 - 0.7), (xb, yy, top), width=1.0)
    return m


def crowd_points(n=80, seed=4):
    rng = np.random.default_rng(seed)
    pts = [(rng.uniform(-62, 62), rng.uniform(-50, 50), 0.3) for _ in range(n)]
    pts += [(rng.uniform(-55, 55), rng.uniform(-3, 3), Z2 + 0.4) for _ in range(12)]
    pts += [(rng.uniform(-55, 55), 22 + rng.uniform(-3, 3), Z3 + 0.4) for _ in range(9)]
    pts += [(rng.uniform(-55, 55), rng.uniform(-3, 3), Z4 + 0.4) for _ in range(6)]
    return pts


# ---------------------------------------------------------------- the toy: two people on a rope (abstract)
def climber(center, w=0.7, h=0.95, color=STRUCT_ACTIVE):
    body = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=1.6,
                            fill_color=STRUCT_DIM, fill_opacity=0.6).move_to(center)
    return body


def grip(point, color=FG):
    return VGroup(Arc(radius=0.12, start_angle=PI / 2, angle=PI, color=color, stroke_width=2.2).move_to(point + LEFT * 0.06),
                  Arc(radius=0.12, start_angle=-PI / 2, angle=PI, color=color, stroke_width=2.2).move_to(point + RIGHT * 0.06))


# ---------------------------------------------------------------- try it: card, string, washer, coins
def card_rig(kind="design", x=0.0):
    top_y, c1, c2 = 2.3, 0.8, -1.0
    hook = Arc(radius=0.16, start_angle=PI, angle=-PI * 1.3, color=FG, stroke_width=2).move_to(P(x, top_y + 0.1))
    bar = Line(P(x - 0.6, top_y + 0.35), P(x + 0.6, top_y + 0.35), color=STRUCT_ACTIVE, stroke_width=2)
    cards = VGroup(*[Rectangle(width=1.8, height=0.14, stroke_color=STRUCT_ACTIVE, stroke_width=1.4,
                               fill_color=STRUCT_DIM, fill_opacity=0.9).move_to(P(x, y)) for y in (c1, c2)])
    coins = VGroup(*[VGroup(*[Ellipse(width=0.34, height=0.09, stroke_color=GOLD, stroke_width=1, fill_color=DARK_BG,
                                      fill_opacity=1).move_to(P(x + dx, y + 0.12 + 0.07 * k)) for k in range(3)])
                     for y in (c1, c2) for dx in (-0.5, 0.5)])
    for c in coins:
        c.set_stroke(FG, opacity=0.8)
    ws = VGroup(*[washer(P(x + (0 if kind == "design" else (-0.12 if i == 0 else 0.12)), y - 0.11), 0.36, 0.05)
                  for i, y in enumerate((c1, c2))])
    if kind == "design":
        strings = VGroup(Line(P(x, top_y), P(x, c2 - 0.14), color=FG, stroke_width=1.4))
    else:
        strings = VGroup(Line(P(x - 0.12, top_y), P(x - 0.12, c1 - 0.14), color=FG, stroke_width=1.4),
                         Line(P(x + 0.12, c1 + 0.07), P(x + 0.12, c2 - 0.14), color=FG, stroke_width=1.4))
    g = VGroup(bar, hook, strings, cards, ws, coins)
    g.cards, g.ws, g.coins, g.strings = cards, ws, coins, strings
    return g


# ================================================================ the episode
class HyattWalkways(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Nut", "The Atrium", "The Drawings", "Two Hands", "Free Body", "The Margin", "The Lesson",
                "Try It", "One Rod"]

    # NIGHTLY.md 4b: the 0.7 s breath alone runs far above 145 WPM paced at speed 0.93, so each line waits a
    # longer default silence (counted from the previous clip's end, animations included), as in I016.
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
        self.the_nut()
        self.the_atrium()
        self.the_drawings()
        self.two_hands()
        self.free_body()
        self.the_margin()
        self.the_lesson()
        self.try_it()
        self.one_rod()

    # 0 ---------------------------------------------------------------- the puzzle first
    def the_nut(self):
        self.chapter(0)
        beam = box_beam_section().move_to(P(-1.6, 0.4))
        r = rod(P(-1.6, 3.4), P(-1.6, -1.25), w=0.22)
        r.set_z_index(-1)
        w_ = washer(P(-1.6, -0.45))
        n_ = nut(P(-1.6, -0.66))
        deck = Line(P(-3.6, 1.24), P(0.4, 1.24), color=FG, stroke_width=3)
        deck_t = caps("walkway", 10, FAINT).next_to(deck, UP, buff=0.12).align_to(deck, LEFT)
        lab = VGroup(caps("steel rod", 11, FG).move_to(P(1.1, 2.7)), caps("box beam", 11, FG).move_to(P(1.4, 0.4)),
                     caps("nut and washer", 11, FG).move_to(P(1.4, -0.66)))
        ptr = VGroup(Line(P(0.35, 2.7), P(-1.42, 2.7), color=FAINT, stroke_width=1),
                     Line(P(0.55, 0.4), P(-0.35, 0.4), color=FAINT, stroke_width=1),
                     Line(P(0.4, -0.66), P(-1.22, -0.66), color=FAINT, stroke_width=1))
        sch = tag("schematic cutaway, proportions approximate", 11).move_to(P(-1.6, -2.4))
        self.say("Here's a steel rod, a little thicker than your thumb, with a nut screwed onto its end. The nut sits "
                 "under a steel box beam, and the box beam holds up a walkway.")
        self.play(FadeIn(r, shift=DOWN * 0.2), run_time=1.0)
        self.play(FadeIn(beam), FadeIn(deck), FadeIn(deck_t), run_time=1.0)
        self.play(FadeIn(w_), FadeIn(n_), run_time=0.6)
        self.fill(LaggedStart(*[FadeIn(VGroup(l, p)) for l, p in zip(lab, ptr)], lag_ratio=0.4), FadeIn(sch))

        conn = VGroup(beam, w_, deck, deck_t)
        self.say("In the wreckage of one collapse, rods like this weren't broken, and the nuts were still on their "
                 "threads. The beams had split open along their welds, and pulled right off the nuts.")
        self.play(FadeOut(lab), FadeOut(ptr), run_time=0.6)
        self.cue("In the wreckage of one collapse, rods like this weren't broken, and the nuts were still on their "
                 "threads.")
        self.play(Indicate(n_, color=EMERALD, scale_factor=1.15), run_time=0.9)
        crack = VGroup(glow(Line(P(-1.6, -0.25), P(-1.6, -0.55), color=CORAL, stroke_width=3), CORAL))
        self.play(beam[3].animate.set_color(CORAL), FadeIn(crack), run_time=0.6)
        self.play(Rotate(beam[0], -0.12, about_point=beam[0].get_corner(UL)),
                  Rotate(beam[1], 0.12, about_point=beam[1].get_corner(UR)),
                  beam[3][0].animate.shift(LEFT * 0.18), beam[3][1].animate.shift(RIGHT * 0.18), run_time=0.8)
        self.fill(conn.animate.shift(DOWN * 1.6).set_opacity(0.35), crack.animate.shift(DOWN * 1.6).set_opacity(0),
                  rate_func=rush_into)

        # two ways to hang it
        d = elevation("design", -3.2)
        b = elevation("built", 3.2)
        td = caps("as designed", 13, STRUCT_ACTIVE).move_to(P(-3.2, 3.3))
        tb = caps("as built", 13, STRUCT_ACTIVE).move_to(P(3.2, 3.3))
        div = Line(P(0, 3.0), P(0, -2.6), color=STRUCT_DIM, stroke_width=1.2)
        self.say("Here are two ways to hang that walkway from the ceiling. On paper, they look almost the same.")
        self.play(FadeOut(VGroup(r, n_, conn, sch, crack)), run_time=0.6)
        self.play(FadeIn(d), FadeIn(td), Create(div), run_time=1.0)
        self.fill(FadeIn(b), FadeIn(tb))

        q = serif("one long rod, or two short ones?", 26, GOLD, italic=True).move_to(P(0, -3.05))
        self.say("How could two shorter rods, in place of one long rod, double the force on a single nut?")
        self.play(FadeIn(q), Indicate(d.r_up, color=GOLD, scale_factor=1.03), run_time=1.2)
        self.fill(Indicate(VGroup(b.r_up, b.r_lo), color=GOLD, scale_factor=1.03),
                  Indicate(b.n4, color=CORAL, scale_factor=1.4))
        self.beat()
        self.section_pause()

    # 1 ---------------------------------------------------------------- the atrium and the night
    def the_atrium(self):
        self.chapter(1)
        self.clear(run_time=0.7)
        cam = Cam3D(yaw=-28, pitch=20, dist=420, scale=0.05, center=(0.0, -0.9, 0))
        z4 = ValueTracker(Z4)
        z2 = ValueTracker(Z2)
        op = ValueTracker(0.0)
        crowd_op = ValueTracker(0.0)
        dim4 = ValueTracker(0.0)
        speed = ValueTracker(0.0)
        crowd = crowd_points()

        def draw():
            m = atrium_model(z4.get_value(), z2.get_value())
            o = op.get_value()
            cols = {"floor": STRUCT_DIM, "roof": STRUCT_DIM, "w3": STRUCT_ACTIVE, "w3rods": STRUCT_DIM,
                    "w4": interpolate_color(ManimColor(STRUCT_ACTIVE), ManimColor(CORAL), dim4.get_value()),
                    "w2": STRUCT_ACTIVE, "rods": FG, "rods_lo": FG}
            ops = {"floor": 0.7 * o, "roof": 0.5 * o, "w3": o, "w3rods": 0.6 * o, "w4": o, "w2": o, "rods": 0.8 * o,
                   "rods_lo": 0.8 * o}
            v = m.render(cam, colors=cols, opacity=ops, solid=0.35, solid_groups={"w2", "w3", "w4"})
            co = crowd_op.get_value()
            if co > 0.01:
                dots = VGroup()
                for (x, y, z) in crowd:
                    if z > Z4 - 1:
                        z = z4.get_value() + 0.4
                    elif z > Z2 - 1 and z < Z3 - 1:
                        z = z2.get_value() + 0.4
                    dots.add(Dot(cam.project((x, y, z)), radius=0.025, color=FG, fill_opacity=0.75 * co))
                v.add(dots)
            return v

        view = always_redraw(draw)
        driver = Dot(radius=0.001, fill_opacity=0, stroke_opacity=0)
        driver.add_updater(lambda m, dt: cam.yaw.increment_value(speed.get_value() * dt))
        self.add(view, driver)
        sch = tag("schematic, proportions approximate", 11).move_to(P(4.6, -3.1))

        self.play(op.animate.set_value(1.0), FadeIn(sch), run_time=1.6)
        self.say("The building was the Hyatt Regency hotel in Kansas City, Missouri. It opened in July 1980, with an "
                 "atrium about fifty feet high, crossed by walkways in the air.")
        self.play(speed.animate.set_value(1.6), run_time=1.5, rate_func=smooth)
        self.fill(Wait())

        lab_op = ValueTracker(0.0)

        def place():
            g = VGroup(cam.label("4th floor", (WALK_L / 2 + 6, 0, z4.get_value()), color=FG, size=12, offset=(0.6, 0, 0)),
                       cam.label("2nd floor", (WALK_L / 2 + 6, 0, z2.get_value()), color=FG, size=12, offset=(0.6, 0, 0)),
                       cam.label("3rd floor", (-WALK_L / 2 - 6, 22, Z3), color=FAINT, size=12, offset=(-0.6, 0, 0)))
            return g.set_opacity(lab_op.get_value())
        labels = always_redraw(place)
        self.add(labels)
        self.say("The fourth-floor walkway hung directly above the one on the second floor. The third ran alongside "
                 "them, a few yards to one side.")
        self.play(lab_op.animate.set_value(1.0), run_time=1.2)
        self.fill(Wait())

        self.say("On the evening of Friday, July 17, 1981, about sixteen hundred people filled the atrium for a tea "
                 "dance. Dozens more stood on the walkways above them.")
        self.play(crowd_op.animate.set_value(1.0), run_time=1.6)
        self.fill(Wait())
        self.play(speed.animate.set_value(0.0), run_time=1.6, rate_func=smooth)

        self.say("Just after seven o'clock, the fourth-floor walkway gave way. It fell onto the second-floor walkway, "
                 "and both fell to the crowded floor below.")
        self.play(dim4.animate.set_value(1.0), run_time=0.8)
        # one continuous, eased fall (the fourth-floor walkway onto the second, then both to the floor), so nothing
        # leaps or stops dead in a single frame (scripts/motion_qa.py)
        fall = ValueTracker(0.0)

        def fall_z(u):
            if u < 0.45:
                k = smooth(u / 0.45)
                return Z4 + (Z2 + 1.2 - Z4) * k, Z2
            k = smooth((u - 0.45) / 0.55)
            return (Z2 + 1.2) + (1.4 - Z2 - 1.2) * k, Z2 + (0.4 - Z2) * k
        z4.add_updater(lambda m: m.set_value(fall_z(fall.get_value())[0]))
        z2.add_updater(lambda m: m.set_value(fall_z(fall.get_value())[1]))
        self.add(z4, z2)
        self.play(fall.animate.set_value(1.0), rate_func=linear, run_time=2.4)
        z4.clear_updaters()
        z2.clear_updaters()
        self.remove(z4, z2)
        self.fill(lab_op.animate.set_value(0.0))
        self.wait(0.6)

        # the death gets its own line and a quiet picture (Style Notes)
        self.play(crowd_op.animate.set_value(0.25), op.animate.set_value(0.35), FadeOut(sch), run_time=1.6)
        self.say("A hundred and fourteen people died, and more than two hundred were injured.")
        self.fill(op.animate.set_value(0.25))
        self.wait(1.6)
        self.say("For the city, it was a tragedy. For engineers, it became a question that had to be answered.")
        self.fill(op.animate.set_value(0.12), crowd_op.animate.set_value(0.0))
        self.section_pause()
        driver.clear_updaters()

    # 2 ---------------------------------------------------------------- Lischka and the drawings
    def the_drawings(self):
        self.chapter(2)
        self.clear(run_time=0.8)
        who = person("Wayne Lischka", "engineer", 0.55).move_to(P(-4.4, 0.3))
        note = tag("silhouette stylised, not a likeness", 11).next_to(who, DOWN, buff=0.15)
        star = caps("The Kansas City Star", 12, STRUCT_ACTIVE).move_to(P(-4.4, 2.6))
        self.play(FadeIn(who), FadeIn(note), run_time=1.2)
        self.say("Within days, the Kansas City Star had an engineer, Wayne Lischka, helping its reporters work out "
                 "what had happened.")
        self.fill(FadeIn(star, shift=DOWN * 0.1))

        photos = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.3, height=0.95, stroke_color=FG,
                                           stroke_width=1.2, fill_color=STRUCT_DIM, fill_opacity=0.5)
                          .rotate(a).move_to(P(-0.9 + 0.35 * k, 1.5 - 0.15 * k)) for k, a in enumerate((-0.08, 0.05, 0.12))])
        sheet = Rectangle(width=3.6, height=2.5, stroke_color=STRUCT_ACTIVE, stroke_width=1.4, fill_color=DARK_BG,
                          fill_opacity=1).move_to(P(3.2, 0.1))
        grid = VGroup(*[Line(P(1.5, -1.0 + 0.4 * k), P(4.9, -1.0 + 0.4 * k), color=STRUCT_DIM, stroke_width=0.6)
                        for k in range(6)])
        mini = elevation("design", 3.2).scale(0.42, about_point=P(3.2, 0)).shift(UP * 0.1)
        sheet_t = caps("design drawings, City Hall", 10, FAINT).next_to(sheet, DOWN, buff=0.15)
        ph_t = caps("photographs of the wreckage", 10, FAINT).next_to(photos, DOWN, buff=0.2)
        self.say("He studied photographs of the wreckage, and the design drawings the city had on file. What had been "
                 "built wasn't what had been drawn.")
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in photos], lag_ratio=0.3), FadeIn(ph_t), run_time=1.4)
        self.play(FadeIn(sheet), FadeIn(grid), FadeIn(mini), FadeIn(sheet_t), run_time=1.2)
        self.fill(Indicate(mini.r_up, color=GOLD, scale_factor=1.04))

        self.clear(run_time=0.7)
        d = elevation("design", -3.0)
        b = elevation("built", 3.0)
        td = caps("as designed", 13, STRUCT_ACTIVE).move_to(P(-3.0, 3.3))
        tb = caps("as built", 13, STRUCT_ACTIVE).move_to(P(3.0, 3.3))
        self.play(FadeIn(d), FadeIn(td), run_time=1.0)
        self.say("In the design, each hanger was one long rod, from the ceiling through the fourth-floor beam, down "
                 "to the second. In the building, there were two shorter rods instead.")
        trace = glow(Line(d.r_up.get_top(), d.r_up.get_bottom(), color=EMERALD, stroke_width=2.5), EMERALD)
        self.play(Create(trace), run_time=1.6)
        self.cue("In the design, each hanger was one long rod, from the ceiling through the fourth-floor beam, down "
                 "to the second.")
        self.play(FadeIn(b), FadeIn(tb), run_time=1.0)
        t1 = glow(Line(b.r_up.get_top(), b.r_up.get_bottom(), color=STRUCT_ACTIVE, stroke_width=2.5), STRUCT_ACTIVE)
        t2 = glow(Line(b.r_lo.get_top(), b.r_lo.get_bottom(), color=STRUCT_ACTIVE, stroke_width=2.5), STRUCT_ACTIVE)
        self.fill(Create(t1), Create(t2))

        prize = VGroup(caps("Pulitzer Prize, 1982", 13, FG),
                       tag("for coverage of the disaster and identification of its causes", 11)) \
            .arrange(DOWN, buff=0.12).move_to(P(0, -3.0))
        self.say("The Star published the finding that week. The next spring, the paper won a Pulitzer Prize for its "
                 "coverage of the disaster, and for identifying its causes.")
        self.play(FadeOut(trace), FadeOut(t1), FadeOut(t2), run_time=0.6)
        self.fill(FadeIn(prize, shift=UP * 0.1))

        self.say("Why would two separate rods be any weaker than a continuous one?")
        self.fill(FadeOut(prize), Indicate(VGroup(b.r_up, b.r_lo), color=GOLD, scale_factor=1.03))
        self.beat()
        same = VGroup(serif("same walkways", 22, FG), serif("same weight", 22, FG), serif("same people", 22, FG)) \
            .arrange(DOWN, buff=0.15).move_to(P(0, -0.2))
        self.say("The walkways weighed the same either way, and so did the people standing on them.")
        self.fill(LaggedStart(*[FadeIn(s) for s in same], lag_ratio=0.35))
        self.section_pause()

    # 3 ---------------------------------------------------------------- the toy model: a rope and two people
    def two_hands(self):
        self.chapter(3)
        self.clear(run_time=0.8)
        toy = tag("toy model", 11).move_to(P(0, -3.2))
        hook_y = 3.0
        hook = VGroup(Line(P(-1.5, hook_y + 0.2), P(1.5, hook_y + 0.2), color=STRUCT_ACTIVE, stroke_width=2.2),
                      Arc(radius=0.16, start_angle=PI, angle=-PI * 1.3, color=FG, stroke_width=2)
                      .move_to(P(-3.2 + 3.2, hook_y)))
        hook.shift(LEFT * 3.2)
        rope = Line(P(-3.2, hook_y - 0.1), P(-3.2, -2.6), color=FG, stroke_width=2.2)
        up = climber(P(-3.2, 1.0))
        lo = climber(P(-3.2, -1.4))
        gu = grip(P(-3.2, 1.62))
        gl = grip(P(-3.2, -0.78))
        self.play(FadeIn(hook), Create(rope), FadeIn(toy), run_time=1.2)
        self.say("Let's shrink the problem to two people on a rope. The rope hangs from a strong hook, and each person "
                 "holds on with their own two hands.")
        self.fill(FadeIn(up, shift=DOWN * 0.1), FadeIn(lo, shift=DOWN * 0.1), FadeIn(gu), FadeIn(gl))

        fu = force(P(-2.55, 1.0), P(-2.55, 1.9), r"1", EMERALD, side=RIGHT, glowing=True)
        fl = force(P(-2.55, -1.4), P(-2.55, -0.5), r"1", EMERALD, side=RIGHT, glowing=True)
        rope_t = VGroup(MathTex(r"2", font_size=28, color=STRUCT_ACTIVE).move_to(P(-3.55, 2.3)),
                        MathTex(r"1", font_size=28, color=STRUCT_ACTIVE).move_to(P(-3.55, 0.1)))
        self.say("Each pair of hands only has to carry its own person. The rope carries both of them, but the rope is "
                 "strong.")
        self.play(FadeIn(fu), FadeIn(fl), run_time=1.0)
        self.cue("Each pair of hands only has to carry its own person.")
        self.fill(FadeIn(rope_t), Indicate(rope, color=STRUCT_ACTIVE, scale_factor=1.0))

        # version two
        hook2 = hook.copy().shift(RIGHT * 6.4)
        rope2 = Line(P(3.2, hook_y - 0.1), P(3.2, 1.62), color=FG, stroke_width=2.2)
        up2 = climber(P(3.2, 1.0))
        lo2 = climber(P(3.2, -1.4))
        gu2 = grip(P(3.2, 1.62))
        link = Line(P(3.2, 0.52), P(3.2, -0.78), color=FG, stroke_width=2.2)
        gl2 = grip(P(3.2, -0.78))
        ank = grip(P(3.2, 0.52))
        self.say("Now change one thing. The lower person lets go of the rope, and holds on to the upper person's "
                 "ankles instead.")
        self.play(FadeIn(hook2), Create(rope2), FadeIn(up2), FadeIn(gu2), run_time=1.0)
        self.play(FadeIn(lo2), FadeIn(gl2), run_time=0.8)
        self.fill(Create(link), FadeIn(ank))

        self.say("Nothing else is different. The same two people hang from the same hook.")
        self.fill(Indicate(VGroup(up2, lo2), color=STRUCT_ACTIVE, scale_factor=1.04))
        self.wait(0.5)

        fu2 = force(P(3.85, 1.0), P(3.85, 2.3), r"2", CORAL, side=RIGHT, glowing=True)
        self.say("But now the upper person's hands are holding two bodies, not one.")
        self.play(FadeIn(fu2, shift=UP * 0.1), run_time=0.9)
        self.fill(Indicate(gu2, color=CORAL, scale_factor=1.6))
        self.beat()

        lp = callout("load path", GOLD, 30).move_to(P(0, -2.6))
        dot1 = glow_dot(P(3.2, -1.4), EMERALD, 0.07)
        path = VMobject().set_points_as_corners([P(3.2, -1.4), P(3.2, -0.78), P(3.2, 0.52), P(3.2, 1.0), P(3.2, 1.62),
                                                 P(3.2, 2.9)])
        self.say("That's the idea behind a load path. Follow every force from where it begins to where it ends, and "
                 "notice which piece carries it.")
        self.play(FadeOut(toy), FadeIn(lp), FadeIn(dot1), run_time=0.8)
        self.fill(MoveAlongPath(dot1, path), rate_func=smooth)
        self.section_pause()

    # 4 ---------------------------------------------------------------- free-body diagrams of the real connection
    def free_body(self):
        self.chapter(4)
        self.clear(run_time=0.8)
        fbd = callout("free-body diagram", GOLD, 30).move_to(P(0, 3.2))
        bw, bh = 2.4, 0.7
        bx_d = Rectangle(width=bw, height=bh, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_DIM,
                         fill_opacity=0.85).move_to(P(-3.3, 0.2))
        hat_d = hatch_rect(bx_d)
        rod_d = rod(P(-3.3, 2.5), P(-3.3, -2.3), w=0.2)
        rod_d.set_z_index(-1)
        nut_d = nut(P(-3.3, 0.2 - bh / 2 - 0.13), 0.6, 0.24)
        cut = DashedVMobject(SurroundingRectangle(VGroup(bx_d, nut_d), buff=0.25, color=GOLD, stroke_width=1.4),
                             num_dashes=40)
        t_d = caps("as designed", 13, STRUCT_ACTIVE).move_to(P(-3.3, 2.9))
        self.play(FadeIn(t_d), FadeIn(rod_d), FadeIn(bx_d), FadeIn(hat_d), FadeIn(nut_d), run_time=1.0)
        self.say("Engineers make this exact with a free-body diagram. You cut out one piece of the structure, and "
                 "draw every force acting on it.")
        self.play(FadeIn(fbd), run_time=0.8)
        self.cue("Engineers make this exact with a free-body diagram.")
        self.fill(Create(cut))

        share = tag("1 = one walkway's share of load", 12, FG).move_to(P(0, -3.1))
        self.say("Say each hanger carries one share of load from each walkway. In the original design, the "
                 "fourth-floor beam rests on a nut threaded onto the long rod.")
        self.play(FadeIn(share), run_time=0.8)
        self.fill(Indicate(nut_d, color=FG, scale_factor=1.15))

        down_d = force(P(-2.5, 1.35), P(-2.5, 0.6), r"1", FG, side=RIGHT)
        up_d = force(P(-3.3, -1.2), P(-3.3, -0.25), r"1", EMERALD, side=LEFT, glowing=True)
        up_d[1].shift(LEFT * 0.15)
        pass_t = VGroup(MathTex(r"2", font_size=26, color=STRUCT_ACTIVE).move_to(P(-3.7, 1.95)),
                        MathTex(r"1", font_size=26, color=STRUCT_ACTIVE).move_to(P(-3.7, -1.8)))
        pass_l = caps("rod: passes the second walkway's share up", 9, FAINT).move_to(P(-3.3, -2.6))
        self.say("Cut out that beam and its nut. The walkway pushes down with one share, so the nut pushes up with "
                 "one share. The second walkway's share travels straight up the rod, past the beam, to the ceiling.")
        self.play(FadeIn(down_d), run_time=0.8)
        self.cue("Cut out that beam and its nut. The walkway pushes down with one share,")
        self.play(FadeIn(up_d, shift=UP * 0.1), run_time=0.8)
        self.cue("Cut out that beam and its nut. The walkway pushes down with one share, so the nut pushes up with "
                 "one share.")
        self.fill(FadeIn(pass_t), FadeIn(pass_l))

        # as built
        bx_b = bx_d.copy().move_to(P(3.3, 0.2))
        hat_b = hatch_rect(bx_b)
        rod_bu = rod(P(3.0, 2.5), P(3.0, 0.2 - bh / 2 - 0.32), w=0.2)
        rod_bl = rod(P(3.6, 0.2 + bh / 2 + 0.32), P(3.6, -2.3), w=0.2)
        for r_ in (rod_bu, rod_bl):
            r_.set_z_index(-1)
        nut_bu = nut(P(3.0, 0.2 - bh / 2 - 0.13), 0.6, 0.24)
        nut_bl = nut(P(3.6, 0.2 + bh / 2 + 0.13), 0.6, 0.24)
        cut_b = DashedVMobject(SurroundingRectangle(VGroup(bx_b, nut_bu, nut_bl), buff=0.25, color=GOLD,
                                                    stroke_width=1.4), num_dashes=40)
        t_b = caps("as built", 13, STRUCT_ACTIVE).move_to(P(3.3, 2.9))
        self.say("Now the version that was built. The upper rod stops at the fourth-floor beam, and the lower rod "
                 "hangs from that same beam.")
        self.play(FadeIn(t_b), FadeIn(rod_bu), FadeIn(bx_b), FadeIn(hat_b), FadeIn(nut_bu), run_time=1.0)
        self.play(FadeIn(rod_bl), FadeIn(nut_bl), run_time=0.8)
        self.fill(Create(cut_b))

        down_b = force(P(2.35, 1.35), P(2.35, 0.6), r"1", FG, side=LEFT)
        pull_b = force(P(4.05, 0.55), P(4.05, -0.45), r"1", FG, side=RIGHT)
        self.say("Cut out the beam again. Its own walkway pushes down with one share, and the lower rod pulls down "
                 "with another.")
        self.play(FadeIn(down_b), run_time=0.8)
        self.cue("Cut out the beam again. Its own walkway pushes down with one share,")
        self.fill(FadeIn(pull_b, shift=DOWN * 0.1))

        up_b = force(P(3.0, -1.35), P(3.0, -0.25), r"2", CORAL, side=LEFT, glowing=True)
        up_b[1].shift(LEFT * 0.15)
        eq = MathTex(r"1 + 1 = 2", font_size=40, color=CORAL).move_to(P(3.3, -2.55))
        self.say("So the nut underneath it has to push upward with two shares. The change doubled the load on that one "
                 "connection.")
        self.play(FadeIn(up_b, shift=UP * 0.1), FadeOut(share), run_time=0.9)
        self.fill(FadeIn(eq), Indicate(nut_bu, color=CORAL, scale_factor=1.3))
        self.beat()

        nbs = VGroup(caps("National Bureau of Standards, 1982", 12, FG),
                     serif("\u201cessentially doubled the load\u201d", 24, GOLD, italic=True)).arrange(DOWN, buff=0.15) \
            .move_to(P(-3.3, -2.75))
        self.say("The investigators at the National Bureau of Standards reached the same conclusion. The change in "
                 "the hanger rods had essentially doubled the load on the fourth-floor connections.")
        self.play(FadeOut(pass_l), run_time=0.4)
        self.fill(FadeIn(nbs, shift=UP * 0.1))
        self.section_pause()

    # 5 ---------------------------------------------------------------- the margin, and how the change got through
    def the_margin(self):
        self.chapter(5)
        self.clear(run_time=0.8)
        base_y, full_h = -2.2, 4.0
        xs = (-3.0, 0.0, 3.0)

        def bar(x, frac, color, fill_op=0.75):
            return Rectangle(width=1.5, height=max(full_h * frac, 0.01), stroke_color=color, stroke_width=1.5,
                             fill_color=color, fill_opacity=fill_op).move_to(P(x, base_y), aligned_edge=DOWN)

        axis = Line(P(-4.4, base_y), P(4.4, base_y), color=STRUCT_DIM, stroke_width=1.4)
        code = DashedVMobject(Rectangle(width=1.5, height=full_h, stroke_color=EMERALD, stroke_width=1.8)
                              .move_to(P(xs[0], base_y), aligned_edge=DOWN), num_dashes=50)
        code_l = VGroup(caps("strength the code expected", 10, FG),
                        MathTex(r"1.67 \times \text{design load}", font_size=24, color=EMERALD)) \
            .arrange(DOWN, buff=0.1).next_to(code, UP, buff=0.15)
        self.play(Create(axis), run_time=0.6)
        self.say("Doubling a load doesn't always break something. Engineers build in a margin, so that a part can "
                 "carry much more than its everyday load.")
        self.fill(Create(code))

        self.say("For a connection like this one, the Kansas City building code expected a strength of about one and "
                 "two-thirds times the design load.")
        self.fill(FadeIn(code_l, shift=UP * 0.1))

        orig = bar(xs[1], ORIGINAL_PCT / 100, CORAL, 0.35)
        orig_l = VGroup(caps("as designed", 10, FG), MathTex(r"\approx 60\%", font_size=34, color=CORAL)) \
            .arrange(DOWN, buff=0.1).next_to(orig, UP, buff=0.15)
        tested = tag("connections tested by the Bureau", 11).next_to(axis, DOWN, buff=0.2)
        self.say("The Bureau tested copies of the connection. Even the original design would have reached only about "
                 "sixty percent of the strength the code expected.")
        self.play(FadeIn(tested), run_time=0.6)
        self.fill(GrowFromEdge(orig, DOWN), FadeIn(orig_l))

        built = bar(xs[2], ASBUILT_PCT / 100, CORAL, 0.8)
        built_g = glow(built.copy().set_fill(opacity=0), CORAL)
        built_l = VGroup(caps("as built", 10, FG), MathTex(r"\approx 30\%", font_size=34, color=CORAL)) \
            .arrange(DOWN, buff=0.1).next_to(built, UP, buff=0.15)
        self.say("With the load on it doubled, the connection that was built had roughly half of that again, about "
                 "thirty percent of what the code required.")
        self.fill(GrowFromEdge(built, DOWN), FadeIn(built_g), FadeIn(built_l))

        night = serif("load that evening: under a third of code strength", 22, FG, italic=True).move_to(P(0, 3.05))
        self.say("The Bureau estimated the load on the failed connection that evening. It was less than a third of what "
                 "a connection built to the code should have carried.")
        self.fill(FadeIn(night, shift=DOWN * 0.1))
        self.section_pause()

        # how did it get through?
        self.clear(run_time=0.7)
        q = serif("How did that change get approved?", 30, GOLD, italic=True).move_to(P(0, 2.8))
        self.play(FadeIn(q), run_time=0.8)
        self.say("How did a dangerous change like that get approved?")
        self.fill(Indicate(q, color=GOLD, scale_factor=1.04))
        self.beat()

        sheet = Rectangle(width=4.2, height=3.0, stroke_color=STRUCT_ACTIVE, stroke_width=1.4).move_to(P(2.6, -0.3))
        mini = elevation("built", 2.6).scale(0.5, about_point=P(2.6, 0)).shift(DOWN * 0.3)
        cloud = Ellipse(width=1.5, height=0.9, stroke_color=CORAL, stroke_width=1.8).move_to(mini.b4.get_center())
        sheet_t = caps("shop drawing (schematic)", 10, FAINT).next_to(sheet, DOWN, buff=0.15)
        fab = VGroup(caps("Havens Steel", 14, FG), caps("the steel fabricator", 10, FAINT)).arrange(DOWN, buff=0.08) \
            .move_to(P(-3.6, 0.9))
        self.say("Havens Steel, the company making the steelwork, proposed the two-rod version. The original meant "
                 "cutting screw threads along a very long rod.")
        self.play(FadeOut(q), FadeIn(fab), run_time=0.8)
        self.fill(FadeIn(sheet), FadeIn(mini), FadeIn(sheet_t), Create(cloud))

        eng = VGroup(caps("Jack Gillum's firm", 14, FG), caps("the engineers of record", 10, FAINT)) \
            .arrange(DOWN, buff=0.08).move_to(P(-3.6, -0.6))
        seal = VGroup(Circle(radius=0.42, stroke_color=STRUCT_ACTIVE, stroke_width=1.6),
                      Circle(radius=0.32, stroke_color=STRUCT_ACTIVE, stroke_width=0.8),
                      caps("seal", 9, STRUCT_ACTIVE)).move_to(P(4.05, -1.25))
        self.say("Accounts differ about a phone call between the two companies. But Jack Gillum's firm, the "
                 "engineers of record, put their seal on drawings that showed the change.")
        self.play(FadeIn(eng), run_time=0.8)
        self.cue("Accounts differ about a phone call between the two companies.")
        self.fill(FadeIn(seal, scale=1.3))

        board = VGroup(caps("Missouri licensing case", 11, FG),
                       serif("gross negligence; licenses revoked", 22, CORAL, italic=True)).arrange(DOWN, buff=0.12) \
            .move_to(P(-3.0, -2.5))
        self.say("A Missouri commission later found Gillum, and Daniel Duncan, an engineer at his firm, grossly "
                 "negligent. Both of them lost their engineering licenses.")
        self.fill(FadeIn(board, shift=UP * 0.1))
        self.section_pause()

    # 6 ---------------------------------------------------------------- Petroski and the lesson
    def the_lesson(self):
        self.chapter(6)
        self.clear(run_time=0.8)
        cover = Rectangle(width=2.6, height=3.6, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_DIM,
                          fill_opacity=0.5).move_to(P(-3.8, 0.1))
        t1 = VGroup(serif("To Engineer", 22, FG, bold=True), serif("Is Human", 22, FG, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(cover.get_top() + DOWN * 0.8)
        t2 = serif("Henry Petroski", 15, FG, italic=True).move_to(cover.get_bottom() + UP * 0.55)
        yr = MathTex(r"1985", font_size=24, color=FAINT).next_to(t2, UP, buff=0.18)
        btag = tag("cover drawn, not the real cover", 11).next_to(cover, DOWN, buff=0.15)
        sub = serif("\u201cThe Role of Failure in Successful Design\u201d", 24, GOLD, italic=True).move_to(P(2.4, 1.8))
        self.play(FadeIn(cover), FadeIn(t1), FadeIn(t2), FadeIn(yr), FadeIn(btag), run_time=1.2)
        self.say("In 1985, the engineer Henry Petroski wrote about this collapse in his book, To Engineer Is Human. "
                 "Its subtitle names his theme: the role of failure in successful design.")
        self.cue("In 1985, the engineer Henry Petroski wrote about this collapse in his book, To Engineer Is Human.")
        self.fill(FadeIn(sub))

        # the two load paths, traced
        self.clear(run_time=0.7)
        d = elevation("design", -3.0)
        b = elevation("built", 3.0)
        td = caps("as designed", 13, STRUCT_ACTIVE).move_to(P(-3.0, 3.3))
        tb = caps("as built", 13, STRUCT_ACTIVE).move_to(P(3.0, 3.3))
        self.play(FadeIn(VGroup(d, b, td, tb)), run_time=0.8)
        pd = VMobject().set_points_as_corners([P(-3.0, ELEV_Y["two"]), P(-3.0, ELEV_Y["ceiling"])])
        pb = VMobject().set_points_as_corners([P(3.22, ELEV_Y["two"]), P(3.22, ELEV_Y["four"] + 0.3),
                                               P(2.78, ELEV_Y["four"] - 0.3), P(2.78, ELEV_Y["ceiling"])])
        dd = glow_dot(P(-3.0, ELEV_Y["two"]), EMERALD, 0.07)
        db = glow_dot(P(3.22, ELEV_Y["two"]), EMERALD, 0.07)
        trail_d = TracedPath(dd[1].get_center, stroke_color=EMERALD, stroke_width=3)
        trail_b = TracedPath(db[1].get_center, stroke_color=EMERALD, stroke_width=3)
        self.add(trail_d, trail_b)
        self.say("Follow the second-floor walkway's load in each version. In one, it bypasses the fourth-floor beam "
                 "entirely. In the other, it has to go through that beam, and through one nut.")
        self.play(FadeIn(dd), FadeIn(db), run_time=0.6)
        self.play(MoveAlongPath(dd, pd), MoveAlongPath(db, pb), run_time=3.5, rate_func=smooth)
        self.fill(b.b4.animate.set_stroke(CORAL, width=2.5), b.n4.animate.set_color(CORAL))

        taught = caps("a case study taught to engineering students", 12, FG).move_to(P(0, -3.1))
        self.say("Today the collapse is a case study taught to engineering students. Its lesson is that a detail "
                 "changed on a shop drawing is a new design, and it needs the same checks as the first one.")
        self.fill(FadeIn(taught, shift=UP * 0.1))
        self.section_pause()

    # 7 ---------------------------------------------------------------- try it yourself
    def try_it(self):
        self.chapter(7)
        self.clear(run_time=0.8)
        head = caps("try it yourself", 14, EMERALD).move_to(P(0, 3.2))
        a = card_rig("design", 0).scale(1.3).move_to(P(-3.0, 0.3))
        b = card_rig("built", 0).scale(1.3).move_to(P(3.0, 0.3))
        ta = caps("one long string", 11, FG).move_to(P(-3.0, -2.45))
        tb = caps("two short strings", 11, FG).move_to(P(3.0, -2.45))
        self.play(FadeIn(head), run_time=0.6)
        self.say("You can build both versions with string, card, washers and coins. Punch a hole in two strips of "
                 "stiff card, and hang them one above the other.")
        self.play(FadeIn(VGroup(a[0], a[1], a[2], a[3])), FadeIn(ta), run_time=1.0)
        self.fill(FadeIn(a.ws))

        self.say("In the first version, one long string runs through both holes, with a knot and a washer under each "
                 "card. In the second, a short string holds the top card, and another hangs the bottom card from it.")
        self.play(Indicate(a.strings, color=STRUCT_ACTIVE, scale_factor=1.0), run_time=1.0)
        self.cue("In the first version, one long string runs through both holes, with a knot and a washer under each "
                 "card.")
        self.fill(FadeIn(VGroup(b[0], b[1], b[2], b[3], b.ws)), FadeIn(tb))

        q = MathTex(r"?", font_size=80, color=GOLD).move_to(P(0, 0.4))
        self.say("Add the same coins to both cards, a few at a time, and watch the hole under each top washer. See "
                 "which version's top card rips through first.")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in a.coins], lag_ratio=0.2),
                  LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in b.coins], lag_ratio=0.2), run_time=2.0)
        self.fill(FadeIn(q, scale=1.3), Indicate(a.ws[0], color=GOLD, scale_factor=1.3),
                  Indicate(b.ws[0], color=GOLD, scale_factor=1.3))
        self.section_pause()

    # 8 ---------------------------------------------------------------- the close
    def one_rod(self):
        self.chapter(8)
        self.clear(run_time=0.8)
        d = elevation("design", -3.0)
        b = elevation("built", 3.0)
        self.play(FadeIn(d), FadeIn(b), run_time=1.0)
        gy = ELEV_Y["four"] + 0.55
        gap = VGroup(Line(P(2.78, gy), P(3.22, gy), color=GOLD, stroke_width=1.5),
                     Line(P(2.78, gy - 0.08), P(2.78, gy + 0.08), color=GOLD, stroke_width=1.5),
                     Line(P(3.22, gy - 0.08), P(3.22, gy + 0.08), color=GOLD, stroke_width=1.5),
                     MathTex(r"\approx 4\ \text{in}", font_size=26, color=GOLD).move_to(P(3.85, gy + 0.05)))
        self.say("One long rod, or two short ones. On paper, the difference was a few inches between two holes.")
        self.fill(FadeIn(gap))

        f_d = force(P(-3.0, -0.75), P(-3.0, 0.15), r"1", EMERALD, side=RIGHT, glowing=True)
        f_b = force(P(2.78, -0.75), P(2.78, 0.15), r"2", CORAL, side=LEFT, glowing=True)
        self.say("In the steel, it was the difference between a nut supporting one walkway, and a nut supporting two.")
        self.play(FadeIn(f_d), run_time=0.9)
        self.cue("In the steel, it was the difference between a nut supporting one walkway,")
        self.fill(FadeIn(f_b))
        self.section_pause()

        final = VGroup(b, f_b)
        park = final.copy().scale_to_fit_width(3.45).move_to(P(-3.9, -0.15))   # the hold finishes the last bit
        self.say("If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human "
                 "stories behind science, engineering and math.")
        self.play(FadeOut(d), FadeOut(f_d), FadeOut(gap), run_time=1.2)
        # glide the closing picture to the end-screen spot slowly, under the line, so the hold barely moves it
        self.fill(Transform(final, park), rate_func=rate_functions.ease_in_sine)
        self.end_screen_hold(keep=final)


# ---------------------------------------------------------------- the Short (9:16)
HOOK_Y, HERO_Y = 2.35, -0.1


class HyattShort(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels. Tease, don't resolve: it stops on the question.
    Safe-zone captions are burnt in (Reels have no caption upload); the full episode has none."""

    GUIDES = False

    def construct(self):
        self.dark_setup(vertical=True)
        if self.GUIDES:
            self.add(safe_guides().set_z_index(50))
        cap = SafeCaptions(self)
        l1 = Text("One rod", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        l2 = Text("or two?", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.12)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.08)
        hook = VGroup(g, ul).move_to([SAFE_CENTER_X, HOOK_Y, 0])
        d = elevation("design", -0.85).scale(0.5, about_point=P(-0.85, 0)).shift(UP * HERO_Y)
        b = elevation("built", 0.85).scale(0.5, about_point=P(0.85, 0)).shift(UP * HERO_Y)
        for e in (d, b):
            e.labels.set_opacity(0)
        hero = VGroup(d, b)
        if hero.width > SAFE_W - 0.3:
            hero.scale_to_fit_width(SAFE_W - 0.3)
        self.add(hook, d)

        q = MathTex(r"?", font_size=72, color=GOLD).move_to(b.n4.get_center() + RIGHT * 0.6)
        cap.say("In a Kansas City hotel, two walkways hung from rods that were changed during construction.")
        self.play(d.r_up.animate.set_color(STRUCT_ACTIVE), run_time=1.0)
        self.vo_wait()
        self.wait(1.3)
        cap.say("Each long rod became two shorter ones. On paper, it looked like nothing.",
                on={"Each long": [FadeIn(b)]})
        self.play(VGroup(b.r_up, b.r_lo).animate.set_color(STRUCT_ACTIVE), run_time=1.2)
        self.vo_wait()
        self.wait(1.3)
        cap.say("The walkways weighed exactly the same either way.")
        self.play(VGroup(d.b4, d.b2, b.b4, b.b2).animate.set_stroke(FG), run_time=1.2)
        self.vo_wait()
        self.wait(1.3)
        cap.say("What made a single connection responsible for twice the load? The full story is on the channel.",
                on={"What made": [b.n4.animate.set_color(CORAL), FadeIn(q)],
                    "The full": [VGroup(d, b).animate.set_opacity(0.5)]})
        self.vo_wait()
        self.wait(0.8)
        self.play(FadeOut(VGroup(hook, d, b, q)), run_time=0.5)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class HyattShortSafeCheck(HyattShort):
    """The same Short with kit/shorts.py's safe area drawn on top, for checking stills (never shipped)."""
    GUIDES = True


class HyattReelCover(ShortScene):
    """The Short's cover (1080 x 1920): hook with one gold underline and the two hanger drawings, centred inside the
    safe area; the lower third left clear."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("ONE ROD", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        l2 = Text("OR TWO?", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([SAFE_CENTER_X, 2.3, 0])
        d = elevation("design", -0.85).scale(0.5, about_point=P(-0.85, 0))
        b = elevation("built", 0.85).scale(0.5, about_point=P(0.85, 0))
        for e in (d, b):
            e.labels.set_opacity(0)
        b.n4.set_color(CORAL)
        hero = VGroup(d, b, glow(b.n4[0].copy().set_fill(opacity=0), CORAL))
        hero.scale_to_fit_width(SAFE_W - 0.5).move_to([SAFE_CENTER_X, 0.1, 0])
        self.add(hero, head)


# ---------------------------------------------------------------- thumbnails (template B: single anomaly + arrow)
def _thumb(hook_lines):
    """The as-built hanger, everything dim except the fourth-floor nut glowing coral with its doubled force; one gold
    arrow points at it (the frame's single gold accent, so the hook gets a cyan underline). Material from the first
    half of the script (the cold open and the free-body diagram)."""
    g = VGroup()
    b = elevation("built", 0.0).scale(1.6, about_point=ORIGIN).move_to(P(3.7, -0.1))
    b.labels.set_opacity(0)
    for part in (b.ceil, b.b4, b.b2, b.r_up, b.r_lo, b.n4b, b.n2):
        part.set_stroke(opacity=0.75)
    b.n4.set_color(CORAL)
    hot = glow(b.n4[0].copy().set_fill(opacity=0).set_stroke(CORAL, 3), CORAL)
    f = force(b.n4.get_bottom() + DOWN * 1.15, b.n4.get_bottom() + DOWN * 0.05, r"\times 2", CORAL, size=84,
              side=RIGHT, glowing=True, width=4)
    arrow = glow(Arrow(P(0.2, -2.5), b.n4.get_left() + LEFT * 0.12, buff=0.05, color=GOLD, stroke_width=5,
                       max_tip_length_to_length_ratio=0.12), GOLD)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=90, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    if words.width > 6.4:
        words.scale_to_fit_width(6.4)
    words.move_to(P(-3.3, 0.9))
    ul = Line(words[-1].get_corner(DL), words[-1].get_corner(DR), color=STRUCT_ACTIVE, stroke_width=5) \
        .shift(DOWN * 0.16)
    g.add(b, hot, f, arrow, words, ul)
    return g


class HyattThumb(Scene):
    """A: template B (single anomaly + arrow: the doubled fourth-floor nut), hook 'Same Weight, / Twice the Load'
    (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Same Weight,", "Twice the Load"]))


class HyattThumbB(Scene):
    """B: template B, hook 'One Nut, / Two Walkways' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["One Nut,", "Two Walkways"]))
