# I013 release manifest

Current version: **v3** (shipped). Git tag: `I013-v3`.

| Version | Episode file | Script | Video | Length | Narration check |
|---|---|---|---|---|---|
| v1 | `episodes/I013_theseus_mouse.py` | `episodes/I013_script.md` | https://github.com/sony-alias/science-stories-studio/blob/video/I013-20261219/I013_theseus_mouse.mp4 | 8:06 | 52/52, 141 WPM |
| v2 | `episodes/I013_theseus_mouse_v2.py` | `episodes/I013_v2_script.md` | https://github.com/sony-alias/science-stories-studio/blob/video/I013-20261219-v2/I013_theseus_mouse_v2.mp4 | 8:40 | 57/57, 139 WPM |
| **v3** | `episodes/I013_theseus_mouse_v3.py` | `episodes/I013_v3_script.md` | https://github.com/sony-alias/science-stories-studio/blob/video/I013-20261219-v3/I013_theseus_mouse_v3.mp4 | 9:22 | 61/61, 138 WPM |

v1 and v2 are kept unchanged as read-only references; only v3 is to be uploaded. The Short and both thumbnails are
v1's (`video/I013-20261219`), unchanged. v3 captions: https://github.com/sony-alias/science-stories-studio/blob/video/I013-20261219-v3/I013_v3_captions.srt

## v3 (owner's second review, 2026-12-19)

- Cadence and pronunciation: "Then never ever let it go." (no comma); "In a lot of mazes, that works!" runs into its
  next sentence with a 0.5 s natural breather; "The relay circuit included a counter that watched for the loop" (no
  "relay's" mishearing); "mistakes" mapped with a secondary stress (`mˌɪstˈeɪks`); "sketch Shannon's rule" instead
  of "play".
- Neurosis chapter: coral "vicious circle" and gold "neurosis" callouts as each is spoken (the loop counter is no
  longer gold, so gold stays the one accent); three new lines linking the counter's willingness to forget to
  exploration versus exploitation in learning machines (violet callouts, said as an analogy).
- Outro: one calm subscribe line after the closing thread line, then a 13 s quiet end-screen hold with the final maze
  parked in the left third (top band and right two-thirds empty for YouTube's end-screen cards).
- No ghosting at the hand-trick / "memory" change (the label leaves before the word arrives).
- Template promoted to `main`: `kit/dark_mode.py` gains `callout()`, `END_SCREEN_TAIL` and
  `DarkScene.end_screen_hold()` (additive; older episodes unchanged); NIGHTLY.md steps 4, 4b, 5 and 8 and
  SCRIPT_STYLE.md gain the outro, TTS-checklist, callout, end-screen and companion-link rules; TEMPLATE.py shows the
  outro.

## v2 (owner's first review, 2026-12-19)

Equal billing for Claude and Betty Shannon, legible relay shots, no near-black dips, rewritten run-on lines, IEEE
pronunciation, breathers around dates, staggered rule stack, the 3 x 3 dead-end overwrite beat.
