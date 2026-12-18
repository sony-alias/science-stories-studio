# I013 · Theseus, the Mouse That Learned a Maze

Book: Jimmy Soni and Rob Goodman, *A Mind at Play: How Claude Shannon Invented the Information Age*
(New York: Simon & Schuster, 2017). Told in our own words; the book was not consulted directly tonight, so every
fact below was checked against the sources listed at the end.
Field: Engineering. Scene file: `episodes/I013_theseus_mouse.py`, scene `TheseusMouse`
(Short `TheseusShort`, thumbnails `TheseusThumb` / `TheseusThumbB`). Voice speed 0.93.

## Narration


### The Mouse

1. In 1952, Bell Labs made a short film about a mouse. It's put down in a maze it has never seen, and it starts bumping into walls.
2. It bumps, backs up, turns, and tries again. And eventually, it finds the goal.
3. Then it's put back where it started. And this time, it runs straight to the goal, without a single wrong turn.
4. That would be impressive for a real mouse. But this one is made of wood, with a magnet inside, and whiskers of copper wire.
5. Its brain isn't in its head at all. It's under the floor, and it's made of about seventy-five relays. A relay is a switch that an electromagnet flips.
6. So that's the puzzle. How can a pile of switches, with no eyes and no brain, learn its way through a maze?
7. The man who built it was Claude Shannon. In 1948, he'd written the paper that founded information theory.
8. In 1950 he built this maze at home, with help from his wife, Betty. She was a mathematician at Bell Labs too.
9. He named the mouse Theseus, after the Greek hero who went into the labyrinth of Crete. In the myth, Theseus found his way back out by following a thread.
10. Shannon's mouse carries no thread. Whatever it learns has to be written into those switches.

### The Hand Trick

11. Let's begin with the trick most of us learned as children. Put one hand on a wall. Then never, ever let go.
12. In a lot of mazes, that works. Keep following the wall, and sooner or later, you'll visit every place it touches.
13. Now, look at where Shannon could put the goal. It sits on a pin, and you can plug that pin into any of the twenty-five squares. Even the middle ones.
14. If the walls around the goal don't touch the outer wall, your hand never reaches them. You walk the same loop forever.
15. And there's a second problem. Even when the trick works, the second run is exactly as slow as the first, because a hand remembers nothing.
16. Shannon wanted a machine that could solve any maze, and get faster with practice. For that, it needed memory.

### Memory

17. Here's what Shannon's mouse remembers. For every square, just one thing. The direction it took the last time it left that square.
18. There are four directions to choose from. Two switches, each on or off, give exactly four combinations.
19. So each square gets two relays. Twenty-five squares need fifty of them, and that's the mouse's whole memory.
20. Now the rule for exploring. Let's watch it on a tiny maze, just three squares by three.
21. When the mouse enters a square, it looks up the arrow stored there and turns it a quarter turn, counterclockwise. That's its first guess.
22. If its whisker touches a wall, the mouse goes back to the middle of the square. Then it turns another quarter.
23. Whenever it leaves a square, the relays store that exit, writing over whatever was there.
24. There's one more rule. If that first guess points back the way it came, the mouse skips it, and turns once more.
25. Now let it run. Each time the mouse leaves a square, one arrow changes.
26. Shannon found that skipping the way back mattered. Without it, the search took about three times as long.
27. And he said this rule would solve any maze, even one with loops, like the island that beat the hand trick.

### The Way Home

28. Now back to the big maze, with the goal on its island. Here's the first run again, every bump included.
29. It took the mouse twenty-six moves, and twenty-two bumps, to find the goal.
30. When it reaches the goal, a relay locks in, and the mouse changes strategy. From now on, its first choice in every square is simply the stored arrow.
31. But why should following old arrows lead anywhere useful?
32. Think about what each arrow means. It's the last way the mouse ever left that square, on its way to the goal.
33. Follow an arrow, and you land in a square the mouse left even later. Every step moves you forward in time, so you can never come round in a circle.
34. And the final square, where the mouse stops, is the goal itself. So the arrows have to lead there.
35. That's the second run. Eight moves, no bumps, and not one detour into a dead end.
36. In Shannon's real maze, Bell Labs said the second run took twelve to fifteen seconds, without a single false move.
37. And if you start the mouse somewhere it has never been, it explores until it reaches a square it knows. From there, it runs straight home.

### Neurosis

38. But there's a catch. The arrows only describe the maze as it was.
39. In March 1951, Shannon showed the mouse to a meeting of scientists in New York. He moved the walls so that its old arrows led round in a circle.
40. The mouse went round, and round, and round. Shannon called it a vicious circle. One listener called it a neurosis.
41. Shannon had built in a cure. A counter in the relays watches for the loop, and at the twenty-fourth count, the mouse breaks out.
42. That's about six times round the circle. Then it drops back to the exploring rule, which can always find a way.
43. Memory makes the mouse fast. But it's the counter, the willingness to forget, that keeps it from getting stuck when the world changes.

### Today

44. Theseus still exists. It no longer works, but it's part of the MIT Museum's collection.
45. Its idea kept running. In 1977, the magazine IEEE Spectrum announced a contest for tiny robot mice that solve a maze on their own.
46. The first finals were held in New York in 1979. The standard maze is sixteen squares by sixteen, with the goal in the middle.
47. Many competition mice use versions of a method called flood fill. It works out how far every square is from the goal, like water spreading outwards.
48. In 2018, a researcher at AT&T Labs told MIT Technology Review that Theseus inspired the whole field of AI. That's a big claim, but it was one of the earliest machines to learn from its own mistakes.
49. Try it yourself. Draw a five by five maze on squared paper, and put the goal on an island in the middle.
50. First, trace it with one finger on the wall, and watch the hand trick fail. Then play Shannon's rule with a pencil, one arrow per square, and count your moves on the first run and the second.
51. If you'd like to build it, a small wheeled robot with two touch switches can follow a wall. The real challenge is giving it Shannon's arrows.
52. Theseus, in the myth, needed a thread to find his way home. Shannon's mouse wrote its thread into the floor, one arrow at a time.

