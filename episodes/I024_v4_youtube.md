# I024 1202: The Alarm on the Way to the Moon (v4, dark mode): YouTube details

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261219-v4-launch/I024_apollo_1202_v4.mp4 · Thumbnail A/B: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261219-v4-launch/I024_thumb.png and https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261219-v4-launch/I024_thumb_b.png · Captions: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261219-v4-launch/I024_captions.srt · Short: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261219-v4-launch/I024_short.mp4 (cover I024_short_cover.png, captions burnt in for Reels)
Length 13:12 (last 13 s: end-screen hold) · 1920x1080, 30 fps · -16 LUFS, music bed "default" at -46 LUFS · narration check 77 of 77, 144 WPM · Short 0:33, 1080x1920, 5 of 5, 148 WPM

Upload only v4. Versions 1-3 (video/I024-20261120, video/I024-20261207-v2 and -v3, details in episodes/I024_youtube.md) are left as they were; see episodes/I024_release.md. Companion toy: docs/toys/I024_scheduler/index.html, live at the Companion link once GitHub Pages serves main /docs (steps in docs/toys/README.md); until then leave that line out.

## Title

See episodes/I024_titles.md. Recommended: Apollo 11's Computer Was Overloaded 5 Times on the Way Down. They Still Landed

## Description (copy everything between the lines)

---
Five minutes into the descent to the Moon, on 20 July 1969, the computer flying the lunar module Eagle flashed a code on the crew's display: 1202. Neil Armstrong called down to Houston for a reading on it. In Mission Control the decision belonged to the guidance officer, Steve Bales, who was 26, and his computer specialist Jack Garman, 24. Fifteen days earlier, in a practice landing, Bales had aborted on an alarm he did not recognise, and it had been the wrong call. This time, 27 seconds after the alarm, Houston told Eagle to keep going.

This video follows that story through the computer itself, built up from first principles with one small toy world: a clerk with ten minutes a round, first come, first served against Hal Laning's rule of always serving the most important job, and the eight "core sets" that act as chairs in a waiting room. It then shows the real two-second guidance loop and its thin margin of spare time, how a radar left on in case of an abort stole computer time through cycle-stealing counters (2 × 6,400 pulses a second × 11.7 microseconds is a 15 percent ceiling; Don Eyles's team worked with 13 percent and Grumman's tests found at most 13.36 percent), why unfinished copies of the guidance job piled up until there was no chair for the next one, and how a software restart kept the vital work and dropped the rest. It also covers the rest of the landing, how George Silver and the M.I.T. team found the cause before Eagle lifted off, the same kind of overload on Mars Pathfinder in 1997, and the priority scheduling inside car control units today.

Try it yourself: write a tiny priority scheduler in Python. Give four jobs a priority, a cost and a flag for whether they are vital: guidance costs three units, steering two, the engine two and the display two. Each round, add every job to a queue, sort it so the most important job comes first, and do jobs until ten units of time run out. Then let a thief take 13 percent of the time, call it a 1202 whenever more than eight jobs are waiting, and restart by keeping only the vital jobs. Plot the queue: guidance runs every round while the display never gets a turn, and an alarm comes every ninth round. Then take the restart away, or make the display vital, and see what breaks.

Companion: https://sony-alias.github.io/science-stories-studio/toys/I024_scheduler/

Story after David A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008). Sources: Don Eyles, "Tales from the Lunar Module Guidance Computer" (2004); Apollo Lunar Surface Journal, "The First Lunar Landing" and "Apollo 11 Program Alarms"; Wikipedia, "Apollo Guidance Computer"; NASA SP-350, Apollo Expeditions to the Moon (1975); collectSPACE, Jack Garman obituary (2016); Space.com, "Apollo 11's Momentous Landing Came Down to One Tough Call" (2019); Monash Lens, "Koos control" (2019); Air & Space / Smithsonian, "Troubleshooting 101 (1201 actually, and 1202 too)"; Mike Jones, "What really happened on Mars Rover Pathfinder", RISKS Digest (1997); Glenn Reeves, JPL, "What really happened on Mars?" (1997); Becker, Khalilzad, Bril and Nolte, "Extended support for limited preemption fixed priority scheduling for OSEK/AUTOSAR-compliant operating systems".

Credits: Steve Bales, Jack Garman, Gene Kranz, Charlie Duke, Neil Armstrong and Buzz Aldrin; Margaret Hamilton's team, Hal Laning, Don Eyles and George Silver at M.I.T.; Grumman; NASA; JPL's Mars Pathfinder team; the AUTOSAR partnership.

The spacecraft, display-keyboard, consoles, radar, two-second bar, pile-up of jobs, Pathfinder timeline and car are schematic drawings, the clerk's office and the Python are our own toy rather than Apollo code, Garman's list is a reconstruction, and the silhouettes are stylised, not likenesses.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#apollo11 #computerscience #spacehistory #engineering
---

## Chapters

