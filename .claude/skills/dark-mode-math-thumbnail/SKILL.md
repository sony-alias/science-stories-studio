---
name: dark-mode-math-thumbnail
description: Build the YouTube thumbnail for a Science Stories episode in the v2 dark-mode standard (pure black, editorial serif plus LaTeX, semantic colours, one hero visual) using the four-template rotation, the small-channel clarity rule and a two-variant A/B check. Use at NIGHTLY.md step 7.4, or whenever a Science Stories thumbnail is made or revised.
---

# Dark-mode math thumbnail (Science Stories v2)

The thumbnail is a still Manim scene in the episode file (`class <Name>Thumb(Scene)`, and `<Name>ThumbB` for the
A/B variant), rendered with `manim -qh -s episodes/<file>.py <Name>Thumb`, built from `kit/dark_mode.py` helpers.
It must look like a frame from the video itself, so the click keeps its promise.

## 1. Decide the idea first (write it down before any code)

- Pick **one mechanism** from the **first half of the script**: the problem, the failed answer, the twist.
  Never a late-video tangent or application (no RL/robots/routers on a DP thumbnail if they arrive at 8:00).
- Pick **one contrast metric** the video actually computes (greedy `31` vs backwards `18`), true to the episode's
  own code and sources.
- Optionally **one equation** that *is* the idea (`V = c + \min(V_{\rightarrow}, V_{\downarrow})`), short enough to
  read at phone size. Leave it out rather than crowd the frame.
- Pick the **template** (section 2) and write the **hook** (section 3).

## 2. The four-template rotation

Rotate so neighbouring uploads don't look alike; note the template used in the Log's Run notes.

