# I058 The Seven Bridges of Königsberg: how Euler turned a city walk into a count

Story after Albert-László Barabási, *Linked: The New Science of Networks* (2002), chapter 1 (the book was not consulted
directly; every fact below is checked against the sources listed at the end).
Scene file: `episodes/I058_konigsberg_bridges.py` (scenes `SevenBridges`, `SevenBridgesShort`, `SevenBridgesThumb`).
The map is a schematic of the four land areas and seven bridges, not to scale. The walk count (372 walks that set off
and keep going until stuck, each direction counted; the longest crosses 6 bridges) is computed in the scene file by
trying every walk, and checked with `assert`s, as is the letter count 3 + 2 + 2 + 2 = 9 > 8.

## Narration

1. Science Stories. The seven bridges of Königsberg.
2. In August 1735, at the Academy of Sciences in Saint Petersburg, a twenty-eight-year-old Leonhard Euler presented the solution to a puzzle.
3. It came from Königsberg, a city on the river Pregel, far to the west.
4. The river split around an island, and seven bridges joined four pieces of land.
5. The puzzle: can you take a walk that crosses every bridge exactly once?
6. Euler had been told that no one had shown it could be done, or that it couldn't.
7. He called the question banal. But it caught his attention, because neither geometry, nor algebra, nor even the art of counting seemed enough to solve it.
8. The obvious approach is to try. Start on one bank, cross a bridge, and keep going, never using a bridge twice.
9. Six bridges in, you're stuck. The last bridge is across the river, and every way there is used up.
10. Today a computer can try every walk. There are three hundred and seventy-two ways to set off and keep going until you're stuck. Not one gets past six bridges. But that shows only that it fails, not why.
11. The following March, Carl Ehler wrote from Danzig, asking for the solution and its proof, for himself and his friend Heinrich Kühn.
12. Euler replied that the solution was based on reason alone, and did not depend on any mathematical principle.
13. Here is his reasoning. Forget distances and shapes. All that matters is which land each bridge touches.
14. Euler gave the four lands the letters A, B, C and D.
15. Write a walk as the lands you step on. Each bridge you cross adds one more letter.
16. So a walk over all seven bridges is a word of exactly eight letters.
17. Now count. If land A had one bridge, the walk would name it once.
18. With three bridges, twice: in, out, and in again.
19. With five bridges, three times, wherever you start.
20. For an odd number of bridges, add one and halve it.
21. In Königsberg, the island, land A, has five bridges. So A must appear three times.
22. B, C and D each touch three bridges, so each must appear twice.
23. Three, plus two, plus two, plus two. That's nine letters. [pause] But the walk has only eight.
24. So the walk isn't just hard to find. [pause] It's impossible.
25. Nothing here is special to Königsberg. Count the bridges at each piece of land, and look at the odd counts.
26. If more than two lands have an odd count, no such walk exists. If exactly two do, it must start at one and end at the other. If none do, start anywhere.
27. Euler proved the first part, and stated the rest. The proof that the walk then always exists came from Carl Hierholzer, and was published after his death, in 1873.
28. The picture we draw today, with dots for land and lines for bridges, is not in Euler's paper. It first appeared in a book of mathematical recreations by W. W. Rouse Ball, in 1892.
29. But the idea was Euler's. Keep only what connects to what. Today we call that a graph, and Euler's bridges are often called the first result of graph theory.
30. The same question comes back whenever something must cover every link exactly once. A snowplough that wants to clear every street without driving any of them twice.
31. And some programs that piece DNA together from short fragments hunt for exactly this kind of walk.
32. Try it yourself. Draw your own neighbourhood as a graph: a dot for each junction, a line for each street.
33. Count the lines at each dot, and predict whether you can walk every street exactly once. Then try it with a pencil.
34. And a puzzle for you: which one new bridge would make the walk possible in Königsberg?
35. Euler never needed to walk the bridges. He only needed to count.

## Short

1. In 1735, Leonhard Euler took on a puzzle from Königsberg. Seven bridges joined four pieces of land.
2. Can you take a walk that crosses every bridge exactly once?
3. Try it. Cross, and keep crossing.
4. Six bridges in, you're stuck.
5. A computer can try all three hundred and seventy-two walks. Not one gets past six bridges.
6. Euler had no computer. He proved it could never work just by counting. But counting what?
7. The full story is on the channel.

## Revision, 2026-12-10 (owner's review in chat)

- "Euler's" was read as "Euler ess" in three lines (1:21-1:30 caption was fine; the audio at about 2:58, 3:12 and
  3:18). Cause: the kit's PRONOUNCE has "Euler" but not the possessive, so the "'s" was phonemised on its own as the
  letter S. Added "Euler's" to this episode's PRONOUNCE and checked the phonemes of every line.
- Line 24 rewritten as one flowing sentence with a pause ("So the walk isn't just hard to find. It's impossible."),
  per the Style Notes lesson on runs of short sentences.
- Subtitles now use the typographic apostrophe.
- Thumbnail v2: the puzzle as a question ("Can you cross every bridge just once?"), the map larger with the stuck
  walk, the bridge counts 5, 3, 3, 3 on the lands, the leftover bridge ringed with a red question mark, and Euler's
  count 3 + 2 + 2 + 2 = 9 > 8.

