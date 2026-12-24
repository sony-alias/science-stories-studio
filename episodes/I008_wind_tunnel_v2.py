"""I008 v2 The Wind Tunnel in a Bicycle Shop (v2 dark-mode engine, kit/dark_mode.py). Owner's request, 2026-12-24:
remake the 2026-11-14 parchment episode (episodes/I008_wright_wind_tunnel.py, kept unchanged) under the current rules.

Kill Devil Hills, summer 1901: the Wrights' glider, built from the best published numbers, lifts about a third of what
they predicted. In about two months at the end of 1901 a six-foot wooden box in their Dayton bicycle shop finds why.
The mechanism: the lift equation L = k S V^2 C_L, and a balance that sets a wing's lift against the push on flat plates
in the same wind, so the doubtful constant k (and the speed) cancel and the lift coefficient is read from an angle.

Story after David McCullough, The Wright Brothers (2015), credited for the story; the book itself was not consulted
directly. Facts are checked against NASA Glenn, the Smithsonian NASM, the NPS historical handbook, the Centennial of
Flight Commission, Britannica, the Wrights' 1908 Century Magazine article, NASA Ames, formula1.com and CTBUH: see
episodes/I008_script.md.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I008_wind_tunnel_v2.py WindTunnelV2
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I008_wind_tunnel_v2/1080p30/WindTunnelV2.mp4 out/I008_wind_tunnel_v2.mp4
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I008_wind_tunnel_v2.py WindTunnelV2Short
Cover:   manim -qh -s -r 1080,1920 episodes/I008_wind_tunnel_v2.py WindTunnelV2ReelCover
Thumbs:  manim -qh -s -r 1920,1080 episodes/I008_wind_tunnel_v2.py WindTunnelV2Thumb   (and WindTunnelV2ThumbB)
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
    "Wilbur and Orville Wright": "wˈɪlbɚ ænd ˈɔːɹvɪl ɹˈaɪt",
    "Wrights'": "ɹˈaɪts",
    "Orville": "ˈɔːɹvɪl",
    "Kill Devil Hills": "kˈɪl dˈɛvəl hˈɪlz",
    "Octave Chanute": "ˈɑːktɪv ʃənˈuːt",
    "Chanute": "ʃənˈuːt",
    "John Smeaton": "dʒˈɑːn smˈiːtən",
    "Smeaton": "smˈiːtən",
    "Otto Lilienthal's": "ˈɑːɾoʊ lˈiːliəntɑːlz",
    "Otto Lilienthal": "ˈɑːɾoʊ lˈiːliəntɑːl",
    "Ames": "ˈeɪmz",
    "NASA's": "nˈæsəz",
    "the U.S. Air Force": "ðə jˈuː ˈɛs ˈɛɹ fˈɔːɹs",
    "Boeing seven three seven": "bˈoʊɪŋ sˈɛvən θɹˈiː sˈɛvən",
    "Formula One": "fˈɔːɹmjʊlə wˈʌn",
    "the Burj Khalifa": "ðə bˈɜːdʒ kəlˈiːfə",
    "honeycomb": "hˈʌnikoʊm",
    "hacksaw": "hˈæksɔː",
    # heteronym in context: 'wind' as moving air
    "wind tunnel": "wˈɪnd tˈʌnəl",
    "wind tunnels": "wˈɪnd tˈʌnəlz",
    "the wind": "ðə wˈɪnd",
    "a wind": "ɐ wˈɪnd",
    "fifteen mile an hour wind": "fɪftˈiːn mˈaɪl ɐn ˈaʊɚ wˈɪnd",
    "wind they could control": "wˈɪnd ðeɪ kʊd kəntɹˈoʊl",
    "wind you control": "wˈɪnd juː kəntɹˈoʊl",
    "steady wind": "stˈɛdi wˈɪnd",
    "In that wind": "ɪn ðæt wˈɪnd",
    "read straight from": "ɹˈɛd stɹˈeɪt fɹʌm",
    "August": "August",
    # names whose phonemes were checked and are right as the voice says them
    "Dayton": "Dayton", "Ohio": "Ohio", "Wilbur": "Wilbur", "North Carolina": "North Carolina",
    "German": "German", "English": "English", "Chicago": "Chicago", "September": "September",
    "October": "October", "December": "December", "Lilienthal's": "lˈiːliəntɑːlz", "Wright": "Wright",
    "Wrights": "Wrights", "Engineers": "Engineers", "Tilt": "Tilt", "Tape": "Tape", "Divide": "Divide",
    "Curve": "Curve", "Ride": "Ride", "Shallow": "Shallow", "Measure": "Measure", "Balance": "Balance",
    "Speed": "Speed",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.

# ---------------------------------------------------------------- the numbers behind every picture (sourced)
GLIDER01_SPAN, GLIDER01_CHORD = 22.0, 7.0      # ft (NASA Glenn 1901 glider); area 290 sq ft (NPS handbook)
GLIDER01_AREA = 290.0
DESIGN_LIFT_LB = 250                           # 100 lb glider + 150 lb pilot as a kite in 15 mph at 5 deg (NASA Glenn)
GLIDER01_LB = 100                              # "about a hundred pounds without the pilot"; barely lifted itself
K_OLD, K_WRIGHT = 0.005, 0.0033                # Smeaton coefficient: traditional vs the Wrights' (NASA Glenn)
TUNNEL_FT, TUNNEL_IN = 6.0, 16.0               # 6 ft long, 16 in square (NPS; Franklin Institute)
AR_LILIENTHAL, AR_1901, AR_1902 = 6.48, 3.3, 6.7   # aspect ratios (NASA Glenn results; NASM 1902)
GLIDER02_SPAN = 32.0                           # ft, 305 sq ft (NASM; NPS)
NFAC_W, NFAC_H = 120.0, 80.0                   # NASA Ames 80 x 120 ft test section (NASA)
TOY_V = 20                                     # mph, the toy card
assert abs(K_OLD * 1 * TOY_V ** 2 - 2.0) < 1e-12              # 'the push becomes two pounds'
assert abs(K_WRIGHT / K_OLD - 0.66) < 1e-9                    # 'about two-thirds of the old one'
assert 1.45 < K_OLD / K_WRIGHT < 1.55                         # 'about one and a half times too high'
assert 5000 < (NFAC_W * NFAC_H) / (TUNNEL_IN / 12) ** 2 < 5500  # 'more than five thousand times the Wrights''
assert abs(GLIDER01_SPAN / GLIDER01_CHORD - 3.14) < 0.01      # 'a little over three'

SLATE = "#3B4252"
HATCH = "#4C566A"


def P(x, y):
    return np.array([x, y, 0.0])


def label(text, size=14, color=FG):
    return caps(text, size, color, spacing=0)


def serif(text, size=24, color=FG, italic=False, bold=False):
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC if italic else NORMAL,
                weight=BOLD if bold else NORMAL)


def airfoil(chord=1.0, camber=0.06, thick=0.07, color=STRUCT_ACTIVE, fill=SLATE, width=1.8):
    xs = np.linspace(0, 1, 36)
    yc = 4 * camber * xs * (1 - xs)
    yt = thick * 2.4 * np.sqrt(np.clip(xs, 0, 1)) * (1 - xs)
    upper = [P(chord * (x - 0.5), chord * (c + t)) for x, c, t in zip(xs, yc, yt)]
    lower = [P(chord * (x - 0.5), chord * (c - t * 0.3)) for x, c, t in zip(xs[::-1], yc[::-1], yt[::-1])]
    m = VMobject(stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1)
    m.set_points_as_corners(upper + lower + [upper[0]])
    return m


def arrow(start, end, color=FG, width=4, glowing=False, tip=0.22):
    a = Arrow(start, end, buff=0, color=color, stroke_width=width, tip_length=tip,
              max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=20)
    return glow(a, color) if glowing else a


def dashed_arrow(start, end, color=CORAL, width=3):
    line = DashedLine(start, end - (end - start) / np.linalg.norm(end - start) * 0.2, color=color,
                      stroke_width=width, dash_length=0.12)
    tip = Triangle(color=color, fill_color=color, fill_opacity=0, stroke_width=width).scale(0.11)
    ang = np.arctan2(*(end - start)[[1, 0]])
    tip.rotate(ang - PI / 2).move_to(end - (end - start) / np.linalg.norm(end - start) * 0.11)
    return VGroup(line, tip)


# ---------------------------------------------------------------- 3D: the 1901 glider (schematic)
def glider_model(span=GLIDER01_SPAN, chord=GLIDER01_CHORD, gap=4.7):
    """Biplane glider: two wings, struts, the forward elevator (towards -y). Span and chord from NASA Glenn; the gap
    and elevator are approximate. Units: feet."""
    m = Model3D()
    s, c = span / 2, chord / 2
    for z, g in ((0.0, "lower"), (gap, "upper")):
        m.quad(g, [(-s, -c, z), (s, -c, z), (s, c, z + 0.25), (-s, c, z + 0.25)], width=1.8)
    for x in np.linspace(-s, s, 7):
        m.line("struts", (x, -c, 0), (x, -c, gap), width=1.0)
        m.line("struts", (x, c, 0.25), (x, c, gap + 0.25), width=1.0)
    m.quad("elevator", [(-5, -9.5, gap / 2), (5, -9.5, gap / 2), (5, -7.5, gap / 2 + 0.2), (-5, -7.5, gap / 2 + 0.2)],
           width=1.6)
    m.line("booms", (-1.5, -c, 0.2), (-1.5, -8.5, gap / 2), width=1.0)
    m.line("booms", (1.5, -c, 0.2), (1.5, -8.5, gap / 2), width=1.0)
    m.line("booms", (-1.5, -c, gap), (-1.5, -8.5, gap / 2), width=1.0)
    m.line("booms", (1.5, -c, gap), (1.5, -8.5, gap / 2), width=1.0)
    return m


def tunnel_model():
    """The 1901 tunnel: 6 ft long (x), 16 in square inside; fan at the inlet end, straightener just downstream,
    the balance near the middle. Schematic, proportions approximate. Units: feet."""
    m = Model3D()
    L, h = TUNNEL_FT, TUNNEL_IN / 12 / 2
    x0, x1 = -L / 2, L / 2
    m.quad("box", [(x0, -h, -h), (x1, -h, -h), (x1, h, -h), (x0, h, -h)])       # floor
    m.quad("box", [(x0, h, -h), (x1, h, -h), (x1, h, h), (x0, h, h)])           # far wall
    m.quad("glass", [(x0, -h, h), (x1, -h, h), (x1, h, h), (x0, h, h)])         # top (glass window)
    m.line("near", (x0, -h, -h), (x1, -h, -h), width=1.4)
    m.line("near", (x0, -h, h), (x1, -h, h), width=1.4)
    m.line("near", (x0, -h, -h), (x0, -h, h), width=1.4)
    m.line("near", (x1, -h, -h), (x1, -h, h), width=1.4)
    m.circle("fan", (x0 - 0.35, 0, 0), 0.75, normal="x", width=1.6)
    for k in range(5):                                                          # flow straightener grid
        t = -h + (k + 1) * 2 * h / 6
        m.line("grid", (x0 + 0.5, t, -h), (x0 + 0.5, t, h), width=0.8)
        m.line("grid", (x0 + 0.5, -h, t), (x0 + 0.5, h, t), width=0.8)
    m.line("balance", (0.9, 0, -h), (0.9, 0, h + 0.55), width=1.6)
    m.quad("wing", [(0.75, -0.3, 0.05), (1.05, -0.3, 0.1), (1.05, 0.3, 0.1), (0.75, 0.3, 0.05)], width=1.6)
    return m


# ---------------------------------------------------------------- 2D pictures
def bicycle_wheel(center, R=1.35):
    """Seen from above: a wheel lying flat, a curved wing on one side, a flat plate on the other. Schematic."""
    c = np.array(center)
    rim = Circle(radius=R, color=STRUCT_ACTIVE, stroke_width=2.5).move_to(c)
    spokes = VGroup(*[Line(c, c + R * np.array([np.cos(a), np.sin(a), 0]), color=STRUCT_DIM, stroke_width=1)
                      for a in np.linspace(0, TAU, 16, endpoint=False)])
    plate = Rectangle(width=0.1, height=0.62, fill_color=FG, fill_opacity=1, stroke_width=0).move_to(c + LEFT * R)
    wing = airfoil(0.8, 0.15, 0.07).rotate(PI / 2).move_to(c + RIGHT * (R + 0.02))
    return VGroup(rim, spokes, plate, wing)


def lift_curve(ar, a0=3.0):
    """Schematic lift coefficient from thin-airfoil theory with the lifting-line aspect-ratio correction."""
    return lambda a: 2 * PI * np.radians(a + a0) / (1 + 2 / ar)


def planform(ar, area=1.6, color=STRUCT_ACTIVE):
    span = np.sqrt(ar * area)
    r = Rectangle(width=span, height=area / span, stroke_color=color, stroke_width=2, fill_color=SLATE,
                  fill_opacity=1)
    return r


def wing_flow(alpha_deg=6.0, mu=-0.04 + 0.13j, n=600, span=(-4.6, 4.6, -4.0, 4.0), levels=()):
    """Exact potential flow past a Joukowski wing with the Kutta condition. Returns streamlines, the wing outline and
    a speed function, rotated so the free stream is horizontal and the wing sits nose-up at alpha."""
    import contourpy
    al = np.radians(alpha_deg)
    a = abs(1 - mu)
    beta = -np.angle(1 - mu)
    G = 4 * PI * a * np.sin(al + beta)
    rot = np.exp(1j * al)

    def z_of(zeta):
        r = np.sqrt(zeta * zeta - 4 + 0j)
        z1, z2 = (zeta + r) / 2, (zeta - r) / 2
        return np.where(np.abs(z1 - mu) >= np.abs(z2 - mu), z1, z2)

    def w(z):
        q = z - mu
        return q * np.exp(-1j * al) + a * a * np.exp(1j * al) / q + 1j * G / (2 * PI) * np.log(q)

    def speed(zeta):
        z = z_of(zeta)
        q = z - mu
        dw = np.exp(-1j * al) - a * a * np.exp(1j * al) / q ** 2 + 1j * G / (2 * PI * q)
        return np.abs(dw / (1 - 1 / (z * z)))

    x0, x1, y0, y1 = span
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n))
    z = z_of((X + 1j * Y) * rot)
    psi = np.ma.array(np.imag(w(z)), mask=np.abs(z - mu) < a * 1.0005)
    gen = contourpy.contour_generator(X, Y, psi.filled(np.nan))
    psi0 = G / (2 * PI) * np.log(a)
    lines = [seg for lv in psi0 + np.asarray(levels) for seg in gen.lines(lv) if len(seg) > 8]
    t = np.linspace(0, TAU, 400)
    zc = mu + a * np.exp(1j * t)
    foil = (zc + 1 / zc) / rot
    return lines, foil, (lambda px, py: speed((px + 1j * py) * rot))


FLOW_LEVELS = np.r_[-(0.07 + 3.3 * np.linspace(0, 1, 16) ** 1.3)[::-1], 0.0, 0.07 + 3.3 * np.linspace(0, 1, 16) ** 1.3]


def streamline_art(center, S=0.8, RX=3.1, RY=2.6, step=2, base=1.3):
    """Glowing streamlines bunching over a curved wing in a soft oval: cyan where the air is slow, emerald where it
    runs fastest (the lift). Exact potential flow, an illustration of the idea, not the Wrights' measurement."""
    lines, foil, speed = wing_flow(levels=FLOW_LEVELS)
    c = np.array(center)
    field = VGroup()
    for seg in lines:                    # each streamline in short runs (few mobjects, fast to render and move)
        seg = seg[::step]
        run = []
        for j in range(len(seg)):
            x, y = seg[j]
            e = (x * S / RX) ** 2 + (y * S / RY) ** 2
            if e <= 1:
                run.append((x, y, e))
            if run and (e > 1 or len(run) >= 7 or j == len(seg) - 1):
                if len(run) >= 2:
                    xs = np.array([r_[0] for r_ in run])
                    ys = np.array([r_[1] for r_ in run])
                    em = float(np.mean([r_[2] for r_ in run]))
                    hot = float(np.clip((speed(xs.mean(), ys.mean()) - 1.0) / 0.45, 0, 1) ** 0.8)
                    col = interpolate_color(ManimColor(STRUCT_ACTIVE), ManimColor(EMERALD), hot)
                    ln = VMobject(stroke_color=col, stroke_width=base + 1.4 * hot).set_points_as_corners(
                        [c + S * np.array([xx, yy, 0]) for xx, yy in zip(xs, ys)])
                    ln.set_stroke(opacity=0.9 * (1 - em ** 2.2))
                    field.add(ln)
                run = [run[-1]] if e <= 1 else []
    halo = field.copy().set_stroke(width=6).set_stroke(opacity=0.06)
    wing = Polygon(*[c + S * np.array([p.real, p.imag, 0]) for p in foil[::2]], stroke_color=STRUCT_ACTIVE,
                   stroke_width=1.6, fill_color=SLATE, fill_opacity=1)
    return VGroup(halo, field, wing)


