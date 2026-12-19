#!/usr/bin/env python3
"""Build the "Ideas, Figured Out." branding kit (v2, print-and-patent style): 3 icons x 3 palettes and 2 banners x
3 palettes, as plain, editable SVG.

    python3 kit/branding/build_branding.py          # rewrites the SVGs in kit/branding/ and kit/branding/palettes/

The look (after the owner's references, 2026-12-19): a flat printed disc, a halftone shadow made of real vector dots,
and the mark drawn on the disc like a line in a patent drawing; around it, the quiet furniture of technical drawing
(registration crosses, a compass arc, dimension ticks). Flat colours only: no filters, gradients, masks, glow, 3D or
photos baked in. Every shape is a named element you can edit. The split banner has a photo/vector slot.

Palettes (background / accent; `ink` draws the mark on the disc, `text` sets type on the background):
    obsidian_amber   #090B0F / #F4D06F
    slate_cyan       #0B1017 / #38BDF8
    paper_vermilion  #F4EFE6 / #C83E2B   (the default; also the files at the top of kit/branding/)
    video_black      #000000 / #F4D06F   (v4: the episodes' own colours, from kit/dark_mode.py)
    black_vermilion  #000000 / #C83E2B

The v1 flat-minimal set is in git history (commit 8cad758).
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

PALETTES = {
    "paper_vermilion": {"bg": "#F4EFE6", "accent": "#C83E2B", "ink": "#1E1B18", "text": "#1E1B18",
                        "line": "#1E1B18", "panel": "#1B1917", "panel_text": "#F4EFE6", "label": "Paper & Vermilion"},
    "obsidian_amber": {"bg": "#090B0F", "accent": "#F4D06F", "ink": "#090B0F", "text": "#EDE6D8",
                       "line": "#F4D06F", "panel": "#15181F", "panel_text": "#EDE6D8", "label": "Obsidian & Amber"},
    "slate_cyan": {"bg": "#0B1017", "accent": "#38BDF8", "ink": "#0B1017", "text": "#E2E8F0",
                   "line": "#38BDF8", "panel": "#131B26", "panel_text": "#E2E8F0", "label": "Slate & Cyan"},
    # v4: the videos' own palette (kit/dark_mode.py): pure black, GOLD for the answer, FG text, the dot grid colour
    "video_black": {"bg": "#000000", "accent": "#F4D06F", "ink": "#000000", "text": "#D8DEE9", "line": "#88C0D0",
                    "panel": "#11141B", "panel_text": "#D8DEE9", "label": "Video Black & Gold",
                    "dots": "#1E222D", "dots_op": 1, "path": "#4C566A", "path_op": 1},
    "black_vermilion": {"bg": "#000000", "accent": "#C83E2B", "ink": "#000000", "text": "#EDE6D8",
                        "line": "#EDE6D8", "panel": "#11141B", "panel_text": "#EDE6D8",
                        "label": "Black & Vermilion", "dots": "#1E222D", "dots_op": 1, "path": "#4C566A",
                        "path_op": 1},
}
DEFAULT = "paper_vermilion"
DISPLAY = "'Anton', 'Oswald', 'Bebas Neue', 'League Gothic', 'Arial Narrow', sans-serif"
SERIF_I = "'C059', 'Century Schoolbook', 'New Century Schoolbook', Georgia, serif"
MONO = "'DejaVu Sans Mono', 'IBM Plex Mono', 'Courier New', monospace"


# ---------------------------------------------------------------- shared pieces
def halftone(cx, cy, r, color, opacity=0.3, step=22, max_dot=8.5, dirx=-0.7, diry=0.7, start=0.15, ident="halftone"):
    """A printed shadow on the disc made of vector dots: dot size grows towards (dirx, diry) (lower left by default).
    Real circles, so the texture stays editable and sharp at any size."""
    dots = []
    n = int(r // step) + 1
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x = cx + i * step + (step / 2 if j % 2 else 0)
            y = cy + j * step * 0.866
            dx, dy = x - cx, y - cy
            if dx * dx + dy * dy > (r - max_dot) ** 2:
                continue
            t = (dx * dirx + dy * diry) / r                       # -1 .. 1 across the disc
            k = (t - start) / (1 - start)
            if k <= 0:
                continue
            rad = max_dot * min(1.0, k) ** 0.85
            if rad < 0.9:
                continue
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.2f}"/>')
    return f'<g id="{ident}" fill="{color}" fill-opacity="{opacity}">' + "".join(dots) + "</g>"


def register(x, y, s, color, op=0.6, sw=2, ident="register"):
    """A printer's registration cross: a small circle and a cross through it."""
    return (f'<g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}">'
            f'<circle cx="{x}" cy="{y}" r="{s * 0.42:.1f}"/><path d="M {x - s} {y} H {x + s} M {x} {y - s} V {y + s}"/></g>')


