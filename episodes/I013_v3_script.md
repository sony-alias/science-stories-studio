# I013 v3 · Theseus, the Mouse That Learned a Maze (shipped release)

Scene file: `episodes/I013_theseus_mouse_v3.py`, scene `TheseusMouse`. Voice speed 0.93 throughout, no per-line
speed overrides. Earlier versions are kept as read-only references: `episodes/I013_script.md` (v1) and
`episodes/I013_v2_script.md` (v2). Sources and checked facts are unchanged from `episodes/I013_script.md`. Lines
marked **(new in v3)** differ from v2. The exploration-versus-exploitation lines are an analogy, said as one; they
claim no link between Shannon's mouse and reinforcement learning research.

## Narration


### The Mouse

1. In 1952, Bell Labs made a short film about a mouse. It's put down in a maze it has never seen, and it starts bumping into walls.
2. It bumps, backs up, turns, and tries again. And eventually, it finds the goal.
3. Then it's put back where it started. And this time, it runs straight to the goal, without a single wrong turn.
4. That would be impressive for a real mouse. But this one is made of wood, with a magnet inside, and whiskers of copper wire.
5. Its brain isn't in its head at all. Instead, it sits under the floor.
6. The brain is made of about seventy-five relays. Each relay is a switch that an electromagnet flips.
7. Those switches can't see, and they can't think.
8. So how, exactly, could a pile of switches learn its way through a maze?
9. The man who built it was Claude Shannon. In 1948, he'd written the paper that founded information theory.
10. In 1950 he built this maze at home, with help from his wife, Betty. She was a mathematician at Bell Labs too.
11. He named the mouse Theseus, after the Greek hero who went into the labyrinth of Crete. In the myth, Theseus found his way back out by following a thread.
12. Shannon's mouse carries no thread. Whatever it learns has to be written into those switches.

### The Hand Trick

13. Let's begin with a trick most of us learned as children. Put one hand on a wall. Then never ever let it go. **(new in v3)**
14. In a lot of mazes, that works! Keep following the wall, and sooner or later, you'll visit every place it touches. **(new in v3)**
15. Now, look at where Shannon could put the goal. It sits on a pin, and you can plug that pin into any of the twenty-five squares. Even the middle ones.
16. If the walls around the goal don't touch the outer wall, your hand never reaches them. You walk the same loop forever.
17. And there's a second problem. Even when the trick works, the second run is exactly as slow as the first, because a hand remembers nothing.
18. Shannon wanted a machine that could solve any maze, and get faster with practice. For that, it needed memory.

### Memory

19. Here's what Shannon's mouse remembers. For every square, just one thing. The direction it took the last time it left that square.
20. There are four directions to choose from. Two switches, each on or off, give exactly four combinations.
21. So each square gets two relays. Twenty-five squares need fifty of them, and that's the mouse's whole memory.
22. Now the rule for exploring. Let's watch it on a tiny maze, just three squares by three.
23. When the mouse enters a square, it looks up the arrow stored there and turns it a quarter turn, counterclockwise. That's its first guess.
24. If its whisker touches a wall, the mouse goes back to the middle of the square. Then it turns another quarter.
25. Whenever it leaves a square, the relays store that exit. The new arrow overwrites the old one.
26. There's one more rule. If that first guess points back the way it came, the mouse skips it, and turns once more.
27. Now let it run. Each time the mouse leaves a square, one arrow changes.
28. Look at the bottom middle square. Its arrow now points west, back toward a dead end.
29. On its next pass, the mouse leaves that square heading east. The arrow into the dead end is overwritten.
30. So mistakes don't pile up. Each square keeps only its latest exit, and the latest exits point the way forward.
31. Shannon found that skipping the way back mattered. Without it, the search took about three times as long.
32. And he said this rule would solve any maze, even one with loops, like the island that beat the hand trick.

### The Way Home

33. Now back to the big maze, with the goal on its island. Here's the first run again, every bump included.
34. It took the mouse twenty-six moves, and twenty-two bumps, to find the goal.
35. When it reaches the goal, a relay locks in, and the mouse changes strategy. From now on, its first choice in every square is simply the stored arrow.
36. But why should following old arrows lead anywhere useful?
37. Think about what each arrow means. It's the last way the mouse ever left that square, on its way to the goal.
38. Follow an arrow, and you land in a square the mouse left even later. Every step moves you forward in time, so you can never come round in a circle.
39. And the final square, where the mouse stops, is the goal itself. So the arrows have to lead there.
40. That's the second run. Eight moves, no bumps, and not one detour into a dead end.
41. In Shannon's real maze, Bell Labs said the second run took twelve to fifteen seconds, without a single false move.
42. And if you start the mouse somewhere it has never been, it explores until it reaches a square it knows. From there, it runs straight home.

### Neurosis

43. But there's a catch. The arrows only describe the maze as it was.
44. In March 1951, Shannon showed the mouse to a meeting of scientists in New York. He moved the walls so that its old arrows led round in a circle.
45. The mouse went round, and round, and round. Shannon called it a vicious circle. One listener called it a neurosis.
46. Shannon had built in a cure. The relay circuit included a counter that watched for the loop. At the twenty-fourth count, the mouse broke out. **(new in v3)**
47. That's about six times round the circle. Then it drops back to the exploring rule, which can always find a way.
48. Memory makes the mouse fast. But it's the counter, the willingness to forget, that keeps it from getting stuck when the world changes.
49. Today's learning machines face the same trade-off. Researchers call it exploration versus exploitation. **(new in v3)**
50. Exploiting means using what you already know. Exploring means trying something new. **(new in v3)**
51. Lean too hard on what it remembers, and a learning machine can circle a stale habit, like the mouse in its loop. **(new in v3)**

### Today

52. Theseus still exists. It no longer works, but it's part of the MIT Museum's collection.
53. Its idea kept running. In 1977, the magazine IEEE Spectrum announced a contest for tiny robot mice that solve a maze on their own.
54. The first finals were held in New York in 1979. The standard maze is sixteen squares by sixteen, with the goal in the middle.
55. Many competition mice use versions of a method called flood fill. It works out how far every square is from the goal, like water spreading outwards.
56. In 2018, a researcher at AT&T Labs told MIT Technology Review that Theseus inspired the whole field of AI. That's a big claim, but it was one of the earliest machines to learn from its own mistakes.
57. Try it yourself. Draw a five by five maze on squared paper, and put the goal on an island in the middle.
58. First, trace it with one finger on the wall, and watch the hand trick fail. Then sketch Shannon's rule with a pencil, one arrow per square, and count your moves on the first run and the second. **(new in v3)**
59. If you'd like to build it, a small wheeled robot with two touch switches can follow a wall. The real challenge is giving it Shannon's arrows.
60. Theseus, in the myth, needed a thread to find his way home. Shannon's mouse wove its thread into the floor, one arrow at a time.
61. If you enjoyed this, liking the video and subscribing helps more people find these stories. **(new in v3)**

## Short

Unchanged from v1 (see `episodes/I013_script.md`).
