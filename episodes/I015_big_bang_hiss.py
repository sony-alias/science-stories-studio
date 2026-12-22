"""I015 The Hiss That Was the Big Bang (v2 dark-mode engine, kit/dark_mode.py).

Arno Penzias and Robert Wilson's 20-foot horn at Bell Labs, Holmdel, New Jersey (1964-65): a hiss about 3.5 K
warmer than everything they could account for, the suspects they ruled out (the city, the galaxy, the Sun, the
1962 high-altitude nuclear test, a pair of pigeons), the call to Dicke at Princeton, and the physics: noise measured
in kelvin, the cosmic fog clearing, the light stretched about a thousand times, the blackbody curve and COBE.

Story after Jon Gertner, The Idea Factory: Bell Labs and the Great Age of American Innovation (2012), credited for
the story; the book was not consulted directly. Facts are checked against Wilson's Nobel lecture (1978), APS sources,
NASA, the Nobel Foundation and Fixsen (2009): see episodes/I015_script.md. Every number the narration says is
computed or asserted below.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I015_big_bang_hiss.py BigBangHiss
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I015_big_bang_hiss/1080p30/BigBangHiss.mp4 out/I015_big_bang_hiss.mp4
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/I015_big_bang_hiss.py BigBangHissShort
Cover:   manim -qh -s -r 1080,1920 episodes/I015_big_bang_hiss.py BigBangHissReelCover
Thumbs:  manim -qh -s -r 1920,1080 episodes/I015_big_bang_hiss.py BigBangHissThumb   (and BigBangHissThumbB)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker
from shorts import *  # noqa: E402,F401,F403  Shorts safe area, SafeCaptions, end_card
from proj3d import Cam3D  # noqa: E402,F401  small perspective camera for the 3D horn

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    "Penzias": "pˈɛnziəs",
    "Arno Penzias": "ˈɑːɹnoʊ pˈɛnziəs",
    "Penzias and Wilson's": "pˈɛnziəs ænd wˈɪlsənz",
    "Robert Wilson": "ɹˈɑːbɚt wˈɪlsən",
    "Wilson": "wˈɪlsən",
    "Holmdel": "hˈoʊmdɛl",
    "New Jersey": "New Jersey",
    "Bell Labs": "Bell Labs",
    "Echo": "Echo",
    "New York City": "New York City",
    "Milky Way": "Milky Way",
    "Sun": "Sun",
    "Earth": "Earth",
    "Bernard Burke": "bɚnˈɑːɹd bˈɜːɹk",
    "Burke": "bˈɜːɹk",
    "M.I.T.": "ˌɛmˌaɪtˈiː",
    "Princeton": "pɹˈɪnstən",
    "Jim Peebles": "dʒˈɪm pˈiːbəlz",
    "Peebles": "pˈiːbəlz",
    "Peebles's": "pˈiːbəlzɪz",
    "Robert Dicke": "ɹˈɑːbɚt dˈɪki",
    "Dicke": "dˈɪki",
    "Dicke's": "dˈɪkiz",
    "Astrophysical Journal": "Astrophysical Journal",
    "Big Bang": "Big Bang",
    "NASA": "nˈæsə",
    "COBE": "kˈoʊbi",
    "Nobel Prize": "nˈoʊbɛl pɹˈaɪz",
    "John Mather": "dʒˈɑːn mˈæðɚ",
    "George Smoot": "dʒˈɔːɹdʒ smˈuːt",
    "July": "July",
    "kelvin": "kˈɛlvɪn",
    "Cosmologists": "Cosmologists",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.


def P(x, y):
    return np.array([x, y, 0.0])


# ---------------------------------------------------------------- the numbers, checked at render time
HORN_FT = 20                 # "twenty-foot horn" (Wilson, Nobel lecture; APS Holmdel page)
BUILT = 1960                 # built for Echo (Wilson lecture; APS)
LAMBDA_CM = 7.35             # 7.35 cm maser; 4,080 MHz (paper title). Narration: "about seven centimetres long"
assert abs(29.9792458 / LAMBDA_CM - 4.080) < 0.01   # 7.35 cm is 4.08 GHz
ATMOSPHERE_K = 2.3           # sky absorption (1965 paper via Wikipedia; Wilson lecture 2.3 K)
WALLS_K = 1.0                # walls and ground: about 1 K (Wilson lecture; 0.9 K in the paper)
EXCESS_K, EXCESS_ERR = 3.5, 1.0   # 1965 paper 3.5 K; lecture 3.4 +- 1 K. Narration: "about three and a half"
EXPECTED_K = ATMOSPHERE_K + WALLS_K
assert 3.0 < EXPECTED_K < 3.5                       # "a little over three kelvin"
HELIUM_K = 4.2               # cold load bath (lecture). Narration: "only a few degrees above absolute zero"
ROOM_K = 300                 # "about three hundred kelvin"
NUKE_YEAR = 1962             # high-altitude test (lecture: ruled out after about a year)
CLEAN_YEAR = 1965            # spring 1965 cleaning and aluminium tape (lecture)
PAPERS = "July 1965"         # side by side, Astrophysical Journal 142 (Wikipedia; lecture)
RELEASE_K = 3000             # "almost 3,000 degrees" when emitted (Nobel 2006 press release; NASA: 2,700-4,000)
RELEASE_YEARS = 400_000      # NASA Imagine "foggy universe": 400,000 years
STRETCH = 1000               # NASA Imagine: "about a thousandth its current size"
assert 2.5 < RELEASE_K / STRETCH < 3.5              # "you land at about three"
T_CMB = 2.72548              # Fixsen 2009, +- 0.00057 K
assert 2.5 < T_CMB < 2.75                           # "just under two and three quarter kelvin"
COBE_YEAR, COBE_PPM = 1989, 50   # launch 18 Nov 1989; "precision of 50 parts per million" (Mather, NASA)
NOBEL_PW, NOBEL_MS = 1978, 2006
RIPPLE = 1e-5                # "in the range of a hundred-thousandth of a degree" (Nobel 2006 press release)
HC_K_MM = 14.3877688         # hc / k in mm K


def planck(lam_mm, T):
    """Blackbody brightness per unit wavelength (arbitrary units)."""
    return lam_mm ** -5 / np.expm1(HC_K_MM / (lam_mm * T))


def peak_mm(T):
    return 2.897771955 / T   # Wien's law, mm K


assert abs(peak_mm(T_CMB) - 1.063) < 0.002


# ---------------------------------------------------------------- type helpers
def serif(text, size=24, color=FG, italic=False, bold=False):
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC if italic else NORMAL,
                weight=BOLD if bold else NORMAL)


def quote(text, size=24, color=FG):
    return serif("\u201c" + text + "\u201d", size, color, italic=True)


# ---------------------------------------------------------------- blueprint drawings (schematic)
def hatch_poly(poly, step=0.14, color=STRUCT_ACTIVE, opacity=0.28, width=0.8):
    """Diagonal hatching clipped to a convex polygon's bounding box, intersected with the polygon edges."""
    verts = [np.array(v) for v in poly.get_vertices()]
    xs = [v[0] for v in verts]
    ys = [v[1] for v in verts]
    lines = VGroup()
    c = min(ys) - max(xs)
    while c < max(ys) - min(xs):
        pts = []
        n = len(verts)
        for i in range(n):
            a, b = verts[i], verts[(i + 1) % n]
            d = b - a
            den = d[1] - d[0]
            if abs(den) < 1e-9:
                continue
            t = (a[0] + c - a[1]) / den
            if 0 <= t <= 1:
                pts.append(a + t * d)
        if len(pts) >= 2:
            pts.sort(key=lambda p: p[0])
            if np.linalg.norm(pts[-1] - pts[0]) > 1e-3:
                lines.add(Line(pts[0], pts[-1], color=color, stroke_width=width, stroke_opacity=opacity))
        c += step
    return lines