def compass_arc(cx, cy, r, a0, a1, color, op=0.45, sw=2, ident="compass-arc"):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return (f'<path id="{ident}" d="M {p0[0]:.1f} {p0[1]:.1f} A {r} {r} 0 {large} 1 {p1[0]:.1f} {p1[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" stroke-dasharray="2 10" '
            f'stroke-linecap="round"/>')


def gear(cx, cy, r, teeth, color, op, sw, ident="gear"):
    pts = []
    for k in range(teeth * 4):
        a = 2 * math.pi * k / (teeth * 4)
        rr = r if (k % 4) in (0, 1) else r * 0.86
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return (f'<g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}" '
            f'stroke-linejoin="round"><polygon points="{" ".join(pts)}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.26:.1f}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.09:.1f}"/></g>')


def stator(cx, cy, r, slots, color, op, sw, ident="stator"):
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', f'<circle cx="{cx}" cy="{cy}" r="{r * 0.78:.1f}"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r * 0.36:.1f}"/>']
    for k in range(slots):
        a = 2 * math.pi * k / slots
        x1, y1 = cx + r * 0.78 * math.cos(a), cy + r * 0.78 * math.sin(a)
        x2, y2 = cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a)
        s.append(f'<path d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}"/>')
    return (f'<g id="{ident}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}">'
            + "".join(s) + "</g>")


def torn_vertical(x, y0, y1, amp=14, step=11, seed=4):
    """A torn paper edge running down the page at about x: the points of a jagged, fibrous line."""
    rnd = random.Random(seed)
    pts, y, drift = [], y0, 0.0
    while y <= y1:
        drift = 0.7 * drift + rnd.uniform(-1, 1) * amp * 0.6
        pts.append((x + drift + rnd.uniform(-amp, amp) * 0.35, y))
        y += step * rnd.uniform(0.6, 1.4)
    pts.append((x, y1))
    return pts


# ---------------------------------------------------------------- icons (1024 x 1024)
# The disc sits slightly up and right of centre, like a printed sun; every part stays within r = 400 of the centre,
# inside YouTube's round crop. The mark lives ON the disc, drawn in `ink`; the drawing furniture around it uses the
# accent at low opacity, so each file is the background, the accent and one ink colour.
CX, CY, R = 530, 494, 300      # R is the design radius the marks are drawn for
DISC_SCALE = 1.12              # the disc and mark are drawn 12 % larger than the design radius (r = 336 on screen)
STROKE = 46