## Short

1. In 1950, Claude Shannon built a mouse that learns a maze. On its first run, it bumps into wall after wall.
2. Its brain is about seventy-five relays under the floor. And each square of the maze remembers just one thing.
3. Then it's put back at the start. This time, it runs straight to the goal, with no bumps and no wrong turns.
4. Bell Labs said its second run took twelve to fifteen seconds, without a single false move.
5. Just one stored direction per square. So how can that be enough to find the way home, every time?
6. The answer fits in one small idea. The full story is on the channel.

## What is reconstruction or illustration

- The 5 x 5 maze is our own layout, not the one in Shannon's maze or the 1952 film. The mouse on screen follows
  Shannon's rules as his 1951 transcript states them, simulated exactly in the episode file; the move and bump
  counts (26 and 22 on the first run, 8 on the second) are computed and asserted there.
- The starting state of the relays (every arrow north) is our assumption; the transcript doesn't say.
- Which on/off pattern of the two relays stands for which direction is an illustration.
- The four-square loop is an illustration of Shannon's 1951 demonstration, not his layout. The counter value 24 and
  'about six times' are his figures.
- The 16 x 16 maze and its flood fill are a random illustration, not a contest maze.
- Silhouettes are stylised, not likenesses.

## Checked facts

- Theseus built in 1950 (MIT Technology Review 2018; cyberneticzoo). Shannon built it at home with help from his
  wife Betty, a mathematician at Bell Labs (MIT Technology Review 2018).
- Wooden mouse with a bar magnet inside and copper-wire whiskers, moved by an electromagnet on a motor carriage under
  the floor (MIT Technology Review 2018; Time, 19 May 1952).
- 5 x 5 = 25 squares, movable partitions; the goal on a pin in a jack in any square; 'about seventy-five relays';
  two relays per square storing the last exit direction; counterclockwise choices, first turn skipping the entry
  direction ('about three times as long' without it); on a partition, back to the centre and turn; a relay locks in
  at the goal and the goal strategy takes the stored direction first; from an unknown square it explores until it
  reaches a familiar square; the exploration strategy solves any maze, 'simply or multiply connected'; the 'vicious
  circle' demonstration, 'A neurosis' from a listener, the counter that stops it 'at the twenty-fourth count', 'about
  six times' round (Shannon, Presentation of a Maze-Solving Machine, 1951 transcript).
- Eighth cybernetics conference, 15-16 March 1951, New York (Wikipedia, Macy conferences; cyberneticzoo names the
  Eighth Conference on Cybernetics as where the paper was given).
- Bell Labs film shot in 1952 (MIT Technology Review). Second run 'without a single false move' in '12 to 15
  seconds' (Bell Labs release quoted by the MIT Museum; Time gives 'twelve to 15 seconds').
- Named after the Greek hero of the Cretan labyrinth (Time 1952). The thread is the standard myth (Ariadne's).
- The original maze no longer functions and is in the MIT Museum's collection (MIT Technology Review 2018).
- Micromouse announced by IEEE Spectrum in 1977, first finals in New York in 1979, standard maze 16 x 16 with the
  goal in the centre (IEEE Spectrum 2014; Wikipedia, Micromouse). Competition mice use variations of flood fill
  (Wikipedia, Micromouse).
- 'inspired the whole field of AI': Gilbert of AT&T Labs, quoted in MIT Technology Review (2018). Presented as his
  claim; 'one of the earliest machines to learn from its own mistakes' is our hedged wording.
- Shannon 1916-2001; 'A Mathematical Theory of Communication', 1948.
- The wall-follower failure and the 'arrows always point forward in time' argument are checked in code on our maze
  (asserts in the episode file).

## Sources

- C. E. Shannon, "Presentation of a Maze-Solving Machine", Transactions of the Eighth Conference on Cybernetics (1951): https://aitopics.org/download/classics:9CD65266
- "Science: Mouse with a Memory", Time, 19 May 1952: https://time.com/archive/6618783/science-mouse-with-a-memory
- "Mighty Mouse", MIT Technology Review, 19 December 2018: https://www.technologyreview.com/2018/12/19/138508/mighty-mouse/
- MIT Museum, "Claude Elwood Shannon with 'Theseus'": https://mitmuseum.mit.edu/collections/object/GCP-00023020
- cyberneticzoo, "1950 – Maze-Solving Mouse – Claude Shannon": https://cyberneticzoo.com/mazesolvers/1951-maze-solving-mouse-claude-shannon-american/
- Wikipedia, "Macy conferences": https://en.wikipedia.org/wiki/Macy_conferences
- D. Christiansen, "The Amazing Micromouse Contest", IEEE Spectrum, 2014: https://spectrum.ieee.org/the-amazing-micromouse-contest
- Wikipedia, "Micromouse": https://en.wikipedia.org/wiki/Micromouse
- D. Kalat, "Nervous System: Claude Shannon's Magic Mouse", BRG, 2019: https://www.thinkbrg.com/insights/publications/nervous-system-claude-shannons-magic-mouse/
