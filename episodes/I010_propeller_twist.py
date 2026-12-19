"""I010 Why Every Propeller Is Twisted (A Propeller Is a Spinning Wing), a Science Stories episode
(v2 dark-mode engine, kit/dark_mode.py). Rebuild of the 2026-12-17 parchment draft (episodes/I010_spinning_wing.py)
at the owner's request on 2026-12-19: cold open on the twisted blade, the v2 script style, a new trade-off chapter.

Story after David McCullough, The Wright Brothers (2015), told in our own words. Facts checked against the Wrights'
own article "The Wright Brothers' Aeroplane" (The Century Magazine, September 1908), wright-brothers.org
("Propellers R Us"; "1903 Wright Propellers"), the U.S. Centennial of Flight Commission (WR5), the National Park
Service ("The Wright Flyer"), Old Dominion University's 2003 news release, the FAA Aviation Maintenance Technician
Handbook (Powerplant, ch. 7), the FAA Helicopter Flying Handbook glossary and the U.S. Department of Energy.
Script and sources: episodes/I010_script.md

Every angle shown is computed below from the forward speed and the turning rate (about 30 mph and 340 turns a
minute; the sources give 330 to 350) and checked with asserts. Lift and thrust arrows follow the thin-wing rule with
force growing as the speed squared; their sizes are schematic (labelled). Machines are blueprint drawings, people
stylised silhouettes (labelled).

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I010_propeller_twist.py PropellerTwist
Then:    scripts/finish_video.sh --music default --music-lufs -46 media/videos/I010_propeller_twist/1080p30/PropellerTwist.mp4 out/I010_propeller_twist.mp4
Thumbs:  manim -qh -s episodes/I010_propeller_twist.py PropellerTwistThumb   (and PropellerTwistThumbB)
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I010_propeller_twist.py PropellerTwistShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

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
    "wind turbine": "wˈɪnd tˈɜːbaɪn",
    "read the scale": "ɹˈiːd ðə skˈeɪl",
    "close to the hub": "klˈoʊs tə ðə hˈʌb",
    # audio_qa.py gate: names whose phonemes were checked and are right as the voice says them
    "Dayton": "Dayton", "Ohio": "Ohio", "Orville": "Orville", "Wright": "Wright", "Wrights": "Wrights",
    "December": "December", "Wilbur": "Wilbur", "Charlie Taylor": "Charlie Taylor", "Unroll": "Unroll",
    "Samuel Langley": "Samuel Langley", "Old Dominion University": "Old Dominion University",
    "Virginia": "Virginia", "Robert Ash": "Robert Ash",
})

# ---------------------------------------------------------------- the numbers behind every picture
MPH = 0.44704
V_FWD = 30 * MPH                    # forward speed, about 30 mph (NPS: airspeed 31 mph)
RPM = 340                           # turns a minute (wright-brothers.org: 330; NASA Glenn: about 350)
OMEGA = 2 * PI * RPM / 60
R_TIP = 102 / 2 * 0.0254            # 102 inches tip to tip (wright-brothers.org); 8 ft 6 in (NPS)
STATIONS = [0.25, 0.55, 0.90, R_TIP]
ALPHA = 4.0                         # small working angle of attack, degrees (FAA: about 2 to 4 degrees)
FLAT_BLADE = 24.0                   # one flat setting, right for the tip
SLOW = 12.0                         # mph, a slow speed for the trade-off picture
STALL = 15.0                        # schematic stall angle for the pictures, degrees


def phi_deg(r, v=V_FWD, rpm=RPM):
    """Slant, from the plane of turning, at which the air meets a slice at radius r (metres)."""
    return float(np.degrees(np.arctan2(v, 2 * PI * rpm / 60 * r)))


def design_angle(r):
    """The twisted blade: each slice set ALPHA above the air it meets at the design speed."""
    return phi_deg(r) + ALPHA


def advance_per_turn(v=V_FWD, rpm=RPM):
    return v / (rpm / 60)


for _rpm in (330, 350):              # 'around a hundred miles an hour', 'five or six turns a second'
    assert 95 < 2 * PI * _rpm / 60 * R_TIP / MPH < 110
    assert 5 < _rpm / 60 < 6
assert 3 < (OMEGA * R_TIP) / V_FWD < 3.6                  # 'more than three times the speed of the machine'
assert 55.5 < phi_deg(STATIONS[0]) < 56.5                 # 'about fifty-six degrees'
assert 15.5 < phi_deg(R_TIP) < 16.5                       # 'about sixteen degrees'
assert FLAT_BLADE - phi_deg(STATIONS[0]) < 0              # flat blade: the air strikes the back near the hub
assert FLAT_BLADE - phi_deg(R_TIP) > 0                    # ... and the tip still pushes forward
assert abs(np.degrees(np.arctan2(advance_per_turn(), 2 * PI * R_TIP)) - phi_deg(R_TIP)) < 1e-9
# the trade-off: slow (take-off) -> hub slices far past stall; fast -> the tip stops pushing
assert sum(design_angle(r) - phi_deg(r, v=SLOW * MPH) > STALL for r in STATIONS) >= 2   # 'much of the blade stalls'
assert design_angle(STATIONS[0]) - phi_deg(STATIONS[0], v=SLOW * MPH) > STALL
assert design_angle(R_TIP) - phi_deg(R_TIP, v=50 * MPH) < 0

# blueprint colours (NIGHTLY.md step 5: slate fill, thin cyan outline, hatching)
SLATE = "#3B4252"
HATCH = "#4C566A"


def P(x, y):
    return np.array([x, y, 0.0])


def label(text, size=14, color=FG):
    return caps(text, size, color, spacing=0)


# ---------------------------------------------------------------- blueprint drawings
def hatch_inside(poly_pts, spacing=0.12, color=HATCH, width=0.7):
    """Diagonal hatching clipped (approximately) to a convex-ish outline given as points."""
    pts = np.array(poly_pts)[:, :2]
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    lines = VGroup()
    from matplotlib.path import Path as MPath
    path = MPath(pts)
    for c in np.arange(xmin - (ymax - ymin), xmax, spacing):
        seg = []
        for t in np.linspace(0, 1, 40):
            x = c + t * (ymax - ymin)
            y = ymin + t * (ymax - ymin)
            seg.append((x, y, path.contains_point((x, y))))
        run = [s for s in seg if s[2]]
        if len(run) >= 2:
            lines.add(Line(P(run[0][0], run[0][1]), P(run[-1][0], run[-1][1]), color=color, stroke_width=width))
    return lines


def airfoil(chord=1.0, camber=0.06, thick=0.07):
    xs = np.linspace(0, 1, 36)
    yc = 4 * camber * xs * (1 - xs)
    yt = thick * 2.4 * np.sqrt(np.clip(xs, 0, 1)) * (1 - xs)
    upper = [P(chord * (x - 0.5), chord * (c + t)) for x, c, t in zip(xs, yc, yt)]
    lower = [P(chord * (x - 0.5), chord * (c - t * 0.3)) for x, c, t in zip(xs[::-1], yc[::-1], yt[::-1])]
    m = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.8, fill_color=SLATE, fill_opacity=1)
    m.set_points_as_corners(upper + lower + [upper[0]])
    return m


def blade_front(R=1.6, w=0.26):
    """One propeller blade seen from the front (blueprint): narrow at the hub, widest past the middle."""
    ts = np.linspace(0, 1, 30)
    width = w * (0.35 + 1.1 * np.sin(np.pi * np.clip(ts * 0.85 + 0.1, 0, 1)) ** 0.8)
    up = [P(0.12 + t * (R - 0.12), wi / 2) for t, wi in zip(ts, width)]
    dn = [P(0.12 + t * (R - 0.12), -wi / 2) for t, wi in zip(ts[::-1], width[::-1])]
    return VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=SLATE, fill_opacity=1) \
        .set_points_smoothly(up + dn + [up[0]])


def propeller_front(R=1.6, angle=0.0, w=0.26):
    hub = Circle(radius=max(0.08, 0.1 * R), fill_color=DARK_BG, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                 stroke_width=1.6)
    g = VGroup(blade_front(R, w), blade_front(R, w).rotate(PI, about_point=ORIGIN), hub)
    return g.rotate(angle, about_point=ORIGIN)


def twisted_blade(x0=-5.6, x1=5.2, y0=0.0, chord=1.6, angle_fn=None, n=44, hatch=True,
                  depth=(0.45, -0.55)):
    """Hero picture: one blade lying from hub (left) to tip (right) in a three-quarter view. Each slice's chord lies
    in the plane made by the turning direction (drawn as the oblique `depth` direction) and the shaft direction
    (drawn as screen-up), at the blade angle from the turning direction, so a steep slice stands upright and a flat
    one lies along the diagonal: the twist shows as the slices rotating along the span. Shading follows the angle.
    angle_fn(r in metres) gives the blade angle in degrees at that slice."""
    if angle_fn is None:
        angle_fn = design_angle
    D = P(*depth)
    U = P(0, 1)
    xs = np.linspace(x0, x1, n)
    rs = np.linspace(0.18, R_TIP, n)
    taper = 0.6 + 0.4 * np.sin(np.pi * np.clip(0.15 + 0.8 * (rs - rs[0]) / (rs[-1] - rs[0]), 0, 1)) ** 0.7
    le, te, bs = [], [], []
    for x, r, tp in zip(xs, rs, taper):
        b = np.radians(angle_fn(r))
        cv = chord * tp * (np.cos(b) * D + np.sin(b) * U)
        le.append(P(x, y0) - cv / 2)
        te.append(P(x, y0) + cv / 2)
        bs.append(b)
    quads = VGroup()
    for k in range(n - 1):
        shade = interpolate_color(ManimColor(SLATE), ManimColor("#5E81AC"), float(np.sin((bs[k] + bs[k + 1]) / 2)) * 0.8)
        quads.add(Polygon(le[k], le[k + 1], te[k + 1], te[k], stroke_width=0, fill_color=shade, fill_opacity=1))
    edge_le = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=2).set_points_as_corners(le)
    edge_te = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.2, stroke_opacity=0.7).set_points_as_corners(te)
    ribs = VGroup(*[Line(le[k], te[k], color=FG, stroke_width=1.0, stroke_opacity=0.5)
                    for k in range(0, n, 4)]) if hatch else VGroup()
    tip = Line(le[-1], te[-1], color=STRUCT_ACTIVE, stroke_width=1.6)
    hub = Circle(radius=0.3, fill_color=DARK_BG, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                 stroke_width=1.8).move_to(P(x0 - 0.3, y0))
    g = VGroup(quads, ribs, edge_te, edge_le, tip, hub)
    g.le, g.te, g.xs, g.rs = le, te, xs, rs
    return g


def station_x(r, x0=-5.6, x1=5.2):
    return x0 + (r - 0.18) / (R_TIP - 0.18) * (x1 - x0)


def engine_blueprint():
    block = Rectangle(width=2.2, height=0.9, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                      stroke_width=1.6)
    cyls = VGroup(*[Rectangle(width=0.36, height=0.6, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                              stroke_width=1.2).move_to(P(-0.75 + 0.5 * i, 0.75)) for i in range(4)])
    fins = VGroup(*[Line(P(-0.93 + 0.5 * i, 0.6 + 0.1 * k), P(-0.57 + 0.5 * i, 0.6 + 0.1 * k), color=HATCH,
                         stroke_width=0.8) for i in range(4) for k in range(1, 5)])
    shaft = Line(P(1.1, 0), P(2.3, 0), color=STRUCT_ACTIVE, stroke_width=4)
    return VGroup(block, cyls, fins, shaft)


def ship_blueprint():
    hull = Polygon(P(-2.2, 0.3), P(1.9, 0.3), P(1.6, -0.45), P(-1.4, -0.55), P(-2.0, -0.2),
                   fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE, stroke_width=1.6)
    house = Rectangle(width=0.9, height=0.45, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                      stroke_width=1.2).move_to(P(0.3, 0.55))
    funnel = Rectangle(width=0.22, height=0.55, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                       stroke_width=1.2).move_to(P(0.3, 1.05))
    water = VGroup(*[ArcBetweenPoints(P(x, -0.25), P(x + 0.5, -0.25), angle=-0.8, color=STRUCT_DIM, stroke_width=1.2)
                     for x in np.arange(-3.0, 3.0, 0.5)])
    screw = VGroup(Ellipse(width=0.14, height=0.5, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                           stroke_width=1.2),
                   Line(P(0, 0), P(0.35, 0), color=STRUCT_ACTIVE, stroke_width=2)).move_to(P(-1.7, -0.45))
    return VGroup(water, hull, house, funnel, screw)


def wood_screw(turns, advance, x0=-3.4, y=0.0, L=3.0, rad=0.28, pitch=0.42):
    """Side view of a screw turned `turns` times that has moved `advance` pitches forward."""
    tip_x = x0 + L + advance * pitch
    shaft = Polygon(P(tip_x - L, y + rad), P(tip_x - 0.35, y + rad), P(tip_x, y), P(tip_x - 0.35, y - rad),
                    P(tip_x - L, y - rad), fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                    stroke_width=1.6)
    head = Rectangle(width=0.22, height=0.9, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                     stroke_width=1.6).move_to(P(tip_x - L - 0.11, y))
    g = VGroup(shaft, head)
    ph = (turns % 1.0) * pitch
    for x in np.arange(tip_x - L + 0.1 + ph, tip_x - 0.35, pitch):
        g.add(Line(P(x, y - rad), P(x + pitch * 0.5, y + rad), color=FG, stroke_width=1.2))
    return g


def flyer_side(scale=1.0, with_prop=True):
    """The Wrights' machine from the side, as a blueprint: two wings, the elevator in front, the rudder behind,
    a propeller behind the wings, the pilot lying on the lower wing. Schematic."""
    c = STRUCT_ACTIVE
    w_top = Line(P(-0.9, 0.42), P(0.9, 0.42), color=c, stroke_width=3)
    w_bot = Line(P(-0.9, -0.12), P(0.9, -0.12), color=c, stroke_width=3)
    struts = VGroup(*[Line(P(x, -0.12), P(x, 0.42), color=STRUCT_DIM, stroke_width=1.3) for x in (-0.6, 0.0, 0.6)])
    booms = VGroup(Line(P(-0.9, 0.0), P(-2.1, 0.1), color=STRUCT_DIM, stroke_width=1.3),
                   Line(P(0.9, 0.0), P(1.9, 0.1), color=STRUCT_DIM, stroke_width=1.3))
    elev = VGroup(Line(P(-2.35, 0.25), P(-1.85, 0.25), color=c, stroke_width=2.4),
                  Line(P(-2.35, 0.0), P(-1.85, 0.0), color=c, stroke_width=2.4))
    rud = VGroup(Line(P(1.85, -0.15), P(1.85, 0.45), color=c, stroke_width=2.4),
                 Line(P(2.05, -0.15), P(2.05, 0.45), color=c, stroke_width=2.4))
    pilot = Ellipse(width=0.5, height=0.14, fill_color=SLATE, fill_opacity=1, stroke_color=c,
                    stroke_width=1).move_to(P(-0.1, -0.02))
    skid = Line(P(-1.2, -0.3), P(0.8, -0.3), color=STRUCT_DIM, stroke_width=1.6)
    g = VGroup(w_top, w_bot, struts, booms, elev, rud, pilot, skid)
    if with_prop:
        g.add(Ellipse(width=0.12, height=0.9, stroke_color=c, stroke_width=1.6, fill_color=SLATE,
                      fill_opacity=1).move_to(P(1.05, 0.15)))
    return g.scale(scale)


def helix_pts(r, x0, x1, adv, k=0.2, y0=0.0, n=260, phase=0.0):
    """A helix about a horizontal axis (forward = +x), in a slightly oblique view (screen units)."""
    xs = np.linspace(x0, x1, n)
    th = phase + 2 * PI * (xs - x0) / adv
    return [P(x - k * r * np.sin(t), y0 + r * np.cos(t)) for x, t in zip(xs, th)]


# ---------------------------------------------------------------- one slice of the blade, seen end-on
K_ARROW = 0.036          # screen units per (m/s)
K_LIFT = 0.0009          # schematic: screen units per (lift coefficient x speed squared)


def section_panel(r, blade_deg, center, v=V_FWD, chord=0.8, show_motion=True, show_lift=True):
    """The slice at radius r: its turning speed (left), the forward speed (up), the air it meets (from upper left,
    glowing cyan), the section set at blade_deg to the plane of turning, and its lift: emerald when it pushes the
    machine forward, coral when it pushes backward or the slice is stalled. Lift size schematic."""
    u = OMEGA * r
    phi = np.radians(phi_deg(r, v=v))
    beta = np.radians(blade_deg)
    alpha = blade_deg - phi_deg(r, v=v)
    c = center
    g = VGroup()
    g.add(DashedLine(c + P(-1.35, 0), c + P(1.35, 0), color=STRUCT_DIM, stroke_width=1, dash_length=0.08))
    g.add(airfoil(chord).rotate(-beta).move_to(c))
    le = c + P(-chord / 2 * np.cos(beta), chord / 2 * np.sin(beta))
    wv = P(u, -v) * K_ARROW
    g.add(glow(Arrow(le - wv, le, buff=0, color=STRUCT_ACTIVE, stroke_width=3, tip_length=0.14,
                     max_tip_length_to_length_ratio=0.25), STRUCT_ACTIVE))
    if show_motion:
        g.add(Arrow(c + P(0, -0.55), c + P(-u * K_ARROW, -0.55), buff=0, color=FG, stroke_width=2.2,
                    tip_length=0.11, max_tip_length_to_length_ratio=0.3),
              Arrow(c + P(1.05, -0.55), c + P(1.05, -0.55 + v * K_ARROW), buff=0, color=FG, stroke_width=2.2,
                    tip_length=0.11, max_tip_length_to_length_ratio=0.3))
    stalled = abs(alpha) > STALL
    if show_lift:
        a = np.clip(alpha, -10, 10) * (0.45 if stalled else 1.0)
        mag = float(np.clip(K_LIFT * 2 * PI * np.radians(a) * (u ** 2 + v ** 2), -1.5, 1.5))   # keep clear of labels
        d = P(np.sin(phi), np.cos(phi))
        col = EMERALD if (mag > 0 and not stalled) else CORAL
        if abs(mag) > 0.05:
            g.add(glow(Arrow(c, c + d * mag, buff=0, color=col, stroke_width=4, tip_length=0.15,
                             max_tip_length_to_length_ratio=0.3), col))
        if stalled:
            g.add(label("stalled", 12, CORAL).move_to(c + P(0.0, -0.85)))
    g.alpha = alpha
    return g


def thrust_of(r, blade_deg, v=V_FWD):
    """Forward part of one slice's lift (schematic units, same rule as the arrows)."""
    u = OMEGA * r
    alpha = blade_deg - phi_deg(r, v=v)
    a = np.clip(alpha, -10, 10) * (0.45 if abs(alpha) > STALL else 1.0)
    return K_LIFT * 2 * PI * np.radians(a) * (u ** 2 + v ** 2) * np.cos(np.radians(phi_deg(r, v=v)))


