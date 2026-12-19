#!/usr/bin/env python3
"""Build the "Ideas, Figured Out." branding kit: 3 icons x 3 palettes and 2 banners x 3 palettes, as plain SVG.

    python3 kit/branding/build_branding.py          # rewrites the SVGs in kit/branding/

The SVGs are the editable source: flat colours, round-capped strokes, no filters, gradients, masks or effects, every
shape a named, hand-editable element. Edit them directly in any vector editor, or edit the numbers below and rebuild
(rebuilding overwrites hand edits in the generated files, so pick one way per file).

Palettes (background / accent; the muted tone is the accent at reduced opacity, so each file stays two-colour):
    obsidian_amber   #090B0F / #F4D06F   (the default; also the files at the top of kit/branding/)
    slate_cyan       #0B1017 / #38BDF8
    paper_vermilion  #F4EFE6 / #C83E2B
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PALETTES = {
    "obsidian_amber": {"bg": "#090B0F", "accent": "#F4D06F", "ink": "#E8E4DA", "label": "Obsidian & Amber"},
    "slate_cyan": {"bg": "#0B1017", "accent": "#38BDF8", "ink": "#E2E8F0", "label": "Slate & Cyan"},
    "paper_vermilion": {"bg": "#F4EFE6", "accent": "#C83E2B", "ink": "#1E1B18", "label": "Paper & Vermilion"},
}
DEFAULT = "obsidian_amber"
MUTED = 0.38            # opacity of the secondary strokes (accent colour), so a file stays two-colour
STROKE = 56             # main stroke weight on the 1024 icon grid
SERIF = "'C059', 'Century Schoolbook', 'New Century Schoolbook', Georgia, serif"
SANS = "'Inter', 'Source Sans 3', 'Helvetica Neue', Arial, sans-serif"


# ---------------------------------------------------------------- icons (1024 x 1024)
# Every mark sits inside the central circle of radius 400, so YouTube's round crop never cuts it.

def icon_svg(name, title, desc, body, p):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Ideas, Figured Out. | {title} | palette: {p["label"]} ({p["bg"]} / {p["accent"]})
     1024 x 1024, stroke-based, no text, no effects. The mark stays inside the central r=400 circle (YouTube's round
     crop). Edit freely: each part is its own element with an id. Source: kit/branding/build_branding.py -->
<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" role="img" aria-labelledby="t d">
  <title id="t">Ideas, Figured Out. {title}</title>
  <desc id="d">{desc}</desc>
  <rect id="background" x="0" y="0" width="1024" height="1024" fill="{p["bg"]}"/>
  <g id="mark" fill="none" stroke="{p["accent"]}" stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">
{body}
  </g>
</svg>
'''


def monogram(p):
    # I + F inside O: the circle is the O, the vertical is the I and the F's stem, two bars make the F.
    return icon_svg("icon_monogram", "Monogram", "A circle with a vertical stem and two bars: I, F and O drawn as one "
                    "geometric mark.", f'''    <circle id="o-ring" cx="512" cy="512" r="300"/>
    <path id="i-stem" d="M 444 352 V 672"/>
    <path id="f-top-bar" d="M 444 384 H 628"/>
    <path id="f-mid-bar" d="M 444 512 H 572"/>''', p)


# path-and-node geometry (shared by the icon and the banner mark), centred on the 1024 grid, inside r=400
PN = {"sx": 287, "sy": 751, "sr": 38, "d": "M 287 672 V 464 A 172 172 0 0 1 459 292 H 604",
      "nx": 705, "ny": 292, "nr": 67}


def path_node(p):
    # One stroke: up from an open start, a single rounded turn, and on to a solid node where it lands.
    return icon_svg("icon_path_node", "Path and node", "One continuous stroke rising from an open start point, "
                    "turning once, and ending at a solid node: a question worked through to an answer.", f'''    <circle id="start" cx="{PN["sx"]}" cy="{PN["sy"]}" r="{PN["sr"]}" stroke-width="{STROKE * 0.6:.0f}" stroke-opacity="{MUTED}"/>
    <path id="path" d="{PN["d"]}"/>
    <circle id="node" cx="{PN["nx"]}" cy="{PN["ny"]}" r="{PN["nr"]}" fill="{p["accent"]}" stroke="none"/>''', p)


def aperture(p):
    # A viewfinder: four corner brackets (the outer frame), a smaller frame inside it, and an anchor point.
    s, a, w = 262, 100, STROKE * 0.7          # bracket corners at r = 370 from the centre, inside YouTube's crop
    br = []
    for cx, cy, dx, dy, nm in ((512 - s, 512 - s, 1, 1, "tl"), (512 + s, 512 - s, -1, 1, "tr"),
                               (512 + s, 512 + s, -1, -1, "br"), (512 - s, 512 + s, 1, -1, "bl")):
        br.append(f'    <path id="bracket-{nm}" d="M {cx} {cy + dy * a} V {cy} H {cx + dx * a}" '
                  f'stroke-width="{w:.0f}" stroke-opacity="{MUTED + 0.22:.2f}"/>')
    return icon_svg("icon_aperture", "Aperture", "Four corner brackets framing a smaller square, with a solid anchor "
                    "point at its lower left: a frame around an idea, and the point it rests on.",
                    "\n".join(br) + f'''
    <rect id="inner-frame" x="446" y="326" width="252" height="252" rx="16"/>
    <circle id="anchor" cx="446" cy="578" r="50" fill="{p["accent"]}" stroke="none"/>''', p)


ICONS = {"icon_monogram": monogram, "icon_path_node": path_node, "icon_aperture": aperture}


# ---------------------------------------------------------------- banners (2560 x 1440)
# YouTube channel art: TV shows all 2560 x 1440; desktop shows 2560 x 423 (the centre band); the "safe area for all
# devices" (phones too) is 1546 x 423 in the middle. Anything that must be read goes in the all-devices box.
W, H = 2560, 1440
DESK = (0, 508.5, 2560, 423)
SAFE = (507, 508.5, 1546, 423)


def safe_zone_layers(p):
    def box(i, r, label, dash):
        x, y, w, h = r
        return (f'    <g id="{i}">\n      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#FF3B7F" '
                f'stroke-width="3" stroke-dasharray="{dash}"/>\n      <text x="{x + 16}" y="{y + 36}" '
                f'font-family="{SANS}" font-size="26" fill="#FF3B7F">{label}</text>\n    </g>')
    return ("  <!-- GUIDES ONLY: hide or delete the group below before exporting (export_branding.sh strips it). -->\n"
            '  <g id="safe-zones" pointer-events="none">\n'
            + box("safe-tv", (0, 0, W, H), "TV: full 2560 x 1440", "6 10") + "\n"
            + box("safe-desktop", DESK, "Desktop: 2560 x 423 (max width)", "18 12") + "\n"
            + box("safe-mobile", SAFE, "All devices / mobile: 1546 x 423 (keep text and logo here)", "none")
            + "\n  </g>")


def banner_head(title, desc, p):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!-- Ideas, Figured Out. | {title} | palette: {p["label"]} ({p["bg"]} / {p["accent"]})
     2560 x 1440 YouTube channel art. Layers: background, grid/media, content, safe-zones (guides; remove before
     export). Text is live SVG text (editable); fonts fall back to Georgia / Arial if C059 or Inter are missing.
     Source: kit/branding/build_branding.py -->
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Ideas, Figured Out. {title}</title>
  <desc id="d">{desc}</desc>
  <rect id="background" x="0" y="0" width="{W}" height="{H}" fill="{p["bg"]}"/>
'''


def mini_mark(p, x, y, size):
    """The path-and-node mark, scaled for a banner (same geometry as icon_path_node)."""
    k = size / 1024
    return (f'    <g id="mark" transform="translate({x} {y}) scale({k:.4f})" fill="none" stroke="{p["accent"]}" '
            f'stroke-width="{STROKE}" stroke-linecap="round" stroke-linejoin="round">\n'
            f'      <circle cx="{PN["sx"]}" cy="{PN["sy"]}" r="{PN["sr"]}" stroke-width="{STROKE * 0.6:.0f}" '
            f'stroke-opacity="{MUTED}"/>\n'
            f'      <path d="{PN["d"]}"/>\n'
            f'      <circle cx="{PN["nx"]}" cy="{PN["ny"]}" r="{PN["nr"]}" fill="{p["accent"]}" stroke="none"/>\n    </g>')


def minimalist(p):
    lines = []
    step = 80                                    # hairline grid every 80 px, very faint
    for x in range(step, W, step):
        lines.append(f'    <line x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for y in range(step, H, step):
        lines.append(f'    <line x1="0" y1="{y}" x2="{W}" y2="{y}"/>')
    sx, sy, sw, sh = SAFE
    cy = sy + sh / 2
    return (banner_head("Minimalist banner", "Faint hairline grid, the path-and-node mark, the channel name once, "
                        "a short tagline and the handle, all inside the all-devices safe area.", p)
            + f'  <g id="grid" stroke="{p["accent"]}" stroke-opacity="0.07" stroke-width="1.2">\n'
            + "\n".join(lines) + "\n  </g>\n"
            + '  <g id="content">\n'
            + mini_mark(p, sx + 40, cy - 150, 300) + "\n"
            + f'    <text id="channel-name" x="{sx + 380}" y="{cy - 12}" font-family="{SERIF}" font-size="96" '
              f'fill="{p["ink"]}" letter-spacing="1">Ideas, Figured Out.</text>\n'
            + f'    <line id="accent-rule" x1="{sx + 384}" y1="{cy + 26}" x2="{sx + 520}" y2="{cy + 26}" '
              f'stroke="{p["accent"]}" stroke-width="5" stroke-linecap="round"/>\n'
            + f'    <text id="tagline" x="{sx + 384}" y="{cy + 92}" font-family="{SANS}" font-size="40" '
              f'fill="{p["ink"]}" fill-opacity="0.78">The people behind the ideas, and the puzzles they solved.</text>\n'
            + f'    <text id="handle" x="{sx + 384}" y="{cy + 150}" font-family="{SANS}" font-size="30" '
              f'fill="{p["accent"]}" letter-spacing="2">@Ideas_Figured_Out</text>\n'
            + "  </g>\n" + safe_zone_layers(p) + "\n</svg>\n")


def split_editorial(p):
    sx, sy, sw, sh = SAFE
    cy = sy + sh / 2
    split = 1060                                  # the media slot: everything left of the split, full height
    tx = split + 64                               # the type column: tx .. 2053 (the all-devices edge)
    return (banner_head("Split-editorial banner", "Left half: a media slot for a photo or vector artwork (with a "
                        "vector placeholder); right half: the channel name, tagline and handle in clean type.", p)
            + f'''  <defs>
    <clipPath id="media-clip"><rect x="0" y="0" width="{split}" height="{H}"/></clipPath>
  </defs>
  <!-- MEDIA SLOT: replace the placeholder group with your own artwork or photo, e.g.
       <image href="photo.jpg" x="0" y="0" width="{split}" height="{H}" preserveAspectRatio="xMidYMid slice"/>
       Keep the subject inside x {sx}-{split - 60}, y {sy:.0f}-{sy + sh:.0f} (the part every device shows). -->
  <g id="media-slot" clip-path="url(#media-clip)">
    <rect id="media-backdrop" x="0" y="0" width="{split}" height="{H}" fill="{p["accent"]}" fill-opacity="0.06"/>
    <g id="media-placeholder" fill="none" stroke="{p["accent"]}" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="{(sx + split) / 2:.0f}" cy="{cy:.0f}" r="140" stroke-width="10" stroke-opacity="{MUTED}"/>
      <path d="M {(sx + split) / 2 - 90:.0f} {cy + 70:.0f} V {cy - 10:.0f} A 60 60 0 0 1 {(sx + split) / 2 - 30:.0f} {cy - 70:.0f} H {(sx + split) / 2 + 40:.0f}" stroke-width="16"/>
      <circle cx="{(sx + split) / 2 + 80:.0f}" cy="{cy - 70:.0f}" r="22" fill="{p["accent"]}" stroke="none"/>
    </g>
  </g>
  <line id="divider" x1="{split}" y1="{sy + 40:.0f}" x2="{split}" y2="{sy + sh - 40:.0f}" stroke="{p["accent"]}" stroke-opacity="{MUTED}" stroke-width="2"/>
  <g id="content">
    <text id="kicker" x="{tx}" y="{cy - 92:.0f}" font-family="{SANS}" font-size="28" fill="{p["accent"]}" letter-spacing="6">STORIES · HISTORY · SCIENCE</text>
    <text id="channel-name" x="{tx}" y="{cy + 8:.0f}" font-family="{SERIF}" font-size="84" fill="{p["ink"]}" letter-spacing="1">Ideas, Figured Out.</text>
    <text id="tagline" x="{tx}" y="{cy + 76:.0f}" font-family="{SANS}" font-size="38" fill="{p["ink"]}" fill-opacity="0.78">The people behind the ideas.</text>
    <text id="handle" x="{tx}" y="{cy + 134:.0f}" font-family="{SANS}" font-size="30" fill="{p["accent"]}" letter-spacing="2">@Ideas_Figured_Out</text>
  </g>
''' + safe_zone_layers(p) + "\n</svg>\n")


BANNERS = {"banner_minimalist": minimalist, "banner_split_editorial": split_editorial}


def main():
    written = []
    for pal, p in PALETTES.items():
        d = os.path.join(HERE, "palettes", pal)
        os.makedirs(d, exist_ok=True)
        for name, fn in {**ICONS, **BANNERS}.items():
            svg = fn(p)
            for path in [os.path.join(d, f"{name}.svg")] + ([os.path.join(HERE, f"{name}.svg")] if pal == DEFAULT else []):
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(svg)
                written.append(os.path.relpath(path, HERE))
    print("\n".join(written))


if __name__ == "__main__":
    main()
