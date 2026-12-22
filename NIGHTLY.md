# Nightly run

Each night a scheduled run makes **one** draft video from the queue and logs it. The run has no one to ask,
so it decides, writes down what it decided, and leaves the final judgement to the review in the Sheet.

Sheet: `1e1RsozK5NgMf9qCgiLtKh4qZOM34GDP90v3wwQlfvgI` (tabs: Overview, Ideas, Books, Log, Settings,
Style Notes). Repository: `sony-alias/science-stories-studio`.

## 1. Prepare

1. Clone the repository and run `bash scripts/setup.sh`. It must end with `ready`. Commit as
   `sony-alias <sony-alias@users.noreply.github.com>`; GitHub refuses pushes that show a private email.
   Read **Settings** too.
2. Read **Style Notes** in full, including *Lessons from your feedback*. These rules win over this file.
3. Read the **Log**. For every row with a verdict of *Revise* or *Reject* and feedback that is not yet
   reflected in Style Notes, add a short lesson under *Lessons from your feedback*.
4. If any *Revise* row exists that has not been redone (no later Log row for the same Idea ID), redo
   that idea tonight instead of a new one, applying the feedback.

## 2. Pick the idea

From **Ideas**, take the row with Status *Queued*, the lowest Priority number, then the lowest Idea ID.
Set its Status to *In production*. Read its Book row in **Books** for the human story behind it.

## 3. Research

- Find at least three reliable sources: the book itself where possible, a primary paper or archive, and an
  encyclopedia or university page. Note each URL.
- Check every date, name, number and quotation against a source. Do not invent quotations. If something
  cannot be confirmed, leave it out or say plainly that it is uncertain.

## 4. Write the script

- **Load `SCRIPT_STYLE.md` first and follow it for every script draft** (voice, the five-part arc, the beat and TTS
  rules). Re-read the draft against it before step 4b; `scripts/audio_qa.py` enforces its mechanical rules.
- Length as set in **Settings → Format**: a deeper standalone explainer, typically **6 to 12 minutes** when the idea
  warrants it (roughly 900 to 1,700 words of narration at the step 4b pace). There is no 2–4 minute cap: a story that
  is gripping and clear, built from first principles, matters more than a target length. Don't pad a small idea.
- **Never open the narration with "Science Stories."** (or any channel or series name). Every video must play
  cleanly as a standalone upload: start on the person, the moment or the hook.
- Shape: the `SCRIPT_STYLE.md` arc (cold open on a concrete anomaly within 0:45; the naive attempt and its exact
  bottleneck; a toy-model warm-up; the turning point with real trade-offs; a callback or scale-anchor close), then why
  it matters now; for engineering, one *Try it yourself* step a student can do with cheap materials (from the Idea's
  "Try it yourself" column).