def icon_frame(title, desc, mark, p, furniture=True):
    furn = ""
    if furniture:
        furn = ("  <g id=\"drawing-furniture\">\n    "
                + compass_arc(CX, CY, R * DISC_SCALE + 30, 150, 300, p["line"], op=0.55, sw=4) + "\n    "
                + register(268, 786, 26, p["line"], op=0.7, sw=3, ident="register-cross") + "\n  </g>\n")
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Ideas, Figured Out. | {title} | palette: {p["label"]} ({p["bg"]} / {p["accent"]})
     1024 x 1024, stroke-based mark, no text, flat colour (no filters, gradients or masks). Everything stays inside
     r = 400 of the centre (YouTube's round crop). Layers: background, disc (+ vector halftone), mark,
     drawing-furniture. Source: kit/branding/build_branding.py -->
<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" role="img" aria-labelledby="t d">
  <title id="t">Ideas, Figured Out. {title}</title>
  <desc id="d">{desc}</desc>
  <rect id="background" x="0" y="0" width="1024" height="1024" fill="{p["bg"]}"/>
{furn}  <g id="disc" transform="translate({CX} {CY}) scale({DISC_SCALE}) translate({-CX} {-CY})">
    <circle id="disc-fill" cx="{CX}" cy="{CY}" r="{R}" fill="{p["accent"]}"/>
    {halftone(CX, CY, R, p["ink"], opacity=0.38, start=0.05)}
  </g>
  <g id="mark" transform="translate({CX} {CY}) scale({DISC_SCALE}) translate({-CX} {-CY})" fill="none" stroke="{p["ink"]}" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">
{mark}
  </g>
</svg>
'''


def monogram(p):
    # The disc is the O; the ink stem is the I and the F's spine; two bars finish the F. A hairline construction
    # circle and centre tick read as a compass drawing.
    return icon_frame("Monogram", "A printed disc (the O) with an I and F drawn on it as one geometric mark, a "
                      "hairline construction circle, and drafting marks around it.", f'''    <circle id="construction" cx="{CX}" cy="{CY}" r="212" stroke-width="3" stroke-opacity="0.45" stroke-dasharray="3 12"/>
    <path id="i-stem" d="M {CX - 70} {CY - 170} V {CY + 170}"/>
    <path id="f-top-bar" d="M {CX - 70} {CY - 138} H {CX + 120}"/>
    <path id="f-mid-bar" d="M {CX - 70} {CY - 8} H {CX + 76}"/>''', p)


def path_node(p):
    # One stroke rising from an open start, one rounded turn, and a solid node where it lands; dimension ticks
    # along the rise like a drawing's measurement.
    sx, sy = CX - 150, CY + 168
    return icon_frame("Path and node", "A printed disc with one continuous ink stroke drawn on it: up from an open "
                      "start, one turn, landing on a solid node. Dimension ticks and drafting marks around it.", f'''    <circle id="start" cx="{sx}" cy="{sy}" r="22" stroke-width="16"/>
    <path id="path" d="M {sx} {sy - 44} V {CY - 20} A 120 120 0 0 1 {sx + 120} {CY - 140} H {CX + 96}"/>
    <circle id="node" cx="{CX + 150}" cy="{CY - 140}" r="48" fill="{p["ink"]}" stroke="none"/>
    <path id="dimension-ticks" d="M {sx - 58} {sy - 44} H {sx - 30} M {sx - 58} {CY - 20} H {sx - 30} M {sx - 44} {sy - 44} V {CY - 20}" stroke-width="4" stroke-opacity="0.6"/>''', p)


def aperture(p):
    # Printer's crop marks frame a small square on the disc, with an anchor point at its lower left.
    s, a = 178, 66
    br = []
    for cx, cy, dx, dy, nm in ((CX - s, CY - s, 1, 1, "tl"), (CX + s, CY - s, -1, 1, "tr"),
                               (CX + s, CY + s, -1, -1, "br"), (CX - s, CY + s, 1, -1, "bl")):
        br.append(f'    <path id="crop-{nm}" d="M {cx} {cy + dy * a} V {cy} H {cx + dx * a}" stroke-width="22"/>')
    return icon_frame("Aperture", "A printed disc with crop marks drawn on it framing a small square, and a solid "
                      "anchor point at its lower left: a frame around an idea, and the point it rests on.",
                      "\n".join(br) + f'''
    <rect id="inner-frame" x="{CX - 76}" y="{CY - 92}" width="168" height="168" rx="8" stroke-width="36"/>
    <circle id="anchor" cx="{CX - 76}" cy="{CY + 76}" r="40" fill="{p["ink"]}" stroke="none"/>''', p)


ICONS = {"icon_monogram": monogram, "icon_path_node": path_node, "icon_aperture": aperture}


# ---------------------------------------------------------------- banners (2560 x 1440)
W, H = 2560, 1440
DESK = (0, 508.5, 2560, 423)
SAFE = (507, 508.5, 1546, 423)
SX, SY, SW, SH = SAFE
MID = SY + SH / 2                     # 720


def safe_zone_layers():
    def box(i, r, label, dash):
        x, y, w, h = r
        return (f'    <g id="{i}">\n      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#FF3B7F" '
                f'stroke-width="3" stroke-dasharray="{dash}"/>\n      <text x="{x + 16}" y="{y + 36}" '
                f'font-family="{MONO}" font-size="24" fill="#FF3B7F">{label}</text>\n    </g>')
    return ("  <!-- GUIDES ONLY: hide or delete the group below before exporting (export_branding.sh strips it). -->\n"
            '  <g id="safe-zones" pointer-events="none">\n'
            + box("safe-tv", (0, 0, W, H), "TV: full 2560 x 1440", "6 10") + "\n"
            + box("safe-desktop", DESK, "Desktop: 2560 x 423 (max width)", "18 12") + "\n"
            + box("safe-mobile", SAFE, "All devices / mobile: 1546 x 423 (keep text and logo here)", "none")
            + "\n  </g>")


def banner_head(title, desc, p):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Ideas, Figured Out. | {title} | palette: {p["label"]} ({p["bg"]} / {p["accent"]})
     2560 x 1440 YouTube channel art, flat colour (no filters, gradients or masks). Layers: background, drawing (grid
     and patent line work), artwork / photo-slot, content (live, editable text), safe-zones (guides: remove before
     export). Fonts: Anton (display), C059 (italic serif), DejaVu Sans Mono (labels), with common fallbacks.
     Source: kit/branding/build_branding.py -->
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Ideas, Figured Out. {title}</title>
  <desc id="d">{desc}</desc>
  <rect id="background" x="0" y="0" width="{W}" height="{H}" fill="{p["bg"]}"/>
'''


def disc_mark(p, cx, cy, r, ident="disc-mark"):
    """The path-and-node icon's disc and mark, redrawn at banner scale (same geometry as icon_path_node)."""
    k = r / R
    sx, sy = cx - 150 * k, cy + 168 * k
    return (f'  <g id="{ident}">\n'
            f'    <circle cx="{cx}" cy="{cy}" r="{r}" fill="{p["accent"]}"/>\n    '
            + halftone(cx, cy, r, p["ink"], opacity=0.38, step=22 * k * 1.1, max_dot=8.5 * k * 1.1, start=0.05) + "\n"
            + f'    <g fill="none" stroke="{p["ink"]}" stroke-width="{STROKE * k:.1f}" stroke-linecap="round" stroke-linejoin="round">\n'
            f'      <circle cx="{sx:.1f}" cy="{sy:.1f}" r="{22 * k:.1f}" stroke-width="{16 * k:.1f}"/>\n'
            f'      <path d="M {sx:.1f} {sy - 44 * k:.1f} V {cy - 20 * k:.1f} A {120 * k:.1f} {120 * k:.1f} 0 0 1 '
            f'{sx + 120 * k:.1f} {cy - 140 * k:.1f} H {cx + 96 * k:.1f}"/>\n'
            f'      <circle cx="{cx + 150 * k:.1f}" cy="{cy - 140 * k:.1f}" r="{48 * k:.1f}" fill="{p["ink"]}" stroke="none"/>\n'
            '    </g>\n  </g>\n')


TAGLINE_LONG = "The people behind the ideas, and the problems they solved."
TAGLINE_SHORT = "The people behind the ideas."


def type_block(p, x, name_size=128, color=None, tag_text=None, tagline=TAGLINE_LONG, tag_size=36):
    c = color or p["text"]
    tag_text = tag_text or p["bg"]
    return f'''  <g id="content">
    <text id="kicker" x="{x}" y="{MID - 108}" font-family="{MONO}" font-size="26" fill="{c}" fill-opacity="0.7" letter-spacing="4">STORIES · HISTORY · SCIENCE · ENGINEERING</text>
    <text id="channel-name" x="{x - 4}" y="{MID + 30}" font-family="{DISPLAY}" font-size="{name_size}" fill="{c}" letter-spacing="1">IDEAS, FIGURED OUT.</text>
    <text id="tagline" x="{x}" y="{MID + 96}" font-family="{SERIF_I}" font-style="italic" font-size="{tag_size}" fill="{c}" fill-opacity="0.85">{tagline}</text>
    <rect id="handle-tag" x="{x}" y="{MID + 126}" width="352" height="50" fill="{p["accent"]}"/>
    <text id="handle" x="{x + 176}" y="{MID + 162}" text-anchor="middle" font-family="{DISPLAY}" font-size="32" fill="{tag_text}" letter-spacing="2">@IDEAS_FIGURED_OUT</text>
  </g>
'''


def minimalist(p):
    lines = []
    for x in range(80, W, 80):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for y in range(80, H, 80):
        lines.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    tx = SX + 560
    return (banner_head("Minimalist banner", "A faint drafting grid, the printed disc with the path-and-node mark, "
                        "the channel name once in condensed capitals, an italic tagline and the handle on a tag, "
                        "with registration crosses and a dimension line; all type inside the all-devices area.", p)
            + '  <g id="drawing">\n'
            + f'    <g id="grid" stroke="{p["line"]}" stroke-opacity="0.07" stroke-width="1.2">' + "".join(lines) + "</g>\n"
            + "    " + register(SX - 120, SY + 40, 22, p["line"], op=0.55, ident="register-left") + "\n"
            + "    " + register(SX + SW + 120, SY + SH - 40, 22, p["line"], op=0.55, ident="register-right") + "\n"
            + "    " + compass_arc(SX + 250, MID, 250, 110, 250, p["line"], op=0.5, sw=3) + "\n"
            + f'    <g id="dimension" stroke="{p["line"]}" stroke-opacity="0.55" stroke-width="2" fill="none">'
              f'<path d="M {tx} {SY + SH - 18} H {SX + SW - 40} M {tx} {SY + SH - 30} V {SY + SH - 6} '
              f'M {SX + SW - 40} {SY + SH - 30} V {SY + SH - 6}"/></g>\n'
            + f'    <text id="fig-label" x="{(tx + SX + SW - 40) / 2:.0f}" y="{SY + SH - 28}" text-anchor="middle" '
              f'font-family="{MONO}" font-size="20" fill="{p["line"]}" fill-opacity="0.6" letter-spacing="3">FIG. 1</text>\n'
            + "    " + stator(2240, 1180, 260, 30, p["line"], 0.12, 2, ident="stator-drawing") + "\n"
            + "  </g>\n"
            + disc_mark(p, SX + 250, MID, 186)
            + type_block(p, tx)
            + safe_zone_layers() + "\n</svg>\n")


def split_editorial(p):
    split = 1100
    pts = torn_vertical(split, -10, H + 10, seed=9)
    panel = ("M -10 -10 " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts) + f" L -10 {H + 10} Z")
    rim = " ".join(f"L {x + 14:.1f} {y:.1f}" for x, y in pts)
    rim_path = f"M -10 -10 L {pts[0][0] + 14:.1f} {pts[0][1]:.1f} {rim} L -10 {H + 10} Z"
    acx, acy, ar = 830, MID, 196
    tx = split + 80                              # the type column: tx .. 2053 (the all-devices edge)
    return (banner_head("Split-editorial banner", "Left: a dark panel with a torn paper edge holding a photo or vector "
                        "slot (default: the printed disc with patent line work); right: the channel name, tagline and "
                        "handle in clean type on the paper colour.", p)
            + '  <g id="drawing">\n'
            + f'    <g id="grid" stroke="{p["line"]}" stroke-opacity="0.06" stroke-width="1.2">'
            + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(split + 80, W, 80))
            + "".join(f'<line x1="{split}" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(80, H, 80)) + "</g>\n"
            + "    " + register(SX + SW + 110, SY + 40, 22, p["line"], op=0.55, ident="register-right") + "\n"
            + "  </g>\n"
            + f'  <path id="torn-rim" d="{rim_path}" fill="{p["panel_text"]}" fill-opacity="0.92"/>\n'
            + f'  <path id="panel" d="{panel}" fill="{p["panel"]}"/>\n'
            + f'''  <!-- PHOTO / VECTOR SLOT. The default artwork is vector. To use a photo or a cut-out instead:
       1. make it with kit/branding/collage/make_cutout.py (a halftone cut-out with a torn rim, transparent PNG),
       2. set display="inline" on <image id="photo"> and point href at it,
       3. hide or delete <g id="artwork">.
       Keep the subject inside x {SX}-{split - 40}, y {SY:.0f}-{SY + SH:.0f} (the part every device shows). -->
  <g id="photo-slot">
    <g id="artwork">
      {stator(acx, acy, 330, 36, p["panel_text"], 0.14, 2, ident="stator-drawing")}
      {gear(acx - 300, acy + 330, 120, 20, p["panel_text"], 0.12, 2, ident="gear-drawing")}
'''
            + disc_mark(p, acx, acy, ar, ident="disc-mark").replace("\n  ", "\n      ")
            + f'''      {register(acx + 300, acy - 170, 20, p["panel_text"], op=0.5, ident="register-panel")}
    </g>
    <image id="photo" display="none" href="collage/slots/portrait_cutout.png" x="{acx - 260}" y="{SY - 60:.0f}" width="520" height="560" preserveAspectRatio="xMidYMax meet"/>
  </g>
'''
            + type_block(p, tx, name_size=100, tagline=TAGLINE_SHORT, tag_size=38)
            + safe_zone_layers() + "\n</svg>\n")


