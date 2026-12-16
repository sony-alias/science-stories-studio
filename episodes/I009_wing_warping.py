"""I009 Wilbur Wright's Twisted Box (Wing Warping: How the Wrights Learned to Steer), a Science Stories episode.

Story after David McCullough, The Wright Brothers (Simon & Schuster, 2015), told in our own words.
Facts checked against the Wright Brothers Aeroplane Company's history pages (A Warped Experiment; Wagging Its Tail;
The Last Piece of the Puzzle), the National Park Service ("Road to First Flight"), the Smithsonian's wing-warping
lesson, the Smithsonian's Lilienthal glider record, NASA Glenn and NASA Armstrong pages, the FAA Pilot's Handbook of
Aeronautical Knowledge (chapter 6) and US patent 821,393.
Script and sources: episodes/I009_script.md

The lift and drag arrows are drawn from the thin-wing rule (lift grows in a straight line with the angle; drag grows
with lift squared) and are schematic in size; the box, gliders, cradle and kite are stylised drawings (labelled).

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I009_wing_warping.py WingWarping
Then:    scripts/finish_video.sh media/videos/I009_wing_warping/1080p30/WingWarping.mp4 out/I009_wing_warping.mp4
Thumb:   manim -qh -s episodes/I009_wing_warping.py WingWarpingThumbV2   (the first version: WingWarpingThumb)
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I009_wing_warping.py WingWarpingShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Wilbur Wright's": "wˈɪlbɚ ɹˈaɪts",
    "Wilbur's": "wˈɪlbɚz",
    "Orville's": "ˈɔːɹvɪlz",
    "Wrights'": "ɹˈaɪts",
    "Lilienthal's": "lˈiːliəntɑːlz",
    "Lilienthal": "lˈiːliəntɑːl",
    "Chanute": "ʃənˈuːt",
    "Kill Devil Hills": "kˈɪl dˈɛvəl hˈɪlz",
    "a Gulfstream": "ɐ ɡˈʌlfstɹiːm",
    "U.S. Air Force": "jˌuːˈɛs ˈɛɹ fˈɔːɹs",
    "twist that Wilbur Wright saw": "twˈɪst ðæt wˈɪlbɚ ɹˈaɪt sˈɔː",
    "Gulfstream": "ɡˈʌlfstɹiːm",
})

SAND = "#d9c28f"
SKY_WASH = "#c7d3d6"


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


def person(kind, name, years, scale=0.6):
    c = cameo("modern", scale)
    if kind == "wilbur":            # Wilbur was clean-shaven; Orville kept a moustache
        c[2][1][0].set_fill(opacity=0)
    lab = serif(name, 22, INK).next_to(c, DOWN, buff=0.12)
    sub = note(years, 15).next_to(lab, DOWN, buff=0.04)
    return VGroup(c, lab, sub)


# ---------------- the physics used for arrow sizes (schematic magnitudes) ----------------
A0 = 3.0                         # zero-lift angle of a cambered wing, degrees below zero (schematic)


def lift_of(alpha_deg):
    """Thin-wing rule: lift coefficient grows in a straight line with the angle (2 pi per radian)."""
    return 2 * PI * np.radians(alpha_deg + A0)


def drag_of(alpha_deg, ar=6.0, cd0=0.02):
    """Drag coefficient: a constant part plus the part that comes with lift (grows with lift squared)."""
    cl = lift_of(alpha_deg)
    return cd0 + cl ** 2 / (PI * ar)


assert lift_of(6) > lift_of(4) > lift_of(2)            # more angle, more lift
assert drag_of(6) > drag_of(2)                         # and more drag on the same wing


# ---------------- drawings ----------------
def twisted_box(theta, L=5.4, W=1.0, H=0.55, center=ORIGIN, n=28, fill="#e8dcc0", stroke=INK, mark=True):
    """An oblique drawing of a long, thin box twisted along its length by +/- theta (radians) at the two ends.
    X runs along the span, Y is the chord (near edge = leading edge, facing the viewer), Z is up."""
    def proj(X, Y, Z):
        return np.array([X + 0.42 * Y, Z + 0.55 * Y, 0]) + center

    def pt(X, Y, Z):
        a = theta * X / (L / 2)           # leading edge up at +X, down at -X
        phi = -a
        Y2 = Y * np.cos(phi) - Z * np.sin(phi)
        Z2 = Y * np.sin(phi) + Z * np.cos(phi)
        return proj(X, Y2, Z2)

    xs = np.linspace(-L / 2, L / 2, n + 1)
    g = VGroup()
    top = VGroup()
    front = VGroup()
    for x0, x1 in zip(xs[:-1], xs[1:]):
        top.add(Polygon(pt(x0, -W / 2, H / 2), pt(x1, -W / 2, H / 2), pt(x1, W / 2, H / 2), pt(x0, W / 2, H / 2),
                        stroke_width=0, fill_color=fill, fill_opacity=1))
        front.add(Polygon(pt(x0, -W / 2, -H / 2), pt(x1, -W / 2, -H / 2), pt(x1, -W / 2, H / 2),
                          pt(x0, -W / 2, H / 2), stroke_width=0, fill_color="#cdb98f", fill_opacity=1))
    end = Polygon(pt(L / 2, -W / 2, -H / 2), pt(L / 2, W / 2, -H / 2), pt(L / 2, W / 2, H / 2),
                  pt(L / 2, -W / 2, H / 2), stroke_color=stroke, stroke_width=2, fill_color="#bfa979",
                  fill_opacity=1)
    edges = VGroup()
    for (Y, Z) in [(-W / 2, H / 2), (W / 2, H / 2), (-W / 2, -H / 2)]:
        edges.add(VMobject(stroke_color=stroke, stroke_width=2.4).set_points_smoothly(
            [pt(x, Y, Z) for x in xs]))
    hidden = VMobject(stroke_color=stroke, stroke_width=1.2, stroke_opacity=0.45).set_points_smoothly(
        [pt(x, W / 2, -H / 2) for x in xs])
    left_end = VGroup(Line(pt(-L / 2, -W / 2, -H / 2), pt(-L / 2, -W / 2, H / 2), color=stroke, stroke_width=2.4),
                      Line(pt(-L / 2, -W / 2, H / 2), pt(-L / 2, W / 2, H / 2), color=stroke, stroke_width=2.4))
    g.add(hidden, top, front, end, edges, left_end)
    if mark:   # thin printed stripes on the top face, so the twist reads
        for f in (0.25, 0.5, 0.75):
            g.add(VMobject(stroke_color=SEPIA, stroke_width=1, stroke_opacity=0.6).set_points_smoothly(
                [pt(x, -W / 2 + f * W, H / 2) for x in xs]))
    return g


def box_tip_point(theta, side, L=5.4, W=1.0, H=0.55, center=ORIGIN):
    """Screen point of the top leading-edge corner at one end (side = -1 left, +1 right)."""
    X = side * L / 2
    a = theta * X / (L / 2)
    phi = -a
    Y, Z = -W / 2, H / 2
    Y2 = Y * np.cos(phi) - Z * np.sin(phi)
    Z2 = Y * np.sin(phi) + Z * np.cos(phi)
    return np.array([X + 0.42 * Y2, Z2 + 0.55 * Y2, 0]) + center


def airfoil(chord=1.0, camber=0.07, thick=0.05, color=INK, fill=PAPER_DARK):
    xs = np.linspace(0, 1, 40)
    yc = 4 * camber * xs * (1 - xs)
    yt = thick * 2.4 * np.sqrt(np.clip(xs, 0, 1)) * (1 - xs)
    upper = [np.array([chord * (x - 0.5), chord * (c + t), 0]) for x, c, t in zip(xs, yc, yt)]
    lower = [np.array([chord * (x - 0.5), chord * (c - t * 0.3), 0]) for x, c, t in zip(xs[::-1], yc[::-1], yt[::-1])]
    m = VMobject(stroke_color=color, stroke_width=1.8, fill_color=fill, fill_opacity=1)
    m.set_points_as_corners(upper + lower + [upper[0]])
    return m


def biplane_front(span=5.6, gap=0.62, color=INK):
    """Front view of a Wright-style biplane (schematic): two wings, struts, the pilot between."""
    top = Line(P(-span / 2, gap / 2), P(span / 2, gap / 2), color=color, stroke_width=5)
    bot = Line(P(-span / 2, -gap / 2), P(span / 2, -gap / 2), color=color, stroke_width=5)
    struts = VGroup(*[Line(P(x, -gap / 2), P(x, gap / 2), color=color, stroke_width=1.6)
                      for x in np.linspace(-span / 2 + 0.1, span / 2 - 0.1, 7)])
    pilot = Circle(radius=0.11, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0, -gap / 2 + 0.13))
    return VGroup(top, bot, struts, pilot)


def glider_side(span=2.4, gap=0.55, color=INK):
    def wing(y, w):
        return ArcBetweenPoints([-w / 2, y, 0], [w / 2, y, 0], angle=-0.35, color=color, stroke_width=4)
    top, bot = wing(gap / 2, span * 0.42), wing(-gap / 2, span * 0.42)
    struts = VGroup(*[Line([x, -gap / 2 + 0.03, 0], [x, gap / 2 + 0.03, 0], color=color, stroke_width=1.5)
                      for x in (-0.35, 0.0, 0.35)])
    elev = ArcBetweenPoints([-span * 0.62, 0.02, 0], [-span * 0.44, 0.02, 0], angle=-0.4, color=color,
                            stroke_width=3)
    booms = VGroup(Line([-span * 0.53, 0.02, 0], [-span * 0.21, gap / 2, 0], color=color, stroke_width=1),
                   Line([-span * 0.53, 0.02, 0], [-span * 0.21, -gap / 2, 0], color=color, stroke_width=1))
    return VGroup(top, bot, struts, elev, booms)


def dunes(y=-2.3):
    pts = [[-6.75, y + 0.05, 0], [-4.5, y + 0.6, 0], [-2.0, y, 0], [1.0, y + 0.45, 0], [4.0, y - 0.1, 0],
           [6.75, y + 0.3, 0]]
    curve = VMobject(stroke_color=SEPIA, stroke_width=2).set_points_smoothly([np.array(p) for p in pts])
    fill = Polygon(*[curve.point_from_proportion(t) for t in np.linspace(0, 1, 80)],
                   [6.75, -3.0, 0], [-6.75, -3.0, 0], stroke_width=0, fill_color=SAND, fill_opacity=0.55)
    return VGroup(fill, curve)


def glider_top(span=5.0, chord=0.75, tail="none", rudder=0.0, color=INK):
    """Top view of a Wright glider, nose pointing up the screen (schematic).
    tail: 'none' (1901), 'fixed' (1902, two fixed vanes) or 'rudder' (movable, deflected by `rudder` radians)."""
    wing = Rectangle(width=span, height=chord, stroke_color=color, stroke_width=2.2, fill_color="#e8dcc0",
                     fill_opacity=1)
    ribs = VGroup(*[Line(P(x, -chord / 2), P(x, chord / 2), color=SEPIA, stroke_width=0.8, stroke_opacity=0.7)
                    for x in np.linspace(-span / 2 + 0.25, span / 2 - 0.25, 13)])
    elev = Rectangle(width=1.5, height=0.32, stroke_color=color, stroke_width=1.8, fill_color="#e8dcc0",
                     fill_opacity=1).move_to(P(0, chord / 2 + 0.75))
    booms = VGroup(Line(P(-0.45, chord / 2), P(-0.35, chord / 2 + 0.6), color=color, stroke_width=1.2),
                   Line(P(0.45, chord / 2), P(0.35, chord / 2 + 0.6), color=color, stroke_width=1.2))
    g = VGroup(wing, ribs, elev, booms)
    if tail != "none":
        hinge = P(0, -chord / 2 - 0.85)
        tb = VGroup(Line(P(-0.3, -chord / 2), hinge + P(-0.12, 0.05), color=color, stroke_width=1.2),
                    Line(P(0.3, -chord / 2), hinge + P(0.12, 0.05), color=color, stroke_width=1.2))
        ang = 0.0 if tail == "fixed" else rudder
        d = np.array([np.sin(ang), -np.cos(ang), 0])
        if tail == "fixed":
            vanes = VGroup(*[Line(hinge + P(dx, 0), hinge + P(dx, -0.5), color=RED_INK if False else color,
                                  stroke_width=5) for dx in (-0.1, 0.1)])
        else:
            vanes = Line(hinge, hinge + 0.55 * d, color=RED_INK, stroke_width=6)
        g.add(tb, vanes)
    return g


def pilot_cradle():
    """Schematic of the 1902 control: a hip cradle on a rail, wires to the wing tips and the rudder."""
    rail = Line(P(-0.9, 0), P(0.9, 0), color=INK, stroke_width=3)
    cradle = RoundedRectangle(corner_radius=0.08, width=0.7, height=0.42, stroke_color=INK, stroke_width=2,
                              fill_color=PAPER_DARK, fill_opacity=1)
    return rail, cradle


def hang_glider():
    """A Lilienthal-style glider with a hanging pilot, stylised (not a drawing of any one machine)."""
    left = VMobject(stroke_color=INK, stroke_width=2, fill_color="#e8dcc0", fill_opacity=1).set_points_smoothly(
        [P(0, 0.2), P(-0.9, 0.62), P(-2.0, 0.6), P(-2.7, 0.25), P(-2.3, -0.15), P(-1.2, -0.22), P(0, 0.0), P(0, 0.2)])
    right = left.copy().flip(UP, about_point=ORIGIN)
    ribs = VGroup(*[Line(P(0, 0.12), P(s * x, y), color=SEPIA, stroke_width=0.9)
                    for s in (-1, 1) for x, y in ((0.9, 0.6), (1.7, 0.6), (2.5, 0.3), (2.1, -0.17))])
    tail = Polygon(P(1.7, 0.25), P(2.3, 0.65), P(2.3, -0.1), stroke_color=INK, stroke_width=1.5,
                   fill_color="#e8dcc0", fill_opacity=1).shift(LEFT * 0.0)
    head = Circle(radius=0.12, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0, 0.0))
    body = Line(P(0, -0.1), P(0, -0.75), color=INK, stroke_width=5)
    return VGroup(left, right, ribs, head, body)


def legs_of(center, swing):
    hip = center + P(0, -0.75)
    return VGroup(Line(hip, hip + P(0.32 * swing - 0.06, -0.6), color=INK, stroke_width=4),
                  Line(hip, hip + P(0.32 * swing + 0.06, -0.6), color=INK, stroke_width=4))


def kite_front():
    k = biplane_front(span=2.6, gap=0.5)
    k[3].set_opacity(0)
    return k


def paper_plane(flap_l=0.0, flap_r=0.0, fin=False):
    """Top view of a paper dart with two cut flaps at the back edge (flap value: +1 up, -1 down; drawn as colour)."""
    body = Polygon(P(0, 1.3), P(-1.5, -0.8), P(-0.15, -0.55), P(0, -0.8), P(0.15, -0.55), P(1.5, -0.8),
                   stroke_color=INK, stroke_width=2, fill_color="#f4ecd8", fill_opacity=1)
    crease = Line(P(0, 1.3), P(0, -0.8), color=SEPIA, stroke_width=1)
    g = VGroup(body, crease)
    for side, fl in ((-1, flap_l), (1, flap_r)):
        a, b = P(side * 1.05, -0.69), P(side * 1.42, -0.78)
        flap = Polygon(a, b, b + P(0, 0.18), a + P(0, 0.18), stroke_color=INK, stroke_width=1.4,
                       fill_color=(RED_INK if fl > 0 else BLUE_INK) if fl else "#f4ecd8",
                       fill_opacity=0.55 if fl else 1)
        g.add(flap)
    if fin:
        g.add(Line(P(0, -0.2), P(0, -0.8), color=RED_INK, stroke_width=6))
    return g


def modern_plane_top():
    fus = RoundedRectangle(corner_radius=0.18, width=0.38, height=3.3, stroke_color=INK, stroke_width=2,
                           fill_color="#e8dcc0", fill_opacity=1)
    wing = Polygon(P(-2.6, -0.15), P(2.6, -0.15), P(2.6, 0.25), P(0.2, 0.65), P(-0.2, 0.65), P(-2.6, 0.25),
                   stroke_color=INK, stroke_width=2, fill_color="#e8dcc0", fill_opacity=1)
    tailp = Polygon(P(-0.9, -1.45), P(0.9, -1.45), P(0.9, -1.25), P(0, -1.0), P(-0.9, -1.25),
                    stroke_color=INK, stroke_width=2, fill_color="#e8dcc0", fill_opacity=1)
    ail_l = Rectangle(width=0.9, height=0.16, stroke_color=INK, stroke_width=1.5, fill_color=BLUE_INK,
                      fill_opacity=0.5).move_to(P(-2.0, -0.07))
    ail_r = Rectangle(width=0.9, height=0.16, stroke_color=INK, stroke_width=1.5, fill_color=RED_INK,
                      fill_opacity=0.5).move_to(P(2.0, -0.07))
    fin = Line(P(0, -1.0), P(0, -1.65), color=INK, stroke_width=5)
    return VGroup(wing, tailp, fus, ail_l, ail_r, fin)


class WingWarping(NarratedScene):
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

        def rest(minimum=0.3):
            return max(minimum, self._vo_end - self.renderer.time - 0.05)

        def done():
            self.vo_wait()

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Wilbur Wright’s Twisted Box", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how the Wrights learned to steer", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after David McCullough, The Wright Brothers (2015)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Wilbur Wright's twisted box.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= hook: the shop, 1899 =================
        place = ink_card(VGroup(spaced("summer 1899", 16, SEPIA), serif("Dayton, Ohio", 26, INK))
                         .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(-4.6, 2.7))
        wil = person("wilbur", "Wilbur Wright", "1867 to 1912 · silhouette stylised").move_to(P(-4.6, 0.1))
        wheel = VGroup(Circle(radius=0.75, stroke_color=SEPIA, stroke_width=3),
                       *[Line(ORIGIN, 0.75 * np.array([np.cos(a), np.sin(a), 0]), color=SEPIA, stroke_width=0.8)
                         for a in np.linspace(0, TAU, 16, endpoint=False)]).move_to(P(4.9, 1.9))
        shop = note("a bicycle shop", 16, SEPIA).next_to(wheel, DOWN, buff=0.1)
        line("Dayton, Ohio, in the summer of 1899.", FadeIn(place, shift=DOWN * 0.1), FadeIn(wheel), FadeIn(shop),
             run_time=1.0)
        self.play(Rotate(wheel, -PI / 2), run_time=rest(), rate_func=linear)
        done()
        line("Wilbur Wright, a thirty-two-year-old bicycle maker, is talking with a customer in his shop.",
             FadeIn(wil, shift=UP * 0.1), Rotate(wheel, -PI / 3), run_time=1.0)
        self.play(Rotate(wheel, -PI), run_time=rest(), rate_func=linear)
        done()
        theta = ValueTracker(0.0)
        BOXC = P(1.1, -0.2)
        box = always_redraw(lambda: twisted_box(theta.get_value(), center=BOXC))
        box_l = note("an empty box that held a bicycle inner tube (drawing)", 16).move_to(P(1.1, -1.9))
        line("In his hands is a long, thin cardboard box, empty, that once held a bicycle inner tube.",
             FadeIn(box), FadeIn(box_l), run_time=1.0)
        done()
        line("Without really thinking about it, he squeezes the box, and twists it.",
             theta.animate.set_value(0.55), run_time=rest(1.5), rate_func=there_and_back_with_pause)
        done()
        line("And in that twisted box, he sees a way to steer a flying machine.",
             theta.animate.set_value(0.55), run_time=2.0)
        self.play(theta.animate.set_value(-0.55), run_time=rest(1.0), rate_func=smooth)
        done()
        line("To see why that mattered, we need the puzzle first.", theta.animate.set_value(0.0), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(place, wil, wheel, shop, box_l)), FadeOut(box), run_time=0.8)
        self.remove(box)

        # ================= the puzzle: balance =================
        roll = ValueTracker(0.0)
        BPC = P(0, 0.4)
        bp = always_redraw(lambda: biplane_front().rotate(roll.get_value(), about_point=ORIGIN).shift(BPC))
        horizon = DashedLine(P(-4.0, 0.4), P(4.0, 0.4), color=SEPIA, stroke_width=1.2, dash_length=0.12)
        fv = note("front view, schematic", 15).move_to(P(0, -1.7))
        line("A flying machine is balanced on nothing but air.", FadeIn(bp), FadeIn(horizon), FadeIn(fv),
             run_time=1.0)
        done()
        gust = Arrow(P(-2.6, -1.4), P(-2.6, -0.25), buff=0, color=BLUE_INK, stroke_width=5)
        gust_l = note("gust", 16, BLUE_INK).next_to(gust, LEFT, buff=0.1)
        line("A gust lifts one side, and the whole machine begins to tip over.", GrowArrow(gust), FadeIn(gust_l),
             run_time=0.8)
        self.play(roll.animate.set_value(-0.42), FadeOut(gust), FadeOut(gust_l), run_time=rest(1.5),
                  rate_func=rush_into)
        done()
        line("So how do you level it again?", run_time=0.6)
        done()
        self.wait(0.7)
        line("The obvious answer was to move your body.", roll.animate.set_value(0.0), run_time=1.6)
        done()
        self.play(clear(), FadeOut(VGroup(horizon, fv)), FadeOut(bp), run_time=0.7)
        self.remove(bp)

        # ================= Lilienthal =================
        swing = ValueTracker(0.0)
        HGC = P(0.6, 1.1)
        hg = hang_glider().move_to(HGC)
        lop = ValueTracker(1.0)
        legs = always_redraw(lambda: legs_of(hg[3].get_center() + P(0, 0.0), swing.get_value())
                             .set_stroke(opacity=lop.get_value()))
        hg_l = note("a weight-shift glider of the 1890s, stylised", 15).move_to(P(0.6, -1.55))
        lil = ink_card(VGroup(serif("Otto Lilienthal", 26, INK), note("German glider pioneer", 16, INK))
                       .arrange(DOWN, buff=0.06), pad=0.22).move_to(P(-4.4, 2.6))
        line("The German glider pioneer Otto Lilienthal steered by swinging his legs, to shift his weight.",
             FadeIn(hg), FadeIn(legs), FadeIn(hg_l), FadeIn(lil, shift=DOWN * 0.1), run_time=1.0)
        self.play(swing.animate.set_value(1.0), Rotate(hg, -0.12, about_point=HGC), run_time=1.2)
        self.play(swing.animate.set_value(-1.0), Rotate(hg, 0.24, about_point=HGC), run_time=1.6)
        self.play(swing.animate.set_value(0.0), Rotate(hg, -0.12, about_point=HGC), run_time=rest(1.0))
        done()
        count = note("close to 2,000 flights", 20, RED_INK).move_to(P(4.4, 2.6))
        line("He made close to two thousand short flights.", FadeIn(count, shift=UP * 0.1), run_time=0.8)
        done()
        # the death: its own moment, picture quietening
        self.play(clear(), FadeOut(count), hg_l.animate.set_opacity(0.0), run_time=0.8)
        self.wait(0.8)
        line("On the ninth of August, 1896, a gust tipped his glider's nose up, and it stalled and fell.",
             hg.animate.set_opacity(0.35), lop.animate.set_value(0.35), run_time=1.6)
        done()
        dates = note("Otto Lilienthal · 1848 to 1896", 20, INK).move_to(P(0.6, -1.4))
        line("Otto Lilienthal died the next day. He was forty-eight.", FadeIn(dates), run_time=1.2)
        done()
        self.wait(1.4)
        self.play(clear(), FadeOut(VGroup(hg, legs, dates, lil, hg_l)), run_time=1.0)
        self.remove(legs)
        self.wait(0.4)

        limit = ink_card(VGroup(note("a body can shift only so much weight, so fast", 20, INK),
                                note("the Smithsonian’s Lilienthal record: weight shift limits the size of a glider",
                                     14)).arrange(DOWN, buff=0.08), pad=0.25).move_to(P(0, 1.2))
        line("A swinging body can shift only so much weight, and only so fast. A bigger machine would need a "
             "better way.", FadeIn(limit, shift=UP * 0.1), run_time=1.0)
        done()
        letter = ink_card(VGroup(spaced("30 May 1899", 15, SEPIA), serif("Wilbur Wright to the Smithsonian", 24, INK),
                                 note("asking for what had been written on flight", 16, INK)).arrange(DOWN, buff=0.07),
                          pad=0.25, rot=-0.03).move_to(P(0, -1.0))
        line("In May 1899, Wilbur had written to the Smithsonian Institution, asking for what it had on flight.",
             FadeIn(letter, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(limit, letter)), run_time=0.7)

        # ================= birds =================
        def bird(t):
            """A soaring bird, front view: wings tilted by twist t (+ = left tip up, right tip down)."""
            body = Ellipse(width=0.34, height=0.5, fill_color=INK, fill_opacity=1, stroke_width=0)
            lw = VMobject(stroke_color=INK, stroke_width=6).set_points_smoothly(
                [P(-0.1, 0.05), P(-1.2, 0.35), P(-2.4, 0.25 + 0.0)])
            rw = lw.copy().flip(UP, about_point=ORIGIN)
            tips = VGroup()
            for s in (-1, 1):
                tilt = s * t
                c = P(s * 2.0, 0.28)
                tips.add(airfoil(1.1, 0.07, 0.07, INK, PAPER_DARK).rotate(tilt).move_to(c + P(0, -0.95)))
                tips.add(DashedLine(c + P(0, -0.05), c + P(0, -0.7), color=FADED, stroke_width=1, dash_length=0.06))
            return VGroup(body, lw, rw, tips)

        bt = ValueTracker(0.0)
        BC = P(0, 1.2)
        bd = always_redraw(lambda: bird(bt.get_value()).rotate(-0.4 * bt.get_value(), about_point=ORIGIN)
                           .shift(BC))
        tipnote = note("under each tip: its cross-section, air coming from the left", 15).move_to(P(0, -1.3))
        line("Birds do it differently. They change the angle at which each wing tip meets the air.",
             FadeIn(bd), FadeIn(tipnote), run_time=1.0)
        self.play(bt.animate.set_value(0.35), run_time=rest(1.2))
        done()
        line("One tip tilts up, the other tilts down, and the bird rolls.", bt.animate.set_value(0.7),
             run_time=rest(1.5))
        done()
        quote = ink_card(VGroup(serif("“an animated windmill”", 30, INK),
                                note("Wilbur Wright on a buzzard with one wing tip twisted up and the other down,", 15),
                                note("in a letter to the engineer Octave Chanute, as quoted by the Smithsonian", 15))
                         .arrange(DOWN, buff=0.08), pad=0.28).move_to(P(0, -1.75)).set_z_index(4)
        line("Writing to the engineer Octave Chanute, Wilbur said that a buzzard with its wing tips twisted this way "
             "becomes an animated windmill, and instantly begins to turn.", FadeOut(tipnote),
             FadeIn(quote, shift=UP * 0.1), bt.animate.set_value(-0.7), run_time=2.0)
        self.play(bt.animate.set_value(0.0), run_time=rest(1.0))
        done()
        line("But how do you make a machine do that? The brothers' first ideas were too complicated and too heavy.",
             FadeOut(quote), run_time=0.9)
        done()
        self.play(clear(), FadeOut(bd), run_time=0.7)
        self.remove(bd)

        # ================= the box =================
        theta.set_value(0.0)
        BOXC = P(0, 0.6)
        box = always_redraw(lambda: twisted_box(theta.get_value(), center=BOXC))
        line("Then came the box.", FadeIn(box), run_time=0.8)
        done()
        up_l = note("top: the upper wing", 17, INK).move_to(P(-3.6, 2.15))
        lo_l = note("bottom: the lower wing", 17, INK).move_to(P(-3.6, -0.75))
        up_a = Arrow(up_l.get_right() + RIGHT * 0.05, P(-1.2, 1.15), buff=0.05, color=SEPIA, stroke_width=2,
                     tip_length=0.14)
        lo_a = Arrow(lo_l.get_right() + RIGHT * 0.05, P(-1.6, 0.25), buff=0.05, color=SEPIA, stroke_width=2,
                     tip_length=0.14)
        line("Think of its top and its bottom as the two wings of a biplane.", FadeIn(up_l), FadeIn(lo_l),
             GrowArrow(up_a), GrowArrow(lo_a), run_time=1.0)
        done()
        lead = note("front edge, facing the wind", 16, BLUE_INK).move_to(P(0, -0.9))
        wind = VGroup(*[Arrow(P(x, -1.9), P(x + 0.35, -1.25), buff=0, color=BLUE_INK, stroke_width=2.5,
                              tip_length=0.12) for x in (-2.2, -0.3, 1.6)])
        line("Its long front edge faces the oncoming air.", FadeIn(lead), FadeIn(wind), run_time=0.8)
        done()
        self.play(FadeOut(VGroup(up_l, lo_l, up_a, lo_a)), run_time=0.5)
        tipR = always_redraw(lambda: Arrow(box_tip_point(theta.get_value(), 1, center=BOXC) + P(0.35, -0.6),
                                           box_tip_point(theta.get_value(), 1, center=BOXC) + P(0.35, 0.05),
                                           buff=0, color=RED_INK, stroke_width=4, tip_length=0.16)
                             .set_opacity(min(1, abs(theta.get_value()) * 4)))
        tipL = always_redraw(lambda: Arrow(box_tip_point(theta.get_value(), -1, center=BOXC) + P(-0.3, 0.6),
                                           box_tip_point(theta.get_value(), -1, center=BOXC) + P(-0.3, -0.05),
                                           buff=0, color=BLUE_INK, stroke_width=4, tip_length=0.16)
                             .set_opacity(min(1, abs(theta.get_value()) * 4)))
        self.add(tipR, tipL)
        line("Pinch one pair of corners at one end, and the opposite pair at the other end.",
             theta.animate.set_value(0.12), run_time=rest(1.5))
        done()
        line("The whole box twists. At one end the front edge tilts up. At the other end, it tilts down.",
             theta.animate.set_value(0.6), run_time=rest(2.0))
        done()
        nohinge = note("no hinges: the whole structure twists", 20, RED_INK).move_to(P(3.6, 2.6))
        line("There are no hinges. The twist runs smoothly through the whole structure.", FadeIn(nohinge),
             theta.animate.set_value(0.3), run_time=1.6)
        self.play(theta.animate.set_value(0.6), run_time=rest(1.0))
        done()
        name = serif("wing warping", 40, RED_INK).move_to(P(3.6, 2.6))
        line("Done to a pair of wings, it became known as wing warping.", FadeOut(nohinge), Write(name),
             run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(lead, wind, name)), FadeOut(box), FadeOut(tipR), FadeOut(tipL),
                  run_time=0.8)
        self.remove(box, tipR, tipL)

        # ================= why a tilt gives a roll =================
        alpha = ValueTracker(2.0)
        FOILC = P(-3.6, 0.9)
        foil = always_redraw(lambda: airfoil(2.4).rotate(-np.radians(alpha.get_value() * 2.2),
                                                         about_point=ORIGIN).shift(FOILC))
        flow = VGroup(*[Arrow(P(-6.2, 0.9 + dy), P(-5.3, 0.9 + dy), buff=0, color=BLUE_INK, stroke_width=2.5,
                              tip_length=0.12) for dy in (-0.4, 0.0, 0.4)])
        lift_arrow = always_redraw(lambda: Arrow(FOILC + P(0, 0.15), FOILC + P(0, 0.15 + 0.9 *
                                                                                lift_of(alpha.get_value())),
                                                 buff=0, color=RED_INK, stroke_width=5, tip_length=0.18))
        a_lab = always_redraw(lambda: note(f"angle to the air: {alpha.get_value():.0f}°", 18, INK)
                              .move_to(FOILC + P(0, -1.05)))
        sch = note("side view of a wing; angle drawn larger than life", 14).move_to(FOILC + P(0, -1.45))
        line("Why does a tilt make a wing lift more?", FadeIn(foil), FadeIn(flow), run_time=0.8)
        done()
        line("The angle at which a wing meets the air is called its angle of attack.", FadeIn(a_lab), FadeIn(sch),
             run_time=0.8)
        done()
        ax = Axes(x_range=[-3, 10, 1], y_range=[0, 1.6, 0.4], x_length=4.8, y_length=3.0, tips=False,
                  axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": False}).move_to(P(2.9, 0.75))
        xl = note("angle of attack", 16, INK).next_to(ax.x_axis, DOWN, buff=0.12)
        yl = note("lift", 16, INK).next_to(ax.y_axis, UP, buff=0.08)
        curve = ax.plot(lambda a: lift_of(a), x_range=[-3, 10], color=SEPIA, stroke_width=3)
        dot = always_redraw(lambda: Dot(ax.c2p(alpha.get_value(), lift_of(alpha.get_value())), radius=0.08,
                                        color=RED_INK))
        rule = note("thin-wing rule: lift grows in a straight line with the angle (schematic)", 14) \
            .next_to(ax, DOWN, buff=0.55)
        line("For small angles, lift grows in a nearly straight line with that angle.", Create(ax), FadeIn(xl),
             FadeIn(yl), Create(curve), FadeIn(dot), FadeIn(rule), FadeIn(lift_arrow), run_time=1.4)
        done()
        line("Tilt the front edge up a little, and the wing lifts a little more.", alpha.animate.set_value(7.0),
             run_time=rest(2.0))
        done()
        line("Tilt it down, and it lifts less.", alpha.animate.set_value(0.0), run_time=rest(1.6))
        done()
        self.play(clear(), FadeOut(VGroup(flow, a_lab, sch, ax, xl, yl, curve, rule)), FadeOut(foil),
                  FadeOut(dot), FadeOut(lift_arrow), run_time=0.8)
        self.remove(foil, dot, lift_arrow)

        # front view: warp -> unequal lift -> roll
        warp = ValueTracker(0.0)          # +1: left tips up (more lift on the left)
        roll.set_value(0.0)
        BPC = P(0, 0.2)

        def lift_pair():
            w = warp.get_value()
            r = roll.get_value()
            g = VGroup()
            for s in (-1, 1):
                a_tip = 4.0 - s * 3.0 * w
                L = 1.0 * lift_of(a_tip)
                base = P(s * 2.4, 0.36)
                rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
                b = rot @ base + BPC
                tip = b + rot @ P(0, L)
                g.add(Arrow(b, tip, buff=0, color=RED_INK, stroke_width=5, tip_length=0.18))
            return g

        bp = always_redraw(lambda: biplane_front().rotate(roll.get_value(), about_point=ORIGIN).shift(BPC))
        lifts = always_redraw(lift_pair)
        more = always_redraw(lambda: note("more lift", 17, RED_INK).move_to(P(-2.4, 2.1))
                             .set_opacity(min(1, warp.get_value() * 3)))
        less = always_redraw(lambda: note("less lift", 17, BLUE_INK).move_to(P(2.4, 2.1))
                             .set_opacity(min(1, warp.get_value() * 3)))
        fvn = note("front view, schematic; arrows from the thin-wing rule", 14).move_to(P(0, -1.6))
        line("Now put that on both wing tips at once.", FadeIn(bp), FadeIn(lifts), FadeIn(fvn), run_time=0.9)
        done()
        line("Warp the wings, and the tips that tilt up get more lift, while the tips that tilt down get less.",
             warp.animate.set_value(1.0), FadeIn(more), FadeIn(less), run_time=rest(2.0))
        done()
        line("More lift on one side than the other, and the machine rolls.", roll.animate.set_value(-0.35),
             run_time=rest(2.0))
        done()
        line("Warp the other way, and it rolls back.", warp.animate.set_value(-1.0), roll.animate.set_value(0.0),
             FadeOut(more), FadeOut(less), run_time=rest(2.0))
        done()
        self.play(clear(), warp.animate.set_value(0.0), run_time=0.6)
        self.play(FadeOut(bp), FadeOut(lifts), FadeOut(fvn), run_time=0.6)
        self.remove(bp, lifts, more, less)

        # ================= the kite, 1899 =================
        kroll = ValueTracker(0.0)
        KC = P(0.8, 1.3)
        kite = always_redraw(lambda: kite_front().rotate(kroll.get_value(), about_point=ORIGIN).shift(KC))
        ground = Line(P(-6.2, -2.3), P(6.2, -2.3), color=SEPIA, stroke_width=2)
        hands = VGroup(Line(P(-3.6, -2.3), P(-3.6, -1.6), color=INK, stroke_width=5),
                       Circle(radius=0.13, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(-3.6, -1.42)))
        sticks = VGroup(Line(P(-3.85, -1.75), P(-3.95, -1.35), color=SEPIA, stroke_width=4),
                        Line(P(-3.35, -1.75), P(-3.25, -1.35), color=SEPIA, stroke_width=4))
        strings = always_redraw(lambda: VGroup(
            *[Line(sticks[i].get_end(), KC + np.array([[np.cos(kroll.get_value()), -np.sin(kroll.get_value()), 0],
                                                       [np.sin(kroll.get_value()), np.cos(kroll.get_value()), 0],
                                                       [0, 0, 1]]) @ P(s * 1.3, -0.25),
                   color=FADED, stroke_width=1) for i, s in ((0, -1), (1, 1))]))
        kl = ink_card(VGroup(spaced("summer 1899", 15, SEPIA), serif("a biplane kite", 24, INK),
                             note("five or six feet across (sources differ)", 15, INK)).arrange(DOWN, buff=0.06),
                      pad=0.22).move_to(P(4.6, -0.8))
        stl = note("stylised", 13).move_to(P(-3.6, -2.55))
        line("That summer, Wilbur built a biplane kite, five or six feet across, with wings rigged to twist.",
             FadeIn(kite), FadeIn(ground), FadeIn(kl, shift=UP * 0.1), run_time=1.0)
        done()
        line("Holding a stick in each hand, he could warp its wings from the ground.", FadeIn(hands),
             FadeIn(sticks), FadeIn(strings), FadeIn(stl), run_time=0.9)
        self.play(Rotate(sticks[0], 0.3, about_point=sticks[0].get_start()),
                  Rotate(sticks[1], 0.3, about_point=sticks[1].get_start()), kroll.animate.set_value(0.3),
                  run_time=rest(1.2))
        done()
        line("Tilt the sticks, and the kite rolled. The idea worked.",
             Rotate(sticks[0], -0.6, about_point=sticks[0].get_start()),
             Rotate(sticks[1], -0.6, about_point=sticks[1].get_start()), kroll.animate.set_value(-0.3),
             run_time=rest(2.0))
        done()
        self.play(clear(), FadeOut(VGroup(ground, hands, sticks, kl, stl)), FadeOut(kite), FadeOut(strings),
                  run_time=0.8)
        self.remove(kite, strings)

        # ================= 1901: the wrong way =================
        dn = dunes()
        place2 = ink_card(VGroup(spaced("1901", 16, SEPIA), serif("Kill Devil Hills, North Carolina", 24, INK))
                          .arrange(DOWN, buff=0.08), pad=0.22).move_to(P(-4.2, 2.7))
        gl = glider_side(2.6).move_to(P(-1.0, 0.6))
        line("Two years later, on the sand dunes at Kill Devil Hills, North Carolina, the brothers were flying a "
             "glider big enough to carry a man.", FadeIn(dn), FadeIn(place2, shift=DOWN * 0.1), FadeIn(gl),
             run_time=1.0)
        self.play(gl.animate.shift(RIGHT * 2.2 + DOWN * 0.3), run_time=rest(1.5), rate_func=linear)
        done()
        line("The warping worked. But sometimes, the glider did something strange.", gl.animate.shift(RIGHT * 1.2),
             run_time=rest(1.5), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(dn, place2, gl)), run_time=0.7)

        # top view: intended turn vs nose swing
        psi = ValueTracker(0.0)
        GC = P(0, 0.35)
        gwarp = ValueTracker(0.0)

        def top_glider(tail="none", rud=None):
            def f():
                g = glider_top(tail=tail, rudder=(rud.get_value() if rud is not None else 0.0))
                g.rotate(psi.get_value(), about_point=ORIGIN).shift(GC)
                return g
            return f

        def drags():
            w = gwarp.get_value()
            g = VGroup()
            r = psi.get_value()
            rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
            for s in (-1, 1):
                a_tip = 4.0 - s * 3.0 * w
                d = 11.0 * drag_of(a_tip)
                b = rot @ P(s * 2.2, -0.38) + GC
                g.add(Arrow(b, b + rot @ P(0, -d), buff=0, color=RED_INK if s == -1 else BLUE_INK,
                            stroke_width=5, tip_length=0.16))
            return g

        tg = always_redraw(top_glider("none"))
        tv = note("seen from above, nose up the screen · schematic", 14).move_to(P(4.6, -2.55))
        nose_l = note("nose", 15, INK).move_to(P(0, 2.3))
        line("Seen from above, here is the 1901 glider.", FadeIn(tg), FadeIn(tv), FadeIn(nose_l), run_time=0.8)
        done()
        want = CurvedArrow(P(1.0, 2.2), P(3.6, 1.0), angle=-0.8, color=INK, stroke_width=3, tip_length=0.18)
        want_l = note("the turn he wanted", 17, INK).move_to(P(3.8, 2.3))
        lifted = note("left wing warped up: more lift", 16, RED_INK).move_to(P(-3.6, 1.35))
        line("To turn right, the pilot warped the wings to lift the left side and bank into the turn.",
             Create(want), FadeIn(want_l), FadeIn(lifted), gwarp.animate.set_value(1.0), run_time=1.2)
        done()
        dr = always_redraw(drags)
        self.add(dr)
        dl = VGroup(note("more drag", 15, RED_INK).move_to(P(-3.5, -0.6)),
                    note("less drag", 15, BLUE_INK).move_to(P(3.3, -0.45)))
        self.play(FadeIn(dl), run_time=0.4)
        wrong = CurvedArrow(P(-0.6, 2.2), P(-2.4, 1.6), angle=0.6, color=RED_INK, stroke_width=4, tip_length=0.2)
        line("Instead, the nose swung round the other way, toward the raised wing.",
             psi.animate.set_value(0.28), Create(wrong), FadeOut(nose_l), FadeOut(dl), run_time=rest(2.5))
        done()
        line("The turn went wrong, the glider slowed and slid, and sometimes it spun down into the sand.",
             psi.animate.set_value(0.5), run_time=rest(2.5))
        done()
        self.play(clear(), FadeOut(VGroup(want, want_l, lifted, wrong, tv, dl)), FadeOut(tg), FadeOut(dr),
                  run_time=0.7)
        self.remove(tg, dr)
        psi.set_value(0.0)
        gwarp.set_value(0.0)

        dn = dunes(-2.0)
        gl = glider_side(2.4).move_to(P(-2.6, 1.6))
        line("They had a name for it.", FadeIn(dn), FadeIn(gl), run_time=0.8)
        self.play(gl.animate.shift(RIGHT * 1.2 + DOWN * 0.2), run_time=rest(0.8), rate_func=linear)
        done()
        self.wait(0.3)
        word = serif("“well-digging”", 46, RED_INK).move_to(P(2.8, 2.3))
        line("Well-digging.", Write(word), gl.animate.rotate(-0.9).move_to(P(0.2, -1.55)),
             run_time=1.3, rate_func=rush_into)
        puff = VGroup(*[Dot(gl.get_bottom() + P(np.cos(a) * 0.5, 0.15 + abs(np.sin(a)) * 0.35), radius=0.05,
                            color=SEPIA) for a in np.linspace(0.3, PI - 0.3, 7)])
        self.play(FadeIn(puff, scale=1.6), run_time=0.4)
        done()
        well = note("as if hammering a pipe into the sand to sink a well", 17, INK).next_to(word, DOWN, buff=0.15)
        line("The glider hammered itself into the sand, the way they had hammered a pipe down to sink a well.",
             FadeIn(well), FadeOut(puff), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(dn, gl, word, well)), run_time=0.8)

        # ================= why: lift brings drag =================
        line("So what went wrong?", run_time=0.6)
        done()
        self.wait(0.7)
        ax2 = Axes(x_range=[-3, 10, 1], y_range=[0, 0.35, 0.1], x_length=5.0, y_length=2.8, tips=False,
                   axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": False}).move_to(P(-2.9, 0.5))
        x2 = note("angle of attack", 16, INK).next_to(ax2.x_axis, DOWN, buff=0.12)
        y2 = note("drag", 16, INK).next_to(ax2.y_axis, UP, buff=0.08)
        dcurve = ax2.plot(lambda a: drag_of(a), x_range=[-3, 10], color=SEPIA, stroke_width=3)
        dlab = note("drag rises with lift (schematic)", 14).next_to(ax2, DOWN, buff=0.5)
        line("A wing tilted up for more lift also gets more drag.", Create(ax2), FadeIn(x2), FadeIn(y2),
             Create(dcurve), FadeIn(dlab), run_time=1.4)
        done()
        drag_def = ink_card(VGroup(serif("drag", 28, INK), note("the air holding the wing back", 18, INK))
                            .arrange(DOWN, buff=0.06), pad=0.25).move_to(P(3.4, 2.0))
        line("Drag is the air holding the wing back.", FadeIn(drag_def, shift=UP * 0.1), run_time=0.8)
        done()
        GC = P(3.4, -0.6)
        gwarp.set_value(1.0)
        psi.set_value(0.0)
        tg = always_redraw(lambda: glider_top(span=3.6, chord=0.55).rotate(psi.get_value(), about_point=ORIGIN)
                           .shift(GC))

        def drags_small():
            w = gwarp.get_value()
            g = VGroup()
            r = psi.get_value()
            rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
            for s in (-1, 1):
                d = 8.0 * drag_of(4.0 - s * 3.0 * w)
                b = rot @ P(s * 1.6, -0.28) + GC
                g.add(Arrow(b, b + rot @ P(0, -d), buff=0, color=RED_INK if s == -1 else BLUE_INK,
                            stroke_width=5, tip_length=0.14))
            return g

        dr = always_redraw(drags_small)
        line("So the side warped up for more lift is held back harder than the other side.", FadeIn(tg), FadeIn(dr),
             run_time=1.0)
        done()
        line("It drags behind, and the nose swings round toward it, away from the turn.",
             psi.animate.set_value(0.35), run_time=rest(2.0))
        done()
        adv = serif("adverse yaw", 34, RED_INK).move_to(P(3.4, 2.0))
        line("Pilots today call this adverse yaw.", FadeOut(drag_def), Write(adv), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(ax2, x2, y2, dcurve, dlab, adv)), FadeOut(tg), FadeOut(dr), run_time=0.8)
        self.remove(tg, dr)

        # ================= 1902: a fixed tail =================
        GC = P(0, 0.35)
        psi.set_value(0.0)
        gwarp.set_value(0.0)
        tg = always_redraw(top_glider("fixed"))
        y02 = ink_card(VGroup(spaced("1902", 16, SEPIA), serif("a new glider, a fixed tail", 24, INK),
                              note("two upright panels of cloth", 16, INK)).arrange(DOWN, buff=0.06),
                       pad=0.22).move_to(P(-4.4, 2.5))
        tail_l = note("fixed vertical tail", 17, INK).move_to(P(1.9, -1.6))
        tail_a = Arrow(tail_l.get_left() + LEFT * 0.05, P(0.2, -1.1), buff=0.05, color=SEPIA, stroke_width=2,
                       tip_length=0.12)
        line("In 1902 they came back with a new glider, and a fixed vertical tail, two upright panels of cloth.",
             FadeIn(tg), FadeIn(y02, shift=DOWN * 0.1), FadeIn(tail_l), GrowArrow(tail_a), run_time=1.0)
        done()
        line("They hoped it would hold the nose straight, like the feathers on an arrow.",
             psi.animate.set_value(0.12), run_time=1.2, rate_func=there_and_back)
        done()
        line("It did not cure the trouble. Now and then, the glider still swung round and dug its well.",
             psi.animate.set_value(0.45), run_time=rest(2.5), rate_func=rush_into)
        done()
        self.play(clear(), FadeOut(VGroup(y02, tail_l, tail_a)), FadeOut(tg), run_time=0.8)
        self.remove(tg)
        psi.set_value(0.0)

        # ================= Orville's sleepless night =================
        night = ink_card(VGroup(spaced("3 October 1902", 16, SEPIA), serif("Orville cannot sleep", 26, INK))
                         .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(-3.4, 2.4))
        orv = person("orville", "Orville Wright", "1871 to 1948 · silhouette stylised").move_to(P(-3.4, -0.3))
        line("On the night of the third of October, 1902, Orville could not sleep.", FadeIn(night, shift=DOWN * 0.1),
             FadeIn(orv), run_time=1.0)
        done()
        line("Lying awake, he worked through the problem in his head.", run_time=0.8)
        done()
        rud = ValueTracker(0.0)
        GC = P(3.2, 0.3)
        tg = always_redraw(lambda: glider_top(span=3.6, chord=0.55, tail="rudder", rudder=rud.get_value())
                           .rotate(psi.get_value(), about_point=ORIGIN).shift(GC))
        mv = note("a movable rudder", 18, RED_INK).move_to(P(3.2, -2.2))
        line("His idea was to make the tail movable, so it could be swung to push the nose back where it belonged.",
             FadeIn(tg), FadeIn(mv), rud.animate.set_value(0.5), run_time=1.4)
        self.play(rud.animate.set_value(-0.5), run_time=1.0)
        self.play(rud.animate.set_value(0.0), run_time=rest(0.6))
        done()
        wil = person("wilbur", "Wilbur Wright", "silhouette stylised").move_to(P(-0.4, -0.3))
        line("Over breakfast, Wilbur agreed, and then went one better.", FadeIn(wil), run_time=0.9)
        done()
        line("The pilot already had enough to do. So why not link the rudder to the warping?",
             Indicate(wil[1], color=RED_INK), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(night, orv, wil, mv)), FadeOut(tg), run_time=0.8)
        self.remove(tg)

        # ================= the cradle linkage =================
        shift = ValueTracker(0.0)          # cradle offset, -1..1 (to the left = negative)
        CC = P(-3.2, -0.6)
        rail = Line(CC + P(-1.4, 0), CC + P(1.4, 0), color=INK, stroke_width=3)
        cradle = always_redraw(lambda: RoundedRectangle(corner_radius=0.08, width=0.8, height=0.46,
                                                        stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                                                        fill_opacity=1).move_to(CC + P(0.9 * shift.get_value(), 0)))
        cr_l = note("hip cradle", 17, INK).move_to(CC + P(0, -0.6))
        GC = P(2.6, 0.5)
        gwarp.set_value(0.0)
        rud.set_value(0.0)
        tg = always_redraw(lambda: glider_top(span=4.4, chord=0.62, tail="rudder", rudder=rud.get_value())
                           .rotate(psi.get_value(), about_point=ORIGIN).shift(GC))

        def wires():
            s = shift.get_value()
            c = CC + P(0.9 * s, 0)
            col = RED_INK if abs(s) > 0.05 else FADED
            return VGroup(
                DashedLine(c + P(-0.4, 0.15), GC + P(-2.1, 0.0), color=col, stroke_width=1.6, dash_length=0.1),
                DashedLine(c + P(0.4, 0.15), GC + P(2.1, 0.0), color=col, stroke_width=1.6, dash_length=0.1),
                DashedLine(c + P(0.0, -0.23), GC + P(0, -1.15), color=col, stroke_width=1.6, dash_length=0.1))

        wr = always_redraw(wires)
        sch2 = note("schematic: not the real rigging", 14).move_to(P(-3.2, -2.3))
        line("The pilot moved a cradle with his hips.", FadeIn(rail), FadeIn(cradle), FadeIn(cr_l), FadeIn(tg),
             FadeIn(wr), FadeIn(sch2), run_time=1.0)
        done()

        def tip_marks():
            w = gwarp.get_value()
            g = VGroup()
            for s in (-1, 1):
                v = -s * w
                if abs(v) < 0.05:
                    continue
                r = psi.get_value()
                rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
                g.add(note("tip up" if v > 0 else "tip down", 15, RED_INK if v > 0 else BLUE_INK)
                      .move_to(GC + rot @ P(s * 1.7, 0.62)))
                d = 8.0 * drag_of(4.0 + 3.0 * v)
                b = GC + rot @ P(s * 2.0, -0.31)
                g.add(Arrow(b, b + rot @ P(0, -d), buff=0, color=RED_INK if v > 0 else BLUE_INK, stroke_width=5,
                            tip_length=0.14))
            return g

        tm = always_redraw(tip_marks)
        self.add(tm)
        line("Shift the hips, and the same movement warps the wings and swings the rudder, together.",
             shift.animate.set_value(1.0), gwarp.animate.set_value(1.0), rud.animate.set_value(0.45),
             run_time=rest(2.5))
        done()

        def side_force():
            r = psi.get_value()
            rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
            b = rot @ P(0, -1.35) + GC
            return Arrow(b, b + rot @ P(-0.9 * min(1, rud.get_value() * 2.2), 0), buff=0, color=RED_INK,
                         stroke_width=5, tip_length=0.16)

        sf = always_redraw(side_force)
        sf_l = note("the rudder’s push swings the tail out, the nose into the turn", 16, RED_INK) \
            .move_to(P(2.6, 2.75))
        line("The extra drag on the rising wing is now met by a push from the rudder, and the nose follows the "
             "turn.", FadeIn(sf), FadeIn(sf_l), psi.animate.set_value(-0.35), run_time=rest(3.0))
        done()
        self.play(clear(), FadeOut(VGroup(rail, cr_l, sch2, sf_l)), FadeOut(cradle), FadeOut(tg), FadeOut(wr),
                  FadeOut(tm), FadeOut(sf), run_time=0.8)
        self.remove(cradle, tg, wr, tm, sf)
        psi.set_value(0.0)

        dn = dunes(-2.0)
        gl = glider_side(2.4).move_to(P(-4.6, 1.5))
        rec = ink_card(VGroup(spaced("autumn 1902", 15, SEPIA), serif("hundreds of glides", 26, INK),
                              note("the longest more than 600 feet", 17, INK)).arrange(DOWN, buff=0.06),
                       pad=0.22).move_to(P(3.8, 2.3))
        line("Within days they were flying with the movable rudder.", FadeIn(dn), FadeIn(gl), run_time=0.8)
        self.play(gl.animate.shift(RIGHT * 3.0 + DOWN * 0.35), run_time=rest(1.0), rate_func=linear)
        done()
        line("That autumn they made hundreds of glides, the longest more than six hundred feet.",
             FadeIn(rec, shift=DOWN * 0.1), gl.animate.shift(RIGHT * 3.6 + DOWN * 0.45), run_time=rest(3.0),
             rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(dn, gl, rec)), run_time=0.8)

        # ================= three axes =================
        gl3 = glider_side(4.4).move_to(P(0, 0.4))
        pitch = CurvedArrow(P(-3.1, 0.95), P(-3.1, -0.15), angle=1.4, color=INK, stroke_width=3, tip_length=0.16)
        pitch_l = VGroup(serif("pitch", 24, INK), note("the elevator at the front", 15, INK)) \
            .arrange(DOWN, buff=0.04).move_to(P(-3.6, 2.0))
        roll_a = CurvedArrow(P(-0.8, 2.0), P(0.8, 2.0), angle=-1.2, color=RED_INK, stroke_width=3, tip_length=0.16)
        roll_l = VGroup(serif("roll", 24, RED_INK), note("wing warping", 15, RED_INK)).arrange(DOWN, buff=0.04) \
            .move_to(P(0, 2.9))
        yaw_a = CurvedArrow(P(3.1, -0.9), P(4.2, 0.2), angle=1.2, color=BLUE_INK, stroke_width=3, tip_length=0.16)
        yaw_l = VGroup(serif("yaw", 24, BLUE_INK), note("the movable rudder", 15, BLUE_INK)) \
            .arrange(DOWN, buff=0.04).move_to(P(4.9, 1.3))
        rud_side = Line(P(2.55, 0.0), P(2.55, 0.9), color=BLUE_INK, stroke_width=6)
        boom = Line(P(1.2, 0.35), P(2.55, 0.4), color=INK, stroke_width=1.2)
        line("Now the glider could be controlled in three ways.", FadeIn(gl3), FadeIn(rud_side), FadeIn(boom),
             run_time=0.9)
        done()
        line("The elevator at the front tipped the nose up or down.", Create(pitch), FadeIn(pitch_l),
             Rotate(gl3[3], 0.25), run_time=1.0)
        self.play(Rotate(gl3[3], -0.25), run_time=rest(0.5))
        done()
        line("Warping rolled it from side to side.", Create(roll_a), FadeIn(roll_l), run_time=1.0)
        done()
        line("And the rudder swung the nose left or right.", Create(yaw_a), FadeIn(yaw_l), run_time=1.0)
        done()
        sideways = note("side view, schematic", 14).move_to(P(0, -1.6))
        line("Pitch, roll and yaw. Control around all three.", FadeIn(sideways), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(gl3, pitch, pitch_l, roll_a, roll_l, yaw_a, yaw_l, rud_side, boom,
                                          sideways)), run_time=0.8)

        pat = ink_card(VGroup(spaced("U.S. patent 821,393", 16, SEPIA), serif("Flying-Machine", 34, INK),
                              note("Orville Wright and Wilbur Wright, of Dayton, Ohio", 17, INK),
                              note("applied for 23 March 1903 · granted 22 May 1906", 17, INK))
                       .arrange(DOWN, buff=0.1), pad=0.35).move_to(P(-2.6, 0.7))
        line("In March 1903 they applied for a patent on this system of control. It was granted in May 1906.",
             FadeIn(pat, shift=UP * 0.1), run_time=1.0)
        done()
        dec = ink_card(VGroup(spaced("17 December 1903", 16, SEPIA), serif("flight under power", 26, INK))
                       .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(3.6, -0.6))
        line("And on the seventeenth of December, 1903, they flew under power.", FadeIn(dec, shift=UP * 0.1),
             run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(pat, dec)), run_time=0.8)

        # ================= today =================
        mp = modern_plane_top().move_to(P(-3.4, 0.4))
        mp_l = note("a light aircraft from above, schematic", 14).move_to(P(-3.4, -1.6))
        ail_note = VGroup(note("down: more lift", 15, BLUE_INK).move_to(P(-5.0, -0.45)),
                          note("up: less lift", 15, RED_INK).move_to(P(-1.6, -0.45)))
        line("Warping gave way to ailerons, hinged flaps near the wing tips.", FadeIn(mp), FadeIn(mp_l),
             run_time=0.9)
        done()
        line("One goes up, the other goes down, and the plane rolls, just like the twisted box.",
             FadeIn(ail_note), Indicate(mp[3], color=BLUE_INK), Indicate(mp[4], color=RED_INK), run_time=1.4)
        done()
        line("And ailerons bring the same trouble. The wing with more lift has more drag.",
             Wiggle(mp, rotation_angle=0.06), run_time=1.4)
        done()
        faa = ink_card(VGroup(serif("“All turns are coordinated by use of", 22, INK),
                              serif("ailerons, rudder, and elevator.”", 22, INK),
                              note("FAA, Pilot’s Handbook of Aeronautical Knowledge, chapter 6", 14))
                       .arrange(DOWN, buff=0.06), pad=0.25).move_to(P(3.0, 1.9))
        line("So pilots are taught to turn with the ailerons and the rudder together.",
             FadeIn(faa, shift=UP * 0.1), run_time=1.0)
        done()
        spring = VGroup(*[Line(P(1.4 + 0.18 * i, -0.6 + (0.12 if i % 2 else -0.12)),
                               P(1.4 + 0.18 * (i + 1), -0.6 + (-0.12 if i % 2 else 0.12)), color=RED_INK,
                               stroke_width=2.5) for i in range(10)])
        sp_l = VGroup(note("aileron", 16, INK).next_to(spring, LEFT, buff=0.3),
                      note("rudder", 16, INK).next_to(spring, RIGHT, buff=0.3))
        sp_n = note("some light aircraft: rudder-aileron interconnect springs (FAA)", 15).move_to(P(3.0, -1.2))
        line("Some light aircraft even have springs that move the rudder whenever the ailerons move.",
             Create(spring), FadeIn(sp_l), FadeIn(sp_n), run_time=1.2)
        done()
        line("It is the same idea as Wilbur's link between the warping and the rudder.",
             Indicate(spring, color=RED_INK), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(mp, mp_l, ail_note, faa, spring, sp_l, sp_n)), run_time=0.8)

        bend = ValueTracker(0.0)
        hinged = VGroup(airfoil(2.4, 0.04, 0.06).move_to(P(-3.4, 0.6)))
        flap_h = always_redraw(lambda: Line(P(-2.15, 0.6), P(-2.15, 0.6) + 0.8 * np.array(
            [np.cos(-bend.get_value() * 0.5), np.sin(-bend.get_value() * 0.5), 0]), color=INK, stroke_width=6))
        gap = note("hinge and gap", 15, INK).move_to(P(-3.4, -0.4))

        def flex():
            b = bend.get_value()
            xs = np.linspace(0, 1, 30)
            pts = [P(1.4 + 2.8 * x, 0.6 - b * 0.5 * max(0, (x - 0.55) / 0.45) ** 2) for x in xs]
            return VMobject(stroke_color=INK, stroke_width=6).set_points_smoothly(pts)

        flx = always_redraw(flex)
        flx_l = note("one smooth, bending surface", 15, INK).move_to(P(2.8, -0.4))
        acte = ink_card(VGroup(spaced("NASA and the U.S. Air Force · ACTE", 14, SEPIA),
                               serif("flexible flaps on a Gulfstream III business jet", 22, INK),
                               note("shape-changing flaps with no gaps, made of composite materials", 15, INK))
                        .arrange(DOWN, buff=0.07), pad=0.25).move_to(P(0, 2.4))
        line("And engineers have tested wings that bend instead of hinge.", FadeIn(hinged), FadeIn(flap_h),
             FadeIn(gap), FadeIn(flx), FadeIn(flx_l), run_time=1.0)
        self.play(bend.animate.set_value(1.0), run_time=rest(1.0))
        done()
        line("NASA and the U.S. Air Force flew a Gulfstream business jet with flexible flaps that change shape in one "
             "smooth piece, with no gaps.", FadeIn(acte, shift=DOWN * 0.1), bend.animate.set_value(0.2),
             run_time=1.6)
        self.play(bend.animate.set_value(1.0), run_time=rest(1.0))
        done()
        self.play(clear(), FadeOut(VGroup(hinged, gap, flx_l, acte)), FadeOut(flap_h), FadeOut(flx), run_time=0.8)
        self.remove(flap_h, flx)

        lift_w = serif("Lift gets a machine into the air.", 36, INK).move_to(P(0, 0.8))
        ctrl_w = serif("Control is what lets it stay there.", 36, RED_INK).move_to(P(0, -0.2))
        line("Lift gets a machine into the air.", FadeIn(lift_w, shift=UP * 0.1), run_time=0.9)
        done()
        line("Control is what lets it stay there.", FadeIn(ctrl_w, shift=UP * 0.1), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(lift_w, ctrl_w)), run_time=0.8)

        # ================= try it yourself =================
        ty = VGroup(spaced("Try it yourself", 20, RED_INK), ornament(2.4, RED_INK)).arrange(DOWN, buff=0.12) \
            .move_to(P(0, 3.0))
        pp = paper_plane().move_to(P(-3.4, 0.4))
        line("Try it yourself.", FadeIn(ty), run_time=0.8)
        done()
        step1 = note("1  fold a paper dart; cut two small flaps in the back edge, near the tips", 17, INK) \
            .move_to(P(2.6, 1.8))
        line("Fold a paper glider, and cut two small flaps in the back edge of the wings, near the tips.",
             FadeIn(pp), FadeIn(step1), run_time=1.0)
        done()
        pp2 = paper_plane(flap_l=-1, flap_r=1).move_to(P(-3.4, 0.4))
        step2 = note("2  bend one flap up and the other down; throw it gently", 17, INK).next_to(step1, DOWN, buff=0.3, aligned_edge=LEFT)
        key = note("red: bent up · blue: bent down", 14).move_to(P(-3.4, -2.0))
        line("Bend one flap up and the other down, and throw it gently.", Transform(pp, pp2), FadeIn(step2),
             FadeIn(key), run_time=1.0)
        done()
        step3 = note("3  watch which way it rolls; swap the bends and it rolls the other way", 17, INK) \
            .next_to(step2, DOWN, buff=0.3, aligned_edge=LEFT)
        line("Watch which way it rolls. Swap the bends, and it rolls the other way.", FadeIn(step3),
             Rotate(pp, 0.4), run_time=1.0)
        self.play(Rotate(pp, -0.8), run_time=rest(1.0))
        done()
        pp3 = paper_plane(flap_l=-1, flap_r=1, fin=True).move_to(P(-3.4, 0.4))
        step4 = note("4  add a small fin at the tail; bend it a little; find the smoothest turn", 17, INK) \
            .next_to(step3, DOWN, buff=0.3, aligned_edge=LEFT)
        line("Then fold up a small fin at the tail, bend it a little, and look for the mix that gives the smoothest "
             "turn.", FadeIn(step4), Transform(pp, pp3.rotate(-0.4)), run_time=1.2)
        done()
        line("That is the Wrights' problem, on your desk.", Indicate(step4, color=RED_INK, scale_factor=1.03),
             run_time=1.0)
        done()
        for st in (step1, step2, step3, step4):
            if st.width > 6.6:
                st.scale_to_fit_width(6.6)
        self.play(clear(), FadeOut(VGroup(ty, pp, step1, step2, step3, step4, key)), run_time=0.8)

        # ================= close =================
        bank = ValueTracker(0.0)
        PLC = P(0, 0.3)

        def airliner():
            b = bank.get_value()
            body = Circle(radius=0.42, fill_color="#e8dcc0", fill_opacity=1, stroke_color=INK, stroke_width=2.5)
            wing = VMobject(stroke_color=INK, stroke_width=6).set_points_as_corners(
                [P(-4.2, 0.25), P(-0.4, -0.2), P(0.4, -0.2), P(4.2, 0.25)])
            fin = Polygon(P(-0.06, 0.38), P(0.06, 0.38), P(0.1, 1.45), P(-0.02, 1.45), stroke_color=INK,
                          stroke_width=2, fill_color="#e8dcc0", fill_opacity=1)
            eng = VGroup(*[Ellipse(width=0.42, height=0.34, fill_color="#d8cbaa", fill_opacity=1, stroke_color=INK,
                                   stroke_width=1.6).move_to(P(s_ * 1.5, -0.32)) for s_ in (-1, 1)])
            g = VGroup(wing, eng, body, fin)
            # ailerons, seen from the front: a short hinged strip on the wing just inboard of each tip, hanging below
            # the rising wing (aileron down) and standing above the dropping wing (aileron up). Always drawn (faded
            # in with the bank) so the drawing keeps the same parts while it animates.
            up_side = -1 if b <= 0 else 1             # b < 0: clockwise roll, the left wing rises
            k = min(1.0, abs(b) * 8)
            for s_ in (-1, 1):
                rising = (s_ == up_side)
                x0, x1 = s_ * 2.9, s_ * 3.9
                y0, y1 = 0.45 * (abs(x0) - 0.4) / 3.8 - 0.2, 0.45 * (abs(x1) - 0.4) / 3.8 - 0.2
                off = (-0.16 if rising else 0.16) * k
                col = BLUE_INK if rising else RED_INK
                g.add(VGroup(Line(P(x0, y0 + off), P(x1, y1 + off), color=col, stroke_width=7),
                             Line(P(x0, y0), P(x0, y0 + off), color=col, stroke_width=2),
                             Line(P(x1, y1), P(x1, y1 + off), color=col, stroke_width=2)).set_stroke(opacity=k))
            return g.rotate(b, about_point=ORIGIN).shift(PLC)

        plane = always_redraw(airliner)
        sky = note("an airliner from the front, schematic", 14).move_to(P(0, -1.9))
        line("Next time you watch a plane bank into a turn, look at its wing tips.", FadeIn(plane), FadeIn(sky),
             bank.animate.set_value(-0.18), run_time=rest(2.5), rate_func=smooth)
        done()
        def ail_lab(side, text, col):
            r = -0.3
            rot = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
            y = 0.45 * (3.4 - 0.4) / 3.8 - 0.2
            return note(text, 16, col).move_to(PLC + rot @ P(side * 3.3, y + (-0.85 if side < 0 else 0.75)))

        al = VGroup(ail_lab(-1, "aileron down: more lift", BLUE_INK), ail_lab(1, "aileron up: less lift", RED_INK))
        line("At one tip a hinged edge tilts down, at the other it tilts up, and the rudder works with them.",
             bank.animate.set_value(-0.3), FadeIn(al, run_time=1.2), run_time=rest(3.0), rate_func=linear)
        done()
        theta.set_value(0.0)
        BOXC = P(0.6, 0.6)
        box = always_redraw(lambda: twisted_box(theta.get_value(), center=BOXC))
        wheel = VGroup(Circle(radius=0.6, stroke_color=SEPIA, stroke_width=3),
                       *[Line(ORIGIN, 0.6 * np.array([np.cos(a), np.sin(a), 0]), color=SEPIA, stroke_width=0.8)
                         for a in np.linspace(0, TAU, 16, endpoint=False)]).move_to(P(-4.9, 2.2))
        dayton = note("Dayton, Ohio · summer 1899", 16, SEPIA).next_to(wheel, DOWN, buff=0.12)
        line("It is the same twist that Wilbur Wright saw in his hands, one summer day, in a bicycle shop in Dayton.",
             FadeOut(plane), FadeOut(sky), FadeOut(al), FadeIn(box), FadeIn(wheel), FadeIn(dayton), run_time=1.2)
        self.remove(plane)
        self.play(theta.animate.set_value(0.55), Rotate(wheel, -PI), run_time=rest(2.0), rate_func=smooth)
        done()
        self.play(clear(), theta.animate.set_value(0.3), Rotate(wheel, -PI / 2), run_time=0.9)
        self.wait(0.6)
        empty = serif("The box was empty.", 38, INK).move_to(P(0, -1.3))
        line("The box was empty.", FadeIn(empty, shift=UP * 0.1), theta.animate.set_value(0.0), run_time=1.2)
        done()
        self.wait(0.6)
        flying = serif("But the idea inside it is still flying.", 38, RED_INK).next_to(empty, DOWN, buff=0.3)
        line("But the idea inside it is still flying.", FadeIn(flying, shift=UP * 0.1),
             theta.animate.set_value(0.55), run_time=rest(2.0))
        done()
        self.wait(1.4)
        self.play(clear(), FadeOut(VGroup(empty, flying, wheel, dayton)), FadeOut(box), run_time=1.0)
        self.remove(box)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after David McCullough, The Wright Brothers (2015) · sources in the episode notes", 17),
                     note("facts checked against wright-brothers.org; National Park Service; Smithsonian; NASA; "
                          "FAA Pilot’s Handbook; US patent 821,393", 16),
                     note("people, gliders, kite and box stylised · lift and drag arrows schematic, from the thin-wing "
                          "rule · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class WingWarpingThumb(Scene):
    """Still: manim -qh -s episodes/I009_wing_warping.py WingWarpingThumb
    Channel style: left, one engraved picture (the twisted box with its up and down arrows) and one short line
    beneath; right, a short bold title, a red hook and short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        C = P(-3.25, 0.5)
        th = 0.4
        self.add(twisted_box(th, L=4.5, W=1.1, H=0.6, center=C))
        a = box_tip_point(th, 1, L=4.5, W=1.1, H=0.6, center=C)
        b = box_tip_point(th, -1, L=4.5, W=1.1, H=0.6, center=C)
        self.add(Arrow(a + P(0.3, -0.9), a + P(0.3, 0.1), buff=0, color=RED_INK, stroke_width=8, tip_length=0.25))
        self.add(Arrow(b + P(-0.3, 0.9), b + P(-0.3, -0.1), buff=0, color=BLUE_INK, stroke_width=8,
                       tip_length=0.25))
        self.add(serif("one tip up, one tip down", 34, RED_INK, italic=True).move_to(P(-3.5, -2.3)))
        title = VGroup(serif("Wilbur’s", 92, INK, bold=True), serif("Twisted Box", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        hook = serif("how planes learned to turn", 40, RED_INK, italic=True)
        s1 = serif("an empty inner-tube box", 26, INK, italic=True)
        s2 = serif("the Wright brothers’ steering puzzle", 26, INK, italic=True)
        s3 = serif("Dayton, Ohio, 1899", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.9)).move_to([3.4, 0.1, 0]).align_to(P(0.7, 0), LEFT)
        self.add(blk)


class WingWarpingThumbV2(Scene):
    """Still: manim -qh -s episodes/I009_wing_warping.py WingWarpingThumbV2
    Channel style, after the owner's request for something more artsy and curved: a ribbon of fine engraved strands
    rises from the twisted box, twists once on the way (the warp) and opens out into a banking biplane, its two edges
    in red and blue for the tip that lifts and the tip that drops. Right: short bold title, red hook, italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)

        P0, P1, P2, P3 = P(-4.55, -1.75), P(-0.9, -2.05), P(-3.3, 0.45), P(-2.45, 2.2)

        def c(t):
            return (1 - t) ** 3 * P0 + 3 * (1 - t) ** 2 * t * P1 + 3 * (1 - t) * t ** 2 * P2 + t ** 3 * P3

        def dc(t):
            return 3 * (1 - t) ** 2 * (P1 - P0) + 6 * (1 - t) * t * (P2 - P1) + 3 * t ** 2 * (P3 - P2)

        def nrm(t):
            d = dc(t)
            d = d / np.linalg.norm(d)
            return np.array([-d[1], d[0], 0])

        def w(t):
            return 0.32 + (1.6 - 0.32) * t ** 1.6

        def phi(t):
            return PI * 0.95 * (1 - t) ** 1.2

        ts = np.linspace(0.0, 1.0, 140)
        K = 34
        strands = VGroup()
        for k in range(K):
            sk = -1 + 2 * k / (K - 1)
            pts = [c(t) + nrm(t) * w(t) * sk * np.cos(phi(t)) for t in ts]
            edge = k in (0, K - 1)
            col = (BLUE_INK if k == 0 else RED_INK) if edge else SEPIA
            op = 0.95 if edge else 0.25 + 0.4 * (1 - abs(sk))
            strands.add(VMobject(stroke_color=col, stroke_width=4 if edge else 1.3, stroke_opacity=op)
                        .set_points_smoothly(pts))
        self.add(strands)

        # the banking biplane at the top end of the ribbon: its span is the ribbon's width there
        n1 = nrm(1.0)
        ang = np.arctan2(n1[1], n1[0])
        span = 2 * w(1.0)
        gap = 0.42
        top = ArcBetweenPoints(P(-span / 2, gap / 2), P(span / 2, gap / 2), angle=-0.12, color=INK, stroke_width=6)
        bot = ArcBetweenPoints(P(-span / 2, -gap / 2), P(span / 2, -gap / 2), angle=-0.12, color=INK,
                               stroke_width=6)
        struts = VGroup(*[Line(top.point_from_proportion(f), bot.point_from_proportion(f), color=INK,
                               stroke_width=1.6) for f in np.linspace(0.03, 0.97, 9)])
        pilot = Circle(radius=0.09, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0, -gap / 2 + 0.11))
        plane = VGroup(top, bot, struts, pilot).rotate(ang).move_to(c(1.0))
        self.add(plane)

        # the twisted box at the foot of the ribbon
        box = twisted_box(0.45, L=2.4, W=0.7, H=0.38, center=P(-4.95, -2.35))
        self.add(box)
        self.add(note("an empty box", 20, SEPIA).move_to(P(-4.9, -3.15)))
        self.add(note("a banked turn", 20, RED_INK).move_to(P(-5.0, 2.9)))
        self.add(note("the twist", 20, INK).move_to(P(-1.2, -0.2)))

        title = VGroup(serif("Wilbur’s", 92, INK, bold=True), serif("Twisted Box", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        hook = serif("a twist → a turn", 46, RED_INK, bold=True)
        s1 = serif("an empty inner-tube box", 26, INK, italic=True)
        s2 = serif("taught the Wrights to steer", 26, INK, italic=True)
        s3 = serif("Dayton, Ohio, 1899", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.6)).move_to([3.6, 0.0, 0]).align_to(P(0.85, 0), LEFT)
        self.add(blk)


class WingWarpingShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I009_wing_warping.py WingWarpingShort"""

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

        def rest(minimum=0.3):
            return max(minimum, self._vo_end - self.renderer.time - 0.05)

        done = self.vo_wait
        top = VGroup(serif("Wilbur Wright", 24, RED_INK, bold=True), note("Dayton, Ohio · 1899", 14, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        th = ValueTracker(0.0)
        C = P(-0.2, 0.95)
        sroll = ValueTracker(0.0)
        box = always_redraw(lambda: twisted_box(th.get_value(), L=2.5, W=0.6, H=0.34, center=C)
                            .rotate(sroll.get_value(), about_point=C))
        bl = note("an empty inner-tube box (drawing)", 12).move_to(P(0, 0.0))
        line("In 1899, a bicycle maker named Wilbur Wright twisted an empty cardboard box, and saw how to steer a "
             "flying machine.", FadeIn(top), FadeIn(box), FadeIn(bl), run_time=0.9)
        self.play(th.animate.set_value(0.38), run_time=rest(1.0), rate_func=there_and_back_with_pause)
        done()
        lab = VGroup(note("top: upper wing", 13, INK), note("bottom: lower wing", 13, INK)).arrange(DOWN, buff=0.03) \
            .move_to(P(0, 2.2))
        line("Think of the box's top and bottom as the two wings of a biplane.", FadeIn(lab), run_time=0.8)
        done()
        upa = always_redraw(lambda: Arrow(box_tip_point(th.get_value(), 1, L=2.5, W=0.6, H=0.34, center=C)
                                          + P(0.08, -0.5),
                                          box_tip_point(th.get_value(), 1, L=2.5, W=0.6, H=0.34, center=C)
                                          + P(0.08, 0.05), buff=0, color=RED_INK, stroke_width=4, tip_length=0.12)
                            .set_opacity(min(1, th.get_value() * 4)))
        dna = always_redraw(lambda: Arrow(box_tip_point(th.get_value(), -1, L=2.5, W=0.6, H=0.34, center=C)
                                          + P(-0.08, 0.5),
                                          box_tip_point(th.get_value(), -1, L=2.5, W=0.6, H=0.34, center=C)
                                          + P(-0.08, -0.05), buff=0, color=BLUE_INK, stroke_width=4, tip_length=0.12)
                            .set_opacity(min(1, th.get_value() * 4)))
        self.add(upa, dna)
        line("Twist it, and one wing tip tilts up, while the other tilts down.", FadeOut(lab),
             th.animate.set_value(0.38), run_time=rest(2.0))
        done()
        line("The tip that tilts up gets more lift, and the machine rolls.", FadeOut(upa), FadeOut(dna),
             run_time=0.6)
        self.remove(upa, dna)
        self.play(sroll.animate.set_value(0.3), run_time=rest(1.0))
        done()
        line("But on a real glider, it sometimes swung the wrong way, and spun into the sand.",
             th.animate.set_value(-0.2), sroll.animate.set_value(-0.15), run_time=rest(2.0))
        done()
        line("Why would more lift turn a plane the wrong way?", th.animate.set_value(0.0),
             sroll.animate.set_value(0.0), run_time=1.0)
        done()
        self.wait(0.4)
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Wilbur Wright’s Twisted Box", 15, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 1.0)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1), FadeOut(box), FadeOut(bl),
             run_time=0.7)
        self.remove(box)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)