class Horn3D:
    """The Holmdel horn-reflector in real 3D through a small perspective camera (kit/proj3d.py Cam3D), drawn as a
    technical blueprint: slate faces, thin cyan outlines, the panel joints as rings along the horn.

    Geometry (schematic proportions, not a survey drawing): a square pyramidal horn from the throat (x = 0) to the
    mouth (x = L); past the mouth, a curved reflector (a section of a paraboloid) turns the beam through a right
    angle, so the square aperture opens on the side of the large end. The horn turns about its own axis for
    elevation, on a large bearing ring at the reflector end and a small one at the throat, where it enters the
    receiver cab. Cab, frame and horn ride on a turntable that runs on a circular rail for azimuth.

    Trackers: az (degrees, about the vertical axis), el (degrees about the horn axis; 0 = aperture to the zenith),
    cut (0..1, faces become see-through near the throat), tape (0..N, joints taped one by one), sig (0..1, the
    signal path glows from aperture to receiver). view() is an always_redraw mobject; still() is a one-off frame."""

    L, A, B, NSEG = 6.0, 0.2, 2.0, 6     # 50 ft long overall, 20 ft square aperture (units of 5 ft)

    def __init__(self, scale=0.42, center=(0.0, 0.0, 0.0), yaw=-32.0, pitch=16.0, az=0.0, el=-35.0):
        from proj3d import Cam3D
        self.cam = Cam3D(yaw=yaw, pitch=pitch, dist=60.0, scale=scale, center=center)
        self.az, self.el = ValueTracker(az), ValueTracker(el)
        self.cut, self.tape, self.sig = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        L, B = self.L, self.B
        self.XW = 0.55 * L                   # the elevation wheel round the horn's midsection
        self.R = 3.0                         # its radius: 30 ft diameter
        self.G = -self.R - 0.35              # ground level (the wheel rides on rollers on the base frame)
        self.xc = self.XW                    # turntable centre: the 30 ft track sits under the wheel

    # -------- geometry in the horn's own frame (x along the axis, aperture opening toward +z at el = 0)
    def h(self, x):
        return self.A + (self.B - self.A) * x / self.L

    def refl_z(self, x):
        """Reflector profile beyond the mouth: from the horn floor at x = L up to the aperture lip at x = L + 2B."""
        u = (x - self.L) / (2 * self.B)
        return -self.B + 2 * self.B * u * u

    def to_world(self, p, rot=True):
        x, y, z = p
        if rot:
            e = np.radians(self.el.get_value())
            y, z = y * np.cos(e) - z * np.sin(e), y * np.sin(e) + z * np.cos(e)
        a = np.radians(self.az.get_value())
        x0 = x - self.xc
        return np.array([x0 * np.cos(a) - y * np.sin(a), x0 * np.sin(a) + y * np.cos(a), z])

    def point(self, p, rot=True):
        """Screen position of a point given in the horn's frame (rot=False for parts that don't turn in elevation)."""
        return self.cam.project(self.to_world(p, rot))

    def aperture_center(self, lift=0.0):
        return self.point((self.L + self.B, 0, self.B + lift))

    def throat(self):
        return self.point((0.25, 0, 0))

    # -------- parts: (kind, group, points in horn frame, rotates?)
    def parts(self):
        L, B, N = self.L, self.B, self.NSEG
        out = []
        xs = np.linspace(0, L, N + 1)
        for i in range(N):
            x0, x1 = xs[i], xs[i + 1]
            h0, h1 = self.h(x0), self.h(x1)
            out.append(("face", "horn", [(x0, -h0, -h0), (x1, -h1, -h1), (x1, h1, -h1), (x0, h0, -h0)], True))  # floor
            out.append(("face", "horn", [(x0, -h0, h0), (x1, -h1, h1), (x1, h1, h1), (x0, h0, h0)], True))      # roof
            out.append(("face", "horn", [(x0, h0, -h0), (x1, h1, -h1), (x1, h1, h1), (x0, h0, h0)], True))      # side
            out.append(("face", "horn", [(x0, -h0, -h0), (x1, -h1, -h1), (x1, -h1, h1), (x0, -h0, h0)], True))  # side
        # reflector: curved strips and two flat side walls
        rx = np.linspace(L, L + 2 * B, 9)
        for i in range(8):
            a, b = rx[i], rx[i + 1]
            out.append(("face", "refl", [(a, -B, self.refl_z(a)), (b, -B, self.refl_z(b)), (b, B, self.refl_z(b)),
                                         (a, B, self.refl_z(a))], True))
        for sy in (-1, 1):
            wall = [(x, sy * B, self.refl_z(x)) for x in rx] + [(L, sy * B, B)]
            out.append(("face", "refl", wall, True))
        out.append(("rim", "aperture", [(L, -B, B), (L + 2 * B, -B, B), (L + 2 * B, B, B), (L, B, B), (L, -B, B)], True))
        # bearing rings (split into short arcs so they sort in depth with the horn)
        for xr, r, grp in ((self.XW, self.R, "ring"), (self.XW + 0.12, self.R, "ring"), (0.05, 0.42, "ring")):
            t = np.linspace(0, TAU, 21)
            for k in range(20):
                out.append(("line", grp, [(xr, r * np.cos(t[k]), r * np.sin(t[k])),
                                          (xr, r * np.cos(t[k + 1]), r * np.sin(t[k + 1]))], True))
        # receiver cab (turns only in azimuth)
        cx0, cx1, cw, cz0, cz1 = -1.7, -0.05, 0.75, -0.75, 0.8
        def box(x0, x1, y0, y1, z0, z1, grp):
            v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1),
                 (x0, y1, z1)]
            for f in ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4)):
                out.append(("face", grp, [v[i] for i in f], False))
        box(cx0, cx1, -cw, cw, cz0, cz1, "cab")
        # turntable frame: a deck at ground level, posts up to the two bearings, rollers under the big ring
        G = self.G
        XW, R = self.XW, self.R
        deck = [(-1.9, -2.2, G), (XW + 1.6, -2.2, G), (XW + 1.6, 2.2, G), (-1.9, 2.2, G), (-1.9, -2.2, G)]
        out.append(("rim", "frame", deck, False))
        yr, zr = 1.5, -np.sqrt(R * R - 1.5 * 1.5)
        for sy in (-1, 1):
            t = np.linspace(0, TAU, 11)       # rollers under the wheel
            out.append(("rim", "frame", [(XW + 0.06 + 0.25 * np.cos(a), sy * (yr + 0.12) + 0.25 * np.sin(a) * sy,
                                          zr - 0.15 + 0.25 * np.sin(a)) for a in t], False))
            out.append(("line", "frame", [(XW - 1.1, sy * 2.2, G), (XW + 0.06, sy * (yr + 0.12), zr - 0.4)], False))
            out.append(("line", "frame", [(XW + 1.2, sy * 2.2, G), (XW + 0.06, sy * (yr + 0.12), zr - 0.4)], False))
            out.append(("line", "frame", [(0.05, sy * 1.2, G), (0.05, sy * 0.3, -0.36)], False))
            out.append(("line", "frame", [(-1.9, sy * 2.2, G), (XW + 1.6, sy * 2.2, G)], False))
            for xw in (-1.6, XW + 1.3):
                t = np.linspace(0, TAU, 9)
                out.append(("rim", "frame", [(xw + 0.22 * np.cos(a), sy * 1.7, G + 0.22 + 0.22 * np.sin(a)) for a in t],
                            False))
        return out

    def rail(self):
        """The circular rail on the ground (fixed in the world)."""
        r = 3.0                              # 30 ft diameter track
        t = np.linspace(0, TAU, 49)
        segs = []
        for rr in (r - 0.12, r + 0.12):
            for k in range(48):
                a = np.array([rr * np.cos(t[k]), rr * np.sin(t[k]), self.G - 0.01])
                b = np.array([rr * np.cos(t[k + 1]), rr * np.sin(t[k + 1]), self.G - 0.01])
                segs.append((a, b))
        return segs

    def render(self, opacity=1.0, labels=False):
        cam = self.cam
        cut = self.cut.get_value()
        items = []
        r = 3.0
        t = np.linspace(0, TAU, 49)
        base = VGroup(*[VMobject(stroke_color=STRUCT_DIM, stroke_width=1.1, stroke_opacity=opacity).set_points_as_corners(
            [cam.project(np.array([rr * np.cos(a), rr * np.sin(a), self.G - 0.01])) for a in t])
            for rr in (r - 0.12, r + 0.12)])            # the rail lies on the ground, so it is always drawn first
        for kind, grp, pts, rot in self.parts():
            w = [self.to_world(p, rot) for p in pts]
            scr = [cam.project(q) for q in w]
            d = float(np.mean([cam.depth(q) for q in w]))
            if kind == "face":
                fo = 0.94
                if grp == "horn" and cut > 0:
                    xm = np.mean([p[0] for p in pts])
                    fo = 0.94 * (1 - cut * np.clip(1.25 - xm / (0.55 * self.L), 0, 1))
                col = STRUCT_ACTIVE
                fill = "#262B36" if grp != "cab" else "#2E3440"
                m = Polygon(*scr, stroke_color=col, stroke_width=1.25, stroke_opacity=opacity,
                            fill_color=fill, fill_opacity=fo * opacity)
            elif kind == "rim":
                col = FG if grp == "aperture" else STRUCT_ACTIVE
                m = VMobject(stroke_color=col, stroke_width=1.6 if grp == "aperture" else 1.2,
                             stroke_opacity=opacity).set_points_as_corners(scr)
                if grp == "aperture":
                    d -= 0.5
            else:
                m = Line(scr[0], scr[1], color=STRUCT_ACTIVE, stroke_width=1.5 if grp == "ring" else 1.2,
                         stroke_opacity=opacity)
            items.append((d, m))
        # aluminium tape over the panel joints (rings round the horn at the segment boundaries)
        tp = self.tape.get_value()
        if tp > 0:
            xs = np.linspace(0, self.L, self.NSEG + 1)[1:]
            for k, x in enumerate(xs):
                f = np.clip(tp - k, 0, 1)
                if f <= 0:
                    continue
                hh = self.h(x) + 0.01
                loop = [(x, -hh, -hh), (x, hh, -hh), (x, hh, hh), (x, -hh, hh), (x, -hh, -hh)]
                pts = []
                for i in range(4):
                    for t in np.linspace(0, 1, 6)[:-1]:
                        pts.append(np.array(loop[i]) * (1 - t) + np.array(loop[i + 1]) * t)
                pts.append(np.array(loop[0]))
                n = max(2, int(round(f * (len(pts) - 1))) + 1)
                for i in range(n - 1):
                    wa, wb = self.to_world(pts[i]), self.to_world(pts[i + 1])
                    d = 0.5 * (cam.depth(wa) + cam.depth(wb)) - 0.05
                    items.append((d, Line(cam.project(wa), cam.project(wb), color="#E5E9F0", stroke_width=3.2,
                                          stroke_opacity=opacity)))
        items.sort(key=lambda t: -t[0])
        g = VGroup(base, *[m for _, m in items])
        sg = self.sig.get_value()
        if sg > 0:
            L, B = self.L, self.B
            path = [self.point((L + B, 0, B + 2.2)), self.point((L + B, 0, self.refl_z(L + B))), self.point((0.3, 0, 0))]
            line = VMobject(stroke_color=EMERALD, stroke_width=2.4, stroke_opacity=opacity).set_points_as_corners(path)
            line.pointwise_become_partial(line.copy(), 0, sg)
            g.add(glow(line, EMERALD))
        return g

    def view(self, opacity=1.0, drift=0.0):
        """drift: a slow, steady camera turn in degrees per second (time-based, so it never jumps or freezes)."""
        v = always_redraw(lambda: self.render(opacity))
        if drift:
            v.add_updater(lambda m, dt: self.cam.yaw.increment_value(drift * dt), call_updater=False)
        return v

    def still(self):
        return self.render()


def hiss_trace(width=4.0, amp=None, color=STRUCT_ACTIVE, n=90, seed=0, center=ORIGIN):
    """A noisy waveform that redraws itself every frame; amp is a ValueTracker (height in units)."""
    amp = amp or ValueTracker(0.3)
    rng = np.random.default_rng(seed)
    xs = np.linspace(-width / 2, width / 2, n)

    def build():
        ys = rng.normal(0, 1, n) * amp.get_value() * 0.45
        ys = np.clip(ys, -amp.get_value(), amp.get_value())
        c = np.asarray(center, dtype=float)
        return VMobject(stroke_color=color, stroke_width=1.6).set_points_as_corners(
            [c + P(x, y) for x, y in zip(xs, ys)])
    tr = always_redraw(build)
    tr.amp = amp
    return tr


def pigeon(s=1.0, color=FG):
    body = Ellipse(width=0.55, height=0.3, stroke_color=color, stroke_width=1.4, fill_color=DARK_BG, fill_opacity=1)
    head = Circle(radius=0.1, stroke_color=color, stroke_width=1.4, fill_color=DARK_BG, fill_opacity=1) \
        .move_to(P(0.3, 0.12))
    beak = Polygon(P(0.39, 0.13), P(0.47, 0.1), P(0.39, 0.08), stroke_color=color, stroke_width=1.2)
    tail = Polygon(P(-0.25, 0.02), P(-0.5, 0.1), P(-0.48, -0.06), stroke_color=color, stroke_width=1.2,
                   fill_color=DARK_BG, fill_opacity=1)
    wing = ArcBetweenPoints(P(-0.15, 0.08), P(0.15, 0.02), angle=-PI * 0.4, color=color, stroke_width=1.2)
    legs = VGroup(Line(P(0.0, -0.14), P(-0.03, -0.25), color=color, stroke_width=1.2),
                  Line(P(0.08, -0.14), P(0.07, -0.25), color=color, stroke_width=1.2))
    return VGroup(tail, body, wing, head, beak, legs).scale(s)


def person(name, sub, scale=0.5):
    sil = dark_silhouette(scale)
    nm = serif(name, 20, FG).next_to(sil, DOWN, buff=0.14)
    sb = caps(sub, 10, FAINT).next_to(nm, DOWN, buff=0.07)
    return VGroup(sil, nm, sb)


def radio(s=1.0):
    """Schematic portable radio with a telescoping antenna. [0] body, [1] speaker grille, [2] dial, [3] antenna."""
    body = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.3, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                            fill_color=STRUCT_DIM, fill_opacity=0.55)
    grille = VGroup(*[Circle(radius=0.035, stroke_width=0, fill_color=FAINT, fill_opacity=1)
                      .move_to(P(-0.85 + 0.14 * i, -0.4 + 0.14 * j)) for i in range(6) for j in range(6)])
    dial = VGroup(Rectangle(width=0.9, height=0.25, stroke_color=STRUCT_ACTIVE, stroke_width=1.1,
                            fill_color=DARK_BG, fill_opacity=1).move_to(P(0.5, 0.3)),
                  Line(P(0.55, 0.19), P(0.55, 0.41), color=CORAL, stroke_width=1.6))
    ant = Line(P(0.9, 0.65), P(1.5, 2.0), color=STRUCT_ACTIVE, stroke_width=2)
    return VGroup(body, grille, dial, ant).scale(s)


def strike(mob, color=CORAL):
    return Line(mob.get_left() + LEFT * 0.08, mob.get_right() + RIGHT * 0.08, color=color, stroke_width=2.2)


# ---------------------------------------------------------------- the blackbody plot (log-log)
X_RANGE = (-1.0, 2.2)        # log10 wavelength in mm: 0.1 mm .. 160 mm
Y_RANGE = (-9.0, 2.2)        # log10 brightness relative to today's peak (top leaves room for T = 6 K)


def _xy(x, y):
    """Plot coordinates shifted so both axes start at the bottom-left corner."""
    return x - X_RANGE[0], y - Y_RANGE[0]


def bb_axes(w=7.6, h=4.2):
    ax = Axes(x_range=[0, X_RANGE[1] - X_RANGE[0] + 0.45, 1], y_range=[0, Y_RANGE[1] - Y_RANGE[0], 3], x_length=w,
              y_length=h,
              axis_config={"color": STRUCT_DIM, "stroke_width": 1.4, "include_ticks": False, "tip_length": 0.16})
    xl = caps("wavelength, log scale", 11, FAINT).next_to(ax.x_axis, DOWN, buff=0.18)
    yl = caps("brightness, log scale", 11, FAINT).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.15)
    ticks = VGroup()
    for v, lab in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
        p = ax.c2p(*_xy(v, Y_RANGE[0]))
        ticks.add(Line(p, p + DOWN * 0.08, color=STRUCT_DIM, stroke_width=1.2))
        ticks.add(MathTex(lab + r"\,\text{mm}", font_size=20, color=FAINT).next_to(p, DOWN, buff=0.12))
    xl.next_to(ticks, DOWN, buff=0.1)
    return ax, VGroup(ax, xl, yl, ticks)


REF = planck(peak_mm(T_CMB), T_CMB)


def bb_curve(ax, T, color=EMERALD, width=2.6):
    def f(x):
        y = np.log10(max(planck(10 ** x, T) / REF, 1e-30))
        return np.clip(y, Y_RANGE[0], Y_RANGE[1])
    grid = np.linspace(X_RANGE[0], X_RANGE[1], 2000)
    x_lo = next((x for x in grid if f(x) > Y_RANGE[0] + 1e-6), X_RANGE[0])
    xs = np.linspace(x_lo, X_RANGE[1], 220)       # a fixed point count, so always_redraw can morph it
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([ax.c2p(*_xy(x, f(x))) for x in xs])


def bb_point(ax, lam_mm, T=T_CMB):
    return ax.c2p(*_xy(np.log10(lam_mm), np.log10(planck(lam_mm, T) / REF)))


