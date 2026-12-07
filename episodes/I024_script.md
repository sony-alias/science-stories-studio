# I024 1202: The Alarm on the Way to the Moon (version 3)

Story after David A. Mindell, *Digital Apollo: Human and Machine in Spaceflight* (MIT Press, 2008), credited for
the story; the book was not consulted directly. Facts checked against the sources listed at the end.

Version 3 (2026-12-07): narration fixes after the owner's review of version 2 ("loop SERVICER" given its own sentence, a bridge line into the sensors chapter, "the angle electronics saw" reworded). Version 2, rebuilt after the owner's review (2026-12-07): the 3:43 first draft explained too quickly. This version
builds the idea from first principles: what the landing computer had to do every two seconds, why one processor
must share its time, first-come-first-served versus Laning's priorities, core sets as a waiting room of eight
chairs, the two-second budget and its margin, cycle-stealing counters, the radar's 800 Hz phase mismatch and the
arithmetic of the theft, the pile-up of unfinished SERVICER copies, the restart, and why "go" was right; then the
rest of the landing, the hunt for the cause, and a Python toy whose real output is plotted.

Scene file: `episodes/I024_apollo_1202.py` (scenes `Alarm1202`, `Alarm1202Short`, `Alarm1202Thumb`).
Narration voice speed 0.9 (as in I043 v2).

## Narration (episode)

