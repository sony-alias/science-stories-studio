# I020 One Changed Rod: The Hyatt Regency Walkways

Story after Henry Petroski, *To Engineer Is Human: The Role of Failure in Successful Design* (St. Martin's Press,
1985), credited for the story (the collapse is in the chapter "Accidents Waiting to Happen"); the book itself was not
consulted directly (no copy in the workspace). Every fact below was checked against the sources at the end; the
numbers are asserted in the scene file. Idea note honoured: the victims are treated with care, and the focus is the
engineering lesson.

Scene file: `episodes/I020_hyatt_walkways.py` (scenes `HyattWalkways`, `HyattShort`, `HyattShortSafeCheck`,
`HyattReelCover`, `HyattThumb`, `HyattThumbB`). Voice speed 0.93, no per-line overrides.
47 narration lines, 1,111 words.

## Result

Episode 8:06 (47 narration lines, 1,111 words; narration check 47 of 47 in order; paced 141 WPM; cue drift median
159 ms, worst 455 ms, just over the 150 ms limit; motion QA 0 failures; last line ends at 7:53, then a 13 s
end-screen tail). Short / Reel 0:26 (4 lines; 4 of 4; paced 141 WPM; motion QA 0 failures). Video branch:
`video/I020-20261223`. Music: default at -46 LUFS. Thumbnails: template B (single anomaly + arrow), A/B variable the
hook.

## Shape (SCRIPT_STYLE.md arc)

1. **Cold open:** a hanger rod, its nut and a box beam in cutaway. In the wreckage the rods weren't broken and the
   nuts were still on their threads; the beams split along their welds and pulled off the nuts. Two near-identical
   drawings (one long rod, two short ones) and the question, before any name or date: how could two shorter rods
   double the force on a single nut?
2. **The story:** the Hyatt Regency atrium in 3D (schematic), the evening of July 17, 1981, the collapse, and the
   deaths given their own line and a quiet picture. Wayne Lischka, working with the Kansas City Star, compares the
   wreckage with the drawings on file and finds the rods were changed; the Star's Pulitzer.
3. **Naive view and toy model:** "same walkways, same weight, same people", so why should it matter? Two people on a
   rope: the lower one grabs the upper one's ankles, and the upper hands now hold two. The load path.
4. **Turning point:** free-body diagrams of the fourth-floor beam and nut, as designed (1 share up) and as built
   (1 + 1 = 2 shares up), matching the NBS finding ("essentially doubled the load"). Then the margin: the code expected
   about 1.67 times the design load; the original detail reached about 60 percent of that, the as-built about 30.
   How the change got through (Havens Steel's proposal, the disputed phone call, the engineers' seal) and the
   licensing outcome. Petroski's book, the traced load paths, and the case taught to engineering students.
5. **Try it and callback:** both hangers in string, card, washers and coins; then back to the two drawings: a few
   inches between two holes, one walkway on a nut or two. The like-and-subscribe line and the end-screen tail.

## Narration

### 0. The Nut (cold open)

- Here's a steel rod, a little thicker than your thumb, with a nut screwed onto its end. The nut sits under a steel box beam, and the box beam holds up a walkway.
- In the wreckage of one collapse, rods like this weren't broken, and the nuts were still on their threads. The beams had split open along their welds, and pulled right off the nuts.
- Here are two ways to hang that walkway from the ceiling. On paper, they look almost the same.
- How could two shorter rods, in place of one long rod, double the force on a single nut?

### 1. The Atrium

- The building was the Hyatt Regency hotel in Kansas City, Missouri. It opened in July 1980, with an atrium about fifty feet high, crossed by walkways in the air.
- The fourth-floor walkway hung directly above the one on the second floor. The third ran alongside them, a few yards to one side.
- On the evening of Friday, July 17, 1981, about sixteen hundred people filled the atrium for a tea dance. Dozens more stood on the walkways above them.
- Just after seven o'clock, the fourth-floor walkway gave way. It fell onto the second-floor walkway, and both fell to the crowded floor below.
- A hundred and fourteen people died, and more than two hundred were injured.
- For the city, it was a tragedy. For engineers, it became a question that had to be answered.

### 2. The Drawings

