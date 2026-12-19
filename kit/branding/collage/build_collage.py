#!/usr/bin/env python3
"""Build the "Archive Collage" style for Ideas, Figured Out.: paper textures, placeholder photos, engineering line
motifs and six editable SVG templates.

    python3 kit/branding/collage/build_collage.py

The look: printed paper, a vermilion disc, people and documents as halftone cut-outs with torn white edges, and the
engineering side drawn as patent-style line work (stator sections, gears, dimension lines, registration marks). Flat
print colours: paper #EDE6D8, ink #1E1B18, vermilion #C83E2B, charcoal #141414. Photos go in the `*-slot` <image>
elements: run make_cutout.py on any photo and point the slot's href at the result.
"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import make_cutout as mc

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER, PAPER_DARK, INK, RED, CREAM, CHAR = "#EDE6D8", "#D9D0BF", "#1E1B18", "#C83E2B", "#F4EFE6", "#141414"
DISPLAY = "'Anton', 'Oswald', 'Bebas Neue', 'League Gothic', 'Arial Narrow', sans-serif"
SERIF_I = "'C059', 'Century Schoolbook', Georgia, serif"
MONO = "'DejaVu Sans Mono', 'Courier New', monospace"


# ---------------------------------------------------------------- textures
def paper_texture(w, h, base=(237, 230, 216), dark=False, seed=1):
    """Printed-paper ground: slow mottling, fine grain, a few fibres and a soft vignette. Flat-looking, not glossy."""
    rng = np.random.default_rng(seed)
    img = np.ones((h, w, 3)) * np.array(base, float)
    mott = np.zeros((h, w))
    for scale, amp in ((220, 9), (60, 5), (12, 3)):
        small = rng.random((max(2, h // scale), max(2, w // scale)))
        mott += amp * (np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC))
                       / 255 - 0.5) * 2
    grain = rng.normal(0, 3.2 if not dark else 2.4, (h, w))
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    vign = -np.clip(r - 0.55, 0, None) ** 1.6 * (34 if not dark else 18)
    img += (mott + grain + vign)[..., None]
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(out)
    rr = random.Random(seed)
    for _ in range(int(w * h / 9000)):                          # paper fibres
        x, y = rr.random() * w, rr.random() * h
        ang, ln = rr.random() * math.pi, rr.uniform(6, 22)
        c = tuple(int(v + (-14 if not dark else 10)) for v in base)
        d.line([x, y, x + ln * math.cos(ang), y + ln * math.sin(ang)], fill=c, width=1)
    return out.filter(ImageFilter.GaussianBlur(0.4))


# a three-quarter profile facing right, in unit coordinates (x right, y down): back of the neck, round the back of
# the head and the hair, forehead, nose, lips, chin, neck, collar and jacket shoulders
PROFILE_PTS = [(0.40, 0.62), (0.34, 0.53), (0.31, 0.41), (0.33, 0.27), (0.40, 0.17), (0.51, 0.12), (0.61, 0.13),
               (0.68, 0.19), (0.705, 0.27), (0.715, 0.325), (0.708, 0.36), (0.755, 0.415), (0.722, 0.44),
               (0.728, 0.468), (0.712, 0.487), (0.722, 0.51), (0.705, 0.555), (0.645, 0.585), (0.625, 0.64),
               (0.665, 0.70), (0.86, 0.775), (0.975, 0.93), (0.99, 1.0), (0.01, 1.0), (0.03, 0.87), (0.17, 0.745),
               (0.37, 0.68)]
HAIR_PTS = [(0.40, 0.53), (0.335, 0.45), (0.33, 0.29), (0.40, 0.17), (0.51, 0.12), (0.61, 0.13), (0.68, 0.19),
            (0.69, 0.23), (0.60, 0.22), (0.52, 0.25), (0.49, 0.33), (0.47, 0.44)]
JACKET_PTS = [(0.01, 1.0), (0.03, 0.87), (0.17, 0.745), (0.37, 0.68), (0.52, 0.72), (0.64, 1.0)]
JACKET_R_PTS = [(0.80, 1.0), (0.70, 0.73), (0.86, 0.775), (0.975, 0.93), (0.99, 1.0)]


def catmull(pts, n=12, closed=True):
    P = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1], pts[-1]]
    out = []
    for k in range(len(P) - 3):
        p0, p1, p2, p3 = (np.array(P[k + q]) for q in range(4))
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                                    + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)))
    return out


def placeholder_bust(w=900, h=1100, seed=3):
    """A neutral stand-in 'photo': an anonymous three-quarter profile (no likeness of anyone), lit from the upper
    right, dark hair and jacket, light shirt collar, on a transparent background. Replace it with a real portrait."""
    S = lambda pts: [(x * w, y * h) for x, y in pts]
    shape = Image.new("L", (w, h), 0)
    ImageDraw.Draw(shape).polygon(S(catmull(PROFILE_PTS)), fill=255)
    yy, xx = np.mgrid[0:h, 0:w]
    light = 205 - 150 * np.sqrt((xx - w * 0.78) ** 2 + (yy - h * 0.18) ** 2) / (w * 1.05)
    tone = Image.fromarray(np.clip(light, 40, 230).astype(np.uint8), "L")
    d = ImageDraw.Draw(tone)
    d.polygon(S(catmull(HAIR_PTS)), fill=38)                                   # hair
    d.polygon(S(JACKET_PTS), fill=70)                                           # jacket, back
    d.polygon(S(JACKET_R_PTS), fill=92)                                         # jacket, front
    d.polygon(S([(0.52, 0.72), (0.625, 0.66), (0.70, 0.73), (0.66, 1.0), (0.60, 1.0)]), fill=228)   # shirt
    d.line(S([(0.60, 0.74), (0.63, 1.0)]), fill=60, width=max(2, w // 90))      # tie line
    d.ellipse(S([(0.55, 0.30), (0.60, 0.36)]), fill=150)                        # ear (as a soft shadow)
    tone = tone.filter(ImageFilter.GaussianBlur(w / 220))
    img = Image.merge("RGBA", (tone, tone, tone, shape.filter(ImageFilter.GaussianBlur(1))))
    return img


def placeholder_archive(w=1200, h=1100, seed=5):
    """A stand-in archive photo (an engraved hall of arches), drawn, not copied: for the split template's left slot."""
    img = Image.new("L", (w, h), 70)
    d = ImageDraw.Draw(img)
    for i, x in enumerate(range(-100, w + 200, 260)):
        d.rectangle([x, h * 0.25, x + 90, h], fill=40)                           # piers
        d.arc([x + 90, h * 0.05, x + 350, h * 0.55], 180, 360, fill=190, width=14)  # arches
        d.rectangle([x + 100, h * 0.35, x + 340, h], fill=110 + 25 * (i % 2))
    for y in range(0, h, 7):                                                     # engraving hatch
        d.line([0, y, w, y + 30], fill=55, width=1)
    return img.filter(ImageFilter.GaussianBlur(1.2)).convert("RGBA")