# ---------------------------------------------------------------- the layered banner (v3)
# The v2 look plus optional layers, each its own <g id="layer-..."> that can be hidden (display="none") or deleted:
#   layer-motion        printed speed lines streaking back from the disc       (after Mustard's motion streaks)
#   layer-hero-drawing  an exploded technical drawing on a centre line, with numbered balloons
#                                                                               (after Real Engineering's cutaways)
#   layer-macro-slot    an optional close-up photo (macro texture) behind the right side, hidden by default
#                                                                               (after New Mind's macro shots)
#   layer-annotation    a ring round the node, a leader line and a "FIG. 2" label  (after Mustard's callout circles)
#   layer-title-block   an engineering drawing's title block, desktop/TV only
#   content             a two-tier title (small word over a big word, after Mustard) and a serif question
#                       tagline (after Artem Kirsanov's titles)
# Flat colour throughout: strokes and fills only, no glow, no gradients, no filters.

def exploded_view(cx, cy, color, k=1.0, ax=0.94, ay=0.34, start=-100, end=1000,
                  layout=((240, 150, 26, "gear"), (450, 110, 46, "bearing"), (630, 74, 10, "washer"),
                          (740, 40, 200, "shaft"))):
    """A shaft, a bearing, a washer and a gear pulled apart along a dash-dot centre line (drawn flat: each part is
    a pair of ellipses joined by tangent lines, a disc seen edge-on at an angle). Returns (svg parts, balloon
    anchor points, one per part)."""
    # (ax, ay) is the axis direction (default: right and slightly down); `layout` places each part along it

    def at(t):
        return cx + ax * t * k, cy + ay * t * k

    parts, anchors = [], []
    x0, y0 = at(start)
    x1, y1 = at(end)
    parts.append(f'<path id="centre-line" d="M {x0:.0f} {y0:.0f} L {x1:.0f} {y1:.0f}" stroke-dasharray="40 10 6 10"/>')
    for t, r, th, kind in layout:
        px, py = at(t)
        qx, qy = at(t + th)
        rx, ry = r * 0.36 * k, r * k
        g = [f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{rx:.0f}" ry="{ry:.0f}"/>',
             f'<ellipse cx="{qx:.0f}" cy="{qy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}"/>',
             f'<path d="M {px:.0f} {py - ry:.0f} L {qx:.0f} {qy - ry:.0f} M {px:.0f} {py + ry:.0f} L {qx:.0f} {qy + ry:.0f}"/>']
        if kind == "gear":                                 # teeth as short ticks round the near face
            for i in range(0, 360, 15):
                a = math.radians(i)
                g.append(f'<path d="M {px + rx * math.cos(a):.0f} {py + ry * math.sin(a):.0f} '
                         f'L {px + rx * 1.12 * math.cos(a):.0f} {py + ry * 1.12 * math.sin(a):.0f}"/>')
        if kind == "bearing":                              # inner race and the balls between the races
            g.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{rx * 0.55:.0f}" ry="{ry * 0.55:.0f}"/>')
            for i in range(0, 360, 30):
                a = math.radians(i)
                g.append(f'<circle cx="{px + rx * 0.78 * math.cos(a):.0f}" cy="{py + ry * 0.78 * math.sin(a):.0f}" '
                         f'r="{9 * k:.0f}"/>')
        if kind == "washer":
            g.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{rx * 0.45:.0f}" ry="{ry * 0.45:.0f}"/>')
        parts.append(f'<g id="part-{kind}">' + "".join(g) + "</g>")
        anchors.append((px, py - ry, py + ry))      # x, top, bottom
    return parts, anchors