- Within days, the Kansas City Star had an engineer, Wayne Lischka, helping its reporters work out what had happened.
- He studied photographs of the wreckage, and the design drawings the city had on file. What had been built wasn't what had been drawn.
- In the design, each hanger was one long rod, from the ceiling through the fourth-floor beam, down to the second. In the building, there were two shorter rods instead.
- The Star published the finding that week. The next spring, the paper won a Pulitzer Prize for its coverage of the disaster, and for identifying its causes.
- Why would two separate rods be any weaker than a continuous one?
- The walkways weighed the same either way, and so did the people standing on them.

### 3. Two Hands (toy model)

- Let's shrink the problem to two people on a rope. The rope hangs from a strong hook, and each person holds on with their own two hands.
- Each pair of hands only has to carry its own person. The rope carries both of them, but the rope is strong.
- Now change one thing. The lower person lets go of the rope, and holds on to the upper person's ankles instead.
- Nothing else is different. The same two people hang from the same hook.
- But now the upper person's hands are holding two bodies, not one.
- That's the idea behind a load path. Follow every force from where it begins to where it ends, and notice which piece carries it.

### 4. Free Body

- Engineers make this exact with a free-body diagram. You cut out one piece of the structure, and draw every force acting on it.
- Say each hanger carries one share of load from each walkway. In the original design, the fourth-floor beam rests on a nut threaded onto the long rod.
- Cut out that beam and its nut. The walkway pushes down with one share, so the nut pushes up with one share. The second walkway's share travels straight up the rod, past the beam, to the ceiling.
- Now the version that was built. The upper rod stops at the fourth-floor beam, and the lower rod hangs from that same beam.
- Cut out the beam again. Its own walkway pushes down with one share, and the lower rod pulls down with another.
- So the nut underneath it has to push upward with two shares. The change doubled the load on that one connection.
- The investigators at the National Bureau of Standards reached the same conclusion. The change in the hanger rods had essentially doubled the load on the fourth-floor connections.

### 5. The Margin

- Doubling a load doesn't always break something. Engineers build in a margin, so that a part can carry much more than its everyday load.
- For a connection like this one, the Kansas City building code expected a strength of about one and two-thirds times the design load.
- The Bureau tested copies of the connection. Even the original design would have reached only about sixty percent of the strength the code expected.
- With the load on it doubled, the connection that was built had roughly half of that again, about thirty percent of what the code required.
- The Bureau estimated the load on the failed connection that evening. It was less than a third of what a connection built to the code should have carried.
- How did a dangerous change like that get approved?
- Havens Steel, the company making the steelwork, proposed the two-rod version. The original meant cutting screw threads along a very long rod.
- Accounts differ about a phone call between the two companies. But Jack Gillum's firm, the engineers of record, put their seal on drawings that showed the change.
- A Missouri commission later found Gillum, and Daniel Duncan, an engineer at his firm, grossly negligent. Both of them lost their engineering licenses.

### 6. The Lesson

- In 1985, the engineer Henry Petroski wrote about this collapse in his book, To Engineer Is Human. Its subtitle names his theme: the role of failure in successful design.
- Follow the second-floor walkway's load in each version. In one, it bypasses the fourth-floor beam entirely. In the other, it has to go through that beam, and through one nut.
- Today the collapse is a case study taught to engineering students. Its lesson is that a detail changed on a shop drawing is a new design, and it needs the same checks as the first one.

### 7. Try It

- You can build both versions with string, card, washers and coins. Punch a hole in two strips of stiff card, and hang them one above the other.
- In the first version, one long string runs through both holes, with a knot and a washer under each card. In the second, a short string holds the top card, and another hangs the bottom card from it.
- Add the same coins to both cards, a few at a time, and watch the hole under each top washer. See which version's top card rips through first.

### 8. One Rod (close)

- One long rod, or two short ones. On paper, the difference was a few inches between two holes.
- In the steel, it was the difference between a nut supporting one walkway, and a nut supporting two.
- If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.

## Short

20-35 s; tease, do not resolve. Lines already checked for the episode.

- In a Kansas City hotel, two walkways hung from rods that were changed during construction.
- Each long rod became two shorter ones. On paper, it looked like nothing.
- The walkways weighed exactly the same either way.
- What made a single connection responsible for twice the load? The full story is on the channel.

## Fact check