assert thrust_of(STATIONS[0], FLAT_BLADE) < 0 < thrust_of(R_TIP, FLAT_BLADE)
assert thrust_of(R_TIP, design_angle(R_TIP)) > 5 * thrust_of(STATIONS[0], design_angle(STATIONS[0]))

PANEL_X = [-4.9, -1.65, 1.65, 4.9]


def quote_card(lines, source, width=11.6):
    body = VGroup(*[Text(l, font=DARK_SERIF, font_size=24, color=FG, slant=ITALIC) for l in lines]) \
        .arrange(DOWN, buff=0.1)
    if body.width > width:
        body.scale_to_fit_width(width)
    src = tag(source, 13)
    g = VGroup(body, src).arrange(DOWN, buff=0.18)
    rule = Line(LEFT, RIGHT, color=STRUCT_DIM, stroke_width=1).match_width(g).next_to(g, UP, buff=0.2)
    return VGroup(rule, g)


# ---------------------------------------------------------------- the episode
class PropellerTwist(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Twist", "No Theory", "A Spinning Wing", "Every Slice", "The Trade-off", "Carved by Hand",
                "Today"]
    LONG_GAP = 2.5           # tuned to bring the paced rate into 135-145 WPM (NIGHTLY.md 4b)

    def say(self, text, gap=None):
        super().say(text, gap=self.LONG_GAP if gap is None else gap)

    def construct(self):
        self.dark_setup()
        self.cold_open()
        self.no_theory()
        self.spinning_wing()
        self.every_slice()
        self.trade_off()
        self.carved()
        self.today()

    # 0 ---------------------------------------------------------------- the twist
    def cold_open(self):
        self.chapter(0)
        flat = twisted_blade(y0=0.3, angle_fn=lambda r: 2.0)
        blade = twisted_blade(y0=0.3)
        self.say("Look closely at the propeller on a small plane, and you'll notice something odd. The blade isn't "
                 "flat. It twists, steep near the hub and almost flat at the tip.", gap=0.3)
        self.play(FadeIn(flat), run_time=1.2)
        self.cue("Look closely at the propeller on a small plane, and you'll notice something odd. The blade isn't "
                 "flat.")
        self.play(Transform(flat, blade), run_time=2.2)
        hub_l = label("hub", 14, FG).move_to(P(-5.95, -1.35))
        tip_l = label("tip", 14, FG).move_to(P(5.2, -1.35))
        sec = VGroup()
        for r in (STATIONS[0], R_TIP):
            x = station_x(r)
            a = design_angle(r)
            s = airfoil(0.9).rotate(-np.radians(a)).move_to(P(x, 2.35))
            sec.add(VGroup(DashedLine(P(x, 1.0), P(x, 1.9), color=STRUCT_DIM, stroke_width=1, dash_length=0.06),
                           s, MathTex(rf"{a:.0f}^\circ", font_size=30, color=FG).next_to(s, RIGHT, buff=0.25)))
        sec[1][2].set_color(GOLD)
        note = tag("blade angle at each slice: our calculation for the Wrights' 1903 propeller", 12) \
            .move_to(P(0, -2.2))
        self.fill(FadeIn(hub_l), FadeIn(tip_l), LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in sec],
                                                              lag_ratio=0.4), FadeIn(note))
        self.say("A flat blade would be simpler to make. So why does every propeller carry this twist?")
        self.fill(Indicate(flat, color=STRUCT_ACTIVE, scale_factor=1.02))
        self.beat()
        self.hero = VGroup(flat, hub_l, tip_l, sec, note)

        self.say("In the winter of 1902, two bicycle makers from Dayton, Ohio, needed the answer. Wilbur and "
                 "Orville Wright had a glider that flew, and now they wanted to give it an engine.")
        wil = dark_silhouette(0.55).move_to(P(-4.9, 0.4))
        orv = dark_silhouette(0.55).move_to(P(-3.1, 0.4))
        names = VGroup(label("Wilbur", 14).next_to(wil, DOWN, buff=0.15),
                       label("Orville", 14).next_to(orv, DOWN, buff=0.15))
        stag = tag("silhouettes stylised, not likenesses", 11).move_to(P(-4.0, -1.55))
        place = VGroup(label("Dayton, Ohio", 18), MathTex(r"1902", font_size=34, color=FG)) \
            .arrange(DOWN, buff=0.1).move_to(P(-4.0, 2.6))
        glider = flyer_side(1.15, with_prop=False).move_to(P(2.6, 0.6))
        g_l = tag("their 1902 glider, side view, schematic", 12).next_to(glider, DOWN, buff=0.35)
        self.play(FadeOut(self.hero, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(place), Create(wil), Create(orv), FadeIn(names), FadeIn(stag), run_time=1.4)
        self.fill(FadeIn(glider, shift=RIGHT * 0.3), FadeIn(g_l))

        self.say("They expected the propeller to be the easy part. Ships had used screw propellers for about a "
                 "century, so surely the theory was written down somewhere.")
        sh = ship_blueprint().scale(0.9).move_to(P(2.6, -0.2))
        self.play(FadeOut(VGroup(glider, g_l)), run_time=0.5)
        self.play(FadeIn(sh, shift=RIGHT * 0.3), run_time=0.9)
        self.fill(sh[1:].animate.shift(RIGHT * 0.5), rate_func=linear)
        self.beat()

        q = quote_card(["“the marine engineers possessed only empirical formulas, and the exact action of the",
                        "screw-propeller, after a century of use, was still very obscure.”"],
                       "the Wrights, The Century Magazine, September 1908").move_to(P(0, -2.1))
        self.say("It wasn't, at least not in any form they could use. In their own words, the marine engineers had "
                 "only empirical formulas, rules of thumb.")
        self.play(FadeIn(q, shift=UP * 0.15), run_time=1.0)
        self.hold(q)
        self.section_pause()
        self.play(FadeOut(VGroup(place, wil, orv, names, stag, sh, q)), run_time=0.8)

    # 1 ---------------------------------------------------------------- no theory
    def no_theory(self):
        self.chapter(1)
        props = VGroup(*[propeller_front(0.7, angle=a).move_to(P(-4.0 + 2.6 * i, 1.4))
                         for i, a in enumerate((0.3, 0.9, 1.6))])
        loop = VGroup(label("build", 16), label("test", 16), label("change", 16), label("try again", 16)) \
            .arrange(RIGHT, buff=0.75).move_to(P(-1.4, 0.0))
        arrs = VGroup(*[Arrow(loop[i].get_right(), loop[i + 1].get_left(), buff=0.12, color=STRUCT_DIM,
                              stroke_width=2, tip_length=0.12) for i in range(3)])
        self.say("Ships' propellers were found by cut and try. Build one, test it, change it, and try again.")
        self.play(LaggedStart(*[FadeIn(p) for p in props], lag_ratio=0.35), run_time=1.4)
        self.fill(LaggedStart(*[FadeIn(m) for m in (loop[0], arrs[0], loop[1], arrs[1], loop[2], arrs[2], loop[3])],
                              lag_ratio=0.3))

        crosses = VGroup(*[VGroup(Line(P(-0.35, -0.35), P(0.35, 0.35)), Line(P(-0.35, 0.35), P(0.35, -0.35)))
                           .set_stroke(CORAL, 4).move_to(props[i]) for i in range(2)])
        letters = VGroup(*[Rectangle(width=0.44, height=0.28, stroke_color=STRUCT_DIM, stroke_width=1.2)
                           for _ in range(10)]).arrange_in_grid(2, 5, buff=0.14).move_to(P(3.9, -1.7))
        let_l = tag("December 1902: letters to ten engine makers", 12).next_to(letters, DOWN, buff=0.12)
        eng = engine_blueprint().scale(0.75).move_to(P(-3.3, -1.7))
        eng_l = tag("their own engine, schematic", 12).next_to(eng, DOWN, buff=0.12)
        self.say("The Wrights couldn't work that way. In December, Wilbur wrote to ten engine makers for a light "
                 "motor, and in the end they built their own, with their mechanic, Charlie Taylor.")
        self.play(Create(crosses[0]), Create(crosses[1]), props[2].animate.set_opacity(0.35), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(l) for l in letters], lag_ratio=0.1), FadeIn(let_l), run_time=1.2)
        self.fill(FadeIn(eng, shift=UP * 0.1), FadeIn(eng_l))

        self.say("With so little power to spare, a poor propeller would simply mean no flight. So they set out to "
                 "design it on paper, from calculation alone.")
        calc = quote_card(["“…such a thorough understanding of the theory of its reactions as would enable",
                           "us to design them from calculation alone.”"],
                          "the Wrights, The Century Magazine, 1908").move_to(P(0, -2.0))
        self.play(FadeOut(VGroup(props, crosses, loop, arrs, letters, let_l, eng, eng_l)), run_time=0.7)
        self.fill(FadeIn(calc, shift=UP * 0.1))
        self.beat()

        # the puzzle: nothing standing still
        fly = flyer_side(1.25).move_to(P(-0.6, 1.0))
        fx = ValueTracker(0.0)
        fly.add_updater(lambda m: m.move_to(P(-0.6 + fx.get_value(), 1.0)))
        rng = np.random.default_rng(1903)
        st_pos = [P(rng.uniform(-6, 6), rng.uniform(0.1, 2.9)) for _ in range(16)]
        st_t = ValueTracker(0.0)
        streaks = VGroup(*[Line(P(0, 0), P(0.6, 0), color=STRUCT_ACTIVE, stroke_width=1.4, stroke_opacity=0.55)
                           for _ in st_pos])

        def place_streaks(m):
            for s, p0 in zip(m, st_pos):
                x = (p0[0] - 2.2 * st_t.get_value() + 6) % 12 - 6
                s.put_start_and_end_on(P(x, p0[1]), P(x + 0.6, p0[1]))
        streaks.add_updater(place_streaks)
        pr = ValueTracker(0.0)
        pf = always_redraw(lambda: propeller_front(0.8, angle=-pr.get_value() * TAU).move_to(P(5.0, 2.3)))
        fwd = glow(Arrow(P(-2.4, -0.3), P(-0.8, -0.3), buff=0, color=FG, stroke_width=4), FG)
        l1 = label("the machine moves forward", 13).next_to(fwd, DOWN, buff=0.1)
        l2 = label("the air streams backward", 13, STRUCT_ACTIVE).move_to(P(3.4, -0.4))
        l3 = label("the blades whirl sideways", 13).move_to(P(5.0, 3.3))
        self.say("And the moment they tried, the problem slipped through their fingers. The machine moves forward, "
                 "the air streams backward, and the blades whirl sideways.")
        self.play(FadeOut(calc), FadeIn(fly), run_time=0.8)
        self.cue("And the moment they tried, the problem slipped through their fingers.")
        self.play(FadeIn(fwd, shift=RIGHT * 0.3), FadeIn(l1), fx.animate.set_value(0.6), run_time=1.3)
        self.play(FadeIn(streaks), FadeIn(l2), st_t.animate.set_value(1.4), run_time=1.3, rate_func=linear)
        self.fill(FadeIn(pf), FadeIn(l3), st_t.animate.set_value(3.0), pr.animate.set_value(2.0), rate_func=linear)
        nss = quote_card(["“With the machine moving forward, the air flying backward, the propellers turning",
                          "sidewise, and nothing standing still…”"],
                         "the Wrights, The Century Magazine, 1908").move_to(P(0, -2.1))
        self.say("In their words, there was nothing standing still. So where do you even start?")
        self.fill(FadeIn(nss, shift=UP * 0.1), st_t.animate.set_value(5.0), pr.animate.set_value(4.0),
                  rate_func=linear)
        self.play(st_t.animate.set_value(5.6), pr.animate.set_value(4.6), run_time=0.6, rate_func=linear)
        streaks.clear_updaters()
        fly.clear_updaters()
        self.beat()

        # the obvious answer: a screw
        tw = ValueTracker(0.0)
        adv = ValueTracker(0.0)
        wood = VGroup(Rectangle(width=3.6, height=1.6, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_DIM,
                                stroke_width=1.4),
                      *[Line(P(-1.7, y), P(1.7, y), color=HATCH, stroke_width=0.8) for y in np.linspace(-0.6, 0.6, 7)]) \
            .move_to(P(1.6, 0.8))
        scr = always_redraw(lambda: wood_screw(tw.get_value(), adv.get_value(), y=0.8))
        self.say("The obvious picture is right there in the name. A screw propeller should bore through the air the "
                 "way a screw bores through wood, one thread forward with every turn.")
        self.play(FadeOut(VGroup(fly, streaks, fwd, l1, l2, l3, nss)), FadeOut(pf), run_time=0.8)
        self.remove(pf)
        self.play(FadeIn(wood), FadeIn(scr), run_time=0.8)
        one = label("one turn: one thread forward", 14, FG).move_to(P(-1.6, -0.5))
        self.fill(tw.animate.set_value(2.0), adv.animate.set_value(2.0), FadeIn(one), rate_func=linear)
        mark = DashedLine(P(-0.4 + 4 * 0.42, 1.4), P(-0.4 + 4 * 0.42, 0.2), color=FG, stroke_width=1.5)
        mark_l = label("where a screw in wood would be", 12).next_to(mark, UP, buff=0.1)
        slip = label("in air it falls short: slip", 14, CORAL).move_to(P(-1.2, -0.5))
        self.say("But air isn't wood. It gives way, so a propeller always slips back through the air it pushes. And "
                 "a screw tells you nothing about how hard the blade pushes, or how much power it eats.")
        self.play(FadeOut(wood), FadeOut(one), run_time=0.6)
        self.play(tw.animate.set_value(4.0), adv.animate.set_value(3.2), FadeIn(mark), FadeIn(mark_l), FadeIn(slip),
                  run_time=2.6, rate_func=linear)
        self.fill(Indicate(slip, color=CORAL, scale_factor=1.08))
        self.section_pause()
        self.play(FadeOut(VGroup(mark, mark_l, slip)), FadeOut(scr), run_time=0.6)
        self.remove(scr)

    # 2 ---------------------------------------------------------------- a spinning wing
    def spinning_wing(self):
        self.chapter(2)
        big = VGroup(Text("“…screw propellers are simply wings", font=DARK_SERIF, font_size=40, color=FG),
                     Text("traveling in a spiral course.”", font=DARK_SERIF, font_size=40, color=FG)) \
            .arrange(DOWN, buff=0.15)
        ul = Line(big[1].get_corner(DL), big[1].get_corner(DR), color=GOLD, stroke_width=2.5).shift(DOWN * 0.15)
        src = tag("the Wrights, The Century Magazine, 1908", 13).next_to(ul, DOWN, buff=0.25)
        card = VGroup(big, ul, src).move_to(P(0, 0.8))
        self.say("The brothers' answer was this. A propeller is simply a wing, travelling in a spiral course.")
        self.play(FadeIn(big, shift=UP * 0.15), run_time=1.0)
        self.fill(Create(ul), FadeIn(src))
        self.beat()
        tun = tag("they had measured wing shapes in their own wind tunnel in 1901", 13).move_to(P(0, -1.2))
        self.say("And wings were something they knew. In 1901, they'd measured wing shapes in a wind tunnel they "
                 "built in their bicycle shop.")
        self.fill(FadeIn(tun))
        self.play(FadeOut(VGroup(card, tun)), run_time=0.7)

        # toy model: one piece of wing
        aoa = ValueTracker(2.0)
        WC = P(-1.2, 0.5)

        def wing_view():
            a = aoa.get_value()
            w = airfoil(2.6).rotate(-np.radians(a), about_point=ORIGIN).move_to(WC)
            air = VGroup(*[Arrow(WC + P(-3.4, y), WC + P(-1.9, y), buff=0, color=STRUCT_ACTIVE, stroke_width=2.2,
                                 tip_length=0.12) for y in (-0.5, 0.0, 0.5)])
            stalled = a > STALL
            cl = 2 * PI * np.radians(min(a, STALL) + 2) * (0.5 if stalled else 1.0)
            col = CORAL if stalled else EMERALD
            lift = glow(Arrow(WC, WC + UP * cl * 1.2, buff=0, color=col, stroke_width=5, tip_length=0.2,
                              max_tip_length_to_length_ratio=0.3), col)
            num = MathTex(rf"{a:.0f}^\circ", font_size=34, color=FG).move_to(WC + P(0, -1.0))
            g = VGroup(w, air, lift, num)
            if stalled:
                eddies = VGroup(*[Arc(radius=0.16, start_angle=0, angle=1.6 * PI, color=CORAL, stroke_width=1.6)
                                  .move_to(WC + P(0.5 + 0.4 * i, 0.35 + 0.05 * i)) for i in range(3)])
                g.add(eddies)
            return g
        wv = always_redraw(wing_view)
        k1 = label("angle of attack", 13, FAINT).move_to(WC + P(0, -1.5))
        k2 = tag("lift size from the thin-wing rule, schematic", 12).move_to(P(0, -2.4))
        self.say("Let's start with one small piece of wing. Air meets it at a slight angle, called the angle of "
                 "attack, and the wing feels a push across the stream. That push is lift.")
        self.play(FadeIn(wv), FadeIn(k1), FadeIn(k2), run_time=1.0)
        self.fill(aoa.animate.set_value(6.0))
        stall_l = label("stall", 18, CORAL).move_to(P(3.2, 1.6))
        self.say("Tilt it a little more, and the lift grows. But tilt it too far, and the smooth flow breaks away "
                 "from the top. The wing stalls.")
        self.play(aoa.animate.set_value(12.0), run_time=2.2)
        self.fill(aoa.animate.set_value(19.0), FadeIn(stall_l))
        self.beat()
        self.play(aoa.animate.set_value(5.0), FadeOut(stall_l), run_time=1.0)

        # stand it on its end
        pa = ValueTracker(0.0)
        front = always_redraw(lambda: propeller_front(1.5, angle=-pa.get_value() * TAU).move_to(P(-3.3, 0.5)))
        front_l = label("seen from behind", 12, FAINT).move_to(P(-3.3, -1.35))
        side = VGroup(Line(P(1.5, 0.5), P(4.6, 0.5), color=STRUCT_ACTIVE, stroke_width=4),
                      Ellipse(width=0.2, height=3.0, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=SLATE,
                              fill_opacity=1).move_to(P(2.4, 0.5)))
        side_l = label("seen from the side", 12, FAINT).move_to(P(3.0, -1.35))
        thrust = glow(Arrow(P(2.4, 0.5), P(0.5, 0.5), buff=0, color=EMERALD, stroke_width=6, tip_length=0.24),
                      EMERALD)
        thr_l = label("thrust", 16, EMERALD).next_to(thrust, UP, buff=0.15)
        self.say("Now stand that wing on its end, and swing it around a shaft. Its lift now points forward, along "
                 "the shaft. That forward lift is thrust.")
        self.play(FadeOut(VGroup(k1, k2)), FadeOut(wv), FadeIn(front), FadeIn(front_l), run_time=0.9)
        self.remove(wv)
        self.play(pa.animate.set_value(1.0), run_time=1.6, rate_func=linear)
        self.play(FadeIn(side), FadeIn(side_l), pa.animate.set_value(1.8), run_time=1.2, rate_func=linear)
        self.fill(GrowArrow(thrust[2]), FadeIn(thrust[:2]), FadeIn(thr_l), pa.animate.set_value(3.2),
                  rate_func=linear)
        self.say("But a spinning wing has a problem. It's one that a glider's wing never meets.")
        self.fill(pa.animate.set_value(4.4), rate_func=linear)
        self.section_pause()
        self.play(FadeOut(VGroup(front_l, side, side_l, thrust, thr_l)), FadeOut(front), run_time=0.7)
        self.remove(front)

    # 3 ---------------------------------------------------------------- every slice
    def every_slice(self):
        self.chapter(3)
        SCH = 1.0
        advh = advance_per_turn() * SCH
        X0, Y0 = -5.3, 1.0
        r_hub, r_tip = STATIONS[0] * SCH, R_TIP * SCH
        prog = ValueTracker(0.02)

        def bp(r):
            x = X0 + prog.get_value() * advh
            t = prog.get_value() * TAU
            return P(x - 0.2 * r * np.sin(t), Y0 + r * np.cos(t))
        hub_tr = always_redraw(lambda: VMobject(stroke_color=FG, stroke_width=2.5).set_points_smoothly(
            helix_pts(r_hub, X0, X0 + prog.get_value() * advh, advh, y0=Y0, n=160)))
        tip_tr = always_redraw(lambda: glow(VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=2.5).set_points_smoothly(
            helix_pts(r_tip, X0, X0 + prog.get_value() * advh, advh, y0=Y0, n=220)), STRUCT_ACTIVE))
        bladeline = always_redraw(lambda: VGroup(
            Line(bp(r_tip), 2 * bp(0) - bp(r_tip), color=STRUCT_DIM, stroke_width=6),
            glow_dot(bp(r_hub), FG, 0.07), glow_dot(bp(r_tip), STRUCT_ACTIVE, 0.08)))
        axis = DashedLine(P(X0 - 0.2, Y0), P(X0 + 2.6 * advh + 0.5, Y0), color=STRUCT_DIM, stroke_width=1)
        hl = label("a slice near the hub", 13, FG).move_to(P(-3.0, 3.05))
        tl = label("a slice near the tip", 13, STRUCT_ACTIVE).move_to(P(0.4, 3.05))
        note = tag("paths of two points on one blade: oblique view, to scale for 30 mph and 340 turns a minute", 12) \
            .move_to(P(0, -1.45))
        self.say("Follow two small slices of one blade, one close to the hub and one near the tip. As the propeller "
                 "turns, each goes round its circle, while the whole machine carries them forward at about thirty "
                 "miles an hour.")
        self.play(FadeIn(axis), FadeIn(bladeline), FadeIn(hl), FadeIn(tl), run_time=0.9)
        self.add(hub_tr, tip_tr)
        self.fill(prog.animate.set_value(1.6), FadeIn(note), rate_func=linear)
        self.say("So each slice travels a spiral, just as the brothers said. But they aren't the same spiral.")
        self.fill(prog.animate.set_value(2.6), rate_func=linear)
        self.beat()
        hub_tr.clear_updaters()
        tip_tr.clear_updaters()

        SC = 0.62
        adv = advance_per_turn() * SC
        TB, TB2 = P(-5.9, -1.0), P(-3.6, -1.0)
        bh, bt = 2 * PI * STATIONS[0] * SC, 2 * PI * R_TIP * SC
        tri_h = Polygon(TB, TB + P(bh, 0), TB + P(bh, adv), stroke_color=FG, stroke_width=2.5, fill_color=SLATE,
                        fill_opacity=0.6)
        tri_t = Polygon(TB2, TB2 + P(bt, 0), TB2 + P(bt, adv), stroke_color=STRUCT_ACTIVE, stroke_width=2.5,
                        fill_color=SLATE, fill_opacity=0.6)
        fwd_l = label("forward in one turn", 12).next_to(tri_t, RIGHT, buff=0.15).align_to(tri_t, UP)
        c1 = label("hub: a small circle", 12).next_to(tri_h, DOWN, buff=0.15).shift(RIGHT * 0.3)
        c2 = label("tip: a big circle, same time", 12, STRUCT_ACTIVE).next_to(tri_t, DOWN, buff=0.15)
        self.say("Unroll one turn of each, and it becomes a simple slope. Both slices move forward the same "
                 "distance, but the tip sweeps a far bigger circle in the same time.")
        self.play(FadeOut(VGroup(axis, hl, tl, note)), FadeOut(bladeline), ReplacementTransform(hub_tr, tri_h),
                  ReplacementTransform(tip_tr, tri_t), run_time=1.8)
        self.remove(bladeline)
        self.fill(FadeIn(fwd_l), FadeIn(c1), FadeIn(c2))
        tipmph = OMEGA * R_TIP / MPH
        spd = VGroup(MathTex(r"\text{tip} \approx " + f"{tipmph:.0f}" + r"\ \text{mph}", font_size=36,
                             color=STRUCT_ACTIVE),
                     MathTex(r"\text{machine} \approx 30\ \text{mph}", font_size=30, color=FG),
                     tag("5 to 6 turns a second (330 to 350 a minute in the sources)", 12)) \
            .arrange(DOWN, buff=0.15).move_to(P(3.6, 2.5))
        self.say("At five or six turns a second, the tip of a Wright propeller moves at around a hundred miles an "
                 "hour. That's more than three times the speed of the machine itself.")
        self.fill(FadeIn(spd, shift=DOWN * 0.1))
        a_h = Arc(radius=0.4, start_angle=0, angle=np.radians(phi_deg(STATIONS[0])), arc_center=TB, color=FG,
                  stroke_width=3)
        a_t = Arc(radius=1.0, start_angle=0, angle=np.radians(phi_deg(R_TIP)), arc_center=TB2, color=GOLD,
                  stroke_width=3)
        ah = MathTex(rf"{phi_deg(STATIONS[0]):.0f}^\circ", font_size=34, color=FG).move_to(TB + P(-0.45, 0.45))
        at = MathTex(rf"{phi_deg(R_TIP):.0f}^\circ", font_size=34, color=GOLD).move_to(TB2 + P(1.4, 0.2))
        self.say("So near the hub, the air arrives steeply, about fifty-six degrees off the plane the blade turns "
                 "in. At the tip, it arrives almost side-on, at about sixteen degrees.")
        self.play(Create(a_h), FadeIn(ah), run_time=1.0)
        self.cue("So near the hub, the air arrives steeply, about fifty-six degrees off the plane the blade turns in.")
        self.fill(Create(a_t), FadeIn(at))
        self.beat()
        self.play(FadeOut(VGroup(tri_h, tri_t, fwd_l, c1, c2, spd, a_h, a_t, ah, at)), run_time=0.8)

        # flat versus twisted, slice by slice
        twist = ValueTracker(0.0)

        def angle_now(r):
            return (1 - twist.get_value()) * FLAT_BLADE + twist.get_value() * design_angle(r)
        panels = always_redraw(lambda: VGroup(*[section_panel(r, angle_now(r), P(x, 0.55))
                                                 for r, x in zip(STATIONS, PANEL_X)]))
        rib = always_redraw(lambda: twisted_blade(y0=-1.05, chord=0.75, angle_fn=angle_now, hatch=False)
                            .scale(0.92, about_point=P(0, -1.05)))
        heads = VGroup(label("near the hub", 13).move_to(P(PANEL_X[0], 2.6)),
                       label("at the tip", 13).move_to(P(PANEL_X[3], 2.6)),
                       Arrow(P(-3.8, 2.6), P(3.8, 2.6), buff=0, color=STRUCT_DIM, stroke_width=1.6, tip_length=0.12))
        key = VGroup(label("cyan: the air each slice meets", 11, STRUCT_ACTIVE),
                     label("emerald: lift that pushes forward", 11, EMERALD),
                     label("coral: pushing backward", 11, CORAL)).arrange(RIGHT, buff=0.45).move_to(P(0, -2.15))
        ktag = tag("slices seen end-on; lift sizes schematic (thin-wing rule)", 11).next_to(key, DOWN, buff=0.1)
        self.say("Now give the whole blade one flat setting, right for the tip. Near the hub, the air strikes the "
                 "back of the blade, and that part pushes the wrong way.")
        self.play(FadeIn(heads), FadeIn(panels), FadeIn(rib), FadeIn(key), FadeIn(ktag), run_time=1.2)
        wrong = label("near the hub, the air strikes the back", 13, CORAL).move_to(P(-3.3, 1.85))
        self.fill(FadeIn(wrong))
        self.say("The fix is to twist the blade, so every slice meets its own wind at the same small angle. Steep "
                 "near the hub, almost flat at the tip. That's the twist you saw at the start.")
        self.play(FadeOut(wrong), run_time=0.4)
        self.play(twist.animate.set_value(1.0), run_time=3.2)
        same = MathTex(r"\text{every slice: about } 4^\circ \text{ to its own wind}", font_size=28, color=GOLD) \
            .move_to(P(0, 1.9))
        self.fill(FadeIn(same))
        self.beat()

        # add up the slices
        panels.clear_updaters()
        rib.clear_updaters()
        ys = [thrust_of(r, design_angle(r)) for r in STATIONS]
        bars = VGroup()
        y_acc = -1.85
        for i, yv in enumerate(ys):
            bars.add(Rectangle(width=0.45, height=yv, fill_color=EMERALD, fill_opacity=0.3 + 0.15 * i,
                               stroke_color=EMERALD, stroke_width=1.2).move_to(P(6.2, y_acc + yv / 2)))
            y_acc += yv
        bars_l = label("thrust", 13, EMERALD).next_to(bars, UP, buff=0.12)
        self.say("Each slice is a little wing, with its own speed and its own wind. Add up their forward pushes, and "
                 "you have the propeller's thrust. Add up their drag, and you know how hard the engine has to work.")
        self.play(FadeOut(VGroup(same, key, ktag)), FadeOut(rib), run_time=0.6)
        self.play(LaggedStart(*[TransformFromCopy(p[-1], b) for p, b in zip(panels, bars)], lag_ratio=0.3),
                  run_time=2.0)
        self.fill(FadeIn(bars_l), Indicate(bars, color=EMERALD, scale_factor=1.04))
        self.section_pause()
        self.play(FadeOut(VGroup(bars, bars_l, heads)), FadeOut(panels), run_time=0.7)

    # 4 ---------------------------------------------------------------- the trade-off
    def trade_off(self):
        self.chapter(4)
        v = ValueTracker(30.0)
        panels = always_redraw(lambda: VGroup(*[
            section_panel(r, design_angle(r), P(x, 0.4), v=v.get_value() * MPH)
            for r, x in zip(STATIONS, PANEL_X)]))
        heads = VGroup(label("near the hub", 13).move_to(P(PANEL_X[0], 2.25)),
                       label("at the tip", 13).move_to(P(PANEL_X[3], 2.25)))
        gauge = always_redraw(lambda: VGroup(
            MathTex(r"\text{forward speed} \;" + f"{v.get_value():.0f}" + r"\ \text{mph}", font_size=34,
                    color=GOLD if abs(v.get_value() - 30) < 0.5 else FG),
            tag("blade twisted for 30 mph; same turning rate throughout", 12)).arrange(DOWN, buff=0.12)
            .move_to(P(0, 3.0)))
        self.say("There's a catch, though. Those angles depend on how fast the machine is moving forward, so a fixed "
                 "twist is exactly right at only one speed.")
        self.play(FadeIn(panels), FadeIn(heads), FadeIn(gauge), run_time=1.2)
        self.fill(Indicate(gauge, color=GOLD, scale_factor=1.05))
        self.say("Fly slower than that, and the air meets every slice at a steeper angle of attack. Much of the "
                 "blade stalls, starting near the hub.")
        self.play(v.animate.set_value(SLOW), run_time=3.2)
        self.hold(panels)
        self.say("Go faster than the design speed, and the angles shrink, until the tip stops pushing at all.")
        self.play(v.animate.set_value(30.0), run_time=1.6)
        self.fill(v.animate.set_value(50.0))
        self.beat()
        self.say("That's why many modern aircraft have propellers whose blades can turn in the hub, so a pilot or a "
                 "governor keeps that small angle as the speed changes. The Wrights' blades were fixed, so they had "
                 "to choose one speed and design for it.")
        self.play(v.animate.set_value(30.0), run_time=2.0)
        fixed = label("1903: one fixed setting", 14, FG).move_to(P(0, -1.9))
        mod = label("today: blades that turn in the hub (FAA)", 14, STRUCT_ACTIVE).move_to(P(0, -2.3))
        self.fill(FadeIn(mod), FadeIn(fixed))
        self.section_pause()
        self.play(FadeOut(VGroup(heads, fixed, mod)), FadeOut(panels), FadeOut(gauge), run_time=0.7)
        self.remove(panels, gauge)

    # 5 ---------------------------------------------------------------- carved by hand
    def carved(self):
        self.chapter(5)
        wil = dark_silhouette(0.6).move_to(P(-3.0, 0.4))
        orv = dark_silhouette(0.6).flip(UP).move_to(P(3.0, 0.4))
        va = label("one view", 15, CORAL).move_to(P(-3.0, 2.5))
        vb = label("the other view", 15, STRUCT_ACTIVE).move_to(P(3.0, 2.5))
        told = tag("as Orville told it · silhouettes stylised", 12).move_to(P(0, -1.6))
        self.say("Working all this out took the brothers several months. Orville later wrote that some arguments "
                 "ended with each brother converted to the other's side, and no closer to agreeing.")
        self.play(Create(wil), Create(orv), FadeIn(va), FadeIn(vb), run_time=1.4)
        self.cue("Working all this out took the brothers several months.")
        self.fill(Swap(va, vb), FadeIn(told))

        tunnel = VGroup(Rectangle(width=6.3, height=1.5, fill_color=SLATE, fill_opacity=0.5, stroke_color=STRUCT_ACTIVE,
                                  stroke_width=1.6),
                        Rectangle(width=0.9, height=1.5, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                                  stroke_width=1.6).shift(LEFT * 3.6)).move_to(P(0.3, 0.9))
        ft = ValueTracker(0.0)
        fan = always_redraw(lambda: propeller_front(0.62, angle=-ft.get_value() * TAU).stretch(0.3, 0)
                            .move_to(P(-3.3, 0.9)))
        model = always_redraw(lambda: propeller_front(0.55, angle=-ft.get_value() * TAU * 0.6).stretch(0.3, 0)
                              .move_to(P(1.6, 0.9)))
        flow = VGroup(*[glow(Arrow(P(-2.6, 0.9 + y), P(-0.4, 0.9 + y), buff=0, color=STRUCT_ACTIVE, stroke_width=2,
                                   tip_length=0.1), STRUCT_ACTIVE) for y in (-0.4, 0, 0.4)])
        tl = VGroup(label("early 1903: a bigger wind tunnel", 13), label("model propellers about 28 inches long", 12,
                                                                         FAINT)) \
            .arrange(DOWN, buff=0.08).move_to(P(0.3, -0.5))
        self.say("Early in 1903, they built a bigger wind tunnel and tested model propellers a little over two feet "
                 "long. Then they carved the real thing.")
        self.play(FadeOut(VGroup(wil, orv, va, vb, told)), run_time=0.6)
        self.play(FadeIn(tunnel), FadeIn(fan), FadeIn(model), FadeIn(flow), FadeIn(tl), run_time=1.0)
        self.fill(ft.animate.set_value(3.0), rate_func=linear)

        boards = VGroup(*[Rectangle(width=6.0, height=0.3, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                                    stroke_width=1.2).move_to(P(-0.5, 1.2 + 0.31 * i)) for i in range(3)])
        b_l = label("three boards of spruce, glued face to face", 13).next_to(boards, DOWN, buff=0.18)
        blade = propeller_front(3.1, w=0.62).move_to(P(-0.5, 1.5))
        t_l = label("shaped by hand: hatchet and drawknife", 13, FG).move_to(P(-0.5, 0.3))
        self.say("Each propeller was glued up from layers of spruce and shaped by hand with a hatchet and a "
                 "drawknife. Each was about eight and a half feet from tip to tip, with cloth over the tips.")
        self.play(FadeOut(VGroup(tunnel, flow, tl)), FadeOut(fan), FadeOut(model), run_time=0.6)
        self.remove(fan, model)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in boards], lag_ratio=0.3), FadeIn(b_l),
                  run_time=1.2)
        self.play(ReplacementTransform(boards, blade), FadeOut(b_l), FadeIn(t_l), run_time=1.4)
        self.cue("Each propeller was glued up from layers of spruce and shaped by hand with a hatchet and a "
                 "drawknife.")
        dim = DoubleArrow(P(-3.6, 0.7), P(2.6, 0.7), buff=0, color=FG, stroke_width=1.6, tip_length=0.12)
        dim_t = MathTex(r"\approx 8\tfrac{1}{2}\ \text{ft}", font_size=32, color=GOLD).next_to(dim, DOWN, buff=0.12)
        tips = VGroup(*[Circle(radius=0.45, stroke_color=FG, stroke_width=1.5).move_to(P(x, 1.5)) for x in (-3.25, 2.25)])
        tips_l = label("cloth-covered tips", 12).move_to(P(4.3, 1.5))
        self.fill(FadeOut(t_l), GrowFromCenter(dim), FadeIn(dim_t), Create(tips), FadeIn(tips_l))

        rot = ValueTracker(0.0)
        LC, RC, EC = P(-3.2, 0.9), P(3.2, 0.9), P(0, -0.7)
        pl = always_redraw(lambda: propeller_front(1.45, angle=rot.get_value() * TAU).move_to(LC))
        prr = always_redraw(lambda: propeller_front(1.45, angle=-rot.get_value() * TAU).move_to(RC))
        SR = 0.3
        spl, spr = EC + P(-0.85, 0), EC + P(0.85, 0)
        eng = Rectangle(width=1.0, height=0.6, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                        stroke_width=1.6).move_to(EC)
        spk = VGroup(*[Circle(radius=SR, stroke_color=STRUCT_DIM, stroke_width=1.6).move_to(c) for c in (spl, spr, LC, RC)])

        def chain(a, b, crossed, col):
            d = (b - a) / np.linalg.norm(b - a)
            n = np.array([-d[1], d[0], 0]) * SR
            if crossed:
                return VGroup(Line(a + n, b - n, color=col, stroke_width=2), Line(a - n, b + n, color=col, stroke_width=2))
            return VGroup(Line(a + n, b + n, color=col, stroke_width=2), Line(a - n, b - n, color=col, stroke_width=2))
        ch_r = chain(spr, RC, False, STRUCT_DIM)
        ch_l = chain(spl, LC, True, GOLD)
        arr_l = Arc(radius=1.7, start_angle=PI * 0.6, angle=PI * 0.5, color=FG, stroke_width=2.5) \
            .move_arc_center_to(LC).add_tip(tip_length=0.16)
        arr_r = Arc(radius=1.7, start_angle=PI * 0.4, angle=-PI * 0.5, color=FG, stroke_width=2.5) \
            .move_arc_center_to(RC).add_tip(tip_length=0.16)
        cross_l = label("this chain is crossed", 13, GOLD).move_to((spl + LC) / 2 + P(-2.1, -0.75))
        rev = tag("seen from behind, schematic", 12).move_to(P(0, 3.1))
        self.say("There were two of them behind the wings, turning in opposite directions, so their twisting "
                 "effects on the machine cancelled out. To make one turn backwards, they simply crossed one of the "
                 "drive chains.")
        self.play(FadeOut(VGroup(blade, dim, dim_t, tips, tips_l)), run_time=0.6)
        self.play(FadeIn(pl), FadeIn(prr), FadeIn(rev), rot.animate.set_value(0.8), run_time=1.4, rate_func=linear)
        self.play(Create(arr_l), Create(arr_r), rot.animate.set_value(1.8), run_time=1.6, rate_func=linear)
        self.cue("There were two of them behind the wings, turning in opposite directions, so their twisting effects "
                 "on the machine cancelled out.")
        self.fill(FadeIn(eng), FadeIn(spk), Create(ch_l), Create(ch_r), FadeIn(cross_l), rot.animate.set_value(4.0),
                  rate_func=linear)
        self.play(FadeOut(VGroup(eng, spk, ch_l, ch_r, arr_l, arr_r, cross_l, rev)), FadeOut(pl), FadeOut(prr),
                  run_time=0.6)
        self.remove(pl, prr)

        b_in = Rectangle(width=6.0, height=0.5, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                         stroke_width=1.2).move_to(P(0.6, 1.5))
        b_out = Rectangle(width=6.0 * 0.66, height=0.5, fill_color=EMERALD, fill_opacity=0.35, stroke_color=EMERALD,
                          stroke_width=1.5).align_to(b_in, LEFT).set_y(0.7)
        l_in = VGroup(label("engine's work", 13), MathTex(r"100", font_size=30, color=FG)).arrange(RIGHT, buff=0.15) \
            .next_to(b_in, LEFT, buff=0.25)
        l_out = VGroup(label("useful push", 13, EMERALD), MathTex(r"66", font_size=30, color=GOLD)) \
            .arrange(RIGHT, buff=0.15).next_to(b_out, LEFT, buff=0.25).align_to(l_in, RIGHT)
        q66 = quote_card(["“Our first propellers, built entirely from calculation, gave in useful work",
                          "66 per cent. of the power expended.”"], "the Wrights, The Century Magazine, 1908") \
            .move_to(P(0, -1.0))
        claim = tag("their own comparison: “about one third more than had been secured by Maxim or Langley”", 12) \
            .move_to(P(0, -2.3))
        self.say("By their own measure, the propellers turned sixty-six percent of the engine's work into useful "
                 "push. They wrote that this was about a third more than Hiram Maxim or Samuel Langley had managed.")
        self.play(FadeIn(b_in), FadeIn(l_in), run_time=0.7)
        self.play(GrowFromEdge(b_out, LEFT), FadeIn(l_out), FadeIn(q66), run_time=1.6)
        self.cue("By their own measure, the propellers turned sixty-six percent of the engine's work into useful "
                 "push.")
        self.fill(FadeIn(claim))
        self.section_pause()

        ground = VGroup(Line(P(-6.6, -0.9), P(6.6, -0.9), color=STRUCT_DIM, stroke_width=1.6),
                        *[Line(P(x, -0.9), P(x - 0.22, -1.12), color=STRUCT_DIM, stroke_width=0.8)
                          for x in np.arange(-6.4, 6.6, 0.35)])
        rail = Line(P(-5.6, -0.8), P(-1.6, -0.8), color=STRUCT_ACTIVE, stroke_width=2)
        t = ValueTracker(-1.5)

        def pos(s):
            if s < 0:
                return P(-3.4 + 0.45 * s, -0.25)
            return P(-3.4 + 7.6 * s / 12, -0.25 + 0.9 * np.sin(np.pi * min(s, 12) / 12) ** 0.6)
        f3 = flyer_side(0.95)
        f3.add_updater(lambda m: m.move_to(pos(t.get_value())))
        cnt = always_redraw(lambda: MathTex(f"{max(0, t.get_value()):4.1f}" + r"\ \text{s} \quad " +
                                            f"{max(0, 120 * t.get_value() / 12):3.0f}" + r"\ \text{ft}",
                                            font_size=36, color=EMERALD).move_to(P(3.6, 2.5)))
        date = VGroup(label("17 December 1903", 16), label("Kill Devil Hills, North Carolina", 13, FAINT)) \
            .arrange(DOWN, buff=0.1).move_to(P(-3.6, 2.5))
        self.say("On the seventeenth of December, 1903, at Kill Devil Hills, the engine and two hand-carved "
                 "propellers carried Orville into the air. The flight lasted twelve seconds and covered a hundred and "
                 "twenty feet.")
        self.play(FadeOut(VGroup(b_in, b_out, l_in, l_out, q66, claim)), run_time=0.6)
        self.play(FadeIn(date), FadeIn(ground), FadeIn(rail), FadeIn(f3), FadeIn(cnt), run_time=1.0)
        self.fill(t.animate.set_value(12.0), rate_func=linear)
        f3.clear_updaters()
        self.section_pause()
        self.play(FadeOut(VGroup(ground, rail, f3, date)), FadeOut(cnt), run_time=0.7)
        self.remove(cnt)

    # 6 ---------------------------------------------------------------- today
    def today(self):
        self.chapter(6)
        odu = VGroup(MathTex(r"2003", font_size=34, color=FG),
                     Text("Replica Wright propellers in the Langley Full-Scale Tunnel", font=DARK_SERIF, font_size=26,
                          color=FG),
                     tag("tests run by Old Dominion University engineers, Hampton, Virginia", 13)) \
            .arrange(DOWN, buff=0.15).move_to(P(0, 1.6))
        ash = VGroup(Text("“The Wright propellers were 20 years ahead of their time.”", font=DARK_SERIF, font_size=30,
                          color=FG, slant=ITALIC),
                     tag("Robert Ash, Old Dominion University, 2003", 13)).arrange(DOWN, buff=0.15).move_to(P(0, -0.4))
        ul = Line(ash[0].get_corner(DL), ash[0].get_corner(DR), color=GOLD, stroke_width=2).shift(DOWN * 0.12)
        self.say("A hundred years later, engineers at Old Dominion University tested replica Wright propellers in a "
                 "full-scale wind tunnel in Virginia. Their test manager, Robert Ash, said the Wright propellers were "
                 "twenty years ahead of their time.")
        self.play(FadeIn(odu, shift=DOWN * 0.1), run_time=1.0)
        self.cue("A hundred years later, engineers at Old Dominion University tested replica Wright propellers in a "
                 "full-scale wind tunnel in Virginia.")
        self.fill(FadeIn(ash, shift=UP * 0.1), Create(ul))
        self.play(FadeOut(VGroup(odu, ash, ul)), run_time=0.6)

        tt = ValueTracker(0.0)

        def small_plane():
            body = Polygon(P(-5.4, 0.95), P(-5.2, 1.15), P(-3.6, 1.05), P(-3.3, 1.4), P(-3.15, 1.4), P(-3.3, 0.85),
                           P(-5.2, 0.75), fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE, stroke_width=1.6)
            wing = Line(P(-4.9, 0.95), P(-4.0, 0.95), color=STRUCT_ACTIVE, stroke_width=3)
            L = 0.75 * abs(np.cos(tt.get_value() * TAU)) + 0.06
            blade = Line(P(-5.45, 0.95 - L), P(-5.45, 0.95 + L), color=FG, stroke_width=4)
            return VGroup(body, wing, blade)

        def heli():
            a = tt.get_value() * TAU * 0.5
            L = 1.5 * abs(np.cos(a)) + 0.1
            return VGroup(Line(P(-L, 1.6), P(L, 1.6), color=FG, stroke_width=3),
                          Line(P(0, 1.6), P(0, 1.1), color=STRUCT_ACTIVE, stroke_width=2),
                          Ellipse(width=1.2, height=0.6, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                                  stroke_width=1.6).move_to(P(0, 0.85)),
                          Line(P(0.55, 0.9), P(1.5, 1.0), color=STRUCT_ACTIVE, stroke_width=1.6))

        def turbine():
            hub = P(4.4, 1.3)
            return VGroup(Line(P(4.4, -0.6), hub, color=STRUCT_ACTIVE, stroke_width=3),
                          *[Line(hub, hub + 1.1 * np.array([np.cos(a), np.sin(a), 0]), color=FG, stroke_width=3)
                            for a in (PI / 2 - tt.get_value() * TAU * 0.3 + k * TAU / 3 for k in range(3))],
                          Dot(hub, radius=0.07, color=FG))
        ic = [always_redraw(f) for f in (small_plane, heli, turbine)]
        l1 = VGroup(label("aircraft propellers", 13), tag("“a twisted airfoil” (FAA)", 12)).arrange(DOWN, buff=0.08) \
            .move_to(P(-4.4, -1.2))
        l2 = VGroup(label("helicopter rotor blades", 13), tag("built with “blade twist” (FAA)", 12)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, -1.2))
        l3 = VGroup(label("some new wind-turbine blades", 13), tag("twist as they bend, to ease the load (U.S. DOE)",
                                                                    12)).arrange(DOWN, buff=0.08).move_to(P(4.4, -1.2))
        self.say("Today the same idea is everywhere a blade meets moving air. Every aircraft propeller is a twisted "
                 "wing, and helicopter rotor blades are built with a twist from root to tip.")
        self.play(*[FadeIn(m) for m in ic], tt.animate.set_value(1.0), run_time=1.2, rate_func=linear)
        self.play(FadeIn(l1), tt.animate.set_value(2.6), run_time=2.4, rate_func=linear)
        self.fill(FadeIn(l2), tt.animate.set_value(5.0), rate_func=linear)
        self.say("And some new wind turbine blades are even built to twist as they bend, to ease the load in strong "
                 "gusts.")
        self.fill(FadeIn(l3), tt.animate.set_value(7.5), rate_func=linear)
        self.section_pause()
        self.play(FadeOut(VGroup(l1, l2, l3)), *[FadeOut(m) for m in ic], run_time=0.6)
        self.remove(*ic)

        # try it yourself
        head = caps("Try it yourself", 22, GOLD).move_to(P(0, 3.05))
        base = RoundedRectangle(corner_radius=0.08, width=2.6, height=0.5, fill_color=SLATE, fill_opacity=1,
                                stroke_color=STRUCT_ACTIVE, stroke_width=1.6).move_to(P(-3.8, -1.75))
        pan = Rectangle(width=2.2, height=0.1, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                        stroke_width=1.2).next_to(base, UP, buff=0.02)
        block = Rectangle(width=0.9, height=1.2, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_DIM,
                          stroke_width=1.4).next_to(pan, UP, buff=0)
        motor = Rectangle(width=0.4, height=0.55, fill_color=SLATE, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                          stroke_width=1.4).next_to(block, UP, buff=0)
        reading = ValueTracker(0.0)
        disp = always_redraw(lambda: MathTex(f"{reading.get_value():.0f}" + r"\ \text{g}", font_size=28,
                                             color=EMERALD).move_to(base.get_center() + RIGHT * 0.6))
        sp = ValueTracker(0.0)

        def side_prop():
            c = motor.get_top() + UP * 0.12
            L = 0.75 * abs(np.cos(sp.get_value() * TAU)) + 0.05
            return VGroup(Line(motor.get_top(), c, color=STRUCT_ACTIVE, stroke_width=2.5),
                          Line(c + LEFT * L, c + RIGHT * L, color=FG, stroke_width=5))
        tp = always_redraw(side_prop)
        steps = VGroup(*[Text(s, font=DARK_SERIF, font_size=21, color=FG) for s in (
            "1.  A small hobby motor on a block, propeller blowing upward",
            "2.  On a kitchen scale, zeroed with the motor off",
            "3.  Two equal propellers cut from a plastic lid:",
            "     one flat, one twisted (steep at the hub, flat at the tip)",
            "4.  Switch on: the extra grams are the thrust",
        )]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        steps.scale_to_fit_width(min(steps.width, 7.6)).move_to(P(2.3, 0.6))
        safe = Text("Keep fingers and hair clear of the blades. Ask an adult to help with cutting.", font=DARK_SERIF,
                    font_size=19, color=CORAL).move_to(P(2.3, -1.75))
        if safe.width > 7.8:
            safe.scale_to_fit_width(7.8)
        example = tag("the reading shown is an illustration, not a measurement", 11).move_to(P(-3.8, -2.3))
        self.say("Here's how to feel the twist for yourself. Mount a small hobby motor and its battery on a block, "
                 "so its propeller blows straight up, and stand it on a kitchen scale zeroed with the motor off.")
        self.play(FadeIn(head), FadeIn(block), FadeIn(motor), FadeIn(tp), FadeIn(steps[0]), run_time=1.0)
        self.fill(FadeIn(base), FadeIn(pan), FadeIn(disp), FadeIn(steps[1]))
        self.say("Cut two propellers of the same size from a plastic lid, or carve or print them. Give one flat "
                 "blades, and twist the other, steep near the hub and almost flat at the tip.")
        self.fill(FadeIn(steps[2]), FadeIn(steps[3]))
        up_air = VGroup(*[glow(Arrow(motor.get_top() + P(dx, 0.35), motor.get_top() + P(dx, 1.2), buff=0,
                                     color=STRUCT_ACTIVE, stroke_width=2.5, tip_length=0.12), STRUCT_ACTIVE)
                          for dx in (-0.4, 0.0, 0.4)])
        push = glow(Arrow(block.get_center() + UP * 0.2, block.get_center() + DOWN * 0.4, buff=0, color=EMERALD,
                          stroke_width=4, tip_length=0.15), EMERALD)
        self.say("Switch it on and read the scale. The extra grams are the thrust.")
        self.play(FadeIn(steps[4]), FadeIn(up_air), FadeIn(push), FadeIn(example), run_time=0.8)
        self.fill(sp.animate.set_value(8.0), reading.animate.set_value(14.0), rate_func=linear)
        self.beat()
        self.say("Which one pushes harder? And what happens if you twist a blade the wrong way round?")
        self.fill(sp.animate.set_value(12.0), Indicate(steps[3], color=GOLD, scale_factor=1.03), rate_func=linear)
        self.beat()
        self.say("A safety note before you start. Keep your fingers and hair well clear of the spinning blades, and "
                 "ask an adult to help you with the cutting.")
        self.fill(FadeIn(safe), sp.animate.set_value(16.0), rate_func=linear)
        self.section_pause()
        self.play(FadeOut(VGroup(head, base, pan, block, motor, steps, safe, up_air, push, example)), FadeOut(tp),
                  FadeOut(disp), run_time=0.7)
        self.remove(tp, disp)

        # close: back to the opening image
        hero = twisted_blade(y0=0.3)
        secs = VGroup()
        for r in STATIONS:
            x = station_x(r)
            s = section_panel(r, design_angle(r), P(x, 2.0), show_motion=False).scale(0.8)
            secs.add(s)
        self.say("So next time you see a small plane start its engine, look along one blade, from the hub out to "
                 "the tip. That twist is the Wrights' puzzle, carved into the wood.")
        self.play(FadeIn(hero), run_time=1.0)
        self.fill(LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in secs], lag_ratio=0.3))
        self.beat()
        end = VGroup(Text("Nothing stands still.", font=DARK_SERIF, font_size=40, color=FG),
                     Text("But every slice meets its own wind, just right.", font=DARK_SERIF, font_size=34,
                          color=FG)).arrange(DOWN, buff=0.25).move_to(P(0, -1.9))
        ul = Line(end[1].get_corner(DL), end[1].get_corner(DR), color=GOLD, stroke_width=2).shift(DOWN * 0.12)
        self.say("The machine moving forward, the air flying backward, the blades turning sideways. Nothing stands "
                 "still, but every slice of the blade meets its own wind, just right.")
        self.play(FadeIn(end[0], shift=UP * 0.1), run_time=1.0)
        self.cue("The machine moving forward, the air flying backward, the blades turning sideways. Nothing stands "
                 "still,")
        self.fill(FadeIn(end[1], shift=UP * 0.1), Create(ul))
        self.wait(1.6)
        card = VGroup(Text("Ideas, Figured Out", font=DARK_SERIF, font_size=40, color=FG),
                      caps("the people behind the ideas", 14, FAINT),
                      tag("story after David McCullough, The Wright Brothers (2015) · sources in the description", 12),
                      tag("machines are schematic blueprints · silhouettes stylised · angles computed for 30 mph and "
                          "340 turns a minute · synthetic narration", 11)).arrange(DOWN, buff=0.2)
        self.play(FadeOut(VGroup(hero, secs, end, ul)), run_time=0.9)
        self.play(FadeIn(card, lag_ratio=0.15), run_time=1.2)
        self.wait(3.0)
        self.play(FadeOut(card), run_time=0.8)


