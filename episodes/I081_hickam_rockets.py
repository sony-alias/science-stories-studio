"""I081 Hickam's Wild Rockets (Coalwood Boys Build a Rocket), a Science Stories episode.

Story after Homer Hickam, Rocket Boys (1998). Facts checked against Hickam's own article "The Big Creek Missile
Agency" (Air & Space, March 1995), e-WV: The West Virginia Encyclopedia, the Encyclopedia of Alabama and ASME (2012);
the physics against NASA Glenn's Beginner's Guide to Aeronautics (rocket stability, centre of pressure) and the
Estes stability handout. Script and sources: episodes/I081_script.md
The centre of pressure (cut-out method) and centre of gravity of the two diagram rockets are computed below; the
flights use a simplified pitch model (labelled on screen). Coalwood, Sputnik, the fence and the people are stylised.

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I081_hickam_rockets.py HickamRockets
Then:    scripts/finish_video.sh media/videos/I081_hickam_rockets/1080p30/HickamRockets.mp4 out/I081_hickam_rockets.mp4
Thumb:   manim -qh -s episodes/I081_hickam_rockets.py HickamThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I081_hickam_rockets.py HickamShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Homer Hickam's": "hˈoʊmɚ hˈɪkəmz",
    "Homer Hickam": "hˈoʊmɚ hˈɪkəm",
    "Hickam's": "hˈɪkəmz",
    "Hickam": "hˈɪkəm",
    "Coalwood": "kˈoʊlwʊd",
    "Sputnik": "spˈʌtnɪk",
    "Auk Thirty-One": "ˈɔːk θˈɜːɾi wˈʌn",
    "great auk": "ɡɹˈeɪt ˈɔːk",
    "theodolites": "θiˈɑːdəlaɪts",
    "a weather vane": "ɐ wˈɛðɚ vˈeɪn",          # owner's review: "weathervane" was said wrongly
})


# ---------------- the two diagram rockets: same body and motor, only the fins differ ----------------
# Units: tail at x = 0, nose tip at x = 6. Body tube radius 0.3 (one calibre = 0.6).
R_B, L_BODY, L_NOSE = 0.3, 4.8, 1.2
FINS = {"none": (0, 0, 0, 0, 0.0), "small": (0.7, 0.35, 0.3, 0.2, 0.04), "big": (1.4, 0.6, 1.2, 0.7, 0.15)}


def _area_centroid(pts):
    p = np.array(pts, float)
    x, y = p[:, 0], p[:, 1]
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    c = x * y1 - x1 * y
    a = c.sum() / 2
    return abs(a), ((x + x1) * c).sum() / (6 * a)


def fin_poly(root, tip, span, sweep, sign=1):
    return [(0, sign * R_B), (root, sign * R_B), (sweep + tip, sign * (R_B + span)), (sweep, sign * (R_B + span))]


def outline_parts(kind):
    root, tip, span, sweep, _ = FINS[kind]
    parts = [[(0, -R_B), (L_BODY, -R_B), (L_BODY, R_B), (0, R_B)],
             [(L_BODY, -R_B), (L_BODY + L_NOSE, 0), (L_BODY, R_B)]]
    if span:
        parts += [fin_poly(root, tip, span, sweep, 1), fin_poly(root, tip, span, sweep, -1)]
    return parts


def cp_x(kind):
    """Centre of pressure by the cardboard cut-out method: the balance point (centroid) of the side outline."""
    a_tot = m = 0.0
    for p in outline_parts(kind):
        a, c = _area_centroid(p)
        a_tot += a
        m += a * c
    return m / a_tot


def cg_x(kind):
    """Centre of gravity: tube 1.0 (uniform), nose 0.4, motor 0.6 near the tail, plus the fins."""
    fm = FINS[kind][4]
    parts = [(1.0, L_BODY / 2), (0.4, L_BODY + L_NOSE * 0.33), (0.6, 0.5), (fm, 0.55)]
    return sum(a * b for a, b in parts) / sum(a for a, _ in parts)


MARGIN = {k: (cg_x(k) - cp_x(k)) / (2 * R_B) for k in FINS}       # in calibres; positive = cp behind cg
assert MARGIN["none"] < 0 and MARGIN["small"] < 0                  # cp ahead of cg: unstable
assert MARGIN["big"] >= 0.5                                         # Estes: at least half a calibre


# ---------------- simplified pitch model:  a'' = -K * margin * sin(a) - C * a' ----------------
K_PITCH, C_DAMP, DT = 47.0, 1.6, 1 / 120


def pitch_run(margin, a0=5 * DEGREES, T=4.5, v=0.6):
    a, w = a0, 0.0
    xs, ys, angs = [0.0], [0.0], [a0]
    x = y = 0.0
    for _ in range(int(T / DT)):
        w += (-K_PITCH * margin * np.sin(a) - C_DAMP * w) * DT
        a += w * DT
        x += v * DT * np.sin(a)
        y += v * DT * np.cos(a)
        xs.append(x)
        ys.append(y)
        angs.append(a)
        if abs(a) > 110 * DEGREES:
            break
    return np.array(xs), np.array(ys), np.array(angs)


RUN_BIG = pitch_run(MARGIN["big"])
RUN_SMALL = pitch_run(MARGIN["small"])
assert abs(RUN_BIG[2][-1]) < 1 * DEGREES                            # the big-fin rocket settles
assert abs(RUN_SMALL[2][-1]) > 90 * DEGREES                         # the small-fin rocket turns over
assert len(RUN_SMALL[2]) * DT < 2.5                                 # ... within two seconds


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def plain_cameo(scale=0.85):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)          # no moustache: a plain profile, stylised
    return c


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


def cg_marker(r=0.16):
    """The usual centre-of-gravity symbol: a circle with two filled quarters."""
    return VGroup(Circle(radius=r, stroke_color=INK, stroke_width=2.5, fill_color=PAPER, fill_opacity=1),
                  Sector(radius=r, angle=PI / 2, start_angle=0, fill_color=INK, fill_opacity=1, stroke_width=0),
                  Sector(radius=r, angle=PI / 2, start_angle=PI, fill_color=INK, fill_opacity=1, stroke_width=0))


def cp_marker(r=0.15):
    return VGroup(Circle(radius=r, stroke_color=RED_INK, stroke_width=3, fill_opacity=0),
                  Dot(radius=r * 0.5, color=RED_INK))


class Rocket(VGroup):
    """Side view of a diagram rocket, built along +x (tail at x = 0) and placed with its tail at `tail`, scale s,
    pointing at `angle`. .world(x) gives the point x units from the tail along the axis."""

    def __init__(self, kind="big", tail=P(0, 0), s=1.0, angle=0.0, markers=True, fill="#f7efdc"):
        super().__init__()
        self.kind = kind
        body = Polygon(*[P(*q) for q in outline_parts("none")[0]], stroke_color=INK, stroke_width=2.4,
                       fill_color=fill, fill_opacity=1)
        nose = Polygon(*[P(*q) for q in outline_parts("none")[1]], stroke_color=INK, stroke_width=2.4,
                       fill_color=PAPER_DARK, fill_opacity=1)
        bands = VGroup(*[Line(P(x, -R_B), P(x, R_B), color=SEPIA, stroke_width=1.2) for x in (1.6, 3.2)])
        self.fins = VGroup()
        root, tip, span, sweep, _ = FINS[kind]
        if span:
            for sg in (1, -1):
                self.fins.add(Polygon(*[P(*q) for q in fin_poly(root, tip, span, sweep, sg)], stroke_color=INK,
                                      stroke_width=2.4, fill_color=SEPIA, fill_opacity=0.55))
        self.add(self.fins, body, nose, bands)
        self.cg = cg_marker().move_to(P(cg_x(kind), 0))
        self.cp = cp_marker().move_to(P(cp_x(kind), 0))
        if markers:
            self.add(self.cg, self.cp)
        self.axis_pts = (P(0, 0), P(1, 0))
        self.anchor = VGroup(Dot(P(0, 0), radius=0.001).set_opacity(0), Dot(P(1, 0), radius=0.001).set_opacity(0))
        self.add(self.anchor)
        self.scale(s, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift(tail)

    def world(self, x):
        a, b = self.anchor[0].get_center(), self.anchor[1].get_center()
        return a + (b - a) * x


def small_rocket(height=1.0, color=SEPIA, fins=True):
    """A little upright rocket for story scenes (stylised)."""
    w = height * 0.18
    body = Rectangle(width=w, height=height * 0.72, stroke_color=INK, stroke_width=1.6, fill_color="#f7efdc",
                     fill_opacity=1)
    nose = Polygon(body.get_corner(UL), body.get_corner(UR), body.get_top() + UP * height * 0.28,
                   stroke_color=INK, stroke_width=1.6, fill_color=PAPER_DARK, fill_opacity=1)
    g = VGroup(body, nose)
    if fins:
        bl, br = body.get_corner(DL), body.get_corner(DR)
        g.add(Polygon(bl, bl + UP * height * 0.22, bl + LEFT * w * 0.9 + DOWN * height * 0.05, stroke_color=INK,
                      stroke_width=1.4, fill_color=color, fill_opacity=0.7),
              Polygon(br, br + UP * height * 0.22, br + RIGHT * w * 0.9 + DOWN * height * 0.05, stroke_color=INK,
                      stroke_width=1.4, fill_color=color, fill_opacity=0.7))
    return g


def person(h=0.9, color=INK):
    head = Circle(radius=h * 0.12, fill_color=color, fill_opacity=1, stroke_width=0).move_to(P(0, h * 0.86))
    body = Polygon(P(-h * 0.17, 0), P(h * 0.17, 0), P(h * 0.11, h * 0.72), P(-h * 0.11, h * 0.72),
                   fill_color=color, fill_opacity=1, stroke_width=0)
    return VGroup(body, head)


def coal_town():
    """Stylised Coalwood at night: hills, a mine tipple, rows of company houses (not a real view)."""
    hills = VMobject(fill_color="#cdb991", fill_opacity=1, stroke_color=INK, stroke_width=1.6)
    pts = [P(-6.8, -2.6), P(-6.8, -0.6), P(-5.0, 0.4), P(-3.2, -0.3), P(-1.0, 0.7), P(1.5, -0.2), P(3.6, 0.5),
           P(5.6, -0.4), P(6.8, 0.1), P(6.8, -2.6)]
    hills.set_points_as_corners(pts + [pts[0]])
    houses = VGroup()
    for k in range(7):
        x = -5.6 + k * 0.9
        base = Rectangle(width=0.62, height=0.42, stroke_color=INK, stroke_width=1.4, fill_color=PAPER_DARK,
                         fill_opacity=1).move_to(P(x, -1.55))
        roof = Polygon(base.get_corner(UL) + LEFT * 0.06, base.get_corner(UR) + RIGHT * 0.06,
                       base.get_top() + UP * 0.24, stroke_color=INK, stroke_width=1.4, fill_color=SEPIA,
                       fill_opacity=0.7)
        win = Square(0.12, stroke_width=0, fill_color="#e8c66a", fill_opacity=0.9).move_to(base.get_center())
        houses.add(VGroup(base, roof, win))
    tipple = VGroup(Rectangle(width=0.9, height=1.5, stroke_color=INK, stroke_width=1.6, fill_color="#bba57d",
                              fill_opacity=1).move_to(P(4.3, -0.95)),
                    Line(P(3.85, -0.2), P(4.75, -1.7), color=INK, stroke_width=1.2),
                    Line(P(4.75, -0.2), P(3.85, -1.7), color=INK, stroke_width=1.2),
                    Polygon(P(3.8, -0.2), P(4.8, -0.2), P(4.3, 0.25), stroke_color=INK, stroke_width=1.6,
                            fill_color=SEPIA, fill_opacity=0.7),
                    Line(P(4.75, -0.6), P(6.3, -1.8), color=INK, stroke_width=2.5))
    ground = Line(P(-6.8, -1.78), P(6.8, -1.78), color=INK, stroke_width=1.6)
    return VGroup(hills, ground, houses, tipple)


def fence(n=9, x0=-1.8, y0=-1.6, h=1.0):
    pick = VGroup()
    for k in range(n):
        x = x0 + k * 0.42
        pick.add(Polygon(P(x - 0.12, y0), P(x + 0.12, y0), P(x + 0.12, y0 + h), P(x, y0 + h + 0.15),
                         P(x - 0.12, y0 + h), stroke_color=INK, stroke_width=1.6, fill_color="#f7efdc",
                         fill_opacity=1))
    rails = VGroup(*[Line(P(x0 - 0.2, y0 + yy), P(x0 + (n - 1) * 0.42 + 0.2, y0 + yy), color=SEPIA,
                          stroke_width=3) for yy in (0.25, 0.75)])
    return VGroup(rails, pick)


def air_streaks(x0, x1, ys, color=FADED):
    return VGroup(*[Arrow(P(x1, y), P(x0, y), buff=0, color=color, stroke_width=2, tip_length=0.15,
                          max_tip_length_to_length_ratio=0.12) for y in ys])


class HickamRockets(NarratedScene):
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
        title = serif("Hickam’s Wild Rockets", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("why a rocket flies straight", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Homer Hickam, Rocket Boys (1998)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Hickam's wild rockets.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Coalwood, October 1957 =================
        town = coal_town()
        sky = Rectangle(width=13.5, height=7.35, stroke_width=0, fill_color="#2f3a4a", fill_opacity=0.0)
        stars = VGroup(*[Dot(P(x, y), radius=0.02, color=INK).set_opacity(0.5) for x, y in
                         zip(np.random.default_rng(57).uniform(-6.4, 6.4, 40),
                             np.random.default_rng(58).uniform(0.9, 3.3, 40))])
        place = ink_card(VGroup(spaced("October 1957", 16, SEPIA), serif("Coalwood, West Virginia", 26, INK),
                                note("a coal-mining town", 16, INK)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(-3.9, 2.55))
        town_l = note("Coalwood, stylised", 13).move_to(P(5.7, -2.55))
        line("In October 1957, in the coal-mining town of Coalwood, West Virginia, people went outside on a cold "
             "autumn night to look at the sky.", FadeIn(town), FadeIn(stars), FadeIn(place, shift=DOWN * 0.1),
             FadeIn(town_l), run_time=1.2)
        crowd = VGroup(*[person(0.55 + 0.1 * (k % 3)).move_to(P(-2.4 + 0.55 * k, -2.25)) for k in range(9)])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in crowd], lag_ratio=0.12), run_time=1.6)
        done()
        sput = VGroup(Dot(radius=0.08, color=RED_INK),
                      *[Line(ORIGIN, 0.35 * np.array([np.cos(a), np.sin(a), 0]), color=RED_INK, stroke_width=1.5)
                        for a in (2.4, 2.7, 3.6, 3.9)])
        path = ArcBetweenPoints(P(-6.3, 1.2), P(6.3, 2.2), angle=-0.5)
        sput.move_to(path.get_start())
        trail = TracedPath(sput[0].get_center, stroke_color=RED_INK, stroke_width=1.5, stroke_opacity=0.5,
                           dissipating_time=1.6)
        self.add(trail)
        sp_l = VGroup(serif("Sputnik", 24, RED_INK, bold=True), note("the first artificial satellite", 15, INK),
                      note("launched 4 October 1957", 15, INK)).arrange(DOWN, buff=0.05).move_to(P(3.6, 3.0))
        line("They were looking for Sputnik, the first artificial satellite, launched by the Soviet Union on the "
             "fourth of October.", MoveAlongPath(sput, path, rate_func=linear), FadeIn(sp_l), run_time=6.0)
        done()
        self.remove(trail)
        hk = plain_cameo(0.62).move_to(P(-4.4, 1.05))
        hk_l = VGroup(serif("Homer Hickam", 24, INK, bold=True), note("aged 14", 15, INK),
                      note("silhouette stylised", 12)).arrange(DOWN, buff=0.04).next_to(hk, DOWN, buff=0.1)
        line("Among the watchers was a fourteen-year-old boy named Homer Hickam.", FadeOut(place), FadeOut(sput),
             FadeIn(hk), FadeIn(hk_l), Indicate(crowd[3], color=RED_INK), run_time=1.0)
        done()
        line("His father was the superintendent of the mine.", Indicate(town[3], color=RED_INK, scale_factor=1.08),
             run_time=1.0)
        done()
        goal = ink_card(serif("Build a rocket.", 30, RED_INK, bold=True), pad=0.22).move_to(P(0.4, 1.5))
        line("Homer made up his mind. He was going to build a rocket.", FadeIn(goal, shift=UP * 0.1), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(town, stars, crowd, sp_l, goal, town_l)), run_time=0.9)

        # ================= the fence =================
        fn = fence()
        tube = VGroup(Rectangle(width=0.22, height=0.75, stroke_color=INK, stroke_width=1.8, fill_color="#b8b2a6",
                                fill_opacity=1),
                      Line(P(0, -0.38), P(0, -0.6), color=RED_INK, stroke_width=2)).move_to(P(-0.12, -0.12))
        tube_l = note("a flashlight case, packed with powder from 30 cherry bombs", 16, INK) \
            .move_to(P(0.9, 1.4))
        tube_a = Arrow(tube_l.get_bottom() + LEFT * 1.0, tube.get_top() + UP * 0.05, buff=0.08, color=SEPIA,
                       stroke_width=2.5, tip_length=0.15)
        sty = note("stylised; from Hickam’s own account", 13).move_to(P(4.7, -2.55))
        line("His first try was a flashlight case, packed with the powder from thirty cherry bombs, and set on top "
             "of the backyard fence.", FadeIn(fn), FadeIn(tube), FadeIn(tube_l), GrowArrow(tube_a), FadeIn(sty),
             run_time=1.2)
        done()
        flash = VGroup(*[Line(P(0, 0), 0.9 * np.array([np.cos(a), np.sin(a), 0]), color=RED_INK, stroke_width=4)
                         for a in np.linspace(0, TAU, 14, endpoint=False)]).move_to(tube.get_bottom())
        line("When it lit, it was not the rocket that lifted off.", run_time=0.6)
        done()
        self.play(GrowFromCenter(flash), FadeOut(tube_l), FadeOut(tube_a), run_time=0.35)
        pieces = fn[1]
        rng = np.random.default_rng(3)
        line("It was the fence.", FadeOut(flash), FadeOut(tube),
             *[p.animate.shift(P(rng.uniform(-0.6, 0.6), rng.uniform(1.2, 2.4))).rotate(rng.uniform(-1.5, 1.5))
               for p in pieces], fn[0].animate.set_opacity(0.3), run_time=1.0, rate_func=rush_from)
        self.play(*[p.animate.shift(DOWN * rng.uniform(0.8, 1.6)).set_opacity(0.35) for p in pieces], run_time=0.8,
                  rate_func=rush_into)
        done()
        self.wait(0.4)
        self.play(clear(), FadeOut(fn), FadeOut(sty), run_time=0.8)

        # ================= the team, the book, the failures =================
        bcma = ink_card(VGroup(serif("The Big Creek Missile Agency", 30, RED_INK, bold=True),
                               note("Homer Hickam, Roy Lee Cooke, Quentin Wilson,", 17, INK),
                               note("Sherman Siers, Jimmy O’Dell Carroll, Billy Rose", 17, INK),
                               note("Coalwood and Big Creek High School, from 1957", 14)).arrange(DOWN, buff=0.1),
                        pad=0.3).move_to(P(1.6, 2.0))
        line("Homer and five friends called themselves the Big Creek Missile Agency.", hk.animate.move_to(P(-4.6, 1.3)),
             hk_l.animate.next_to(P(-4.6, -0.05), DOWN, buff=0.0), FadeIn(bcma, shift=DOWN * 0.1), run_time=1.0)
        done()
        book = VGroup(Rectangle(width=3.3, height=2.0, stroke_color=INK, stroke_width=2.5, fill_color="#c9b48a",
                                fill_opacity=1),
                      Rectangle(width=3.05, height=1.75, stroke_color=INK, stroke_width=1),
                      VGroup(serif("Principles of", 20, INK), serif("Guided Missile", 24, INK, bold=True),
                             serif("Design", 24, INK, bold=True)).arrange(DOWN, buff=0.06)).move_to(P(1.6, -0.9))
        book[2].move_to(book[0])
        line("Their chemistry and physics teacher, Miss Riley, found them a real engineering book, Principles of "
             "Guided Missile Design.", FadeIn(book, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(bcma, book, hk, hk_l)), run_time=0.8)

        # eleven failures
        fails = VGroup(*[small_rocket(0.9).rotate(rng.uniform(-0.5, 0.5)) for _ in range(11)]) \
            .arrange(RIGHT, buff=0.42).move_to(P(0, 1.6))
        crosses = VGroup(*[VGroup(Line(r.get_corner(UL), r.get_corner(DR), color=RED_INK, stroke_width=4),
                                  Line(r.get_corner(UR), r.get_corner(DL), color=RED_INK, stroke_width=4))
                           for r in fails])
        count = serif("11 failures", 30, RED_INK, bold=True).next_to(fails, DOWN, buff=0.35)
        line("Even so, by Homer's own count, their first eleven rockets failed.",
             LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in fails], lag_ratio=0.1), run_time=1.4)
        self.play(LaggedStart(*[Create(c) for c in crosses], lag_ratio=0.12), FadeIn(count), run_time=1.6)
        done()
        line("Some burst apart. Others just lay on their side and spat fire.",
             fails[2].animate.scale(1.3).set_color(RED_INK), fails[6].animate.rotate(-PI / 2), run_time=1.2)
        done()
        tree = VGroup(Rectangle(width=0.3, height=1.4, fill_color=SEPIA, fill_opacity=1, stroke_color=INK,
                                stroke_width=1.5).move_to(P(1.8, -1.6)),
                      Circle(radius=0.9, fill_color="#8f9a6a", fill_opacity=0.85, stroke_color=INK, stroke_width=1.5)
                      .move_to(P(1.8, -0.4)))
        boys = VGroup(*[person(0.6).move_to(P(-3.6 + 0.4 * k, -2.25)) for k in range(3)])
        wild = small_rocket(0.6).rotate(-PI / 2).move_to(P(-4.6, -1.0))
        wpath = VMobject().set_points_smoothly([P(-4.6, -1.0), P(-1.5, -0.2), P(1.4, -0.6), P(0.2, -1.6),
                                                P(-2.0, -1.4), P(-3.0, -1.7)])
        line("And one bounced off a tree, and chased them through the woods.", FadeIn(tree), FadeIn(boys),
             FadeIn(wild), run_time=0.8)
        self.play(MoveAlongPath(wild, wpath), Rotate(wild, -2.2 * PI), boys.animate.shift(LEFT * 1.6),
                  run_time=max(1.4, rest()), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(fails, crosses, count, tree, boys, wild)), run_time=0.8)

        # ================= the puzzle =================
        up1 = small_rocket(1.7).move_to(P(-3.0, -1.2))
        up2 = small_rocket(1.7).move_to(P(3.0, -1.2))
        p1 = Line(P(-3.0, -1.2), P(-3.0, 2.2), color=SEPIA, stroke_width=2).set_opacity(0.6)
        p2 = VMobject(stroke_color=SEPIA, stroke_width=2).set_points_smoothly(
            [P(3.0, -1.2), P(3.3, -0.3), P(4.4, 0.6), P(4.6, 1.8), P(3.4, 2.0), P(3.1, 1.0), P(2.2, 1.6)])
        line("A rocket that goes up is one thing. A rocket that goes up straight is a harder puzzle.",
             FadeIn(up1), FadeIn(up2), run_time=0.8)
        up2_base = up2.copy()

        def follow(m, a):
            pt = p2.point_from_proportion(a)
            d = p2.point_from_proportion(min(1.0, a + 0.01)) - p2.point_from_proportion(max(0.0, min(a, 0.99)))
            ang = np.arctan2(d[1], d[0]) - PI / 2 if np.linalg.norm(d) > 1e-6 else 0.0
            m.become(up2_base.copy().rotate(ang).move_to(pt))

        self.play(Create(p1), Create(p2), UpdateFromAlphaFunc(up2, follow), up1.animate.move_to(P(-3.0, 2.2)),
                  run_time=max(1.5, rest() - 0.2))
        done()
        q = serif("Why does one fly like an arrow, and another tumble?", 30, RED_INK, bold=True).move_to(P(0, -2.5))
        line("So why does one rocket fly like an arrow, while another loops and tumbles?", FadeIn(q), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(up1, up2, p1, p2, q)), run_time=0.8)

        # ================= the obvious answer: more power =================
        rk = Rocket("small", tail=P(-2.6, -0.9), s=0.75, angle=20 * DEGREES, markers=False)
        thr = Arrow(rk.world(-0.1), rk.world(-2.2), buff=0, color=RED_INK, stroke_width=6)
        gas = VGroup(*[Line(rk.world(-0.1 - 0.15 * k) + 0.05 * (k % 2) * UP, rk.world(-0.4 - 0.15 * k), color=SEPIA,
                            stroke_width=2) for k in range(5)])
        push = Arrow(rk.world(6.05), rk.world(8.0), buff=0, color=INK, stroke_width=6)
        push_l = note("thrust", 18, INK).next_to(push.get_end(), UP, buff=0.1)
        gas_l = note("hot gas pushed out", 16, SEPIA).next_to(thr.get_end(), DOWN, buff=0.1)
        line("The obvious answer is more power. A stronger push should hold it on course.", FadeIn(rk), run_time=0.8)
        self.play(GrowArrow(thr), FadeIn(gas_l), run_time=0.6)
        self.play(GrowArrow(push), FadeIn(push_l), run_time=0.6)
        done()
        line("But the engine's push runs along the rocket's own body.", Indicate(push, color=RED_INK), run_time=1.0)
        done()
        line("Wherever the nose points, the push goes with it.", Rotate(VGroup(rk, thr, push, push_l, gas_l), 12 * DEGREES,
                                                                       about_point=rk.world(3.0)), run_time=1.6)
        done()
        line("A bigger motor only makes a crooked flight go faster.", push.animate.scale(1.5, about_point=push.get_start()),
             push_l.animate.shift(rk.world(1.0) - rk.world(0.0)), run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(rk, thr, push, push_l, gas_l)), run_time=0.8)

        # ================= two special points =================
        big = Rocket("big", tail=P(-3.3, 0.3), s=1.1, markers=False)
        line("To see what really steers a rocket, we need two special points.", FadeIn(big), run_time=0.9)
        done()
        G = big.world(cg_x("big"))
        fulcrum = Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.22).move_to(G + DOWN * 1.95)
        cgm = cg_marker().move_to(G)
        cg_l = VGroup(serif("centre of gravity", 24, INK, bold=True), note("the balance point", 16, INK)) \
            .arrange(DOWN, buff=0.04).move_to(G + UP * 2.25 + RIGHT * 1.0)
        cg_a = Arrow(cg_l.get_bottom(), G + UP * 0.2, buff=0.08, color=INK, stroke_width=2.5, tip_length=0.15)
        line("The first is the centre of gravity, the point where the whole rocket balances.", FadeIn(fulcrum),
             FadeIn(cgm, scale=1.5), FadeIn(cg_l), GrowArrow(cg_a), run_time=1.0)
        self.play(Rotate(big, 4 * DEGREES, about_point=G), run_time=0.5, rate_func=there_and_back)
        self.play(Rotate(big, -4 * DEGREES, about_point=G), run_time=0.5, rate_func=there_and_back)
        done()
        spin = Arc(radius=0.55, start_angle=20 * DEGREES, angle=280 * DEGREES, color=RED_INK, stroke_width=3) \
            .add_tip(tip_length=0.15).move_arc_center_to(G)
        line("If anything twists the rocket in flight, it turns about this point.", FadeOut(fulcrum), Create(spin),
             Rotate(big, 10 * DEGREES, about_point=G), run_time=1.4)
        self.play(Rotate(big, -10 * DEGREES, about_point=G), FadeOut(spin), run_time=0.8)
        done()
        line("The second point is the centre of pressure.", run_time=0.6)
        done()
        air = air_streaks(-5.6, 5.6, [-1.95, 2.55])
        side = VGroup(*[Arrow(big.world(x) + UP * 1.75, big.world(x) + UP * 0.35, buff=0, color=SEPIA,
                              stroke_width=2.5, tip_length=0.12) for x in np.linspace(0.3, 5.5, 9)])
        line("Imagine the air pushing on the rocket's side. This is where all that push acts, on average.",
             FadeOut(cg_l), FadeOut(cg_a), LaggedStart(*[GrowArrow(a) for a in side], lag_ratio=0.08), run_time=1.6)
        Cp = big.world(cp_x("big"))
        cpm = cp_marker().move_to(Cp)
        cp_l = VGroup(serif("centre of pressure", 24, RED_INK, bold=True), note("where the air’s side push acts", 16,
                                                                                RED_INK)) \
            .arrange(DOWN, buff=0.04).move_to(Cp + DOWN * 2.3 + LEFT * 0.6)
        self.play(ReplacementTransform(side, VGroup(*[Dot(Cp, radius=0.01) for _ in side])), FadeIn(cpm, scale=1.5),
                  FadeIn(cp_l), run_time=1.2)
        done()
        # cut-out method
        outline = VGroup(*[Polygon(*[P(*q) for q in part]) for part in outline_parts("big")])
        outline.set_stroke(RED_INK, 2.5).set_fill(PAPER_DARK, 0.0)
        outline.scale(1.1, about_point=ORIGIN).shift(big.world(0))
        line("One simple way to find it is to trace the rocket's outline on card, cut it out, and find where the "
             "flat cut-out balances.", Create(outline), run_time=1.6)
        card = outline.copy().set_fill(PAPER_DARK, 1).set_stroke(INK, 2)
        self.play(card.animate.shift(DOWN * 0.0), FadeOut(big), FadeOut(cgm), run_time=0.8)
        knife = Polygon(Cp + DOWN * 1.75 + LEFT * 0.25, Cp + DOWN * 1.75 + RIGHT * 0.25, Cp + DOWN * 1.35,
                        fill_color=INK, fill_opacity=1, stroke_width=0)
        self.play(FadeIn(knife), Rotate(card, 3 * DEGREES, about_point=Cp), run_time=0.6, rate_func=there_and_back)
        cut_l = note("cut-out method: a rough guide, used by model-rocket builders", 15).move_to(P(2.6, -2.45))
        self.play(FadeIn(cut_l), run_time=0.5)
        done()
        line("The fins add a lot of side area at the back, so they pull this point backwards.",
             Indicate(card[2], color=RED_INK, scale_factor=1.05), Indicate(card[3], color=RED_INK, scale_factor=1.05),
             run_time=1.4)
        done()
        self.play(clear(), FadeOut(VGroup(card, outline, knife, cut_l, cp_l, cpm, air)), run_time=0.8)

        # ================= the gust: stable and unstable =================
        def tilt_demo(kind, y, label_text, good):
            r = Rocket(kind, tail=P(-2.6, y), s=0.62)
            lab = VGroup(serif(label_text, 22, INK, bold=True)).next_to(r.world(-0.4), LEFT, buff=0.2)
            return r, lab

        rs, ls = tilt_demo("big", 1.25, "big fins", True)
        ru, lu = tilt_demo("small", -1.35, "small fins", False)
        winds = VGroup(air_streaks(2.6, 6.1, [2.55, 0.15]), air_streaks(2.6, 6.1, [-0.2, -2.1]))
        w_l = note("air rushing past", 15).move_to(P(4.4, -0.03))
        line("Now imagine a gust tips the nose a little.", FadeIn(rs), FadeIn(ru), FadeIn(ls), FadeIn(lu),
             FadeIn(winds), FadeIn(w_l), run_time=0.9)
        self.play(Rotate(rs, 12 * DEGREES, about_point=rs.cg.get_center()),
                  Rotate(ru, 12 * DEGREES, about_point=ru.cg.get_center()), run_time=1.0)
        done()
        fs = Arrow(rs.cp.get_center() + DOWN * 0.05, rs.cp.get_center() + UP * 1.0, buff=0, color=RED_INK,
                   stroke_width=5, tip_length=0.18)
        fu = Arrow(ru.cp.get_center() + DOWN * 0.05, ru.cp.get_center() + UP * 1.0, buff=0, color=RED_INK,
                   stroke_width=5, tip_length=0.18)
        line("The air now pushes on the rocket's side, at the centre of pressure.", GrowArrow(fs), GrowArrow(fu),
             run_time=1.0)
        done()
        good_l = note("centre of pressure behind: the nose swings back", 17, INK).move_to(P(1.6, 2.95))
        line("If the centre of pressure is behind the centre of gravity, that push swings the tail back.",
             FadeIn(good_l), run_time=0.8)
        self.play(Rotate(VGroup(rs, fs), -8 * DEGREES, about_point=rs.cg.get_center()), run_time=max(1.0, rest()))
        done()
        line("That brings the nose back into line.", Rotate(VGroup(rs, fs), -4 * DEGREES, about_point=rs.cg.get_center()),
             run_time=1.2)
        self.play(FadeOut(fs), run_time=0.4)
        done()
        line("It is the same trick that turns a weather vane to face the wind.", Indicate(rs.fins, color=RED_INK),
             run_time=1.0)
        done()
        bad_l = note("centre of pressure ahead: the nose turns further", 17, RED_INK).move_to(P(1.6, -2.6))
        line("But if the centre of pressure is ahead of the centre of gravity, the same push turns the nose further "
             "away.", FadeIn(bad_l), run_time=0.8)
        self.play(Rotate(VGroup(ru, fu), 25 * DEGREES, about_point=ru.cg.get_center()), run_time=1.4)
        done()
        line("Each tilt makes a bigger tilt, and the rocket goes head over heels.",
             Rotate(VGroup(ru, fu), 120 * DEGREES, about_point=ru.cg.get_center()), FadeOut(fu), run_time=1.8,
             rate_func=rush_into)
        done()
        self.play(clear(), FadeOut(VGroup(rs, ru, ls, lu, winds, w_l, good_l, bad_l)), run_time=0.8)

        # ================= the rule as torque =================
        rr = Rocket("big", tail=P(-5.7, 0.6), s=0.85, angle=10 * DEGREES)
        Gw, Cw = rr.cg.get_center(), rr.cp.get_center()
        nvec = rotate_vector(UP, 10 * DEGREES)
        F = Arrow(Cw, Cw + nvec * 1.3, buff=0, color=RED_INK, stroke_width=5, tip_length=0.18)
        gap = DoubleArrow(Gw + rotate_vector(DOWN, 10 * DEGREES) * 0.45, Cw + rotate_vector(DOWN, 10 * DEGREES) * 0.45,
                          buff=0, color=INK, stroke_width=2.5, tip_length=0.12)
        gap_l = note("gap", 18, INK).next_to(gap, DOWN, buff=0.08)
        eq = VGroup(serif("turning push", 30, INK, bold=True), serif("=", 30, INK),
                    serif("side force × gap", 30, RED_INK, bold=True)).arrange(RIGHT, buff=0.2).move_to(P(0, -1.9))
        line("The turning push is simply the side force times the gap between the two points.", FadeIn(rr),
             GrowArrow(F), GrowFromCenter(gap), FadeIn(gap_l), run_time=1.0)
        self.play(Write(eq), run_time=1.0)
        done()
        rule = ink_card(VGroup(serif("The rule", 22, SEPIA), serif("centre of pressure behind", 30, RED_INK, bold=True),
                               serif("centre of gravity", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.06), pad=0.28) \
            .move_to(P(3.7, 2.3))
        line("Which way it turns depends only on which point is in front. So the whole rule fits on a card.",
             FadeIn(rule, shift=DOWN * 0.1), run_time=1.0)
        done()
        cal = note("rule of thumb for model rockets: a gap of at least half the rocket’s width", 18, INK) \
            .move_to(P(0, -2.6))
        line("One guide for model rockets asks for a gap of at least half the rocket's width.", FadeIn(cal),
             Indicate(gap, color=RED_INK), run_time=1.0)
        done()
        fixes = VGroup(note("bigger fins, set further back", 19, INK), note("or a little weight in the nose", 19, INK)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(rule, DOWN, buff=0.25)
        line("There are two ways to get there. Bigger fins, set further back, or a little extra weight in the nose.",
             FadeIn(fixes[0]), run_time=0.8)
        self.play(FadeIn(fixes[1]), run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(rr, F, gap, gap_l, eq, rule, cal, fixes)), run_time=0.8)

        # ================= two flights, computed =================
        base_y = -1.9
        ground = Line(P(-6.2, base_y - 0.05), P(6.2, base_y - 0.05), color=INK, stroke_width=1.5)
        sim_l = note("simplified model: the same push from a gust, only the fins differ", 14).move_to(P(0, 3.3))
        mk_l = VGroup(note(f"small fins · centre of pressure ahead by {abs(MARGIN['small']):.2f} of a width", 15,
                           RED_INK).move_to(P(-3.3, -2.25)),
                      note(f"big fins · centre of pressure behind by {MARGIN['big']:.2f} of a width", 15, INK)
                      .move_to(P(3.3, -2.25)))
        SC = 1.25

        def flyer(run, x0, kind):
            t = ValueTracker(0)
            xs, ys, angs = run

            def idx():
                return min(len(angs) - 1, int(t.get_value() / DT))

            def rocket():
                i = idx()
                pos = P(x0 + SC * xs[i], base_y + 0.75 + SC * ys[i])
                r = Rocket(kind, s=0.22, angle=PI / 2 - angs[i], markers=False)
                return r.shift(pos - r.world(3.0))

            def trail():
                i = max(1, idx())
                return VMobject(stroke_color=SEPIA, stroke_width=2.5, stroke_opacity=0.8).set_points_smoothly(
                    [P(x0 + SC * xs[j], base_y + 0.75 + SC * ys[j]) for j in range(0, i + 1, 3)] +
                    [P(x0 + SC * xs[i], base_y + 0.75 + SC * ys[i])])
            return t, always_redraw(trail), always_redraw(rocket), len(angs) * DT

        tu, tru, rku, Tu = flyer(RUN_SMALL, -3.3, "small")
        ts, trs, rks, Ts = flyer(RUN_BIG, 3.3, "big")
        line("Here are two rockets with the same body, and the same motor. Only the fins are different.",
             FadeIn(ground), FadeIn(rku), FadeIn(rks), FadeIn(sim_l), run_time=0.9)
        done()
        self.add(tru, trs)
        line("Small fins. The centre of pressure sits ahead, and the rocket turns over.", FadeIn(mk_l[0]),
             tu.animate.set_value(Tu), run_time=max(2.5, Tu * 1.5), rate_func=linear)
        done()
        line("Big fins. The centre of pressure sits behind. The rocket wobbles, and then it settles.",
             FadeIn(mk_l[1]), ts.animate.set_value(Ts), run_time=Ts, rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(ground, sim_l, mk_l, tru, trs, rku, rks)), run_time=0.8)

        # ================= Auk XXXI, May 1960 =================
        auk = Rocket("big", s=0.5, angle=PI / 2, markers=False)
        auk.shift(P(-4.3, -2.3) - auk.world(0))
        auk_c = ink_card(VGroup(spaced("May 1960", 15, SEPIA), serif("Auk XXXI", 30, INK, bold=True),
                                note("just over 5 feet tall, 1.75 inches wide", 16, INK),
                                note("aluminum fins bolted to its base", 16, INK),
                                note("steel nozzle made in the mine machine shop", 16, INK)).arrange(DOWN, buff=0.07),
                         pad=0.25).move_to(P(-0.3, 1.9))
        line("Homer's team kept at it for more than two years.", FadeIn(auk), run_time=0.8)
        done()
        auk_bird = note("named after the great auk, a bird that could not fly", 15).move_to(P(-0.3, 0.3))
        line("In May 1960, they launched Auk Thirty-One. Like all their rockets, it was named after the great auk, a "
             "bird that could not fly.", FadeIn(auk_c),
             FadeIn(auk_bird), run_time=0.9)
        done()
        line("It stood just over five feet tall, with aluminum fins bolted to its base, and a steel nozzle made in "
             "the mine's machine shop.", Indicate(auk_c[2][2:], color=RED_INK, scale_factor=1.05),
             Indicate(auk.fins, color=RED_INK), run_time=1.2)
        done()
        crowd2 = VGroup(*[person(0.45 + 0.08 * (k % 3)).move_to(P(-6.0 + 0.36 * k, -2.42)) for k in range(5)])
        line("At least a hundred miners and their families came to watch.", FadeIn(crowd2), run_time=0.9)
        done()
        # theodolite triangle (schematic)
        Lp, Tp = P(1.2, -2.3), P(5.6, -2.3)
        Hp = P(5.6, 2.6)
        tri = VGroup(Line(Lp, Tp, color=INK, stroke_width=2), DashedLine(Tp, Hp, color=SEPIA, stroke_width=2),
                     Line(Lp, Hp, color=RED_INK, stroke_width=2))
        ang = Angle(Line(Lp, Tp), Line(Lp, Hp), radius=0.7, color=RED_INK)
        th = MathTex(r"\theta", font_size=34, color=RED_INK).move_to(Lp + RIGHT * 1.0 + UP * 0.32)
        base_l = note("measured baseline", 15, INK).next_to(tri[0], DOWN, buff=0.08)
        hform = MathTex(r"h = d\,\tan\theta", font_size=40, color=INK).move_to(P(3.0, 0.9))
        theo = VGroup(Line(Lp, Lp + DOWN * 0.25 + LEFT * 0.15, color=INK), Line(Lp, Lp + DOWN * 0.25 + RIGHT * 0.15,
                                                                               color=INK),
                      Circle(radius=0.08, color=INK, fill_color=INK, fill_opacity=1).move_to(Lp))
        tri_l = note("homemade theodolite (schematic)", 13).next_to(Lp, LEFT, buff=0.2).shift(UP * 0.3)
        mini = small_rocket(0.45).move_to(Hp)
        line("By the team's own estimate, worked out with homemade theodolites and trigonometry, it rose nearly four "
             "miles.", FadeOut(auk_bird), FadeOut(auk_c), Create(tri), FadeIn(theo), FadeIn(tri_l), FadeIn(mini),
             Create(ang), FadeIn(th), FadeIn(base_l), run_time=1.2)
        self.play(Write(hform), run_time=0.8)
        four = serif("nearly 4 miles (their estimate)", 22, RED_INK, bold=True).next_to(Hp, LEFT, buff=0.3)
        self.play(FadeIn(four), run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(auk, crowd2, tri, ang, th, base_l, hform, theo, tri_l, mini, four)),
                  run_time=0.8)

        # ================= afterwards =================
        medal = VGroup(Circle(radius=0.55, fill_color="#c9a24a", fill_opacity=1, stroke_color=INK, stroke_width=2),
                       Circle(radius=0.42, stroke_color=INK, stroke_width=1),
                       serif("1960", 18, INK, bold=True),
                       Polygon(P(-0.3, 0.5), P(-0.05, 0.5), P(-0.25, 1.4), P(-0.55, 1.4), fill_color=RED_INK,
                               fill_opacity=0.8, stroke_width=0),
                       Polygon(P(0.3, 0.5), P(0.05, 0.5), P(0.25, 1.4), P(0.55, 1.4), fill_color=RED_INK,
                               fill_opacity=0.8, stroke_width=0)).move_to(P(-4.0, 0.6))
        medal_l = note("National Science Fair, 1960", 17, INK).next_to(medal, DOWN, buff=0.2)
        line("That year, Homer took their work to the National Science Fair, and won a gold medal.", FadeIn(medal),
             FadeIn(medal_l), run_time=1.0)
        done()
        nasa = ink_card(VGroup(spaced("1981 to 1998", 15, SEPIA), serif("NASA engineer", 26, INK, bold=True),
                               note("trained astronauts", 16, INK)).arrange(DOWN, buff=0.06), pad=0.25) \
            .move_to(P(0, 0.6))
        line("He later became a NASA engineer, and trained astronauts.", FadeIn(nasa, shift=UP * 0.1), run_time=0.9)
        done()
        bk = ink_card(VGroup(serif("Rocket Boys", 26, INK, bold=True), note("memoir, 1998", 16, INK),
                             note("filmed as October Sky, 1999", 16, INK)).arrange(DOWN, buff=0.06), pad=0.25) \
            .move_to(P(4.0, 0.6))
        line("His memoir, Rocket Boys, came out in 1998, and was made into the film October Sky.",
             FadeIn(bk, shift=UP * 0.1), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(medal, medal_l, nasa, bk)), run_time=0.8)

        # ================= today =================
        line("The same rule still decides whether a model rocket flies straight.", run_time=0.6)
        mr = Rocket("big", s=0.42, angle=PI / 2)
        mr.shift(P(-3.6, -2.3) - mr.world(0))
        mr_l = note("every model rocket kit: fins put the centre of pressure behind", 15, INK) \
            .next_to(mr, DOWN, buff=0.1).shift(UP * 0.0)
        self.play(FadeIn(mr), run_time=0.6)
        done()
        # big rocket with a swivelling nozzle (schematic)
        bb = Rectangle(width=0.7, height=3.8, stroke_color=INK, stroke_width=2, fill_color="#f7efdc", fill_opacity=1) \
            .move_to(P(1.0, 0.4))
        bn = Polygon(bb.get_corner(UL), bb.get_corner(UR), bb.get_top() + UP * 0.8, stroke_color=INK, stroke_width=2,
                     fill_color=PAPER_DARK, fill_opacity=1)
        nz = Polygon(bb.get_bottom() + LEFT * 0.15, bb.get_bottom() + RIGHT * 0.15, bb.get_bottom() + DOWN * 0.6 +
                     RIGHT * 0.32, bb.get_bottom() + DOWN * 0.6 + LEFT * 0.32, stroke_color=INK, stroke_width=2,
                     fill_color=SEPIA, fill_opacity=0.8)
        big_l = VGroup(note("large rockets such as Atlas and Titan:", 16, INK),
                       note("no fins; the engine nozzle swivels", 16, INK),
                       note("schematic", 13)).arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(bb, RIGHT, buff=0.5)
        line("Large rockets, like the Atlas and the Titan, often fly without fins. Instead, they swivel their engine "
             "nozzles to stay pointed the right way.", FadeIn(bb), FadeIn(bn), FadeIn(nz), FadeIn(big_l), run_time=1.0)
        piv = bb.get_bottom()
        for a in (12, -24, 12):
            self.play(Rotate(nz, a * DEGREES, about_point=piv), run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(mr, bb, bn, nz, big_l)), run_time=0.8)

        # ================= try it yourself =================
        ty = VGroup(spaced("Try it yourself", 20, RED_INK), ornament(3.0)).arrange(DOWN, buff=0.15).move_to(P(0, 3.0))
        line("Try it yourself. You need paper, tape, scissors, a pencil and a drinking straw.", FadeIn(ty), run_time=0.8)
        done()

        def straw_rocket(kind, s=0.35):
            r = Rocket(kind, s=s, angle=PI / 2, markers=False)
            return r

        pencil = VGroup(Rectangle(width=0.18, height=2.2, fill_color="#d9a441", fill_opacity=1, stroke_color=INK,
                                  stroke_width=1.5),
                        Polygon(P(-0.09, 1.1), P(0.09, 1.1), P(0, 1.4), fill_color=PAPER_DARK, fill_opacity=1,
                                stroke_color=INK, stroke_width=1.5)).move_to(P(-4.5, 0.6))
        wrap = Rectangle(width=0.3, height=1.4, fill_color="#f7efdc", fill_opacity=0.8, stroke_color=SEPIA,
                         stroke_width=2).move_to(P(-4.5, 0.4))
        s1 = note("1. roll a paper strip round a pencil;", 18, INK)
        s1b = note("tape it, and seal the top end", 18, INK)
        steps1 = VGroup(s1, s1b).arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to(P(-4.0, -1.5))
        line("Roll a strip of paper round the pencil into a tube, tape it, and seal the top end with tape.",
             FadeIn(pencil), FadeIn(wrap), FadeIn(steps1), run_time=0.9)
        done()
        trio = VGroup(straw_rocket("none"), straw_rocket("small"), straw_rocket("big")).arrange(RIGHT, buff=0.8) \
            .move_to(P(1.6, 0.9))
        trio_l = VGroup(*[note(t, 15, INK).next_to(r, DOWN, buff=0.12) for t, r in
                          zip(("no fins", "tiny fins", "big fins"), trio)])
        line("Make three of them. Give one no fins, one tiny fins, and one big fins at the back.",
             LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in trio], lag_ratio=0.3), FadeIn(trio_l), run_time=1.4)
        done()
        dots = VGroup()
        for kind, r in zip(("none", "small", "big"), trio):
            g = cg_marker(0.09).move_to(r.world(cg_x(kind)))
            c = cp_marker(0.08).move_to(r.world(cp_x(kind)))
            dots.add(g, c)
        s2 = note("2. balance each on a finger: centre of gravity", 18, INK)
        s3 = note("3. balance its card cut-out: centre of pressure", 18, INK)
        steps2 = VGroup(s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(P(2.6, -1.35))
        line("Balance each one on your finger, and mark the centre of gravity.", FadeIn(s2), FadeIn(dots[0::2]),
             run_time=0.9)
        done()
        line("Then trace its outline on card, cut it out, and balance that, to mark the centre of pressure.",
             FadeIn(s3), FadeIn(dots[1::2]), run_time=0.9)
        done()
        s4 = note("4. predict, then fire each one by blowing through the straw", 18, RED_INK)
        s4.next_to(steps2, DOWN, buff=0.08).align_to(steps2, LEFT)
        line("Predict which ones will fly straight. Then slide each one onto the straw, and blow sharply.",
             FadeIn(s4), run_time=0.9)
        done()
        line("Change the fins until the centre of pressure moves behind the centre of gravity, and watch what happens.",
             Indicate(trio[2], color=RED_INK), run_time=1.0)
        done()
        safe = note("Real model-rocket motors only with an adult, using a proper model-rocket kit.", 18, RED_INK) \
            .move_to(P(0, -2.55))
        line("And launch real rocket motors only with an adult, using a proper model rocket kit.", FadeIn(safe),
             run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(ty, pencil, wrap, steps1, trio, trio_l, dots, steps2, s4, safe)),
                  run_time=0.8)

        # ================= close =================
        fn2 = fence(5, -4.8, -1.2, 0.8).scale(0.9)
        arrow = Arrow(P(-2.6, -0.6), P(1.4, 1.6), color=RED_INK, stroke_width=5)
        mini2 = small_rocket(1.0).move_to(P(2.6, 2.1))
        four2 = note("nearly four miles", 18, RED_INK).next_to(mini2, RIGHT, buff=0.2)
        line("Homer Hickam's rockets began with a fence that flew.", FadeIn(fn2), run_time=0.8)
        done()
        line("They ended nearly four miles up, because a group of teenagers learned where two points belong.",
             GrowArrow(arrow), FadeIn(mini2), FadeIn(four2), run_time=1.2)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(fn2, arrow, mini2, four2)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Homer Hickam, Rocket Boys (1998) · sources in the episode notes", 17),
                     note("facts checked against Hickam, Air & Space (1995); e-WV; Encyclopedia of Alabama; ASME (2012); "
                          "NASA Glenn Beginner’s Guide; Estes", 16),
                     note("people, town, fence and flights stylised · rocket balance points computed · flights from a "
                          "simplified model · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class HickamThumb(Scene):
    """Still: manim -qh -s episodes/I081_hickam_rockets.py HickamThumb
    Channel style: left, the two computed flights (tumbling vs straight) with the rule beneath;
    right, big serif title, red hook, short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        for run, x0, kind, SC in ((RUN_SMALL, -5.4, "small", 2.8), (RUN_BIG, -1.8, "big", 1.25)):
            xs, ys, angs = run
            pts = [P(x0 + SC * xs[j], -1.9 + SC * ys[j]) for j in range(0, len(xs), 3)]
            self.add(VMobject(stroke_color=SEPIA, stroke_width=4).set_points_smoothly(pts))
            r = Rocket(kind, s=0.3, angle=PI / 2 - angs[-1], markers=True)
            r.cg.scale(0.6)
            r.cp.scale(0.6)
            self.add(r.shift(pts[-1] - r.world(3.0)))
        lab = VGroup(note("small fins: tumbles", 22, RED_INK).move_to(P(-5.0, -2.35)),
                     note("big fins: straight", 22, INK).move_to(P(-1.6, -2.35)))
        self.add(lab)
        form = serif("same rocket, only the fins differ", 26, RED_INK, bold=True).move_to(P(-3.3, -3.05))
        self.add(form)
        title = VGroup(serif("Hickam’s", 92, INK, bold=True), serif("Wild Rockets", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = serif("11 failures, then nearly 4 miles up", 40, RED_INK, italic=True)
        s1 = serif("why a rocket flies straight", 26, INK, italic=True)
        s2 = serif("the real Rocket Boys", 26, INK, italic=True)
        s3 = serif("Coalwood, West Virginia, 1957", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 6.0)).move_to([3.4, 0.1, 0]).align_to(P(0.4, 0), LEFT)
        self.add(blk)


class HickamShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I081_hickam_rockets.py HickamShort"""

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
        top = VGroup(serif("Homer Hickam", 24, RED_INK, bold=True), note("Coalwood, West Virginia · 1957", 14, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        hk = plain_cameo(0.6).move_to(P(0, 1.35))
        sil = note("silhouette stylised", 11).next_to(hk, DOWN, buff=0.1)
        line("In 1957, a fourteen-year-old in a West Virginia coal town set out to build a rocket.",
             FadeIn(top), FadeIn(hk), FadeIn(sil), run_time=0.8)
        done()
        fails = VGroup(*[small_rocket(0.5) for _ in range(11)]).arrange_in_grid(2, 6, buff=0.15).move_to(P(0, 1.2))
        crosses = VGroup(*[Line(r.get_corner(UL), r.get_corner(DR), color=RED_INK, stroke_width=3) for r in fails])
        cnt = serif("11 failures", 22, RED_INK, bold=True).move_to(P(0, 0.1))
        line("By Homer Hickam's own count, his team's first eleven rockets failed.", FadeOut(hk), FadeOut(sil),
             LaggedStart(*[FadeIn(r) for r in fails], lag_ratio=0.08), run_time=1.0)
        self.play(LaggedStart(*[Create(c) for c in crosses], lag_ratio=0.08), FadeIn(cnt), run_time=1.0)
        done()
        line("One bounced off a tree, and chased them through the woods.", run_time=0.6)
        done()
        base_y = -0.55
        ground = Line(P(-1.9, base_y - 0.05), P(1.9, base_y - 0.05), color=INK, stroke_width=1.2)
        SC = 0.62
        flights = []
        for run, x0, kind in ((RUN_SMALL, -1.0, "small"), (RUN_BIG, 1.0, "big")):
            t = ValueTracker(0)
            xs, ys, angs = run

            def make(t=t, xs=xs, ys=ys, angs=angs, x0=x0, kind=kind):
                def rocket():
                    i = min(len(angs) - 1, int(t.get_value() / DT))
                    r = Rocket(kind, s=0.11, angle=PI / 2 - angs[i], markers=False)
                    return r.shift(P(x0 + SC * xs[i], base_y + 0.4 + SC * ys[i]) - r.world(3.0))

                def trail():
                    i = max(1, min(len(angs) - 1, int(t.get_value() / DT)))
                    return VMobject(stroke_color=SEPIA, stroke_width=2).set_points_smoothly(
                        [P(x0 + SC * xs[j], base_y + 0.4 + SC * ys[j]) for j in range(0, i + 1, 3)] +
                        [P(x0 + SC * xs[i], base_y + 0.4 + SC * ys[i])])
                return always_redraw(trail), always_redraw(rocket)
            tr_, rk_ = make()
            flights.append((t, tr_, rk_, len(angs) * DT))
        labs = VGroup(note("small fins", 14, RED_INK).move_to(P(-1.0, base_y - 0.25)),
                      note("big fins", 14, INK).move_to(P(1.0, base_y - 0.25)))
        sim = note("simplified model", 12).move_to(P(0, 3.0))
        line("Here are two rockets with the same body, and the same motor. Only the fins are different.",
             FadeOut(fails), FadeOut(crosses), FadeOut(cnt), FadeOut(top), FadeIn(ground), FadeIn(flights[0][2]),
             FadeIn(flights[1][2]), FadeIn(labs), FadeIn(sim), run_time=0.8)
        done()
        self.add(flights[0][1], flights[1][1])
        line("One turns over and tumbles. The other wobbles, and then it settles.",
             flights[0][0].animate.set_value(flights[0][3]), flights[1][0].animate.set_value(flights[1][3]),
             run_time=flights[1][3], rate_func=linear)
        done()
        tease = VGroup(serif("Two hidden points", 20, RED_INK, bold=True), serif("decide it.", 20, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.4))
        line("The answer lies in two hidden points on every rocket.", FadeIn(tease), run_time=0.7)
        done()
        line("So which two points? And how did a group of coal-town teenagers send a rocket nearly four miles up?",
             run_time=0.7)
        done()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Hickam’s Wild Rockets", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 0.9)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1),
             FadeOut(VGroup(ground, labs, sim, flights[0][1], flights[0][2], flights[1][1], flights[1][2])), run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)


def curl_run(margin, a0, T=3.4, v=0.62):
    """The episode's simplified pitch model, run on past the turn-over (for the artwork only)."""
    a, w, x, y = a0, 0.0, 0.0, 0.0
    pts = [(0.0, 0.0)]
    for _ in range(int(T / DT)):
        w += (-K_PITCH * margin * np.sin(a) - C_DAMP * w) * DT
        a += w * DT
        x += v * DT * np.sin(a)
        y += v * DT * np.cos(a)
        if y < 0:                      # back on the ground: the flight ends
            break
        pts.append((x, y))
    return np.array(pts), a


class HickamThumbArt(Scene):
    """Still: manim -qh -s episodes/I081_hickam_rockets.py HickamThumbArt
    Owner's request (2026-12-16): a more artsy, curvy thumbnail. Left: a fan of engraved flight paths from one
    launch point, all from the episode's pitch model: rockets with fins too small curl over like a fountain,
    the one with big fins rises straight (red). Right: title, red hook, short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        O = P(-3.3, -2.0)
        S = 2.2
        art = VGroup()
        rng = np.random.default_rng(81)
        margins = np.linspace(-0.55, -0.06, 11)
        for side in (1, -1):
            for k, m in enumerate(margins):
                for j, da in enumerate((3, 5, 8)):
                    pts, _ = curl_run(m, side * da * DEGREES)
                    pts = pts[::4]
                    curve = VMobject(stroke_color=SEPIA if (k + j) % 3 else INK,
                                     stroke_width=1.1 + 0.5 * ((k + j) % 2),
                                     stroke_opacity=0.45 + 0.4 * rng.random())
                    curve.set_points_smoothly([O + S * P(px, py) for px, py in pts])
                    art.add(curve)
        # stable rockets: a tight bundle going straight up, one bold red
        for m in (0.3, 0.45):
            for da in (-5, 5):
                pts, _ = curl_run(m, da * DEGREES)
                art.add(VMobject(stroke_color=SEPIA, stroke_width=1.2, stroke_opacity=0.6)
                        .set_points_smoothly([O + S * P(px, py) for px, py in pts[::4]]))
        pts, ang = curl_run(MARGIN["big"], 5 * DEGREES, T=2.45)
        hero = VMobject(stroke_color=RED_INK, stroke_width=6).set_points_smoothly([O + S * P(px, py)
                                                                                  for px, py in pts[::4]])
        top = O + S * P(*pts[-1])
        r = Rocket("big", s=0.27, angle=PI / 2 - ang, markers=False)
        r.shift(top - r.world(0.0) + UP * 0.05)
        tumblers = VGroup()
        for side, m, T_ in ((1, -0.16, 1.9), (-1, -0.22, 1.75)):
            tp, ta = curl_run(m, side * 5 * DEGREES, T=T_)
            t_ = Rocket("small", s=0.085, angle=PI / 2 - ta, markers=False)
            tumblers.add(t_.shift(O + S * P(*tp[-1]) - t_.world(3.0)))
        # engraved launch puff
        puff = VGroup(*[Arc(radius=0.18 + 0.09 * i, start_angle=PI * 0.05, angle=PI * 0.9, color=SEPIA,
                            stroke_width=1.4, stroke_opacity=0.7 - 0.06 * i).move_arc_center_to(O + DOWN * 0.12)
                        for i in range(7)])
        ground = VMobject(stroke_color=INK, stroke_width=2.2).set_points_smoothly(
            [P(-6.4, -2.35), P(-4.8, -2.08), O + DOWN * 0.02, P(-1.7, -2.1), P(-0.2, -2.4)])
        hatch = VGroup()
        for k in range(46):
            x = -6.2 + 0.13 * k
            yt = ground.point_from_proportion(min(0.999, max(0.0, (x + 6.4) / 6.2)))[1] - 0.06
            hatch.add(Line(P(x, yt), P(x - 0.22, yt - 0.3), color=SEPIA, stroke_width=1, stroke_opacity=0.55))
        cap = VGroup(note("fins too small: they curl over", 19, SEPIA), note("big fins: straight up", 19, RED_INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(-3.3, -2.95))
        self.add(art, hatch, hero, puff, ground, r, tumblers, cap)
        title = VGroup(serif("Hickam’s", 84, INK, bold=True), serif("Wild Rockets", 84, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = serif("11 failures → nearly 4 miles", 38, RED_INK, bold=True)
        s1 = serif("why a rocket flies straight", 25, INK, italic=True)
        s2 = serif("the real Rocket Boys", 25, INK, italic=True)
        s3 = serif("Coalwood, West Virginia, 1957", 25, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.9)).move_to([3.6, 0.0, 0]).align_to(P(0.55, 0), LEFT)
        self.add(blk)


def _hatched_hill(pts, n=60, color=SEPIA):
    hill = VMobject(stroke_color=INK, stroke_width=2.2).set_points_smoothly(pts)
    hatch = VGroup()
    for k in range(n):
        q = hill.point_from_proportion((k + 0.5) / n)
        hatch.add(Line(q + DOWN * 0.06, q + DOWN * 0.36 + LEFT * 0.22, color=color, stroke_width=1,
                       stroke_opacity=0.55))
    return VGroup(hatch, hill)


def _title_block(l1, l2, hook, lines, x_left=0.55, width=5.9):
    title = VGroup(serif(l1, 84, INK, bold=True), serif(l2, 84, RED_INK, bold=True)) \
        .arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    hk = serif(hook, 38, RED_INK, bold=True)
    subs = VGroup(*[serif(t, 25, INK if i < len(lines) - 1 else FADED, italic=True) for i, t in enumerate(lines)]) \
        .arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    blk = VGroup(title, hk, subs).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    blk.scale_to_fit_width(min(blk.width, width)).move_to([3.6, 0.0, 0]).align_to(P(x_left, 0), LEFT)
    return blk


class HickamThumbTown(Scene):
    """A/B thumbnail for 'Teenagers in a Coal Town Taught Themselves Rocket Science' (owner, 2026-12-16).
    Still: manim -qh -s episodes/I081_hickam_rockets.py HickamThumbTown
    An engraved coal town at night: hills, the mine tipple, company houses, Sputnik's arc across the stars,
    six teenagers on the slack dump, and their rocket climbing on a long curving red trail (stylised)."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        rng = np.random.default_rng(1957)
        stars = VGroup(*[Dot(P(x, y), radius=rng.uniform(0.012, 0.03), color=INK).set_opacity(rng.uniform(0.3, 0.7))
                         for x, y in zip(rng.uniform(-6.4, -0.4, 70), rng.uniform(0.6, 3.5, 70))])
        sput_arc = VGroup(*[ArcBetweenPoints(P(-6.6, 1.6 + 0.06 * k), P(-0.4, 3.0 + 0.06 * k), angle=-0.45,
                                             color=SEPIA, stroke_width=0.8, stroke_opacity=0.35 - 0.05 * k)
                            for k in range(5)])
        sput = VGroup(Dot(radius=0.06, color=INK), *[Line(ORIGIN, 0.26 * np.array([np.cos(a), np.sin(a), 0]),
                                                           color=INK, stroke_width=1.2) for a in (2.4, 2.7, 3.6, 3.9)]) \
            .move_to(sput_arc[0].point_from_proportion(0.32))
        sput_l = note("Sputnik, October 1957", 17, SEPIA).next_to(sput, DOWN, buff=0.12).shift(RIGHT * 0.3)
        stars = VGroup(*[s_ for s_ in stars if np.linalg.norm(s_.get_center() - sput_l.get_center()) > 1.3])
        far = _hatched_hill([P(-6.6, -0.9), P(-5.4, -0.2), P(-4.3, -0.65), P(-3.0, 0.15), P(-1.6, -0.5),
                             P(-0.2, -0.1)], n=55, color=FADED)
        far[0].set_stroke(opacity=0.35)
        houses = VGroup()
        for k in range(6):
            base = Rectangle(width=0.46, height=0.32, stroke_color=INK, stroke_width=1.3, fill_color=PAPER,
                             fill_opacity=1).move_to(P(-6.05 + 0.55 * k, -1.5))
            roof = Polygon(base.get_corner(UL) + LEFT * 0.05, base.get_corner(UR) + RIGHT * 0.05,
                           base.get_top() + UP * 0.2, stroke_color=INK, stroke_width=1.3, fill_color=SEPIA,
                           fill_opacity=0.6)
            win = Square(0.09, stroke_width=0, fill_color="#d9a441", fill_opacity=0.9).move_to(base)
            houses.add(VGroup(base, roof, win))
        tip = VGroup(Rectangle(width=0.75, height=1.3, stroke_color=INK, stroke_width=1.5, fill_color=PAPER,
                               fill_opacity=1).move_to(P(-1.25, -0.95)),
                     Line(P(-1.62, -0.3), P(-0.88, -1.6), color=INK, stroke_width=1.1),
                     Line(P(-0.88, -0.3), P(-1.62, -1.6), color=INK, stroke_width=1.1),
                     Polygon(P(-1.67, -0.3), P(-0.83, -0.3), P(-1.25, 0.08), stroke_color=INK, stroke_width=1.5,
                             fill_color=SEPIA, fill_opacity=0.6),
                     Line(P(-0.88, -0.6), P(0.1, -1.6), color=INK, stroke_width=2.2))
        tip_l = note("the mine", 15, FADED).next_to(tip, UP, buff=0.08)
        near = _hatched_hill([P(-6.6, -1.95), P(-5.2, -1.72), P(-3.6, -1.68), P(-2.2, -1.82), P(-0.9, -1.85),
                              P(0.2, -2.1)], n=70)
        boys = VGroup(*[person(0.42 + 0.06 * (k % 3)).move_to(P(-2.6 + 0.27 * k, -1.54)) for k in range(6)])
        launch = P(-2.95, -1.66)
        trail = VGroup()
        for w_, op in ((9, 0.18), (5, 0.35), (2.6, 1.0)):
            trail.add(VMobject(stroke_color=RED_INK, stroke_width=w_, stroke_opacity=op).set_points_smoothly(
                [launch, P(-2.9, -0.7), P(-2.7, 0.5), P(-2.3, 1.7), P(-1.9, 2.6)]))
        smoke = VGroup(*[Circle(radius=r, stroke_color=SEPIA, stroke_width=1, stroke_opacity=0.5)
                         .move_to(launch + P(dx, 0.08)) for r, dx in ((0.16, -0.25), (0.2, 0.05), (0.13, 0.3),
                                                                      (0.1, -0.45))])
        end = trail[-1].get_end()
        d = trail[-1].point_from_proportion(1.0) - trail[-1].point_from_proportion(0.97)
        rk = Rocket("big", s=0.17, angle=np.arctan2(d[1], d[0]), markers=False)
        rk.shift(end - rk.world(0.0))
        self.add(stars, sput_arc, sput, sput_l, far, houses, tip, tip_l, near, smoke, trail, rk, boys)
        self.add(_title_block("Coal Town", "Rocket Boys", "taught themselves rocket science",
                              ["six teenagers and a mining town", "after Sputnik: 1957 to 1960",
                               "Coalwood, West Virginia"]))


class HickamThumbFailed(Scene):
    """A/B thumbnail for '11 Rockets Failed. Then These Coal-Town Teens Sent One Nearly 4 Miles Up' (owner, 2026-12-16).
    Still: manim -qh -s episodes/I081_hickam_rockets.py HickamThumbFailed
    Eleven engraved failures (paths from the episode's pitch model, each ending in a small red cross),
    then one red trail rising straight to 'nearly 4 miles'."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        O = P(-3.7, -2.05)
        S = 2.5
        fails = VGroup()
        marks = VGroup()
        specs = [(-0.5, 1), (-0.35, -1), (-0.25, 1), (-0.18, -1), (-0.12, 1), (-0.42, -1), (-0.3, 1),
                 (-0.21, -1), (-0.15, 1), (-0.09, -1), (-0.55, 1)]
        for k, (m, side) in enumerate(specs):
            pts, _ = curl_run(m, side * (3 + k % 3) * DEGREES, T=4.0)
            pts = pts[::3]
            for w_, op in ((3.5, 0.15), (1.4, 0.8)):
                fails.add(VMobject(stroke_color=SEPIA if k % 2 else INK, stroke_width=w_, stroke_opacity=op)
                          .set_points_smoothly([O + S * P(px, py) for px, py in pts]))
            e = O + S * P(*pts[-1]) + UP * 0.05
            marks.add(VGroup(Line(e + P(-0.09, -0.09), e + P(0.09, 0.09), color=RED_INK, stroke_width=3),
                             Line(e + P(-0.09, 0.09), e + P(0.09, -0.09), color=RED_INK, stroke_width=3)))
        marks = VGroup()
        count = VGroup(serif("11 failed", 30, RED_INK, bold=True), note("Hickam’s count", 17, SEPIA)) \
            .arrange(DOWN, buff=0.04).move_to(P(-5.45, 2.85))
        pts, ang = curl_run(MARGIN["big"], 4 * DEGREES, T=2.9)
        hero = VGroup(*[VMobject(stroke_color=RED_INK, stroke_width=w_, stroke_opacity=op).set_points_smoothly(
            [O + RIGHT * 2.3 + 0.95 * S * P(px, py) for px, py in pts[::4]]) for w_, op in ((12, 0.15), (6, 1.0))])
        top = hero[-1].get_end()
        rk = Rocket("big", s=0.25, angle=PI / 2 - ang, markers=False)
        rk.shift(top - rk.world(0.0) + UP * 0.05)
        four = VGroup()
        arrow = CurvedArrow(P(-4.3, 2.3), P(-1.95, 2.75), angle=-0.6, color=RED_INK, stroke_width=4, tip_length=0.2)
        then = note("then", 24, RED_INK).next_to(arrow, UP, buff=0.05)
        ground = _hatched_hill([P(-6.4, -2.3), P(-4.8, -2.06), O + RIGHT * 1.0, P(-0.6, -2.3)], n=55)
        self.add(ground, fails, marks, count, hero, rk, four, arrow, then)
        self.add(_title_block("11 Failed.", "Then One Flew.", "nearly 4 miles up",
                              ["coal-town teenagers, 1957 to 1960", "the rocket they called Auk XXXI",
                               "Coalwood, West Virginia"]))
