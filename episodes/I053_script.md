# I053 The Wobbly Bridge

Story after Steven Strogatz, *Sync: The Emerging Science of Spontaneous Order* (2003). Field: complexity and systems.
Episode file: `episodes/I053_wobbly_bridge.py` (scene `WobblyBridge`, Short `WobblyShort`, thumbnail `WobblyThumb`).
Model: `episodes/I053_model.py` writes `episodes/I053_model.npz`.

## Narration

1. Science Stories. The wobbly bridge.
2. London, the tenth of June, two thousand. A new footbridge opens across the Thames: a thin blade of steel from St Paul's Cathedral to the Tate Modern.
3. By its engineers' count, up to a hundred thousand people cross it that first day, with up to two thousand on the deck at once.
4. And the bridge begins to sway. Not up and down, but sideways, by up to about seven centimetres.
5. Two days later, it is closed.
6. Tony Fitzpatrick and his colleagues at Arup, the bridge's engineers, now have a puzzle. (On screen: designed by Arup, Foster and Partners, Anthony Caro.)
7. The obvious answer says a crowd cannot do this. Thousands of people, each walking at their own pace, push the deck at random. Their pushes should cancel out.
8. Here is the missing piece. When you walk, your body sways a little to the side. Left foot, right foot, left again: one sway for every two steps.
9. So every walker pushes the deck gently to the side and back.
10. And the bridge had slow sideways rhythms of its own, in the same range as a walker's sway. (On screen: 0.49, 0.77 and 1.05 sways a second; normal walking about 0.5 to 1.0.)
11. Now let the deck move. On a swaying floor, people steady themselves by timing their steps with the sway.
12. But stepping with the sway pushes the deck in time with it. The sway grows. More people fall into step. It is a feedback loop.
13. Arup found that each walker's average sideways push grows with how fast the deck moves. The walkers act like negative dampers: they feed the motion instead of soaking it up.
14. So they tested the bridge with crowds of up to two hundred and seventy-five people.
15. Below a critical number, the deck stays nearly still. Above it, the sway builds. For this bridge, the critical crowd was as low as about a hundred and sixty people.
16. In America, Steven Strogatz recognised the pattern. He studies things that fall into step, from fireflies to pendulum clocks.
17. In 2005, he and four colleagues published a model in Nature. The bridge is a lightly damped spring.
18. Each walker is a rhythm with its own natural pace. And each walker's timing is nudged by the bridge's sway.
19. We built our own version of their model. Here are a hundred and twenty walkers. Their pushes are out of step, and the deck barely moves.
20. Now two hundred and twenty. At first, nothing. Then the deck starts to move, the walkers drift into step, and each makes the other stronger.
21. Run the model for every crowd size, and measure how far the deck sways, and how in step the walkers are.
22. Both stay low. Then, between a hundred and fifty and a hundred and sixty walkers, they turn upwards together.
23. Is that the whole story? Not quite. In 2009, John Macdonald at Bristol showed that walkers keeping their balance can feed a moving deck without matching its timing.
24. Some measurements found the wobble starting before the crowd fell into step. How much synchrony starts the wobble is still debated.
25. Arup did not wait for the answer. They added thirty-seven fluid dampers and fifty-two tuned mass dampers, at a cost of about five million pounds.
26. The bridge reopened on the twenty-second of February, two thousand and two.
27. Why does it matter now? When many people react to the same shared motion, a crowd can act as one, and nobody has to plan it.
28. Try it yourself. Code the model: a few hundred walkers, each with its own pace, and one swaying deck.
29. Add walkers one at a time, and find your own critical crowd. Then add damping, and see how far the threshold moves.
30. A blade of steel, a crowd of strangers, and a rhythm that nobody planned.

About 530 words.

## Short

1. On the tenth of June, two thousand, London's new Millennium Bridge began to sway sideways under its opening crowd.
2. Every walker sways a little to the side with each pair of steps. Alone, those pushes cancel.
3. But on a swaying deck, people time their steps with the sway, and that pushes it further.
4. In a model, a hundred and twenty walkers leave the deck nearly still. Two hundred and twenty fall into step, and it sways.
5. So which comes first, the crowd falling into step, or the bridge starting to move? The full story is on the channel.

## Fact check