# ---------------------------------------------------------------- the Short
class PropellerTwistShort(DarkScene, ShortScene):
    """9:16 dark Short. Text between SHORT_SAFE_TOP and SHORT_SAFE_BOTTOM, at most 3.8 units wide."""
    LONG_GAP = 2.3           # brings the paced rate toward 135-145 WPM while keeping the Short under 60 s

    def say(self, text, gap=None):
        super().say(text, gap=self.LONG_GAP if gap is None else gap)

    def construct(self):
        self.dark_setup(vertical=True)
        top = VGroup(Text("Why the twist?", font=DARK_SERIF, font_size=30, color=FG),
                     caps("the Wright brothers  1903", 11, FAINT)).arrange(DOWN, buff=0.12).move_to(P(0, 2.95))
        blade = twisted_blade(x0=-1.3, x1=1.8, y0=0.7, chord=0.9)
        flat = twisted_blade(x0=-1.3, x1=1.8, y0=0.7, chord=0.9, angle_fn=lambda r: 2.0)
        self.say("Look along a propeller blade, and you'll see it twist, steep near the hub and almost flat at the "
                 "tip. In 1903, the Wright brothers had to work out that shape on paper.", gap=0.3)
        self.play(FadeIn(top), FadeIn(flat), run_time=0.8)
        self.play(Transform(flat, blade), run_time=1.8)
        self.hold(flat)

        self.say("They treated a propeller as a wing, travelling in a spiral course. Follow one point near the hub, "
                 "and one at the tip.")
        SCs = 0.42
        adv = advance_per_turn() * SCs * 1.6
        X0, Y0 = -1.45, 0.3
        prog = ValueTracker(0.02)
        r_h, r_t = STATIONS[0] * SCs * 1.6, R_TIP * SCs * 1.6
        hub_tr = always_redraw(lambda: VMobject(stroke_color=FG, stroke_width=2.5).set_points_smoothly(
            helix_pts(r_h, X0, X0 + prog.get_value() * adv, adv, y0=Y0, n=160)))
        tip_tr = always_redraw(lambda: glow(VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=2.5).set_points_smoothly(
            helix_pts(r_t, X0, X0 + prog.get_value() * adv, adv, y0=Y0, n=220)), STRUCT_ACTIVE))
        self.play(FadeOut(flat), run_time=0.5)
        self.add(hub_tr, tip_tr)
        self.fill(prog.animate.set_value(1.7), rate_func=linear)
        hub_tr.clear_updaters()
        tip_tr.clear_updaters()

        self.say("In each turn, both move forward the same distance, but the tip sweeps a far bigger circle. Unroll "
                 "one turn of each, and the tip's path is much flatter.")
        bh, bt = 2 * PI * STATIONS[0] * SCs, 2 * PI * R_TIP * SCs
        a2 = advance_per_turn() * SCs
        T1, T2 = P(-1.75, 0.9), P(-1.75, -0.5)
        tri_h = Polygon(T1, T1 + P(bh, 0), T1 + P(bh, a2), stroke_color=FG, stroke_width=2.2, fill_color=SLATE,
                        fill_opacity=0.6)
        tri_t = Polygon(T2, T2 + P(bt, 0), T2 + P(bt, a2), stroke_color=STRUCT_ACTIVE, stroke_width=2.2,
                        fill_color=SLATE, fill_opacity=0.6)
        self.play(prog.animate.set_value(2.0), run_time=0.01)
        self.cue("In each turn, both move forward the same distance, but the tip sweeps a far bigger circle.")
        self.fill(ReplacementTransform(hub_tr, tri_h), ReplacementTransform(tip_tr, tri_t))

        ah = MathTex(rf"\text{{hub}}\ {phi_deg(STATIONS[0]):.0f}^\circ", font_size=30, color=FG) \
            .next_to(tri_h, RIGHT, buff=0.25)
        at = MathTex(rf"\text{{tip}}\ {phi_deg(R_TIP):.0f}^\circ", font_size=30, color=GOLD) \
            .next_to(tri_t, DOWN, buff=0.15)
        note = tag("30 mph, 340 turns a minute", 10).next_to(at, DOWN, buff=0.1)
        self.say("So the air meets the blade at about fifty-six degrees near the hub, and about sixteen degrees at "
                 "the tip.")
        self.fill(FadeIn(ah), FadeIn(at), FadeIn(note))
        self.beat()
        self.say("So how does one blade, carved by hand from glued-up spruce, handle both of those angles?")
        self.fill(Indicate(VGroup(tri_h, tri_t), color=GOLD, scale_factor=1.04))
        self.beat()
        card = VGroup(Text("Ideas, Figured Out", font=DARK_SERIF, font_size=26, color=FG),
                      caps("the people behind the ideas", 11, FAINT)).arrange(DOWN, buff=0.12).move_to(P(0, -2.1))
        self.say("The Wrights worked out the answer on paper, in 1903. The full story is on the channel.")
        self.fill(FadeOut(VGroup(tri_h, tri_t, ah, at, note)), FadeIn(card))
        self.wait(1.2)


