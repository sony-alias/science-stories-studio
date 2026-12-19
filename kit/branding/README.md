# Ideas, Figured Out. branding kit

Minimalist, editable vector branding for **Ideas, Figured Out.** (@Ideas_Figured_Out), in a print-and-patent style.
The brand sign is a flat printed disc with a halftone shadow made of vector dots. The mark is drawn on the disc like a
line in a patent drawing, and around it sits the quiet furniture of technical drawing: registration crosses, a
compass arc, dimension ticks, a faint gear or stator section. It's artsy, but every line is a real drafting
convention. There's no glow, no 3D and no photo collage baked in.

The marks are abstract (a path that arrives, a monogram, a frame around something), so they fit human stories,
history, science and wherever the channel goes next. People and archive photos go in the split banner's slot,
and in the Archive Collage templates (`collage/`), not in the brand marks.

**Recommended first upload:** icon `icon_path_node.svg` and banner `banner_minimalist.svg`, both in Paper &
Vermilion (the top-level files).

## What's here

```
kit/branding/
  icon_path_node.svg           one stroke, one turn, landing on a node, drawn on the disc   (Paper & Vermilion)
  icon_monogram.svg            the disc is the O; an I and an F drawn on it                  (Paper & Vermilion)
  icon_aperture.svg            printer's crop marks framing a square, with an anchor point   (Paper & Vermilion)
  banner_minimalist.svg        drafting grid, the disc mark, the name once, tagline, handle tag
  banner_split_editorial.svg   left: dark panel with a torn edge and a photo/vector slot; right: type
  banner_layered.svg           the same type over switchable layers: motion streaks, an exploded drawing,
                               a callout ring, a title block and an optional macro-photo slot
  banner_restraint.svg         v4: the videos' black and dot grid, a serif wordmark whose full stop is the
                               icon's node, one tagline, and one thin path that ends in that full stop
  palettes/paper_vermilion/    all six files in Paper & Vermilion  #F4EFE6 / #C83E2B  (default)
  palettes/obsidian_amber/     all six files in Obsidian & Amber   #090B0F / #F4D06F
  palettes/slate_cyan/         all six files in Slate & Cyan       #0B1017 / #38BDF8
  palettes/video_black/        every file in Video Black & Gold     #000000 / #F4D06F  (the episodes' own colours)
  palettes/black_vermilion/    every file in Black & Vermilion      #000000 / #C83E2B
  build_branding.py            regenerates every SVG from one set of numbers
  export_branding.sh           exports PNG + PDF (guides stripped) to export/<palette>/ (not committed)
  collage/                     the Archive Collage style: cut-out tool, paper textures, people templates
```

The top-level SVGs are the default palette, identical to `palettes/paper_vermilion/`. The first flat-minimal
version of this kit is in git history (commit `8cad758`).

### Icons (1024 x 1024)

The mark is stroke-based with no text, and each part is its own element with an `id`:
- `path`, `node`, `start` and `dimension-ticks`;
- `i-stem`, `f-top-bar` and `f-mid-bar`;
- `crop-tl` and the other crop marks, `inner-frame` and `anchor`.

The groups are `background`, `drawing-furniture`, `disc` (`disc-fill` plus the vector `halftone` dots) and `mark`.

Everything stays within 393 px of the centre, inside YouTube's round profile crop, and the marks still read at
64 px. Each file uses three colours: the background, the accent for the disc and drafting marks, and one ink for
the mark and halftone.

### Banners (2560 x 1440)

Layers (top-level `<g>` groups):
- `background`;
- `drawing`: the grid, registration crosses, compass arc, dimension line and stator;
- `disc-mark`, or on the split banner, `photo-slot`;
- `content`: live, editable text (`kicker`, `channel-name`, `tagline`, `handle-tag` / `handle`);
- **`safe-zones`**: three guide boxes.

| Guide group | Area | What YouTube shows there |
|---|---|---|
| `safe-tv` | 2560 x 1440 (all of it) | TVs |
| `safe-desktop` | 2560 x 423, centred (y 508.5-931.5) | desktop, at its widest |
| `safe-mobile` | 1546 x 423, centred (x 507-2053) | every device, phones included: **keep text and logo here** |

The guides are visible in the source files on purpose, as magenta outlines. **Hide or delete `safe-zones` before
exporting**; `export_branding.sh` removes it for you. In all six banners, every letter of the type and the handle
tag, and both discs, sit inside `safe-mobile` (measured on the exports). In the three layered banners the type,
the disc and the FIG. 2 callout span x 565-1915, y 534-909: 0 pixels outside `safe-mobile`.