| Template | Composition | Best for |
|---|---|---|
| **A. Split Comparison** | Frame split by a thin `STRUCT_DIM` divider: the naive answer on the left in coral, the real answer on the right in emerald, the metric under each (`31` vs `18`). Hook across the top. | Greedy vs optimal, before/after, two methods |
| **B. Single Anomaly + Arrow** | One hero diagram on the right, everything dim except **one** glowing anomaly (a cell, a spike, a wrong number) and **one** gold arrow pointing at it (the arrow is the frame's single gold accent, so the hook gets no gold underline). Hook on the left. | A paradox in data, a failure point, "this shouldn't be possible" |
| **C. Silhouette/Portrait + Blueprint** | The person as `dark_silhouette()` (or text-free portrait art, section 5) on one side, their machine or diagram as a slate blueprint (`#3B4252` fill, thin `#88C0D0` outline, diagonal hatching) on the other; glow only on the active part. | Human-story episodes, engineering and hardware |
| **D. Pure Visual Paradox** | No person, no comparison: one striking mathematical image (an impossible count, a sweep running backwards, a curve that shouldn't close) filling the right two-thirds, the hook on the left. | Abstract ideas whose picture is the hook |

Layout rules for all four: pure black `#000000` with the faint `dot_grid()`; nothing touches the edges (0.4 unit
margin); keep the bottom-right corner clear for YouTube's duration badge; at most four colours on screen.

## 3. Small-channel clarity rule (the hook)

A small channel can't rely on recognition, so the thumbnail has to say what's at stake.

- **Banned:** empty one- or two-word big-channel flexes ("Insane.", "It's Over", "Why?", "Optimality"), clickbait
  faces, and all-caps shouting.
- **Required:** a concrete **2–4 word hook** naming the mechanism, the stake or the tension: "Start at the Exit",
  "31 Lost vs 18", "Plan It Backwards", "No Route Tried".
- **Complement the title, never repeat it.** Title "Why the Best Plan Starts at the End" → hook "31 Lost vs 18"
  or "Start at the Exit"? The second repeats the title; use the first. Read title + hook together: they should add up
  to more than either alone.
- Every word must be true to the video and readable at 320 px wide.

## 4. Type and colour

- **Editorial serif** (`DARK_SERIF`, C059 / Century Schoolbook-style) for the hook, bold, 80–96 Manim `font_size`;
  a clean **sans** (e.g. Inter, Source Sans) only for tiny labels. **No condensed, narrow or display fonts.**
- Numbers and formulas in **LaTeX** (`MathTex`), never `Text`.
- Hook in `FG` `#D8DEE9` with exactly **one accent**: a single gold `#F4D06F` underline or highlight on the key
  word. One accent per thumbnail, not one per line, and nothing else gold.
- Semantic colours, the NIGHTLY.md step 5 dark-mode visual contract: `dm.FG` for text and primary lines; coral
  `#FF5C5C` = the naive or failing answer / cost; emerald `#50FA7B` (with `glow()`) = optimal / solution / readout;
  cyan `#88C0D0` (`STRUCT_ACTIVE`) = equation and active path; `#3B4252` (`STRUCT_DIM`) = inactive or naive structure;
  violet `#BD93F9` only for abstraction / AI; gold `#F4D06F` only as the single accent. Never `PAPER`, `INK`, `SEPIA`
  or a parchment texture (`scripts/audio_qa.py --visual-lint` fails the thumbnail scene).
- The hook and title follow `SCRIPT_STYLE.md`'s voice: concrete, no hype words.
- `glow()` only on what's active (the path, the anomaly, the metric), never on static hardware or the silhouette.

## 5. Who makes what

- **Claude is the director and compositor**: picks the template, writes the hook, lays out the frame, draws every
  diagram in Manim from the episode's real data, sets all typography (exact serif/sans, sizes, the single accent
  underline or highlight), and renders and composites the final PNG.
- **Gemini (or any image model) is restricted to text-free dark-mode hero art**, and only when the frame needs
  hardware or portrait art that line work can't carry (template C, sometimes B). Brief it for: pure black
  background, no text, letters, numbers, logos or watermarks, the semantic palette, a clear silhouette for
  compositing. Never a real person's likeness unless the art is clearly stylised and labelled as such in the video.
  Claude composites that art under its own Manim layer; anything with text in it is rejected.

## 6. A/B variant check (2 compositions per episode)

1. Build **two** compositions: `<Name>Thumb` (A) and `<Name>ThumbB` (B), differing in **one** variable only
   (template, hook, or hero crop), and say which in a one-line comment on each class.
2. Render both, then check each at phone size (320 px) next to the last three published thumbnails: can you read
   the hook, see the one accent, and tell what the video is about in two seconds?
3. Save `out/<IdeaID>_thumb.png` (A) and `out/<IdeaID>_thumb_b.png` (B), store both with `scripts/store_video.sh`,
   and list both in `episodes/<IdeaID>_youtube.md` with the variable that differs.
4. Upload A first. If YouTube's Test & Compare is available, run A vs B; otherwise swap to B after 48 hours if A's
   impressions click-through rate is under the channel's median, and note the result in the Log's Run notes so the
   next episode starts from the winner.

## 7. Never

- No paper, parchment, engraved frames, sepia or textures (the v1 style; see git branch `archive/v1-parchment`).
- No subtitles, logos, emoji, arrows that cross the numbers, picture cards or dark bands.
- No more than ~8 words in total, no claim the video doesn't make, no hook that just restates the title.

## 8. Check before you deliver

1. Render both variants; view at **320 px wide**: the hook and metric still read.
2. Read every word aloud: it makes sense to someone who hasn't seen the video, and the hook adds to the title.
3. The metric and equation match the episode's code/asserts and the first half of the script.
4. Compare side by side with the previous dark thumbnails (e.g. `out/I074_thumb_dark.png`) for consistency and
   template rotation.

## Skeleton (template B, Single Anomaly + Arrow)

```python
class ExampleThumb(Scene):
    """A: template B, hook '31 Lost vs 18'."""
    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid())
        hero = build_mechanism_picture().move_to(RIGHT * 3.3)          # the episode's own data, dim
        anomaly = glow(hero_cell.copy().set_stroke(CORAL, width=4), CORAL)  # the one glowing thing
        arrow = glow(Arrow(LEFT * 0.6, hero_cell.get_left(), color=GOLD, stroke_width=4), GOLD)
        hook = VGroup(Text("31 Lost", font=DARK_SERIF, font_size=90, color=FG, weight=BOLD),
                      Text("vs 18", font=DARK_SERIF, font_size=90, color=FG, weight=BOLD)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        accent = Line(hook[1].get_corner(DL), hook[1].get_corner(DR), color=STRUCT_ACTIVE, stroke_width=4) \
            .shift(DOWN * 0.12)                     # not gold: the arrow is this frame's single gold accent
        left = VGroup(hook, accent).move_to(LEFT * 3.8)
        self.add(hero, anomaly, arrow, left)
```
