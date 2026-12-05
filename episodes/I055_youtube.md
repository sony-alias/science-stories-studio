# I055 Langton's Ant: YouTube details

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I055-20261204/I055_langtons_ant.mp4
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I055-20261204/I055_thumb.png
Length 3:16 · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (26 of 26 lines)
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I055-20261204/I055_short.mp4 (0:36 · 1080×1920 · narration check passed, 6 of 6 lines)

## Title (67 characters, the limit is 100)

Langton's Ant: The Two-Rule Puzzle Mathematicians Still Can't Crack

Revised 2026-12-05 for more intrigue, after the channel's first six videos: the best performers (Shannon's Shortcut, The Letter to Hardy, Feigenbaum's Number) pair a humble start with a big result, and the whole title fits in about 70 characters, which is what the video grid shows before cutting it off (Feigenbaum's was cut). This title leads with the open question (no one has proved every start ends on a highway).

Other options:
- Langton's Ant: How Two Rules Build a Road No One Saw Coming (59)
- Langton's Ant: Two Rules, 10,000 Steps of Chaos, Then Order (59)
- An Ant With Two Rules Hides a Computer and an Unsolved Puzzle (61)
- Earlier draft: Langton's Ant: Two Rules, Ten Thousand Steps of Chaos, Then a Road (66)

## Description (copy everything between the lines)

Laid out like the posted I011 description (2 Dec 2026): story, "This video follows", sources, what is illustrative, channel line, hashtags. The Try it yourself step is in the pinned comment below instead.

---
In 1986, Chris Langton was a graduate student at the University of Michigan with an unusual question: could simple rules, run on a machine, produce something that behaves like life? He described one of the simplest creatures you could imagine, an ant on a grid of white squares. On a white square it turns right, on a black square it turns left, and either way it flips the colour of the square and steps forward. For a few hundred steps it draws tidy, often symmetrical patterns; then it makes an irregular mess for thousands of steps; and after 9,977 steps it starts building a road that never ends.

This video follows that story from Langton's years as a hospital orderly in Boston, where he watched John Conway's Game of Life run on a computer, through the ant's three phases, every one computed from the two rules. It shows the highway's repeating cycle of 104 steps, three other starting patterns that also end on highways, and why no one has yet proved that every start does. It also covers the 2002 result by Anahí Gajardo, Andrés Moreira and Eric Goles that the ant's path can compute any logic circuit, Langton's first workshop on artificial life at Los Alamos in 1987 and his idea of the edge of chaos, and why it matters now: simple local rules do not promise simple behaviour.

Story after M. Mitchell Waldrop, Complexity: The Emerging Science at the Edge of Order and Chaos (1992). Sources: Christopher G. Langton, "Studying Artificial Life with Cellular Automata", Physica D (1986); Anahí Gajardo, Andrés Moreira and Eric Goles, "Complexity of Langton's Ant", Discrete Applied Mathematics (2002); Christopher G. Langton, "Computation at the Edge of Chaos", Physica D (1990); Kevin Kelly, Out of Control (1994); Eric W. Weisstein, "Langton's Ant", MathWorld; Wikipedia, "Langton's ant" and "Christopher Langton".

The silhouettes are stylised, not likenesses; the logic circuit is a schematic; every ant pattern on screen is computed from the two rules, and the three extra starting patterns are random starts we ran ourselves.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#langtonsant #cellularautomata #complexity #mathematics
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 Langton's Ant
0:05 Chris Langton and his question
0:43 The ant and its two rules
1:00 The obvious guess, and the first few hundred steps
1:13 Chaos
1:27 The highway
1:40 The puzzle: you have to run it
2:05 A computer in disguise
2:20 Los Alamos and the edge of chaos
2:37 Why it matters
2:48 Try it yourself
3:03 Ending

## Source links (for your records or a pinned comment; not in the description)