def airflow_dots(x0, x1, ys, speed_tracker, color=STRUCT_ACTIVE, n=34, seed=1, r=0.025, peak=0.85):
    """Particles drifting left to right between x0 and x1 at a speed read from a ValueTracker (ramp it, never jump)."""
    rng = np.random.default_rng(seed)
    pts = VGroup(*[Dot(P(rng.uniform(x0, x1), rng.uniform(*ys)), radius=r, color=color, fill_opacity=0.85)
                   for _ in range(n)])

    edge = max(0.3, 0.08 * (x1 - x0))

    def upd(m, dt):
        v = speed_tracker.get_value()
        for d in m:
            d.shift(RIGHT * v * dt)
            if d.get_x() > x1:
                d.move_to(P(x0, rng.uniform(*ys)))
            x = d.get_x()                      # fade in and out at the ends, so the wrap-around is invisible
            d.set_fill(opacity=peak * float(np.clip(min(x - x0, x1 - x) / edge, 0, 1)))
    pts.add_updater(upd)
    return pts


def silhouette_737(scale=1.0, color=STRUCT_ACTIVE):
    """Front view of an airliner (schematic): fuselage circle, wings, engines, tail fin."""
    g = VGroup(Circle(radius=0.32, color=color, stroke_width=2),
               Line(P(-2.0, -0.12), P(-0.3, 0.02), color=color, stroke_width=2),
               Line(P(0.3, 0.02), P(2.0, -0.12), color=color, stroke_width=2),
               Circle(radius=0.13, color=color, stroke_width=1.6).move_to(P(-0.9, -0.25)),
               Circle(radius=0.13, color=color, stroke_width=1.6).move_to(P(0.9, -0.25)),
               Line(P(0, 0.32), P(0, 1.05), color=color, stroke_width=2),
               Line(P(-0.65, 0.18), P(0.65, 0.18), color=color, stroke_width=1.4))
    return g.scale(scale)


def f1_car(scale=1.0, color=STRUCT_ACTIVE):
    """Side view of a single-seat racing car (schematic)."""
    body = Polygon(P(-1.9, -0.05), P(-1.2, 0.0), P(-0.2, 0.18), P(0.2, 0.42), P(0.6, 0.42), P(0.9, 0.22),
                   P(1.7, 0.2), P(1.9, 0.0), P(1.9, -0.12), P(-1.9, -0.12), color=color, stroke_width=1.8,
                   fill_color=SLATE, fill_opacity=1)
    rear_wing = VGroup(Line(P(1.65, 0.2), P(1.65, 0.62), color=color, stroke_width=1.8),
                       Line(P(1.45, 0.66), P(1.98, 0.66), color=color, stroke_width=2.4))
    front_wing = Line(P(-2.05, -0.14), P(-1.5, -0.14), color=color, stroke_width=2.4)
    wheels = VGroup(Circle(radius=0.27, color=color, stroke_width=1.8, fill_color=DARK_BG, fill_opacity=1)
                    .move_to(P(-1.15, -0.12)),
                    Circle(radius=0.3, color=color, stroke_width=1.8, fill_color=DARK_BG, fill_opacity=1)
                    .move_to(P(1.2, -0.12)))
    return VGroup(body, rear_wing, front_wing, wheels).scale(scale)


