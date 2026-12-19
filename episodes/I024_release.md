# I024 release manifest

Current version: **v4** (dark mode, 2026-12-19). Upload only v4. Versions 1-3 are kept unchanged as read-only
references; their files, video branches and Log rows (16, 43, 44) were not modified.

| Version | Date | Episode file | Script | YouTube details | Video branch | Length | Narration check | Log row |
|---|---|---|---|---|---|---|---|---|
| v1 | 2026-11-20 | (parchment, superseded in place by v2) | `episodes/I024_script.md` (history in git) | – | `video/I024-20261120` | 3:43 | – | 16 |
| v2 | 2026-12-07 | `episodes/I024_apollo_1202.py` | `episodes/I024_script.md` | `episodes/I024_youtube.md` | `video/I024-20261207-v2` (+ `-v2-extras`) | 12:46 | 80/80 | 43 |
| v3 | 2026-12-07 | `episodes/I024_apollo_1202.py` | `episodes/I024_script.md` | `episodes/I024_youtube.md` | `video/I024-20261207-v3` | 12:52 | 80/80 | 44 |
| **v4** | 2026-12-19 | `episodes/I024_apollo_1202_v4.py` | `episodes/I024_v4_script.md` | `episodes/I024_v4_youtube.md` | `video/I024-20261219-v4-launch` | 13:12 | 77/77, 144 WPM | 66 |

## v4 release package (all on `video/I024-20261219-v4-launch` unless noted)

(`video/I024-20261219-v4` holds an intermediate push made before the 2026-12-19 packaging standards landed on main:
old outro wording and a 45 s Short. Branches can't be deleted from a session; ignore it.)

- `I024_apollo_1202_v4.mp4`: the episode, 1920 x 1080, 30 fps, -16 LUFS, default music bed at -46 LUFS, the standard calm
  subscribe line after the closing image and a 13 s end-screen tail (final picture parked in the left third).
- `I024_thumb.png` (A, hook "Abort or Trust It?") and `I024_thumb_b.png` (B, hook "27 Seconds to Decide"): 16:9,
  template B, the hook is the only variable.
- `I024_short.mp4`: the 9:16 Short / Reel master, 1080 x 1920, 0:33, safe-zone captions burnt in (Reels have no
  caption upload); `I024_short_cover.png`, its cover / custom thumbnail (1080 x 1920).
- `I024_captions.srt` and `I024_short_captions.srt`: timed closed captions (no burnt-in subtitles).
- On `main`: `episodes/I024_v4_youtube.md` (title, description, synced chapters, tags, settings, pinned comment, Short
  and Reel copy), `episodes/I024_titles.md` (titles and the Title + Thumbnail Pairing), `episodes/I024_v4_script.md`
  (narration, reconciled numbers, sources), `episodes/I024_launch.py` (Short / Reel, cover, safe-zone check) and
  `docs/toys/I024_scheduler/index.html` (single-file companion toy, browser-tested). Packager: 43 ok, 0 failures
  (`out/I024_release/manifest.json`).

## What changed from v3

- Rebuilt on the v2 dark-mode engine (`kit/dark_mode.py`): pure black, dot grid, semantic palette, blueprint hardware,
  bottom-left chapter tracker, callouts for "executive overflow", "priority", "core set", "cycle stealing",
  "software restart" and "priority inversion"; no burnt-in subtitles.
- Never opens on the series name; the 1202 is on screen at about 0:09 and the question comes before any date or place.
- One toy world (one clerk, ten minutes a round, four jobs with one minute spare) carries the naive rule, the priority
  rule, the chairs, and the Try it yourself code and its plot.
- The 15 % / 13 % / 13.36 % figures are separated into spare time and stolen time, with the ceiling said as a ceiling.
- The v3 review fixes are kept: SERVICER gets its own sentence (0.44 s pause before it), plain words for the antenna's
  angle sensors, and the "To catch the thief" bridge.
- New, sourced "today" chapter (Mars Pathfinder's 1997 priority inversion; AUTOSAR in car control units). Dick Koos is
  no longer named (pronunciation unconfirmed); the fuel margin is on screen only.
- Voice speed 0.93 (v2/v3 used 0.9), one speed throughout, paced to 135-145 WPM with silence.
