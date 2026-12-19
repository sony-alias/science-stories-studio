# I024 1202: The Alarm on the Way to the Moon (version 4, dark mode)

Story after David A. Mindell, *Digital Apollo: Human and Machine in Spaceflight* (MIT Press, 2008), credited for the
story; the book was not consulted directly.

Version 4 (2026-12-19) is a fresh rebuild on the current `main` standards: the v2 dark-mode engine
(`kit/dark_mode.py`), `SCRIPT_STYLE.md` (five-part arc, one beat per call, one voice speed 0.93) and the Style Notes
as of 2026-12-19 (puzzle on screen in the first 10-15 s before any date or place; never open on the series name;
callouts for jargon; an everyday picture before each technical term; one toy world kept all the way through;
sourced uses today; a calm subscribe line and a 13 s end-screen tail; captions instead of burnt-in subtitles).
Versions 1-3 are untouched: `episodes/I024_script.md`, `episodes/I024_apollo_1202.py`, `episodes/I024_youtube.md`
and Log rows 16, 43 and 44 (see `episodes/I024_release.md`).

Scene files: `episodes/I024_apollo_1202_v4.py` (scenes `Alarm1202V4`, `Alarm1202V4Thumb`, `Alarm1202V4ThumbB`) and
`episodes/I024_launch.py` (`Alarm1202Reel`, `Alarm1202ReelCover`, `Alarm1202ReelSafeCheck`). Voice speed 0.93, no
per-line overrides.

## Result (final render, 2026-12-19)

Episode 13:12 (77 narration lines, 1,868 words; narration check 77 of 77 in order; paced 144 WPM; cue drift median
142 ms, worst 595 ms; last line ends at 12:59, then a 13.1 s end-screen tail). Short / Reel 0:33 (5 lines, 79 words;
5 of 5; paced 148 WPM). The SERVICER line starts at 2:33. Outro: the standard line "If this breakdown earned a like,
subscribe for more engineering stories from first principles." (NIGHTLY.md step 4, 2026-12-19).

## Shape (SCRIPT_STYLE.md arc)

1. **Cold open (0:00-0:45):** a computer landing a spacecraft flashes 1202 on the crew's display at about 0:09; the
   question (trust it or abort?) comes before the date, the place or the people. Then Apollo 11, the transcript, and
   Houston's "go" 27 seconds later.
2. **Naive attempt:** first come, first served, in a toy office with one clerk and ten minutes a round; a surprise
   visitor pushes guidance out of time (computed in the scene file).
3. **Toy-model warm-up:** the same four jobs (guidance 3, steering 2, engine 2, display 2: one minute spare) solved
   step by step under Laning's priorities; only the display waits. Core sets as eight chairs in the waiting room.
   The same four jobs are the Try it yourself code and its plotted output.
4. **Turning point:** the real two-second round, the margin (over 15 %, about 13 %, 10 % or less), the thief (cycle
   stealing, the rendezvous radar, 800 Hz in frequency but not in step), the pile-up of SERVICER copies, the 1202, the
   software restart and what it costs (the display disappears), and Garman's rule for when to abort.
5. **Callback:** the landing, the hunt for the cause, Mars Pathfinder and car control units today, the three ideas
   that saved the landing, Try it yourself, and a close on the opening display, now quiet; then one calm subscribe
   line and the end-screen tail.

## Review fixes carried over from v3 (owner's 2026-12-07 review), re-checked in v4

- **The pause before SERVICER (v2 at about 3:03):** the name has its own sentence, "The biggest job in that loop has a
  name. SERVICER." The synthesised clip has a 0.44 s silence before "SERVICER" (measured; the Style Notes ask for at
  least 0.3 s).
- **"The angle electronics saw" (v2 at about 6:51):** said plainly as "Two devices measured which way its antenna was
  pointing" and "The devices measuring the antenna's angles mistook that mismatch for movement."
- **The jump into the sensors chapter (v2 at about 5:42):** "To catch the thief, we first need to know how a computer
  feels the world."

## The 15 % / 13 % / 13.36 % reconciliation (two different quantities, said in this order)

- **Spare time (Eyles):** over 15 % early in the descent, then about 13 %, and 10 % or less with the extra display
  (Verb 16 Noun 68) running. Narrated as "over fifteen percent early on, then about thirteen. With one extra display
  running, it was ten percent or less." On screen with "spare time, per Don Eyles".