1. Science Stories. 1202: the alarm on the way to the Moon.
2. The twentieth of July, 1969. Neil Armstrong and Buzz Aldrin are five minutes into their descent to the surface of the Moon, in the lunar module, Eagle.
3. Then a warning light comes on, and Armstrong's voice reaches Houston. Program alarm. It's a 1202.
4. Armstrong asks Aldrin what it is. Then he asks Houston: give us a reading on the 1202 program alarm.
5. The computer that is flying them down has just said, in its own way, that it is overloaded. Should they keep going, and trust it? Or abort, and give up the landing?
6. Twenty-seven seconds later, Houston answers. To see why that answer was right, we need two stories. One about two young engineers, and one about how a tiny computer decides what to do next.
7. In Mission Control, the call belongs to the guidance officer, Steve Bales. He is twenty-six years old.
8. Behind him, in a back room, his computer specialist Jack Garman listens on the same voice loop. Garman is twenty-four.
9. Fifteen days earlier, on the fifth of July, they had been in exactly this spot, in a practice landing.
10. The simulation supervisor, Dick Koos, slipped a computer alarm into the run: a 1201. Bales did not know what it meant. So, to be safe, he called an abort.
11. It was the wrong call. The alarm was not dangerous, and a good landing had been thrown away.
12. Flight director Gene Kranz had them go through every alarm the computer could raise. Garman wrote the list by hand, with what to do for each.
13. So now, as 1202 comes down from the Moon, Garman checks his list. Executive overflow. If it doesn't recur too often, we're fine.
14. Bales calls it: we're go on that, Flight. And Charlie Duke, the capsule communicator, tells Eagle: we're go on that alarm.
15. But what is an executive overflow? Why would a computer overflow on the way to the Moon? And why was it safe to carry on?
16. Start with the job itself. Eagle is falling towards the Moon, and moving sideways very fast. One engine, pushing against the motion, has to take away almost all of that speed, and set them down gently, on fuel that will last only minutes.
17. That is far too much arithmetic for a pilot to do in his head. So the computer runs a loop.
18. Every two seconds, it measures how the spacecraft has been pushed, works out where they are and how fast they are going, decides where to point the engine and how hard to fire it, and updates the numbers on the crew's display.
19. Then it starts again. Measure, work out, decide, command. Every two seconds, all the way down.
20. The landing software was written at M.I.T., by a team under the direction of Margaret Hamilton. They gave the biggest job in that loop a name. SERVICER. Remember it.
21. The computer doing this is the Apollo Guidance Computer. It has one processor. It can only ever do one thing at a time.
22. Its basic step, one trip to memory, takes eleven point seven microseconds. Adding two numbers takes two of those steps. So it manages roughly forty thousand additions a second.
23. And it has two thousand and forty-eight words of working memory, the kind it can write to. That is all the scratch paper it has.
24. So the real question is not how fast it is. It is how one processor shares its time between many jobs, without losing the one that matters most.
25. Picture the jobs as cards on a desk, and one clerk who can work on one card at a time.
26. The simplest rule is first come, first served. It's fair. But when there is too much to do, everything is late, including the card that steers the spacecraft.
27. In the early days at M.I.T., Hal Laning invented a better rule for this computer. Every job carries a priority. The computer always works on the most important job that is waiting.
28. If a more important job arrives, the one in progress is put aside, and picked up again later. Under too much load, it is the least important work that waits.
29. But putting a job aside needs memory. The computer has to note where it stopped, and the numbers it was using. Each waiting job gets a small block for this, twelve words long, called a core set.
30. With so little memory, there are only eight core sets. Eight chairs in the waiting room. Jobs that do vector arithmetic also need a bigger scratch area. There are only five of those.
31. If a new job arrives and every chair is taken, the computer cannot even begin it. That is an executive overflow. With no core set free, the alarm is 1202. With no scratch area free, it is 1201.
32. So the whole landing depends on one thing: each two-second loop must finish inside its two seconds.
33. Let's draw one of those two seconds as a bar. Here is SERVICER, the biggest job. Here are the smaller jobs around it. And here is what is left over: the spare time.
34. Don Eyles, one of the young programmers who wrote the landing software, puts the spare time at over fifteen percent early on, then about thirteen. With one extra display running, ten percent or less.
35. Ten percent. That is the whole safety margin. Now something starts to steal it.
36. To catch the thief, we first need to know how a computer feels the world. Many sensors do not send numbers. They send pulses. Each pulse means: the thing you are watching has moved by one tiny step.
37. The hardware counts these pulses for the software. Each pulse makes the computer stop between two instructions, add one to a counter in memory, and carry on. The programs never see it happen. They just get a little less time.
38. Each count costs one trip to memory: eleven point seven microseconds.
39. Now, the rendezvous radar. It was meant for finding the command module later, on the way back up. During the landing it was left switched on, so it would be warm if they had to abort.
40. Its two antenna angles were measured by devices that sent the computer exactly these pulses.
41. Both the radar electronics and the computer ran from eight hundred hertz power. The design document said the two supplies must match in frequency. It did not say they must also be in step.
42. On Apollo 11, they were out of step. The devices measuring the antenna's angles mistook that mismatch for movement. To them, the antenna never stopped moving. So they sent pulses nearly all the time, at their top rate: six thousand four hundred a second, for each angle.
43. Let's add it up. Two angles. Six thousand four hundred pulses each, every second. Eleven point seven microseconds for each pulse. That comes to about fifteen percent of every second, gone.
44. Eyles's team, working it out at the time, used thirteen percent. Tests by Grumman afterwards found at most just over thirteen.
45. Ten percent spare. About thirteen percent stolen. The loop no longer fits in its two seconds.
46. Watch what happens. SERVICER starts, but the stolen time pushes it past the end of its two seconds.
47. Right on time, the next cycle begins, and schedules a fresh copy of SERVICER. The old copy is still running, still holding its core set and its scratch area. So the new copy takes another.
48. Every cycle, the shortfall grows, and another unfinished copy takes another chair.
49. Until a new job arrives and there is nowhere to put it. Executive overflow. 1202.
50. Here is the clever part. The computer does not freeze, and it does not give up. It restarts its own software.
51. A restart throws away the whole queue. Then it rebuilds only the jobs that were marked as vital, and it rebuilds just the newest copy of each, from the last checkpoint it saved.
52. Navigation and guidance come straight back. Anything not marked vital simply disappears. On Apollo 11, one of those was the display Aldrin had been watching.
53. The pile of stale copies is gone, the load drops, and the landing goes on. The alarm was really the computer saying: I am overloaded, so I have dropped the least important work. Guidance and navigation carried on.
54. That is why Garman's rule made sense. A 1202 now and then means the computer is shedding load and keeping its priorities. Only if the alarms came constantly, or the guidance numbers went wrong, would it be time to abort.
55. Back on board, Aldrin notices a pattern. Same alarm, he says, and it appears to come up when we have a 16 68 up.
56. Later analysis agreed. With that display running, the load was enough to set off the alarm.
57. Three minutes later, lower down, a different number. 1201. Duke answers within seconds. Same type. We're go.
58. Then 1202 again, twice. Five alarms in all. Each time, the computer restarted, dropped what it could spare, and carried on.
59. And now the computer is not the only problem. The spot it is steering them to is a crater, surrounded by boulders, some two or three metres across.
60. Armstrong takes over part of the control, and flies on, beyond the rocks, looking for a smooth place to land.
61. The fuel is running down. Houston calls sixty seconds, the time left before they must land or abort. Then thirty.
62. Contact light.
63. Houston, Tranquility Base here. The Eagle has landed.
64. And Duke, in Houston: you got a bunch of guys about to turn blue. We're breathing again. Thanks a lot.
65. Later analysis found they had landed with fuel for about forty-five seconds more, about twenty of them needed for an abort.
66. At M.I.T., the team hunted for the thief. George Silver worked out that something was stealing the computer's time, and remembered a test of an earlier lunar module where it had happened before.
67. The warning reached the M.I.T. people in Houston on the morning of the twenty-first of July, less than an hour before Eagle lifted off from the Moon. For the climb back up, the radar switch was in its other position, the one that does not steal time.
68. The problem had been seen in testing of an earlier lunar module, and written down, but never fixed. For later flights the checklist was changed, and the software was changed to zero the radar counters when they were not needed.
69. So what saved the landing? Not luck. Three ideas, built in long before.
70. First, priorities. When there is too much to do, decide in advance what can wait.
71. Second, restarts that keep the vital work, and drop the rest.
72. And third, people who had practised. Who knew, within seconds, which alarms mattered and which did not.
73. Today the same ideas run inside aircraft, cars and phones. Systems that must react on time are built to know what to drop when they are overloaded.
74. Try it yourself. You can rebuild Laning's idea in about a dozen lines of Python.
75. Make four jobs, each with a priority, a cost, and a flag for whether it is vital. Give the computer ten units of time each cycle.
76. Each cycle, every job is wanted again. Sort the queue so the most important job comes first, and do jobs until the time runs out.
77. Now add a thief that takes thirteen percent of the time. Leftover jobs start to pile up.
78. If the pile grows past eight, you have a 1202. Restart, keeping only the vital jobs.
79. Run it, and plot the queue. Guidance runs every single cycle. The display never gets a turn. Then try changing the numbers. Make the display vital, or take the restart away, and watch what breaks.
80. On the way to the Moon, the computer was overloaded five times. It never lost track of what mattered most. And neither did the people listening to it.

