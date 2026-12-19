# Ideas, Figured Out. branding kit

Minimalist, editable vector branding for **Ideas, Figured Out.** (@Ideas_Figured_Out). Flat colour, clean strokes,
no glow, no 3D, no effects. The marks are abstract (a monogram, a path that arrives, a frame around something), so
they fit human stories, history, science and whatever the channel covers next; nothing in them is tied to one
topic or method.

## What's here

```
kit/branding/
  icon_monogram.svg            I + F inside O, drawn as one geometric mark          (Obsidian & Amber)
  icon_path_node.svg           one stroke, one turn, landing on a solid node        (Obsidian & Amber)
  icon_aperture.svg            corner brackets, an inner frame and an anchor point  (Obsidian & Amber)
  banner_minimalist.svg        hairline grid, mark, name once, tagline, handle      (Obsidian & Amber)
  banner_split_editorial.svg   left media slot (photo or vector), right typography  (Obsidian & Amber)
  palettes/obsidian_amber/     all five files in Obsidian & Amber   #090B0F / #F4D06F
  palettes/slate_cyan/         all five files in Slate & Cyan       #0B1017 / #38BDF8
  palettes/paper_vermilion/    all five files in Paper & Vermilion  #F4EFE6 / #C83E2B
  build_branding.py            regenerates every SVG from one set of numbers
  export_branding.sh           exports PNG + PDF (guides stripped) to export/<palette>/ (not committed)
```

The top-level SVGs are the default palette (identical to `palettes/obsidian_amber/`).

### Icons (1024 x 1024)

Stroke-based, no text. Each part is its own element with an `id` (`o-ring`, `i-stem`, `path`, `node`,
`inner-frame`, `anchor` ...), so you can select, recolour, re-weight or move it in any vector editor. Every mark
stays within 391 px of the centre, inside YouTube's round profile crop (radius 512 at 1024; the marks keep a margin
inside r = 400), and still reads at 64 px.

Each file uses exactly two colours: the background and the accent. Secondary strokes are the accent at 38-60 %
opacity, not a third colour.

### Banners (2560 x 1440)

Layers (top-level `<g>` groups, in order): `background`, `grid` or `media-slot`, `content` (live, editable text:
`channel-name`, `tagline`, `handle`, and `kicker` on the split banner), and **`safe-zones`**, which holds three guide
boxes:

| Guide group | Area | What YouTube shows there |
|---|---|---|
| `safe-tv` | 2560 x 1440 (all of it) | TVs |
| `safe-desktop` | 2560 x 423, centred (y 508.5-931.5) | desktop, at its widest |
| `safe-mobile` | 1546 x 423, centred (x 507-2053) | every device, phones included: **keep text and logo here** |

The guides are visible in the source files on purpose, as magenta outlines. **Hide or delete `safe-zones` before
exporting.** `export_branding.sh` removes it for you.

- **Minimalist:** a faint hairline grid (80 px, 7 % opacity), the path-and-node mark, the name once, a short
  tagline and the handle. No giant or repeated title.
- **Split-editorial:** everything left of x = 1060 is a full-height media slot. Its placeholder (a backdrop and the
  mark in a ring) is a group called `media-placeholder`. Replace it with your own vector art, or a photo:
  `<image href="photo.jpg" x="0" y="0" width="1060" height="1440" preserveAspectRatio="xMidYMid slice"/>`.
  It's clipped to the slot, and the subject should sit inside x 507-1000, y 509-931. The type column runs from
  x 1124 to 2053. The kicker reads "STORIES · HISTORY · SCIENCE"; change it to whatever the channel covers.

Fonts: the name is set in C059 (Century Schoolbook style) with Georgia as the fallback; the tagline and handle in
Inter with Arial as the fallback. If a machine lacks C059 or Inter, the fallback is used, so convert text to
outlines in your editor if the exact face matters in a shared file.

## Editing

- **By hand** in Inkscape, Illustrator, Affinity Designer or Figma: open the SVG; every shape and text is directly
  editable. Colours are plain hex fills and strokes.
- **By numbers:** change a palette, the stroke weight or the geometry at the top of `build_branding.py` and run
  `python3 kit/branding/build_branding.py`. This rewrites all generated SVGs, including any hand edits to them, so
  save a hand-edited file under a new name.
- **New palette:** add an entry to `PALETTES` in `build_branding.py` (background, accent, ink for text) and rebuild.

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
- **Colours:** add the palette to *Brand Kit → Colours*: #090B0F, #F4D06F, #0B1017, #38BDF8, #F4EFE6, #C83E2B,
  plus the text colours #E8E4DA, #E2E8F0, #1E1B18.
- **Download** banners as PNG (not compressed JPG) at 2560 x 1440, and check the file is under 6 MB.

## Rules of use

- Two colours per piece: the palette's background and its accent (text uses the palette's ink colour).
- No glow, gradients, drop shadows, bevels, 3D or photo collages on the marks. A photo belongs in the
  split banner's media slot only.
- Keep the mark's clear space at least the node's diameter on every side; don't stretch, rotate or outline it.
- The name is written "Ideas, Figured Out." with the full stop. The handle is @Ideas_Figured_Out.