- Thumbnail v3 (owner asked for a better, more interesting one): "7 Bridges. 1 Walk?" over a big map with the real
  stuck walk, the leftover bridge ringed with a red question mark, an IMPOSSIBLE stamp and Euler's cameo ("proved it,
  1735"). Alternative challenge version: "Cross every bridge exactly once. Go." with "(Euler, 1735: you can't.)".

- Thumbnail v4 (owner shared the I011, I048 and I049 thumbnails as the model): the channel style. Left, the engraved
  map under a tangle of the real stuck walks (every other walk of four or more bridges, drawn faintly) with the
  video's walk in red and the leftover bridge ringed, an arrow down to the dots-and-lines graph with its counts and
  3 + 2 + 2 + 2 = 9 > 8 in red. Right, "Euler's Impossible Walk" (Walk in red), "7 bridges → 0 walks", "the puzzle
  that started graph theory", "Königsberg, 1735". The YouTube title now opens with the same words.

## Fact checks

- Euler presented his paper to the St Petersburg Academy on 26 August 1735 (Hopkins & Wilson; Wikipedia). It was
  published as "Solutio problematis ad geometriam situs pertinentis" in the Commentarii (volume dated 1736, actually
  published 1741). Euler had worked at the Academy since 1727 (Hopkins & Wilson). Born 15 April 1707, so aged 28
  (standard biography; not in the bridge sources).
- Seven bridges, four land areas, an island in the river Pregel; the city is now Kaliningrad and the river the Pregolya
  (Wikipedia; Paoletti; Hopkins & Wilson).
- Bridge counts 5, 3, 3, 3 and Euler's argument with capital letters for land areas and a route written as letters;
  seven bridges need eight letters; A must appear three times and B, C, D twice each, total nine (Euler's paragraphs
  2-9 as summarised by Paoletti and Hopkins & Wilson). We do not claim which of Euler's letters B, C, D is which bank;
  the video labels the island A, as in the argument.
- Marinoni letter, 13 March 1736: "I was informed that hitherto no-one had demonstrated the possibility of doing this,
  or shown that it is impossible" (Hopkins & Wilson, via Kraft); "This question is so banal, but seemed to me worthy of
  attention in that [neither] geometry, nor algebra, nor even the art of counting was sufficient to solve it"
  (Hopkins & Wilson, quoted by Paoletti). The on-screen quote shortens this with the bracketed "neither" kept as
  plain text.
- Ehler's letter, 9 March 1736, asking for the solution with a proof for himself and "our friend Kuhn" (Hopkins &
  Wilson via Kraft; paraphrased on screen and labelled as such). Ehler lived in Danzig (Wikipedia, "Carl Gottlieb
  Ehler"; he became its mayor only in 1741, so the video does not call him mayor). Heinrich Kühn is named as his friend
  in Wikipedia.
- Euler's reply, 3 April 1736: "the solution is based on reason alone, and its discovery does not depend on any
  mathematical principle" (Hopkins & Wilson translation, also on Wikipedia).
- Euler proved only that the walk is impossible when more than two land areas have an odd number of bridges; he stated
  the other cases; Hierholzer's proof that they suffice was published posthumously, Math. Ann. 6 (1873) (Wikipedia,
  "Eulerian path"; Kraft's bibliography). Hopkins & Wilson write "1871", the year Hierholzer died; we use the
  publication year 1873.
- Euler drew no graph; the dots-and-lines Königsberg graph first appeared in W. W. Rouse Ball, Mathematical Recreations
  and Problems of Past and Present Times (1892) (Hopkins & Wilson).
- "The first theorem of graph theory": Wikipedia; the video says "often called".
- Snowplough: a 3 x 3 block grid has 8 junctions where three streets meet, so some street must be driven twice (our
  illustration, computed and asserted in the scene file).
- DNA: Eulerian-path assembly of short reads (Pevzner, Tang & Waterman, PNAS 2001; Compeau, Pevzner & Tesler, Nature
  Biotechnology 2011). The video says "some programs".
- Not used: the story that townspeople tried the walk on Sunday strolls (Paoletti calls it lore; Hopkins & Wilson say
  "it is claimed"); the fate of the bridges in the Second World War (sources disagree on how many survive); the 1875
  bridge mentioned only by Paoletti.
- Puzzle answer (for the pinned comment): all four land areas have an odd count, so any one new bridge between two
  different land areas leaves exactly two odd, and the walk becomes possible, starting and ending at the other two.

## Sources

- B. Hopkins and R. J. Wilson, "The Truth about Königsberg", College Mathematics Journal 35 (2004) 198-207, reprinted
  with H. Kraft's notes: https://bez.unibas.ch/fileadmin/user_upload/bez/Koenigsberg.pdf (catalogue entry:
  https://maa.org/node/113964)
- T. Paoletti, "Leonard Euler's Solution to the Königsberg Bridge Problem", MAA Convergence 3 (2006):
  https://old.maa.org/node/116597 and https://www.maa.org/book/export/html/116599
- Wikipedia, "Seven Bridges of Königsberg": https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg
- Wikipedia, "Eulerian path": https://en.wikipedia.org/wiki/Eulerian_path
- Wikipedia, "Carl Gottlieb Ehler": https://en.wikipedia.org/wiki/Carl_Gottlieb_Ehler
- P. A. Pevzner, H. Tang and M. S. Waterman, "An Eulerian path approach to DNA fragment assembly", PNAS (2001):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC55524
- P. E. C. Compeau, P. A. Pevzner and G. Tesler, "How to apply de Bruijn graphs to genome assembly", Nature
  Biotechnology (2011): https://www.nature.com/articles/nbt.2023