- https://www.gwern.net/doc/cs/cellular-automaton/1986-langton.pdf (Langton 1986, doi:10.1016/0167-2789(86)90237-X)
- https://arxiv.org/abs/nlin/0306022 (Gajardo, Moreira and Goles; Discrete Appl. Math. 117 (2002) 41–50)
- https://kk.org/outofcontrol/ch17-f.html
- https://mathworld.wolfram.com/LangtonsAnt.html
- https://en.wikipedia.org/wiki/Langton%27s_ant
- https://en.wikipedia.org/wiki/Christopher_Langton
- https://www.edge.org/memberbio/christopher_g_langton

## Tags (478 of 500 characters, counted the way YouTube does: tags with spaces count two extra)

Langton's ant,Langtons ant,Chris Langton,cellular automata,cellular automaton,artificial life,emergence,emergent behavior,edge of chaos,complexity,complex systems,chaos theory,order from chaos,self-organization,simple rules complex behavior,Game of Life,Conway's Game of Life,Turing complete,universal computation,unsolved math problems,math mystery,Santa Fe Institute,science story,math explained,Python simulation,coding challenge

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: the narration lines are in episodes/I055_script.md. You can paste them and use YouTube's auto-sync, or keep the burnt-in subtitles alone.
- Playlist: Complexity and systems (alongside I048 Lorenz's Coffee Break, I049 Feigenbaum's Number, I051 Huygens' Clocks and I053 The Wobbly Bridge)
- Licence: Standard YouTube Licence
- End screen: link I048 Lorenz's Coffee Break as the next video (simple deterministic rules, unpredictable behaviour)

## Pinned comment (Try it yourself)

Try it yourself: code Langton's ant in Python.

grid = set()          # the black squares
x, y, d = 0, 0, 0     # d: 0 up, 1 right, 2 down, 3 left
for step in range(11000):
    if (x, y) in grid: d = (d - 1) % 4; grid.remove((x, y))
    else:              d = (d + 1) % 4; grid.add((x, y))
    x += [0, 1, 0, -1][d]; y += [1, 0, -1, 0][d]

Plot the squares in grid and you will see the highway leaving the tangle. Then change the start: put a few squares in grid before the loop and count how many steps your ant takes to find its highway. Post your starting squares and your number. Can you find a start that takes longer than 10,000 steps?

## Short

Upload the full video first, then the Short, so the Short can link to it.

Title (50 characters): This Ant Has Only Two Rules. Watch What It Builds.

Other options:
- Two Rules. 10,000 Steps of Chaos. Then This.
- Nobody Can Prove Where This Ant Ends Up
- Earlier draft: Two Rules, 9,977 Steps, and Then a Road

Description (copy everything between the lines)

---
In 1986 Chris Langton invented an ant with two rules: turn right on white, turn left on black. After nearly ten thousand steps of chaos, it starts building a road and never stops. Does every start end on a road? Nobody has proved it. The full story is in "Langton's Ant: The Two-Rule Puzzle Mathematicians Still Can't Crack" on the channel.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#langtonsant #emergence #mathematics #shorts
---

Tags (202 characters): Langton's ant,Langtons ant,cellular automata,emergence,chaos theory,order from chaos,unsolved math problems,math mystery,Game of Life,simple rules,coding,math shorts,science shorts

Settings
- Related video: Langton's Ant: The Two-Rule Puzzle Mathematicians Still Can't Crack (the full video). This shows a link to it on the Short.
- Category Education · not made for kids · same "altered or synthetic content" answer as the full video.
- Thumbnail (cover frame): about 0:20-0:22, where the highway is leaving the tangle and the step counter reads over 10,000. Avoid 0:23-0:27, where the "no road" card covers the tip of the highway.

Pinned comment: Two rules, and nobody has proved where they lead. Code the ant in a few lines (the code is pinned under the full video), change the start, and tell us how many steps your ant took to find its road.

## Instagram Reel (the same Short file works)

Caption: An ant with two rules: turn right on white, left on black, flip the square, step forward. For nearly ten thousand steps it makes a mess. Then it builds a road, forever. Nobody has proved every start ends that way. Full story on YouTube: Ideas, Figured Out.
Hashtags: #langtonsant #cellularautomata #emergence #mathematics #coding