def tower(scale=1.0, color=STRUCT_ACTIVE):
    """A stepped supertall tower (schematic): setbacks spiralling up to a spire."""
    steps = [(1.0, 0.0), (0.84, 0.9), (0.68, 1.7), (0.52, 2.4), (0.38, 3.0), (0.25, 3.5), (0.14, 3.9)]
    g = VGroup()
    for (w, y0), (_, y1) in zip(steps, steps[1:] + [(0.0, 4.3)]):
        g.add(Rectangle(width=w, height=y1 - y0, color=color, stroke_width=1.6, fill_color=SLATE,
                        fill_opacity=1).move_to(P(0, (y0 + y1) / 2)))
    g.add(Line(P(0, 4.3), P(0, 5.0), color=color, stroke_width=1.6))
    return g.scale(scale)


def try_rig(center=ORIGIN, s=1.0):
    """The cardboard tunnel: a box fan, a box open at both ends, a ruler balanced on a pencil across the top, a
    curved card wing on one end and a flat card on the other."""
    c = np.array(center)
    box = Rectangle(width=4.4, height=1.4, color=STRUCT_ACTIVE, stroke_width=2, fill_color=SLATE,
                    fill_opacity=0.35).move_to(c + RIGHT * 0.6)
    fan = VGroup(Square(1.7, color=FG, stroke_width=1.8), Circle(radius=0.7, color=FG, stroke_width=1.4),
                 *[Line(ORIGIN, 0.7 * np.array([np.cos(a), np.sin(a), 0]), color=FG, stroke_width=1)
                   for a in np.linspace(0, TAU, 8, endpoint=False)]).move_to(box.get_left() + LEFT * 1.0)
    ruler = Rectangle(width=2.6, height=0.1, fill_color=GOLD, fill_opacity=1, stroke_width=0) \
        .move_to(box.get_top() + UP * 0.55 + RIGHT * 0.2)
    pencil = Triangle(color=FG, fill_color=FG, fill_opacity=1).scale(0.13).move_to(ruler.get_center() + DOWN * 0.13)
    s1 = Line(ruler.get_left() + RIGHT * 0.25, ruler.get_left() + RIGHT * 0.25 + DOWN * 1.15, color=FG,
              stroke_width=1)
    s2 = Line(ruler.get_right() + LEFT * 0.25, ruler.get_right() + LEFT * 0.25 + DOWN * 1.15, color=FG,
              stroke_width=1)
    wing = airfoil(0.75, 0.12, 0.05).move_to(s1.get_end() + DOWN * 0.04)
    card = Rectangle(width=0.06, height=0.45, fill_color=FG, fill_opacity=1, stroke_width=0) \
        .move_to(s2.get_end() + DOWN * 0.2)
    labs = VGroup(label("box fan", 13).next_to(fan, UP, buff=0.12),
                  label("cardboard box, open at both ends", 13, STRUCT_ACTIVE).next_to(box, DOWN, buff=0.12),
                  label("ruler on a pencil", 13).next_to(ruler, UP, buff=0.32),
                  label("card wing", 12, FAINT).next_to(wing, DOWN, buff=0.12).shift(LEFT * 0.1),
                  label("flat card", 12, FAINT).next_to(card, DOWN, buff=0.1))
    g = VGroup(box, fan, ruler, pencil, s1, s2, wing, card, labs).scale(s, about_point=c)
    g.box, g.fan, g.ruler, g.wing, g.card, g.labs, g.pencil, g.strings = box, fan, ruler, wing, card, labs, pencil, \
        VGroup(s1, s2)
    return g