def balloon(n, x, y, tx, ty, color, op):
    """A numbered drawing balloon with its leader line."""
    return (f'<g id="balloon-{n}" opacity="{op}"><path d="M {x:.0f} {y:.0f} L {tx:.0f} {ty + (22 if ty < y else -22):.0f}" stroke="{color}" '
            f'stroke-width="2" fill="none"/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="22" fill="none" stroke="{color}" '
            f'stroke-width="2.4"/><text x="{tx:.0f}" y="{ty + 9:.0f}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="24" fill="{color}">{n}</text></g>')


def layered(p):
    dcx, dcy, dr = 1730, MID, 186                       # the disc, right of centre, inside the all-devices box
    tx = SX + 60                                        # the type column
    grid = ("".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(80, W, 80))
            + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(80, H, 80)))
    # motion: printed speed lines streaking back (right and up) from behind the disc; flat strokes, varied
    rnd = random.Random(21)
    streaks = []
    ux, uy, nx, ny = 0.94, -0.34, 0.34, 0.94
    for _ in range(26):
        off = rnd.uniform(-dr * 0.95, dr * 0.95)
        ln = rnd.uniform(260, 820)
        sw = rnd.choice((2, 3, 4, 6))
        lead = rnd.uniform(40, 160)
        sx, sy = dcx + nx * off + ux * lead, dcy + ny * off + uy * lead
        streaks.append(f'<path d="M {sx:.0f} {sy:.0f} L {sx + ux * ln:.0f} {sy + uy * ln:.0f}" stroke-width="{sw}"/>')
    parts, anchors = exploded_view(dcx, dcy, p["line"])        # pulled apart to the right, clear of the type
    # part 1 sits beside the disc and the FIG. 2 label, so its balloon hangs below it; the rest float above
    balloons = [balloon(n, ax_, bot, ax_ + 46, bot + 110, p["line"], 0.6) if n == 1 else
                balloon(n, ax_, top, ax_ + 46, top - (110 if n % 2 else 70), p["line"], 0.6)
                for n, (ax_, top, bot) in enumerate(anchors, 1)]
    k = dr / R
    node_x, node_y = dcx + 150 * k, dcy - 140 * k       # the mark's node (same geometry as disc_mark)
    ring = p["text"] if p is PALETTES["paper_vermilion"] else p["bg"]
    macro = f'''  <!-- LAYER: macro photo slot (hidden by default). For a close-up texture behind the right side (a gear
       face, a circuit, a page of handwriting): make it with collage/make_cutout.py (rect mode, with a tint if you like),
       point href at it and set display="inline". Keep it quiet (opacity 0.25-0.4). -->
  <g id="layer-macro-slot" display="none">
    <image id="macro" href="collage/slots/archive_halftone.png" x="1300" y="0" width="1260" height="{H}" preserveAspectRatio="xMidYMid slice" opacity="0.3"/>
  </g>
'''
    motion = (f'  <g id="layer-motion" fill="none" stroke="{p["accent"]}" stroke-opacity="0.32" stroke-linecap="round">\n'
              f'    {"".join(streaks)}\n  </g>\n')
    hero = (f'  <g id="layer-hero-drawing" fill="none" stroke="{p["line"]}" stroke-opacity="0.42" stroke-width="2.2" '
            f'stroke-linejoin="round">\n    {"".join(parts)}\n    {"".join(balloons)}\n  </g>\n')
    rr = 58 * k + 18                                    # callout ring radius
    lab_x = dcx - dr - 60                               # right end of the FIG. 2 label, clear of the disc
    annotation = f'''  <g id="layer-annotation" fill="none">
    <circle id="callout-ring" cx="{node_x:.0f}" cy="{node_y:.0f}" r="{rr:.0f}" stroke="{ring}" stroke-width="4" stroke-opacity="0.9"/>
    <!-- the label sits up and to the left, between the kicker and the disc, so it stays inside the mobile safe box -->
    <path id="callout-leader" d="M {node_x - rr * 0.72:.0f} {node_y - rr * 0.72:.0f} L {node_x - rr - 40:.0f} {SY + 40:.0f} H {lab_x + 14:.0f}" stroke="{p["line"]}" stroke-width="2.5" stroke-opacity="0.75"/>
    <text id="callout-label" x="{lab_x:.0f}" y="{SY + 48:.0f}" text-anchor="end" font-family="{MONO}" font-size="22" fill="{p["line"]}" fill-opacity="0.85" letter-spacing="3">FIG. 2 · THE TURN</text>
  </g>
'''
    title_block = f'''  <!-- title block: bottom right of the sheet, where engineering drawings keep it (seen on TVs only) -->
  <g id="layer-title-block" font-family="{MONO}" fill="{p["line"]}" fill-opacity="0.6">
    <rect x="2020" y="1290" width="480" height="104" fill="none" stroke="{p["line"]}" stroke-opacity="0.5" stroke-width="2"/>
    <path d="M 2020 1326 H 2500 M 2260 1326 V 1394" stroke="{p["line"]}" stroke-opacity="0.5" stroke-width="1.5" fill="none"/>
    <text x="2036" y="1316" font-size="18" letter-spacing="3">IDEAS, FIGURED OUT. · DWG NO. 1</text>
    <text x="2036" y="1368" font-size="16" letter-spacing="2">SCALE 1 : 1</text>
    <text x="2276" y="1368" font-size="16" letter-spacing="2">SHEET 1 OF 1</text>
  </g>
'''
    content = f'''  <g id="content">
    <text id="kicker" x="{tx}" y="{SY + 84:.0f}" font-family="{MONO}" font-size="24" fill="{p["text"]}" fill-opacity="0.7" letter-spacing="4">STORIES · HISTORY · SCIENCE · ENGINEERING</text>
    <text id="title-small" x="{tx - 2}" y="{SY + 168:.0f}" font-family="{DISPLAY}" font-size="72" fill="{p["text"]}" letter-spacing="2">IDEAS,</text>
    <text id="title-big" x="{tx - 6}" y="{SY + 318:.0f}" font-family="{DISPLAY}" font-size="164" fill="{p["text"]}" letter-spacing="1">FIGURED OUT.</text>
    <text id="tagline" x="{tx}" y="{SY + 388:.0f}" font-family="{SERIF_I}" font-style="italic" font-size="44" fill="{p["text"]}" fill-opacity="0.88">How did they figure it out?</text>
    <rect id="handle-tag" x="{tx + 590}" y="{SY + 354:.0f}" width="330" height="48" fill="{p["accent"]}"/>
    <text id="handle" x="{tx + 755}" y="{SY + 389:.0f}" text-anchor="middle" font-family="{DISPLAY}" font-size="30" fill="{p["bg"]}" letter-spacing="2">@IDEAS_FIGURED_OUT</text>
  </g>
'''
    return (banner_head("Layered banner", "The print-and-patent look with optional layers: printed speed lines, an "
                        "exploded technical drawing with numbered balloons, a callout ring on the mark, an engineering "
                        "title block, an optional macro photo slot, and a two-tier title with a serif question "
                        "tagline.", p)
            + '  <g id="drawing">\n'
            + f'    <g id="grid" stroke="{p["line"]}" stroke-opacity="0.06" stroke-width="1.2">{grid}</g>\n'
            + "    " + register(SX - 120, SY + 40, 22, p["line"], op=0.55, ident="register-left") + "\n"
            + "  </g>\n"
            + macro + motion + hero + disc_mark(p, dcx, dcy, dr) + annotation + title_block + content
            + safe_zone_layers() + "\n</svg>\n")


