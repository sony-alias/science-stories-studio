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

- Length as set in **Settings → Format** (currently 2 to 4 minutes, roughly 300 to 550 words of narration).
- Shape: a person and a puzzle in the first 20 seconds; the failed or obvious answer; the idea built up
  visually, one step at a time; the payoff; why it matters now; for engineering, one *Try it yourself*
  step a student can do with cheap materials (from the Idea's "Try it yourself" column).
- Spoken English, short sentences, no jargon without a picture. One idea per line of narration.
- Save the script as `episodes/<IdeaID>_script.md` with the sources at the end.

## 4b. Narration pacing and pronunciation QA (mandatory, before any Manim render)

1. **Base speed.** Generate Kokoro narration at `speed=0.93`, never `1.0`, for a calm, 3Blue1Brown-style cadence: set
   `wof.VOICE_SPEED = 0.93` in the episode file (the kit default). Kokoro speaks about 200–205 words per minute
   *while speaking* at this speed, so the **135–145 WPM target is the paced rate over the whole narration, pauses
   included**, and the silence padding below is what brings it there.
2. **Silence padding.**
   - The kit already leaves `0.35 s` after every line (`NarratedScene.VO_GAP`): that is the standard sentence gap.
   - After a rhetorical question or a key reveal, `0.75 s` in all: `self.vo_wait()` then `self.wait(0.4)`.
   - At a section transition, `1.2 s` in all: `self.vo_wait()` then `self.wait(0.85)`.
   - For a spoken sum, pause before the answer by giving the answer its own line ("Seven, plus one." / "Eight."),
     never a `[pause]` marker inside a sentence (Style Notes: the fragments are synthesised separately and the
     joins sound off).
3. **Pronunciation pass.** Before generating audio, scan the script for foreign names, acronyms and noun stacks of four
   or more words ("reinforcement learning from human feedback").
   - Map tricky terms through the kit's pronunciation map, `TTS_PRONUNCIATION_MAP` (the same dict as `PRONOUNCE`),
     as whole phrases with IPA. This changes only what the voice says: the script, the YouTube captions and any
     on-screen text keep the original spelling.
   - Break a long noun stack with a subtle comma in the spoken form only, by mapping the whole phrase in
     `TTS_PRONUNCIATION_MAP` with a comma between words in its IPA (never inside one word or name).
4. **Pre-render audio QA.** Generate all the clips first and check them before rendering any video:
   `python3 scripts/audio_qa.py episodes/<file>.py <Scene>` (and again for the Short's scene). It:
   - flags any clip speaking faster than 215 WPM (rushed even for speed 0.93) and prints the episode's rates;
   - transcribes every clip when faster-whisper (or whisper) and its model are available, and lists the words the
     transcript is missing: regenerate any clip where a technical term or proper noun is misheard or slurred (fix it
     in `TTS_PRONUNCIATION_MAP` or reword), and run the check again until it passes.
   If transcription is off (the model can't be downloaded here), listen-for words go in Self-check notes instead.
   After the final render, `scripts/check_narration.py` prints the real paced rate: if it is outside 135–145 WPM,
   adjust the pauses and render again. Write both rates in Self-check notes.

## 5. Build the scenes

- Create `episodes/<IdeaID>_<short_name>.py` from `episodes/TEMPLATE.py`. Use the kit's look
  (`paper_background`, `serif`, `ink_card`, `cameo`, sepia and red ink) unless Style Notes say otherwise.
- Use `self.vo(...)` for every narration line, then the animations that go with it. Show the actual
  mechanism, not decoration. Prefer real equations and real data when they help.
- Add `PRONOUNCE` entries for any names or heteronyms in the script.
- Kit lessons: a mobject removed in the middle of `play()` stays drawn until the end of that `play()`, so
  set its opacity to 0 first, or recycle mobjects. Check every text for overlap and for staying inside the
  frame.

## 6. Check before the full render

1. Render at low quality: `manim -ql --frame_rate 30 episodes/<file>.py <Scene>`.
2. Take a still every 5 seconds with ffmpeg and look at every one of them. Fix overlaps, clipped text,
   empty stretches, and anything that disagrees with the narration. Repeat until clean.
3. Read the script once more against the sources.

## 7. Render and finish

1. `manim -qh --frame_rate 30 episodes/<file>.py <Scene>`
2. `scripts/finish_video.sh <rendered>.mp4 out/<IdeaID>_<short_name>.mp4`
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
4. Make a thumbnail still (`out/<IdeaID>_thumb.png`) from the strongest frame.
5. **Make the Short.** Every episode gets a vertical Short that sends viewers to the full video.
   - Script, 35 to 60 seconds (about 90 to 150 words): the person and the puzzle in the first sentence, the one
     best visual from the episode, then end on the open question and "The full story is on the channel."
     Tease, do not resolve. Use only lines already checked for the episode. Add it to `episodes/<IdeaID>_script.md` under
     a *Short* heading.
   - Build it as a second class in the same episode file, `class <Name>Short(ShortScene)` (see `FeigenbaumShort`
     in `episodes/I049_feigenbaum_number.py`). `ShortScene` sets the 4.5 x 8 vertical frame; use
     `paper_background_vertical()`, subtitles from `wrap_lines(text, 25)` at about y = -1.85, and keep text inside
     `SHORT_SAFE_TOP` and above the subtitles, at most 3.8 units wide. End with the channel card
     ("Ideas, Figured Out").
   - Render: `manim -ql -r 540,960 --frame_rate 30 episodes/<file>.py <Name>Short`, take a still every 3 seconds and
     fix what is wrong; then `manim -qh -r 1080,1920 --frame_rate 30 ...` and
     `scripts/finish_video.sh media/videos/<file>/1920p30/<Name>Short.mp4 out/<IdeaID>_short.mp4`.
   - Run the narration check on it too:
     `python3 scripts/check_narration.py episodes/<file>.py out/<IdeaID>_short.mp4 <Name>Short`
     (pass the scene name for the full video as well, now that the file holds two scenes).
   - If the Short fails its checks, still store and log the full video, and say in Run notes that the Short failed.
6. Commit the episode file, script, any kit changes, and push to `main`.

## 8. Write the YouTube details

Write `episodes/<IdeaID>_youtube.md` so the owner can upload by hand without writing anything. Follow
`episodes/I049_youtube.md` as the model. It needs:

- **Title**: under 100 characters (aim for about 70), naming the person or the hook. Give two shorter options.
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
- **Pinned comment** (a question or challenge from the *Try it yourself* step).
- **Short**: a title under 60 characters; a description in the same style but only two or three sentences (the hook,
  the open question, "The full story is in "<episode title>" on the channel."), then the channel line and four
  hashtags ending in `#shorts`; the related video to set (the full episode; upload it first); a pinned comment;
  and an Instagram Reel caption.

Commit it to `main` with the episode. Send it into the run's conversation with the video, Short and thumbnail, and
include the suggested title in the final message.

## 9. Store the video

1. `scripts/store_video.sh <IdeaID>-<YYYYMMDD> out/<IdeaID>_<short_name>.mp4 out/<IdeaID>_thumb.png out/<IdeaID>_short.mp4`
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