# ---------------------------------------------------------------- the episode
class BigBangHiss(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Hiss", "Noise in Degrees", "The Suspects", "The Phone Call", "The Fog", "The Curve",
                "Try It", "The Horn"]

    # NIGHTLY.md 4b: the 0.7 s breath alone runs far above 145 WPM paced at speed 0.93, so each line waits a
    # longer default silence (counted from the previous clip's end, animations included) to let its picture land.
    LONG_GAP = 1.75
    DATE_GAP = 2.0

    def say(self, text, gap=None):
        import re
        if gap is None:
            gap = self.DATE_GAP if getattr(self, "_last_had_year", False) else self.LONG_GAP
        self._last_had_year = bool(re.search(r"\b(19|20)\d\d\b", text))
        super().say(text, gap=gap)

    def clear(self, *keep, run_time=0.7):
        fam = set()
        for k in keep:
            fam |= set(k.get_family())
        gone = [m for m in self.mobjects if m is not self.dots and m is not self.tracker and m not in fam
                and m is not getattr(self, "ticker", None)]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.dark_setup()
        # a no-op time-based updater on the dot grid (never removed), so self.wait() renders every frame and anything
        # alive (noise traces, particles, orbits) keeps moving through pauses instead of freezing (NIGHTLY.md step 5)
        self.ticker = Dot(radius=0.001, fill_opacity=0, stroke_opacity=0)
        self.ticker.add_updater(lambda m, dt: None)
        self.add(self.ticker)
        self.the_hiss()
        self.noise_in_degrees()
        self.suspects()
        self.phone_call()
        self.fog()
        self.curve()
        self.try_it()
        self.the_horn()

    # 0 ---------------------------------------------------------------- the puzzle first
    def the_hiss(self):
        self.chapter(0)
        hz = Horn3D(scale=0.36, center=(-2.7, -0.2, 0), yaw=-28, pitch=15, el=-30)
        h = hz.view(drift=-0.6)
        amp = ValueTracker(0.0)
        tr = hiss_trace(4.2, amp, center=P(3.6, 0.9))
        tr_lab = caps("what the receiver hears", 11, FAINT).move_to(P(3.6, 1.85))
        sky = VGroup(*[Dot(P(x, y), radius=0.02, color=FAINT) for x, y in
                       [(-5.6, 3.2), (-4.1, 2.7), (-2.2, 3.3), (-0.8, 2.5), (0.9, 3.1), (-3.3, 2.1), (-6.2, 2.0)]])
        self.add(tr)
        self.say("Point a very quiet antenna at an empty patch of sky, and it should hear almost nothing. This one "
                 "heard a faint, steady hiss.")
        self.play(FadeIn(h), FadeIn(sky), run_time=1.2)
        self.cue("Point a very quiet antenna at an empty patch of sky, and it should hear almost nothing.")
        self.play(FadeIn(tr_lab), amp.animate.set_value(0.32), hz.sig.animate.set_value(1.0), run_time=1.2)
        self.fill(Indicate(tr_lab, color=FG, scale_factor=1.02))

        self.say("Turn it to another patch of sky, and the hiss is still there. Day or night, summer or winter, it "
                 "never changes.")
        self.play(hz.az.animate.set_value(-40), hz.el.animate.set_value(15), run_time=2.0)
        sun = Circle(radius=0.22, stroke_color=FG, stroke_width=1.4).move_to(P(-5.6, 2.8))
        moon = Arc(radius=0.2, start_angle=PI / 2, angle=PI, color=FG, stroke_width=1.4).move_to(P(-5.6, 2.8))
        self.play(FadeIn(sun), run_time=0.5)
        self.play(Transform(sun, moon), run_time=0.8)
        self.fill(hz.az.animate.set_value(0), hz.el.animate.set_value(-30))

        q = MathTex(r"?", font_size=96, color=GOLD).move_to(P(3.6, -1.2))
        self.say("If the sky is empty, and the antenna is quiet, then where is that noise coming from?")
        self.fill(FadeIn(q, scale=1.3))
        self.beat()

        self.say("The answer was the oldest light in the universe. But that's not where the story starts. The two "
                 "men who found it spent about a year trying to scrub it out of their antenna.")
        glowline = glow(Line(P(1.8, -1.2), P(5.4, -1.2), color=EMERALD, stroke_width=2), EMERALD)
        oldest = caps("the oldest light", 16, EMERALD).next_to(glowline, DOWN, buff=0.2)
        self.play(ReplacementTransform(q, glowline), FadeIn(oldest), run_time=1.0)
        self.cue("The answer was the oldest light in the universe.")
        self.fill(VGroup(glowline, oldest).animate.set_opacity(0.35))
        self.section_pause()

        # the people, the place
        self.clear(run_time=0.7)
        pen = person("Arno Penzias", "Bell Labs").move_to(P(-4.6, 0.6))
        wil = person("Robert Wilson", "Bell Labs").move_to(P(-1.6, 0.6))
        tg = tag("silhouettes stylised, not likenesses", 11).move_to(P(-3.1, -1.6))
        place = VGroup(caps("Holmdel, New Jersey", 14, FG), MathTex(r"1964", font_size=34, color=FG)) \
            .arrange(DOWN, buff=0.12).move_to(P(-3.1, 2.6))
        hz2 = Horn3D(scale=0.3, center=(3.5, 0.0, 0), yaw=-30, pitch=15, el=-25)
        h2 = hz2.view(drift=-1.5)
        self.say("The men were Arno Penzias and Robert Wilson, radio astronomers at Bell Labs in Holmdel, New "
                 "Jersey. Their antenna was a twenty-foot horn.")
        self.play(FadeIn(pen), FadeIn(wil), FadeIn(tg), FadeIn(place, shift=DOWN * 0.1), run_time=1.2)
        self.cue("The men were Arno Penzias and Robert Wilson, radio astronomers at Bell Labs in Holmdel, New Jersey.")
        self.fill(FadeIn(h2))

        echo = Circle(radius=0.28, stroke_color=FG, stroke_width=1.4).move_to(P(5.6, 3.1))
        echo_t = VGroup(caps("Echo", 12, FG), MathTex(r"1960", font_size=26, color=FAINT)).arrange(RIGHT, buff=0.15) \
            .next_to(echo, LEFT, buff=0.2)
        bounce = VGroup(Line(P(1.0, 3.0), echo.get_left(), color=STRUCT_DIM, stroke_width=1.2),
                        Line(echo.get_bottom(), hz2.aperture_center(), color=STRUCT_ACTIVE, stroke_width=1.4))
        self.say("It was built in 1960, for signals bounced off a balloon satellite called Echo.")
        self.play(FadeIn(echo), FadeIn(echo_t), run_time=0.8)
        self.fill(Create(bounce[0]), Create(bounce[1]))
        self.section_pause()

        # anatomy of the horn-reflector, big and in 3D
        self.clear(run_time=0.7)
        hz = Horn3D(scale=0.5, center=(0.3, 0.0, 0), yaw=-24, pitch=14, el=-28)
        big = hz.view(drift=-0.8)
        L, B = hz.L, hz.B

        def lab(text, local, rot=True, color=FG, off=(0.0, 0.0, 0.0)):
            t = caps(text, 11, color)            # built once; an updater only moves it (Text is slow to rebuild)
            t.add_updater(lambda m: m.move_to(hz.point(local, rot) + np.array(off)))
            return t.update()

        def lead(local, off, rot=True):
            return always_redraw(lambda: Line(hz.point(local, rot), hz.point(local, rot) + np.array(off) * 0.8,
                                              color=FAINT, stroke_width=1))
        l_ap = VGroup(lead((L + B, 0, B), (0.6, 0.9, 0)), lab("square opening, 20 ft", (L + B, 0, B), off=(1.2, 1.1, 0)))
        l_rf = VGroup(lead((L + 1.6 * B, 0, hz.refl_z(L + 1.6 * B)), (1.1, -0.5, 0)),
                      lab("curved reflector", (L + 1.6 * B, 0, hz.refl_z(L + 1.6 * B)), off=(1.9, -0.65, 0)))
        l_hn = VGroup(lead((L * 0.3, 0, hz.h(L * 0.3)), (0.2, 1.3, 0)),
                      lab("aluminum horn, 50 ft", (L * 0.3, 0, hz.h(L * 0.3)), off=(0.3, 1.55, 0)))
        l_cb = VGroup(lead((-1.7, 0, 0.0), (-0.9, 0.0, 0), rot=False),
                      lab("receiver cab", (-1.7, 0, 0.0), rot=False, off=(-1.75, 0.0, 0)))
        l_wh = VGroup(lead((hz.XW, 0, -hz.R), (-1.4, -0.4, 0)),
                      lab("elevation wheel", (hz.XW, 0, -hz.R), off=(-2.3, -0.5, 0)))
        l_tr = VGroup(lead((hz.XW, -3.0, hz.G), (0.2, -0.9, 0), rot=False),
                      lab("circular track", (hz.XW, -3.0, hz.G), rot=False, off=(0.3, -1.05, 0)))
        sch = tag("schematic, after the 1960 horn-reflector; proportions approximate", 11).move_to(P(3.4, -3.3))
        self.say("Radio waves enter a square opening, bounce off a curved reflector, and travel down the horn. At its "
                 "narrow end, they reach a receiver in a small cab.")
        self.play(FadeIn(big), FadeIn(sch), run_time=1.0)
        self.play(FadeIn(l_ap), hz.sig.animate.set_value(0.35), run_time=1.0)
        self.play(FadeIn(l_rf), hz.sig.animate.set_value(0.55), run_time=1.0)
        self.cue("Radio waves enter a square opening, bounce off a curved reflector, and travel down the horn.")
        self.play(FadeIn(l_hn), hz.sig.animate.set_value(1.0), run_time=1.2)
        self.fill(FadeIn(l_cb))

        self.say("The whole structure turns on a circular track, and a big wheel tilts the opening up and down the "
                 "sky.")
        self.play(FadeIn(l_tr), hz.az.animate.set_value(-35), run_time=2.0)
        self.play(FadeIn(l_wh), hz.el.animate.set_value(10), run_time=1.6)
        self.fill(hz.az.animate.set_value(0), hz.el.animate.set_value(-28))

        self.say("By 1963, the satellite work was done, and the horn was free. Penzias and Wilson wanted to turn it on "
                 "the sky, to measure faint radio signals from space.")
        self.play(FadeOut(VGroup(l_ap, l_rf, l_hn, l_cb, l_wh, l_tr)), run_time=0.8)
        stars = VGroup(*[Dot(P(-5.6 + 0.7 * i, 2.9 + 0.25 * np.sin(i * 1.7)), radius=0.025, color=STRUCT_ACTIVE)
                         for i in range(8)])
        self.fill(LaggedStart(*[FadeIn(s_) for s_ in stars], lag_ratio=0.2))

        cab_mark = always_redraw(lambda: Circle(radius=0.55, stroke_color=CORAL, stroke_width=2)
                                 .move_to(hz.point((-0.9, 0, 0), rot=False)))
        cab_t = caps("their own noise?", 11, CORAL).next_to(hz.point((-0.9, 0, 0), rot=False), LEFT, buff=0.75)
        self.say("To do that, they had to know exactly how much noise their own equipment made. And that's where the "
                 "trouble started.")
        self.play(Create(cab_mark), FadeIn(cab_t), run_time=0.9)
        self.fill(stars.animate.set_color(CORAL).set_opacity(0.6))
        self.section_pause()

    # 1 ---------------------------------------------------------------- noise measured in degrees
    def noise_in_degrees(self):
        self.chapter(1)
        self.clear(run_time=0.7)
        block = Rectangle(width=3.0, height=2.0, stroke_color=STRUCT_ACTIVE, stroke_width=1.5, fill_color=STRUCT_DIM,
                          fill_opacity=0.35).move_to(P(-3.4, 0.4))
        blab = caps("a warm wire", 12, FAINT).next_to(block, UP, buff=0.18)
        temp = ValueTracker(1.0)
        rng = np.random.default_rng(4)
        bases = [block.get_center() + P(rng.uniform(-1.3, 1.3), rng.uniform(-0.85, 0.85)) for _ in range(26)]
        dots = VGroup(*[Dot(b, radius=0.045, color=STRUCT_ACTIVE) for b in bases])

        def jiggle(m, dt):
            a = 0.09 * np.sqrt(max(temp.get_value(), 0.01))
            for d, b in zip(m, bases):
                d.move_to(b + P(rng.normal(0, a), rng.normal(0, a)))
        dots.add_updater(jiggle)
        amp = ValueTracker(0.0)
        trng = np.random.default_rng(2)
        txs = np.linspace(-2.0, 2.0, 110)
        tc = P(3.2, 0.4)

        def hot_trace():
            # noise amplitude follows the temperature: coral when hot, cyan when cold, with its envelope dashed
            a = amp.get_value()
            col = interpolate_color(ManimColor(STRUCT_ACTIVE), ManimColor(CORAL), np.clip((temp.get_value() - 1) / 2, 0, 1))
            ys = np.clip(trng.normal(0, 1, len(txs)) * a * 0.42, -a, a)
            w = VMobject(stroke_color=col, stroke_width=1.8).set_points_as_corners([tc + P(x, y) for x, y in zip(txs, ys)])
            env = VGroup(*[DashedLine(tc + P(-2.0, sg * a), tc + P(2.0, sg * a), dash_length=0.08, color=FAINT,
                                      stroke_width=1) for sg in (-1, 1)]) if a > 0.05 else VGroup()
            return VGroup(env, w)
        tr = always_redraw(hot_trace)
        words = {k: caps(k, 13, CORAL if k == "hot" else STRUCT_ACTIVE).move_to(P(-3.4, -1.0))
                 for k in ("hot", "warm", "cold")}
        t_read = words["warm"].copy()

        def read_state(m):
            v = temp.get_value()
            k = "hot" if v > 1.6 else ("cold" if v < 0.6 else "warm")
            if getattr(m, "_k", "warm") != k:
                m.become(words[k])
                m._k = k
        t_read.add_updater(read_state)
        self.add(tr)
        self.say("Here's the idea we need. Anything warm is full of jiggling electrons, and jiggling charges send "
                 "out a little radio noise.")
        self.play(Create(block), FadeIn(blab), run_time=0.8)
        self.play(FadeIn(dots), run_time=0.6)
        self.fill(amp.animate.set_value(0.45), FadeIn(t_read))

        self.say("Heat it up, and the jiggling gets stronger, so the noise gets louder. Cool it down, and the noise "
                 "fades.")
        self.play(temp.animate.set_value(3.0), amp.animate.set_value(1.3), block.animate.set_stroke(CORAL),
                  run_time=1.6)
        self.cue("Heat it up, and the jiggling gets stronger, so the noise gets louder.")
        self.play(temp.animate.set_value(0.2), amp.animate.set_value(0.12), block.animate.set_stroke(STRUCT_ACTIVE),
                  run_time=1.6)
        self.vo_wait()

        law = MathTex(r"P", r"=", r"k", r"\,T", r"\,B", font_size=52, color=FG).move_to(P(3.2, -2.3))
        law[3].set_color(GOLD)
        law_t = VGroup(caps("noise power", 10, FAINT).next_to(law[0], DOWN, buff=0.2),
                       caps("temperature", 10, GOLD).next_to(law[3], UP, buff=0.2))
        self.say("In fact, the noise power rises in step with the temperature. Double the temperature, and you "
                 "double the noise.")
        self.play(Write(law), FadeIn(law_t), run_time=1.2)
        self.cue("In fact, the noise power rises in step with the temperature.")
        self.play(temp.animate.set_value(2.0), amp.animate.set_value(0.9), run_time=1.0)
        self.fill(Indicate(law[3], color=GOLD))

        self.say("So radio engineers do something clever. They measure noise in degrees.")
        deg = callout("noise in degrees", STRUCT_ACTIVE, 30).move_to(P(3.2, 2.3))
        self.cue("So radio engineers do something clever.")
        self.fill(FadeIn(deg))
        self.beat()

        # the kelvin scale
        dots.clear_updaters()
        self.play(FadeOut(VGroup(block, blab, dots, law, law_t, deg, t_read)), amp.animate.set_value(0.0), run_time=0.8)
        self.remove(tr)
        scale = NumberLine(x_range=[0, 300, 50], length=10.5, color=STRUCT_DIM, include_numbers=False,
                           stroke_width=1.6).move_to(P(0, -0.4))
        zero = VGroup(MathTex(r"0", font_size=30, color=FG).next_to(scale.n2p(0), DOWN, buff=0.25),
                      caps("absolute zero", 10, FAINT))
        zero[1].next_to(zero[0], DOWN, buff=0.1)
        room = VGroup(MathTex(r"300\,\text{K}", font_size=30, color=FG).next_to(scale.n2p(ROOM_K), DOWN, buff=0.25),
                      caps("room", 10, FAINT))
        room[1].next_to(room[0], DOWN, buff=0.1)
        kel = callout("kelvin", GOLD, 34).move_to(P(0, 1.9))
        self.say("They count from absolute zero, the coldest anything can be, in a unit called the kelvin. Room "
                 "temperature is about three hundred kelvin.")
        self.play(Create(scale), FadeIn(zero), run_time=1.0)
        self.cue("They count from absolute zero, the coldest anything can be, in a unit called the kelvin.")
        self.play(FadeIn(kel), run_time=0.5)
        self.fill(FadeIn(room), Flash(scale.n2p(ROOM_K), color=FG, line_length=0.15))

        load = VGroup(RoundedRectangle(corner_radius=0.1, width=2.1, height=1.0, stroke_color=STRUCT_ACTIVE,
                                       stroke_width=1.5, fill_color=STRUCT_DIM, fill_opacity=0.5),
                      caps("liquid helium", 10, FG)).move_to(P(-4.6, 1.6))
        load[1].move_to(load[0])
        pin = Line(load[0].get_bottom(), scale.n2p(HELIUM_K) + UP * 0.08, color=STRUCT_ACTIVE, stroke_width=1.4)
        hel = MathTex(r"\approx 4\,\text{K}", font_size=28, color=STRUCT_ACTIVE).next_to(pin, RIGHT, buff=0.12)
        self.say("Penzias built a reference to compare against. It sat in a bath of liquid helium, only a few "
                 "degrees above absolute zero, so its noise was tiny and known.")
        self.play(FadeOut(kel), FadeIn(load, shift=DOWN * 0.1), run_time=0.8)
        self.fill(Create(pin), FadeIn(hel))
        self.section_pause()

        # the switch: sky vs cold load
        self.clear(run_time=0.6)
        hz = Horn3D(scale=0.2, center=(-4.0, 1.1, 0), yaw=-30, pitch=15, el=-30)
        h = hz.still()
        ld = load.copy().move_to(P(-4.2, -1.7))
        rx = VGroup(Rectangle(width=1.6, height=0.9, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                              fill_color=STRUCT_DIM, fill_opacity=0.5), caps("receiver", 11, FG))
        rx[1].move_to(rx[0])
        rx.move_to(P(1.4, -0.4))
        piv = P(-0.6, -0.4)
        to_sky = Line(piv, hz.point((-0.9, 0, -0.75), rot=False), color=FAINT, stroke_width=1.2)
        to_load = Line(piv, ld.get_right(), color=FAINT, stroke_width=1.2)
        arm = Line(piv, piv + P(-0.7, 0.55), color=GOLD, stroke_width=3)
        wire = Line(piv, rx.get_left(), color=STRUCT_ACTIVE, stroke_width=1.4)
        sw_t = caps("switch", 10, FAINT).next_to(piv, DOWN, buff=0.25)
        self.say("A switch flipped the receiver back and forth between the sky and the cold load. Any difference "
                 "between the two would show up on the receiver.")
        self.play(FadeIn(h), FadeIn(ld), FadeIn(rx), Create(to_sky), Create(to_load), Create(wire), FadeIn(sw_t),
                  FadeIn(arm), run_time=1.2)
        for k in range(4):
            tgt = piv + (P(-0.7, -0.55) if k % 2 == 0 else P(-0.7, 0.55))
            self.play(arm.animate.put_start_and_end_on(piv, tgt), run_time=0.45)
            self.wait(0.25)
        self.vo_wait()

        # the budget
        self.clear(run_time=0.7)
        base_y, unit, bw = -2.2, 0.62, 1.4
        ax_line = Line(P(-1.5, base_y), P(4.8, base_y), color=STRUCT_DIM, stroke_width=1.4)

        def bar(x, y0, val, col, op=0.35):
            r = Rectangle(width=bw, height=val * unit, stroke_color=col, stroke_width=1.5, fill_color=col,
                          fill_opacity=op)
            return r.move_to(P(x, y0 + val * unit / 2))
        atm = bar(0.3, base_y, ATMOSPHERE_K, STRUCT_ACTIVE)
        wal = bar(0.3, base_y + ATMOSPHERE_K * unit, WALLS_K, FAINT)
        atm_t = VGroup(caps("the air", 10, FG), MathTex(r"\approx 2.3\,\text{K}", font_size=24, color=STRUCT_ACTIVE)) \
            .arrange(DOWN, buff=0.08).next_to(atm, LEFT, buff=0.3)
        wal_t = VGroup(caps("walls and ground", 10, FG), MathTex(r"\approx 1\,\text{K}", font_size=24, color=FG)) \
            .arrange(DOWN, buff=0.08).next_to(wal, LEFT, buff=0.3)
        hu = Horn3D(scale=0.2, center=(-4.8, 0.4, 0), yaw=-30, pitch=15, el=0)
        hu.sig.set_value(1.0)
        h_up = hu.still()
        up_t = caps("pointing straight up", 10, FAINT).next_to(h_up, DOWN, buff=0.2)
        self.say("So let's build the antenna's noise budget, with the opening facing straight up. The first item is "
                 "the atmosphere. It glows faintly, and that's worth a little over two kelvin.")
        self.play(FadeIn(h_up), FadeIn(up_t), Create(ax_line), run_time=0.9)
        self.cue("So let's build the antenna's noise budget, with the opening facing straight up.")
        self.fill(GrowFromEdge(atm, DOWN), FadeIn(atm_t))

        exp_line = DashedLine(P(-0.6, base_y + EXPECTED_K * unit), P(4.8, base_y + EXPECTED_K * unit),
                              dash_length=0.1, color=FG, stroke_width=1.4)
        exp_t = caps("expected", 10, FG).next_to(exp_line, RIGHT, buff=0.12).shift(LEFT * 1.2 + UP * 0.2)
        self.say("The antenna's own walls and the ground nearby add about one more. So the budget comes to a little "
                 "over three kelvin.")
        self.play(GrowFromEdge(wal, DOWN), FadeIn(wal_t), run_time=1.0)
        self.fill(Create(exp_line), FadeIn(exp_t))

        m_atm = bar(2.9, base_y, ATMOSPHERE_K, STRUCT_ACTIVE)
        m_wal = bar(2.9, base_y + ATMOSPHERE_K * unit, WALLS_K, FAINT)
        m_ex = bar(2.9, base_y + EXPECTED_K * unit, EXCESS_K, CORAL, op=0.4)
        ex_glow = glow(m_ex.copy().set_fill(opacity=0), CORAL)
        ex_t = VGroup(caps("left over", 10, CORAL),
                      MathTex(r"3.5 \pm 1\,\text{K}", font_size=30, color=CORAL)).arrange(DOWN, buff=0.08) \
            .next_to(m_ex, RIGHT, buff=0.25)
        meas_t = caps("measured", 10, FG).next_to(VGroup(m_atm), DOWN, buff=0.15)
        self.say("What they measured was more than that, by about three and a half kelvin. The figure was uncertain "
                 "by about a degree either way, but the extra noise never went away.")
        self.play(FadeIn(m_atm), FadeIn(m_wal), FadeIn(meas_t), exp_t.animate.shift(RIGHT * 0.0), run_time=0.8)
        self.play(GrowFromEdge(m_ex, DOWN), run_time=1.2)
        self.fill(FadeIn(ex_glow), FadeIn(ex_t))

        self.say("Three and a half degrees is a tiny amount of energy. So why didn't they simply ignore it?")
        self.fill(Indicate(ex_t[1], color=CORAL, scale_factor=1.08))
        self.beat()

        self.say("Because a careful measurement can't have a leftover nobody understands. Either the antenna was "
                 "faulty, or something out there was real.")
        alt = VGroup(caps("faulty antenna", 13, CORAL), caps("or", 11, FAINT), caps("something real", 13, EMERALD)) \
            .arrange(RIGHT, buff=0.3).move_to(P(1.6, 2.9))
        self.fill(FadeIn(alt, shift=DOWN * 0.1))
        self.section_pause()

    # 2 ---------------------------------------------------------------- the suspects
    def suspects(self):
        self.chapter(2)
        self.clear(run_time=0.7)
        names = ["New York City", "the Milky Way", "the Sun and planets", "a 1962 nuclear test", "the antenna itself"]
        cards = VGroup(*[caps(n, 15, FG) for n in names]).arrange(DOWN, buff=0.42, aligned_edge=LEFT) \
            .move_to(P(-3.6, 0.3))
        head = caps("suspects", 13, FAINT).next_to(cards, UP, buff=0.4, aligned_edge=LEFT)
        hz = Horn3D(scale=0.27, center=(2.6, -0.3, 0), yaw=-30, pitch=15, el=-30)
        h = hz.view(drift=-0.8)
        self.add(h)
        city = VGroup(*[Rectangle(width=0.22, height=hh, stroke_color=CORAL, stroke_width=1.2, fill_color=DARK_BG,
                                  fill_opacity=1).move_to(P(5.0 + 0.26 * i, -1.9 + hh / 2))
                        for i, hh in enumerate([0.5, 0.9, 0.6, 1.2, 0.7])])
        self.say("So they went hunting, one suspect at a time. First, New York City, with all its radio noise, sits "
                 "not far away, just beyond the horizon.")
        self.play(FadeIn(head), FadeIn(cards[0], shift=RIGHT * 0.1), run_time=0.8)
        self.fill(FadeIn(city))

        self.say("They pointed the horn toward the city and around the horizon. The hiss didn't follow the city.")
        self.play(hz.az.animate.set_value(-150), hz.el.animate.set_value(-75), run_time=1.6)
        self.play(hz.az.animate.set_value(60), run_time=1.6)
        self.play(hz.az.animate.set_value(0), hz.el.animate.set_value(-30), run_time=1.0)
        self.fill(Create(strike(cards[0])), city.animate.set_opacity(0.25))

        band = VGroup(*[Dot(P(1.0 + 0.32 * i + 0.1 * np.sin(i), 2.5 + 0.35 * np.sin(i * 0.8)), radius=0.03 + 0.01 * (i % 3),
                            color=VIOLET, fill_opacity=0.7) for i in range(18)])
        self.say("Next, our own galaxy, the Milky Way. But the hiss came just as strongly from directions far away "
                 "from it.")
        self.play(FadeIn(cards[1], shift=RIGHT * 0.1), FadeIn(band), run_time=0.8)
        self.cue("Next, our own galaxy, the Milky Way.")
        self.fill(Create(strike(cards[1])), band.animate.set_opacity(0.2))

        sun = Circle(radius=0.3, stroke_color=FG, stroke_width=1.5).move_to(P(4.3, 2.7))
        orbit = Ellipse(width=2.6, height=0.8, stroke_color=STRUCT_DIM, stroke_width=1.2).move_to(sun)
        earth = Dot(orbit.point_from_proportion(0), radius=0.06, color=STRUCT_ACTIVE)
        self.say("What about the Sun and the planets? As the Earth swung around the Sun through the seasons, the "
                 "hiss didn't budge.")
        self.play(FadeIn(cards[2], shift=RIGHT * 0.1), FadeIn(sun), Create(orbit), FadeIn(earth), run_time=0.9)
        self.play(MoveAlongPath(earth, orbit), run_time=2.6, rate_func=linear)
        self.fill(Create(strike(cards[2])), VGroup(sun, orbit).animate.set_stroke(opacity=0.25), earth.animate.set_opacity(0.25))

        self.say("There was a stranger suspect too. In 1962, a high-altitude nuclear test had filled space near the "
                 "Earth with charged particles, and they were slowly draining away.")
        belt = VGroup(Arc(radius=1.1, start_angle=PI * 0.15, angle=PI * 0.7, color=CORAL, stroke_width=2),
                      Arc(radius=1.1, start_angle=PI * 1.15, angle=PI * 0.7, color=CORAL, stroke_width=2)) \
            .move_to(P(4.3, 0.9))
        globe = Circle(radius=0.35, stroke_color=STRUCT_ACTIVE, stroke_width=1.5).move_to(belt)
        self.play(FadeIn(cards[3], shift=RIGHT * 0.1), FadeOut(h), run_time=0.8)
        self.fill(FadeIn(globe), Create(belt))

        yr = VGroup(caps("one year later", 11, FAINT)).next_to(globe, DOWN, buff=0.9)
        self.say("If those particles were the cause, the hiss should gradually fade. But a year later, it hadn't "
                 "changed at all.")
        self.play(belt.animate.set_stroke(opacity=0.25), run_time=1.2)
        self.fill(FadeIn(yr), Create(strike(cards[3])))
        self.section_pause()

        # the antenna itself: the pigeons
        self.play(FadeOut(VGroup(globe, belt, yr, sun, orbit, earth, band, city)), run_time=0.6)
        hz = Horn3D(scale=0.44, center=(2.3, -0.3, 0), yaw=-20, pitch=22, el=0)
        h = hz.view()
        nest = hz.point((1.9, 0, -hz.h(1.9) + 0.32))
        birds = VGroup(pigeon(0.5), pigeon(0.46).flip()).arrange(RIGHT, buff=0.03).move_to(nest)
        throat_t = caps("the narrow end", 10, FAINT).next_to(hz.point((1.2, 0, hz.h(1.2))), UP, buff=0.5)
        self.say("That left the antenna itself. And inside the horn, they found a pair of pigeons.")
        self.play(FadeIn(cards[4], shift=RIGHT * 0.1), FadeIn(h), run_time=0.9)
        self.cue("That left the antenna itself.")
        self.play(hz.cut.animate.set_value(0.85), FadeIn(throat_t), run_time=1.0)
        self.fill(FadeIn(birds, scale=0.8))

        crng = np.random.default_rng(3)
        coat = VGroup(*[Dot(hz.point((x, crng.uniform(-0.6, 0.6) * hz.h(x), -hz.h(x) + 0.02)), radius=0.022,
                            color=FG, fill_opacity=0.85) for x in np.linspace(1.0, 3.2, 22)])
        q = quote("a white material familiar to all city dwellers", 20, FG).move_to(P(1.6, 2.6))
        who = caps("Robert Wilson, Nobel lecture, 1978", 10, FAINT).next_to(q, DOWN, buff=0.15)
        self.say("The birds had been roosting in the narrow end of the horn. Wilson later described what they'd left "
                 "behind as a white material familiar to all city dwellers.")
        self.play(FadeIn(coat, lag_ratio=0.1), run_time=1.2)
        self.cue("The birds had been roosting in the narrow end of the horn.")
        self.fill(FadeIn(q), FadeIn(who))

        amp = ValueTracker(0.45)
        tr = hiss_trace(3.2, amp, seed=5, center=P(-3.4, -2.6))
        self.add(tr)
        self.say("The pigeons were trapped and removed, though they kept flying back. The droppings were cleaned "
                 "out, and the hiss dropped only a little.")
        self.play(FadeOut(VGroup(q, who, throat_t)), birds.animate.shift(P(-1.5, 3.0)).set_opacity(0), run_time=1.4)
        self.play(FadeOut(coat, lag_ratio=0.1), run_time=1.0)
        self.fill(amp.animate.set_value(0.4))

        yr = MathTex(r"\text{spring } 1965", font_size=28, color=FG).move_to(P(2.3, 2.9))
        tape_t = caps("aluminum tape over the riveted joints", 10, FG).move_to(P(2.3, 2.45))
        self.say("In the spring of 1965, they cleaned the whole horn and taped over its riveted joints with "
                 "aluminum. Again, it made only a small difference.")
        self.play(FadeIn(yr), hz.cut.animate.set_value(0.0), run_time=1.0)
        self.play(FadeIn(tape_t), hz.tape.animate.set_value(hz.NSEG), run_time=3.0, rate_func=linear)
        self.fill(amp.animate.set_value(0.37), Create(strike(cards[4])))

        self.say("So the hiss wasn't coming from the antenna, or the city, or the galaxy. Where else is there?")
        self.fill(Indicate(cards, color=CORAL, scale_factor=1.02))
        self.beat()
        self.remove(tr)

    # 3 ---------------------------------------------------------------- the phone call
    def phone_call(self):
        self.chapter(3)
        self.clear(run_time=0.7)
        pen = person("Arno Penzias", "Bell Labs", 0.42).move_to(P(-4.8, 0.9))
        bur = person("Bernard Burke", "M.I.T.", 0.42).move_to(P(-1.6, 0.9))
        tg = tag("silhouettes stylised, not likenesses", 11).move_to(P(0, -3.2))
        talk = DashedLine(pen[0].get_right(), bur[0].get_left(), dash_length=0.08, color=STRUCT_ACTIVE,
                          stroke_width=1.5)
        self.say("Help came from an ordinary chat between colleagues. Penzias told a fellow radio astronomer, "
                 "Bernard Burke of M.I.T., about the noise he couldn't explain.")
        self.play(FadeIn(pen), FadeIn(tg), run_time=0.8)
        self.cue("Help came from an ordinary chat between colleagues.")
        self.fill(FadeIn(bur), Create(talk))

        pee = person("Jim Peebles", "Princeton", 0.42).move_to(P(1.6, 0.9))
        glow_note = VGroup(caps("prediction", 11, EMERALD),
                           serif("a glow left over from the early universe", 16, FG, italic=True)) \
            .arrange(DOWN, buff=0.1).move_to(P(1.6, -1.5))
        self.say("Burke had heard about a theorist at Princeton, Jim Peebles. Peebles had worked out that the early "
                 "universe should have left a glow, still filling space today.")
        self.play(FadeIn(pee), run_time=0.8)
        self.fill(FadeIn(glow_note, shift=UP * 0.1))

        dic = person("Robert Dicke", "Princeton", 0.42).move_to(P(4.8, 0.9))
        call = ArcBetweenPoints(pen[0].get_top(), dic[0].get_top(), angle=-PI * 0.35, color=STRUCT_ACTIVE,
                                stroke_width=1.6)
        call_g = glow(call, STRUCT_ACTIVE)
        self.say("Penzias called Peebles's boss, Robert Dicke. Dicke's group was preparing an experiment to search "
                 "for exactly that glow.")
        self.play(FadeIn(dic), run_time=0.8)
        self.fill(Create(call_g))

        sc = serif("they\u2019d been scooped", 24, CORAL, italic=True).move_to(P(3.4, -2.35))
        told = tag("as the story is usually told", 11).next_to(sc, DOWN, buff=0.1)
        self.say("As the story is usually told, Dicke hung up the phone and told his colleagues they'd been scooped.")
        self.play(FadeIn(told), run_time=0.6)
        self.fill(FadeIn(sc, shift=DOWN * 0.1))
        self.beat()

        # two letters, side by side
        self.clear(run_time=0.7)

        def letter(title, sub, col):
            t = caps(title, 12, col)
            lines = VGroup(*[Line(LEFT * 0.75, RIGHT * (0.75 - 0.25 * (k % 2)), color=STRUCT_DIM, stroke_width=1.2)
                             for k in range(7)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            s = serif(sub, 15, FG, italic=True)
            inner = VGroup(t, lines, s).arrange(DOWN, buff=0.22)
            box = Rectangle(width=inner.width + 0.6, height=inner.height + 0.5, stroke_color=col, stroke_width=1.4,
                            fill_color=DARK_BG, fill_opacity=1)
            return VGroup(box, inner.move_to(box))
        l1 = letter("Bell Labs", "the measurement", STRUCT_ACTIVE).move_to(P(-1.8, 0.0))
        l2 = letter("Princeton", "what it might mean", EMERALD).move_to(P(1.8, 0.0))
        jr = VGroup(caps("Astrophysical Journal", 13, FG), MathTex(r"\text{July } 1965", font_size=30, color=FG)) \
            .arrange(DOWN, buff=0.1).move_to(P(0, 2.7))
        self.say("In July 1965, the two groups published their papers together, in the same issue of the "
                 "Astrophysical Journal. One letter gave the measurement, and the other explained what it might mean.")
        self.play(FadeIn(jr, shift=DOWN * 0.1), run_time=0.8)
        self.cue("In July 1965, the two groups published their papers together, in the same issue of the "
                 "Astrophysical Journal.")
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=0.8)
        self.fill(FadeIn(l2, shift=UP * 0.15))
        self.section_pause()

    # 4 ---------------------------------------------------------------- the fog
    def fog(self):
        self.chapter(4)
        self.clear(run_time=0.7)

        # ---- A. a region of space in 3D: a cube with galaxies at fixed (comoving) places, shrinking as we go back
        cam = Cam3D(yaw=-30, pitch=18, dist=40.0, scale=0.75, center=(-1.2, 0.0, 0.0))
        cam.yaw.add_updater(lambda m, dt: m.increment_value(5.0 * dt))      # slow, steady turn (never a jump)
        self.add(cam.yaw)
        sz = ValueTracker(1.0)        # size of the region: 1 = today
        heat = ValueTracker(0.0)      # 0 = cool cyan, 1 = hot coral
        grng = np.random.default_rng(5)
        lattice = [np.array([x, y, z]) + grng.uniform(-0.25, 0.25, 3)
                   for x in (-1.5, -0.5, 0.5, 1.5) for y in (-1.5, -0.5, 0.5, 1.5) for z in (-1.5, -0.5, 0.5, 1.5)]
        corners = [np.array([x, y, z]) * 2.0 for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        edges = [(a, b) for a in range(8) for b in range(a + 1, 8)
                 if np.sum(np.abs(corners[a] - corners[b]) > 0) == 1]

        def space():
            k = sz.get_value()
            col = interpolate_color(ManimColor(STRUCT_ACTIVE), ManimColor(CORAL), heat.get_value())
            g = VGroup(*[Line(cam.project(corners[a] * k), cam.project(corners[b] * k), color=STRUCT_DIM,
                              stroke_width=1.3) for a, b in edges])
            for p_ in lattice:
                g.add(Dot(cam.project(p_ * k), radius=0.035 + 0.02 * heat.get_value(), color=col))
            return g
        cube = always_redraw(space)
        cube_t = tag("a region of space, schematic: galaxies stay put while space itself stretches", 11) \
            .move_to(P(-1.2, -3.15))
        clock = caps("today", 14, FG).move_to(P(-1.2, 3.2))

        cur = [clock]

        def set_clock(word, color=FG):
            new = caps(word, 14, color).move_to(P(-1.2, 3.2))
            old, cur[0] = cur[0], new
            return FadeTransform(old, new)
        self.say("Here's how a glow from the early universe ends up as a hiss in New Jersey. To see the connection, "
                 "we'll run the clock backward.")
        self.play(FadeIn(cube), FadeIn(cube_t), FadeIn(clock), run_time=1.0)
        self.play(sz.animate.set_value(1.12), run_time=1.4)
        self.fill(sz.animate.set_value(0.55), set_clock("earlier"))

        t_up = MathTex(r"T \uparrow", font_size=40, color=CORAL).move_to(P(4.6, 1.2))
        pump = VGroup(Rectangle(width=0.5, height=1.6, stroke_color=STRUCT_ACTIVE, stroke_width=1.4),
                      Line(P(0, 0.9), P(0, 1.5), color=STRUCT_ACTIVE, stroke_width=1.6),
                      Line(P(-0.3, 1.5), P(0.3, 1.5), color=STRUCT_ACTIVE, stroke_width=2.2)).move_to(P(4.9, -0.9))
        pump_t = caps("bicycle pump", 10, FAINT).next_to(pump, DOWN, buff=0.2)
        self.say("The universe is expanding, so in the past everything was packed closer together. And squeezed gas "
                 "heats up, like the air in a bicycle pump.")
        self.play(sz.animate.set_value(0.32), heat.animate.set_value(0.6), set_clock("much earlier", CORAL),
                  run_time=2.2)
        self.cue("The universe is expanding, so in the past everything was packed closer together.")
        self.play(FadeIn(pump), FadeIn(pump_t), FadeIn(t_up), run_time=0.6)
        self.fill(pump[1:].animate.shift(DOWN * 0.7), heat.animate.set_value(0.85))

        # ---- B. zoom into the hot gas
        box = Rectangle(width=7.2, height=4.6, stroke_color=STRUCT_DIM, stroke_width=1.3).move_to(P(-1.2, 0.2))
        rng = np.random.default_rng(11)
        state = {"mode": "fog", "speed": 1.0}
        W, H = 3.4, 2.1
        n_nuc, n_ph = 18, 26
        nuc_pos = [P(rng.uniform(-W, W), rng.uniform(-H, H)) for _ in range(n_nuc)]
        el_pos = [p_ + P(rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)) for p_ in nuc_pos]
        el_vel = [P(*rng.normal(0, 1.2, 2)) for _ in range(n_nuc)]
        el_ph = [rng.uniform(0, TAU) for _ in range(n_nuc)]
        el_om = [rng.uniform(3.0, 5.5) * rng.choice([-1, 1]) for _ in range(n_nuc)]
        ph_pos = [P(rng.uniform(-W, W), rng.uniform(-H, H)) for _ in range(n_ph)]
        ph_vel = []
        for _ in range(n_ph):
            a = rng.uniform(0, TAU)
            ph_vel.append(P(np.cos(a), np.sin(a)) * 2.2)
        ELEC = "#A3ABBA"
        nuclei = VGroup(*[Dot(radius=0.07, color=FG) for _ in range(n_nuc)])
        elecs = VGroup(*[Dot(radius=0.04, color=ELEC) for _ in range(n_nuc)])
        phots = VGroup(*[Dot(radius=0.04, color=STRUCT_ACTIVE) for _ in range(n_ph)])
        rings = VGroup(*[Circle(radius=0.17, stroke_color=EMERALD, stroke_width=1.1, stroke_opacity=0)
                         for _ in range(n_nuc)])
        origin = box.get_center()
        ORB = 0.17

        def step(dt):
            dt = dt * state["speed"]
            for i in range(n_nuc):
                if state["mode"] == "fog":
                    el_pos[i] = el_pos[i] + el_vel[i] * dt
                    el_vel[i] = el_vel[i] + P(*rng.normal(0, 3.0, 2)) * dt
                    for k in (0, 1):
                        lim = W if k == 0 else H
                        if abs(el_pos[i][k]) > lim:
                            el_vel[i][k] *= -1
                            el_pos[i][k] = np.sign(el_pos[i][k]) * lim
                else:                       # captured: settle onto an orbit and keep circling
                    el_ph[i] += el_om[i] * dt
                    tgt = nuc_pos[i] + ORB * P(np.cos(el_ph[i]), np.sin(el_ph[i]))
                    el_pos[i] = el_pos[i] + (tgt - el_pos[i]) * min(1, 5.0 * dt)
            for j in range(n_ph):
                ph_pos[j] = ph_pos[j] + ph_vel[j] * dt
                if state["mode"] == "fog":
                    if rng.random() < 2.5 * dt:     # scattered off a free electron
                        a = rng.uniform(0, TAU)
                        ph_vel[j] = P(np.cos(a), np.sin(a)) * 2.2
                    for k in (0, 1):
                        lim = W if k == 0 else H
                        if abs(ph_pos[j][k]) > lim:
                            ph_vel[j][k] *= -1
                            ph_pos[j][k] = np.sign(ph_pos[j][k]) * lim

        def place(_m, dt):
            step(dt)
            for i in range(n_nuc):
                nuclei[i].move_to(origin + nuc_pos[i])
                elecs[i].move_to(origin + el_pos[i])
                rings[i].move_to(origin + nuc_pos[i])
            for j in range(n_ph):
                inside = abs(ph_pos[j][0]) < W + 0.05 and abs(ph_pos[j][1]) < H + 0.05
                phots[j].move_to(origin + ph_pos[j]).set_opacity(1 if inside else 0)
        world = VGroup(nuclei, elecs, phots, rings)
        world.add_updater(place)
        place(world, 0)

        nl = VGroup(VGroup(Dot(radius=0.07, color=FG), caps("nucleus", 10, FG)).arrange(RIGHT, buff=0.15),
                    VGroup(Dot(radius=0.04, color=ELEC), caps("electron", 10, FG)).arrange(RIGHT, buff=0.15),
                    VGroup(Dot(radius=0.04, color=STRUCT_ACTIVE), caps("light", 10, FG)).arrange(RIGHT, buff=0.15)) \
            .arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(4.6, -1.6))
        self.say("Go back far enough, and the universe was a hot, glowing gas. It was so hot that atoms couldn't hold "
                 "together. Electrons and nuclei flew around separately.")
        win = Square(0.5, stroke_color=GOLD, stroke_width=2).move_to(cam.project(np.zeros(3)))
        self.play(FadeOut(VGroup(pump, pump_t)), sz.animate.set_value(0.18), heat.animate.set_value(1.0),
                  FadeIn(win), run_time=1.4)
        zoom_t = caps("zoom in", 10, GOLD).next_to(win, UP, buff=0.12)
        self.play(FadeIn(zoom_t), run_time=0.4)
        self.play(ReplacementTransform(win, box), FadeOut(zoom_t), FadeOut(cube), FadeOut(cube_t), FadeOut(cur[0]),
                  run_time=1.1)
        self.add(world)
        self.play(FadeIn(nuclei), FadeIn(elecs), FadeIn(nl[:2]), run_time=0.8)
        free_t = caps("free electrons", 10, ELEC).move_to(P(4.6, 0.3))
        self.fill(FadeIn(free_t), t_up.animate.scale(1.15))

        # one photon's zigzag, traced
        hero = Dot(radius=0.055, color=STRUCT_ACTIVE)
        hero.add_updater(lambda m: m.move_to(phots[0].get_center()))
        trail = TracedPath(hero.get_center, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, dissipating_time=2.2,
                           stroke_opacity=[0, 0.9])
        zig_t = caps("light, scattered again and again", 10, STRUCT_ACTIVE).move_to(P(4.6, 0.9))
        self.say("Free electrons are very good at scattering light. Light couldn't travel far before bouncing off "
                 "one, so the universe was like a fog.")
        self.add(trail, hero)
        self.play(FadeIn(phots), FadeIn(nl[2]), FadeIn(zig_t), run_time=0.8)
        fogc = callout("a fog", STRUCT_ACTIVE, 30).move_to(P(4.6, 2.4))
        self.cue("Free electrons are very good at scattering light.")
        self.fill(FadeIn(fogc))
        self.section_pause()

        # ---- C. fast-forward to 400,000 years
        x0, x1 = -4.6, 2.2
        marks = [(0.0, "1 second"), (np.log10(3600), "1 hour"), (np.log10(3.156e7), "1 year"),
                 (np.log10(3.156e10), "1,000 years"), (np.log10(1.262e13), "400,000 years")]
        lmax = marks[-1][0]

        def xpos(l):
            return x0 + (x1 - x0) * l / lmax
        tl_y = 3.15
        tl = Line(P(x0, tl_y), P(x1, tl_y), color=STRUCT_DIM, stroke_width=1.4)
        ticks = VGroup()
        for l, lab in marks:
            ticks.add(Line(P(xpos(l), tl_y - 0.07), P(xpos(l), tl_y + 0.07), color=STRUCT_DIM, stroke_width=1.2))
            ticks.add(caps(lab, 9, FAINT).next_to(P(xpos(l), tl_y), DOWN, buff=0.12))
        tl_t = tag("time since the Big Bang, log scale", 10).next_to(tl, UP, buff=0.1)
        head = ValueTracker(0.0)
        play_dot = always_redraw(lambda: glow_dot(P(xpos(head.get_value()), tl_y), GOLD, 0.06))
        ff = Text("\u25B6\u25B6", font_size=20, color=GOLD).move_to(P(x1 + 0.55, tl_y))
        temp = MathTex(r"\approx 3000\ \text{degrees}", font_size=32, color=FG).move_to(P(4.6, 3.0))
        self.play(FadeOut(VGroup(fogc, zig_t, free_t, t_up)), FadeIn(tl), FadeIn(ticks), FadeIn(tl_t),
                  FadeIn(play_dot), FadeIn(ff), run_time=0.6)
        self.say("Then, about four hundred thousand years after the Big Bang, the gas had cooled to nearly three "
                 "thousand degrees. Electrons settled onto nuclei, and atoms formed.")
        state["speed"] = 4.0
        self.play(head.animate.set_value(lmax), ff.animate.set_opacity(0.3), run_time=3.0, rate_func=rate_functions.ease_in_out_sine)
        state["speed"] = 1.0
        self.play(Indicate(ticks[-1], color=GOLD), FadeIn(temp), run_time=0.6)
        self.cue("Then, about four hundred thousand years after the Big Bang, the gas had cooled to nearly three "
                 "thousand degrees.")
        state["mode"] = "clear"
        self.remove(trail, hero)
        self.fill(*[r.animate.set_stroke(opacity=0.8) for r in rings])

        free2 = caps("atoms form", 11, EMERALD).move_to(P(4.6, 1.6))
        free3 = caps("light flies free", 11, EMERALD).move_to(P(4.6, 1.2))
        orb_tag = tag("electron orbits drawn schematically", 10).next_to(box, DOWN, buff=0.12)
        self.say("Atoms barely scatter that light. So the fog cleared, and the light flew off in every direction. "
                 "It's been flying ever since.")
        self.play(FadeIn(free2), FadeIn(orb_tag), run_time=0.8)
        self.wait(1.4)
        self.play(FadeIn(free3), run_time=0.6)
        self.fill(phots.animate.set_color(EMERALD))

        # ---- D. Earth, in the solar system, inside the leftover light
        world.clear_updaters()
        self.play(FadeOut(VGroup(world, box, nl, temp, free2, free3, orb_tag, tl, ticks, tl_t, play_dot, ff)),
                  run_time=0.8)
        sun = glow(Circle(radius=0.16, stroke_color=GOLD, stroke_width=2, fill_color=GOLD, fill_opacity=0.35), GOLD)
        orbits = VGroup(*[Ellipse(width=2 * r, height=2 * r * 0.42, stroke_color=STRUCT_DIM, stroke_width=1.1)
                          for r in (0.8, 1.35, 1.9, 2.7)])
        ang = ValueTracker(0.6)
        earth_r = 1.9

        def earth_at():
            a = ang.get_value()
            return P(earth_r * np.cos(a), earth_r * 0.42 * np.sin(a))
        earth = always_redraw(lambda: VGroup(
            Circle(radius=0.085, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color="#1F3B4D", fill_opacity=1),
            Arc(radius=0.085, start_angle=PI * 0.2, angle=PI * 0.5, color=EMERALD, stroke_width=2)).move_to(earth_at()))
        orbit = {"t": 0.0, "on": False}

        def spin(m, dt):
            # Earth waits until it and the arrows have faded in (a fade pauses their own redraws, so a moving Earth
            # would jump when the fade ends), then starts its orbit with a one-second ramp
            if orbit["on"]:
                orbit["t"] += dt
                m.increment_value(0.25 * min(1.0, orbit["t"]) * dt)
        ang.add_updater(spin)
        e_lab = caps("Earth", 12, STRUCT_ACTIVE)
        e_lab.add_updater(lambda m: m.next_to(earth_at(), UR, buff=0.42), call_updater=True)
        ss = VGroup(orbits, sun)
        ss_tag = tag("the Sun and the inner planets' orbits, schematic", 11).move_to(P(0, -1.75))

        def converge():
            e = earth_at()
            return VGroup(*[Arrow(e + P(3.2 * np.cos(a), 2.6 * np.sin(a)), e + P(0.3 * np.cos(a), 0.3 * np.sin(a)),
                                  color=EMERALD, stroke_width=1.8, buff=0, tip_length=0.12)
                            for a in np.linspace(0, TAU, 16, endpoint=False)])
        self.add(ang)
        self.play(FadeIn(ss), FadeIn(earth), run_time=0.5)     # inside the breath before the line: no still gap
        self.say("That's why the hiss came from everywhere, at every hour and in every season.")
        self.play(FadeIn(e_lab), FadeIn(ss_tag), run_time=0.8)
        arrows = always_redraw(converge)
        self.play(FadeIn(arrows), run_time=0.8)
        orbit["on"] = True
        self.vo_wait()
        self.wait(1.2)
        self.say("We're sitting inside the leftover light of that fog, and it reaches us from every side.")
        # pull back: the whole solar system shrinks to a point inside the sphere where the fog cleared
        shell = glow(Circle(radius=3.0, stroke_color=EMERALD, stroke_width=1.8), EMERALD)
        shell_t = tag("where the fog cleared, as seen from here (schematic, far from scale)", 11) \
            .next_to(shell, DOWN, buff=0.08)
        rays = VGroup(*[Arrow(P(2.95 * np.cos(a), 2.95 * np.sin(a)), P(0.25 * np.cos(a), 0.25 * np.sin(a)),
                              color=EMERALD, stroke_width=1.6, buff=0, tip_length=0.12)
                        for a in np.linspace(0, TAU, 20, endpoint=False)])
        here = VGroup(Dot(radius=0.05, color=STRUCT_ACTIVE), caps("us", 9, STRUCT_ACTIVE))
        here[1].next_to(here[0], DOWN, buff=0.08)
        self.play(FadeOut(arrows), FadeOut(e_lab), FadeOut(ss_tag), run_time=0.5)
        ang.clear_updaters()
        self.play(FadeOut(VGroup(ss, earth), scale=0.08), FadeIn(here), Create(shell), FadeIn(shell_t), run_time=1.6)
        self.fill(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.05))
        self.remove(ang)
        self.section_pause()

    # 5 ---------------------------------------------------------------- the curve
    def curve(self):
        self.chapter(5)
        self.clear(run_time=0.7)
        then = MathTex(r"\approx 3000", font_size=48, color=CORAL).move_to(P(-3.2, 1.8))
        then_t = caps("degrees, when the fog cleared", 10, FAINT).next_to(then, DOWN, buff=0.15)
        now = MathTex(r"\approx 3", font_size=48, color=STRUCT_ACTIVE).move_to(P(3.2, 1.8))
        now_t = caps("kelvin, in the horn", 10, FAINT).next_to(now, DOWN, buff=0.15)
        arrow = Arrow(P(-1.6, 1.8), P(1.8, 1.8), color=STRUCT_DIM, stroke_width=2, buff=0)
        self.say("But here's the puzzle. That light left a gas at nearly three thousand degrees.")
        self.play(FadeIn(then), FadeIn(then_t), run_time=0.8)
        self.fill(GrowArrow(arrow))
        self.say("So why does that same light, arriving today, look like just a few degrees?")
        self.fill(FadeIn(now), FadeIn(now_t))
        self.beat()

        # stretching waves
        st = ValueTracker(1.0)
        x0, x1 = -5.0, 5.0

        def wave():
            s = st.get_value()
            lam = 0.45 * s
            xs = np.linspace(x0, x1, 400)
            return VMobject(stroke_color=interpolate_color(ManimColor(CORAL), ManimColor(STRUCT_ACTIVE),
                                                           min(1, (s - 1) / 5)),
                            stroke_width=2.4).set_points_smoothly([P(x, -0.9 + 0.55 * np.sin(TAU * (x - x0) / lam))
                                                                   for x in xs])
        wv = always_redraw(wave)
        fac_t = caps("stretched", 10, FAINT).move_to(P(-4.3, -2.3))
        fac = MathTex(r"\times 1", font_size=34, color=FG).next_to(fac_t, RIGHT, buff=0.2)

        def upd_fac(m):
            s = st.get_value()
            k = int(round(10 ** (3 * (s - 1) / 5)))
            m.become(MathTex(r"\times " + f"{k:,}".replace(",", "{,}"), font_size=34, color=FG)
                     .next_to(fac_t, RIGHT, buff=0.2))
        fac.add_updater(upd_fac)
        self.say("While the light has been traveling, space itself has stretched. Since the fog cleared, the "
                 "universe has grown about a thousand times.")
        self.play(FadeIn(wv), FadeIn(fac_t), FadeIn(fac), run_time=0.8)
        self.fill(st.animate.set_value(6.0), rate_func=smooth)
        fac.clear_updaters()

        self.say("The light's waves have stretched with it, each one about a thousand times longer. And longer waves "
                 "mean cooler light.")
        lw = VGroup(caps("longer waves", 12, STRUCT_ACTIVE), MathTex(r"\Rightarrow", font_size=30, color=FG),
                    caps("cooler light", 12, STRUCT_ACTIVE)).arrange(RIGHT, buff=0.25).move_to(P(0, 0.4))
        self.play(Indicate(fac, color=FG), run_time=0.8)
        self.fill(FadeIn(lw, shift=UP * 0.1))

        div = MathTex(r"\frac{3000}{1000}", r"\approx", r"3", font_size=54, color=FG).move_to(P(2.4, -2.2))
        div[2].set_color(EMERALD)
        self.say("Divide nearly three thousand degrees by a thousand, and you land at about three. That's the hiss in "
                 "the horn.")
        self.play(FadeOut(lw), Write(div[0]), run_time=1.0)
        self.cue("Divide nearly three thousand degrees by a thousand, and you land at about three.")
        self.play(FadeIn(div[1:]), run_time=0.5)
        self.fill(Indicate(now, color=EMERALD), div[2].animate.scale(1.15))
        self.section_pause()

        # the blackbody curve
        self.clear(run_time=0.7)
        self.remove(wv)
        ax, axes = bb_axes()
        VGroup(axes).move_to(P(-0.6, -0.2))
        T = ValueTracker(4.0)
        cur = always_redraw(lambda: bb_curve(ax, T.get_value()))
        bbc = callout("blackbody spectrum", GOLD, 28).move_to(P(3.8, 2.85))
        self.say("There's one more test, and it's the strongest. Light from a hot, glowing body has a very "
                 "particular shape across its wavelengths, called a blackbody spectrum.")
        self.play(FadeIn(axes), run_time=0.9)
        self.cue("There's one more test, and it's the strongest.")
        self.play(Create(cur), run_time=1.5)
        self.fill(FadeIn(bbc))

        tnum = DecimalNumber(T.get_value(), num_decimal_places=1, font_size=30, color=EMERALD)
        tnum.add_updater(lambda m: m.set_value(T.get_value()))
        tlab = VGroup(MathTex(r"T =", font_size=30, color=EMERALD), tnum,
                      MathTex(r"\text{K}", font_size=30, color=EMERALD)).arrange(RIGHT, buff=0.12).move_to(P(3.9, 1.2))
        self.say("Heat or cool the body, and the whole curve slides, but it keeps the same shape. The cosmic glow "
                 "should have exactly this shape.")
        self.play(FadeOut(bbc), FadeIn(tlab), run_time=0.5)
        self.play(T.animate.set_value(6.0), run_time=1.6)
        self.fill(T.animate.set_value(T_CMB))
        cur.clear_updaters()
        tnum.clear_updaters()

        pw = bb_point(ax, LAMBDA_CM * 10)
        pw_dot = glow_dot(pw, CORAL, 0.07)
        pw_t = VGroup(caps("Penzias and Wilson", 10, CORAL), MathTex(r"7.35\,\text{cm}", font_size=24, color=CORAL)) \
            .arrange(DOWN, buff=0.06).next_to(pw, DOWN + LEFT, buff=0.15)
        self.say("Penzias and Wilson had measured just one point, at waves about seven centimeters long, far out on "
                 "the curve's tail.")
        self.fill(FadeIn(pw_dot, scale=1.5), FadeIn(pw_t))

        lams = np.geomspace(0.5, 5.0, 14)
        cobe = VGroup(*[Dot(bb_point(ax, l), radius=0.05, color=FG) for l in lams])
        cobe_t = VGroup(caps("COBE, 1989", 11, FG),
                        tag("illustration: the real error bars are far smaller than these dots", 10)) \
            .arrange(DOWN, buff=0.08).move_to(P(-2.6, 2.7))
        self.say("In 1989, NASA launched a satellite called COBE to measure the whole curve. It found a blackbody, "
                 "matching the prediction to about fifty parts in a million.")
        self.play(FadeIn(cobe_t), run_time=0.7)
        self.cue("In 1989, NASA launched a satellite called COBE to measure the whole curve.")
        self.fill(LaggedStart(*[FadeIn(d, scale=1.4) for d in cobe], lag_ratio=0.12))

        final_t = MathTex(r"T = 2.725\,\text{K}", font_size=34, color=EMERALD).move_to(P(3.9, 1.2))
        self.say("Today, that glow is measured at just under two and three quarter kelvin.")
        self.play(ReplacementTransform(tlab, final_t), run_time=0.8)
        self.fill(Indicate(final_t, color=EMERALD))
        self.section_pause()

        # prizes and ripples
        self.clear(run_time=0.7)
        p1 = VGroup(caps("Nobel Prize", 12, FAINT), MathTex(r"1978", font_size=36, color=FG),
                    serif("Penzias and Wilson", 20, FG)).arrange(DOWN, buff=0.12).move_to(P(-3.3, 1.2))
        p2 = VGroup(caps("Nobel Prize", 12, FAINT), MathTex(r"2006", font_size=36, color=FG),
                    serif("John Mather and George Smoot", 20, FG)).arrange(DOWN, buff=0.12).move_to(P(3.0, 1.2))
        self.say("Penzias and Wilson shared the Nobel Prize in physics for 1978. In 2006, the prize went to John "
                 "Mather and George Smoot, for the curve and its tiny ripples.")
        self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.8)
        self.cue("Penzias and Wilson shared the Nobel Prize in physics for 1978.")
        self.fill(FadeIn(p2, shift=UP * 0.1))

        sky = Ellipse(width=6.4, height=3.2, stroke_color=STRUCT_DIM, stroke_width=1.4).move_to(P(0, -1.6))
        rng = np.random.default_rng(7)
        blobs = VGroup()
        for _ in range(70):
            u, v = rng.uniform(-1, 1, 2)
            if u * u + v * v > 0.92:
                continue
            col = STRUCT_ACTIVE if rng.random() < 0.5 else CORAL
            blobs.add(Dot(P(u * 3.1, -1.6 + v * 1.5), radius=rng.uniform(0.08, 0.22), color=col,
                          fill_opacity=rng.uniform(0.15, 0.35)))
        rip = MathTex(r"\sim 10^{-5}\ \text{degrees}", font_size=30, color=FG).move_to(P(4.9, -1.0))
        rip_tag = tag("schematic sky map", 11).next_to(sky, DOWN, buff=0.1)
        self.say("Those ripples are about a hundred-thousandth of a degree. Cosmologists see in them the first hints "
                 "of where galaxies would later form.")
        self.play(p1.animate.shift(UP * 1.2).scale(0.85), p2.animate.shift(UP * 1.2).scale(0.85), Create(sky),
                  FadeIn(rip_tag), run_time=1.0)
        self.play(FadeIn(blobs, lag_ratio=0.02), FadeIn(rip), run_time=1.6)
        self.fill(blobs.animate.set_opacity(0.45))
        self.section_pause()

    # 6 ---------------------------------------------------------------- try it yourself
    def try_it(self):
        self.chapter(6)
        self.clear(run_time=0.7)
        rd = radio(1.1).move_to(P(-3.6, -0.4))
        amp = ValueTracker(0.0)
        tr = hiss_trace(3.6, amp, seed=9, center=P(2.6, 1.6))
        tr_t = caps("the hiss between stations", 10, FAINT).next_to(tr, UP, buff=0.6)
        self.add(tr)
        head = caps("try it yourself", 14, EMERALD).move_to(P(0, 3.1))
        self.say("Here's a way to repeat their search at home, with nothing more than a cheap radio. Tune it between "
                 "stations, turn the volume up, and capture the hiss with your phone.")
        self.play(FadeIn(head), FadeIn(rd), run_time=0.9)
        self.cue("Here's a way to repeat their search at home, with nothing more than a cheap radio.")
        self.play(rd[2][1].animate.shift(RIGHT * 0.25), run_time=0.8)
        self.fill(amp.animate.set_value(0.4), FadeIn(tr_t))

        ch_t = caps("charger", 10, CORAL)
        charger = VGroup(Rectangle(width=ch_t.width + 0.4, height=ch_t.height + 0.3, stroke_color=CORAL,
                                   stroke_width=1.4), ch_t).move_to(P(-0.6, -1.9))
        ch_t.move_to(charger[0])
        a0 = rd[3].copy()
        self.say("Then change one thing at a time. Pull in the antenna, then stretch it out. Move the radio next to a "
                 "laptop charger, then far away from everything.")
        self.play(rd[3].animate.put_start_and_end_on(rd[3].get_start(), rd[3].get_start() + (a0.get_end() - a0.get_start()) * 0.3),
                  amp.animate.set_value(0.3), run_time=1.2)
        self.play(Transform(rd[3], a0), amp.animate.set_value(0.42), run_time=1.0)
        self.play(FadeIn(charger), amp.animate.set_value(0.8), run_time=1.0)
        self.fill(FadeOut(charger), amp.animate.set_value(0.38))

        rows = ["antenna in or out", "near the charger", "hand on the antenna", "another room"]
        sheet = VGroup(*[VGroup(Square(0.22, stroke_color=STRUCT_ACTIVE, stroke_width=1.3), caps(r, 11, FG))
                         .arrange(RIGHT, buff=0.2) for r in rows]).arrange(DOWN, buff=0.25, aligned_edge=LEFT) \
            .move_to(P(2.6, -1.0))
        ticks = VGroup(*[Line(s[0].get_corner(DL) + P(0.04, 0.1), s[0].get_center() + P(0, -0.08), color=EMERALD,
                              stroke_width=2).add(Line(s[0].get_center() + P(0, -0.08), s[0].get_corner(UR),
                                                       color=EMERALD, stroke_width=2)) for s in sheet])
        self.say("Write down every suspect, and cross off each one that doesn't change the hiss. That's a noise "
                 "budget, done by ear.")
        self.play(FadeIn(sheet, lag_ratio=0.2), run_time=1.2)
        self.fill(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.3))

        self.say("Some hiss will remain whatever you do. Most of it comes from your radio's own warm electronics. "
                 "Hearing the Big Bang took a horn, a maser and a bath of liquid helium.")
        self.play(Indicate(rd[0], color=CORAL, scale_factor=1.03), run_time=1.0)
        self.fill(amp.animate.set_value(0.3))
        self.section_pause()
        self.remove(tr)

    # 7 ---------------------------------------------------------------- the horn again
    def the_horn(self):
        self.chapter(7)
        self.clear(run_time=0.8)
        hz = Horn3D(scale=0.36, center=(-1.4, -1.0, 0), yaw=-30, pitch=15, el=-30)
        h = hz.view(drift=-0.8)
        amp = ValueTracker(0.0)
        tr = hiss_trace(3.4, amp, seed=13, center=P(3.6, 1.8))
        self.add(tr)
        self.say("So the next time a radio hisses between stations, think of that horn in New Jersey. Two men "
                 "scrubbed it clean and chased off the pigeons, and the hiss stayed.")
        self.play(FadeIn(h), amp.animate.set_value(0.3), run_time=1.2)
        self.fill(hz.el.animate.set_value(0))

        frozen = hz.still()                    # a plain picture from here on, so the end-screen hold can move it
        self.remove(h)
        self.add(frozen)
        ap = hz.aperture_center()
        rays = VGroup(*[Line(ap + P(2.4 * np.cos(a), 2.4 * np.sin(a)), ap + P(0.45 * np.cos(a), 0.45 * np.sin(a)),
                             color=EMERALD, stroke_width=1.6) for a in np.linspace(0.12 * PI, 0.88 * PI, 9)])
        self.say("It stayed because it wasn't in the horn at all. It was the light of the early universe, arriving "
                 "from every direction at once.")
        self.play(amp.animate.set_value(0.0), run_time=1.0)
        self.remove(tr)
        rays = VGroup(*[glow(r, EMERALD) for r in rays])
        self.fill(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.12))
        self.section_pause()

        final = VGroup(frozen, rays)
        self.say("If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human "
                 "stories behind science, engineering and math.")
        self.fill(rays.animate.set_opacity(0.7))
        self.end_screen_hold(keep=final)


