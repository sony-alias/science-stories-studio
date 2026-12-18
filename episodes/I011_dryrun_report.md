# I011 dry run on the v2 script engine (branch `dry-run/I011`)

Shadow episode: `episodes/I011_shannon_switches_dryrun.py` (scene `ShannonSwitchesV2`, thumbnails `I011Thumb`,
`I011ThumbB`). The original `episodes/I011_shannon_switches.py` is untouched; the shadow imports its circuit parts and
keeps its picture geometry (parchment look), so the comparison isolates script, beats and voice. Burnt-in subtitles
are off (v2 rule). Original render compared: `video/I011-20261202` (`I011_shannon_switches.mp4`, rendered at speed 0.95).

## Step A: script and beat re-authoring (SCRIPT_STYLE.md)

| | Original | Dry run |
|---|---|---|
| Arc | title card → Shannon at M.I.T. → relays → tangle → Boole → AND/OR/NOT → payoff → now → try it | **1 cold open** (machine, relays, the 100-relay tangle) → title → **2 naive fix** (trace by hand; 2^100 ≈ 10^30 combinations) → Boole → **3 toy model** (one switch, then two) → **4 turning point** (circuit = equation; trade-off: finding the simpler form is itself hard) → adder, quote → **5 callback** (room of relays → phone chip) → try it |
| Narration calls | 46 | 35 |
| Words | 495 | 606 |
| Words per call | 10.8 | 17.3 |
| Calls under 4 words / 6 words or fewer | 4 / 8 | 0 / 1 |
| Longest call | 21 words | 31 words |
| Contractions / uncontracted forms | 4 / 11 | 27 / 0 |
| Beats followed by a picture change | 45 / 46 | 35 / 35 (16 `self.cue()` landings inside grouped beats) |

**First 45 seconds**

| t | Original (speed 0.95) | t | Dry run (speed 0.93) |
|---|---|---|---|
| 0:01 | Science Stories. The most important master's thesis. *(title card)* | 0:01 | It's 1937, and a twenty-one-year-old graduate student at M.I.T. named Claude Shannon is babysitting a machine the size of a room. *(Shannon, analyzer)* |
| 0:06 | 1937. At M.I.T., a twenty-one-year-old graduate student named Claude Shannon | 0:10 | It's Vannevar Bush's differential analyzer. Shafts, gears and spinning discs solve equations just by turning. *(shaft, then the discs on the second sentence)* |
| 0:12 | spends his days looking after a machine the size of a room. | 0:18 | Running it takes a control circuit packed with relays. A relay's just a switch, flipped by an electromagnet. *(relay appears, then energises)* |
| 0:16 | It is Vannevar Bush's differential analyzer: shafts, gears and spinning discs that solve equations by turning. | 0:25 | Current flows, or it doesn't. That's everything a relay can say. *(relay releases)* |
| 0:23 | To run it, there was a complicated control circuit full of relays. | 0:30 | Wire three of them together and you can say exactly what'll happen. Wire a hundred, and nobody can. *(3 switches → 48 + tangle)* |
| 0:27 | A relay is just a switch, flipped by an electromagnet. | 0:37 | This is the story of how he untangled it, in what's been called the most important master's thesis of the century. *(title card)* |
| 0:31 | Current flows, or it does not. | | |
| 0:34 | Wire a few relays together and it is easy to say what happens. | | |
| 0:38 | Wire a hundred, and the tangle becomes very hard to reason about. | | |
| 0:42 | Shannon wanted something better: a way to calculate with switches… | | |

The cold open now lands the anomaly (a hundred relays nobody can reason about) at 0:30–0:36 and holds the title
until after it, with no spoken channel name.

## Step B: QA gate and audio build

| Gate | Original | Dry run |
|---|---|---|
| `audio_qa.py --lint-only` | **18 fail** (11 calls with unmapped names, 4 shards, 2 trailing commas, 1 fragment with no end stop, 1 beat with no picture change; some calls fail more than one check) | before map fixes: **8 fail** (unmapped names only); after: **0 fail, 0 warn** |
| Rushed clips (> 215 WPM) | 13 | 6 → reworded twice (no speed overrides) → **0** |
| Gate | FAIL | **PASS** |

Pronunciation fixes: switch-letter phrases in IPA ("A is closed and B is closed", "A, and B or C"); names checked in the
phonemes and recorded as identity entries (no audio change): Claude Shannon, Shannon, Shannon's, Vannevar Bush's
(vənˈiːvɚ), University of Michigan, George Boole. Whisper transcription still can't run (huggingface.co blocked).

Voice: `af_heart` from `kokoro/voices-v1.0.bin`, uniform `VOICE_SPEED = 0.93`, no fallbacks, no per-line speeds.
Music: `default` at −46 LUFS via `scripts/finish_video.sh` (picture stream-copied). The narration timing differs from
the original, so the picture was re-rendered (`--disable_caching`) rather than remuxed onto the old video.