# ---------------------------------------------------------------- torn edges and motifs (SVG)
def torn_path(points, amp=10, step=9, seed=1, closed=True):
    """Make a straight-edged outline look torn: resample it every `step` px and jitter each point sideways."""
    rnd = random.Random(seed)
    pts = []
    seq = points + ([points[0]] if closed else [])
    for (x1, y1), (x2, y2) in zip(seq, seq[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        n = max(1, int(L / step))
        nx, ny = -(y2 - y1) / (L or 1), (x2 - x1) / (L or 1)
        for i in range(n):
            t = i / n
            j = rnd.gauss(0, amp * 0.45) + (amp * 0.6 if rnd.random() < 0.07 else 0)
            pts.append((x1 + (x2 - x1) * t + nx * j, y1 + (y2 - y1) * t + ny * j))
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return d + (" Z" if closed else "")


def ellipse_pts(cx, cy, rx, ry, n=90):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def stator(cx, cy, r, slots=24, color=INK, op=0.55, sw=2.2, ident="stator"):
    """A patent-drawing motor cross-section: outer ring, slotted stator, rotor with shaft, light hatching."""
    out = [f'  <g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" '
           f'stroke-linecap="round">',
           f'    <circle cx="{cx}" cy="{cy}" r="{r}"/>', f'    <circle cx="{cx}" cy="{cy}" r="{r * 0.86:.1f}"/>',
           f'    <circle cx="{cx}" cy="{cy}" r="{r * 0.56:.1f}"/>', f'    <circle cx="{cx}" cy="{cy}" r="{r * 0.5:.1f}"/>',
           f'    <circle cx="{cx}" cy="{cy}" r="{r * 0.09:.1f}"/>']
    for i in range(slots):
        a = 2 * math.pi * i / slots
        x1, y1 = cx + r * 0.58 * math.cos(a), cy + r * 0.58 * math.sin(a)
        x2, y2 = cx + r * 0.84 * math.cos(a), cy + r * 0.84 * math.sin(a)
        out.append(f'    <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    for k in range(-6, 7):                                       # hatching on the rotor
        off = k * r * 0.07
        half = math.sqrt(max(0, (r * 0.5) ** 2 - off ** 2))
        if half > r * 0.1:
            out.append(f'    <line x1="{cx - half * 0.7 + off * 0.7:.1f}" y1="{cy - half * 0.7 - off * 0.7:.1f}" '
                       f'x2="{cx + half * 0.7 + off * 0.7:.1f}" y2="{cy + half * 0.7 - off * 0.7:.1f}" '
                       f'stroke-width="{sw * 0.5:.1f}" stroke-opacity="{op * 0.6:.2f}"/>')
    out.append("  </g>")
    return "\n".join(out)


def gear(cx, cy, r, teeth=18, color=INK, op=0.5, sw=2.2, ident="gear"):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rr = r if (i % 4) in (1, 2) else r * 0.86
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return (f'  <g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" '
            f'stroke-linejoin="round">\n    <path d="M {" L ".join(pts)} Z"/>\n'
            f'    <circle cx="{cx}" cy="{cy}" r="{r * 0.32:.1f}"/>\n    <circle cx="{cx}" cy="{cy}" r="{r * 0.1:.1f}"/>\n  </g>')


def dimension(x1, y1, x2, y2, label, color=INK, op=0.7, ident="dimension"):
    """A drafting dimension line with end ticks and a small mono label."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return (f'  <g id="{ident}" stroke="{color}" stroke-opacity="{op}" stroke-width="2" fill="{color}">\n'
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>\n'
            f'    <line x1="{x1}" y1="{y1 - 14}" x2="{x1}" y2="{y1 + 14}"/>\n'
            f'    <line x1="{x2}" y1="{y2 - 14}" x2="{x2}" y2="{y2 + 14}"/>\n'
            f'    <text x="{mx}" y="{my - 14}" text-anchor="middle" font-family="{MONO}" font-size="20" '
            f'stroke="none" fill-opacity="{op}">{label}</text>\n  </g>')


def register(x, y, color=INK, op=0.6, ident="register"):
    """A printer's registration mark."""
    return (f'  <g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="2">\n'
            f'    <circle cx="{x}" cy="{y}" r="16"/>\n    <line x1="{x - 26}" y1="{y}" x2="{x + 26}" y2="{y}"/>\n'
            f'    <line x1="{x}" y1="{y - 26}" x2="{x}" y2="{y + 26}"/>\n  </g>')


def head(w, h, title, desc):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Ideas, Figured Out. | Archive Collage | {title}
     {w} x {h}. Editable: every group has an id; photos live in the <image id="...-slot"> elements (point href at a
     cut-out made with make_cutout.py, or any PNG/JPG). Text is live text. Source: kit/branding/collage/build_collage.py -->
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <title>Ideas, Figured Out. {title}</title>
  <desc>{desc}</desc>
'''


def bg_image(w, h, name):
    return f'  <image id="paper" href="textures/{name}" x="0" y="0" width="{w}" height="{h}" preserveAspectRatio="none"/>\n'


# ---------------------------------------------------------------- templates
def t_thumbnail():
    W, H = 1920, 1080
    cx, cy, r = 1290, 520, 380
    return (head(W, H, "Thumbnail: portrait on the disc", "Paper ground, vermilion disc, a halftone portrait "
                 "cut-out over it, a patent-style stator drawing behind, and a 2-4 word headline on the left.")
            + bg_image(W, H, "paper_1920x1080.jpg")
            + stator(cx + 300, cy + 300, 330, op=0.32, ident="stator-drawing") + "\n"
            + f'  <circle id="disc" cx="{cx}" cy="{cy}" r="{r}" fill="{RED}"/>\n'
            + gear(cx - 400, cy - 300, 120, op=0.38, ident="gear-drawing") + "\n"
            + f'  <image id="portrait-slot" href="slots/portrait_cutout.png" x="{cx - 380}" y="{cy - 400}" '
              f'width="760" height="900" preserveAspectRatio="xMidYMax meet"/>\n'
            + '  <g id="headline">\n'
            + f'    <rect id="year-tag" x="120" y="250" width="150" height="58" fill="{RED}"/>\n'
            + f'    <text id="year" x="195" y="294" text-anchor="middle" font-family="{DISPLAY}" font-size="40" fill="{CREAM}">1931</text>\n'
            + f'    <text id="line-1" x="114" y="460" font-family="{DISPLAY}" font-size="150" fill="{INK}">THE MAP</text>\n'
            + f'    <text id="line-2" x="114" y="620" font-family="{DISPLAY}" font-size="150" fill="{INK}">NOBODY</text>\n'
            + f'    <text id="line-3" x="114" y="780" font-family="{DISPLAY}" font-size="150" fill="{RED}">ASKED FOR</text>\n'
            + "  </g>\n"
            + dimension(120, 860, 640, 860, "FIG. 1 \u2014 1 : 1", ident="dimension") + "\n"
            + register(1820, 100) + "\n" + register(100, 980) + "\n</svg>\n")


def t_title_card():
    W, H = 1920, 1080
    cx, cy = 1490, 540
    oval = ellipse_pts(cx, cy, 245, 330)
    return (head(W, H, "Chapter card", "Charcoal paper, a vermilion part tag, the chapter title in one clean line of "
                 "condensed type over a short vermilion rule, and an oval portrait in torn paper on the disc.")
            + f'  <defs>\n    <clipPath id="oval-clip"><path d="{torn_path(oval, amp=4, step=10, seed=11)}"/></clipPath>\n'
              f'  </defs>\n'
            + bg_image(W, H, "paper_dark_1920x1080.jpg")
            + gear(330, 860, 150, teeth=22, color=CREAM, op=0.12, ident="gear-drawing") + "\n"
            + f'  <circle id="disc" cx="{cx}" cy="{cy}" r="380" fill="{RED}"/>\n'
            + f'  <path id="oval-paper" d="{torn_path(ellipse_pts(cx, cy, 265, 350), amp=7, step=8, seed=12)}" fill="{CREAM}"/>\n'
            + f'  <image id="portrait-slot" href="slots/portrait_oval.png" x="{cx - 245}" y="{cy - 330}" width="490" '
              f'height="660" preserveAspectRatio="xMidYMid slice" clip-path="url(#oval-clip)"/>\n'
            + '  <g id="title">\n'
            + f'    <rect id="part-tag" x="140" y="380" width="230" height="78" fill="{RED}"/>\n'
            + f'    <text id="part" x="255" y="437" text-anchor="middle" font-family="{DISPLAY}" font-size="52" fill="{CREAM}">PART 2</text>\n'
            + f'    <text id="chapter-title" x="132" y="660" font-family="{DISPLAY}" font-size="176" fill="{CREAM}">THE BRIDGE</text>\n'
            + f'    <line id="title-rule" x1="140" y1="712" x2="360" y2="712" stroke="{RED}" stroke-width="10"/>\n'
            + f'    <text id="chapter-sub" x="140" y="780" font-family="{SERIF_I}" font-style="italic" font-size="40" fill="{CREAM}" fill-opacity="0.72">A year, a place, and what was at stake</text>\n'
            + "  </g>\n</svg>\n")


def t_lower_third():
    W, H = 1920, 1080
    return (head(W, H, "Lower third (transparent)", "A name tag for the bottom-left of a frame: vermilion bar, "
                 "charcoal plate, the name in display caps and an italic line under it. Transparent elsewhere.")
            + '  <g id="lower-third">\n'
            + f'    <rect id="plate" x="96" y="836" width="660" height="150" fill="{CHAR}" fill-opacity="0.92"/>\n'
            + f'    <rect id="bar" x="96" y="836" width="14" height="150" fill="{RED}"/>\n'
            + f'    <text id="name" x="136" y="910" font-family="{DISPLAY}" font-size="64" fill="{CREAM}">HARRY BECK, 1931</text>\n'
            + f'    <text id="subline" x="138" y="962" font-family="{SERIF_I}" font-style="italic" font-size="34" '
              f'fill="{CREAM}" fill-opacity="0.85">Engineering draughtsman, London</text>\n'
            + "  </g>\n</svg>\n")


def t_split():
    W, H = 1920, 1080
    seam = [(1010, -20), (1010, 1100)]
    jag = torn_path([(1010, -20), (1040, 1100)], amp=26, step=40, seed=21, closed=False)
    right_poly = jag + " L 1940 1100 L 1940 -20 Z"
    return (head(W, H, "Split: archive and drawing", "Left: an archive photo slot (halftone). A torn zigzag seam. "
                 "Right: paper with a patent-style figure (stator, gear, dimension line, figure labels) or a second slot.")
            + f'  <defs><clipPath id="right-clip"><path d="{right_poly}"/></clipPath></defs>\n'
            + f'  <rect id="left-ground" x="0" y="0" width="{W}" height="{H}" fill="{CHAR}"/>\n'
            + f'  <image id="archive-slot" href="slots/archive_halftone.png" x="0" y="0" width="1100" height="1080" '
              f'preserveAspectRatio="xMidYMid slice"/>\n'
            + f'  <path id="seam-paper" d="{torn_path([(1000, -20), (1030, 1100)], amp=26, step=40, seed=22, closed=False)} L 1940 1100 L 1940 -20 Z" fill="{CREAM}"/>\n'
            + '  <g id="drawing-sheet" clip-path="url(#right-clip)">\n'
            + "  " + bg_image(W, H, "paper_1920x1080.jpg").strip() + "\n"
            + stator(1430, 430, 230, ident="fig-1") + "\n"
            + gear(1300, 860, 110, ident="fig-2") + "\n"
            + gear(1505, 860, 80, teeth=13, ident="fig-3") + "\n"
            + dimension(1200, 720, 1660, 720, "\u00d8 460", ident="fig-1-dimension") + "\n"
            + f'    <text id="fig-1-label" x="1700" y="250" font-family="{SERIF_I}" font-style="italic" font-size="40" fill="{INK}">Fig. 1.</text>\n'
            + f'    <text id="fig-2-label" x="1640" y="900" font-family="{SERIF_I}" font-style="italic" font-size="40" fill="{INK}">Fig. 2.</text>\n'
            + f'    <text id="sheet-header" x="1180" y="110" font-family="{SERIF_I}" font-size="34" fill="{INK}" fill-opacity="0.8">(No Model.)   INVENTOR\u2019S SHEET</text>\n'
            + register(1840, 1000) + "\n  </g>\n</svg>\n")


SAFE = (507, 508.5, 1546, 423)


def safe_layers():
    def box(i, r, label, dash):
        x, y, w, h = r
        return (f'    <g id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#FF3B7F" '
                f'stroke-width="3" stroke-dasharray="{dash}"/><text x="{x + 16}" y="{y + 36}" font-family="{MONO}" '
                f'font-size="24" fill="#FF3B7F">{label}</text></g>')
    return ("  <!-- GUIDES ONLY: hide or delete before exporting (../export_branding.sh-style strip; see README). -->\n"
            '  <g id="safe-zones" pointer-events="none">\n'
            + box("safe-tv", (0, 0, 2560, 1440), "TV: full 2560 x 1440", "6 10") + "\n"
            + box("safe-desktop", (0, 508.5, 2560, 423), "Desktop: 2560 x 423", "18 12") + "\n"
            + box("safe-mobile", SAFE, "All devices: 1546 x 423 (text and faces here)", "none") + "\n  </g>")


def t_banner():
    W, H = 2560, 1440
    sx, sy, sw, sh = SAFE
    cy = sy + sh / 2
    cx = 1650
    return (head(W, H, "Banner: archive collage", "Paper ground, patent line work across the full width, the "
                 "vermilion disc with a portrait cut-out, and the channel name and tagline inside the all-devices area.")
            + bg_image(W, H, "paper_2560x1440.jpg")
            + stator(380, 1060, 420, op=0.22, ident="stator-drawing") + "\n"
            + gear(2300, 330, 230, teeth=24, op=0.22, ident="gear-drawing") + "\n"
            + f'  <circle id="disc" cx="{cx}" cy="{cy}" r="250" fill="{RED}"/>\n'
            + f'  <image id="portrait-slot" href="slots/portrait_cutout.png" x="{cx - 230}" y="{sy - 40:.0f}" '
              f'width="460" height="{sh + 40:.0f}" preserveAspectRatio="xMidYMax meet"/>\n'
            + '  <g id="content">\n'
            + f'    <text id="channel-name" x="{sx + 40}" y="{cy + 10:.0f}" font-family="{DISPLAY}" font-size="112" fill="{INK}">IDEAS, FIGURED OUT.</text>\n'
            + f'    <rect id="tag" x="{sx + 44}" y="{cy + 44:.0f}" width="300" height="50" fill="{RED}"/>\n'
            + f'    <text id="tag-text" x="{sx + 194}" y="{cy + 81:.0f}" text-anchor="middle" font-family="{DISPLAY}" font-size="34" fill="{CREAM}">@IDEAS_FIGURED_OUT</text>\n'
            + f'    <text id="tagline" x="{sx + 44}" y="{cy + 150:.0f}" font-family="{SERIF_I}" font-style="italic" font-size="44" fill="{INK}">The people behind the ideas.</text>\n'
            + "  </g>\n"
            + dimension(sx + 44, cy - 130, sx + 640, cy - 130, "STORIES \u00b7 HISTORY \u00b7 SCIENCE", ident="dimension") + "\n"
            + register(2480, 80) + "\n" + register(80, 1360) + "\n"
            + safe_layers() + "\n</svg>\n")


def t_short_cover():
    W, H = 1080, 1920
    cx, cy = 540, 980
    return (head(W, H, "Short / Reel cover (9:16)", "Portrait cut-out on the disc in the middle third, a 2-4 word "
                 "headline above, the year tag, patent line work behind; the lower third stays clear for app UI.")
            + bg_image(W, H, "paper_1080x1920.jpg")
            + stator(540, 1500, 380, op=0.2, ident="stator-drawing") + "\n"
            + f'  <circle id="disc" cx="{cx}" cy="{cy}" r="330" fill="{RED}"/>\n'
            + f'  <image id="portrait-slot" href="slots/portrait_cutout.png" x="{cx - 330}" y="{cy - 380}" '
              f'width="660" height="720" preserveAspectRatio="xMidYMax meet"/>\n'
            + '  <g id="headline">\n'
            + f'    <text id="line-1" x="540" y="430" text-anchor="middle" font-family="{DISPLAY}" font-size="150" fill="{INK}">HE DREW</text>\n'
            + f'    <text id="line-2" x="540" y="590" text-anchor="middle" font-family="{DISPLAY}" font-size="150" fill="{RED}">THE TUBE</text>\n'
            + f'    <rect id="year-tag" x="465" y="170" width="150" height="56" fill="{INK}"/>\n'
            + f'    <text id="year" x="540" y="212" text-anchor="middle" font-family="{DISPLAY}" font-size="40" fill="{CREAM}">1931</text>\n'
            + "  </g>\n" + register(980, 120) + "\n</svg>\n")


TEMPLATES = {"collage_thumbnail": t_thumbnail, "collage_title_card": t_title_card,
             "collage_lower_third": t_lower_third, "collage_split": t_split, "collage_banner": t_banner,
             "collage_short_cover": t_short_cover}


def write_cutout(img, out, **kw):
    """Run make_cutout's pipeline on an in-memory image (same result as the command-line tool)."""
    tmp = os.path.join(HERE, "slots", "_tmp_src.png")
    img.save(tmp)
    import subprocess
    import sys
    args = [sys.executable, os.path.join(HERE, "make_cutout.py"), tmp, out]
    for k, v in kw.items():
        args += [f"--{k}"] if v is True else [f"--{k}", str(v)]
    subprocess.run(args, check=True, capture_output=True)
    os.remove(tmp)


def main():
    t = os.path.join(HERE, "textures")
    for (w, h) in ((1920, 1080), (2560, 1440), (1080, 1920)):
        paper_texture(w, h).save(os.path.join(t, f"paper_{w}x{h}.jpg"), quality=86)
    paper_texture(1920, 1080, base=(22, 22, 23), dark=True, seed=2).save(os.path.join(t, "paper_dark_1920x1080.jpg"),
                                                                         quality=86)
    s = os.path.join(HERE, "slots")
    write_cutout(placeholder_bust(), os.path.join(s, "portrait_cutout.png"), dots=8, border=18, width=900)
    write_cutout(placeholder_bust(), os.path.join(s, "portrait_oval.png"), dots=8, border=0, width=700, oval=True)
    write_cutout(placeholder_archive(), os.path.join(s, "archive_halftone.png"), dots=7, border=0, width=1100,
                 rect=True, paper="#D8D2C6")
    for name, fn in TEMPLATES.items():
        with open(os.path.join(HERE, f"{name}.svg"), "w", encoding="utf-8") as fh:
            fh.write(fn())
        print(name + ".svg")


if __name__ == "__main__":
    main()