| Claim | Source | Note |
|---|---|---|
| Opened 10 June 2000; closed 12 June 2000 | Ingenia (Fitzpatrick & Ridsdill Smith); Wikipedia; AISC Modern Steel Construction (Aug 2002) | All agree |
| Up to 100,000 crossed on day one, up to 2,000 on the bridge at once | Ingenia ("Up to 100,000 ... up to 2000") | Wikipedia says 90,000, Cornell 80,000; narration attributes the figure to the engineers ("by its engineers' count") |
| Links St Paul's Cathedral and Tate Modern (Bankside) | Wikipedia | |
| Sideways sway up to about 70 mm | Wikipedia; Wikipedia "Synchronous lateral excitation" | Said as "about seven centimetres" |
| Designers: Arup, Foster and Partners, Sir Anthony Caro; "blade of light" competition entry, 1996 | Ingenia; Wikipedia | Narration says "a thin blade of steel" |
| Tony Fitzpatrick, Arup director; co-author of the account of the fix | Ingenia | Shown as one of the Arup team, not as sole investigator |
| Spans 81 m, 144 m, 108 m | Ingenia | Shown on the elevation |
| Lateral frequencies 0.49 Hz (centre span, first mode), 0.77 Hz (south), 1.05 Hz (north) | Ingenia | "from about one sway every two seconds to about one a second" |
| 0.5 to 1.0 Hz range coincides with normal walking | AISC (Taylor 2002) | Supports "the same range as a walker's sway" |
| One sideways sway per two steps | Basic gait mechanics (the body shifts over each foot in turn); Macdonald 2009 inverted-pendulum model | |
| People adjust their pace to the movement to feel stable, which reinforces it | TU Delft summary of Arup's statement (2000) | |
| Average sideways force per walker F = K x V (proportional to deck velocity); walkers as "negative dampers" | Ingenia | |
| Crowd tests on one span with up to 275 people | Wikipedia | |
| Critical number "as low as 160" | Cornell Chronicle, 2 Nov 2005 | |
| Strogatz, Abrams, McRobie, Eckhardt, Ott, "Crowd synchrony on the Millennium Bridge", Nature 438, 43-44 (3 Nov 2005); model equations; "wobbling and synchrony ... emerge together ... once the crowd reaches a critical size" | Nature paper; Cornell Chronicle | |
| Macdonald 2009, Proc. R. Soc. A 465, 1055-1073: balancing pedestrians act as negative dampers without altering pacing frequency; some site measurements lack evidence of synchronisation at onset | University of Bristol research record (abstract) | |
| Belykh, Jeter & Belykh 2017, Science Advances 3, e1701512: synchrony's "role in the initiation of wobbling was debated" | Belykh et al. (2017) | |
| 37 viscous dampers, 52 tuned mass dampers, about GBP 5 million, reopened 22 February 2002 | Wikipedia; AISC; Ingenia (37 dampers) | |
| Our model: parameters M = 1.13e5 kg, K = 4.73e6 N/m, B = 1.10e4 kg/s, G = 30 N, C = 16 /m/s, alpha = pi/2 of the size used by Strogatz et al.; walking-rate spread 0.63 rad/s; threshold between 150 and 160 walkers in our runs | `episodes/I053_model.py` | Labelled on screen as our version, illustrative, not data. The 2005 paper gives C = 16; the other values are as we recall them from the paper's supplement and were not re-read from the supplement in this run |

Left out because not confirmed: the exact number of people on the bridge when it first swayed; claims that people "grabbed the handrails"; whether wind was ruled out; the exact pacing frequency of walkers.

## Sources

- T. Fitzpatrick and R. Ridsdill Smith, "Stabilising the London Millennium Bridge", Ingenia: https://ingenia.org.uk/articles/stabilising-the-london-millennium-bridge/
- P. Dallard et al., "The London Millennium Footbridge", The Structural Engineer 79(22) (2001): https://www.istructe.org/journal/volumes/volume-79-(published-in-2001)/issue-22/the-london-millennium-footbridge/ (listing only; not read in full)
- S. H. Strogatz, D. M. Abrams, A. McRobie, B. Eckhardt, E. Ott, "Crowd synchrony on the Millennium Bridge", Nature 438, 43-44 (2005): https://www.cse.unsw.edu.au/~en1811/22T2/assigns/ass2/Storgatz_nature.pdf
- Cornell Chronicle, "Explaining why the Millennium Bridge wobbled" (2 Nov 2005): https://news.cornell.edu/stories/2005/11/explaining-why-millennium-bridge-wobbled
- J. H. G. Macdonald, "Lateral excitation of bridges by balancing pedestrians", Proc. R. Soc. A 465, 1055-1073 (2009): https://research-information.bris.ac.uk/en/publications/lateral-excitation-of-bridges-by-balancing-pedestrians/
- I. Belykh, R. Jeter, V. Belykh, "Foot force models of crowd dynamics on a wobbly bridge", Science Advances 3, e1701512 (2017): https://math.gsu.edu/ibelykh/Belykh_Science_Advances.pdf
- D. P. Taylor, "Dynamic results", Modern Steel Construction (Aug 2002): https://www.aisc.org/globalassets/modern-steel/archives/2002/08/2002v08_dynamic_results.pdf
- Wikipedia, "Millennium Bridge, London": https://en.wikipedia.org/wiki/Millennium_Bridge,_London
- Wikipedia, "Synchronous lateral excitation": https://en.wikipedia.org/wiki/Synchronous_lateral_excitation
- TU Delft, Millennium Bridge news page (2000): https://homepage.tudelft.nl/d2b4e/information/millenium_bridge.html
- S. Strogatz, *Sync* (2003), credited for the story; not consulted directly.
