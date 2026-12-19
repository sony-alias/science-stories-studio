# Archive Collage style

The second look for **Ideas, Figured Out.**, for stories led by people and history. Printed paper, one vermilion
disc, people and documents as halftone cut-outs with torn white edges, and the engineering side drawn as
patent-style line work: gear profiles, stator sections, dimension lines, "Fig. 1." captions, registration marks.
Artsy, but every decorative line is a real drawing convention from engineering and patents.

It sits next to the dark-mode Manim look (`kit/dark_mode.py`), which stays the default for mechanism-led episodes.
Use this one when the hook is a **person** or a **moment in history**, for thumbnails, chapter cards, lower thirds,
banners and Short covers, or for a whole episode built from archive material.

## Palette and type

| | Colour | Use |
|---|---|---|
| Paper | `#EDE6D8` (texture in `textures/`) | light ground |
| Charcoal | `#141414` (dark texture) | dark ground, chapter cards |
| Ink | `#1E1B18` | halftone dots, line work, text on paper |
| Vermilion | `#C83E2B` | the disc, one tag or one word; never more than two red things in a frame |
| Cream | `#F4EFE6` | torn paper rims, text on charcoal |

- **Display:** a condensed grotesque, all caps (`Anton`; fallbacks Oswald, Bebas Neue, League Gothic). Used for
  titles and names only, 2-5 words.
- **Captions:** italic serif (`C059` / Century Schoolbook / Georgia), as in "*Engineering draughtsman, London*".
- **Technical labels:** monospace (`DejaVu Sans Mono`), small: `FIG. 1 — 1 : 1`, `Ø 460`.

These fonts are free (OFL) and installed here. On your machine, install Anton and use Georgia for the serif if
C059 is missing.

## Rules

- People are always **halftone cut-outs** with a torn cream rim (made with `make_cutout.py`), never a raw photo.
- **One vermilion disc** per frame, behind the person or object. The disc is the frame's focus.
- The line work stays thin and quiet: ink or cream at 10-55 % opacity, behind the subject, never crossing a face
  or a title.
- Flat print colours only: no glow, no 3D, no lens flares, no gradient fills. The texture lives in the paper and
  the halftone, not in effects.
- Name real people only with checked facts, and say on screen when an image is a reconstruction or an illustration.
- Use **public-domain or licensed images**, and credit them in the description. Good sources:
  - the Library of Congress (loc.gov), many items marked "No known restrictions";
  - Wikimedia Commons, where each file states its licence;
  - the Internet Archive's scans of old journals;
  - US patent drawings (USPTO / Google Patents), which are public domain.
  
  Photos published before 1931 are public domain in the US. Check the rules wherever else you publish.

## Templates

Each template is an editable SVG. Text is live; every photo is an `<image id="...-slot">` pointing at a file in
`slots/`; the line work is plain vector groups (`gear-drawing`, `stator-drawing`, `dimension`, `register-*`).

| File | Size | What it is | Slot(s) |
|---|---|---|---|
| `collage_thumbnail.svg` | 1920x1080 | paper, red disc, person cut-out, year tag, 3-line title (last line red), gear and stator drawings | `portrait-slot` |
| `collage_title_card.svg` | 1920x1080 | charcoal chapter card: "PART 2" tag, title, red rule, italic subtitle, oval portrait on the disc | `portrait-slot` (oval) |
| `collage_split.svg` | 1920x1080 | an archive image on the left, torn edge, a patent "inventor's sheet" on the right | `archive-slot` |
| `collage_lower_third.svg` | 1920x1080, transparent | name and year in a charcoal label with a red bar, italic role line | none |
| `collage_banner.svg` | 2560x1440 | channel banner with the safe-zone guide layers (`safe-tv`, `safe-desktop`, `safe-mobile`) | `portrait-slot` |
| `collage_short_cover.svg` | 1080x1920 | Short / Reel cover: year tag, 2-line title, person on the disc, stator drawing below | `portrait-slot` |

The example text (Harry Beck, the 1931 Tube map) shows the tone. Replace it with your episode's.

## Adding a person (or a machine, a document, a building)

1. **Find an image** you're allowed to use (see the sources above).
2. **Optional but best:** cut the person out first, so the image has a transparent background. You can use
   Canva's *BG Remover*, remove.bg, Photoshop's *Select Subject*, or on a Mac, *right-click → Copy Subject*.
3. **Make the cut-out:**

   ```bash
   # a person already cut out (PNG with transparency): the torn edge follows their outline
   python3 kit/branding/collage/make_cutout.py tesla_cut.png kit/branding/collage/slots/portrait_cutout.png

   # any photo, no cut-out needed: a torn oval (chapter cards)
   python3 kit/branding/collage/make_cutout.py portrait.jpg kit/branding/collage/slots/portrait_oval.png --oval

   # a document, newspaper page, patent sheet, machine or building: a torn rectangle
   python3 kit/branding/collage/make_cutout.py patent.jpg kit/branding/collage/slots/archive_halftone.png --rect

   # options: --dots 9 (coarser screen), --dots 0 (plain greyscale), --tint C83E2B (vermilion duotone),
   #          --border 24 (wider rim), --contrast 1.6, --seed 3 (a different tear), --width 1600
   ```

   Pillow and numpy only: no network and no AI, and the photo never leaves your machine.
4. **Point the template at it.** Overwrite the slot file as above, or edit the `href` of the template's `...-slot`
   image. Adjust `x`, `y`, `width` and `height` in a vector editor, or in the text.
5. **Export** (next section).

## Export

```bash
python3 kit/branding/collage/export_collage.py                      # every template
python3 kit/branding/collage/export_collage.py kit/branding/collage/collage_thumbnail.svg   # one
```

This writes to `kit/branding/collage/export/` (not committed). For each template you get:
- a **self-contained SVG** with the paper and photos embedded, so it opens anywhere without the folders;
- a **PNG** at full size;
- a **PDF**.

The safe-zone guides are removed. It needs `rsvg-convert` (`apt install librsvg2-bin` / `brew install librsvg`).

To rebuild the textures, placeholders and templates from the numbers in the script:
`python3 kit/branding/collage/build_collage.py`. This overwrites the `collage_*.svg` files and the `slots/`
placeholders, so keep your own photos under other names.

## Canva

- Upload the **PNG** export for a finished image, or the **PDF** export to get editable text boxes (Canva replaces
  fonts it doesn't have; pick Anton, or Bebas Neue / Oswald, and a classic serif).
- To build in Canva directly, upload these as separate elements, then add the text in Canva:
  - the paper texture (`textures/`);
  - your cut-out PNG from `make_cutout.py`, which keeps its transparency;
  - the line-work drawings (export a template with the photo slot emptied, or copy the groups out in a vector
    editor).
- Canva's own effects (Duotone, Halftone-style apps) are optional. The cut-out script already gives the printed
  look in a consistent way.

## Ideas

`PEOPLE_IDEAS.md` lists people from many parts of society, most of them little known, with a hook and what to put
on the collage for each.