# ---------------------------------------------------------------- restraint banner (v4)
# After the owner's ask for a Veritasium / SmarterEveryDay / 3Blue1Brown pedigree: fewer things, each one meant.
#   - the videos' own look: pure black, the faint dot grid and the C059 editorial serif from kit/dark_mode.py
#     (in the black palettes; the paper palette keeps its cream);
#   - a wordmark, not a type block: "Ideas, Figured Out" in mixed-case serif, with the icon's node as the full stop;
#   - one line of tagline; no kicker, no handle tag (YouTube prints the handle under the banner anyway);
#   - one drawing: a single thin path that starts at an open circle, takes a few maze-like turns, runs under the
#     name and rises into the full stop. The path from a problem to its answer; the answer is the accent colour.
SERIF = "'C059', 'Century Schoolbook', 'New Century Schoolbook', Georgia, serif"
C059_BOLD = "/usr/share/fonts/opentype/urw-base35/C059-Bold.otf"
TAGLINES = {"a": "How did they figure it out?", "b": "The people behind the ideas.",
            "c": "Every idea was once a problem."}
WORD = "Ideas, Figured Out"


def _word_width(size):
    """Advance width of WORD in C059 Bold at `size` px (measured, so the full stop lands right after the t)."""
    try:
        from PIL import ImageFont
        return ImageFont.truetype(C059_BOLD, size).getlength(WORD)
    except Exception:                                   # no Pillow or no C059: the measured ratio at 132 px
        return size * 1286.9 / 132