class WindTunnelV2(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["Missing Lift", "The Dunes", "The Equation", "A Bicycle", "The Box", "The Balance", "200 Wings",
                "The Answer", "1902", "Today", "Try It", "The Box Again"]

    # NIGHTLY.md 4b: the 0.7 s breath alone runs far above 145 WPM paced at speed 0.93, so each line waits a longer
    # default silence (counted from the previous clip's end, animations included), as in I016 and I020.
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
        self.missing_lift()
        self.the_dunes()
        self.the_equation()
        self.a_bicycle()
        self.the_box()
        self.the_balance()
        self.two_hundred()
        self.the_answer()
        self.glider_1902()
        self.today()
        self.try_it()
        self.box_again()

    # ---------------------------------------------------------------- 0 the puzzle on screen first
    def missing_lift(self):
        self.chapter(0)
        cam = Cam3D(yaw=-32, pitch=16, dist=90, scale=0.17, center=(-1.6, 0.35, 0))
        model = glider_model()
        drift = {"t": 0.0}

        def view():
            return model.render(cam, colors={"elevator": STRUCT_ACTIVE}, dim=("struts", "booms"), solid=0.85,
                                solid_groups=("lower", "upper", "elevator"))
        glider = always_redraw(view)
        tick = Dot(radius=0.001, fill_opacity=0)

        def sway(m, dt):
            drift["t"] += dt
            cam.yaw.set_value(-32 + 6 * np.sin(drift["t"] / 7))
        tick.add_updater(sway)
        ground = Line(P(-6.4, -2.55), P(3.4, -2.55), color=STRUCT_DIM, stroke_width=1.2)
        anchor = P(-1.2, -2.55)
        tethers = always_redraw(lambda: VGroup(
            Line(cam.project((-11, -3.5, 0)), anchor, color=FAINT, stroke_width=1),
            Line(cam.project((11, -3.5, 0)), anchor, color=FAINT, stroke_width=1)))
        wind_v = ValueTracker(0.0)
        air = airflow_dots(-6.6, 3.6, (-2.3, 3.1), wind_v, color=STRUCT_ACTIVE, n=40, seed=3, r=0.02, peak=0.4)
        span_lab = always_redraw(lambda: label("22 ft", 13, FAINT).move_to(cam.project((0, -3.5, -1.6))))
        sch = tag("1901 glider, flown as a kite · schematic, proportions approximate", 11).move_to(P(-1.6, -3.0))
        self.add(air, tick)
        self.say("Here's a glider, twenty-two feet from tip to tip, flying as a kite on a sand dune. It was designed "
                 "with the best published numbers to lift itself and a pilot.")
        self.play(FadeIn(glider), FadeIn(ground), FadeIn(tethers), FadeIn(sch), run_time=1.4)
        self.play(wind_v.animate.set_value(1.6), FadeIn(span_lab), run_time=1.8, rate_func=smooth)
        self.hold(sch)

        top = cam.project((0, 0, 4.7))
        x_arrow = 3.2
        pred = dashed_arrow(P(x_arrow, -0.9), P(x_arrow, 2.6), CORAL, 3)
        pred_t = MathTex(r"250\ \text{lb}", font_size=34, color=CORAL).next_to(pred, RIGHT, buff=0.18).shift(UP * 0.9)
        pred_c = label("predicted", 12, CORAL).next_to(pred_t, DOWN, buff=0.1).align_to(pred_t, LEFT)
        real = arrow(P(x_arrow + 1.7, -0.9), P(x_arrow + 1.7, 0.5), EMERALD, 5, glowing=True)
        real_t = MathTex(r"\approx 100\ \text{lb}", font_size=34, color=EMERALD).next_to(real, RIGHT, buff=0.15)
        real_c = label("measured", 12, EMERALD).next_to(real_t, DOWN, buff=0.1).align_to(real_t, LEFT)
        base = Line(P(x_arrow - 0.4, -0.9), P(x_arrow + 2.6, -0.9), color=STRUCT_DIM, stroke_width=1)
        self.say("By those numbers, a fifteen mile an hour wind should hold up two hundred and fifty pounds. In that "
                 "wind, it could barely lift its own hundred.")
        self.play(Create(base), Create(pred), run_time=1.0)
        self.play(FadeIn(pred_t), FadeIn(pred_c), run_time=0.6)
        self.cue("By those numbers, a fifteen mile an hour wind should hold up two hundred and fifty pounds.")
        self.play(GrowArrow(real[2]), FadeIn(real[:2]), run_time=1.0)
        self.fill(FadeIn(real_t), FadeIn(real_c))
        self.beat()

        gapb = Brace(VGroup(Line(P(x_arrow + 2.75, 0.5), P(x_arrow + 2.75, 2.6))), RIGHT, color=GOLD)
        gapb.move_to(P(x_arrow + 3.0, 1.55))
        q = MathTex(r"?", font_size=60, color=GOLD).next_to(gapb, RIGHT, buff=0.08)
        if q.get_right()[0] > 6.7:
            VGroup(gapb, q).shift(LEFT * (q.get_right()[0] - 6.7))
        self.say("Two careful builders, the best numbers available. So where did the lift go?")
        self.play(GrowFromCenter(gapb), FadeIn(q, scale=1.3), run_time=1.0)
        self.beat()

        self.say("The glider belonged to two bicycle makers from Dayton, Ohio. Wilbur and Orville Wright had built it "
                 "from the same tables every designer of flying machines used.")
        w = dark_silhouette(0.42).move_to(P(-5.5, 1.9))
        o = dark_silhouette(0.42).move_to(P(-4.3, 1.9))
        names = VGroup(label("Wilbur", 12).next_to(w, DOWN, buff=0.08), label("Orville", 12).next_to(o, DOWN, buff=0.08))
        stag = tag("silhouettes stylised, not likenesses", 10).next_to(names, DOWN, buff=0.08).align_to(names, LEFT)
        self.play(FadeIn(w), FadeIn(o), run_time=1.0)
        self.fill(FadeIn(names), FadeIn(stag))
        self.people = VGroup(w, o, names, stag)

        box = VGroup(Rectangle(width=2.6, height=0.6, color=STRUCT_ACTIVE, stroke_width=1.8),
                     label("about 6 ft", 12, FAINT)).move_to(P(4.4, -2.0))
        box[1].next_to(box[0], DOWN, buff=0.1)
        self.say("Finding the mistake took them a single autumn, and a wooden box about six feet long.")
        self.play(FadeIn(box[0], shift=UP * 0.2), run_time=1.0)
        self.fill(FadeIn(box[1]), Indicate(box[0], color=GOLD, scale_factor=1.05))
        self.section_pause()
        tick.clear_updaters()
        self.remove(tick)
        self.glider_cam, self.glider_model = cam, model

    # ---------------------------------------------------------------- 1 the dunes, 1900 and 1901
    def the_dunes(self):
        self.chapter(1)
        self.clear(run_time=0.8)
        dunes = VMobject(color=STRUCT_DIM, stroke_width=1.6).set_points_smoothly(
            [P(-6.8, -2.3), P(-4.2, -1.6), P(-1.6, -2.2), P(1.2, -1.75), P(4.0, -2.35), P(6.8, -1.95)])
        place = label("Kill Devil Hills, North Carolina", 16, FG).move_to(P(0, 3.15))
        yr = MathTex(r"1901", font_size=40, color=FG).next_to(place, DOWN, buff=0.15)
        wind_v = ValueTracker(0.0)
        air = airflow_dots(-6.8, 6.8, (-1.4, 2.4), wind_v, color=STRUCT_ACTIVE, n=36, seed=5, r=0.02, peak=0.45)
        gcam = Cam3D(yaw=-28, pitch=14, dist=90, scale=0.12, center=(0.0, 0.6, 0))
        kite = glider_model().render(gcam, dim=("struts", "booms"), solid=0.85,
                                     solid_groups=("lower", "upper", "elevator"))
        self.add(air)
        self.say("This was the summer of 1901, at Kill Devil Hills, on the North Carolina coast. The brothers came "
                 "for the steady wind and the soft sand.")
        self.play(Create(dunes), FadeIn(place), FadeIn(yr), FadeIn(kite, shift=UP * 0.2), run_time=1.4)
        self.fill(wind_v.animate.set_value(1.4), kite.animate.shift(LEFT * 0.4 + UP * 0.15), rate_func=smooth)

        g00 = VGroup(planform(17 / 5, 1.0).move_to(P(-3.6, 0.6)), label("1900", 14, FG))
        g00[1].next_to(g00[0], UP, buff=0.15)
        g00t = label("lifted less than their sums", 12, CORAL).next_to(g00[0], DOWN, buff=0.15)
        self.say("It wasn't the first disappointment. Their 1900 glider had also lifted less than their sums "
                 "promised, and they'd flown it mostly as a kite.")
        self.play(FadeOut(kite), FadeIn(g00, shift=UP * 0.15), run_time=1.0)
        self.fill(FadeIn(g00t))

        w01 = planform(GLIDER01_SPAN / GLIDER01_CHORD, 1.0 * 290 / 165).move_to(P(2.2, 0.6))
        l01 = label("1901", 14, FG).next_to(w01, UP, buff=0.15)
        sec_c = ValueTracker(1 / 12)
        sec = always_redraw(lambda: airfoil(2.2, sec_c.get_value() * 1.6, 0.03).move_to(P(2.2, -1.0)))
        sec_t = always_redraw(lambda: MathTex(r"1 : %d" % round(1 / sec_c.get_value()), font_size=30,
                                              color=STRUCT_ACTIVE).move_to(P(4.1, -0.95)))
        self.say("In 1901 they made the wing bigger and gave it a deeper curve, about one in twelve, like Otto "
                 "Lilienthal's. On the dunes, they flattened it back toward one in eighteen.")
        self.play(FadeIn(w01, scale=0.85), FadeIn(l01), run_time=1.4, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeIn(sec), FadeIn(sec_t), run_time=0.8)
        self.cue("In 1901 they made the wing bigger and gave it a deeper curve, about one in twelve, like Otto "
                 "Lilienthal's.")
        cl = callout("Otto Lilienthal, German glider pioneer", STRUCT_ACTIVE, 22).move_to(P(-3.0, -2.9))
        self.play(FadeIn(cl), run_time=0.6)
        self.fill(sec_c.animate.set_value(1 / 18))

        third = VGroup(Rectangle(width=0.5, height=1.8, color=CORAL, stroke_width=2).move_to(P(5.6, 0.7)),
                       Rectangle(width=0.5, height=0.6, color=EMERALD, stroke_width=0, fill_color=EMERALD,
                                 fill_opacity=0.55).move_to(P(5.6, 0.1)))
        third_t = MathTex(r"\tfrac{1}{3}", font_size=40, color=EMERALD).next_to(third, DOWN, buff=0.15)
        self.say("It still lifted only about a third of what they'd calculated.")
        self.play(FadeIn(third[0]), FadeOut(cl), run_time=0.8)
        self.fill(GrowFromEdge(third[1], DOWN), FadeIn(third_t))
        self.beat()

        rec = VGroup(serif("Men would not fly in a thousand years.", 30, FG, italic=True),
                     tag("Wilbur, as Orville remembered it years later (other tellings: not within our lifetime)", 12))
        rec.arrange(DOWN, buff=0.18).move_to(P(0, -2.95))
        self.say("Years later, Orville remembered his brother saying that men wouldn't fly in a thousand years.")
        self.play(VGroup(g00, g00t).animate.set_opacity(0.35), run_time=0.7)
        self.fill(FadeIn(rec, shift=UP * 0.1))
        self.section_pause()

    # ---------------------------------------------------------------- 2 the equation and the toy card
    def the_equation(self):
        self.chapter(2)
        self.clear(run_time=0.8)
        eq = MathTex("L", "=", "k", r"\;\;S\;\;", "V^2", r"\;\;C_L", font_size=72, color=FG).move_to(P(0, 2.1))
        labs = VGroup(label("lift", 13, FAINT).next_to(eq[0], DOWN, buff=0.3),
                      label("constant", 13, FAINT).next_to(eq[2], DOWN, buff=0.3),
                      label("area", 13, FAINT).next_to(eq[3], DOWN, buff=0.62),
                      label("speed squared", 13, FAINT).next_to(eq[4], DOWN, buff=0.3),
                      label("lift coefficient", 13, FAINT).next_to(eq[5], DOWN, buff=0.62))
        self.say("To see what went wrong, let's look at the sums they trusted. Every designer worked from one "
                 "equation for lift.")
        self.fill(Write(eq))
        self.say("Lift is a constant, times the wing's area, times the speed squared, times a lift coefficient. "
                 "The coefficient depends on the wing's shape and its angle to the wind.")
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.08) for l in labs[:4]], lag_ratio=0.6), run_time=3.2)
        self.cue("Lift is a constant, times the wing's area, times the speed squared, times a lift coefficient.")
        self.fill(FadeIn(labs[4], shift=UP * 0.08), eq[5].animate.set_color(STRUCT_ACTIVE))

        tbl = VGroup(*[VGroup(*[Line(ORIGIN, RIGHT * 0.5, color=STRUCT_DIM, stroke_width=2).shift(RIGHT * 0.68 * j)
                                for j in range(4)]).shift(DOWN * 0.22 * i) for i in range(5)])
        tbl = VGroup(SurroundingRectangle(tbl, color=STRUCT_ACTIVE, stroke_width=1.2, buff=0.18), tbl) \
            .move_to(P(3.6, -0.9))
        tbl_t = label("lift tables · Lilienthal", 12, STRUCT_ACTIVE).next_to(tbl, DOWN, buff=0.12)
        kval = MathTex(r"k = 0.005", font_size=44, color=GOLD).move_to(P(-3.6, -0.8))
        k_t = label("used since the 1700s · named for John Smeaton", 12, FAINT).next_to(kval, DOWN, buff=0.15)
        self.say("The lift coefficients came from tables, most famously Lilienthal's. The constant came from a "
                 "value used since the seventeen hundreds, named after the English engineer John Smeaton.")
        self.play(FadeIn(tbl), FadeIn(tbl_t), run_time=1.0)
        self.cue("The lift coefficients came from tables, most famously Lilienthal's.")
        self.fill(eq[2].animate.set_color(GOLD), FadeIn(kval), FadeIn(k_t))
        cl = callout("the Smeaton coefficient", GOLD, 24).next_to(k_t, DOWN, buff=0.25)
        self.play(FadeIn(cl), run_time=0.6)
        self.section_pause()

        # the toy world: a one-foot square of card held flat to the wind
        self.play(FadeOut(VGroup(labs, tbl, tbl_t, k_t, cl)), eq.animate.scale(0.6).move_to(P(-3.9, 3.0)),
                  kval.animate.move_to(P(-3.9, 2.25)).scale(0.8), run_time=1.2)
        sq_c = P(0.4, 0.1)
        card = VGroup(Square(1.7, color=FG, stroke_width=2.5, fill_color=SLATE, fill_opacity=0.9).move_to(sq_c))
        card_iso = card.copy().apply_matrix([[0.45, 0, 0], [0.35, 1, 0], [0, 0, 1]]).move_to(sq_c)
        dims = VGroup(label("1 ft", 12, FAINT).next_to(card_iso, DOWN, buff=0.15),
                      label("1 ft", 12, FAINT).next_to(card_iso, RIGHT, buff=0.12))
        v = ValueTracker(0.0)
        air = airflow_dots(-6.4, sq_c[0] - 0.45, (-0.9, 1.1), v, color=STRUCT_ACTIVE, n=26, seed=7, r=0.03)
        self.add(air)
        self.say("To feel what that constant means, take a square of card one foot on each side, and hold it flat "
                 "against the wind.")
        self.play(FadeIn(card_iso), run_time=1.0)
        self.fill(FadeIn(dims), v.animate.set_value(1.2), rate_func=smooth)

        push = arrow(sq_c + RIGHT * 0.5, sq_c + RIGHT * 1.6, FG, 4)
        f1 = MathTex(r"0.005 \times 1 \times 1^2 = 0.005\ \text{lb}", font_size=36, color=FG).move_to(P(3.1, -1.9))
        f1[0][0:5].set_color(GOLD)
        mph1 = MathTex(r"1\ \text{mph}", font_size=30, color=STRUCT_ACTIVE).move_to(P(-4.6, -1.3))
        self.say("The constant says how hard the air pushes on that square at one mile an hour. The old value was "
                 "five thousandths of a pound.")
        self.play(FadeIn(mph1), GrowArrow(push), run_time=1.0)
        self.fill(Write(f1))

        f2 = MathTex(r"0.005 \times 1 \times 20^2 = 2\ \text{lb}", font_size=36, color=FG).move_to(P(3.1, -1.9))
        f2[0][0:5].set_color(GOLD)
        f2[0][-3:].set_color(EMERALD)
        mph20 = MathTex(r"20\ \text{mph}", font_size=30, color=STRUCT_ACTIVE).move_to(mph1)
        push2 = arrow(sq_c + RIGHT * 0.5, sq_c + RIGHT * 3.0, EMERALD, 5, glowing=True)
        self.say("Speed it up to twenty miles an hour, and the push grows with the square of the speed. Twenty times "
                 "twenty is four hundred, so the push becomes two pounds.")
        self.play(FadeTransform(mph1, mph20), v.animate.set_value(3.2), run_time=1.6, rate_func=smooth)
        self.cue("Speed it up to twenty miles an hour, and the push grows with the square of the speed.")
        self.fill(TransformMatchingTex(f1, f2), ReplacementTransform(push, push2))
        self.card_bits = VGroup(card_iso, dims, push2, f2, mph20)

        self.say("That square of card will come back. It's the key to how the Wrights escaped the problem.")
        self.fill(Indicate(card_iso, color=GOLD, scale_factor=1.06))

        suspects = VGroup(label("the constant", 15, GOLD), label("the tables", 15, STRUCT_ACTIVE),
                          label("the glider", 15, FG)).arrange(RIGHT, buff=1.0).move_to(P(0.6, 2.5))
        qs = VGroup(*[MathTex(r"?", font_size=34, color=CORAL).next_to(s, DOWN, buff=0.12) for s in suspects])
        self.say("Here's the bottleneck. If the glider falls short, the fault could be the constant, the tables, or "
                 "the glider. From the dunes, there's no way to tell which.")
        self.play(FadeOut(self.card_bits), FadeOut(air), FadeOut(eq), FadeOut(kval), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in suspects], lag_ratio=0.5), run_time=1.8)
        self.fill(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=0.4))
        self.section_pause()

    # ---------------------------------------------------------------- 3 Chanute, Chicago, the bicycle wheel
    def a_bicycle(self):
        self.chapter(3)
        self.clear(run_time=0.8)
        ch = dark_silhouette(0.5).move_to(P(-4.4, 1.0))
        ch_t = VGroup(label("Octave Chanute", 14, FG), tag("civil engineer · Progress in Flying Machines, 1894", 11),
                      tag("silhouette stylised, not a likeness", 10)).arrange(DOWN, buff=0.08).next_to(ch, DOWN, 0.15)
        self.say("Octave Chanute, an engineer and the leading writer on flying machines, urged them to keep going. "
                 "That August, he invited Wilbur to speak to engineers in Chicago.")
        self.play(FadeIn(ch), run_time=1.0)
        self.fill(FadeIn(ch_t))

        hall = VGroup(label("Western Society of Engineers · Chicago", 14, STRUCT_ACTIVE),
                      MathTex(r"\text{18 September } 1901", font_size=30, color=FG)).arrange(DOWN, buff=0.12) \
            .move_to(P(2.0, 2.2))
        claim = serif("“the published figures don't match the glider”", 24, CORAL, italic=True).move_to(P(2.0, 1.0))
        claim_t = tag("our summary, not a quotation", 11).next_to(claim, DOWN, buff=0.1)
        self.say("In September, Wilbur told them that the published figures didn't match what their glider did. Back "
                 "in Dayton, he and Orville set out to find out why.")
        self.play(FadeIn(hall, shift=DOWN * 0.1), run_time=1.0)
        self.fill(FadeIn(claim), FadeIn(claim_t))
        self.section_pause()

        self.play(FadeOut(VGroup(ch, ch_t, hall, claim, claim_t)), run_time=0.7)
        wc = P(0.0, 0.2)
        wheel = bicycle_wheel(wc)
        lab = VGroup(label("flat plate", 13, FG).next_to(wheel[2], LEFT, buff=0.3),
                     label("curved wing", 13, STRUCT_ACTIVE).next_to(wheel[3], RIGHT, buff=0.3))
        sch = tag("schematic, seen from above · Dayton, autumn 1901", 11).move_to(P(0, -2.65))
        self.say("Their first test used a bicycle. They fixed a spare wheel flat on the handlebars, with a small "
                 "curved wing on one side and a flat plate on the other.")
        self.play(Create(wheel[0]), Create(wheel[1]), FadeIn(sch), run_time=1.4)
        self.fill(FadeIn(wheel[2]), FadeIn(wheel[3]), FadeIn(lab))

        air_v = ValueTracker(0.0)
        rng = np.random.default_rng(11)
        streaks = VGroup(*[Line(ORIGIN, DOWN * 0.3, color=STRUCT_DIM, stroke_width=2)
                           .move_to(P(rng.uniform(-3.4, 3.4), rng.uniform(-2.2, 3.0))) for _ in range(26)])

        def fall(m, dt):
            for s_ in m:
                s_.shift(DOWN * air_v.get_value() * dt)
                if s_.get_y() < -2.3:
                    s_.move_to(P(rng.uniform(-3.4, 3.4), 3.1))
                y = s_.get_y()
                s_.set_stroke(opacity=float(np.clip(min(3.1 - y, y + 2.3) / 0.6, 0, 1)))
        streaks.add_updater(fall)
        ride = arrow(P(-5.2, -1.4), P(-5.2, -0.3), FG, 3)
        ride_t = label("riding this way", 12, FAINT).next_to(ride, DOWN, buff=0.1)
        bal = label("if the table is right: the wheel holds still", 13, FG).move_to(P(0, -2.2))
        self.add(streaks)
        self.say("Ride into still air, and the wind pushes on both. If Lilienthal's table was right, the wheel should "
                 "hold still.")
        self.play(air_v.animate.set_value(2.4), GrowArrow(ride), FadeIn(ride_t), run_time=1.8, rate_func=smooth)
        self.fill(FadeIn(bal))

        bal2 = label("measured: the wheel swings round", 13, CORAL).move_to(bal)
        self.say("Instead it swung round toward the plate. The wing was giving far less lift than the table said.")
        self.play(FadeOut(lab), FadeTransform(bal, bal2), run_time=0.6)
        self.fill(Rotate(wheel, 0.65, about_point=wc), rate_func=smooth)

        self.say("But a bumpy street and gusts made a poor laboratory. They needed wind they could control.")
        self.fill(air_v.animate.set_value(0.0), wheel.animate.set_stroke(opacity=0.4), rate_func=smooth)
        streaks.clear_updaters()
        self.section_pause()

    # ---------------------------------------------------------------- 4 the box
    def the_box(self):
        self.chapter(4)
        self.clear(run_time=0.8)
        cam = Cam3D(yaw=-24, pitch=20, dist=30, scale=1.15, center=(0.2, 0.15, 0))
        model = tunnel_model()
        show = {"fan": ValueTracker(0.0), "grid": ValueTracker(0.0), "bal": ValueTracker(0.0)}
        t_clock = {"t": 0.0}

        def view():
            return model.render(cam, colors={"glass": STRUCT_DIM, "grid": FAINT, "balance": FG, "wing": EMERALD},
                                solid=0.35, solid_groups=("box",),
                                opacity={"fan": show["fan"].get_value(), "grid": show["grid"].get_value(),
                                         "balance": show["bal"].get_value(), "wing": show["bal"].get_value()})
        box = always_redraw(view)
        tick = Dot(radius=0.001, fill_opacity=0)

        def sway(m, dt):
            t_clock["t"] += dt
            cam.yaw.set_value(-24 + 5 * np.sin(t_clock["t"] / 8))
        tick.add_updater(sway)
        self.add(tick)
        dims = always_redraw(lambda: VGroup(
            label("about 6 ft", 13, FAINT).move_to(cam.project((0, -0.67, -0.67)) + DOWN * 0.35),
            label("16 in square", 13, FAINT).move_to(cam.project((3.0, -0.67, 0.0)) + RIGHT * 1.35)))
        self.say("So in the autumn of 1901 they built a wooden box in the bicycle shop, about six feet long and "
                 "sixteen inches square inside.")
        self.play(FadeIn(box), run_time=1.4)
        self.fill(FadeIn(dims))

        v = ValueTracker(0.0)
        rng = np.random.default_rng(21)
        h = TUNNEL_IN / 12 / 2
        parts = [[rng.uniform(-3, 3), rng.uniform(-h * 0.9, h * 0.9), rng.uniform(-h * 0.9, h * 0.9)]
                 for _ in range(46)]
        flow = VGroup(*[Dot(radius=0.03, color=STRUCT_ACTIVE, fill_opacity=0.9) for _ in parts])

        def stream(m, dt):
            for p_, d in zip(parts, m):
                p_[0] += v.get_value() * dt
                if p_[0] > 3.0:
                    p_[0] = -3.0 + 0.6
                d.move_to(cam.project(p_))
                d.set_fill(opacity=0.9 * float(np.clip(min(p_[0] + 2.4, 3.0 - p_[0]) / 0.5, 0, 1)))
        flow.add_updater(stream)
        sch = tag("schematic, proportions approximate · fan belt-driven from the shop's engine", 11).move_to(P(0, -2.9))
        self.say("A fan at one end, driven by the shop's engine, pushed air through it at roughly twenty-five to "
                 "thirty miles an hour. A honeycomb straightener smoothed the flow.")
        self.play(show["fan"].animate.set_value(1.0), FadeIn(sch), run_time=1.0)
        self.add(flow)
        self.play(v.animate.set_value(2.2), run_time=2.0, rate_func=smooth)
        spd = MathTex(r"\approx 25\text{--}30\ \text{mph}", font_size=34, color=STRUCT_ACTIVE).move_to(P(-3.6, 2.5))
        self.cue("A fan at one end, driven by the shop's engine, pushed air through it at roughly twenty-five to "
                 "thirty miles an hour.")
        self.fill(show["grid"].animate.set_value(1.0), FadeIn(spd))

        bl = always_redraw(lambda: label("balance", 13, FG).move_to(cam.project((0.9, 0, 1.25)) + UP * 0.3))
        self.say("Inside sat small test wings cut from thin sheet steel, each one mounted on a balance made from "
                 "bicycle spokes and old hacksaw blades.")
        self.play(show["bal"].animate.set_value(1.0), run_time=1.2)
        self.fill(FadeIn(bl), cam.zoom.animate.set_value(1.12))
        self.section_pause()
        flow.clear_updaters()
        tick.clear_updaters()
        self.remove(tick)

    # ---------------------------------------------------------------- 5 the balance: k cancels
    def the_balance(self):
        self.chapter(5)
        self.clear(run_time=0.8)
        piv = P(-3.2, -0.6)
        th = ValueTracker(90.0)
        wing = airfoil(1.3, 0.11, 0.06).move_to(P(-3.2, 1.6))
        plates = VGroup(*[Rectangle(width=0.08, height=0.45, fill_color=FG, fill_opacity=1, stroke_width=0)
                          .move_to(P(-3.2 + dx, -1.9)) for dx in (-0.35, 0, 0.35)])
        axle = Line(P(-3.2, -2.3), P(-3.2, 2.2), color=STRUCT_DIM, stroke_width=1.5)
        dial = VGroup(Arc(radius=0.75, start_angle=15 * DEGREES, angle=150 * DEGREES, color=FG,
                          stroke_width=2).move_arc_center_to(P(-0.9, 0.9)),
                      *[Line(P(-0.9, 0.9) + 0.65 * np.array([np.cos(a), np.sin(a), 0]),
                             P(-0.9, 0.9) + 0.75 * np.array([np.cos(a), np.sin(a), 0]), color=FG, stroke_width=1.2)
                        for a in np.radians(np.arange(15, 166, 15))])
        needle = always_redraw(lambda: Line(P(-0.9, 0.9), P(-0.9, 0.9) + 0.72 * np.array(
            [np.cos(np.radians(th.get_value())), np.sin(np.radians(th.get_value())), 0]), color=GOLD, stroke_width=4))
        lift = arrow(P(-3.2, 1.75), P(-3.2, 2.8), EMERALD, 5, glowing=True)
        drag = arrow(P(-2.65, -1.9), P(-1.45, -1.9), FG, 4)
        labs = VGroup(label("test wing: lift", 13, EMERALD).next_to(lift, LEFT, buff=0.2),
                      label("flat plates: push", 13, FG).next_to(drag, DOWN, buff=0.18).shift(LEFT * 0.3))
        sch = tag("schematic of the lift balance (after NASA Glenn)", 11).move_to(P(-2.4, -3.0))
        self.say("Here is the clever part. The balance never measured the lift in pounds.")
        self.play(FadeIn(axle), FadeIn(wing), FadeIn(plates), FadeIn(sch), run_time=1.2)
        self.fill(FadeIn(dial), FadeIn(needle))

        self.say("Instead, it set the lift of the test wing against the push of the wind on flat plates, like our "
                 "square of card. The two forces turned a pointer until they matched.")
        self.play(GrowArrow(lift[2]), FadeIn(lift[:2]), FadeIn(labs[0]), run_time=1.0)
        self.play(GrowArrow(drag), FadeIn(labs[1]), run_time=1.0)
        self.cue("Instead, it set the lift of the test wing against the push of the wind on flat plates, like our "
                 "square of card.")
        self.fill(th.animate.set_value(58), rate_func=smooth)

        e1 = MathTex("L", "=", "k", r"\,S_w\,", "V^2", r"\,C_L", font_size=46, color=FG).move_to(P(3.0, 2.3))
        e2 = MathTex("D", "=", "k", r"\,S_p\,", "V^2", r"\cdot 1", font_size=46, color=FG).move_to(P(3.0, 1.3))
        e1[0].set_color(EMERALD)
        self.say("Write both forces with the same equation. The wing's lift has the constant and the speed squared, "
                 "and so does the push on the plates.")
        self.play(Write(e1), run_time=1.2)
        self.play(Write(e2), run_time=1.2)
        self.fill(e1[2].animate.set_color(GOLD), e2[2].animate.set_color(GOLD), e1[4].animate.set_color(STRUCT_ACTIVE),
                  e2[4].animate.set_color(STRUCT_ACTIVE))

        num = MathTex("k", r"\,S_w\,", "V^2", r"\,C_L", font_size=46, color=FG)
        den = MathTex("k", r"\,S_p\,", "V^2", r"\cdot 1", font_size=46, color=FG)
        bar = Line(LEFT, RIGHT, color=FG, stroke_width=2).set_width(max(num.width, den.width) + 0.15)
        frac = VGroup(num, bar, den).arrange(DOWN, buff=0.12)
        lhs = MathTex(r"\frac{L}{D} =", font_size=46, color=FG)
        ratio = VGroup(lhs, frac).arrange(RIGHT, buff=0.2).move_to(P(3.0, -0.4))
        for m in (num, den):
            m[0].set_color(GOLD)
            m[2].set_color(STRUCT_ACTIVE)
        strikes = VGroup(*[Line(m.get_corner(DL) + LEFT * 0.04, m.get_corner(UR) + RIGHT * 0.04, color=CORAL,
                                stroke_width=4) for m in (num[0], den[0], num[2], den[2])])
        self.say("Divide one by the other, and the constant cancels. So does the speed.")
        self.play(TransformFromCopy(VGroup(e1, e2), ratio), run_time=1.4)
        self.cue("Divide one by the other, and the constant cancels.")
        self.play(Create(strikes[0]), Create(strikes[1]), run_time=0.6)
        self.fill(Create(strikes[2]), Create(strikes[3]))
        self.beat()

        res = MathTex(r"C_L = \frac{S_p}{S_w}\,\sin\theta", font_size=52, color=EMERALD).move_to(P(3.0, -2.3))
        res_g = glow(SurroundingRectangle(res, color=EMERALD, buff=0.15, stroke_width=1.5), EMERALD)
        th_l = MathTex(r"\theta", font_size=34, color=GOLD).move_to(P(-0.9, 1.95))
        self.say("What's left is the lift coefficient, read straight from the pointer's angle and the sizes of the "
                 "wing and the plates.")
        self.play(Write(res), FadeIn(th_l), run_time=1.2)
        self.fill(Create(res_g), th.animate.set_value(48), rate_func=smooth)
        self.say("The doubtful constant had dropped out of the experiment entirely.")
        self.fill(VGroup(e1, e2).animate.set_opacity(0.3), Indicate(strikes, color=CORAL, scale_factor=1.05))
        self.section_pause()

    # ---------------------------------------------------------------- 6 two hundred wings
    def two_hundred(self):
        self.chapter(6)
        self.clear(run_time=0.8)
        grid = VGroup()
        for i in range(48):
            cam_ = 0.03 + 0.11 * ((i * 7) % 11) / 10
            thk = 0.03 + 0.06 * ((i * 5) % 7) / 6
            grid.add(airfoil(0.85, cam_, thk, width=1.4))
        grid.arrange_in_grid(rows=6, cols=8, buff=(0.45, 0.4)).move_to(P(0, 0.2))
        count = MathTex(r"200+\ \text{surfaces}", font_size=40, color=FG).move_to(P(0, 3.05))
        sub = label("nearly 50 measured from 0 to 45 degrees, every 2.5 degrees", 13, FAINT).move_to(P(0, -2.75))
        self.say("In about two months, toward the end of 1901, they tested more than two hundred surfaces. Nearly "
                 "fifty were measured at every angle from zero to forty-five degrees, in steps of two and a half.")
        self.play(LaggedStart(*[FadeIn(g, scale=0.7) for g in grid], lag_ratio=0.05), FadeIn(count), run_time=3.0)
        self.cue("In about two months, toward the end of 1901, they tested more than two hundred surfaces.")
        self.fill(*[g.animate.set_opacity(0.2) for j, g in enumerate(grid) if j % 4], FadeIn(sub))

        ax = Axes(x_range=[0, 14, 2], y_range=[0, 1.6, 0.4], x_length=6.0, y_length=3.8, tips=False,
                  axis_config={"color": STRUCT_DIM, "stroke_width": 1.5}).move_to(P(-2.3, 0.1))
        xl = label("angle to the wind", 12, FAINT).next_to(ax.x_axis, DOWN, buff=0.3)
        yl = label("lift coefficient", 12, FAINT).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.2)
        long_c = glow(ax.plot(lift_curve(AR_LILIENTHAL), x_range=[0, 14], color=EMERALD, stroke_width=3), EMERALD)
        short_c = ax.plot(lift_curve(AR_1901), x_range=[0, 14], color=CORAL, stroke_width=3)
        p_long = planform(AR_LILIENTHAL, 1.3, EMERALD).move_to(P(3.9, 1.6))
        p_short = planform(AR_1901, 1.3, CORAL).move_to(P(3.9, -0.4))
        l_long = label("long and narrow", 13, EMERALD).next_to(p_long, DOWN, buff=0.12)
        l_short = label("short and wide", 13, CORAL).next_to(p_short, DOWN, buff=0.12)
        same = tag("same area", 11).move_to(P(3.9, -1.45))
        note = tag("schematic curves from modern thin-wing theory, not the Wrights' own numbers", 11).move_to(P(0, -2.85))
        self.say("Curve by curve, a pattern emerged. A long, narrow wing lifted more than a short, wide one of the "
                 "same area.")
        self.play(FadeOut(grid), FadeOut(count), FadeOut(sub), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(note),
                  run_time=1.2)
        self.play(FadeIn(p_short), FadeIn(l_short), Create(short_c), run_time=1.6)
        self.fill(FadeIn(p_long), FadeIn(l_long), FadeIn(same), Create(long_c))

        sec_a = airfoil(1.6, 0.07, 0.12).move_to(P(3.9, -2.1)).set_stroke(CORAL)
        sec_b = airfoil(1.6, 0.07, 0.03).move_to(P(3.9, -2.1))
        self.say("Thin wings had less drag than thick ones, and a curve with its high point near the front beat a "
                 "simple arc.")
        self.play(FadeOut(same), FadeIn(sec_a), run_time=0.8)
        self.fill(Transform(sec_a, sec_b.set_stroke(EMERALD)))
        self.section_pause()

    # ---------------------------------------------------------------- 7 the answer
    def the_answer(self):
        self.chapter(7)
        self.clear(run_time=0.8)
        p_l = planform(AR_LILIENTHAL, 1.8, STRUCT_ACTIVE).move_to(P(-3.3, 1.7))
        p_w = planform(GLIDER01_SPAN / GLIDER01_CHORD, 1.8, CORAL).move_to(P(-3.3, -0.6))
        t_l = label("Lilienthal's test wing", 13, STRUCT_ACTIVE).next_to(p_l, UP, buff=0.15)
        t_w = label("the Wrights' 1901 wing", 13, CORAL).next_to(p_w, UP, buff=0.15)
        r_l = MathTex(r"\approx 6.5 : 1", font_size=32, color=STRUCT_ACTIVE).next_to(p_l, DOWN, buff=0.15)
        r_w = MathTex(r"\approx 3 : 1", font_size=32, color=CORAL).next_to(p_w, DOWN, buff=0.15)
        self.say("Now the bicycle shop could answer the dunes. Lilienthal's tables, it turned out, were largely sound "
                 "for the wing he had measured.")
        self.play(FadeIn(p_l), FadeIn(t_l), run_time=1.0)
        self.fill(p_l.animate.set_stroke(EMERALD, width=3))

        cl = callout("aspect ratio", STRUCT_ACTIVE, 26).move_to(P(-3.3, -2.5))
        self.say("But his test wing was long and narrow, its span about six and a half times its depth. The Wrights' "
                 "1901 wing was a little over three times, and it lifted less.")
        self.play(FadeIn(r_l), run_time=0.8)
        self.cue("But his test wing was long and narrow, its span about six and a half times its depth.")
        self.fill(FadeIn(p_w), FadeIn(t_w), FadeIn(r_w))
        self.say("Engineers call that ratio the aspect ratio. The old tables only held for wings shaped like "
                 "Lilienthal's.")
        self.fill(FadeIn(cl))

        old = MathTex(r"k = 0.005", font_size=56, color=FG).move_to(P(2.9, 2.0))
        cross = Line(old.get_corner(DL), old.get_corner(UR), color=CORAL, stroke_width=5)
        new = MathTex(r"k \approx 0.0033", font_size=56, color=EMERALD).move_to(P(2.9, 0.75))
        new_g = glow(Underline(new, color=EMERALD, buff=0.1), EMERALD)
        self.say("And the old constant was too big. Working back from their own glider measurements, the brothers "
                 "put the true value at about two-thirds of the old one.")
        self.play(Write(old), run_time=1.0)
        self.cue("And the old constant was too big.")
        self.play(Create(cross), run_time=0.6)
        self.fill(FadeIn(new, shift=DOWN * 0.1), Create(new_g))

        fac = MathTex(r"\frac{0.005}{0.0033} \approx 1.5", font_size=50, color=GOLD).move_to(P(2.9, -0.9))
        self.say("That alone made every prediction about one and a half times too high.")
        self.fill(Write(fac))
        self.beat()

        q = VGroup(serif("“Having set out with absolute faith in the existing scientific data,", 22, FG, italic=True),
                   serif("we were driven to doubt one thing after another …”", 22, FG, italic=True),
                   tag("Orville and Wilbur Wright, The Century Magazine, September 1908", 11))
        q.arrange(DOWN, buff=0.12).move_to(P(1.5, -2.55))
        self.say("Years later they wrote that they'd set out with absolute faith in the existing scientific data. "
                 "Then they were driven to doubt one thing after another.")
        self.play(FadeOut(cl), VGroup(p_l, p_w, t_l, t_w, r_l, r_w).animate.set_opacity(0.45), run_time=0.7)
        self.fill(FadeIn(q, shift=UP * 0.1))
        self.section_pause()

    # ---------------------------------------------------------------- 8 the 1902 glider and 1903
    def glider_1902(self):
        self.chapter(8)
        self.clear(run_time=0.8)
        span = ValueTracker(GLIDER01_SPAN)
        cam = Cam3D(yaw=-30, pitch=18, dist=110, scale=0.15, center=(-0.6, 0.5, 0))
        t_clock = {"t": 0.0}

        def area_chord(s):
            a = GLIDER01_AREA + (305 - GLIDER01_AREA) * (s - GLIDER01_SPAN) / (GLIDER02_SPAN - GLIDER01_SPAN)
            return (a / 2) / s                     # two wings share the area

        def view():
            s = span.get_value()
            return glider_model(s, area_chord(s)).render(cam, dim=("struts", "booms"), solid=0.85,
                                                          solid_groups=("lower", "upper", "elevator"))
        g = always_redraw(view)
        tick = Dot(radius=0.001, fill_opacity=0)

        def sway(m, dt):
            t_clock["t"] += dt
            cam.yaw.set_value(-30 + 5 * np.sin(t_clock["t"] / 7))
        tick.add_updater(sway)
        self.add(tick)
        s_lab = always_redraw(lambda: MathTex(r"%d\ \text{ft}" % round(span.get_value()), font_size=32,
                                              color=STRUCT_ACTIVE).move_to(P(-0.6, -2.0)))
        sch = tag("schematic, proportions approximate", 11).move_to(P(-0.6, -2.6))
        self.say("In 1902 they went back to the dunes with a glider built from their own tables. Its wings spanned "
                 "thirty-two feet, long and narrow.")
        self.play(FadeIn(g), FadeIn(s_lab), FadeIn(sch), run_time=1.2)
        self.fill(span.animate.set_value(GLIDER02_SPAN), rate_func=smooth)

        n = ValueTracker(0)
        cnt = always_redraw(lambda: MathTex(r"%d\ \text{glides}" % int(n.get_value()), font_size=40, color=EMERALD)
                            .move_to(P(4.4, 1.6)))
        rng_t = label("between 700 and 1,000 · Sept to Oct 1902", 12, FAINT).move_to(P(4.4, 1.0))
        best = MathTex(r"622\tfrac{1}{2}\ \text{ft in } 26\ \text{s}", font_size=34, color=FG).move_to(P(4.4, 0.0))
        self.say("Between September and October they made somewhere between seven hundred and a thousand glides. The "
                 "longest went more than six hundred and twenty feet, in twenty-six seconds.")
        self.play(FadeIn(cnt), FadeIn(rng_t), run_time=0.6)
        self.play(n.animate.set_value(700), run_time=3.0, rate_func=smooth)
        self.cue("Between September and October they made somewhere between seven hundred and a thousand glides.")
        self.fill(FadeIn(best))

        d = MathTex(r"\text{17 December } 1903", font_size=48, color=GOLD).move_to(P(0, 2.9))
        self.say("On the seventeenth of December, 1903, they flew under power.")
        self.fill(FadeIn(d, shift=DOWN * 0.1), VGroup(cnt, rng_t, best).animate.set_opacity(0.4))
        self.section_pause()
        tick.clear_updaters()
        self.remove(tick)

    # ---------------------------------------------------------------- 9 today
    def today(self):
        self.chapter(9)
        self.clear(run_time=0.8)
        sc = 7.2 / NFAC_W                                  # 120 ft -> 7.2 units
        sect = Rectangle(width=NFAC_W * sc, height=NFAC_H * sc, color=STRUCT_ACTIVE, stroke_width=2).move_to(P(-0.8, 0.1))
        plane = silhouette_737(0.95).move_to(P(-0.8, 0.0))
        dims = VGroup(MathTex(r"120\ \text{ft}", font_size=30, color=FAINT).next_to(sect, UP, buff=0.12),
                      MathTex(r"80\ \text{ft}", font_size=30, color=FAINT).next_to(sect, LEFT, buff=0.12))
        name = label("NASA Ames · 80 by 120 ft test section", 13, FG).move_to(P(-0.8, 3.4))
        self.say("The box is the part that stuck. NASA's Ames research center has the largest wind tunnels in the "
                 "world, now run by the U.S. Air Force.")
        self.play(Create(sect), FadeIn(name), run_time=1.4)
        self.fill(FadeIn(dims))

        w = TUNNEL_IN / 12 * sc
        wbox = VGroup(Square(w, color=GOLD, stroke_width=2, fill_color=GOLD, fill_opacity=1),
                      Circle(radius=0.22, color=GOLD, stroke_width=1.5)).move_to(sect.get_corner(DL) + P(1.0, 0.6))
        wlab = label("the Wrights' box, to scale", 12, GOLD).next_to(wbox, UP, buff=0.1)
        ratio = MathTex(r"\frac{80 \times 120}{1.33^2} \approx 5400", font_size=34, color=FG).move_to(P(5.2, -1.2))
        ratio_t = label("times the opening of the Wrights' box", 11, FAINT).next_to(ratio, DOWN, buff=0.12)
        self.say("Its biggest test section is eighty by a hundred and twenty feet, wide enough for a full-size Boeing "
                 "seven three seven. Its opening is more than five thousand times the Wrights'.")
        self.play(FadeIn(plane), run_time=1.0)
        self.cue("Its biggest test section is eighty by a hundred and twenty feet, wide enough for a full-size Boeing "
                 "seven three seven.")
        self.play(FadeIn(wbox), FadeIn(wlab), run_time=1.0)
        self.fill(FadeIn(ratio), FadeIn(ratio_t))
        self.wait(1.2)

        car = f1_car(1.2).move_to(P(-2.8, 0.4))
        self.play(FadeOut(VGroup(sect, plane, dims, name, wbox, wlab, ratio, ratio_t)), FadeIn(car), run_time=1.2)
        bars = VGroup()
        ranks = [("P1", 0.9, STRUCT_DIM), ("P5", 1.3, STRUCT_DIM), ("P10", 1.8, STRUCT_ACTIVE)]
        for k, (r, hgt, col) in enumerate(ranks):
            b = Rectangle(width=0.55, height=hgt, color=col, stroke_width=1.5, fill_color=col, fill_opacity=0.35)
            b.move_to(P(2.0 + 1.1 * k, -1.2 + hgt / 2))
            bars.add(VGroup(b, label(r, 12, FAINT).next_to(b, DOWN, buff=0.1)))
        bars_t = label("wind tunnel time, by championship place", 12, FAINT).move_to(P(3.1, 1.25))
        bars_n = tag("schematic: the leaders get less, the last teams more", 11).move_to(P(3.1, -2.2))
        self.say("In Formula One, wind tunnel time is rationed. The teams at the top of the championship get less of "
                 "it, and the teams at the bottom get more.")
        self.play(car.animate.shift(RIGHT * 0.3), run_time=1.0)
        self.fill(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.4), FadeIn(bars_t), FadeIn(bars_n))

        twr = tower(0.95).move_to(P(1.6, 0.3))
        wind_v = ValueTracker(0.0)
        air = airflow_dots(-3.6, 5.6, (-1.9, 2.6), wind_v, color=STRUCT_DIM, n=34, seed=31)
        burj = label("Burj Khalifa · reshaped after each round of tests", 12, FAINT).move_to(P(1.6, -2.75))
        self.say("And the Burj Khalifa was reshaped after each round of wind tunnel tests, to break up the wind's push "
                 "on the tower.")
        self.play(FadeOut(VGroup(car, bars, bars_t, bars_n)), run_time=0.7)
        self.add(air)
        self.play(FadeIn(twr), FadeIn(burj), run_time=1.0)
        self.fill(wind_v.animate.set_value(1.6), rate_func=smooth)

        rule = VGroup(serif("Measure the model in wind you control,", 30, FG),
                      serif("and trust the measurement over the table.", 30, EMERALD)).arrange(DOWN, buff=0.15) \
            .move_to(P(0, 3.0))
        self.say("Each of them still uses the brothers' trick. Measure the model in wind you control, and trust the "
                 "measurement over the table.")
        self.fill(FadeIn(rule, shift=DOWN * 0.1), twr.animate.set_opacity(0.6))
        self.section_pause()

    # ---------------------------------------------------------------- 10 try it yourself
    def try_it(self):
        self.chapter(10)
        self.clear(run_time=0.8)
        rig = try_rig(P(0.2, 0.2), 1.0)
        title = label("try it yourself", 16, FG).move_to(P(0, 3.2))
        self.say("You can build the same test yourself. Tape a cardboard box open at both ends in front of a box fan, "
                 "and that's your tunnel.")
        self.play(FadeIn(title), FadeIn(rig.fan), FadeIn(rig.labs[0]), run_time=1.0)
        self.fill(FadeIn(rig.box), FadeIn(rig.labs[1]))

        self.say("Balance a ruler on a pencil across the top. Hang a curved card wing from one end, and a flat card "
                 "facing the wind from the other.")
        self.play(FadeIn(rig.ruler), FadeIn(rig.pencil), FadeIn(rig.labs[2]), run_time=1.0)
        self.fill(FadeIn(rig.strings), FadeIn(rig.wing), FadeIn(rig.card), FadeIn(rig.labs[3]), FadeIn(rig.labs[4]))

        v = ValueTracker(0.0)
        air = airflow_dots(rig.box.get_left()[0] + 0.1, rig.box.get_right()[0] - 0.1,
                           (rig.box.get_bottom()[1] + 0.15, rig.box.get_top()[1] - 0.15), v, n=24, seed=41)
        self.add(air)
        self.say("Tilt the wing, or swap in a longer, narrower wing of the same area, and watch which way the ruler "
                 "tips.")
        self.play(v.animate.set_value(1.8), run_time=1.4, rate_func=smooth)
        tilt = VGroup(rig.ruler, rig.strings, rig.wing, rig.card)
        self.fill(Rotate(tilt, 0.08, about_point=rig.pencil.get_top()), Rotate(rig.wing, 0.15),
                  rate_func=there_and_back_with_pause)
        self.section_pause()

    # ---------------------------------------------------------------- 11 the callback and the end screen
    def box_again(self):
        self.chapter(11)
        self.clear(run_time=0.8)
        art = streamline_art(P(0, 0.3), S=0.85, RX=3.4, RY=2.6)
        bx = VGroup(Rectangle(width=2.4, height=0.55, color=GOLD, stroke_width=1.8),
                    label("6 ft · a fan · hacksaw blades", 12, FAINT))
        bx[1].next_to(bx[0], DOWN, buff=0.1)
        bx.move_to(P(4.7, -2.4))
        note = tag("exact flow around a curved wing (illustration)", 11).move_to(P(0, -2.75))
        self.say("A box six feet long, a fan, and a few hacksaw blades. That was enough to find the error in the "
                 "numbers every designer trusted.")
        self.play(FadeIn(art[1]), FadeIn(art[2]), FadeIn(note), run_time=1.6)
        self.fill(FadeIn(art[0]), FadeIn(bx))
        self.section_pause()

        final = VGroup(art)
        park = final.copy().scale_to_fit_width(3.4).move_to(P(-4.4, -0.2))
        self.say("If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human "
                 "stories behind science, engineering and math.")
        self.play(FadeOut(bx), FadeOut(note), run_time=1.0)
        self.fill(Transform(final, park), rate_func=rate_functions.ease_in_sine)
        self.end_screen_hold(keep=final)


