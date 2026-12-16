"""I010 The Wrights' Spinning Wing (A Propeller Is a Spinning Wing), a Science Stories episode.

Story after David McCullough, The Wright Brothers (Simon & Schuster, 2015), told in our own words.
Facts checked against the Wrights' own article "The Wright Brothers' Aeroplane" (The Century Magazine, September 1908),
the Wright Brothers Aeroplane Company's pages ("Propellers R Us"; "1903 Wright Propellers"), the U.S. Centennial of
Flight Commission essay on 1903, the National Park Service's "The Wright Flyer", Old Dominion University's 2003 news
release on the replica propeller tests, NASA Glenn's propeller page, the FAA Aviation Maintenance Technician Handbook
(Powerplant, chapter 7), the FAA Helicopter Flying Handbook glossary and the U.S. Department of Energy's wind article.
Script and sources: episodes/I010_script.md

The angles at which the air meets each slice of the blade are computed below from the forward speed (about 30 mph)
and the turning rate (about 340 turns a minute; sources give 330 to 350) and asserted at render time; the arrow sizes
for thrust are schematic (thin-wing rule, force growing with the speed squared). People, machines and the engine are
stylised drawings (labelled).

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I010_spinning_wing.py SpinningWing
Then:    scripts/finish_video.sh media/videos/I010_spinning_wing/1080p30/SpinningWing.mp4 out/I010_spinning_wing.mp4
Thumb:   manim -qh -s episodes/I010_spinning_wing.py SpinningWingThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I010_spinning_wing.py SpinningWingShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Wrights'": "ɹˈaɪts",
    "Orville's": "ˈɔːɹvɪlz",
    "Kill Devil Hills": "kˈɪl dˈɛvəl hˈɪlz",
    "a hatchet and a drawknife": "ɐ hˈætʃɪt ænd ɐ dɹˈɔːnaɪf",
    "drawknife": "dɹˈɔːnaɪf",
    "replica": "ɹˈɛplɪkə",
    "Hiram Maxim": "hˈaɪɹəm mˈæksɪm",
    "its own wind": "ɪts ˈoʊn wˈɪnd",
    "wind tunnel": "wˈɪnd tˈʌnəl",
    "read the scale": "ɹˈiːd ðə skˈeɪl",
})

# ---------------- the numbers behind the pictures ----------------
MPH = 0.44704
V_FWD = 30 * MPH                    # forward speed, about 30 mph (NPS: airspeed 31 mph)
RPM = 340                           # turns a minute (wright-brothers.org: 330; NASA Glenn: about 350)
OMEGA = 2 * PI * RPM / 60
R_TIP = 102 / 2 * 0.0254            # 102 inches tip to tip (wright-brothers.org); 8 ft 6 in (NPS)
STATIONS = [0.25, 0.55, 0.90, R_TIP]
ALPHA = 4.0                         # a small working angle of attack, degrees (FAA: about 2 to 4 degrees)
FLAT_BLADE = 24.0                   # a flat blade set right for the tip


def phi_deg(r, rpm=RPM, v=V_FWD):
    """The slant (from the plane of turning) at which the air meets a slice at radius r."""
    return np.degrees(np.arctan2(v, 2 * PI * rpm / 60 * r))


def advance_per_turn(rpm=RPM, v=V_FWD):
    return v / (rpm / 60)


for _rpm in (330, 350):              # 'around a hundred miles an hour' at the tip, 'five or six turns a second'
    assert 95 < 2 * PI * _rpm / 60 * R_TIP / MPH < 110
    assert 5 < _rpm / 60 < 6
assert 55.5 < phi_deg(STATIONS[0]) < 56.5      # 'about fifty-six degrees near the hub'
assert 15 < phi_deg(R_TIP) < 17.5              # 'about sixteen degrees at the tip'
assert FLAT_BLADE - phi_deg(STATIONS[0]) < 0    # a flat blade set for the tip: the air strikes the back near the hub
assert 2 < FLAT_BLADE - phi_deg(R_TIP) < 10
assert FLAT_BLADE - phi_deg(0.90) > 0          # the outer half still pushes the right way
assert abs(np.degrees(np.arctan2(advance_per_turn(), 2 * PI * R_TIP)) - phi_deg(R_TIP)) < 1e-9   # helix = triangle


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


def airfoil(chord=1.0, camber=0.06, thick=0.06, color=INK, fill=PAPER_DARK, width=1.8):
    xs = np.linspace(0, 1, 40)
    yc = 4 * camber * xs * (1 - xs)
    yt = thick * 2.4 * np.sqrt(np.clip(xs, 0, 1)) * (1 - xs)
    upper = [np.array([chord * (x - 0.5), chord * (c + t), 0]) for x, c, t in zip(xs, yc, yt)]
    lower = [np.array([chord * (x - 0.5), chord * (c - t * 0.3), 0]) for x, c, t in zip(xs[::-1], yc[::-1], yt[::-1])]
    m = VMobject(stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1)
    m.set_points_as_corners(upper + lower + [upper[0]])
    return m


def card(*rows, pad=0.24, rot=0.0):
    return ink_card(VGroup(*rows).arrange(DOWN, buff=0.08), pad=pad, rot=rot)


# ---------------- drawings ----------------
def blade_front(R=1.6, w=0.26):
    """One propeller blade seen from the front: narrow at the hub, widest past the middle (schematic)."""
    ts = np.linspace(0, 1, 30)
    width = w * (0.35 + 1.1 * np.sin(np.pi * np.clip(ts * 0.85 + 0.1, 0, 1)) ** 0.8)
    up = [P(0.12 + t * (R - 0.12), wi / 2) for t, wi in zip(ts, width)]
    dn = [P(0.12 + t * (R - 0.12), -wi / 2) for t, wi in zip(ts[::-1], width[::-1])]
    return VMobject(stroke_color=INK, stroke_width=2, fill_color="#c9ad7c", fill_opacity=1) \
        .set_points_smoothly(up + dn + [up[0]])


def propeller_front(R=1.6, center=ORIGIN, angle=0.0, w=0.26):
    b1 = blade_front(R, w)
    b2 = blade_front(R, w).rotate(PI, about_point=ORIGIN)
    hub = Circle(radius=0.16, fill_color=INK, fill_opacity=1, stroke_width=0)
    grain = VGroup(*[Line(P(0.2, 0), P(R - 0.1, 0), stroke_color=SEPIA, stroke_width=0.8, stroke_opacity=0.6)
                     .rotate(a, about_point=ORIGIN) for a in (0, PI)])
    return VGroup(b1, b2, grain, hub).rotate(angle, about_point=ORIGIN).shift(center)


def engine_drawing():
    """A four-cylinder engine, schematic: block, cylinders, flywheel and an output shaft."""
    block = Rectangle(width=2.2, height=0.9, fill_color="#bfa979", fill_opacity=1, stroke_color=INK, stroke_width=2)
    cyls = VGroup(*[Rectangle(width=0.36, height=0.6, fill_color="#cdb98f", fill_opacity=1, stroke_color=INK,
                              stroke_width=1.6).move_to(P(-0.75 + 0.5 * i, 0.75)) for i in range(4)])
    fins = VGroup(*[Line(P(-0.93 + 0.5 * i, 0.6 + 0.1 * k), P(-0.57 + 0.5 * i, 0.6 + 0.1 * k), color=INK,
                         stroke_width=0.8) for i in range(4) for k in range(1, 5)])
    shaft = Line(P(1.1, 0), P(2.3, 0), color=INK, stroke_width=5)
    return VGroup(block, cyls, fins, shaft)


def ship():
    hull = Polygon(P(-2.2, 0.3), P(1.9, 0.3), P(1.6, -0.45), P(-1.4, -0.55), P(-2.0, -0.2),
                   fill_color="#bfa979", fill_opacity=1, stroke_color=INK, stroke_width=2)
    house = Rectangle(width=0.9, height=0.45, fill_color="#cdb98f", fill_opacity=1, stroke_color=INK,
                      stroke_width=1.6).move_to(P(0.3, 0.55))
    funnel = Rectangle(width=0.22, height=0.55, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0.3, 1.05))
    water = VGroup(*[ArcBetweenPoints(P(x, -0.25), P(x + 0.5, -0.25), angle=-0.8, color=BLUE_INK, stroke_width=1.4)
                     for x in np.arange(-3.0, 3.0, 0.5)])
    screw = VGroup(Ellipse(width=0.14, height=0.5, fill_color=INK, fill_opacity=1, stroke_width=0),
                   Line(P(0, 0), P(0.35, 0), color=INK, stroke_width=3)).move_to(P(-1.7, -0.45))
    return VGroup(water, hull, house, funnel, screw)


def wood_screw(turns, x0=-3.2, y=0.0, L=3.0, rad=0.28, pitch=0.42, advance=None):
    """Side view of a screw turned `turns` times; it has moved forward `advance` pitches (= turns in wood)."""
    adv = (turns if advance is None else advance) * pitch
    tip_x = x0 + L + adv
    g = VGroup()
    shaft = Polygon(P(tip_x - L, y + rad), P(tip_x - 0.35, y + rad), P(tip_x, y), P(tip_x - 0.35, y - rad),
                    P(tip_x - L, y - rad), fill_color="#bdbdb5", fill_opacity=1, stroke_color=INK, stroke_width=1.8)
    head = Rectangle(width=0.22, height=0.9, fill_color="#a7a79f", fill_opacity=1, stroke_color=INK,
                     stroke_width=1.8).move_to(P(tip_x - L - 0.11, y))
    g.add(shaft, head)
    ph = (turns % 1.0) * pitch
    xs = np.arange(tip_x - L + 0.1 + ph, tip_x - 0.35, pitch)
    for x in xs:
        g.add(Line(P(x, y - rad), P(x + pitch * 0.5, y + rad), color=INK, stroke_width=1.4))
    return g


def helix_pts(r, x0, x1, adv, phase=0.0, n=260, k=0.42, squash=0.35, y0=0.0):
    """Points of a helix about a horizontal axis (forward = +x on screen), drawn in an oblique view.
    radius r, advance adv per turn (all in screen units)."""
    xs = np.linspace(x0, x1, n)
    th = phase + 2 * PI * (xs - x0) / adv
    Y = r * np.cos(th)
    Z = r * np.sin(th)
    return [P(x - k * Z, y0 + Y + squash * Z * 0) for x, Y, Z in zip(xs, Y, Z)]


def disc_ellipse(r, x, y0=0.0, k=0.42, color=SEPIA, width=1.0, opacity=0.5):
    """The circle of radius r around the axis at x, drawn in the same oblique view (a thin ellipse)."""
    th = np.linspace(0, TAU, 80)
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_smoothly(
        [P(x - k * r * np.sin(t), y0 + r * np.cos(t)) for t in th])


def flyer_side(scale=1.0):
    """The 1903 machine from the side, schematic: two wings, the elevator in front, the rudder behind,
    a propeller behind the wings, the pilot lying on the lower wing."""
    w_top = Line(P(-0.9, 0.42), P(0.9, 0.42), color=INK, stroke_width=4)
    w_bot = Line(P(-0.9, -0.12), P(0.9, -0.12), color=INK, stroke_width=4)
    struts = VGroup(*[Line(P(x, -0.12), P(x, 0.42), color=INK, stroke_width=1.3) for x in (-0.6, 0.0, 0.6)])
    booms = VGroup(Line(P(-0.9, 0.0), P(-2.1, 0.1), color=INK, stroke_width=1.3),
                   Line(P(0.9, 0.0), P(1.9, 0.1), color=INK, stroke_width=1.3))
    elev = VGroup(Line(P(-2.35, 0.25), P(-1.85, 0.25), color=INK, stroke_width=3),
                  Line(P(-2.35, 0.0), P(-1.85, 0.0), color=INK, stroke_width=3))
    rud = VGroup(Line(P(1.85, -0.15), P(1.85, 0.45), color=INK, stroke_width=3),
                 Line(P(2.05, -0.15), P(2.05, 0.45), color=INK, stroke_width=3))
    prop = Ellipse(width=0.12, height=0.9, stroke_color=SEPIA, stroke_width=2, fill_color="#c9ad7c",
                   fill_opacity=0.6).move_to(P(1.05, 0.15))
    pilot = Ellipse(width=0.5, height=0.14, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(-0.1, -0.02))
    skid = Line(P(-1.2, -0.3), P(0.8, -0.3), color=INK, stroke_width=2)
    return VGroup(w_top, w_bot, struts, booms, elev, rud, prop, pilot, skid).scale(scale)


def scale_drawing(reading_text="0 g"):
    base = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.5, fill_color="#d4c7a8", fill_opacity=1,
                            stroke_color=INK, stroke_width=2).move_to(P(0, -0.25))
    pan = Rectangle(width=2.2, height=0.1, fill_color="#a7a79f", fill_opacity=1, stroke_color=INK,
                    stroke_width=1.5).move_to(P(0, 0.05))
    disp = Rectangle(width=0.9, height=0.3, fill_color=PAPER, fill_opacity=1, stroke_color=INK,
                     stroke_width=1.2).move_to(P(0.7, -0.27))
    return VGroup(base, pan, disp)


def blade_planform(xs, y=-0.6, y_top=0.0, x0=-5.7, x1=5.5):
    """One blade seen from the front, lying along the screen from hub (left) to tip (right), with dashed leaders
    from four stations up to their slices (schematic)."""
    ts = np.linspace(0, 1, 40)
    wid = 0.16 + 0.22 * np.sin(np.pi * np.clip(0.15 + 0.8 * ts, 0, 1)) ** 0.8
    up = [P(x0 + t * (x1 - x0), y + w / 2) for t, w in zip(ts, wid)]
    dn = [P(x0 + t * (x1 - x0), y - w / 2) for t, w in zip(ts[::-1], wid[::-1])]
    body = VMobject(stroke_color=INK, stroke_width=2, fill_color="#c9ad7c", fill_opacity=1) \
        .set_points_smoothly(up + dn + [up[0]])
    hub = Circle(radius=0.22, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(x0 - 0.05, y))
    leaders = VGroup(*[DashedLine(P(x, y + 0.2), P(x, y_top), color=FADED, stroke_width=1, dash_length=0.07)
                       for x in xs])
    ticks = VGroup(*[Line(P(x, y - 0.2), P(x, y + 0.2), color=RED_INK, stroke_width=2) for x in xs])
    return VGroup(body, hub, leaders, ticks)


# ---------------- the section diagram (one slice of the blade, seen end-on) ----------------
K_ARROW = 0.038                      # screen units per metre per second
K_LIFT = 0.0009                      # schematic: screen units per (lift coefficient x speed squared)


def section_panel(r, blade_deg, center, show_lift=True, chord=0.8):
    """One slice of the blade at radius r: its turning speed (left), the forward speed (up), the air it meets
    (from up-left), the section set at blade_deg to the plane of turning, and its lift (schematic size)."""
    u = OMEGA * r
    phi = np.radians(phi_deg(r))
    beta = np.radians(blade_deg)
    alpha = blade_deg - phi_deg(r)
    c = center
    plane = DashedLine(c + P(-1.35, 0), c + P(1.35, 0), color=FADED, stroke_width=1, dash_length=0.08)
    sec = airfoil(chord).rotate(-beta).move_to(c)   # leading edge on the left, raised by beta
    le = c + P(-chord / 2 * np.cos(beta), chord / 2 * np.sin(beta))
    wind_vec = P(u, -V_FWD) * K_ARROW
    wind = Arrow(le - wind_vec, le, buff=0, color=BLUE_INK, stroke_width=4, tip_length=0.16,
                 max_tip_length_to_length_ratio=0.25)
    turn = Arrow(c + P(0, -0.55), c + P(-u * K_ARROW, -0.55), buff=0, color=SEPIA, stroke_width=3, tip_length=0.12,
                 max_tip_length_to_length_ratio=0.3)
    fwd = Arrow(c + P(1.0, -0.55), c + P(1.0, -0.55 + V_FWD * K_ARROW), buff=0, color=SEPIA, stroke_width=3,
                tip_length=0.12, max_tip_length_to_length_ratio=0.3)
    g = VGroup(plane, sec, wind, turn, fwd)
    lift = VGroup()
    if show_lift:
        a = np.clip(alpha, -10, 10)
        cl = 2 * PI * np.radians(a)
        W2 = u ** 2 + V_FWD ** 2
        mag = K_LIFT * cl * W2
        d = P(np.sin(phi), np.cos(phi))
        if abs(mag) > 0.04:
            col = RED_INK
            lift = Arrow(c, c + d * mag, buff=0, color=col, stroke_width=5, tip_length=0.16,
                         max_tip_length_to_length_ratio=0.3)
        g.add(lift)
    g.alpha = alpha
    g.lift = lift
    return g


class SpinningWing(NarratedScene):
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

        def spin(mob_tracker, turns, rt):
            return mob_tracker.animate(rate_func=linear, run_time=rt).increment_value(turns)

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("The Wrights’ Spinning Wing", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("why every propeller is twisted", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after David McCullough, The Wright Brothers (2015)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. The Wrights' spinning wing.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= hook: Dayton, winter 1902 =================
        place = card(spaced("winter 1902", 16, SEPIA), serif("Dayton, Ohio", 26, INK)).move_to(P(-4.7, 2.6))
        wil = person("wilbur", "Wilbur Wright", "1867 to 1912").move_to(P(-4.9, -0.2))
        orv = person("orville", "Orville Wright", "1871 to 1948").move_to(P(-2.6, -0.2))
        sil_note = note("silhouettes stylised", 14).move_to(P(-3.75, -2.25))
        line("Dayton, Ohio, in the winter of 1902.", FadeIn(place, shift=DOWN * 0.1), run_time=1.0)
        done()
        g02 = flyer_side(1.15)
        g02.remove(g02[6])                        # the 1902 glider had no engine or propeller
        g02.move_to(P(2.6, 1.0))
        g02_l = note("the 1902 glider, side view, schematic", 15).next_to(g02, DOWN, buff=0.3)
        line("Wilbur and Orville Wright, two bicycle makers, have just come home from the dunes of Kill Devil Hills.",
             FadeIn(wil, shift=UP * 0.1), FadeIn(orv, shift=UP * 0.1), FadeIn(sil_note), run_time=1.0)
        done()
        line("They have a glider that finally flies the way they meant it to.",
             FadeIn(g02, shift=RIGHT * 0.3), FadeIn(g02_l), run_time=1.0)
        self.play(g02.animate.shift(RIGHT * 0.5 + UP * 0.15), run_time=rest(1.0), rate_func=smooth)
        done()
        line("Now they want to give it an engine.", run_time=0.8)
        done()
        letters = VGroup(*[VGroup(Rectangle(width=0.5, height=0.32, fill_color="#f4ead4", fill_opacity=1,
                                            stroke_color=INK, stroke_width=1.2),
                                  Line(P(-0.25, 0.16), P(0, -0.02), color=INK, stroke_width=1),
                                  Line(P(0.25, 0.16), P(0, -0.02), color=INK, stroke_width=1))
                           for _ in range(10)]).arrange_in_grid(2, 5, buff=0.16).move_to(P(2.9, -1.6))
        let_l = note("December 1902: letters to ten engine makers", 15).next_to(letters, DOWN, buff=0.15)
        line("In December, Wilbur writes to ten engine makers, asking for a light motor.",
             LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in letters], lag_ratio=0.12), FadeIn(let_l),
             run_time=rest(1.5))
        done()
        line("In the end, they build their own, in about six weeks, with their mechanic, Charlie Taylor.",
             FadeOut(letters), FadeOut(let_l), run_time=0.8)
        eng = engine_drawing().move_to(P(2.4, -1.45))
        eng_l = note("their engine, schematic", 15).next_to(eng, DOWN, buff=0.12)
        self.play(FadeIn(eng, shift=UP * 0.1), FadeIn(eng_l), run_time=rest(1.0))
        done()
        self.play(clear(), FadeOut(VGroup(place, wil, orv, sil_note, g02, g02_l)), run_time=0.8)

        # ================= the engine only turns a shaft =================
        self.play(eng.animate.move_to(P(-2.6, 0.6)).scale(1.3), eng_l.animate.move_to(P(-2.9, -0.55)), run_time=0.9)
        sh_end = eng[3].get_end()
        turn = ValueTracker(0.0)
        disc = always_redraw(lambda: VGroup(
            Circle(radius=0.45, stroke_color=INK, stroke_width=2),
            Line(P(0, 0), P(0.45, 0), color=RED_INK, stroke_width=3).rotate(turn.get_value() * TAU,
                                                                           about_point=ORIGIN)
        ).move_to(sh_end + P(0.5, 0)))
        line("But an engine only turns a shaft.", FadeIn(disc), run_time=0.8)
        self.play(spin(turn, 3, rest(1.5)))
        done()
        q = serif("?", 64, RED_INK).move_to(sh_end + P(2.2, 0))
        push = Arrow(sh_end + P(1.4, -0.9), sh_end + P(3.4, -0.9), buff=0, color=RED_INK, stroke_width=6)
        push_l = note("a push", 18, RED_INK).next_to(push, DOWN, buff=0.08)
        line("Something has to turn that spin into a push.", FadeIn(q), GrowArrow(push), FadeIn(push_l),
             spin(turn, 1.5, 1.2))
        self.play(spin(turn, 2, rest(0.5)))
        done()
        prop = propeller_front(1.0, center=sh_end + P(2.2, 0.0))
        line("That something is a propeller.", FadeOut(q), FadeIn(prop), run_time=1.0)
        self.play(Rotate(prop, -PI, about_point=prop[3].get_center()), spin(turn, 2, rest(0.6)))
        done()
        line("And the brothers expect it to be the easy part.",
             Rotate(prop, -PI, about_point=prop[3].get_center()), spin(turn, 2, 1.5))
        done()
        self.play(clear(), FadeOut(VGroup(eng, eng_l, prop, push, push_l)), FadeOut(disc), run_time=0.8)
        self.remove(disc)

        # ================= the ships =================
        sh = ship().move_to(P(-2.6, 0.9))
        sh_l = note("a steamship and its screw, schematic", 15).next_to(sh, DOWN, buff=0.3)
        line("Ships had driven themselves with screw propellers for about a century.", FadeIn(sh, shift=RIGHT * 0.3),
             FadeIn(sh_l), run_time=1.0)
        self.play(sh[1:].animate.shift(RIGHT * 0.6), run_time=rest(1.0), rate_func=smooth)
        done()
        line("Surely the marine engineers had worked out the theory.", run_time=0.8)
        done()
        quote = card(note("“the marine engineers possessed only empirical formulas, and the exact action of the",
                          19, INK),
                     note("screw-propeller, after a century of use, was still very obscure.”", 19, INK),
                     note("the Wrights, The Century Magazine, September 1908", 14)).move_to(P(0, -1.3))
        line("They looked, and found only rules of thumb.", FadeIn(quote, shift=UP * 0.1), run_time=1.0)
        done()
        line("In the Wrights' words, the exact action of a ship's screw, after a century of use, was still very "
             "obscure.", quote.animate.scale(1.03), run_time=rest(1.0), rate_func=there_and_back)
        done()
        self.play(clear(), FadeOut(VGroup(sh, sh_l, quote)), run_time=0.7)

        props = VGroup(*[propeller_front(0.7, angle=a).move_to(P(-4.0 + 2.6 * i, 0.8))
                         for i, a in enumerate((0.3, 0.9, 1.6))])
        xs = VGroup(*[VGroup(Line(P(-0.35, -0.35), P(0.35, 0.35), color=RED_INK, stroke_width=5),
                             Line(P(-0.35, 0.35), P(0.35, -0.35), color=RED_INK, stroke_width=5))
                      .move_to(props[i]) for i in range(2)])
        loop_l = VGroup(note("build", 18, INK), note("test", 18, INK), note("change", 18, INK),
                        note("try again", 18, INK)).arrange(RIGHT, buff=0.7).move_to(P(-1.4, -0.8))
        arrows = VGroup(*[Arrow(loop_l[i].get_right(), loop_l[i + 1].get_left(), buff=0.1, color=SEPIA,
                                stroke_width=2, tip_length=0.12) for i in range(3)])
        line("Ships' propellers were found by cut and try. Build one, test it, change it, and try again.",
             LaggedStart(*[FadeIn(p) for p in props], lag_ratio=0.4), FadeIn(loop_l, lag_ratio=0.3),
             FadeIn(arrows), run_time=rest(2.0))
        done()
        line("The brothers could not work that way.", FadeIn(xs[0]), FadeIn(xs[1]), run_time=0.8)
        done()
        line("With so little engine power, a poor propeller would mean no flight at all.",
             props[2].animate.set_opacity(0.3), run_time=1.0)
        done()
        calc = card(note("“…such a thorough understanding of the theory of its reactions as would enable",
                         19, INK),
                    note("us to design them from calculation alone.”", 19, INK),
                    note("the Wrights, The Century Magazine, 1908", 14)).move_to(P(0, -1.6))
        self.play(FadeOut(VGroup(loop_l, arrows)), run_time=0.4)
        line("They would have to design it on paper, from calculation alone.", FadeIn(calc, shift=UP * 0.1),
             run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(props, xs, calc)), run_time=0.7)

        # ================= the puzzle: nothing standing still =================
        fly = flyer_side(1.25).move_to(P(-0.4, 1.0))
        fx = ValueTracker(0.0)
        fly.add_updater(lambda m: m.move_to(P(-0.4 + fx.get_value(), 1.0)))
        streaks = VGroup(*[Line(P(0, 0), P(0.6, 0), color=BLUE_INK, stroke_width=1.6, stroke_opacity=0.7)
                           for _ in range(14)])
        rng = np.random.default_rng(1903)
        st_pos = [P(rng.uniform(-6, 6), rng.uniform(0.0, 2.9)) for _ in streaks]
        st_t = ValueTracker(0.0)

        def place_streaks(m):
            for s, p0 in zip(m, st_pos):
                x = (p0[0] - 2.2 * st_t.get_value() + 6) % 12 - 6
                s.put_start_and_end_on(P(x, p0[1]), P(x + 0.6, p0[1]))
        streaks.add_updater(place_streaks)
        fwd = Arrow(P(-2.2, -0.2), P(-0.6, -0.2), buff=0, color=INK, stroke_width=5)
        fwd_l = note("the machine moves forward", 17, INK).next_to(fwd, DOWN, buff=0.08)
        line("And the moment they tried, the problem slipped through their fingers.", FadeIn(fly), run_time=1.0)
        self.play(fx.animate.set_value(0.3), run_time=rest(0.5))
        done()
        line("The machine moves forward.", GrowArrow(fwd), FadeIn(fwd_l), fx.animate.set_value(0.6), run_time=rest(1.2))
        done()
        air_l = note("the air streams backward", 17, BLUE_INK).move_to(P(3.6, -0.5))
        line("The air streams backward.", FadeIn(streaks), FadeIn(air_l), st_t.animate.set_value(1.5),
             run_time=rest(1.4), rate_func=linear)
        done()
        pr = ValueTracker(0.0)
        pf = always_redraw(lambda: propeller_front(0.85, angle=-pr.get_value() * TAU).move_to(P(5.0, 2.3)))
        pf_l = note("the blades whirl sideways", 17, SEPIA).move_to(P(4.9, 3.25))
        line("The blades whirl sideways.", FadeIn(pf), FadeIn(pf_l), st_t.animate.set_value(3.0),
             pr.animate.set_value(1.5), run_time=rest(1.4), rate_func=linear)
        done()
        nss = card(note("“With the machine moving forward, the air flying backward, the propellers turning",
                        19, INK),
                   note("sidewise, and nothing standing still…”", 19, INK),
                   note("the Wrights, The Century Magazine, 1908", 14)).move_to(P(0, -1.9))
        line("In their own words, there was nothing standing still.", FadeIn(nss, shift=UP * 0.1),
             st_t.animate.set_value(4.5), pr.animate.set_value(3.0), run_time=rest(1.5), rate_func=linear)
        done()
        line("So where do you even start?", st_t.animate.set_value(5.4), pr.animate.set_value(4.0), run_time=rest(0.8),
             rate_func=linear)
        done()
        self.play(st_t.animate.set_value(6.0), pr.animate.set_value(4.6), run_time=0.7, rate_func=linear)
        streaks.clear_updaters()
        fly.clear_updaters()
        self.play(clear(), FadeOut(VGroup(fly, streaks, fwd, fwd_l, air_l, pf_l, nss)), FadeOut(pf), run_time=0.8)
        self.remove(pf)

        # ================= the obvious answer: a screw =================
        wood = Rectangle(width=3.6, height=1.6, fill_color="#c9ad7c", fill_opacity=1, stroke_color=INK,
                         stroke_width=2).move_to(P(1.6, 0.8))
        wgrain = VGroup(*[ArcBetweenPoints(P(-0.2, 0.8 + y), P(3.4, 0.8 + y), angle=0.05 * (-1) ** i, color=SEPIA,
                                           stroke_width=0.8, stroke_opacity=0.6) for i, y in
                          enumerate(np.linspace(-0.6, 0.6, 7))])
        tw = ValueTracker(0.0)
        slip = ValueTracker(0.0)            # turns lost to slip, once the screw is in air
        scr = always_redraw(lambda: wood_screw(tw.get_value(), x0=-3.4, y=0.8,
                                               advance=tw.get_value() - slip.get_value()))
        line("The obvious picture is right there in the name.", FadeIn(wood), FadeIn(wgrain), FadeIn(scr),
             run_time=1.0)
        done()
        line("A screw propeller, boring through the air like a screw through wood.", tw.animate.set_value(1.0),
             run_time=rest(1.5), rate_func=linear)
        done()
        pitch_l = note("one turn: forward one pitch", 18, RED_INK).move_to(P(-1.6, -0.5))
        line("Turn a wood screw once, and it moves forward exactly one thread.", FadeIn(pitch_l),
             tw.animate.set_value(2.0), run_time=rest(1.5), rate_func=linear)
        done()
        self.play(FadeOut(VGroup(wood, wgrain)), run_time=0.6)
        air_l2 = note("in air: it falls short of a full pitch each turn (slip)", 18, BLUE_INK).move_to(P(-0.4, -0.5))
        slip0 = tw.get_value()
        mark = DashedLine(P(-3.4 + 3.0 + 4 * 0.42, 1.35), P(-3.4 + 3.0 + 4 * 0.42, 0.25), color=RED_INK,
                          stroke_width=2)
        mark_l = note("where a screw in wood would be", 15, RED_INK).next_to(mark, UP, buff=0.08)
        line("But air is not wood. It gives way, and the propeller always slips back through the air it pushes.",
             FadeOut(pitch_l), FadeIn(air_l2), FadeIn(mark), FadeIn(mark_l),
             tw.animate.set_value(slip0 + 2), slip.animate.set_value(0.8), run_time=rest(3.0), rate_func=linear)
        done()
        line("And a screw tells you nothing about how hard the blade pushes, or how much power it eats.",
             run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(air_l2, mark, mark_l)), FadeOut(scr), run_time=0.7)
        self.remove(scr)

        # ================= the insight: a wing travelling in a spiral =================
        big = card(serif("“…screw propellers are simply wings", 32, INK),
                   serif("traveling in a spiral course.”", 32, INK),
                   note("the Wrights, The Century Magazine, 1908", 15), pad=0.35).move_to(P(0, 0.9))
        line("The brothers' answer was this.", run_time=0.6)
        done()
        line("A propeller is simply a wing, travelling in a spiral course.", FadeIn(big, shift=UP * 0.1),
             run_time=1.2)
        done()
        tun = note("they had measured wings in their own wind tunnel in 1901", 18, SEPIA).move_to(P(0, -1.4))
        line("And wings were something they knew. They had measured them in their own wind tunnel, the year before.",
             FadeIn(tun), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(big, tun)), run_time=0.7)

        # the wing
        aoa = ValueTracker(2.0)
        WC = P(-2.0, 0.6)

        def wing_view():
            a = aoa.get_value()
            w = airfoil(2.4).rotate(-np.radians(a), about_point=ORIGIN).move_to(WC)
            arrows = VGroup(*[Arrow(WC + P(-3.0, y), WC + P(-1.6, y), buff=0, color=BLUE_INK, stroke_width=2.5,
                                    tip_length=0.12) for y in (-0.5, 0.0, 0.5)])
            cl = 2 * PI * np.radians(a + 2) if a < 14 else 2 * PI * np.radians(16) * 0.55
            lift = Arrow(WC, WC + UP * cl * 1.1, buff=0, color=RED_INK, stroke_width=6, tip_length=0.2,
                         max_tip_length_to_length_ratio=0.3)
            lab = note("lift", 20, RED_INK).next_to(lift.get_end(), RIGHT, buff=0.1)
            ang = note(f"angle {a:.0f}°", 18, INK).move_to(WC + P(0, -1.0))
            return VGroup(w, arrows, lift, lab, ang)

        wv = always_redraw(wing_view)
        wing_l = note("a wing, side view: air from the left; lift size from the thin-wing rule, schematic", 15) \
            .move_to(P(0, -2.2))
        line("Air meets a wing at a small angle, called the angle of attack.", FadeIn(wv), FadeIn(wing_l),
             run_time=1.0)
        done()
        line("The wing feels a push across the stream. That push is lift.", aoa.animate.set_value(5.0),
             run_time=rest(1.5))
        done()
        stall = note("too steep: the wing stalls", 20, RED_INK).move_to(P(3.4, 1.6))
        line("Tilt the wing more, and the lift grows, up to a point.", aoa.animate.set_value(12.0),
             run_time=rest(2.0))
        done()
        line("Too steep, and the wing stalls.", aoa.animate.set_value(18.0), FadeIn(stall), run_time=rest(1.2))
        done()
        self.play(aoa.animate.set_value(4.0), FadeOut(stall), run_time=1.0)
        self.play(clear(), FadeOut(wing_l), FadeOut(wv), run_time=0.6)
        self.remove(wv)

        # stand the wing on its end and swing it round a shaft
        pa = ValueTracker(0.0)
        frontp = always_redraw(lambda: propeller_front(1.5, angle=-pa.get_value() * TAU).move_to(P(-3.3, 0.6)))
        front_l = note("seen from behind", 16).move_to(P(-3.3, -1.25))
        sidep = VGroup(Line(P(1.5, 0.6), P(4.6, 0.6), color=INK, stroke_width=5),
                       Ellipse(width=0.2, height=3.0, stroke_color=SEPIA, stroke_width=2, fill_color="#c9ad7c",
                               fill_opacity=0.5).move_to(P(2.4, 0.6)))
        side_l = note("seen from the side", 16).move_to(P(3.0, -1.25))
        line("Now stand the wing on its end, and swing it around a shaft.", FadeIn(frontp), FadeIn(front_l),
             pa.animate.set_value(1.0), run_time=rest(2.0), rate_func=linear)
        done()
        thrust = Arrow(P(2.4, 0.6), P(0.6, 0.6), buff=0, color=RED_INK, stroke_width=7, tip_length=0.25)
        thr_l = note("its lift points along the shaft: thrust", 18, RED_INK).move_to(P(1.6, 2.75))
        line("Its lift now points forward, along the shaft.", FadeIn(sidep), FadeIn(side_l),
             pa.animate.set_value(2.2), run_time=rest(1.5), rate_func=linear)
        done()
        line("That forward lift is the thrust.", GrowArrow(thrust), FadeIn(thr_l), pa.animate.set_value(3.2),
             run_time=rest(1.2), rate_func=linear)
        done()
        line("But a spinning wing has a problem that a glider's wing never had.", pa.animate.set_value(4.2),
             run_time=rest(1.2), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(front_l, sidep, side_l, thrust, thr_l)), FadeOut(frontp), run_time=0.7)
        self.remove(frontp)

        # ================= the spiral course: hub slice and tip slice =================
        SC = 0.62                                     # screen units per metre (triangles)
        SCH = 1.0                                     # screen units per metre (spirals)
        adv = advance_per_turn() * SC
        advh = advance_per_turn() * SCH
        X0 = -5.3
        Y0 = 1.0
        r_hub, r_tip = STATIONS[0] * SCH, R_TIP * SCH  # to scale with the advance
        KO = 0.2                                      # obliqueness of the view
        prog = ValueTracker(0.0)
        axis = DashedLine(P(X0 - 0.2, Y0), P(X0 + 2.6 * advh + 0.5, Y0), color=FADED, stroke_width=1)
        hub_tr = always_redraw(lambda: VMobject(stroke_color=INK, stroke_width=3).set_points_smoothly(
            helix_pts(r_hub, X0, X0 + max(0.02, prog.get_value()) * advh, advh, y0=Y0, n=160, k=KO)))
        tip_tr = always_redraw(lambda: VMobject(stroke_color=RED_INK, stroke_width=3).set_points_smoothly(
            helix_pts(r_tip, X0, X0 + max(0.02, prog.get_value()) * advh, advh, y0=Y0, n=220, k=KO)))
        def _bp(r):
            x = X0 + prog.get_value() * advh
            t = prog.get_value() * TAU
            return P(x - KO * r * np.sin(t), Y0 + r * np.cos(t))
        disc_now = always_redraw(lambda: VGroup(
            disc_ellipse(r_tip, X0 + prog.get_value() * advh, Y0, k=KO, opacity=0.5),
            Line(_bp(r_tip), 2 * _bp(0) - _bp(r_tip), color=SEPIA, stroke_width=7),
            Dot(_bp(r_hub), radius=0.08, color=INK),
            Dot(_bp(r_tip), radius=0.09, color=RED_INK)))
        sp_l = note("the paths of two points on one blade as the machine flies forward: oblique view, to scale "
                    "(30 mph, 340 turns a minute)", 14).move_to(P(0, -1.45))
        hub_l = note("a slice near the hub", 17, INK).move_to(P(-3.0, 3.05))
        tip_l = note("a slice near the tip", 17, RED_INK).move_to(P(0.3, 3.05))
        line("Take one small slice of the blade, close to the hub, and another near the tip.", FadeIn(axis),
             FadeIn(disc_now), FadeIn(hub_l), FadeIn(tip_l), run_time=1.0)
        done()
        line("As the propeller turns, each slice goes around its circle.", prog.animate.set_value(0.6),
             FadeIn(hub_tr), FadeIn(tip_tr), run_time=rest(2.0), rate_func=linear)
        done()
        line("And the whole machine carries them forward, at about thirty miles an hour.",
             prog.animate.set_value(1.4), FadeIn(sp_l), run_time=rest(2.0), rate_func=linear)
        done()
        line("So each slice travels a spiral, just as the brothers said.", prog.animate.set_value(2.6),
             run_time=rest(2.0), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(sp_l, hub_l, tip_l, axis)), FadeOut(disc_now), run_time=0.6)
        self.remove(disc_now)
        hub_tr.clear_updaters()
        tip_tr.clear_updaters()

        # unroll one turn of each spiral into a triangle
        base_hub = 2 * PI * STATIONS[0] * SC
        base_tip = 2 * PI * R_TIP * SC
        TB = P(-5.9, -1.2)
        tri_hub = Polygon(TB + P(-0.0, 0), TB + P(base_hub, 0), TB + P(base_hub, adv), stroke_color=INK,
                          stroke_width=3, fill_color="#d9c9a3", fill_opacity=0.6)
        TB2 = P(-3.6, -1.2)
        tri_tip = Polygon(TB2, TB2 + P(base_tip, 0), TB2 + P(base_tip, adv), stroke_color=RED_INK, stroke_width=3,
                          fill_color="#e8c8bd", fill_opacity=0.5)
        line("Unroll one turn of each spiral, and it becomes a simple slope.",
             ReplacementTransform(hub_tr, tri_hub), ReplacementTransform(tip_tr, tri_tip), run_time=2.0)
        done()
        lab_fwd = note("forward in one turn", 15, INK).next_to(tri_tip, RIGHT, buff=0.12).align_to(tri_tip, UP)
        lab_c1 = note("hub: a small circle", 15, INK).next_to(tri_hub, DOWN, buff=0.12).shift(RIGHT * 0.3)
        lab_c2 = note("tip: a big circle, the same time", 15, RED_INK).next_to(tri_tip, DOWN, buff=0.12)
        line("In one turn, both slices move forward the same distance.", FadeIn(lab_fwd), run_time=1.0)
        done()
        line("But the tip sweeps a far bigger circle in the same time, so it moves much faster.", FadeIn(lab_c1),
             FadeIn(lab_c2), run_time=1.0)
        done()
        tipmph = 2 * PI * RPM / 60 * R_TIP / MPH
        spd = card(note("five or six turns a second (330 to 350 a minute in the sources)", 16, INK),
                   note(f"tip speed ≈ {tipmph:.0f} mph · the machine ≈ 30 mph", 18, RED_INK)).move_to(P(3.3, 2.5))
        line("At five or six turns a second, the tip of a Wright propeller moves at around a hundred miles an hour.",
             FadeIn(spd, shift=DOWN * 0.1), run_time=1.0)
        done()
        a_h = Arc(radius=0.4, start_angle=0, angle=np.radians(phi_deg(STATIONS[0])), arc_center=TB, color=INK,
                  stroke_width=3)
        a_t = Arc(radius=1.0, start_angle=0, angle=np.radians(phi_deg(R_TIP)), arc_center=TB2, color=RED_INK,
                  stroke_width=3)
        ah_l = serif(f"{phi_deg(STATIONS[0]):.0f}°", 24, INK).move_to(TB + P(-0.45, 0.45))
        at_l = serif(f"{phi_deg(R_TIP):.0f}°", 24, RED_INK).move_to(TB2 + P(1.35, 0.17))
        line("Near the hub, the slope is steep. The air arrives at the slice mostly from straight ahead.",
             Create(a_h), FadeIn(ah_l), run_time=1.0)
        done()
        line("Near the tip, it is almost flat. The air arrives nearly side-on.", Create(a_t), FadeIn(at_l),
             run_time=1.0)
        done()
        calc_l = note("computed for 30 mph and 340 turns a minute", 15).move_to(P(3.3, 1.55))
        line("About fifty-six degrees near the hub. About sixteen degrees at the tip.", FadeIn(calc_l),
             Indicate(ah_l, color=INK), Indicate(at_l, color=RED_INK), run_time=1.4)
        done()
        self.play(clear(), FadeOut(VGroup(tri_hub, tri_tip, lab_fwd, lab_c1, lab_c2, spd, a_h, a_t, ah_l, at_l,
                                          calc_l)), run_time=0.8)

        # ================= every slice its own wind: flat blade vs twisted blade =================
        CX = [-4.9, -1.65, 1.65, 4.9]
        CY = 0.55
        heads = VGroup(note("near the hub", 16, INK).move_to(P(CX[0], 2.6)),
                       note("at the tip", 16, INK).move_to(P(CX[3], 2.6)),
                       blade_planform(CX, y=-0.75, y_top=-0.15),
                       note("one blade, seen from behind (schematic); each slice above is seen end-on", 14)
                       .move_to(P(0, -1.3)))
        heads.add(Arrow(P(-3.9, 2.6), P(3.9, 2.6), buff=0, color=SEPIA, stroke_width=2, tip_length=0.14))
        key = VGroup(note("brown: the slice's own motion (turning, forward)", 14, SEPIA),
                     note("blue: the air it meets", 14, BLUE_INK),
                     note("red: its lift (size schematic)", 14, RED_INK)).arrange(RIGHT, buff=0.5).move_to(P(0, -1.75))
        bdeg = ValueTracker(0.0)          # 0 = flat blade, 1 = twisted blade

        def blade_angle(r):
            return (1 - bdeg.get_value()) * FLAT_BLADE + bdeg.get_value() * (phi_deg(r) + ALPHA)

        panels = always_redraw(lambda: VGroup(*[section_panel(r, blade_angle(r), P(x, CY))
                                                 for r, x in zip(STATIONS, CX)]))
        line("Here are four slices of one blade, seen end-on, each moving with its own speed.", FadeIn(heads),
             FadeIn(panels), FadeIn(key), run_time=1.2)
        done()
        line("A flat, untwisted blade, set right for the tip, meets the air at one angle all the way along.",
             run_time=0.8)
        done()
        wrong = note("near the hub, the air strikes the back of the blade", 16, RED_INK).move_to(P(-3.3, 1.85))
        line("But near the hub, the air now strikes the back of the blade, and pushes it the wrong way.",
             FadeIn(wrong), run_time=1.0)
        done()
        line("Only the outer part does useful work.", run_time=0.8)
        done()
        self.play(FadeOut(wrong), run_time=0.5)
        line("The answer is to twist the blade, so every slice meets its own wind at the same small angle.",
             bdeg.animate.set_value(1.0), run_time=rest(3.0))
        done()
        same = note(f"every slice: about {ALPHA:.0f}° to its own wind", 17, RED_INK).move_to(P(0, 1.85))
        line("Steep near the hub. Almost flat at the tip.", FadeIn(same), run_time=0.8)
        done()
        line("That is why every propeller is twisted.", Indicate(panels, scale_factor=1.03, color=INK),
             run_time=rest(1.2))
        done()
        self.play(clear(), FadeOut(VGroup(heads, key, same)), run_time=0.6)
        self.wait(0.2)

        # add up the slices
        panels.clear_updaters()
        ys = []
        thr = VGroup()
        for p, r in zip(panels, STATIONS):
            a = phi_deg(r) + ALPHA - phi_deg(r)
            cl = 2 * PI * np.radians(a)
            W2 = (OMEGA * r) ** 2 + V_FWD ** 2
            ys.append(K_LIFT * cl * W2 * np.cos(np.radians(phi_deg(r))))
        total = sum(ys)
        bars = VGroup()
        y_acc = -2.3
        for i, (yv, x) in enumerate(zip(ys, CX)):
            b = Rectangle(width=0.5, height=yv, fill_color=RED_INK, fill_opacity=0.35 + 0.15 * i, stroke_color=RED_INK,
                          stroke_width=1.5).move_to(P(6.15, y_acc + yv / 2))
            bars.add(b)
            y_acc += yv
        tot_l = note("thrust: the forward parts, added up", 15, RED_INK).next_to(bars, LEFT, buff=0.2)
        assert ys[-1] > ys[0] * 5          # the outer slices give most of the push
        line("Each slice is a little wing, with its own speed, and its own wind.", run_time=0.8)
        done()
        line("Add up the forward push of every slice, and you have the thrust of the propeller.",
             LaggedStart(*[TransformFromCopy(p.lift, b) for p, b in zip(panels, bars)], lag_ratio=0.3),
             FadeIn(tot_l), run_time=rest(2.5))
        done()
        line("Add up the drag of every slice, and you know how hard the engine must work to turn it.",
             run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(panels, bars, tot_l)), run_time=0.8)

        # ================= the argument =================
        wil2 = person("wilbur", "Wilbur", "", 0.6).move_to(P(-3.0, 0.3))
        orv2 = person("orville", "Orville", "", 0.6).move_to(P(3.0, 0.3))
        orv2[0].flip(UP)
        line("Working all this out took the brothers several months.", FadeIn(wil2), FadeIn(orv2), run_time=1.0)
        done()
        ia = card(note("one view", 18, INK)).move_to(P(-3.0, 2.5))
        ib = card(note("the other view", 18, INK)).move_to(P(3.0, 2.5))
        ia[0].set_stroke(RED_INK, 2)
        ib[0].set_stroke(BLUE_INK, 2)
        line("They argued over it, back and forth.", FadeIn(ia, shift=DOWN * 0.1), FadeIn(ib, shift=DOWN * 0.1),
             run_time=1.0)
        self.play(ia.animate.shift(RIGHT * 0.3), ib.animate.shift(LEFT * 0.3), run_time=rest(0.5),
                  rate_func=there_and_back)
        done()
        told = note("as Orville told it", 15).move_to(P(0, -2.0))
        line("Orville later wrote that some arguments ended with each brother converted to the other's side, and "
             "no closer to agreeing.", FadeIn(told), Swap(ia, ib), run_time=rest(3.0))
        done()
        self.play(clear(), FadeOut(VGroup(wil2, orv2, ia, ib, told)), run_time=0.7)

        tunnel = VGroup(Rectangle(width=4.2, height=1.0, fill_color="#d9c9a3", fill_opacity=1, stroke_color=INK,
                                  stroke_width=2),
                        Rectangle(width=0.6, height=1.0, fill_color="#bfa979", fill_opacity=1, stroke_color=INK,
                                  stroke_width=2).shift(LEFT * 2.4)).scale(1.5).move_to(P(0.3, 0.9))
        fan_t = ValueTracker(0.0)
        fan = always_redraw(lambda: propeller_front(0.65, angle=-fan_t.get_value() * TAU)
                            .stretch(0.3, 0).move_to(P(-2.85, 0.9)))
        model = always_redraw(lambda: propeller_front(0.55, angle=-fan_t.get_value() * TAU * 0.6)
                              .stretch(0.3, 0).move_to(P(1.6, 0.9)))
        model_l = note("a model propeller", 15, INK).move_to(P(1.6, 2.05))
        tun_l = card(note("early 1903: a bigger wind tunnel, and model propellers a little over two feet long", 17,
                          INK), note("drawing schematic", 14)).move_to(P(0, -1.3))
        line("Early in 1903, they built a bigger wind tunnel, and tested model propellers in it.", FadeIn(tunnel),
             FadeIn(fan), FadeIn(model), FadeIn(model_l), FadeIn(tun_l), fan_t.animate.set_value(2), run_time=rest(2.5),
             rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(tunnel, tun_l, model_l)), FadeOut(fan), FadeOut(model), run_time=0.7)
        self.remove(fan, model)

        # ================= carving =================
        boards = VGroup(*[Rectangle(width=6.0, height=0.32, fill_color=c, fill_opacity=1, stroke_color=INK,
                                    stroke_width=1.5).move_to(P(-1.0, 1.3 + 0.33 * i))
                          for i, c in enumerate(("#d8bf8c", "#cfb27a", "#d8bf8c"))])
        boards_l = note("three boards of spruce, glued face to face", 17, INK).next_to(boards, DOWN, buff=0.15)
        line("Then they carved the real thing.", FadeIn(boards[0], shift=DOWN * 0.3), run_time=0.8)
        self.play(FadeIn(boards[1], shift=DOWN * 0.3), FadeIn(boards[2], shift=DOWN * 0.3), run_time=rest(0.6))
        done()
        blade_big = propeller_front(3.1, w=0.62).move_to(P(-1.0, 1.6))
        tools = note("shaped by hand: hatchet and drawknife", 17, SEPIA).move_to(P(-1.0, -0.15))
        line("Each was glued up from layers of spruce, and shaped by hand with a hatchet and a drawknife.",
             FadeIn(boards_l), run_time=0.8)
        self.play(ReplacementTransform(boards, blade_big), FadeOut(boards_l), FadeIn(tools), run_time=rest(1.5))
        done()
        dim = DoubleArrow(P(-4.1, 0.6), P(2.1, 0.6), buff=0, color=INK, stroke_width=2, tip_length=0.14)
        dim_l = note("about 8½ feet tip to tip", 17, INK).next_to(dim, DOWN, buff=0.06)
        tips = VGroup(*[Circle(radius=0.45, stroke_color=RED_INK, stroke_width=2).move_to(P(x, 1.6))
                        for x in (-3.75, 1.75)])
        tips_l = note("tips covered in cloth", 16, RED_INK).move_to(P(3.9, 1.6))
        line("Each was about eight and a half feet from tip to tip, with cloth over the tips.", GrowFromCenter(dim),
             FadeOut(tools), FadeIn(dim_l), Create(tips), FadeIn(tips_l), run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(blade_big, dim, dim_l, tips, tips_l)), run_time=0.7)

        # two propellers, opposite ways, one chain crossed (seen from behind)
        rot = ValueTracker(0.0)
        LC, RC = P(-3.2, 0.9), P(3.2, 0.9)
        EC = P(0, -0.6)
        p_left = always_redraw(lambda: propeller_front(1.5, angle=rot.get_value() * TAU).move_to(LC))
        p_right = always_redraw(lambda: propeller_front(1.5, angle=-rot.get_value() * TAU).move_to(RC))
        eng2 = Rectangle(width=1.0, height=0.6, fill_color="#bfa979", fill_opacity=1, stroke_color=INK,
                         stroke_width=2).move_to(EC)
        eng2_l = note("engine", 15, INK).next_to(eng2, DOWN, buff=0.08)
        SR = 0.3
        sp_l, sp_r = EC + P(-0.85, 0), EC + P(0.85, 0)
        spk = VGroup(*[Circle(radius=SR, stroke_color=INK, stroke_width=2).move_to(c)
                       for c in (sp_l, sp_r, LC, RC)])

        def chain(a, b, crossed, col):
            d = (b - a) / np.linalg.norm(b - a)
            n = np.array([-d[1], d[0], 0]) * SR
            if crossed:      # a figure-eight: the two runs swap sides half way, so the far wheel turns the other way
                return VGroup(Line(a + n, b - n, color=col, stroke_width=2), Line(a - n, b + n, color=col, stroke_width=2))
            return VGroup(Line(a + n, b + n, color=col, stroke_width=2), Line(a - n, b - n, color=col, stroke_width=2))
        chain_r = chain(sp_r, RC, False, INK)
        chain_l = chain(sp_l, LC, True, RED_INK)
        rev = note("seen from behind, schematic", 15).move_to(P(0, 2.9))
        arr_l = Arc(radius=1.75, start_angle=PI * 0.6, angle=PI * 0.5, color=RED_INK, stroke_width=4).move_arc_center_to(LC) \
            .add_tip(tip_length=0.18)
        arr_r = Arc(radius=1.75, start_angle=PI * 0.4, angle=-PI * 0.5, color=RED_INK, stroke_width=4) \
            .move_arc_center_to(RC).add_tip(tip_length=0.18)
        line("There were two of them, behind the wings, turning in opposite directions.", FadeIn(p_left),
             FadeIn(p_right), FadeIn(rev), rot.animate.set_value(1.0), run_time=rest(2.0), rate_func=linear)
        done()
        line("That way, their twisting effects on the machine cancel out.", Create(arr_l), Create(arr_r),
             rot.animate.set_value(2.2), run_time=rest(1.5), rate_func=linear)
        done()
        mid = (sp_l + LC) / 2
        cross_l = note("this chain is crossed", 17, RED_INK).move_to(mid + P(-1.4, -0.55))
        line("To make one of them turn backwards, they simply crossed one of the drive chains.", FadeIn(eng2),
             FadeIn(eng2_l), FadeIn(spk), Create(chain_l), Create(chain_r), FadeIn(cross_l), rot.animate.set_value(3.6),
             run_time=rest(2.0), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(eng2, eng2_l, spk, chain_l, chain_r, rev, arr_l, arr_r, cross_l)),
                  FadeOut(p_left), FadeOut(p_right), run_time=0.7)
        self.remove(p_left, p_right)

        # ================= the payoff: 66 percent =================
        b_in = Rectangle(width=6.0, height=0.55, fill_color="#bfa979", fill_opacity=1, stroke_color=INK,
                         stroke_width=1.5).move_to(P(0.0, 1.4))
        b_out = Rectangle(width=6.0 * 0.66, height=0.55, fill_color=RED_INK, fill_opacity=0.75, stroke_color=RED_INK,
                          stroke_width=1.5).align_to(b_in, LEFT).move_to(P(0, 0.5), coor_mask=[0, 1, 0])
        b_in_l = note("the engine's work: 100", 17, INK).next_to(b_in, LEFT, buff=0.2)
        b_out_l = note("useful push: 66", 17, RED_INK).next_to(b_out, LEFT, buff=0.2).align_to(b_in_l, RIGHT)
        q66 = card(note("“Our first propellers, built entirely from calculation, gave in useful work 66 per cent.",
                        18, INK),
                   note("of the power expended.”  the Wrights, The Century Magazine, 1908", 16, INK)) \
            .move_to(P(0, -1.2))
        line("By their own measure, the propellers turned sixty-six percent of the engine's work into useful push.",
             FadeIn(b_in), FadeIn(b_in_l), run_time=0.8)
        self.play(GrowFromEdge(b_out, LEFT), FadeIn(b_out_l), FadeIn(q66), run_time=rest(1.5))
        done()
        third = note("their claim: about a third more than Maxim or Langley had achieved", 17, SEPIA) \
            .move_to(P(0, 2.3))
        line("They wrote that this was about a third more than the earlier experimenters Hiram Maxim and Samuel "
             "Langley had achieved.", FadeIn(third), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(b_in, b_out, b_in_l, b_out_l, q66, third)), run_time=0.7)

        # ================= 17 December 1903 =================
        ground = VGroup(Line(P(-6.6, -0.9), P(6.6, -0.9), color=SEPIA, stroke_width=2),
                        *[Line(P(x, -0.9), P(x - 0.25, -1.15), color=SEPIA, stroke_width=1)
                          for x in np.arange(-6.4, 6.6, 0.35)])
        rail = Line(P(-5.6, -0.8), P(-1.6, -0.8), color=INK, stroke_width=3)
        ft = ValueTracker(0.0)          # seconds of flight, 0 to 12

        def flight_pos(t):
            if t < 0:
                return P(-3.4 + 0.45 * t, -0.25)
            x = -3.4 + 7.6 * t / 12
            y = -0.25 + 0.9 * np.sin(np.pi * min(t, 12) / 12) ** 0.6
            return P(x, y)
        ft.set_value(-1.5)
        f3 = flyer_side(0.95)
        f3.add_updater(lambda m: m.move_to(flight_pos(ft.get_value())))
        cnt = always_redraw(lambda: note(f"{max(0, ft.get_value()):4.1f} s · about "
                                         f"{max(0, 120 * ft.get_value() / 12):3.0f} ft", 20, RED_INK)
                            .move_to(P(3.6, 2.6)))
        date = card(spaced("17 December 1903", 16, SEPIA), serif("Kill Devil Hills, North Carolina", 22, INK)) \
            .move_to(P(-3.6, 2.5))
        line("On the seventeenth of December, 1903, at Kill Devil Hills, everything came together.", FadeIn(date),
             FadeIn(ground), FadeIn(rail), FadeIn(f3), run_time=1.0)
        done()
        line("The engine and two hand-carved propellers carried Orville into the air for twelve seconds, and a "
             "hundred and twenty feet.", FadeIn(cnt), run_time=0.6)
        self.play(ft.animate.set_value(12.0), run_time=rest(6.0), rate_func=linear)
        done()
        self.wait(0.8)
        f3.clear_updaters()
        self.play(clear(), FadeOut(VGroup(ground, rail, f3, date)), FadeOut(cnt), run_time=0.8)
        self.remove(cnt)

        # ================= a hundred years later =================
        odu = card(spaced("2003", 16, SEPIA),
                   serif("Replica Wright propellers in the Langley Full-Scale Tunnel", 24, INK),
                   note("tests run by Old Dominion University engineers, Hampton, Virginia", 16, INK)) \
            .move_to(P(0, 1.6))
        ash = card(serif("“The Wright propellers were 20 years ahead of their time.”", 26, RED_INK),
                   note("Robert Ash, Old Dominion University, 2003", 15)).move_to(P(0, -0.4))
        line("A hundred years later, engineers at Old Dominion University tested replica Wright propellers in a "
             "full-scale wind tunnel in Virginia.", FadeIn(odu, shift=DOWN * 0.1), run_time=1.0)
        done()
        line("Their test manager, Robert Ash, said the Wright propellers were twenty years ahead of their time.",
             FadeIn(ash, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(odu, ash)), run_time=0.7)

        # ================= today =================
        tt = ValueTracker(0.0)
        def small_plane():
            body = Polygon(P(-5.4, 0.95), P(-5.2, 1.15), P(-3.6, 1.05), P(-3.3, 1.4), P(-3.15, 1.4), P(-3.3, 0.85),
                           P(-5.2, 0.75), fill_color="#d4c7a8", fill_opacity=1, stroke_color=INK, stroke_width=2)
            wing = Line(P(-4.9, 0.95), P(-4.0, 0.95), color=INK, stroke_width=4)
            L = 0.75 * abs(np.cos(tt.get_value() * TAU)) + 0.06
            blade = Line(P(-5.45, 0.95 - L), P(-5.45, 0.95 + L), color=SEPIA, stroke_width=5)
            return VGroup(body, wing, blade, Dot(P(-5.45, 0.95), radius=0.06, color=INK))
        plane_p = always_redraw(small_plane)
        heli = always_redraw(lambda: VGroup(
            Line(P(-1.5, 1.6), P(1.5, 1.6), color=INK, stroke_width=4).rotate(0.4 * np.sin(tt.get_value() * TAU),
                                                                            about_point=P(0, 1.6)).stretch(1, 0),
            Line(P(0, 1.6), P(0, 1.1), color=INK, stroke_width=3),
            Ellipse(width=1.2, height=0.6, fill_color="#d4c7a8", fill_opacity=1, stroke_color=INK, stroke_width=2)
            .move_to(P(0, 0.85)),
            Line(P(0.55, 0.9), P(1.5, 1.0), color=INK, stroke_width=2)))
        turbine = always_redraw(lambda: VGroup(
            Line(P(4.4, -0.6), P(4.4, 1.2), color=INK, stroke_width=4),
            *[Line(P(4.4, 1.2), P(4.4, 1.2) + 1.1 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=4)
              for a in (PI / 2 - tt.get_value() * TAU * 0.4 + k * TAU / 3 for k in range(3))],
            Dot(P(4.4, 1.2), radius=0.08, color=INK)))
        l1 = card(note("aircraft propellers", 17, INK), note("“a twisted airfoil” (FAA)", 15)).move_to(P(-4.4, -1.15))
        l2 = card(note("helicopter rotor blades", 17, INK), note("built with “blade twist” (FAA)", 15)) \
            .move_to(P(0, -1.15))
        l3 = card(note("some new wind-turbine blades", 17, INK), note("twist as they bend, to ease the load (U.S. DOE)",
                                                                       15)).move_to(P(4.4, -1.15))
        line("Today the same idea is everywhere a blade meets moving air.", FadeIn(plane_p), FadeIn(heli),
             FadeIn(turbine), tt.animate.set_value(1.5), run_time=rest(1.5), rate_func=linear)
        done()
        line("Every aircraft propeller is a twisted wing, its angle changing from root to tip.", FadeIn(l1),
             tt.animate.set_value(3.0), run_time=rest(1.5), rate_func=linear)
        done()
        line("Helicopter rotor blades are built with a twist from root to tip.", FadeIn(l2),
             tt.animate.set_value(4.5), run_time=rest(1.5), rate_func=linear)
        done()
        line("And some new wind turbine blades are even made to twist as they bend, to ease the load in strong "
             "gusts.", FadeIn(l3), tt.animate.set_value(6.5), run_time=rest(2.0), rate_func=linear)
        done()
        self.play(clear(), FadeOut(VGroup(l1, l2, l3)), FadeOut(plane_p), FadeOut(heli), FadeOut(turbine),
                  run_time=0.7)
        self.remove(plane_p, heli, turbine)

        # ================= try it yourself =================
        tih = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        sc = scale_drawing().move_to(P(-3.6, -1.5))
        block = Rectangle(width=0.9, height=1.2, fill_color="#c9ad7c", fill_opacity=1, stroke_color=INK,
                          stroke_width=1.6).next_to(sc[1], UP, buff=0)
        motor = Rectangle(width=0.4, height=0.55, fill_color="#a7a79f", fill_opacity=1, stroke_color=INK,
                          stroke_width=1.6).next_to(block, UP, buff=0)
        reading = ValueTracker(0.0)
        disp = always_redraw(lambda: Text(f"{reading.get_value():.0f} g", font="DejaVu Sans Mono", font_size=18,
                                          color=INK).move_to(sc[2]))
        tr_ = ValueTracker(0.0)
        def side_prop():
            c = motor.get_top() + UP * 0.12
            L = 0.75 * abs(np.cos(tr_.get_value() * TAU)) + 0.05
            return VGroup(Line(motor.get_top(), c, color=INK, stroke_width=3),
                          Line(c + LEFT * L, c + RIGHT * L, color=SEPIA, stroke_width=6),
                          Dot(c, radius=0.05, color=INK))
        tp = always_redraw(side_prop)
        steps = VGroup(*[note(t, 18, INK) for t in (
            "1. Mount a small hobby motor on a block, propeller blowing upward.",
            "2. Stand it on a kitchen scale and zero it, motor off.",
            "3. Cut two equal propellers from a plastic lid or card:",
            "    one with flat blades, one twisted, steep at the hub, flat at the tip.",
            "4. Switch on, and read the scale: the extra grams are the thrust.",
            "5. Which pushes harder? What if you twist it the wrong way?",
        )]).arrange(DOWN, buff=0.17, aligned_edge=LEFT).move_to(P(2.2, 0.55))
        if steps.width > 8.0:
            steps.scale_to_fit_width(8.0).move_to(P(2.2, 0.55))
        safe = note("Keep fingers and hair clear of the blades, and ask an adult to help with cutting.", 16, RED_INK) \
            .move_to(P(2.2, -1.85))
        line("Try it yourself.", FadeIn(tih), run_time=0.6)
        done()
        line("Mount a small hobby motor and its battery on a block, so its propeller blows straight up.",
             FadeIn(block), FadeIn(motor), FadeIn(tp), FadeIn(steps[0]), run_time=1.0)
        done()
        line("Stand it on a kitchen scale, and zero the scale with the motor off.", FadeIn(sc), FadeIn(disp),
             FadeIn(steps[1]), run_time=1.0)
        done()
        line("Cut two propellers of the same size from a plastic lid, or carve or print them.",
             FadeIn(steps[2]), run_time=0.8)
        done()
        line("Give one flat blades. Twist the other, steep near the hub and almost flat at the tip.",
             FadeIn(steps[3]), run_time=0.8)
        done()
        up_air = VGroup(*[Arrow(motor.get_top() + P(dx, 0.4), motor.get_top() + P(dx, 1.3), buff=0, color=BLUE_INK,
                                stroke_width=3, tip_length=0.12) for dx in (-0.4, 0.0, 0.4)])
        dn = Arrow(block.get_center() + UP * 0.1, block.get_center() + DOWN * 0.5, buff=0, color=RED_INK,
                   stroke_width=5, tip_length=0.16)
        line("Switch on, and read the scale. The extra grams are the thrust.", FadeIn(steps[4]), FadeIn(up_air),
             GrowArrow(dn), tr_.animate.set_value(6.0), reading.animate.set_value(14.0), run_time=rest(2.0),
             rate_func=linear)
        done()
        line("Which one pushes harder? And what happens if you twist a blade the wrong way?", FadeIn(steps[5]),
             tr_.animate.set_value(9.0), run_time=rest(1.5), rate_func=linear)
        done()
        line("Keep fingers and hair clear of the spinning blades, and ask an adult to help with the cutting.",
             FadeIn(safe), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(tih, sc, block, motor, steps, safe, up_air, dn)), FadeOut(tp),
                  FadeOut(disp), run_time=0.8)
        self.remove(tp, disp)

        # ================= ending: back to the puzzle =================
        bdeg.set_value(1.0)
        endp = VGroup(*[section_panel(r, phi_deg(r) + ALPHA, P(x, 1.3), show_lift=True)
                        for r, x in zip(STATIONS, CX)])
        endb = blade_planform(CX, y=-0.15, y_top=0.55)
        endl = VGroup(note("hub", 16, INK).move_to(P(-5.9, 0.35)), note("tip", 16, INK).move_to(P(5.6, 0.35)))
        line("Next time you see a small plane start its engine, look along one propeller blade, from the hub out to "
             "the tip.", FadeIn(endb), FadeIn(endl), run_time=1.0)
        self.play(FadeIn(endp, lag_ratio=0.25), run_time=rest(1.5))
        done()
        line("You will see it turn as it goes, steep near the hub and almost flat at the tip.",
             Indicate(endp, scale_factor=1.02, color=INK), run_time=rest(1.2))
        done()
        line("That twist is the answer to the Wrights' puzzle, carved into the wood.", run_time=0.8)
        done()
        self.play(clear(), endp.animate.set_opacity(0.35), endb.animate.set_opacity(0.35), FadeOut(endl), run_time=0.8)
        self.wait(0.5)
        e1 = serif("The machine moving forward. The air flying backward.", 30, INK).move_to(P(0, -1.2))
        e2 = serif("The blades turning sideways.", 30, INK).next_to(e1, DOWN, buff=0.2)
        line("The machine moving forward. The air flying backward. The blades turning sideways.", FadeIn(e1),
             run_time=1.0)
        self.play(FadeIn(e2), run_time=rest(0.8))
        done()
        self.wait(0.6)
        e3 = serif("Nothing stands still.", 40, INK).move_to(P(0, -1.25))
        line("Nothing stands still.", FadeOut(VGroup(e1, e2)), FadeIn(e3, shift=UP * 0.1), run_time=1.0)
        done()
        self.wait(0.7)
        e4 = serif("But every slice of the blade meets its own wind, just right.", 32, RED_INK) \
            .next_to(e3, DOWN, buff=0.3)
        line("But every slice of the blade meets its own wind, just right.", FadeIn(e4, shift=UP * 0.1),
             endp.animate.set_opacity(1.0), endb.animate.set_opacity(1.0), run_time=rest(2.0))
        done()
        self.wait(1.4)
        self.play(clear(), FadeOut(VGroup(e3, e4, endp, endb)), run_time=1.0)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after David McCullough, The Wright Brothers (2015) · sources in the episode notes", 17),
                     note("facts checked against the Wrights’ Century Magazine article (1908); wright-brothers.org;", 16),
                     note("U.S. Centennial of Flight; National Park Service; Old Dominion University; NASA; FAA; U.S. DOE",
                          16),
                     note("people, machines, engine and test rig stylised · slice angles computed for 30 mph and", 15),
                     note("340 turns a minute · thrust arrows schematic · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


def nested_helices(center_x0, x1, y0, adv, radii, k=0.42, red_index=None, width_fn=None):
    g = VGroup()
    for i, r in enumerate(radii):
        red = (i == red_index)
        g.add(VMobject(stroke_color=RED_INK if red else SEPIA, stroke_width=4 if red else 1.2 + 1.6 * (1 - i / len(radii)),
                       stroke_opacity=0.95 if red else 0.35 + 0.45 * (1 - i / len(radii)))
              .set_points_smoothly(helix_pts(r, center_x0, x1, adv, y0=y0, k=k, n=420)))
    return g


class SpinningWingThumb(Scene):
    """Still: manim -qh -s episodes/I010_spinning_wing.py SpinningWingThumb
    Channel style, artsy and curvy (Style Notes): nested engraved spirals traced by points along one blade as the
    machine flies forward, all with the same advance per turn; the inner ones steep, the tip's spiral flat and red;
    the twisted propeller at their head. Right: a short bold title, a red hook, short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        Y0 = 0.35
        adv = 1.55
        radii = list(np.linspace(0.18, 1.9, 13))
        hel = nested_helices(-5.35, -0.95, Y0, adv, radii, red_index=len(radii) - 1)
        self.add(hel)
        pr = propeller_front(2.0, w=0.42, angle=PI / 2 + 0.35).stretch(0.42, 0).move_to(P(-0.95, Y0))
        self.add(pr)
        self.add(note("every slice of one blade on its own spiral", 20, SEPIA).move_to(P(-3.4, -2.55)))
        self.add(note("the tip: the widest spiral", 20, RED_INK).move_to(P(-3.4, 2.75)))
        title = VGroup(serif("The Wrights’", 84, INK, bold=True), serif("Spinning Wing", 84, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        hook = serif("a wing on a spiral path", 40, RED_INK, bold=True)
        s1 = serif("why every propeller is twisted", 26, INK, italic=True)
        s2 = serif("two bicycle makers worked it out", 26, INK, italic=True)
        s3 = serif("Dayton, Ohio, 1903", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.5)).move_to([3.6, 0.0, 0]).align_to(P(0.95, 0), LEFT)
        self.add(blk)


class SpinningWingShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I010_spinning_wing.py SpinningWingShort"""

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
        top = VGroup(serif("Wilbur and Orville Wright", 20, RED_INK, bold=True),
                     note("Dayton, Ohio · winter 1902", 14, INK)).arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        pa = ValueTracker(0.0)
        prop = always_redraw(lambda: propeller_front(1.3, angle=-pa.get_value() * TAU).move_to(P(0, 1.0)))
        line("In the winter of 1902, Wilbur and Orville Wright needed a propeller for their flying machine.",
             FadeIn(top), FadeIn(prop), pa.animate.set_value(0.4), run_time=1.0, rate_func=linear)
        self.play(pa.animate.set_value(1.2), run_time=rest(0.5), rate_func=linear)
        done()
        line("Ships had used them for about a century, but their makers worked by cut and try.",
             pa.animate.set_value(2.4), run_time=rest(1.5), rate_func=linear)
        done()
        line("So the brothers treated a propeller as a wing, travelling in a spiral course.",
             pa.animate.set_value(3.2), run_time=rest(1.0), rate_func=linear)
        self.play(FadeOut(prop), run_time=0.4)
        self.remove(prop)
        done()
        SCs = 0.42
        adv = advance_per_turn() * SCs
        X0 = -1.45
        Y0 = 1.0
        KS = 0.2
        prog = ValueTracker(0.02)
        r_h, r_t = STATIONS[0] * SCs * 1.6, R_TIP * SCs * 1.6
        hub_tr = always_redraw(lambda: VMobject(stroke_color=INK, stroke_width=3).set_points_smoothly(
            helix_pts(r_h, X0, X0 + prog.get_value() * adv * 1.6, adv * 1.6, y0=Y0, n=160, k=KS)))
        tip_tr = always_redraw(lambda: VMobject(stroke_color=RED_INK, stroke_width=3).set_points_smoothly(
            helix_pts(r_t, X0, X0 + prog.get_value() * adv * 1.6, adv * 1.6, y0=Y0, n=220, k=KS)))
        lh = note("near the hub", 14, INK).move_to(P(-0.9, 2.3))
        lt = note("at the tip", 14, RED_INK).move_to(P(0.9, 2.3))
        line("Follow one point near the hub, and one at the tip, as the machine flies forward.", FadeIn(hub_tr),
             FadeIn(tip_tr), FadeIn(lh), FadeIn(lt), prog.animate.set_value(1.2), run_time=rest(2.0),
             rate_func=linear)
        done()
        line("In each turn, both move forward the same distance, but the tip sweeps a far bigger circle.",
             prog.animate.set_value(1.7), run_time=rest(1.5), rate_func=linear)
        done()
        hub_tr.clear_updaters()
        tip_tr.clear_updaters()
        bh, bt = 2 * PI * STATIONS[0] * SCs, 2 * PI * R_TIP * SCs
        T1 = P(-1.75, 1.5)
        T2 = P(-1.75, 0.2)
        tri_h = Polygon(T1, T1 + P(bh, 0), T1 + P(bh, adv), stroke_color=INK, stroke_width=2.5,
                        fill_color="#d9c9a3", fill_opacity=0.6)
        tri_t = Polygon(T2, T2 + P(bt, 0), T2 + P(bt, adv), stroke_color=RED_INK, stroke_width=2.5,
                        fill_color="#e8c8bd", fill_opacity=0.5)
        line("Unroll one turn of each, and the tip's path is much flatter.", ReplacementTransform(hub_tr, tri_h),
             ReplacementTransform(tip_tr, tri_t), FadeOut(lh), FadeOut(lt), run_time=1.6)
        done()
        ang = VGroup(note(f"hub: about {phi_deg(STATIONS[0]):.0f}°", 15, INK).next_to(tri_h, RIGHT, buff=0.2),
                     note(f"tip: about {phi_deg(R_TIP):.0f}°", 15, RED_INK).next_to(tri_t, DOWN, buff=0.1),
                     note("(30 mph, 340 turns a minute)", 11).next_to(tri_t, DOWN, buff=0.38))
        line("So the air meets every part of the blade at a different angle.", FadeIn(ang), run_time=1.0)
        done()
        self.wait(0.3)
        line("How do you make one blade work with all of them at once?", run_time=0.8)
        done()
        self.wait(0.7)
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("The Wrights’ Spinning Wing", 15, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 1.0)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1), FadeOut(VGroup(tri_h, tri_t, ang)),
             run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)