- **Adult audience.** No safety notes, warnings or "ask an adult" lines, in narration or on screen (owner, 2026-12-19:
  the channel's audience is adult). Describe the experiment plainly and leave the judgement to the viewer.
- **Outro.** After the closing image, one calm sentence asking viewers to like and subscribe. Standard wording (owner,
  2026-12-22, replacing the 2026-12-19 line "If this breakdown earned a like, ..."): "If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math." Said once, at the very end, never before the closing image, with no sound effect and no
  bouncing or flashing graphic.
- Spoken English, contractions, varied sentence lengths, no jargon without a picture. One beat per narration call:
  2–3 related sentences, at least 4 words, ending on `.` or `?`, each paired with a picture change.
- Save the script as `episodes/<IdeaID>_script.md` with the sources at the end.

## 4b. Narration pacing and pronunciation QA (mandatory, before any Manim render)

1. **Base speed.** Generate Kokoro narration at `speed=0.93`, never `1.0`, for a calm, 3Blue1Brown-style cadence: set
   `wof.VOICE_SPEED = 0.93` in the episode file (the kit default). Kokoro speaks about 200–205 words per minute
   *while speaking* at this speed, so the **135–145 WPM target is the paced rate over the whole narration, pauses
   included**, and the silence padding below is what brings it there.
2. **Silence padding.**
   - **One speed for the whole episode** (`SCRIPT_STYLE.md`): `VOICE_SPEED = 0.93` everywhere, no `LINE_SPEED`
     overrides and no slower rhetorical questions. Silence does the pacing.
   - Between normal beats, **`0.7 s`** in all: `DarkScene.say()` waits until `BREATH = 0.7` s has passed since the
     previous clip ended (animations in between count). The kit's `0.35 s` `NarratedScene.VO_GAP` is only the floor.
   - After a rhetorical question or a key reveal, `0.75 s` in all: `self.vo_wait()` then `self.wait(0.4)`.
   - At a section transition, `1.2 s` in all: `self.vo_wait()` then `self.wait(0.85)`.
   - Keep grouped beats whole (`SCRIPT_STYLE.md`): the pauses go in `self.wait()` between calls, never as a
     fragment line or a `[pause]` marker inside a sentence (Style Notes: the fragments are synthesised separately and
     the joins sound off). To time a visual to a later sentence inside a call, use `self.cue(...)`.
3. **Pronunciation pass.** Before generating audio, scan the script for foreign names, acronyms and noun stacks of four
   or more words ("reinforcement learning from human feedback").
   - Map tricky terms through the kit's pronunciation map, `TTS_PRONUNCIATION_MAP` (the same dict as `PRONOUNCE`),
     as whole phrases with IPA. This changes only what the voice says: the script, the YouTube captions and any
     on-screen text keep the original spelling.
   - Break a long noun stack with a subtle comma in the spoken form only, by mapping the whole phrase in
     `TTS_PRONUNCIATION_MAP` with a comma between words in its IPA (never inside one word or name).
   - **TTS checklist** (from the owner's I013 reviews; read every line against it before synthesising):
     no comma hitch inside an emphatic phrase ("never ever let it go", not "never, ever"); plurals and possessives
     unambiguous to the ear (write "the relay circuit included a counter", not "a counter in the relays", which
     sounds like "relay's"); a verb the voice can't mishear for another ("sketch the rule", not "play the rule",
     heard as "place"); words with a reduced first vowel that can sound wrong ("mistakes" heard as "mastakes")
     mapped with a secondary stress in `TTS_PRONUNCIATION_MAP`; a short exclamation folded into its next sentence
     so the natural pause after it is the breather (a lone 4-6 word line rushes).
4. **Pre-render audio QA.** Generate all the clips first and check them before rendering any video:
   `python3 scripts/audio_qa.py episodes/<file>.py <Scene>` (and again for the Short's scene). It is a gate: it
   **fails** (exit 1) on any narration call under 4 words, ending on `,` `:` `;` or a dangling and/but/or/so, with
   no picture change after it, or containing an acronym, proper noun or raw math/unit that `TTS_PRONUNCIATION_MAP`
   doesn't cover, or (visual lint) on any scene that uses the parchment styling (see the dark-mode visual contract
   in step 5); it **warns** on heteronyms without context in the map, on calls over 45 words and on any per-line
   speed override (`--lint-only` runs the text and visual checks without synthesising; `--visual-lint` runs only the
   visual check). Narration built from fixed pieces (`self.say(first + " ...")`) is checked too. It also:
   - flags any clip speaking faster than 215 WPM (rushed even for speed 0.93) and prints the episode's rates;
   - transcribes every clip when faster-whisper (or whisper) and its model are available, and lists the words the
     transcript is missing: regenerate any clip where a technical term or proper noun is misheard or slurred (fix it
     in `TTS_PRONUNCIATION_MAP` or reword), and run the check again until it passes.
   If transcription is off (the model can't be downloaded here), listen-for words go in Self-check notes instead.
   After the final render, `scripts/check_narration.py` prints the real paced rate: if it is outside 135–145 WPM,
   adjust the pauses and render again. Write both rates in Self-check notes.

## 5. Build the scenes

- **Nothing freezes during a pause.** Manim renders a single repeated frame during `self.wait()` unless something on
  screen has a time-based updater. `DarkScene.dark_setup()` now handles this (a no-op `dt` updater on the chapter
  tracker, or on a tiny invisible dot in a Short), so don't remove the tracker mid-episode. Anything meant to keep
  moving (a noise trace, a jiggle, an orbit) still needs a `dt` updater or `always_redraw`, not a one-off animation.
  `scripts/motion_qa.py` checks it (STALL) (owner, I015 v2 review, 2026-12-22).
- **Real machines in 3D from real dimensions.** Draw a real machine with `kit/proj3d.py` from its documented
  dimensions and layout (with a source), label it "schematic, proportions approximate", and move its camera slowly
  over several seconds rather than in the last moment of a line (owner, I015 reviews, 2026-12-22).

- **Animation checklist** (owner's I015 reviews, 2026-12-22; each item is a bug that reached a draft):
  - *Fades and live objects.* `FadeIn`/`FadeOut`/`Create` pause an object's own updaters while they run. Never fade in
    an `always_redraw` object (or one with an updater) while the thing it follows keeps moving: it snaps into place
    when the fade ends. Hold the motion until the fade finishes and then ease it in (ramp the speed over about a
    second), or fade by an opacity value read inside the redraw.
  - *Ease motion in and out.* Start and stop orbits, drifts and camera moves with a ramp or a smooth rate function;
    nothing goes from still to full speed in one frame. A camera move or a large reposition lasts at least 1.5 s, or
    use a slow `dt` drift (`Horn3D.view(drift=...)` in `episodes/I015_big_bang_hiss.py`); never squeeze one into the
    last fraction of a line with `fill()`.
  - *Changing labels.* Replace a label whose words change with `FadeTransform` (not `Transform`, which scrambles
    letters) and keep a handle to the label now on screen, so the later fade-out removes the right one (I015's
    "earlier / much earlier" labels piled up because the old handle was faded instead).
  - *Labels that follow something.* Build the `Text` once and move it with an updater; never rebuild `Text` inside
    `always_redraw` (it renders about ten times slower). Keep moving labels clear of arrowheads and lines at every
    frame, not just in one still.
  - *Redraws with a fixed shape.* An `always_redraw` curve keeps the same number of points every frame (sample a
    fixed range), or Manim crashes mid-render when it changes.
  - *No blank gaps between scenes.* Fade the next picture in during the breath before its line rather than leaving
    a black screen; a fully still, empty frame for more than about half a second reads as a glitch.
  - *Physical motion is shown moving.* Particles drift, electrons circle, planets orbit, signals travel (with a
    "schematic" tag where the picture simplifies the physics).
  - *Render speed.* Labels made with `Text` inside redraws, and updaters on the big dot grid, make renders crawl;
    run low-quality passes with `--disable_caching` when a scene has many live objects.

- Create `episodes/<IdeaID>_<short_name>.py` from `episodes/TEMPLATE.py`. The default look is the **v2 dark-mode
  engine, `kit/dark_mode.py`** (reference episode: `episodes/I074_bellman_optimality.py`, scene `BellmanOptimality`):
  - pure black `#000000` canvas with the faint `dot_grid()`; `class <Name>(DarkScene, NarratedScene, MovingCameraScene)`
    and `self.dark_setup()` set both up;
  - the fixed semantic palette of the **dark-mode visual contract** below (same meaning in every episode);
  - continuous morphs (`Transform`/`ReplacementTransform` from one picture into the next) rather than cuts or
    fade-to-blank, `glow()` on the strokes that matter, and `self.fill(...)` / `self.hold(...)` / `keep_alive()` so the
    picture never sits still under a line longer than about 5 seconds;
  - the minimal bottom-left chapter tracker (`CHAPTERS` on the class, `self.chapter(k)` at each section);
  - isometric 2D (`iso_project`, `iso_plane`, `iso_box`) for anything 3D, never `ThreeDScene`; for a machine in a
    restrained three-quarter view, `kit/proj3d.py` (`Cam3D`, `Model3D`): real 3D geometry through a small perspective
    camera whose `yaw`, `pitch`, `zoom` and `center_tracker` animate for subtle camera motion, faces drawn back to
    front, a `solid` value that fades parts from wireframe to a slate silhouette, and level labels at projected
    anchors (`cam.label`), all inside the normal DarkScene (reference: `wright_machine()` in
    `episodes/I010_propeller_twist_v3.py`). Colour-code a part breakdown in the semantic palette (emerald = lift or
    useful output, cyan = the control being explained, gold = the frame's one accent) and show people at their real
    posture (the Wrights' pilot lay face down on the lower wing); people only as `dark_silhouette()` with the
    honesty `tag()`;
  - editorial serif (`caps()`, `DARK_SERIF`) and LaTeX (`MathTex`) for every number and formula;
  - **no burnt-in subtitles.** Narrate with `self.say(...)` (speech only) and keep the bottom band of the frame clear:
    the script is uploaded as YouTube closed captions.
  The parchment helpers (`paper_background`, `serif`, `ink_card`, `cameo`) stay in the kit for older episodes only;
  the v1 setup is preserved on the git branch `archive/v1-parchment`.
- Use `self.say(...)` for every narration beat (`SCRIPT_STYLE.md`: 2–3 related sentences), then the animations that
  go with it; `self.cue("<opening sentence>")` lands a picture change on a later sentence of the same beat. Show the
  actual mechanism, not decoration. Prefer real equations and real data when they help.
- Add `PRONOUNCE` entries for any names or heteronyms in the script.
- Kit lessons: a mobject removed in the middle of `play()` stays drawn until the end of that `play()`, so
  set its opacity to 0 first, or recycle mobjects. Check every text for overlap and for staying inside the
  frame.
- **Callouts for jargon and loaded words.** When the narration introduces a technical or psychological term
  ("vicious circle", "neurosis", "exploration versus exploitation"), show it on screen while it is spoken with
  `dm.callout(text, color)` timed by `self.cue(...)`: restrained (italic serif, thin underline, no motion beyond a
  short fade), in the semantic palette (coral for a failure mode, violet for AI, gold only as the frame's one accent).
- **End-screen tail.** Finish with `self.end_screen_hold(keep=<the final picture>)`: it waits out the last line,
  fades everything else, parks the final picture small in the left third and holds it, gently drifting, for
  `dm.END_SCREEN_TAIL` (13 s; keep it in 12-15 s). The top band and the right two-thirds stay empty so YouTube's
  end-screen cards (Subscribe and related videos) never cover the picture.
- **Engineering & hardware scenes:** Draw physical machines (airfoils, motors, gears, circuits, probes) as crisp
  technical blueprints—dark slate fill (`#3B4252`) with thin `#88C0D0` outlines and subtle diagonal hatching for
  cutaways. Reserve `glow()` strictly for active forces, streamlines, signals, and key measurements (emerald = useful
  output/lift/thrust/target/readout, coral = drag/stall/loss/noise; the frame's single gold accent may mark the one
  number that matters); keep historical silhouettes and static hardware un-glowed.

### Dark-mode visual contract (every new scene; `scripts/audio_qa.py` enforces the background rule)

Import the engine as `import dark_mode as dm` (or `from dark_mode import *`) and keep to these locks:

| | Use | Never |
|---|---|---|
| **Background** | `dm.DARK_BG` (`#000000`) + `dm.dot_grid()` (`self.dark_setup()` does both; `dm.dark_background_vertical()` for Shorts) | `PAPER`, `PAPER_DARK`, `paper_background()`, `paper_background_vertical()`, any parchment texture |
| **Primary text and lines** | `dm.FG` (`#D8DEE9`) | `INK`, `SEPIA`, `RED_INK`, `BLUE_INK` |
| **Inactive / naive structure** | `dm.STRUCT_DIM` (`#3B4252`) | |
| **Active / optimal path** | `dm.STRUCT_ACTIVE` (`#88C0D0`) | |
| **Failure / cost** | `dm.CORAL` (`#FF5C5C`) | |
| **Optimal / solution** | `dm.EMERALD` (`#50FA7B`) with `dm.glow()` | glow on static hardware or silhouettes |
| **Accent** | `dm.GOLD` (`#F4D06F`) for **one** accent or underline per frame | gold on several elements at once |
| **Abstraction / AI** | `dm.VIOLET` (`#BD93F9`), sparingly | |
| **Typography** | `dm.DARK_SERIF` for editorial hooks and titles; `dm.caps()` for compact labels; `MathTex` for every number and formula | condensed fonts; **burnt-in subtitles** |

**Reuse rule.** When you borrow geometry from a legacy parchment episode (its circuits, grids, machines), import or
copy the shapes and recolour them through `kit/dark_mode.py` (strokes to `dm.FG` / `dm.STRUCT_DIM` /
`dm.STRUCT_ACTIVE`, fills to `dm.DARK_BG`); never import its `PAPER` / `INK` styling. The visual lint
(`python3 scripts/audio_qa.py episodes/<file>.py --visual-lint`) hard-fails any scene, or module-level helper it uses,
that names `PAPER`, `PAPER_DARK`, `paper_background`, `paper_background_vertical`, `SEPIA`, `INK`, `RED_INK` or
`BLUE_INK`. Pre-v2 files and scenes are grandfathered in `scripts/visual_legacy.txt`, which is frozen: don't add new
episodes to it. (The lint can't see colours that a helper imported from another module sets by default, so recolour
borrowed parts explicitly.) `episodes/I074_bellman_optimality.py` predates the contract and uses `GOLD` for its values;
new episodes follow the one-accent rule.

## 6. Check before the full render

1. Render at low quality: `manim -ql --frame_rate 30 episodes/<file>.py <Scene>`.
2. Take a still every 5 seconds with ffmpeg and look at every one of them. Fix overlaps, clipped text,
   empty stretches, and anything that disagrees with the narration. Repeat until clean.
3. Read the script once more against the sources.

## 7. Render and finish

1. `manim -qh --frame_rate 30 episodes/<file>.py <Scene>`
2. `scripts/finish_video.sh --music <track> --music-lufs <LUFS> <rendered>.mp4 out/<IdeaID>_<short_name>.mp4`
   **Music bed.** Read the Idea's `Music` column in **Ideas** (if the column exists) and pass it on:
   - blank (or no column): `--music default --music-lufs -46`;
   - `none`: `--music none` (narration only);
   - a track name from `assets/music/` without `.mp3` (e.g. `puzzling_paths`), optionally followed by a loudness,
     e.g. `puzzling_paths -50`: `--music puzzling_paths --music-lufs -50`. A track name alone keeps `-46`.
   `--music-lufs` is the bed's loudness in the finished video: `-46` sits 30 LU under the `-16 LUFS` narration;
   lower is quieter (`-50`), higher is louder (`-42`). The script measures each track and levels it, so the same number
   sounds the same whichever track is used. It loops the track to the video's length, fades it in over 2 s and out
   over the last 3 s, mixes it under the narration and then runs the `-16 LUFS` pass. A track that doesn't exist is
   skipped with a warning (say so in Run notes). The picture is always stream-copied (`-c:v copy`), so changing the
   track or the level later is a re-run of this script on the same Manim render, never a re-render. Use the same
   flags for the Short (step 5 below). Write the track and level used in Run notes. The library is in
   `assets/music/`; to add a track, commit `assets/music/<name>.mp3` (lower-case, underscores).
3. **Check the narration (required).** `python3 scripts/check_narration.py episodes/<file>.py out/<IdeaID>_<short_name>.mp4 <Scene>`
   It finds every narration line in the finished soundtrack and must end with
   `all narration lines present, in order`. Still frames cannot show missing audio, so this check is not optional.
   - If it fails, delete `media/videos/<file>/1080p30/partial_movie_files/`, render again with
     `manim -qh --frame_rate 30 --disable_caching ...`, finish the video again and check again.
   - If it still fails, do not store the video as a draft: log the row with Status *Failed check*, put the
     checker's output in Self-check notes, and set the Idea back to *Queued* with a note.
   - Look at every `note: ... of silence` line too. A pause longer than about 3 seconds should be deliberate.
   - Keep the times it prints: they are the chapter times for step 8.
   - Check the paced rate it prints against step 4b (135–145 WPM, pauses included).
   - **Cue drift.** `python3 scripts/cue_drift.py episodes/<file>.py out/<IdeaID>_<short_name>.mp4 <Scene>` measures
     how far the sentence boundaries that `cue()` and the captions use land from the real pauses in the soundtrack;
     it fails if the median is over 150 ms. Write the median and the worst in Self-check notes.
   - **Motion check (required).** `python3 scripts/motion_qa.py out/<IdeaID>_<short_name>.mp4` (and the Short). It
     finds what stills can't show: a STALL (moving parts of the picture all stop dead and then move again, as in a
     frozen pause) and a JUMP (something moving smoothly leaps in one frame, as when a fade ends). It must end with
     0 failures; look at each reported time in the video. Write the result in Self-check notes.
   - **Fixing a small glitch in a finished video (surgical patch).** When a fix changes no durations (no line, wait
     or `run_time` gets longer or shorter), re-render only the affected stretch instead of the whole video:
     1. Fix the scene file so a full render would give the fixed video, and keep every duration the same.
     2. `manim -qh --disable_caching --frame_rate 30 -n <first>,<last> --media_dir <scratch> episodes/<file>.py <Scene>`
        for an animation range that covers the glitch with a few seconds to spare (Manim's numbering can differ from
        the render log, so check where the segment lands before splicing).
     3. Align it by frame matching against the finished video: the segment's later frames must match the old ones
        exactly, which proves no timing moved. Choose splice points where both versions match.
     4. Re-encode three pieces one after another (old before the window, new window, old after; libx264 CRF 21,
        30 fps, so the file stays under the 60 MB storage limit; one ffmpeg run that reads the old file twice ran
        out of memory), join them with the concat demuxer, and copy the old soundtrack in unchanged.
     5. Check: the same frame count; frames outside the window match the old video (only re-encoding noise); the
        soundtrack is byte-identical, so captions, chapters and cue timings still hold; `check_narration.py` and
        `motion_qa.py` pass. Store it on a new branch (`video/<IdeaID>-<date>-<version>`) and log a new row.
     Worked example: I015 v3.1 (Log row 72), 2 minutes of rendering instead of 37.
4. **Make the thumbnails** (`out/<IdeaID>_thumb.png` and `out/<IdeaID>_thumb_b.png`) by following the skill
   `.claude/skills/dark-mode-math-thumbnail/SKILL.md`: one of the four dark-mode templates (Split Comparison, Single
   Anomaly + Arrow, Silhouette/Portrait + Blueprint, Pure Visual Paradox, rotated between episodes), a concrete
   2–4 word hook that complements the title without repeating it (no empty one- or two-word flexes), editorial serif
   plus LaTeX, one accent, only material from the first half of the script. Claude lays out and renders both A/B
   variants as still scenes (`<Name>Thumb`, `<Name>ThumbB`, differing in one variable); an image model is used only
   for text-free hero art. Check both at phone size and note the template and the A/B variable in Run notes.
   Render them at 16:9 (`manim -qh -s -r 1920,1080 ...`; 1280x720 is also accepted): jet-black `#000000` with the
   faint dot grid, the hero mechanism glowing, a 2-4 word contrast hook, no portraits or clutter, at least 35 % of
   the frame near-black negative space, under 2 MB (step 9's packager measures all of these).
5. **Make the Short.** Every episode gets a vertical Short that sends viewers to the full video.
   - Script, 20 to 60 seconds, aiming for **20-35 s** around the episode's sharpest payoff (about 55 to 90 words;
     the owner's I013 launch): the person and the puzzle in the first sentence, the one
     best visual from the episode, then end on the open question and "The full story is on the channel."
     Tease, do not resolve. Use only lines already checked for the episode. Add it to `episodes/<IdeaID>_script.md` under
     a *Short* heading.
   - Build it as a second class in the same episode file, `class <Name>Short(DarkScene, ShortScene)` (see
     `BellmanShort` in `episodes/I074_bellman_optimality.py` and `ExampleShort` in `episodes/TEMPLATE.py`).
     `ShortScene` sets the 4.5 x 8 vertical frame; `self.dark_setup(vertical=True)` gives the pure-black
     `dark_background_vertical()` with its finer dot grid. Style it like the main episode (same palette, glow and
     morphs). Use the 9:16 helper `kit/shorts.py` (`from shorts import *`): every word inside its Shorts/Reels safe
     area (`SAFE_TOP`, `SAFE_BOTTOM`, `SAFE_LEFT`, `SAFE_RIGHT`: clear of the top bar, the bottom caption and buttons,
     and the right action rail; `fit_safe()`, `in_safe_zone()`), narration through `SafeCaptions(self).say(...)`,
     which captions each beat inside the safe area at most two lines at a time (Reels have no caption upload, so the
     Short is the one place with burnt-in captions; the full episode still has none), and `end_card(self)` for the
     dark channel card ("Ideas, Figured Out"). Example: `TheseusReel` in `episodes/I013_launch.py`. Lay it out on
     `templates/short_safe_zone_master.png` (1080x1920, drawn from `kit/shorts.py`'s own numbers: the safe area, the
     top bar, the bottom caption and buttons, the right action rail) and check stills of a copy of the scene with
     `safe_guides()` drawn on top (example: `PropellerReelSafeCheck` in `episodes/I010_launch.py`). A launch Short may
     live in its own file (`episodes/<IdeaID>_launch.py`) that imports the episode file without changing it.
   - Centre everything on the frame's middle line (the safe area is symmetric: `SAFE_CENTER_X = 0`), open on a
     headline-plus-hero frame that works as the in-app thumbnail frame, and make a **cover** still
     (`out/<IdeaID>_short_cover.png`, 1080x1920, `manim -qh -s -r 1080,1920 ... <Name>ReelCover`): a 2-4 word hook
     with one accent and one hero picture, centred, inside the safe area, the lower third left clear for the apps'
     own text. It is the Short's custom thumbnail on YouTube where the app offers it, and the Reel cover on Instagram.
   - Render: `manim -ql -r 540,960 --frame_rate 30 episodes/<file>.py <Name>Short`, take a still every 3 seconds and
     fix what is wrong; then `manim -qh -r 1080,1920 --frame_rate 30 ...` and
     `scripts/finish_video.sh --music <track> --music-lufs <LUFS> media/videos/<file>/1920p30/<Name>Short.mp4 out/<IdeaID>_short.mp4`.
   - Run the narration check on it too:
     `python3 scripts/check_narration.py episodes/<file>.py out/<IdeaID>_short.mp4 <Name>Short`
     (pass the scene name for the full video as well, now that the file holds two scenes).
   - If the Short fails its checks, still store and log the full video, and say in Run notes that the Short failed.
6. **Write the captions.** `python3 scripts/make_captions.py episodes/<file>.py out/<IdeaID>_<short_name>.mp4 <Scene> out/<IdeaID>_captions.srt`
   (and `out/<IdeaID>_short_captions.srt` for the Short). The videos have no burnt-in subtitles, so these timed files
   are uploaded to YouTube as closed captions; store them with the video in step 9.
7. Commit the episode file, script, any kit changes, and push to `main` (fetch `origin main` first).

## 8. Write the YouTube details

Write `episodes/<IdeaID>_titles.md` from `templates/titles_TEMPLATE.md` and `episodes/<IdeaID>_youtube.md` from
`templates/youtube_TEMPLATE.md` so the owner can upload by hand without writing anything (models:
`episodes/I013_titles.md`, `episodes/I013_youtube.md`, and `episodes/I049_youtube.md` for the voice). They need:

- **Titles and thumbnail pairing** (`<IdeaID>_titles.md`): 3-4 honest, paradox-first options that lead with the
  contrast or puzzle from the first half of the script, not with an unfamiliar proper noun, each under 100
  characters, exactly one marked **(Recommended)**, the thumbnail hooks, and a "Why they pair" paragraph explaining
  how the recommended title complements (never repeats) the 3-4 words on the thumbnail. The YouTube details file
  carries the recommended title in its Title section.
- **Description**, ready to paste between two `---` lines, in the owner's style (see `episodes/I049_youtube.md`):
  plain paragraphs, no bullet lists, no headings, no links.
  1. The story: two to four sentences on the person and the moment, with the concrete detail that makes the
     puzzle (a date, a place, a number).
  2. "This video follows that story to/through ... It also covers ...": the idea and the "why it matters now".
  3. "Try it yourself: ..." written out in full as prose (for every video that has one).
  4. "Story after <author>, <book> (<year>). Sources: ..." naming each source by publication, title and year,
     separated by semicolons. Put the URLs in a separate "Source links" section of the file, not the description.
  5. One sentence on what on screen is an illustration, a schematic or stylised.
  6. The channel line, word for word: "Ideas, Figured Out: the people behind the ideas. New explainers on
     mathematics, physics, engineering and art."
  7. Four hashtags on one line, topic first (for example `#chaostheory #feigenbaum #mathematics #physics`).
  Stay under 5,000 characters, and include no claim that isn't in the checked script.
- **Chapters** in a separate section, for the owner to paste if wanted: first at `0:00`, at least three, each
  at least 10 seconds long, times taken from the narration check.
- **Tags**: comma-separated, under 500 characters in total.
- **Settings**: category (Education), language, not made for kids, the altered or synthetic content answer and
  why, the playlist by field, and the end-screen video to link.
- **Credits**: a "Credits:" line in the description naming the people whose work the video tells and the
  organisations it names (I013: Claude and Betty Shannon; IEEE Spectrum).
- **Pinned comment** (a question or challenge from the *Try it yourself* step; when there is a toy, invite viewers
  to it with its link).
- **Companion toy (optional).** A zero-backend browser toy follows `docs/toys/README.md`: one self-contained file,
  `docs/toys/<IdeaID>_<short_name>/index.html`, dark mode, no external resources, tracking or server, running the
  episode's exact rules and checked in a headless browser against the video's numbers. Hosting is the `docs/`
  folder on GitHub Pages or Cloudflare Pages (3 steps each in that README). Mention it in a "Companion:" line under
  the description's Try it yourself paragraph and link it in the pinned comment.
- **End screen:** the last 13 s of the video are a quiet hold for it (step 5); place the Subscribe element and one
  or two related videos in the empty right two-thirds.
- **Short**: a title under 60 characters; a description in the same style but only two or three sentences (the hook,
  the open question, "The full story is in "<episode title>" on the channel."), then the channel line and four
  hashtags ending in `#shorts`; the related video to set (the full episode; upload it first); a pinned comment;
  and an Instagram Reel caption.

Commit it to `main` with the episode. Send it into the run's conversation with the video, Short and thumbnail, and
include the suggested title in the final message.

## 9. Package and store the launch kit

0. **Package and check** every asset in one go:
   `python3 scripts/package_episode.py <IdeaID> --video out/<IdeaID>_<short_name>.mp4 --thumb out/<IdeaID>_thumb.png --thumb-b out/<IdeaID>_thumb_b.png --short out/<IdeaID>_short.mp4 --short-cover out/<IdeaID>_short_cover.png --captions out/<IdeaID>_captions.srt --short-captions out/<IdeaID>_short_captions.srt [--toy docs/toys/<IdeaID>_<name>/index.html]`
   It checks the video (1920x1080, 30 fps, -16 LUFS, a 12-15 s quiet end-screen tail), the thumbnails (size,
   under 2 MB, >= 35 % negative space), the Short (1080x1920, length, loudness), the captions, the titles file,
   the YouTube details (sections, credits, chapters, tags) and the toy (self-contained), copies everything into
   `out/<IdeaID>_release/` with a `manifest.json`, and prints the store command. Fix every FAIL before storing.
1. `scripts/store_video.sh <IdeaID>-<YYYYMMDD> out/<IdeaID>_<short_name>.mp4 out/<IdeaID>_thumb.png out/<IdeaID>_thumb_b.png out/<IdeaID>_short.mp4 out/<IdeaID>_captions.srt out/<IdeaID>_short_captions.srt`
   It puts the files on their own branch, `video/<IdeaID>-<YYYYMMDD>`, and prints a link for each file.
   GitHub releases cannot be made from a session, which is why videos live on branches.
2. Keep each call under about 50 MB. If the video is bigger, re-encode it first:
   `ffmpeg -i in.mp4 -c:v libx264 -preset veryfast -crf 23 -c:a copy -movflags +faststart out.mp4`
3. If storing fails, also attach the video and thumbnail to the run's own conversation, and say so in
   *Run notes*.

## 10. Log it

Append one row to **Log**: Date (today, IST), Idea ID, leave Title (it is a formula), Status
*Draft ready* (or *Failed check* if the video could not pass step 4b, step 6 or the narration check in step 7),
Length (m:ss), Video link, Script link (the file on GitHub), Sources (URLs separated by new lines), Self-check
notes (what was checked, the narration check result such as "28 of 28 lines present", anything still
doubtful), leave the review columns empty, Run notes (decisions taken, problems hit), YouTube details (the
link to `episodes/<IdeaID>_youtube.md` on GitHub), Short link (the Short's file on the video branch, or
"failed: <reason>"). Write the row with explicit cell ranges on the first empty
row: the Log has checkboxes filled down columns L and M, so appending can land far below the table.

Set the Idea's Status to *Draft ready* (or back to *Queued* with a note if it failed).

## 11. Never

- Never upload to YouTube or Instagram. Publishing is done by hand after review.
- Never delete or rewrite earlier Log rows, review columns or the owner's feedback.
- Never present an uncertain fact as certain.
