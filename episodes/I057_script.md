# I057 Too Hot, Then Too Cold: why acting faster can make things swing

Story after Donella H. Meadows, *Thinking in Systems: A Primer* (drafted 1993; edited by Diana Wright, published 2008).
Scene file: `episodes/I057_shower_delay.py` (scenes `ShowerDelay`, `ShowerDelayShort`, `ShowerDelayThumb`).
The car-dealer curves are our rerun of the business-inventory equations in the book's appendix (pp. 199-200), checked
in the scene file with `assert`s against what the book says happens (pp. 51-57). The shower is our own simple model
(3-second pipe; the bather turns the tap in proportion to how wrong the water feels) and is labelled as an illustration.

## Narration

1. Science Stories. Too hot, then too cold.
2. In 1993, Donella Meadows finished the draft of a short book about how systems behave.
3. About twenty years before, she had been the main author of The Limits to Growth, a computer model of the world's future.
4. To explain one stubborn kind of misbehaviour, she used a car dealer. And a shower.
5. Picture a shower with a very long pipe between the mixer and the showerhead.
6. The water is cold. You want it warm, so you turn the tap towards hot.
7. Nothing happens. So you turn it further.
8. Then the hot water arrives, far too hot. You swing the tap back.
9. And a few seconds later, you're freezing.
10. Hot, then cold, then hot again. Why is it so hard to get right?
11. The obvious answer is that you're too slow. Watch more closely, and react faster.
12. Meadows tested that idea on her car dealer, and found the opposite.
13. Start with the loop. You feel the water, compare it with what you want, and turn the tap.
14. It's a balancing loop. Every turn pushes the water towards the goal.
15. But the water you feel left the mixer three seconds ago. You're acting on old news.
16. Here is a simple model. The pipe takes three seconds, and our bather turns the tap hard whenever the water feels wrong.
17. By the time the hot water arrives, the tap has already gone much too far. Each correction overshoots, and so does the next.
18. Now a patient bather, with the same pipe, turning the tap gently. A little slower to get warm, but no swings.
19. Meadows put the rule plainly. A delay in a balancing feedback loop makes a system likely to oscillate.
20. Her car dealer keeps ten days' worth of cars on the lot. Then, on day twenty-five, sales rise by ten percent, for good.
21. She doesn't panic. She averages sales over five days, orders a third of any gap at a time, and the factory takes five days to deliver.
22. Sensible. And yet the lot swings, from too few cars to too many, again and again.
23. So she reacts faster, ordering half of the gap each day instead of a third.
24. The swings get much worse.
25. In Meadows' own words, acting faster makes the oscillations worse.
26. Then she slows down, ordering just a sixth of the gap each day. The swings nearly vanish.
27. The dealer, Meadows wrote, had been reacting not too slowly, but too quickly.
28. The lesson isn't that slow is always better. Too gentle, and you wait forever. The point is to match how hard you push to how late your news is.
29. Delays are everywhere. A room warms long after the thermostat clicks. Orders arrive long after they are placed.
30. As Meadows wrote, delays are pervasive in systems, and they are strong determinants of behavior.
31. Donella Meadows died unexpectedly in 2001, of meningitis. She was fifty-nine.
32. She had not finished her book. Her editor, Diana Wright, brought it out in 2008, as Thinking in Systems.
33. Try it yourself. Play the shower game in a few lines of Python. The pipe holds three seconds of water; you choose how hard to turn the tap.
34. Find the setting that warms you fastest without a swing. Then make the pipe twice as long, and see how much gentler you must be.
35. Hot, then cold, then hot again. It isn't that you're too slow. It's that the news is old.

## Short

1. In 1993, Donella Meadows described a car dealer who does everything sensibly, and still gets it wrong.
2. She keeps ten days of cars on the lot. Then sales go up ten percent, for good. She orders a third of the gap each day, and the cars arrive five days later.
3. Her lot swings. Too few cars. Then too many.
4. So she reacts faster, and orders half the gap.
5. It gets worse. Much worse.
6. Why would acting faster make it worse? And what does it have to do with your shower? The full story is on the channel.

## Fact checks

- 1993 draft; died 2001 before finishing; edited by Diana Wright, 2008: *Thinking in Systems*, editor's note p. xi ("In 1993, Donella (Dana) Meadows completed a draft..."; "Dana died quite unexpectedly in 2001—before she completed this book"), signed "Diana Wright, 2008"; copyright 2008.
- Main (lead) author of *The Limits to Growth*, 1972, a computer model of the world: Wikipedia; Carleton College obituary.
- Dartmouth College, where she taught from 1972 for 29 years: Wikipedia; Carleton College.
- Died 20 February 2001, aged 59, of meningitis: Wikipedia ("cerebral meningitis"); Carleton ("cerebral meningitis"); Donella Meadows Project ("bacterial meningitis"). Born 13 March 1941 (Wikipedia).
- Long-pipe shower: p. 54 ("Try taking a shower sometime where there's a very long pipe between the hot- and cold-water mixer and the showerhead..."). Paraphrased in the narration, not quoted.
- Car dealer: ten days' worth of sales on the lot (p. 52); permanent 10-percent rise in demand from day 25 (Figure 30 caption, p. 52); averages sales over five days, makes up one-third of any shortfall with each order, factory delivery five days (p. 53). Appendix pp. 199-200: 200 cars to start; demand 20 cars a day, 22 from day 26; orders = perceived sales + discrepancy / response delay.
- Response delay 3 -> 2 days: "things get very much worse"; Figure 35 caption "Acting faster makes the oscillations worse!" (p. 56). Response delay 3 -> 6 days: "the oscillations are greatly damped"; "the car dealer has been reacting not too slowly, but too quickly" (p. 57). Our rerun matches: swing after day 30 of about 178 cars (third), 300 (half), 43 (sixth); shortening the perception delay to 2 days changes little (176), as the book says (p. 56).
- Quotations shown on screen, verbatim: "A delay in a balancing feedback loop makes a system likely to oscillate." (p. 54); "Delays are pervasive in systems, and they are strong determinants of behavior." (p. 57); "Acting faster makes the oscillations worse!" (Figure 35).
- Not claimed: the Idea's note that the shower was Meadows' "favourite teaching example" could not be confirmed (the book mentions it once), so the video says only that she used it.
- The line "Too gentle, and you wait forever" is a figure of speech for a response that is too slow; the video's own patient bather still warms up in about 11 seconds.

## Sources

- Donella H. Meadows, *Thinking in Systems: A Primer*, ed. Diana Wright (Chelsea Green, 2008): https://library.alnap.org/system/files/content/resource/files/main/thinking-in-systems-a-primer.pdf (pp. xi, 36-57, 199-200)
- Wikipedia, "Donella Meadows": https://en.wikipedia.org/wiki/Donella_Meadows
- Donella Meadows Project, "Donella Meadows, 1941-2001": https://donellameadows.org/donella-meadows/
- Carleton College, "Donella (Hager) Meadows '63": https://www.carleton.edu/alumni/farewells/news/donella-hager-meadows-63/
