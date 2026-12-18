---
name: dark-mode-math-thumbnail
description: Build the YouTube thumbnail for a Science Stories episode in the v2 dark-mode standard (pure black, editorial serif plus LaTeX, semantic colours, one hero mechanism visual on the right). Use at NIGHTLY.md step 7.4, or whenever a Science Stories thumbnail is made or revised.
---

# Dark-mode math thumbnail (Science Stories v2)

The thumbnail is a still Manim scene in the episode file (`class <Name>Thumb(Scene)`), rendered with
`manim -qh -s episodes/<file>.py <Name>Thumb` and built only from `kit/dark_mode.py` helpers.
It must look like a frame from the video itself, so the click keeps its promise.

## 1. Decide the idea first (write it down before any code)

- Pick **one mechanism** from the **first half of the script**: the problem, the failed answer, the twist.
  Never use a late-video tangent or application (no RL/robots/routers on a DP thumbnail if they arrive at 8:00).
- Pick **one contrast metric**: the bad number and the good number the video actually computes
  (e.g. greedy `31` vs backwards `18`). Every number must be true to the episode's own code and sources.
- Pick **one equation** that *is* the idea (e.g. `V = c + \min(V_{\rightarrow}, V_{\downarrow})`), short enough
  to read at phone size. Optional; leave it out rather than crowd the frame.
- Write a **headline of two or three words** that sparks curiosity or a paradox (Style Notes: curiosity-led titles)
  and agrees with the YouTube title's opening words.

## 2. Layout (1920 x 1080, 16:9)

| Zone | Content |
|---|---|
| Left ~45% | Headline in 2–3 stacked lines, then the contrast metric, then (optional) one tiny caps line |
| Right ~55% | The **hero visual**: one glowing picture of the mechanism, drawn from the episode's real data |
| Bottom-right corner | Keep clear: YouTube's duration badge sits there |
| Everywhere | Pure black `#000000` with the faint `dot_grid()`; nothing touches the edges (0.4 unit margin) |

## 3. Type

- **Editorial serif only** (`DARK_SERIF`, C059 / Century Schoolbook-style), bold for the headline, 80–96 pt
  in Manim `font_size`. **No condensed, narrow or display-sans fonts.** No all-caps headline (caps only for the
  tiny labels via `caps()`).
- Headline in `FG` `#D8DEE9`, with the **key word in gold `#F4D06F`** (or the whole headline gold when it is one word).
- Numbers and formulas in **LaTeX** (`MathTex`), never `Text`.

## 4. Colour is semantic (same meaning as in the video)

| Colour | Use on the thumbnail |
|---|---|
| Gold `#F4D06F` | Headline key word, the optimal path or value, the "aha" |
| Coral `#FF5C5C` → Emerald `#50FA7B` | The contrast metric: the bad/naive number in coral, the good/solved number in emerald (e.g. `-31` → `-18`), with a thin arrow or "vs" between |
| Cyan `#88C0D0` (`STRUCT_ACTIVE`) | The `MathTex` equation and the active structure of the hero visual |
| `#3B4252` (`STRUCT_DIM`) | Inactive structure: grid lines, unused nodes |
| Violet `#BD93F9` | Only if the idea itself is about abstraction / dimensionality / AI |

At most **one accent colour per element**; at most four colours visible in total.

## 5. The hero visual

- Thin strokes with `glow()` (underlays stroke+12 @ 0.08 and stroke+6 @ 0.25), on black.
- Flowing and curvy where the mechanism allows (paths, arcs, sweeps), not a cluttered diagram.
- Drawn from the episode's own objects (`DGrid`, the actual path, the actual graph), so it matches the video.
- Isometric 2D (`iso_plane`, `iso_box`) if anything is 3D. People only as `dark_silhouette()` (never a likeness or a photo).

## 6. Never

- No paper, parchment, engraved frames, sepia or textures (that was the v1 style; see git branch `archive/v1-parchment`).
- No subtitles, no logos, no emoji, no arrows that cross the numbers, no picture cards or dark bands.
- No more than ~8 words in total. No claim the video does not make.

## 7. Check before you deliver

1. Render, then look at it at **phone size** (scale to 320 px wide): headline and metric must still read.
2. Read every word aloud: it must make sense to someone who has not seen the video.
3. Confirm the metric and equation match the episode's code/asserts and the first half of the script.
4. Compare side by side with the previous dark thumbnails (e.g. `out/I074_thumb_dark.png`) for consistency.
5. Save as `out/<IdeaID>_thumb.png` and store it with `scripts/store_video.sh` alongside the video.

## Skeleton

```python
class ExampleThumb(Scene):
    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid())
        hero = glow(build_mechanism_picture(), STRUCT_ACTIVE).move_to(RIGHT * 3.3)   # episode's own data
        eq = MathTex(r"V = c + \min(V_{\rightarrow}, V_{\downarrow})", font_size=40, color=STRUCT_ACTIVE) \
            .next_to(hero, DOWN, buff=0.3)
        head = VGroup(Text("Start at", font=DARK_SERIF, font_size=90, color=FG, weight=BOLD),
                      Text("the End", font=DARK_SERIF, font_size=90, color=GOLD, weight=BOLD)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        metric = VGroup(MathTex("-31", font_size=64, color=CORAL), MathTex(r"\to", font_size=48, color=FAINT),
                        MathTex("-18", font_size=80, color=EMERALD)).arrange(RIGHT, buff=0.25)
        left = VGroup(head, metric).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(LEFT * 3.8)
        self.add(hero, eq, left)
```