def rounded_path(pts, r):
    """An orthogonal polyline with each corner rounded to radius r (quarter arcs), as an SVG path."""
    d = [f"M {pts[0][0]:.0f} {pts[0][1]:.0f}"]
    for (x0, y0), (x1, y1), (x2, y2) in zip(pts, pts[1:], pts[2:]):
        ux, uy = (x1 - x0, y1 - y0)
        vx, vy = (x2 - x1, y2 - y1)
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        a = (x1 - ux / lu * r, y1 - uy / lu * r)
        b = (x1 + vx / lv * r, y1 + vy / lv * r)
        sweep = 1 if ux * vy - uy * vx > 0 else 0
        d.append(f"L {a[0]:.0f} {a[1]:.0f} A {r} {r} 0 0 {sweep} {b[0]:.0f} {b[1]:.0f}")
    d.append(f"L {pts[-1][0]:.0f} {pts[-1][1]:.0f}")
    return " ".join(d)


def restraint(p, tagline_key="a"):
    size, dr, gap = 112, 118, 78                       # name size, disc radius, disc-to-name gap
    ww = _word_width(size)
    node_r = round(size * 0.115)                        # the full stop, a little larger than a real one
    group = 2 * dr + gap + ww + 0.035 * size + 2 * node_r
    x0 = SX + (SW - group) / 2                          # the whole group centred in the all-devices box
    dcx = x0 + dr
    nx = dcx + dr + gap                                 # name's left edge
    cap = 0.72 * size
    base = MID + cap / 2 - 22                           # name and tagline block centred on the disc
    node_x = nx + ww + 0.035 * size + node_r
    node_y = base - node_r
    tag_y = base + 74
    path_y = MID + 160                                  # under the tagline, clear of the disc (bottom at MID+118)
    # the turns sit on the 40 px dot grid, like a route through a maze drawn on it
    pts = [(160, MID - 120), (160, MID + 40), (320, MID + 40), (320, MID - 80), (440, MID - 80), (440, path_y),
           (node_x, path_y), (node_x, node_y + node_r + 16)]
    dots_c, dots_op = p.get("dots", p["line"]), p.get("dots_op", 0.16)
    path_c, path_op = p.get("path", p["line"]), p.get("path_op", 0.5)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.8"/>' for x in range(40, W, 40) for y in range(40, H, 40))
    return (banner_head("Restraint banner", "Pure black with the videos' faint dot grid. The disc mark, then the name "
                        "set as one serif wordmark whose full stop is the icon's node, and one line of tagline. A "
                        "single thin path starts at an open circle on the left, takes a few turns, runs under the "
                        "name and rises into the full stop.", p)
            + '  <g id="drawing">\n'
            + f'    <g id="dot-grid" fill="{dots_c}" fill-opacity="{dots_op}">{dots}</g>\n'
            + f'    <!-- the path from a problem to its answer: open start (left, desktop/TV only) to the full stop -->\n'
            + f'    <g id="solution-path" fill="none" stroke="{path_c}" stroke-opacity="{path_op}" stroke-width="5" '
              f'stroke-linecap="round" stroke-linejoin="round">\n'
            + f'      <circle id="path-start" cx="{pts[0][0]}" cy="{pts[0][1] - 18}" r="14"/>\n'
            + f'      <path id="path-line" d="{rounded_path(pts, 28)}"/>\n    </g>\n'
            + "  </g>\n"
            + disc_mark(p, round(dcx), MID, dr)
            + f'''  <g id="content">
    <text id="channel-name" x="{nx:.0f}" y="{base:.0f}" font-family="{SERIF}" font-weight="700" font-size="{size}" fill="{p["text"]}">{WORD}</text>
    <circle id="full-stop-node" cx="{node_x:.0f}" cy="{node_y:.0f}" r="{node_r}" fill="{p["accent"]}"/>
    <text id="tagline" x="{nx:.0f}" y="{tag_y:.0f}" font-family="{SERIF}" font-style="italic" font-size="44" fill="{p["text"]}" fill-opacity="0.72">{TAGLINES[tagline_key]}</text>
  </g>
'''
            + safe_zone_layers() + "\n</svg>\n")


BANNERS = {"banner_minimalist": minimalist, "banner_split_editorial": split_editorial, "banner_layered": layered,
           "banner_restraint": restraint}


def main():
    written = []
    for pal, p in PALETTES.items():
        d = os.path.join(HERE, "palettes", pal)
        os.makedirs(d, exist_ok=True)
        for name, fn in {**ICONS, **BANNERS}.items():
            svg = fn(p)
            targets = [os.path.join(d, f"{name}.svg")]
            if pal == DEFAULT:
                targets.append(os.path.join(HERE, f"{name}.svg"))
            for path in targets:
                out = svg
                if path.startswith(d):        # palette files sit two folders deeper than kit/branding/
                    out = svg.replace('href="collage/slots/', 'href="../../collage/slots/')
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(out)
                written.append(os.path.relpath(path, HERE))
    print("\n".join(written))


if __name__ == "__main__":
    main()