- **Time stolen by the radar counters:** 2 angles x 6,400 pulses a second x 11.72 microseconds = 0.150 s of every
  second, the ceiling at the maximum counting rate (our arithmetic, asserted in the scene file; the narration rounds the
  memory cycle to "about twelve millionths of a second", which still gives about fifteen). Eyles's team's working
  figure at the time was 13 %; Grumman's post-flight tests found at most 13.36 %. Narrated as "At the very top rate,
  that's fifteen percent of every second, gone. That's the ceiling. Eyles's team, working it out at the time, used
  thirteen percent, and tests by Grumman afterwards found at most just over thirteen." The screen shows all three
  figures with their sources, then "Ten percent spare. About thirteen percent stolen."
- The narration never says why the measured figure is below the ceiling (the sources don't), only that 15 % is the
  ceiling.

## Narration (episode)

1. A computer is landing a spacecraft on the Moon. Five minutes into the descent, it flashes a warning on the crew's display.
2. Its code is 1202. The crew doesn't know what it means.
3. Should they trust a computer that says it's overloaded, or abort the landing?
4. This is Apollo 11, on the twentieth of July, 1969. Neil Armstrong and Buzz Aldrin are in the lunar module, Eagle, and Armstrong's voice reaches Houston.
5. Armstrong asks Houston for a reading on the alarm. Twenty-seven seconds later, the answer comes back. We're go on that alarm.
6. To see why go was right, we need two stories. One is about two young engineers on the ground. The other is about how a small computer decides what to do next.
7. In Mission Control, the call belongs to the guidance officer, Steve Bales, who's twenty-six.
8. In a back room, his computer specialist, Jack Garman, is listening in. Garman is twenty-four.
9. Fifteen days earlier, they'd been in exactly this spot, in a practice landing. The training team slipped an alarm into the run, a 1201.
10. Bales didn't know what it meant, so to be safe, he called an abort. It was the wrong call. The alarm wasn't dangerous, and a good landing was thrown away.
11. Flight director Gene Kranz had them go through every alarm the computer could raise. Garman wrote the list by hand, with what to do for each one.
12. So now, as 1202 comes down from the Moon, Garman checks his list. Executive overflow. If it doesn't recur too often, we're fine.
13. Bales makes the call. We're go on that, Flight.
14. But what is an executive overflow? And why was it safe to carry on?
15. Start with the job. Eagle is falling towards the Moon and moving sideways very fast. One engine has to take away almost all of that speed, on fuel that lasts only minutes.
16. That's far too much arithmetic to do by hand, so the computer runs a loop, all the way down.
17. Every two seconds, it measures how the spacecraft has been pushed. It works out where they are and how fast they're going. Then it decides how to point the engine and how hard to fire it.
18. The software was written at M.I.T., by a team under the direction of Margaret Hamilton. The biggest job in that loop has a name. SERVICER.
19. Now the machine itself. The Apollo Guidance Computer has one processor, so it can only do one thing at a time. One trip to its memory takes about twelve millionths of a second.
20. That's roughly forty thousand additions a second. And it has just two thousand and forty-eight words of memory it can write to.
21. So how does one processor share its time between many jobs, without losing the one that matters most?
22. Picture an office with one clerk, and a waiting room. Every job is a visitor, and the clerk can only see one visitor at a time.
23. Let's make it small. Each round, the clerk has ten minutes. Guidance needs three minutes, steering two, the engine two, and the display two. That leaves one minute spare.
24. The simplest rule is first come, first served. It's fair. Now add one surprise visitor who needs two minutes.
25. If the display and the surprise happen to arrive first, everyone else gets pushed back. And the job that steers the spacecraft runs out of time.
26. In the early days at M.I.T., Hal Laning wrote a better rule for this computer. Every job carries a priority, and the clerk always sees the most important visitor who's waiting.
27. Run the same round again. Guidance goes first, then steering and the engine, then the surprise. Under too much load, it's the least important job, the display, that waits.
28. If a more important visitor walks in, the clerk sets the current job aside for later. But setting a job aside needs memory, to note where it stopped and the numbers it was using.
29. Each waiting job gets a small block for those notes, called a core set. With so little memory, there are only eight of them. Eight chairs in the waiting room.
30. Heavier jobs also need a bigger scratch area, and there are only five of those. If every chair is taken when a new job arrives, the computer can't even begin it.
31. That's an executive overflow. With no core set free, the alarm is 1202. With no scratch area free, it's 1201.
32. So the whole landing comes down to one thing. Each two-second loop has to finish inside its two seconds.
33. Here's one real round of two seconds. SERVICER takes the biggest share, the smaller jobs take most of the rest, and a sliver is spare.
34. Don Eyles, one of the young programmers who wrote that software, puts the spare time at over fifteen percent early on, then about thirteen. With one extra display running, it was ten percent or less.
35. Ten percent. That's the whole safety margin. And something was about to steal it.
36. To catch the thief, we first need to know how a computer feels the world. Many sensors don't send numbers. They send pulses, one for each tiny step that the thing they're watching moves.
37. The hardware counts these pulses for the software. Each pulse makes the computer pause between two instructions, add one to a counter, and carry on. The programs just get a little less time.
38. Engineers call this cycle stealing. Each count costs one trip to memory, about twelve millionths of a second.
39. Now meet the suspect, the rendezvous radar. It was meant for the trip back up, but during the landing it was left switched on, ready in case of an abort.
40. Two devices measured which way its antenna was pointing, and they reported to the computer in exactly these pulses.
41. The radar electronics and the computer both ran on eight hundred hertz power. The design document said the two supplies had to match in frequency. It didn't say they also had to be in step.
42. On Apollo 11, they were out of step. The devices measuring the antenna's angles mistook that mismatch for movement. To them, the antenna never stopped moving.
43. So they sent pulses nearly all the time, at their top rate. That's six thousand four hundred a second, for each angle.
44. Let's add it up. Two angles, each sending six thousand four hundred pulses a second, and each pulse costing twelve millionths of a second. At the very top rate, that's fifteen percent of every second, gone.
45. That's the ceiling. Eyles's team, working it out at the time, used thirteen percent, and tests by Grumman afterwards found at most just over thirteen.
46. Ten percent spare. About thirteen percent stolen. The loop no longer fits in its two seconds.
47. Watch what happens. SERVICER starts, but the stolen time pushes it past the end of its two seconds.
48. Right on time, the next round starts a fresh copy of SERVICER. The old copy is still running and still holding its chair, so the new copy takes another.
49. Every round, the shortfall grows, and another unfinished copy takes another chair. Then a new job arrives, and there's nowhere to put it.
50. Every chair is full. That's an executive overflow, and the alarm is 1202.
51. Here's the clever part. The computer doesn't freeze, and it doesn't give up. It restarts its own software.
52. A restart empties the whole waiting room. Then it brings back only the jobs that were marked as vital, and just the newest copy of each, from the last checkpoint it saved.
53. Navigation and guidance come straight back. Anything not marked vital simply disappears. On Apollo 11, one of those was the display Aldrin had been watching.
54. The stale copies are gone, the load drops, and the landing carries on. In its own way, the alarm was the computer saying, I'm overloaded, so I've dropped the least important work.
55. That's why Garman's rule made sense. A 1202 now and then means the computer is shedding load and keeping its priorities. Only if the alarms came constantly, or the guidance numbers went wrong, would it be time to abort.
56. Back on board, Aldrin spots a pattern. The alarm seems to come up whenever the extra display is running.
57. Four more alarms follow, and one of them is a 1201. Duke answers within seconds. Same type, we're go.
58. Each time, the computer restarts, drops what it can spare, and carries on.
59. Then a new problem. The spot the computer is steering them to is a crater, surrounded by boulders. Armstrong takes over part of the control and flies on, looking for a smooth place to land.
60. The fuel is running down. Houston calls sixty seconds, the time left before they must land or abort. Then thirty.
61. Contact light. Houston, Tranquility Base here. The Eagle has landed.
62. At M.I.T., George Silver worked out that something was stealing the computer's time. He remembered it happening before, in a test of an earlier lunar module.
63. The warning reached Houston less than an hour before Eagle lifted off. For the climb back up, the radar switch was set the other way.
64. It had been seen in testing and written down, but never fixed. Later flights got software that zeroed the radar counters when they weren't needed.
65. Twenty-eight years later, the same kind of problem turned up on Mars. In July 1997, a few days after landing, the Pathfinder lander began resetting itself.
66. Its computer also ran jobs by priority. A low-priority weather job was holding something that a top-priority job needed, while a middle job kept running.
67. The top job missed its deadline, and a watchdog reset the whole computer. Engineers call it priority inversion.
68. At JPL, engineers reproduced it on a copy of the lander and fixed it from Earth with a small patch. After that, the resets stopped.
69. Closer to home, the computers inside a car often follow the same plan. A widely used standard for car control units, AUTOSAR, always runs the most important task that's ready.
70. So what saved Apollo 11 wasn't luck. It was priorities, restarts that kept the vital work, and people who had practised enough to know which alarms mattered.
71. Try it yourself. You can rebuild Laning's idea in about a dozen lines of Python. Make four jobs, each with a priority, a cost, and a flag for whether it's vital.
72. Give the computer ten units of time each round, and serve the most important job first. Then add a thief that takes thirteen percent, and call it a 1202 whenever more than eight jobs are waiting.
73. On a 1202, restart, and keep only the vital jobs. Plot the queue, and you'll see guidance run every single round, while the display never gets a turn.
74. Then take the restart away, and watch what breaks.
75. Five times on the way down, the computer had more work than it could handle. Each time, it let go of what could wait, and kept flying the landing.
76. And in Houston, the people listening knew which alarms mattered, because fifteen days earlier, they'd got one wrong in practice.
77. If this breakdown earned a like, subscribe for more engineering stories from first principles.

## Short

The 9:16 Short / Reel master is `Alarm1202Reel` in `episodes/I024_launch.py` (kit/shorts.py safe area, safe-zone captions, end card; 20-35 s rule), with its cover `Alarm1202ReelCover` and the safe-zone check `Alarm1202ReelSafeCheck`. Every line is one already checked for the episode.

1. Five minutes from the Moon, Apollo 11's computer flashes a warning. Its code is 1202.
2. It had about ten percent of its time to spare. A radar, left on just in case, was stealing about thirteen percent.
3. Unfinished jobs piled up until there was nowhere to put the next one.
4. In Houston, a twenty-six-year-old had seconds to decide. Abort, or trust a computer that says it's overloaded?
5. Find out what they decided. The full story is on the channel.

## Numbers and how they were checked (asserted at render time in the scene file)

- Memory cycle 11.72 us (Wikipedia; Eyles gives 11.7), narrated "about twelve millionths of a second"; an add is two
  memory cycles (Eyles), about 42,700 additions a second, narrated "roughly forty thousand".
- 2,048 words of erasable memory (Wikipedia). 8 core sets, 5 VAC areas (Eyles; Adler's ALSJ note says 7 core sets: the
  screen says "per Eyles; one account says seven").
- ALSJ transcript times: PDI 102:33:07, first alarm 102:38:26 (5 min 19 s in: "five minutes into the descent"),
  "We're go on that alarm" 102:38:53 (27 s), Aldrin's 16/68 remark 102:39:14, 1201 at 102:42:19 and Duke's "Same type.
  We're go" 102:42:25, "60 seconds" 102:45:02, "30 seconds" 102:45:31, contact light 102:45:40, "The Eagle has
  landed" 102:45:58. Five alarms in all: 1202, 1202, 1201, 1202, 1202 (Eyles, collectSPACE).
- Fuel at touchdown (on screen only): about 45 s, including about 20 s needed for an abort (ALSJ post-flight note).
- Toy world (our own toy, not Apollo code, labelled): ten minutes a round; guidance 3, steering 2, engine 2, display 2,
  one minute spare. First come, first served with the surprise (2 min) arriving second: guidance runs out of time.
  Priorities: only the display waits. The Try it yourself code on screen is `toy_run()`; its plotted output is exact:
  no thief, nothing waits; with the 13 % thief a 1202 at rounds 8, 17, 26 and 35 and guidance never misses a round;
  with no restart the pile grows to 40.
- 1997 - 1969 = 28 ("Twenty-eight years later").

## On-screen labels and hedges

- The lunar module, display-keyboard, consoles, radar dish, crater and boulders, descent path, the two-second bar's
  proportions, the pile-up ("other jobs holding four chairs: schematic, not to scale"), the Pathfinder lanes
  ("schematic") and the car ("illustration") are schematic blueprints.
- Silhouettes of Bales, Garman, Silver and the clerk are stylised, not likenesses.
- Garman's list on screen is "our reconstruction, not his sheet". His rule is quoted from collectSPACE ("if it doesn't
  reoccur too often, we're fine"); the narration says "recur".
- Who ordered the alarm review: Monash Lens and collectSPACE name Kranz; the narration names Kranz for the review and
  Garman for the list.
- The training team's supervisor (Dick Koos) is not named in v4: the pronunciation of his name is still unconfirmed.
- Cause: the narration follows Eyles (the interface document asked for the same frequency, not for the supplies to be
  in step).
- "One processor": each AGC is a single processor (two AGCs flew, one in each spacecraft).
- Hamilton: Wikipedia, "a team under the direction of Margaret Hamilton".
- Restart: rebuilds only restart-protected jobs, newest copy of each, from its last waypoint; unprotected jobs (the
  16/68 monitor among them) vanish (Eyles). "Navigation and guidance come straight back."
- Pathfinder (new in v4): a few days after the 4 July 1997 landing, total system resets; VxWorks preemptive priority
  scheduling; the high-priority bus task blocked on a mutex held by the low-priority meteorological task while a
  medium-priority task ran; the watchdog reset the computer; reproduced on the replica at JPL; fixed by uploading a short
  patch that turned on priority inheritance; "No more system resets occurred" (Jones, RISKS 19.49, after Wilner's
  RTSS 1997 keynote; Reeves, JPL, 15 December 1997).
- Cars (new in v4): fixed-priority preemptive scheduling is the scheduling used in OSEK/AUTOSAR operating systems and the
  de facto standard in industry (Becker et al., Malardalen University and TU Eindhoven); narrated as "A widely used
  standard for car control units, AUTOSAR, always runs the most important task that's ready". Task names on screen are
  generic ("task A/B/C").
- Left out as unconfirmed or disputed: the exact SERVICER share of the two seconds (drawn schematically), restart
  duration, numeric job priorities, Koos's own pronunciation, why the measured theft was below the 15 % ceiling.

## Sources

- D. Eyles, "Tales from the Lunar Module Guidance Computer" (AAS 04-064, 2004): https://www.doneyles.com/LM/Tales.html
  (also https://klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004_z.htm)
- The First Lunar Landing, Apollo Lunar Surface Journal (transcript and commentary): https://www.apollojournals.org/alsj/a11/a11.landing.html
- P. Adler, Apollo 11 Program Alarms, ALSJ: https://www.nasa.gov/wp-content/uploads/static/history//alsj/a11/a11.1201-pa.html
- Apollo Guidance Computer, Wikipedia: https://en.wikipedia.org/wiki/Apollo_Guidance_Computer
- Apollo Expeditions to the Moon (NASA SP-350), ch. 11.4: https://www.nasa.gov/wp-content/uploads/static/history/SP-350/ch-11-4.html
- R. Pearlman, Jack Garman obituary, collectSPACE (2016): https://www.collectspace.com/news/news-092016b-obituary-jack-garman-apollo11.html
- Space.com, "Apollo 11's Momentous Landing Came Down to One Tough Call" (2019): https://www.space.com/apollo-11-guidance-officer-remembers-moon-landing-drama.html
- J. Lattanzio, "Koos control", Monash Lens (2019): https://lens.monash.edu/@science/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible
- M. Hersch, "Troubleshooting 101 (1201 actually, and 1202 too)", Air & Space / Smithsonian: https://www.smithsonianmag.com/air-space-magazine/troubleshooting-101-1201-actually-and-1202-too-111339271/
- M. Jones, "What really happened on Mars Rover Pathfinder" (RISKS Digest 19.49, 1997): https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html
- G. E. Reeves (JPL), "What really happened on Mars?" (1997): https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder2.html
- M. Becker, N. Khalilzad, R. J. Bril, T. Nolte, "Extended support for limited preemption fixed priority scheduling for OSEK/AUTOSAR-compliant operating systems" (TU Eindhoven research portal): https://research.tue.nl/en/publications/extended-support-for-limited-preemption-fixed-priority-scheduling/
- D. A. Mindell, Digital Apollo (MIT Press, 2008), credited for the story; not consulted directly.