# ---------------------------------------------------------------- the Short (9:16)
HOOK_Y, HERO_Y = 2.6, 0.35


class BigBangHissShort(DarkScene, ShortScene):
    """20-35 s vertical master for YouTube Shorts and Instagram Reels. Tease, don't resolve: it stops on the question.
    Safe-zone captions are burnt in (Reels have no caption upload); the full episode has none."""

    GUIDES = False

    def construct(self):
        self.dark_setup(vertical=True)
        tick = Dot(radius=0.001, fill_opacity=0, stroke_opacity=0)
        tick.add_updater(lambda m, dt: None)              # no frozen frames in pauses
        self.add(tick)
        if self.GUIDES:
            self.add(safe_guides().set_z_index(50))
        cap = SafeCaptions(self)
        l1 = Text("A hiss", font=DARK_SERIF, font_size=28, color=FG)
        l2 = Text("from everywhere", font=DARK_SERIF, font_size=28, color=FG, weight=BOLD)
        g = VGroup(l1, l2).arrange(DOWN, buff=0.12)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=3).shift(DOWN * 0.08)
        hook = VGroup(g, ul)
        if hook.width > SAFE_W - 0.3:
            hook.scale_to_fit_width(SAFE_W - 0.3)
        hook.move_to([SAFE_CENTER_X, HOOK_Y, 0])
        hz = Horn3D(scale=0.29, center=(SAFE_CENTER_X + 0.05, HERO_Y - 0.25, 0), yaw=-28, pitch=15, el=-30)
        h = hz.view()
        amp = ValueTracker(0.0)
        tr = hiss_trace(2.8, amp, seed=3, center=np.array([SAFE_CENTER_X, HERO_Y + 1.25, 0]))
        self.add(hook, h, tr)

        cap.say("In 1964, two astronomers at Bell Labs couldn't get rid of a hiss in their antenna. It came from every "
                "direction, day and night.")
        self.play(amp.animate.set_value(0.25), run_time=1.0)
        self.fill(hz.az.animate.set_value(-35), hz.el.animate.set_value(10))
        self.vo_wait()
        self.wait(2.3)

        birds = VGroup(pigeon(0.4), pigeon(0.36).flip()).arrange(RIGHT, buff=0.04) \
            .move_to(hz.point((2.2, 0, 0)))
        cap.say("They ruled out the city, the galaxy and the Sun. They even evicted a pair of pigeons from the horn.")
        self.play(hz.az.animate.set_value(0), hz.el.animate.set_value(-30), run_time=0.8)
        self.play(FadeIn(birds, scale=0.8), run_time=0.6)
        self.fill(birds.animate.shift(P(-2.5, 2.5)).set_opacity(0))
        self.vo_wait()
        self.wait(2.3)

        q = MathTex(r"?", font_size=80, color=GOLD).move_to([SAFE_CENTER_X, HERO_Y - 1.35, 0])
        cap.say("The hiss stayed. So what was it? The full story is on the channel.")
        self.play(amp.animate.set_value(0.32), run_time=0.6)
        self.fill(FadeIn(q, scale=1.3))
        self.vo_wait()
        self.wait(1.0)
        self.play(FadeOut(VGroup(hook, h, q)), amp.animate.set_value(0), run_time=0.5)
        self.remove(tr)
        cap.clear()
        end_card(self)
        self.wait(0.8)