0:00 The 1202 alarm
0:54 Mission Control: Bales and Garman
1:08 The practice landing that went wrong
1:40 "Executive overflow. We're go."
2:01 The job: a two-second loop
2:43 The machine: one processor
3:13 One clerk, ten minutes a round
3:34 First come, first served
3:53 Laning's priorities
4:18 Core sets: eight chairs
5:11 The two-second budget
5:42 Catching the thief: cycle stealing
6:17 The rendezvous radar
6:37 In frequency, but not in step
7:10 15% ceiling, 13% stolen
7:43 The pile-up
8:19 The software restart
9:03 Why "go" was right
9:19 Back to Eagle
9:42 Boulders, fuel and touchdown
10:10 Finding the thief
10:41 Mars Pathfinder, 1997
11:26 Car control units today
11:51 Try it yourself
12:34 The display, quiet again

## Source links

- https://www.doneyles.com/LM/Tales.html
- https://www.apollojournals.org/alsj/a11/a11.landing.html
- https://www.nasa.gov/wp-content/uploads/static/history//alsj/a11/a11.1201-pa.html
- https://en.wikipedia.org/wiki/Apollo_Guidance_Computer
- https://www.nasa.gov/wp-content/uploads/static/history/SP-350/ch-11-4.html
- https://www.collectspace.com/news/news-092016b-obituary-jack-garman-apollo11.html
- https://www.space.com/apollo-11-guidance-officer-remembers-moon-landing-drama.html
- https://lens.monash.edu/@science/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible
- https://www.smithsonianmag.com/air-space-magazine/troubleshooting-101-1201-actually-and-1202-too-111339271/
- https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html
- https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder2.html
- https://research.tue.nl/en/publications/extended-support-for-limited-preemption-fixed-priority-scheduling/

## Tags

Apollo 11, 1202 alarm, 1201 alarm, Apollo Guidance Computer, Apollo 11 landing, Steve Bales, Jack Garman, Margaret Hamilton, Hal Laning, Don Eyles, executive overflow, priority scheduling, real-time systems, cycle stealing, rendezvous radar, software restart, core sets, Mars Pathfinder, priority inversion, AUTOSAR, how computers multitask, history of computing, space history, engineering explained, Python simulation, science story, Manim

## Settings

- Category: Education · Language: English (caption language English) · Audience: not made for kids · Licence: Standard YouTube Licence
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something (the crew's and controllers' words are shown as attributed transcript quotations), and the visuals are animations, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Captions: no burnt-in subtitles on the episode. Upload I024_captions.srt under Subtitles → Upload file → With timing.
- Playlist: Engineering (Digital Apollo stories; I025 "Who Flies the Spacecraft?" is queued from the same book).
- End screen: the last 13 s are a quiet hold with the landed lunar module parked in the left third. Place the Subscribe element and one related video in the empty right two-thirds; suggested: I013, Claude Shannon's maze-solving mouse (another machine that had to decide what to do next). No spoken teaser (Style Notes).
- Thumbnails: A (I024_thumb.png, "Abort or Trust It?") and B (I024_thumb_b.png, "27 Seconds to Decide"); the hook is the only variable. Upload A first with the recommended title (episodes/I024_titles.md); use Test & Compare if available, or swap to B after 48 hours if A's click-through rate is under the channel median, and note the result in the Log.

## Pinned comment

Run the scheduler from the video yourself: https://sony-alias.github.io/science-stories-studio/toys/I024_scheduler/ (or the dozen lines of Python in the video). Four jobs, ten units a round, a thief taking 13 percent: guidance never misses a round and a 1202 comes every ninth round. Now mark the display as vital. How often does the alarm come, and why would that have been a reason to abort?

## Short

Upload the full video first, then the Short, so the Short can link to it. The same file (out/I024_short.mp4, 1080x1920, 0:33) is the Reel master; its captions are burnt in inside the safe area, and I024_short_captions.srt is there for YouTube if wanted. Cover / custom thumbnail: I024_short_cover.png.

### YouTube Shorts

Title (55 characters): Apollo 11's Computer Flashed 1202. Abort or Keep Going?

Description (copy everything between the lines)

---
Five minutes from the Moon, Apollo 11's computer flashed a 1202: more work than it could handle, with a radar quietly stealing about thirteen percent of its time. In Houston, a twenty-six-year-old had seconds to decide whether to abort or trust it. The full story is in "Apollo 11's Computer Was Overloaded 5 Times on the Way Down. They Still Landed" on the channel.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#apollo11 #computerscience #spacehistory #shorts
---

Related video: the full video (upload it first). Category Education · not made for kids · same altered-content answer as the full video. Thumbnail: upload I024_short_cover.png where the app offers it, otherwise pick the opening frame (headline and display).

Pinned comment: It had about ten percent of its time to spare, and a radar was taking about thirteen. Would you have said abort, or go? The full story is on the channel.

### Instagram Reel

Caption: Five minutes from the Moon, Apollo 11's computer flashed an alarm: 1202, more work than it could handle. A radar left on just in case was stealing about 13% of its time. In Houston, a 26-year-old had seconds to choose: abort, or trust the computer? Full story on YouTube: Ideas, Figured Out.
Cover: I024_short_cover.png
Hashtags: #apollo11 #moonlanding #computerscience #engineering #spacehistory #stemeducation
