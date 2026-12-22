# Science Stories Studio

Story-led explainer videos on engineering, mathematics, physics and complex systems, in the spirit of
Veritasium and 3Blue1Brown. Every video follows a person, not just an idea, and engineering videos end with
something the viewer can build or try.

The planning lives in the Google Sheet **Science Stories: Nightly Video Pipeline**
(`1e1RsozK5NgMf9qCgiLtKh4qZOM34GDP90v3wwQlfvgI`): the books, the queue of ideas, the nightly log and the
style notes learned from review. A scheduled run makes one draft video each night and logs it there.
Publishing to YouTube and Instagram is done by hand after review.

## Layout

| Path | What it is |
|---|---|
| `kit/dark_mode.py` | **The v2 dark-mode engine (the default look).** Pure black canvas and `dot_grid()`, the fixed semantic palette (`STRUCT_DIM`, `STRUCT_ACTIVE`, `GOLD`, `CORAL`, `EMERALD`, `VIOLET`), `glow()`, `keep_alive()`, the bottom-left `chapter_tracker()`, isometric 2D (`iso_project`, `iso_plane`, `iso_box`), `dark_silhouette()`, `dark_background_vertical()` for Shorts, and the `DarkScene` mixin (`say`, `fill`, `hold`, `beat`, `section_pause`, `end_screen_hold`), and `callout()` for terms the narration names. No burnt-in subtitles: the script goes up as YouTube captions. |
| `kit/worlds_of_flow.py` | The core kit: narrated scenes (`NarratedScene.vo`), the offline voice at speed 0.93, `PRONOUNCE` / `TTS_PRONUNCIATION_MAP` and `LINE_SPEED`, `ShortScene` for 9:16 Shorts. It re-exports `kit/dark_mode.py` (the dark gold as `DARK_GOLD`, so older episodes keep Manim's `GOLD`). It still holds the v1 parchment helpers (`paper_background`, `serif`, `ink_card`, `cameo`), the four *Worlds of Flow* plates and the series intro and outro, so older episodes render unchanged. |
| `episodes/` | One file per new video (start from `episodes/TEMPLATE.py`, which is dark mode by default), its script `<IdeaID>_script.md` and its upload details `<IdeaID>_youtube.md`. `I074_bellman_optimality.py` is the reference dark-mode episode. |
| `.claude/skills/dark-mode-math-thumbnail/SKILL.md` | The thumbnail standard: pure black, editorial serif plus LaTeX, semantic colours, one hero mechanism visual. |
| `scripts/setup.sh` | Installs Manim, LaTeX, the Kokoro voice and checks narration works. |
| `scripts/finish_video.sh` | Mixes an optional looped music bed under the narration (`--music <name\|none>`, default `default`; `--music-lufs`, the bed's loudness in the finished video, default -46, i.e. 30 LU under the narration; every track is measured and levelled; 2 s fade-in, 3 s fade-out), then brings the video to YouTube loudness (-16 LUFS). The picture is stream-copied, so swapping music takes seconds and never needs a re-render. |
| `assets/music/` | The music library: `default.mp3` plus other beds, chosen per video in the Ideas tab's `Music` column. |
| `scripts/audio_qa.py` | The pre-render gate (NIGHTLY.md step 4b): fails shard, badly ended, unmapped-name or picture-less narration beats and (visual lint) parchment styling in new scenes; warns on per-line speeds; flags rushed clips. `--lint-only`, `--visual-lint`. |
| `scripts/narration_ast.py` | Finds narration text in an episode (literals and strings built from fixed pieces) for the gate and `check_narration.py`. |
| `scripts/visual_legacy.txt` | Frozen list of pre-v2 parchment files and scenes the visual lint grandfathers. |
| `SCRIPT_STYLE.md` | How every script is written: voice, five-part arc, beat and TTS rules, one voice speed, 0.7 s breaths. |
| `scripts/check_narration.py` | Checks that every narration line is in a finished video's soundtrack, in order. Required before storing. Pass the scene name when the file also holds a Short. |
| `kit/proj3d.py` | Three-quarter 3D for machines without ThreeDScene: a small animated perspective camera, depth-sorted parts, wireframe-to-silhouette, level labels. |
| `scripts/motion_qa.py` | Finds animation glitches in a finished video that stills can't show: moving parts that all stop dead and resume (a frozen pause) and smooth motion that leaps in one frame (a fade ending). Required before storing (NIGHTLY.md step 7.3). |
| `scripts/cue_drift.py` | Measures how far `cue()` and caption sentence boundaries land from the real pauses in a finished video. |
| `templates/short_safe_zone_master.png` | The 9:16 Shorts / Reels safe-zone master, drawn from `kit/shorts.py` (scene in `templates/short_safe_zone_master.py`). |
| `scripts/make_captions.py` | Writes timed YouTube captions (.srt) for a finished video from its own soundtrack (v2 videos have no burnt-in subtitles). |
| `scripts/package_episode.py` | Checks and packages a launch kit (video, thumbnails, Short, captions, titles, YouTube details, toy) into `out/<IdeaID>_release/` with a manifest (NIGHTLY.md step 9). |
| `kit/shorts.py` | The 9:16 Shorts/Reels helper: the safe area clear of both apps' interface, `SafeCaptions` (safe-zone captions timed to the voice), `fit_safe()`, `end_card()`. |
| `templates/` | `titles_TEMPLATE.md` (paradox-first titles + thumbnail pairing) and `youtube_TEMPLATE.md` (the release metadata the packager checks). |
| `docs/toys/` | Zero-backend companion toys, one self-contained `index.html` per episode, hosted from `docs/` on GitHub Pages or Cloudflare Pages (see `docs/toys/README.md`). |
| `scripts/store_video.sh` | Stores a finished video on its own `video/...` branch and prints its link. |
| `scripts/make_episode.py` | Joins several narrated parts with crossfades and exact audio sync. |
| `NIGHTLY.md` | The step-by-step procedure each nightly run follows. |

## Quick start

```bash
bash scripts/setup.sh
cp episodes/TEMPLATE.py episodes/I000_example.py       # dark mode by default
manim -ql --frame_rate 30 episodes/I000_example.py ExampleEpisode
manim -qh --disable_caching --frame_rate 30 episodes/I000_example.py ExampleEpisode
scripts/finish_video.sh media/videos/I000_example/1080p30/ExampleEpisode.mp4 out/I000_example.mp4
```

The v1 parchment setup (engraved-paper look, burnt-in subtitles) is kept on the git branch `archive/v1-parchment`.

## Narration

`self.vo("text")` (or `self.say("text")` in a `DarkScene`) speaks a line with the Kokoro voice `af_heart` at
speed 0.93 and the animations that follow play under it, so the picture follows the voice. Pacing and the
pronunciation pass follow NIGHTLY.md step 4b. Lines are cached by their phonemes, so changing a word regenerates only
that line. When a word is said wrongly, add it to `PRONOUNCE` in the kit, as IPA. For words spelt the same
but said differently ("lives", "tears", "close", "presents") add the whole phrase, not the single word.
Years from 1700 to 1999 are read the way people say them.

## Rendered videos

Videos are kept off `main` so it stays quick to clone. `scripts/store_video.sh` puts each finished video and
its thumbnail on a branch of its own, `video/<name>`, and the link goes in the Log tab of the Sheet. Open the
link on GitHub to play or download the video.