- **Minimalist:** a faint drafting grid (80 px, 7 %), the disc with the path-and-node mark, then the type block:
  - a mono kicker, "STORIES · HISTORY · SCIENCE · ENGINEERING";
  - the name once, in condensed capitals;
  - an italic tagline;
  - the handle on an accent tag.
  
  A "FIG. 1" dimension line and registration crosses finish it. There's no giant or repeated title.
- **Split-editorial:** everything left of x = 1100 is a dark panel with a torn paper edge. Its `photo-slot` holds
  vector artwork by default: the disc mark over a faint stator and gear drawing. To put a person or a machine
  there instead:
  1. make a halftone cut-out: `python3 kit/branding/collage/make_cutout.py photo.png cutout.png`;
  2. set `display="inline"` on `<image id="photo">` and point its `href` at the cut-out;
  3. hide `<g id="artwork">`.
  
  Keep the subject inside x 507-1060, y 509-931. The type column runs from x 1180 to 2053, with the short
  tagline "The people behind the ideas."

- **Layered:** the minimalist type with a two-tier title ("IDEAS," small over "FIGURED OUT." big), a serif
  question for the tagline ("How did they figure it out?") and the disc at x 1730. Around it sit optional layers,
  each a top-level `<g>` you can switch off with `display="none"` (or on, by deleting that attribute):

  | Layer | What it is | Borrowed from |
  |---|---|---|
  | `layer-macro-slot` | a faint macro photo behind everything; **off by default**. Set its `href` to a halftone cut-out (`make_cutout.py ... --rect`) and delete `display="none"` | New Mind's close-up textures |
  | `layer-motion` | 26 thin accent streaks running up and to the right behind the disc | Mustard's speed lines |
  | `layer-hero-drawing` | an exploded view: gear, bearing, washer and shaft pulled apart along a dash-dot centre line, with numbered balloons (`part-*`, `balloon-*`) | Real Engineering's cutaways |
  | `layer-annotation` | a ring round the mark's node, a leader line and the label "FIG. 2 · THE TURN" | Mustard's callout circles |
  | `layer-title-block` | a drawing title block in the bottom-right corner, seen on TVs only | engineering drawing sheets |

  All of it is flat strokes and fills: no glow, gradients, filters or 3D. The drawing and streaks run off the right
  edge, so on phones you see only their start; nothing in them carries meaning. To change the drawing, edit the
  `layout` and axis arguments of `exploded_view()` in `build_branding.py` and rebuild.

- **Restraint (v4):** fewer things, each one meant, after the pedigree of 3Blue1Brown, Veritasium and
  SmarterEveryDay. Best in `video_black`, which uses the episodes' own colours from `kit/dark_mode.py`, so a viewer
  arriving from a video sees the same brand.
  - No kicker and no handle tag: YouTube prints the handle under the banner anyway.
  - The name is a wordmark in C059 Bold, the videos' serif, in mixed case. Its full stop is the icon's node, in
    the accent colour (`full-stop-node`); the position is measured from the font when you build.
  - One tagline (`tagline`). Three options live in `TAGLINES` in `build_branding.py`: (a) "How did they figure it
    out?" (the default), (b) "The people behind the ideas.", (c) "Every idea was once a problem." To switch, change
    the default `tagline_key` of `restraint()` and rebuild, or edit the text in the SVG.
  - One drawing (`solution-path`): a thin line from an open circle on the left that turns along the dot grid like a
    route through a maze, runs under the name and rises into the full stop. The route from a problem to its answer;
    on phones you see only its last stretch.
  - The type and disc span x 562-1997, y 602-837: 0 pixels outside `safe-mobile`, in every palette.

Fonts are free (OFL), with fallbacks:
- the name and handle: **Anton**, falling back to Oswald, Bebas Neue or Arial Narrow;
- the tagline: **C059** (Century Schoolbook style), falling back to Georgia;
- the labels: **DejaVu Sans Mono**, falling back to Courier New.

Install Anton for the exact look, or convert text to outlines before sharing a file.

## Editing

- **By hand** in Inkscape, Illustrator, Affinity Designer or Figma: open the SVG; every shape and text is directly
  editable. Colours are plain hex fills and strokes.
- **By numbers:** change a palette, the stroke weight or the geometry at the top of `build_branding.py` and run
  `python3 kit/branding/build_branding.py`. This rewrites all generated SVGs, including any hand edits to them, so
  save a hand-edited file under a new name.
- **New palette:** add an entry to `PALETTES` in `build_branding.py` (background, accent, the ink drawn on the disc, the text colour, the drafting-line colour, the split panel and its text) and rebuild.

## Export (exact commands)