# ---------------------------------------------------------------- thumbnails (template A, Split Comparison)
def _thumb(hook_lines, accent_idx):
    """Template A, Split Comparison (stacked): above, the flat blade with its thrust along the span (coral arrows
    pointing back near the hub, where the air strikes the back); below, the twisted blade with every arrow pointing
    forward (emerald). Thrust per slice from the episode's own model (thrust_of); arrow sizes schematic. Forward
    (the shaft direction) is screen-up in this view. Hook across the top."""
    g = VGroup()
    rs = np.linspace(0.22, R_TIP * 0.97, 9)

    def row(y, angle_fn, name, col):
        blade = twisted_blade(x0=-4.2, x1=5.6, y0=y, chord=1.25, angle_fn=angle_fn, hatch=True,
                              depth=(0.45, -0.75))
        arrows = VGroup()
        for r in rs:
            x = station_x(r, -4.2, 5.6)
            t = float(np.clip(thrust_of(r, angle_fn(r)) * 1.2, -0.9, 0.95))
            if abs(t) < 0.06:
                t = 0.06 * np.sign(t if t != 0 else 1)
            c = EMERALD if t > 0 else CORAL
            base = P(x, y + (0.6 if t > 0 else -0.6))
            arrows.add(glow(Arrow(base, base + UP * t, buff=0, color=c, stroke_width=5, tip_length=0.18,
                                  max_tip_length_to_length_ratio=0.45), c))
        lab = Text(name, font=DARK_SERIF, font_size=40, color=col, weight=BOLD).move_to(P(-5.6, y))
        return VGroup(blade, arrows, lab)
    top = row(0.85, lambda r: FLAT_BLADE, "flat", CORAL)
    bot = row(-2.05, design_angle, "twisted", EMERALD)
    for part in (top, bot):
        part[0][-1].set_opacity(0)            # no hub circle: the label sits there
    div = Line(P(-6.4, -0.55), P(6.4, -0.55), color=STRUCT_DIM, stroke_width=1.2)
    g.add(top, bot, div)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=92, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(RIGHT, buff=0.45)
    words.scale_to_fit_width(min(words.width, 12.4)).move_to(P(0, 3.2))
    acc = words[accent_idx]
    ul = Line(acc.get_corner(DL), acc.get_corner(DR), color=GOLD, stroke_width=6).shift(DOWN * 0.14)
    g.add(words, ul)
    return g


class PropellerTwistThumb(Scene):
    """A: template A (Split Comparison: flat vs twisted, slice by slice), hook 'Flat Blades Push Back'
    (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Flat Blades", "Push Back"], 1))


class PropellerTwistThumbB(Scene):
    """B: template A, hook 'One Blade, Two Winds' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["One Blade,", "Two Winds"], 1))