## Narration (Short)

1. The twentieth of July, 1969. Five minutes from the Moon, Apollo 11's computer flashes an alarm. 1202.
2. Every two seconds, the computer ran its whole landing loop, with only about ten percent of the time to spare.
3. Then a radar, switched on just in case, began stealing thirteen percent of its time.
4. Unfinished jobs began to pile up, until there was nowhere to put the next one. Alarm.
5. In Houston, a twenty-six-year-old had seconds to decide. Abort the landing, or trust a computer that said it was overloaded?
6. The full story is on the channel.

## Numbers and how they were checked (asserted at render time in the scene file)

- Memory cycle 11.72 µs (Wikipedia; Eyles gives 11.7). An add takes two memory cycles (Eyles), so about 23.4 µs and
  about 42,700 additions a second (our arithmetic; narration says "roughly forty thousand").
- 2,048 words of erasable memory (Wikipedia). 8 core sets of 12 words, 5 VAC areas of 43 words (Eyles; an ALSJ note by
  Adler says 7 core sets and 44-word VAC areas: the screen says "per Eyles").
- Spare time: over 15% before landing-radar data, about 13% after, 10% or less with Verb 16 Noun 68 (Eyles).
- Theft: 6,400 pulses a second per angle at the maximum rate (Eyles), two angles, one memory cycle each:
  2 × 6,400 × 11.72 µs = 0.150 s per second. Eyles's team assumed 13%; Grumman's post-flight tests gave at most 13.36%.
- Times from the ALSJ transcript: first alarm call 102:38:26 (Table 5-I: 102:38:22), Duke's "We're Go on that alarm"
  102:38:53 (27 s), Aldrin's 16/68 remark 102:39:14, 1201 at 102:42:19 (about 3 min later), Duke 102:42:25, "1202. We
  copy it." 102:42:41, P66 at 102:43:22 (ALSJ commentary), "60 seconds" 102:45:02, "30 seconds" 102:45:31, contact
  light 102:45:40, "The Eagle has landed" 102:45:58. PDI 102:33:07 (ALSJ), so the first alarm came 5 min 19 s in.
- Fuel at touchdown: about 45 seconds, including about 20 for an abort (ALSJ post-flight note).
- Toy scheduler: the plotted lines are the exact output of the code on screen; asserts check that with no thief
  nothing waits, with the thief guidance never misses a cycle and 1202s recur, without a restart the pile grows to
  40, and with the display marked vital an alarm comes almost every cycle.

## On-screen labels and hedges

- Lunar module, DSKY, consoles, radar antenna, boulders, the descent sketch and the 2-second bar proportions are
  schematic; the pile-up shows other jobs holding four core sets and is "not to scale".
- Silhouettes of Bales, Garman, Koos, Silver and the clerk are stylised, not likenesses.
- Garman's list on screen is our reconstruction, not his sheet. His rule is quoted from collectSPACE ("if it doesn't
  reoccur too often, we're fine"); the narration says "recur".
- Who ordered the alarm review: Monash Lens and collectSPACE name Kranz; Space.com says Bales asked Garman to draw up the
  sheet. Narration names Kranz for the review and Garman for the list.
- Cause: Eyles blames the interface document (frequency locked, not phase synchronised); Wikipedia calls it a flawed
  ICD, "not a programming error ... nor pilot error". Narration follows Eyles.
- "One processor": each AGC is a single processor (two AGCs flew, one in each spacecraft).
- Hamilton: Wikipedia, "Details of these programs were implemented by a team under the direction of Margaret Hamilton."
- "Today ... aircraft, cars and phones" is a general statement about real-time systems.
- Left out as unconfirmed or disputed: the exact SERVICER share of the 2 s (drawn schematically), restart duration,
  numeric job priorities, Koos's own pronunciation of his name.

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
- D. A. Mindell, Digital Apollo (MIT Press, 2008), credited for the story; not consulted directly.