class BigBangHissShortSafeCheck(BigBangHissShort):
    """The same Short with kit/shorts.py's safe area drawn on top, for checking stills (never shipped)."""
    GUIDES = True


class BigBangHissReelCover(ShortScene):
    """The Short's cover / custom thumbnail (1080 x 1920): 2-4 word hook with one gold underline, the horn with a
    glowing hiss trace, centred inside the safe area; the lower third left clear."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dark_background_vertical(self))
        l1 = Text("A HISS FROM", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        l2 = Text("EVERYWHERE", font=DARK_SERIF, font_size=44, color=FG, weight=BOLD)
        words = VGroup(l1, l2).arrange(DOWN, buff=0.14)
        if words.width > SAFE_W - 0.2:
            words.scale_to_fit_width(SAFE_W - 0.2)
        ul = Line(l2.get_corner(DL), l2.get_corner(DR), color=GOLD, stroke_width=5).shift(DOWN * 0.12)
        head = VGroup(words, ul).move_to([SAFE_CENTER_X, 2.3, 0])
        hz = Horn3D(scale=0.27, center=(SAFE_CENTER_X, -0.45, 0), yaw=-28, pitch=15, el=-30)
        hz.sig.set_value(1.0)
        h = hz.still()
        rng = np.random.default_rng(1)
        xs = np.linspace(-1.3, 1.3, 60)
        tr = VMobject(stroke_color=EMERALD, stroke_width=2.2).set_points_as_corners(
            [P(x, 1.3 + 0.16 * np.clip(rng.normal(), -2, 2)) for x in xs])
        self.add(h, glow(tr, EMERALD), head)


# ---------------------------------------------------------------- thumbnails (template C: silhouette + blueprint)
def _thumb(hook_lines):
    """The person as a dark silhouette on the left with the hook; the horn as a slate blueprint on the right; glow
    only on the active part, the hiss trace (emerald) coming out of the receiver. One accent: the cyan underline is
    not gold, the single gold element is the key number/word underline. Material from the first minute."""
    g = VGroup()
    hz = Horn3D(scale=0.5, center=(3.0, -0.9, 0), yaw=-28, pitch=15, el=-30)
    hz.sig.set_value(1.0)
    h = hz.still()
    rng = np.random.default_rng(1)
    xs = np.linspace(1.2, 6.0, 70)
    tr = VMobject(stroke_color=EMERALD, stroke_width=4).set_points_as_corners(
        [P(x, 2.25 + 0.3 * np.clip(rng.normal(), -2, 2)) for x in xs])
    g.add(h, glow(tr, EMERALD))

    def hook_line(t):
        head, _, rest = t.partition(" ")
        if head[0].isdigit():
            ref = Text("Sg", font=DARK_SERIF, font_size=86, weight=BOLD)
            num = MathTex(r"\mathbf{" + head + r"\,K}", color=FG).set(height=ref.height * 0.74)
            if not rest:
                return num
            word = Text(rest, font=DARK_SERIF, font_size=86, color=FG, weight=BOLD)
            return VGroup(num, word).arrange(RIGHT, buff=0.28, aligned_edge=DOWN)
        return Text(t, font=DARK_SERIF, font_size=86, color=FG, weight=BOLD)
    words = VGroup(*[hook_line(t) for t in hook_lines]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    ul = Line(words[-1].get_corner(DL), words[-1].get_corner(DR), color=GOLD, stroke_width=6).shift(DOWN * 0.16)
    left = VGroup(words, ul)
    left.scale_to_fit_width(min(left.width, 5.4)).move_to(P(-3.6, 0.6))
    sil = dark_silhouette(0.5).move_to(P(-5.3, -2.1))
    g.add(left, sil)
    return g


class BigBangHissThumb(Scene):
    """A: template C (silhouette + blueprint horn with the glowing hiss), hook '3.5 K / Too Warm' (A/B variable:
    the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["3.5", "Too Warm"]))


class BigBangHissThumbB(Scene):
    """B: template C, hook 'Not the / Pigeons' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Not the", "Pigeons"]))

