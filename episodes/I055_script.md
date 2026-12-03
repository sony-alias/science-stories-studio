# I055 Langton's Ant: Two Rules, Ten Thousand Steps

Story after M. Mitchell Waldrop, *Complexity: The Emerging Science at the Edge of Order and Chaos* (1992).
Scene file: `episodes/I055_langtons_ant.py` (scenes `LangtonsAnt`, `LangtonsAntShort`, `LangtonsAntThumb`).
Every ant pattern on screen is computed by running the real rules in the scene file; the step numbers are
checked there with `assert`s (highway from step 9,977, period 104, shift two squares diagonally).

## Narration

1. Science Stories. Langton's ant.
2. In the nineteen-eighties, Chris Langton was a graduate student at the University of Michigan, with an unusual question.
3. Years before, working as a hospital orderly in Boston, he had watched John Conway's Game of Life run on a computer: dots on a screen that seemed to move like living things.
4. It struck him that the pattern mattered, not the machine. As he later put it, the hardware didn't matter.
5. A hang-gliding crash once broke thirty-five of his bones. Recovering, he said, felt like a mind growing back.
6. His question: could simple rules, run on a machine, produce something that behaves like life?
7. In 1986, he described one of the simplest creatures you could imagine. An ant, on a grid of white squares.
8. On a white square, the ant turns right. On a black square, it turns left.
9. Either way, it flips the colour of the square, and steps forward. That is all.
10. What should two rules this simple do? Surely something simple. A loop, perhaps, or a neat repeating shape.
11. And for the first few hundred steps, that is what you see. Small, tidy, often symmetrical patterns.
12. Then it falls apart. For thousands of steps, the ant wanders and builds an irregular mess, with no pattern you can see.
13. Keep watching. After nine thousand, nine hundred and seventy-seven steps, something changes.
14. The ant starts building a road. The same hundred and four steps, over and over, each time carrying it two squares along a diagonal.
15. It never stops. The road runs on forever.
16. Here is the puzzle. The rules say nothing about roads, or about ten thousand steps. To find out what the ant will do, you have to run it.
17. Start the ant on other patterns of black squares, and every finite start people have tried ends on a highway. But no one has proved that it always will.
18. What has been proved is smaller: the ant can never stay trapped inside a finite region.
19. And in 2002, Anahí Gajardo, Andrés Moreira and Eric Goles showed that, with the right starting pattern, the ant's path can compute any logic circuit. In principle, the ant is a universal computer.
20. In September 1987, Langton gathered scientists at Los Alamos for the first workshop on artificial life.
21. He argued that life-like complexity is found at the boundary between frozen order and chaos. He called it the edge of chaos.
22. Why does this matter now? Simple local rules do not promise simple behaviour. In traffic, in markets and in software, small rules can add up to surprises.
23. Try it yourself. Code Langton's ant. It takes only a handful of lines.
24. Then change the start. Scatter a few black squares, and count how long the ant takes to find its highway. Or give it a third colour, and see what it builds.
25. Two rules, ten thousand steps of mess, and then a road. Nobody told the ant to build it.

(Line 17's on-screen panels are three starts we ran ourselves; their highway steps are printed on screen and
checked in the scene file.)

## Short

1. In 1986, Chris Langton invented an ant with just two rules.
2. On a white square, turn right. On a black square, turn left. Flip the colour, and step forward.
3. For a few hundred steps, you get tidy patterns. Then thousands of steps of chaos.
4. Then, after nine thousand, nine hundred and seventy-seven steps, it starts building a road, and it never stops.
5. Nothing in the two rules says road. You only find it by running them.
6. Does every start end on a road? Nobody has proved it. The full story is on the channel.

## Fact checks

| Claim | Source |
|---|---|
| Rules: white, turn 90° clockwise; black, turn 90° anticlockwise; flip colour; move forward | Wikipedia, Langton's ant; MathWorld |
| Invented by Langton in 1986; paper "Studying artificial life with cellular automata", Physica D 22 (1986) 120–149 | Wikipedia, Langton's ant; Gwern copy of the paper |
| Made while a graduate student at the University of Michigan; PhD thesis "Computation at the edge of chaos" (Michigan, 1990) | Wikipedia, Christopher Langton |
| Hospital orderly at Massachusetts General Hospital (Boston); Conway's Game of Life on the computer | Kevin Kelly, *Out of Control* (1994), ch. 17 |
| "The hardware didn't matter." (Langton, quoted by Kelly) | Kelly, *Out of Control*, ch. 17 |
| Hang-gliding crash at Grandfather Mountain broke 35 bones; recovery felt like "growing a mind" (his words: "I had a personal experience of what growing a mind feels like") | Kelly, *Out of Control*, ch. 17. Year not stated there, so the script gives none. |
| Simple, often symmetric patterns for the first few hundred moves; then irregular; highway from step 9,977; 104-step period | Wikipedia, Langton's ant; confirmed by our own simulation |
| Highway moves the ant two squares diagonally each period | MathWorld; confirmed by our own simulation |
| All tested finite starts converge to a highway; not proven | Wikipedia; MathWorld ("remains formally unproved") |
| The trajectory is always unbounded (cannot stay in a finite region) | Wikipedia (Bunimovich and Troubetzkoy 1992, J. Stat. Phys. 67, 289–302; attribution disputed on the page, so no names are given) |
| Gajardo, Moreira and Goles: the ant's trajectory can calculate any Boolean circuit; universality | arXiv nlin/0306022 abstract; Discrete Applied Mathematics 117 (2002) 41–50 |
| First artificial life workshop, Los Alamos, September 1987, organised by Langton | Wikipedia, Christopher Langton; Edge biography |
| "Edge of chaos" as Langton's term for the boundary between order and chaos | Langton, "Computation at the edge of chaos", Physica D 42 (1990); thesis title (Wikipedia) |

Uncertain, so left out: the year of the hang-gliding accident; whether the hospital years came before or after
the accident (the script orders neither); any quotation of Langton about the ant itself (none found).

## Sources

- M. Mitchell Waldrop, *Complexity: The Emerging Science at the Edge of Order and Chaos* (Simon & Schuster, 1992): the book behind the story.
- C. G. Langton, "Studying artificial life with cellular automata", Physica D 22 (1986) 120–149. https://www.gwern.net/doc/cs/cellular-automaton/1986-langton.pdf
- Wikipedia, "Langton's ant". https://en.wikipedia.org/wiki/Langton%27s_ant
- Wikipedia, "Christopher Langton". https://en.wikipedia.org/wiki/Christopher_Langton
- E. W. Weisstein, "Langton's Ant", MathWorld. https://mathworld.wolfram.com/LangtonsAnt.html
- K. Kelly, *Out of Control* (1994), chapter 17. https://kk.org/outofcontrol/ch17-f.html
- A. Gajardo, A. Moreira, E. Goles, "Complexity of Langton's ant", Discrete Applied Mathematics 117 (2002) 41–50; arXiv nlin/0306022. https://arxiv.org/abs/nlin/0306022
- Edge, biography of Christopher G. Langton. https://www.edge.org/memberbio/christopher_g_langton