| | Original | Dry run |
|---|---|---|
| Length | 3:23 | 4:14 |
| Narration check | 46/46 (at 0.95) | **35/35**, in order |
| Paced rate | 151 WPM | **147 WPM** (target 135–145) |
| Speaking rate | 185 WPM | 174 WPM |
| Gap between beats | 0.35 s | 0.6 s (1.2 s at section turns) |
| Integrated loudness | −16.1 LUFS | −16.0 LUFS |
| True peak | −1.5 dBFS | −1.4 dBFS |
| Loudness range | 2.8 LU | 3.2 LU (music bed) |

## Step C: thumbnails (dark-mode-math-thumbnail skill)

Template A, Split Comparison. Left: the naive four-contact circuit (coral levers, dim wiring, (A∧B)∨(A∧C), "4
contacts"); right: Shannon's factored three-contact circuit (emerald glowing levers, cyan A∧(B∨C), "3 contacts");
thin divider; hook across the top in the editorial serif with one gold underline. **One controlled difference: the
hook.**

- `I011Thumb` (A): **"Switches Are Statements"** (mechanism), underline on *Statements*.
- `I011ThumbB` (B): **"Four Switches, Now Three"** (stake), underline on *Three*.

Both complement the title "Shannon's Shortcut: How a Philosophy Class Taught Circuits to Do Algebra" without repeating
it (an earlier draft hook, "Wires That Do Algebra", repeated it and was dropped). Both read at 320 px. No image-model
art needed. If a Silhouette/Portrait + Blueprint variant is wanted later, the Gemini prompt is:

> A text-free, dark-mode editorial illustration on a pure black (#000000) background. A young man in 1930s clothing
> seen in three-quarter profile from behind his shoulder, rendered as a thin glowing pale-cyan (#88C0D0) line-art
> silhouette, stylised, not a likeness of any real person. He faces a wall of 1930s electromechanical relays drawn as
> crisp technical blueprints: dark slate (#3B4252) fills, thin pale-cyan outlines, subtle diagonal hatching on the
> cutaway relay coils. One single relay contact glows soft emerald green (#50FA7B); everything else is unlit. Wide
> 16:9 composition, subject on the left third, relays filling the right two-thirds, generous empty black space at the
> top for a headline. No text, letters, numbers, labels, logos, watermarks or signatures anywhere. No gradients behind
> the subject, no lens flare, no photographic texture.

## Step D: scorecard (1 = poor, 5 = excellent)

| Criterion | Original | Dry run | Evidence |
|---|---|---|---|
| 1. Lint / QA friction | 1 | 4 | 18 lint fails + 13 rushed clips vs a passing gate; it took 2 rounds of rewording for rushed clips and 6 name entries |
| 2. Voice naturalness (proxy) | 2.5 | 4 | shards ≤ 6 words 8 → 1; contractions 4 → 27; speaking 185 → 174 WPM at one uniform speed; 0.6 s breaths. Not ear-tested by me: listen to 0:00–1:00 and 2:20–3:00 |
| 3. Visual / hook clarity | 3 | 4 | cold open on the anomaly instead of channel name + title; no subtitles over the picture; A/B dark thumbnails with a concrete 3–4 word hook. The body is still the v1 parchment look |
| 4. Manim timing drift | 4 | 4 | original: one line per animation, no cues. Dry run: 16 cues, median 75 ms, 14/16 within 150 ms; worst "Vannevar Bush's" (+267 ms) and "three words" (+169 ms) |

**Verdict: Tweak.** The engine works end to end and the gate is a clear improvement. Before a Go:

1. Paced rate 147 is 2 over the 145 ceiling: raise `BREATH` to 0.7 s (≈ +3.5 s) or add one more section turn.
2. Fix the two late cues (shorten the shaft `Indicate` before the Vannevar cue; start the AND/OR/NOT words 0.15 s
   earlier).
3. Pre-existing in the original too: the OR circuit's LED is added to the scene before its circuit fades in (stray
   LED at 3:44), and there's a ~2 s blank paper frame at the 1:04 section turn.
4. The body is still parchment; the v2 look would need a dark-mode visual pass (`kit/dark_mode.py`).

## Files

- `episodes/I011_shannon_switches_dryrun.py`: shadow episode, `I011Thumb`, `I011ThumbB`
- `episodes/I011_dryrun_report.md`: this report
- `scripts/narration_ast.py`, `scripts/audio_qa.py`, `scripts/check_narration.py`: the gate now also reads narration
  built from fixed pieces (`first + " …"`), which it skipped silently before (also on `script-style-v2`)
- `kit/worlds_of_flow.py`: `WOF_SPEED` override (used to re-check the original at 0.95)
- Outputs (not in git): `out/dryrun_I011/I011_v2.mp4`, `out/dryrun_I011/I011_thumb.png`, `out/dryrun_I011/I011_thumb_b.png`