| Claim in the narration | Source |
|---|---|
| Hanger rods 1 1/4 in ("a little thicker than your thumb") | NBS BSS 143, Table 5.10; Wikipedia |
| Box beams were two channels welded toe to toe; they split along the weld and the nut slipped through; rods not broken | Online Ethics Center (MC8x8.5 channels, toe to toe); Wikipedia ("split along the weld and the nut ... slipped through") |
| Hyatt Regency, Kansas City, Missouri; opened July 1980 | Wikipedia (July 1, 1980); ASCE Civil Engineering (2007); OEC chronology |
| Atrium about 50 ft high; walkways at the 2nd, 3rd and 4th floors | OEC (quoting the investigation report: about 117 x 145 ft, 50 ft high) |
| 4th-floor walkway directly above the 2nd; the 3rd offset to one side ("a few yards") | Wikipedia ("several yards"); ASCE ("offset by a few meters"); OEC |
| Friday, July 17, 1981; a tea dance; about 1,600 people in the atrium; dozens on the walkways | NIST; Wikipedia (about 1,600, with about 40 on the 2nd, more on the 3rd and 16-20 on the 4th, citing NBS); OEC ("tea-dance party"). Weekday computed in the scene file |
| "Just after seven o'clock" | Wikipedia (7:05 p.m.); no other fetched source gives a time |
| The 4th-floor walkway fell onto the 2nd, and both fell to the floor | Wikipedia; OEC; NIST |
| 114 died; more than 200 injured | Wikipedia (114, 216); ASCE ("killing 114"); OEC (114, "in excess of 200"). NBS's 1982 report gives earlier counts (113 dead and 186 injured in its summary; 111 and 188 in section 1.1), so the narration uses the widely cited final figure and "more than two hundred" |
| Within days the Kansas City Star had an engineer, Wayne Lischka, working with its reporters; he used photographs of the wreckage and the drawings on file with the city; he found the hanger-rod change | Jim Fitzpatrick's 2017 blog on reporter Rick Alm (quoting managing editor Mike Waller and reporter Tom Watts: plans from City Hall on Monday, July 20; photos of the scene); Wikipedia (Lischka discovered the design change); Wikibooks |
| The Star published the finding that week | Waller's recollection in the 2017 blog ("The Star wrote that story on Tuesday, July 21"); Roy Wenzl's "four days later". Not checked against the newspaper itself |
| The next spring, the Star (and Times) won a Pulitzer Prize for coverage of the disaster and identification of its causes | pulitzer.org (1982, Local General or Spot News Reporting, citation quoted) |
| Original design: continuous rods from the ceiling through the 4th-floor box beams to the 2nd floor; as built: two separate, offset rods | Wikipedia; OEC (quoting NBS: upper segment offset 4 in inward); STRUCTURE (2014: six rods became twelve) |
| Rope toy model | Our own illustration of the load path; the same picture is used by Practical Engineering (2017) |
| The change essentially doubled the load on the 4th-floor box beam-hanger rod connections | NBS BSS 143 abstract ("essentially doubled the load"); STRUCTURE; ASCE; Wikipedia |
| Code-expected strength about 1.67 x design load | OEC, quoting NBS (1.67 x 20.3 kips = 33.9 kips); asserted in the scene file |
| NBS tested connections; the original detail reached about 60 % of what the code expected | NBS BSS 143 abstract ("approximately 60 percent"); Wikipedia; STRUCTURE; Petroski as summarised by Novel Investor ("only about 60% as strong as it should have been") |
| As built, about 30 % of what the code required | ASCE (2007, "an estimated 30 percent of the mandated minimum"); Wikipedia ("only strong enough for 30%"); half of 60 % (asserted) |
| Load on the failed connection that evening under a third of code strength | NBS BSS 143 abstract ("only 31 percent of the ultimate capacity expected") |
| Havens Steel, the fabricator, proposed the two-rod version, to avoid threading a very long rod | Wikipedia; ASCE; STRUCTURE; OEC ("to avoid threading the entire rod") |
| Accounts differ about a phone call; Gillum's firm (engineers of record) put their seal on drawings showing the change | OEC (Havens testified it phoned; the engineers denied receiving the call); ASCE (verbal approval, the engineer of record sealed the drawings); STRUCTURE (Gillum affixed his seal; neither he nor Duncan reviewed the shop drawings) |
| A Missouri commission found Gillum and Duncan grossly negligent; both lost their engineering licenses | STRUCTURE (Administrative Hearing Commission, gross negligence, licenses revoked; affirmed 1988); OEC (November 1984 finding; licenses lost in Missouri); Wikipedia. Year left out of the narration because sources give 1984 and 1985 |
| Henry Petroski wrote about the collapse in To Engineer Is Human (1985); subtitle "The Role of Failure in Successful Design" | CMU library record (1985 first edition; "Kansas City Hyatt Regency walkways collapse" in the contents); Grinnell course notes (chapter 8, quoting p. 87) |
| The collapse is a case study taught to engineering students | Practical Engineering (2017: "an important case study taught to nearly every engineer"); OEC (engineering ethics case) |
| The as-built rods were about 4 in apart at the beam ("a few inches") | OEC, quoting NBS (4 in inward offset) |

