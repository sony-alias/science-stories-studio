#!/usr/bin/env python3
"""Export the Archive Collage templates: self-contained SVG (paper and photos embedded), PNG at full size, and PDF.

    python3 kit/branding/collage/export_collage.py [template.svg ...]     (default: every collage_*.svg here)

Output goes to kit/branding/collage/export/ (git-ignored). The safe-zone guides are removed. The self-contained SVG
has every <image> inlined as a data URI, so it opens correctly in Canva, Figma, Illustrator or a browser without the
textures/ and slots/ folders. Needs rsvg-convert (librsvg).
"""
import base64
import glob
import mimetypes
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "export")


def inline(svg, base):
    def rep(m):
        href = m.group(2)
        if href.startswith("data:"):
            return m.group(0)
        path = os.path.join(base, href)
        mime = mimetypes.guess_type(path)[0] or "image/png"
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'{m.group(1)}"data:{mime};base64,{data}"'
    return re.sub(r'(href=)"([^"#][^"]*)"', rep, svg)


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, "collage_*.svg")))
    os.makedirs(OUT, exist_ok=True)
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0]
        s = open(f, encoding="utf-8").read()
        s = re.sub(r'\s*<!-- GUIDES ONLY.*?-->', '', s, flags=re.S)
        s = re.sub(r'\s*<g id="safe-zones".*?\n  </g>', '', s, flags=re.S)
        s = inline(s, os.path.dirname(os.path.abspath(f)))
        w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups()
        svg_out = os.path.join(OUT, f"{name}.svg")
        open(svg_out, "w", encoding="utf-8").write(s)
        subprocess.run(["rsvg-convert", "-w", w, "-h", h, svg_out, "-o", os.path.join(OUT, f"{name}_{w}x{h}.png")],
                       check=True)
        subprocess.run(["rsvg-convert", "-f", "pdf", svg_out, "-o", os.path.join(OUT, f"{name}.pdf")], check=True)
        print(f"exported {name}: svg (self-contained), png {w}x{h}, pdf")


if __name__ == "__main__":
    main()
