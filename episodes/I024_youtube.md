# I024 1202: The Alarm on the Way to the Moon: YouTube details (version 3)

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261207-v3/I024_apollo_1202_v3.mp4
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261207-v2-extras/I024_thumb_v2.png
Length 12:52 · 1920×1080, 30 fps · loudness −16 LUFS · narration check: passed, 80 of 80 lines
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I024-20261207-v2-extras/I024_short.mp4 (0:39 · 1080×1920 · narration check: passed, 6 of 6 lines)

## Title (76 characters, the limit is 100)

The 1202 Alarm: How Apollo 11's Overloaded Computer Still Landed on the Moon

Shorter options:
- The 1202 Alarm: Why Houston Said "Go"
- Apollo 11's 1202 Alarm, Explained From Scratch

## Description (copy everything between the lines)

---
On 20 July 1969, five minutes into the descent to the Moon, a warning light came on in the lunar module Eagle and Neil Armstrong called down to Houston: "Program alarm. It's a 1202." Then he asked Houston for a reading on it. In Mission Control the decision fell to the guidance officer, Steve Bales, who was 26, and his computer specialist Jack Garman, 24. Fifteen days earlier, in a practice landing, Bales had aborted on an alarm he did not recognise, and it had been the wrong call. This time, 27 seconds after the alarm, Houston told Eagle: "We're go on that alarm."

This video follows that story through the computer itself, built up from first principles: the two-second loop that flew the landing, why a computer with one processor and 2,048 words of working memory has to share its time, Hal Laning's rule of always running the most important job, the eight "core sets" that act as a waiting room, and the thin margin of spare time. It shows how a radar left on for a possible abort stole computer time through cycle-stealing counters (2 × 6,400 pulses a second × 11.7 microseconds is about 15 percent), why unfinished copies of the guidance job piled up until there was no room for the next one, and how a software restart kept the vital work and dropped the rest. It also covers the rest of the landing, the boulder field, the fuel calls, and how George Silver and the M.I.T. team found the cause before Eagle lifted off.

Try it yourself: write a tiny priority scheduler in Python. Give four jobs a priority, a cost and a flag for whether they are vital. Each cycle, add every job to a queue, sort it so the most important job comes first, and do jobs until ten units of time run out. Then let a "thief" take 13 percent of the time, call it a 1202 whenever more than eight jobs are waiting, and restart by keeping only the vital jobs. Plot the queue: guidance runs every cycle while the display never gets a turn. Then make the display vital, or remove the restart, and see what breaks.

Story after David A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008). Sources: Don Eyles, "Tales from the Lunar Module Guidance Computer" (2004); Apollo Lunar Surface Journal, "The First Lunar Landing" and "Apollo 11 Program Alarms"; Wikipedia, "Apollo Guidance Computer"; NASA SP-350, Apollo Expeditions to the Moon (1975); collectSPACE, Jack Garman obituary (2016); Space.com, "Apollo 11's Momentous Landing Came Down to One Tough Call" (2019); Monash Lens, "Koos control" (2019); Air & Space / Smithsonian, "Troubleshooting 101 (1201 actually, and 1202 too)".

The spacecraft, consoles, radar, the two-second bar and the pile-up of jobs are schematic drawings, Garman's list is a reconstruction, the Python is our own toy rather than Apollo code, and the silhouettes are stylised, not likenesses.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#apollo11 #computerscience #spacehistory #engineering
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 The 1202 alarm
0:55 Mission Control and the practice landing
2:12 The job: a two-second loop
3:07 The machine
3:47 Sharing one processor: Laning's priorities
4:27 Core sets: eight chairs in a waiting room
5:08 The two-second budget
5:44 The thief: cycle-stealing counters
6:18 The rendezvous radar and its 800 Hz power
7:39 The pile-up
8:11 The restart, and why "go" was right
9:11 Back to Eagle: 16/68 and the 1201
9:43 Boulders, fuel and touchdown
10:29 Finding the thief
11:12 What saved the landing
11:45 Try it yourself
12:36 Ending

## Source links (for your records or a pinned comment; not in the description)

- https://www.doneyles.com/LM/Tales.html
- https://www.apollojournals.org/alsj/a11/a11.landing.html
- https://www.nasa.gov/wp-content/uploads/static/history//alsj/a11/a11.1201-pa.html
- https://en.wikipedia.org/wiki/Apollo_Guidance_Computer
- https://www.nasa.gov/wp-content/uploads/static/history/SP-350/ch-11-4.html
- https://www.collectspace.com/news/news-092016b-obituary-jack-garman-apollo11.html
- https://www.space.com/apollo-11-guidance-officer-remembers-moon-landing-drama.html
- https://lens.monash.edu/@science/2019/07/17/1375837/koos-control-the-man-who-made-the-apollo-11-moon-landing-possible
- https://www.smithsonianmag.com/air-space-magazine/troubleshooting-101-1201-actually-and-1202-too-111339271/

## Tags (372 characters, the limit is 500)

Apollo 11, 1202 alarm, 1201 alarm, Apollo Guidance Computer, AGC, Steve Bales, Jack Garman, Hal Laning, Margaret Hamilton, Don Eyles, priority scheduling, real-time systems, operating system, executive overflow, core sets, cycle stealing, rendezvous radar, moon landing, Eagle has landed, space history, computer science explained, engineering story, Digital Apollo, Manim

## Settings

- Category: Education
- Language: English (video and title/description)
- Made for kids: No
- Altered or synthetic content: Yes. The narration is a synthetic voice (Kokoro) and the pictures are drawn
  animations, not real footage; nothing depicts real people realistically.
- Playlist: Engineering
- End screen: link the next engineering episode (for example I043, Feynman's ice water test), plus subscribe.

## Pinned comment

Try the Python challenge from the end of the video: with the "thief" at 13 percent, how many cycles pass between
1202 alarms? Now find the smallest thief that causes any alarm at all. Reply with your numbers.

## Short

Title (50 characters, the limit is 60): Apollo 11's computer said 1202. Abort or trust it?

Description:

---
Five minutes from the Moon, Apollo 11's computer flashed an alarm the crew had to ask Houston about, because a radar was quietly stealing its time. In Houston, a 26-year-old had seconds to decide: abort, or trust it? The full story is in "The 1202 Alarm: How Apollo 11's Overloaded Computer Still Landed on the Moon" on the channel.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#apollo11 #computerscience #spacehistory #shorts
---

Related video: the full episode (upload it first, then set it as the Short's related video).

Pinned comment: What would you have called: abort, or go? The answer, and why it was right, is in the full video.

Instagram Reel caption: Five minutes from the Moon, Apollo 11's computer flashed "1202". A radar was stealing its time,
and a 26-year-old in Houston had seconds to decide: abort, or trust it? Full story on our YouTube channel, Ideas,
Figured Out. #apollo11 #computerscience #spacehistory #engineering