Left out because sources disagree or no fetched source covers it: the exact wording of the phone call; the year of the
licence revocation (1984 vs 1985) and the number of states (three or four); the lawsuits and settlement totals
(Wikipedia only); the October 1979 atrium-roof collapse during construction (true, from OEC, but off the main thread);
the walkway width and the height between floors (no fetched source), so the 3D atrium is labelled "schematic,
proportions approximate"; Petroski's own analogies (the rope picture is ours, not attributed to him); "deadliest
structural collapse" superlatives (not checked). The statement of the case's lesson ("a detail changed on a shop
drawing is a new design") is the standard reading of the case in the ethics sources, not a quotation.

On screen: the connection cutaway, the elevations, the 3D atrium (walkway length about 120 ft from Wikipedia, three
pairs of rods, floor heights approximate), the shop drawing and seal, the book cover (drawn, not the real cover) and
the Try it rig are schematic; the crowd is illustrative dots; Lischka is a stylised silhouette, not a likeness; the
rope people are abstract blocks in a labelled toy model.

## Sources

- NBS Building Science Series 143, R. D. Marshall, E. O. Pfrang, E. V. Leyendecker, K. A. Woodward, R. P. Reed,
  M. B. Kasen and T. R. Shives, "Investigation of the Kansas City Hyatt Regency Walkways Collapse" (May 1982):
  https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf
- NIST, "Walkway Collapse, Kansas City, Missouri, 1981": https://www.nist.gov/el/walkway-collapse-kansas-city-missouri-1981
- Wikipedia, Hyatt Regency walkway collapse: https://en.wikipedia.org/wiki/Hyatt_Regency_walkway_collapse
- ASCE Civil Engineering, Tara Hoke, "The Hyatt Regency Walkway Collapse" (January 2007):
  https://www.asce.org/publications-and-news/civil-engineering-source/civil-engineering-magazine/article/2007/01/the-hyatt-regency-walkway-collapse
- STRUCTURE magazine, Matthew R. Rechtien, "The Hyatt Regency Disaster Revisited" (March 2014):
  https://www.structuremag.org/article/the-hyatt-regency-disaster-revisited/
- Online Ethics Center, "Hyatt Regency Walkway Collapse": https://onlineethics.org/node/44241
- The Pulitzer Prizes, 1982 Local General or Spot News Reporting, Kansas City Star and Kansas City Times:
  https://www.pulitzer.org/winners/staff-17
- Jim Fitzpatrick, "Rick Alm, fearless and fearsome reporter, is dead at age 68" (2017):
  https://jimmycsays.com/2017/02/17/rick-alm-fearless-and-fearsome-reporter-is-dead-at-age-68/
- Wikibooks, Professionalism/Jack Gillum and the Hyatt Regency Skywalks:
  https://en.wikibooks.org/wiki/Professionalism/Jack_Gillum_and_the_Hyatt_Regency_Skywalks
- Practical Engineering, Grady Hillhouse, "The Disaster that Changed Engineering" (2017):
  https://practical.engineering/blog/2017/3/18/the-disaster-that-changed-engineering-hyatt-regency-walkway-failure
- Carnegie Mellon University Libraries, record for Petroski, To Engineer Is Human (1985): https://cmu.marmot.org/Record/.b10575844/TOC
- Grinnell College TEC 154 reading notes on Petroski: https://rebelsky.cs.grinnell.edu/Courses/TEC154/2014S/readings/petroski-2.html
- Novel Investor, notes on To Engineer Is Human:
  https://novelinvestor.com/notes/to-engineer-is-human-the-role-of-failure-in-successful-design-by-henry-petroski/