Requires `rsvg-convert` (librsvg: `sudo apt install librsvg2-bin`, or `brew install librsvg`) and Python 3.

Everything, guides stripped, PNG + PDF:

```bash
bash kit/branding/export_branding.sh                  # default palette  -> kit/branding/export/obsidian_amber/
bash kit/branding/export_branding.sh slate_cyan       # one palette
bash kit/branding/export_branding.sh all              # all three
```

It writes, per palette: `icon_*_800.png` (YouTube profile picture), `icon_*_1024.png` (Canva / social),
`icon_*.pdf`, `banner_*_2560x1440.png` (YouTube banner), `banner_*.pdf`, and the guide-free `*.clean.svg` it
exported from.

Single files by hand (icons have no guides, so they export directly):

```bash
rsvg-convert -w 800  -h 800  kit/branding/icon_path_node.svg -o icon_path_node_800.png      # profile picture
rsvg-convert -w 150  -h 150  kit/branding/icon_path_node.svg -o icon_path_node_150.png      # video watermark
rsvg-convert -f pdf          kit/branding/icon_path_node.svg -o icon_path_node.pdf
```

For a banner, strip the guides first, then export:

```bash
python3 -c "import re,sys; s=open(sys.argv[1]).read(); s=re.sub(r'\s*<!-- GUIDES ONLY.*?-->','',s,flags=re.S); s=re.sub(r'\s*<g id=\"safe-zones\".*?\n  </g>','',s,flags=re.S); open(sys.argv[2],'w').write(s)" kit/branding/banner_minimalist.svg /tmp/banner_clean.svg
rsvg-convert -w 2560 -h 1440 /tmp/banner_clean.svg -o banner_minimalist_2560x1440.png
rsvg-convert -f pdf /tmp/banner_clean.svg -o banner_minimalist.pdf
```

Inkscape (1.x) instead of librsvg: `inkscape <file>.svg --export-type=png --export-width=2560 --export-filename=out.png`
(or `--export-type=pdf`). Hide the `safe-zones` layer first.

## YouTube Studio

**Customisation → Branding** in YouTube Studio:

| Slot | Upload | YouTube's requirement (check Studio's current wording) |
|---|---|---|
| Picture | `icon_*_800.png` | at least 98 x 98, PNG or JPG, 4 MB or less; shown as a circle |
| Banner image | `banner_*_2560x1440.png` | at least 2048 x 1152, 16:9, 6 MB or less; text inside 1546 x 423 |
| Video watermark | `icon_*_150.png` (command above) | 150 x 150, 1 MB or less |

On upload, YouTube shows its own TV / desktop / mobile crop preview. The `safe-mobile` box in these files is the
same area, so the name and handle stay visible on a phone. The exported PNGs are about 10-80 KB, well under the limits.

## Canva

- **Custom size:** for a banner, *Create a design → Custom size → 2560 x 1440 px*. For a profile picture,
  1024 x 1024 or 800 x 800.
- **SVG upload:** *Uploads → Upload files* takes the `.svg` files. Canva treats an uploaded SVG as one graphic:
  you can recolour it and resize it without loss, but you can't edit the text inside it. That's ideal for the icons
  (no text). For the banners, use one of these two routes:
  - Upload the **PDF** (`banner_*.pdf`) and open it as a design: Canva's PDF import usually brings the text in as
    editable text boxes. Fonts Canva doesn't have are replaced, so re-pick a similar serif (Century Schoolbook
    style) and sans if needed.
  - Or upload the **PNG** as a locked background and set the text in Canva itself.
- **Safe zones in Canva:** upload the guide version (the source `banner_*.svg`, guides visible) to a hidden top
  layer while you lay out, then delete it before you download. Canva doesn't export SVG groups as layers.
- **Colours:** add the palette to *Brand Kit → Colours*: #F4EFE6, #C83E2B, #1E1B18 (ink), #090B0F, #F4D06F,
  #0B1017, #38BDF8, plus the text colours #EDE6D8 and #E2E8F0.
- **Fonts:** in *Brand Kit → Fonts*, use Anton (Canva has it) for the name, and a classic serif italic for the
  tagline.
- **Download** banners as PNG (not compressed JPG) at 2560 x 1440, and check the file is under 6 MB.

## Rules of use

- Each piece uses the palette's background and accent, plus one ink colour. The halftone is real dots, never a
  filter.
- No glow, gradients, drop shadows, bevels, 3D or photo collages on the marks. Photos belong in the split banner's
  slot and the Archive Collage templates only.
- Keep the disc's clear space at least a quarter of its radius on every side; don't stretch, rotate or outline it.
- The name is written "Ideas, Figured Out." with the full stop. The handle is @Ideas_Figured_Out.
