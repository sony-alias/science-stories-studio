# Script style (Science Stories v2)

Every script draft is written to this file. `NIGHTLY.md` step 4 loads it before a single line is written, and
`scripts/audio_qa.py` enforces the mechanical rules before anything is rendered. Style Notes in the Sheet still win
where they are more specific.

## 1. Voice

- **A collaborative dark-mode engineer.** We work it out together: "you and I", "let's", "we'd", "here's what
  breaks". The viewer is a colleague at the whiteboard, not a student in a lecture hall.
- **Calm authority.** Say what's true plainly and once. No hype words ("mind-blowing", "insane"), no hedging pile-ups,
  no "as we all know".
- **Contractions throughout.** "It's", "doesn't", "we'd", "that's", "you'll". An uncontracted "it is" only for stress.
- **Varied sentence lengths.** A long sentence that carries the mechanism, then a short one that lands it. Never three
  short ones in a row unless it's a deliberate count.
- **Adult audience.** No safety notes, warnings or "ask an adult" lines (NIGHTLY.md step 4).
- **Zero lecturing.** No "it is important to note", no moralising, no rhetorical "now, class". Show the thing, then
  name it.

**Owner's rules (2026-12-22):**

- **Report what happened.** Don't tell viewers what to learn, remember or ask.
- **Don't explain well-known names** such as MIT.
- **No sign-off after the like-and-subscribe line.**
- **No tag endings** such as "isn't it?" or "though".

## 2. Narrative arc

1. **Cold open (0:00–0:45).** Start in media res on a concrete anomaly, failure mode or paradox: a person facing a
   problem that doesn't add up, a machine that fails, a number that shouldn't be possible. Never a textbook or
   dictionary definition, never "In this video".
2. **Naive attempt.** Show the intuitive fix or rule, let it run, and state the exact bottleneck that breaks it (the
   greedy route walks into the monsters; the brute-force count explodes to thirty-five billion).
3. **Toy-model warm-up.** Shrink to the smallest working case (a 3 × 3 grid, two towns, one gear) and solve it fully,
   step by step, before scaling up.
4. **Turning point.** Introduce the mechanism, constraint or mathematical shift, with its real trade-offs and edge
   cases (where it fails, what it costs, what it needs to be true).
5. **Callback and takeaway.** Close on a physical scale anchor ("eleven centuries, or a coffee break") or a
   full-circle callback to the opening image. No flat summary sentence. After it, one calm like-and-subscribe
   sentence ("If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.") and
   the quiet end-screen tail (NIGHTLY.md steps 4 and 5); nothing else follows the closing image.

## 3. Beat and TTS rules (`self.vo()` / `self.say()`)

- **One beat = one call.** Group 2–3 related sentences into one `self.vo()` call. Don't split a thought into short
  shards: every call has **at least 4 words** (a lone "Eight." is a shard; "Seven, plus one, makes eight." is a beat).
- **Merge only what belongs together.** Fold a fragment under 4 words into its sentence, and join tightly coupled
  clauses. Keep a **rhetorical question or a reveal as its own call**, set off by a `self.wait()` before it ("Is there
  a third way?" after `self.wait(0.75)`): the silence is the drama.
- **Timing lives in `self.wait()`.** Pauses, holds and reveals are `self.wait()` / `self.beat()` /
  `self.section_pause()` between calls (NIGHTLY.md 4b), never a fragment line and never a `[pause]` inside a sentence.
  To land a visual on the second sentence of a grouped call, wait for that sentence (`self.cue("first sentence")`
  in a `DarkScene` episode), don't split the call.
- **End clean.** Every call ends on `.` or `?` (or `!` rarely). Never on `,`, `:` or `;`, and never on a dangling
  `and`, `but`, `or` or `so`.
- **One picture change per beat.** Every call is paired with an explicit Manim or blueprint state change in the
  statements that follow it (a `self.play`, `self.fill`, `self.add`, a morph, a highlight). A voice line over a
  frozen frame is a bug.
- **Say it the way people say it.** Numbers in words where they're spoken ("thirty-one", "a hundred and one"),
  formulas as steps in words, no raw symbols or units (`=`, `%`, `km`, `x²`) in narration: map them in
  `TTS_PRONUNCIATION_MAP` or write them out.
- **Names, acronyms, heteronyms.** Every proper noun, acronym and unit in narration is in `TTS_PRONUNCIATION_MAP`
  (IPA or a plain respelling such as `"RAND": "Rand"`; map a name to itself once you've listened and it's right).
  Give heteronyms (read, live, lead, wind, tear, close, present) disambiguating context in the map.
- **Keep blocks listenable.** Over 45 words in one call is too long to follow; split at a natural turn.
- **Read it for the ear.** Before synthesising, run the TTS checklist in NIGHTLY.md step 4b: no comma inside an
  emphatic phrase, plurals and possessives that can't be misheard, verbs that can't be misheard, stress mapped on
  words with a weak first vowel, and short exclamations folded into the next sentence.
- **One speed for the whole episode.** Set a single global `VOICE_SPEED` (0.93, NIGHTLY.md 4b) and leave it there:
  no per-line `LINE_SPEED` overrides, and no slower multiplier for rhetorical questions or reveals. A different speed
  on one line changes the voice's timbre and makes the edit audible. Breathing room comes from silence instead:
  **0.7 s** between normal-speed beats by default (`DarkScene.BREATH`, set within 0.5–0.75 s), 1.2 s at section
  turns. If
  `scripts/audio_qa.py` flags a clip as rushed, reword or regroup it (a short line on its own rushes; fold it into
  its sentence) rather than slowing it. `audio_qa.py` warns on any per-line override it finds.

## 4. Before / after

| Shards (old) | One beat (new) |
|---|---|
| "So the greedy plan fails." / "And trying every route is hopeless." / "Is there a third way?" | "So the greedy plan fails. And trying every route is hopeless." then `self.wait(0.75)` then "Is there a third way?" (the question stays its own call) |
| "But there's one room where there's nothing left to decide." / "That room is the exit." | "But there's one room where there's nothing left to decide. That room is the exit." |
| "Seven, plus one." / "Eight." | "Seven, plus one, makes eight.", with `self.cue("… Seven, plus one, makes")` landing the answer on the screen as it's said |