# ---------------------------------------------------------------- the Short (9:16)
class WindTunnelV2Short(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels. Tease, don't resolve: it stops on the question
    of how the constant was taken out of the experiment. Safe-zone captions are burnt in; the full episode has none."""

    GUIDES = False

    def construct(self):
        self.dark_setup(vertical=True)
        if self.GUIDES:
            self.add(safe_guides().set_z_index(50))
        cap = SafeCaptions(self)
        l1 = Text("A third", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        l2 = Text("of the lift", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.1)
        ul = Line(l1.get_corner(DL), l1.get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.07)
        hook = VGroup(g, ul).move_to([SAFE_CENTER_X, 2.35, 0])
        base = Line(P(-1.2, -0.9), P(1.2, -0.9), color=STRUCT_DIM, stroke_width=1.2)
        pred = dashed_arrow(P(-0.55, -0.9), P(-0.55, 1.2), CORAL, 3)
        real = arrow(P(0.55, -0.9), P(0.55, -0.2), EMERALD, 5, glowing=True)
        pl = label("predicted", 11, CORAL).next_to(P(-0.55, -0.9), DOWN, buff=0.12)
        rl = label("measured", 11, EMERALD).next_to(P(0.55, -0.9), DOWN, buff=0.12)
        self.add(hook)
        cap.say("In 1901, the Wright brothers' glider lifted only about a third of what the published numbers "
                "promised.", on={"In 1901": [Create(base), Create(pred), FadeIn(pl)]})
        self.play(GrowArrow(real[2]), FadeIn(real[:2]), FadeIn(rl), run_time=1.0)
        self.vo_wait()
        self.wait(2.2)

        eq = MathTex("L", "=", "k", r"\,S\,V^2\,C_L", font_size=40, color=FG).move_to(P(0, 0.4))
        eq[2].set_color(GOLD)
        kv = MathTex(r"k = 0.005", font_size=32, color=GOLD).move_to(P(0, -0.5))
        cap.say("Every designer used one equation for lift, with a constant that dated from the seventeen hundreds.",
                on={"Every designer": [FadeOut(VGroup(base, pred, real, pl, rl)), Write(eq)]})
        self.play(FadeIn(kv), run_time=0.8)
        self.vo_wait()
        self.wait(2.2)

        box = Rectangle(width=2.6, height=0.6, color=STRUCT_ACTIVE, stroke_width=2).move_to(P(0, -0.6))
        v = ValueTracker(0.0)
        air = airflow_dots(-1.25, 1.25, (-0.8, -0.4), v, n=14, seed=2, r=0.02)
        q = MathTex(r"?", font_size=60, color=GOLD).next_to(eq[2], UP, buff=0.12)
        cap.say("So the brothers built a six-foot wind tunnel in their bicycle shop. How did that box take the "
                "doubtful constant out of the experiment? The full story is on the channel.",
                on={"So the": [FadeOut(kv), FadeIn(box)],
                    "How did": [FadeIn(q, scale=1.3), Indicate(eq[2], color=GOLD, scale_factor=1.3)]})
        self.add(air)
        self.play(v.animate.set_value(1.2), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
        air.clear_updaters()
        self.play(FadeOut(VGroup(hook, eq, box, air, q)), run_time=0.5)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class WindTunnelV2ShortSafeCheck(WindTunnelV2Short):
    """The same Short with kit/shorts.py's safe area drawn on top, for checking stills (never shipped)."""
    GUIDES = True


class WindTunnelV2ReelCover(ShortScene):
    """The Short's cover (1080 x 1920): a 2-4 word hook with one gold underline and the glowing streamlines over a
    curved wing, centred inside the safe area; the lower third left clear."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("WHERE DID", font=DARK_SERIF, font_size=40, color=FG, weight=BOLD)
        l2 = Text("THE LIFT GO?", font=DARK_SERIF, font_size=40, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([SAFE_CENTER_X, 2.25, 0])
        art = streamline_art(P(0, 0), S=0.42, RX=1.55, RY=1.25, step=2, base=1.0)
        art.move_to([SAFE_CENTER_X, 0.2, 0])
        self.add(art, head)


# ---------------------------------------------------------------- thumbnails (template B: single anomaly + arrow)
def _thumb(hook_lines, accent_word_line=1):
    """Hero: glowing streamlines bunching over a curved wing (the owner's 'artsy and curvy' rule), and the missing
    lift as the one anomaly: a coral dashed 'predicted' arrow towering over a short emerald 'measured' arrow with the
    gold 1/3 (the frame's single gold accent). Material from the cold open (first half of the script)."""
    g = VGroup()
    art = streamline_art(P(2.3, 0.25), S=0.56, RX=2.2, RY=1.95, step=2, base=1.2)
    pred = dashed_arrow(P(5.55, -1.6), P(5.55, 2.4), CORAL, 4)
    real = arrow(P(5.55, -1.6), P(5.55, -0.25), EMERALD, 7, glowing=True)
    frac = MathTex(r"\tfrac{1}{3}", font_size=100, color=GOLD).move_to(P(6.25, -0.95))
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=92, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if words.width > 5.8:
        words.scale_to_fit_width(5.8)
    words.move_to(P(-3.5, 0.5))
    ul = Line(words[accent_word_line].get_corner(DL), words[accent_word_line].get_corner(DR), color=STRUCT_ACTIVE,
              stroke_width=5).shift(DOWN * 0.16)
    g.add(art, pred, real, frac, words, ul)
    return g


class WindTunnelV2Thumb(Scene):
    """A: template B (single anomaly: a third of the lift), hook 'Two-Thirds / Missing' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Two-Thirds", "Missing"]))


class WindTunnelV2ThumbB(Scene):
    """B: template B, hook 'The Lift / Went Missing' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["The Lift", "Went Missing"]))
