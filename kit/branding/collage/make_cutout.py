#!/usr/bin/env python3
"""Turn any photo into an archive-collage cut-out: halftone print, torn white paper edge, transparent background.

    python3 kit/branding/collage/make_cutout.py PHOTO OUT.png [options]

Shapes (how the cut-out is outlined):
  (default)        if PHOTO has transparency (a person already cut out, e.g. with remove.bg, Photoshop, Canva's
                   background remover or macOS "Copy subject"), the torn edge follows the person's outline
  --oval           a torn oval vignette around the centre (works with any photo, no cut-out needed)
  --rect           a torn rectangle (for documents, buildings, machines, newspaper clippings)

Options:
  --dots N         halftone cell size in pixels at the output size (default 7; 0 = no halftone, just grey)
  --tint HEX       print colour of the dots (default #1E1B18 ink); e.g. --tint C83E2B for a vermilion duotone
  --paper HEX      colour under the dots inside the cut-out (default #F2ECE1)
  --border N       width of the white torn border in pixels (default 16)
  --width N        output width in pixels (default 1200; height keeps the aspect)
  --contrast F     contrast boost before screening (default 1.35)
  --seed N         changes the torn edge's random pattern

Pure Python (Pillow + numpy); no network, no AI. Use public-domain or licensed photos, and credit the source.
"""
import argparse
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageChops


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def torn_mask(mask, border, seed):
    """Grow a binary mask outwards by `border` px with an irregular, fibrous edge (torn paper)."""
    rng = np.random.default_rng(seed)
    w, h = mask.size
    grown = mask.filter(ImageFilter.MaxFilter(size=2 * (border // 2) + 1)) if border > 1 else mask
    # irregular edge: blur a mix of coarse and fine noise and use it to wobble the threshold of a blurred mask
    soft = grown.filter(ImageFilter.GaussianBlur(border * 0.6))
    noise = np.zeros((h, w))
    for scale, amp in ((48, 0.55), (14, 0.3), (4, 0.15)):
        small = rng.random((max(2, h // scale), max(2, w // scale)))
        noise += amp * np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255
    a = np.asarray(soft).astype(float) / 255
    edge = (a > 0.28 + 0.44 * (noise - 0.5) + 0.0).astype(np.uint8) * 255
    return Image.fromarray(edge, "L").filter(ImageFilter.MedianFilter(3))


def halftone(gray, cell, angle=45):
    """Classic AM halftone: a rotated grid of dots whose size follows the darkness. Returns an 'L' image, 0 = ink."""
    w, h = gray.size
    big = gray.rotate(angle, expand=True, fillcolor=255)
    bw, bh = big.size
    out = Image.new("L", (bw, bh), 255)
    d = ImageDraw.Draw(out)
    px = np.asarray(big.resize((max(1, bw // cell), max(1, bh // cell)), Image.BOX)).astype(float) / 255
    for j in range(px.shape[0]):
        for i in range(px.shape[1]):
            dark = 1 - px[j, i]
            if dark < 0.04:
                continue
            r = cell * 0.5 * math.sqrt(dark) * 1.25
            cx, cy = (i + 0.5) * cell, (j + 0.5) * cell
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    out = out.rotate(-angle, expand=True, fillcolor=255)
    ow, oh = out.size
    return out.crop(((ow - w) // 2, (oh - h) // 2, (ow - w) // 2 + w, (oh - h) // 2 + h))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photo")
    ap.add_argument("out")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--oval", action="store_true")
    g.add_argument("--rect", action="store_true")
    ap.add_argument("--dots", type=int, default=7)
    ap.add_argument("--tint", default="#1E1B18")
    ap.add_argument("--paper", default="#F2ECE1")
    ap.add_argument("--border", type=int, default=16)
    ap.add_argument("--width", type=int, default=1200)
    ap.add_argument("--contrast", type=float, default=1.35)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()

    src = Image.open(a.photo)
    src = ImageOps.exif_transpose(src).convert("RGBA")
    k = a.width / src.width
    src = src.resize((a.width, max(1, round(src.height * k))), Image.LANCZOS)
    pad = a.border * 3
    w, h = src.width + 2 * pad, src.height + 2 * pad
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    canvas.paste(src, (pad, pad), src)

    alpha = canvas.split()[3]
    has_cutout = alpha.getextrema()[0] < 250 and not (a.oval or a.rect) and \
        np.asarray(src.split()[3]).min() < 250
    if a.oval or (not a.rect and not has_cutout):
        shape = Image.new("L", (w, h), 0)
        ImageDraw.Draw(shape).ellipse([pad + src.width * 0.06, pad + src.height * 0.04,
                                       pad + src.width * 0.94, pad + src.height * 0.98], fill=255)
    elif a.rect:
        shape = Image.new("L", (w, h), 0)
        ImageDraw.Draw(shape).rectangle([pad, pad, pad + src.width, pad + src.height], fill=255)
    else:
        shape = alpha.point(lambda v: 255 if v > 128 else 0)

    inner = torn_mask(shape, max(2, a.border // 4), a.seed)          # the photo itself, lightly torn
    outer = torn_mask(shape, a.border, a.seed + 1)                    # the white paper rim around it

    gray = ImageOps.autocontrast(canvas.convert("L"), cutoff=1)
    gray = Image.eval(gray, lambda v: max(0, min(255, int((v - 128) * a.contrast + 128))))
    screen = halftone(gray, a.dots) if a.dots > 0 else gray
    ink, paper = hexrgb(a.tint), hexrgb(a.paper)
    s = np.asarray(screen).astype(float)[..., None] / 255
    printed = (np.array(paper) * s + np.array(ink) * (1 - s)).astype(np.uint8)
    photo = Image.fromarray(printed, "RGB").convert("RGBA")
    photo.putalpha(inner)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rim = Image.new("RGBA", (w, h), (250, 248, 242, 255))
    rim.putalpha(outer)
    out.alpha_composite(rim)
    out.alpha_composite(photo)
    bbox = out.split()[3].getbbox()
    out.crop(bbox).save(a.out)
    print(f"wrote {a.out} {out.crop(bbox).size[0]}x{out.crop(bbox).size[1]}")


if __name__ == "__main__":
    main()
