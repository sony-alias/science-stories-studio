# I074 The Principle of Optimality: how Richard Bellman learned to plan backwards (dark-mode rebuild)

Dark-mode rebuild, 2026-12-18, after the owner's brief and approved storyboard. The film is pure black, with a faint
dot grid and simulated glow. Colours keep one meaning throughout:
- gold: Bellman values and the optimal route
- coral: greedy traps and warnings
- emerald: the exit and the goal
- violet: dimensionality and AI
- ice blue: active structure

A six-node chapter tracker sits bottom-left. There are no burnt-in subtitles, so the narration below goes up as YouTube
captions. The shots flow into each other:
- the chess board morphs into the 5x5 dungeon
- all 70 routes flash, then the frame zooms out to 10x10 and 20x20
- the maze folds into the 3x3 dungeon, which grows into the 5x5 sweep
- the hourglass and the 400-dot clock appear side by side
- an isometric extrusion shows potions (250) and keys (2,500), then tiles out to 2.5x10^11
- the dungeon cells become towns and then routers
- the dark 3x3 rooms are explored by a violet agent

Narration is the v3 audio unchanged, except:
- "Science Stories." is dropped from the opening line
- "red number(s)" becomes "gold number(s)" (or just "numbers" for the potion/key tables) to match the new palette
The paper-style v3 scene is kept in the file as `BellmanOptimalityPaper` (with `BellmanShortPaper`, `BellmanThumbPaper`).


v3 after the owner's review on 2026-12-18: a real pause between the RAND line and the chess beat; 'Bellman worked on problems like that' split into three lines; 'So the greedy plan fails.' / 'And trying every route is hopeless.' / a pause / 'Is there a third way?'; 'That room is the exit.' (not a bare 'The exit.'); no question at 'To find the route itself'; 'Even doing one sum every second'; keys explained ('keys for locked doors, anywhere from none to nine ... ten red numbers, one for each count of keys'); road numbers set off their lines; a pause before 'Here's the question'; the 'next in this series' teaser removed.

v2 after the owner's review on 2026-12-17: a chess hook before "multistage decision processes"; the toy grid recast
as a dungeon of 25 rooms that cost health (not a map, since routing comes later); "start at the end" built up as a
reveal, with a puzzle-book maze and a 3 x 3 dungeon filled in room by room; the big numbers made physical (about 1,100
years against under 7 minutes); the principle with Kierkegaard, Pierre Massé's reservoirs and its catch (the curse of
dimensionality, told with potions and keys); routing explained from scratch; a longer reinforcement-learning section
(learning the values, Q-learning, AlphaGo Zero, ANYmal, the Rubik's Cube hand, RLHF) and a teaser for the next episode.
The cadence fixes asked for (the Gross exchange, "trial and reward", the dimensionality line) are in the new wording.

Story after Richard Bellman, *Eye of the Hurricane: An Autobiography* (World Scientific, 1984). The book was not
consulted directly: its passages on the name (p. 159) and the principle (pp. 174-175) come from the excerpts in
S. Dreyfus, *Operations Research* 50(1), 2002. Scene file: `episodes/I074_bellman_optimality.py` (scenes
`BellmanOptimality`, `BellmanShort`, `BellmanThumb`).

Every number about the dungeons is computed in the scene file and checked with `assert`s: the 5 x 5 dungeon (greedy
31, 70 routes, best 18, the swept values); the 3 x 3 dungeon (greedy right, right, down = 12; every red number said
aloud: 1, 8, 3, 4, 9, 9, 7, 10, 9; best 9); C(38, 19) routes at one a second = about 1,120 years, 400 sums = 6 min 40 s;
25 x 10 = 250, x 10 = 2,500, x 10^10 = 250 billion; the road network (times 0, 2, 4, 5, 6, 7; best route 7 minutes).
The learning illustration (guesses after 1, 4 and 40 runs) is simulated in the file and settles on the true values.

## Narration

1. The principle of optimality.
2. In the autumn of 1950, a thirty-year-old mathematician named Richard Bellman was working at the RAND Corporation, a research centre for the US Air Force.
3. Think of a game of chess. A move that wins a piece now can lose you the whole game ten moves later. Every choice changes the choices still to come.
4. Bellman worked on problems like that.
5. They were chains of decisions, where each choice shapes the next one.
6. He called them multistage decision processes.
7. His first task, he later wrote, was to find a name for them. And that was harder than it sounds.
8. In his telling, the Secretary of Defense, Charles Wilson, had a pathological fear and hatred of the word research.
9. He chose programming, which then meant planning, not writing code.
10. And he added dynamic, because, he wrote, it's impossible to use the word dynamic in a pejorative sense.
11. It was, in his words, something not even a Congressman could object to.
12. It's a good story. But the dates don't quite fit.
13. Wilson only became Secretary of Defense in January 1953, and Bellman was already publishing on dynamic programming in 1952.
14. So memory may have polished the story. What isn't in doubt is the idea behind the name.
15. To see Bellman's idea, let's play a game.
16. You're in a dungeon of twenty-five rooms, laid out in a five by five grid.
17. You come in at the top left. The exit is at the bottom right.
18. The doors only open to the right, or downwards. Once you're through a door, there's no going back.
19. And every room has something in it that hurts. A trap, a monster, a swarm of bats.
20. The number in each room is how much health it costs you to pass through, the first room and the last included.
21. Your goal is to reach the exit losing as little health as possible. Which way should you go?
22. The obvious plan is to be greedy. In every room, step into the cheaper of the two rooms ahead.
23. A one. Then another one. Then another. It looks wonderful.
24. Then the rooms ahead turn into a nest of monsters, and every door leads deeper in.
25. By the exit, the greedy plan has cost you thirty-one health.
26. Each step looked good on its own. But every door you choose changes which doors you'll have later.
27. That's exactly what makes a problem multistage.
28. The safe plan is to try every route. In this dungeon there are seventy of them, and the best costs eighteen.
29. But the count explodes. Ten rooms by ten has nearly fifty thousand routes. Twenty by twenty, about thirty-five billion.
30. So the greedy plan fails.
31. And trying every route is hopeless.
32. Is there a third way?
33. Bellman noticed something odd about the problem.
34. At the entrance, you face the most choices, and you know the least about what's ahead.
35. But there's one room where there's nothing left to decide.
36. That room is the exit.
37. So Bellman's idea was to start there, at the end, and work backwards.
38. You may have seen this trick before. A maze in a puzzle book.
39. Many people find it easier to trace one from the exit, back to the start.
40. Bellman turned that trick into mathematics. Let's try it on a smaller dungeon first.
41. Nine rooms. The greedy plan here goes right, right, and then has to walk into the seven. It loses twelve.
42. Now let's do it Bellman's way. In each room, we'll write one gold number: the least health you can possibly lose from that room to the exit.
43. Start in the exit. From here, there's nothing left to cross but the exit room itself. One.
44. The room above it has only one door left, down into the exit. Seven, plus one. Eight.
45. To the left of the exit: two, plus one. Three. And beyond it: one, plus three. Four.
46. The top right room can only go down: one, plus eight. Nine.
47. Now the middle room. This is the interesting one, because it has two doors. To the right, a room worth eight. Below, a room worth three.
48. We don't need to know anything beyond those two rooms. Their gold numbers already hold the best of everything that comes after.
49. So the middle room costs its own six, plus the smaller of eight and three. Nine.
50. That's the whole rule. Your own cost, plus the smaller gold number through the next door.
51. The room on the left: three, plus the smaller of nine and four. Seven.
52. The room at the top: one, plus the smaller of nine and nine. Ten.
53. And the entrance: two, plus the smaller of ten and seven. Nine.
54. So the best you can possibly do is lose nine. Greedy lost twelve.
55. To find the route itself, walk forwards, always through the door to the smaller gold number.
56. You never tried a single route. The best one simply fell out of the numbers.
57. Now the same rule, on the big dungeon. We sweep backwards from the exit, one diagonal at a time.
58. At the entrance, the number is eighteen. Greedy lost thirty-one. The best route loses only eighteen.
59. Follow the smaller numbers forwards, and the route slips down the left side, never going near the monsters.
60. Now picture a dungeon twenty rooms by twenty.
61. If you checked one route every second, day and night, trying them all would take about eleven hundred years.
62. Bellman's way needs four hundred sums. Even doing one sum every second, that takes under seven minutes.
63. Eleven centuries, or a coffee break. That's the difference between trying and thinking backwards.
64. But why is it allowed to work backwards like this?
65. Take the best route, and stop anywhere along it.
66. The rest of the route, from that room to the exit, must itself be the best route from that room.
67. If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it was already the best.
68. Bellman called this the principle of optimality.
69. In his 1957 book, Dynamic Programming, he put it this way.
70. Whatever your first decision, the decisions that remain must be the best ones from wherever that first decision leaves you.
71. A RAND colleague, Oliver Gross, objected. The principle, he said, wasn't rigorous.
72. Bellman's reply, as he tells it, was this. Of course not. It's not even precise.
73. Precise or not, it captures something deep. One big decision can be broken into a chain of small ones, and solved from the end.
74. The idea reaches well beyond mathematics. In his journal in 1843, the philosopher Søren Kierkegaard wrote that life must be understood backwards, but it has to be lived forwards.
75. Bellman's method does both. You understand the problem backwards, from the end. Then you live it forwards, one room at a time.
76. Engineers had reasoned backwards before, too. In the 1940s, the French engineer Pierre Massé studied a dam's reservoir. Release water now, or keep it for later?
77. Bellman's step was to turn reasoning like this into one general method, for any chain of decisions.
78. But there's a catch.
79. The principle only works if the room you're in tells you everything that matters for the rest of the journey.
80. Say you also carry healing potions. Now the best plan depends on how many you have left, so every room needs ten numbers, one for each count. Two hundred and fifty in all.
81. Now say you also carry keys for locked doors, anywhere from none to nine. Every count of potions now needs ten numbers, one for each count of keys. That's two and a half thousand.
82. Each new thing to track multiplies the table. Track ten such things, and you need two hundred and fifty billion numbers.
83. Bellman gave this problem a name. He called it the curse of dimensionality.
84. Even so, that chain of small decisions shows up everywhere today.
85. Start with a problem Bellman wrote about himself, in 1958. Here are some towns, joined by roads. Each number is how many minutes a road takes.
86. Here's the question. What's the quickest way from this town to that one?
87. It's the dungeon again. A town's time to the goal is one road, plus the best time from the town at the other end.
88. Fill the times in backwards, from the goal.
89. The quickest trip takes seven minutes, and following the smaller numbers traces the route.
90. A version of the same method, now called the Bellman-Ford algorithm, is used to send traffic between computers.
91. Each router only talks to its neighbours, the way each room only looked right and down. It passes on its best time to each destination, and the answers spread backwards from the goal.
92. Finding the fastest route in a navigation app is the same kind of problem.
93. But the biggest heir to Bellman's idea may be in artificial intelligence.
94. In our dungeon, we knew every room's cost before we started.
95. Now imagine you don't. The rooms are dark, and the only way to learn what's in them is to walk in.
96. That's the world of reinforcement learning. A program learns by trial and reward.
97. It keeps a guess for every room's gold number. At first, the guesses are just zeros.
98. After each step, it checks its guess against Bellman's rule: the cost it just paid, plus its guess for the best room beyond.
99. If the two disagree, it nudges the guess. Run after run, the guesses improve.
100. After enough runs, they settle on the true values, the same gold numbers we worked out by hand.
101. One of the best-known versions, called Q-learning, was introduced by Chris Watkins in 1989. At its core is a Bellman equation.
102. Games came first. In 2017, DeepMind's Go program, AlphaGo Zero, learned to play by reinforcement learning, without studying a single human game.
103. Then robots. In 2019, researchers trained a four-legged robot called ANYmal in a simulation, then moved what it learned onto the real machine.
104. It ran faster than before, and it could pick itself up after a fall.
105. The same year, a robot hand trained in simulation solved a Rubik's Cube in the real world. Not every time, but often.
106. And then the chatbots. In 2022, OpenAI described a method called reinforcement learning from human feedback.
107. People ranked a language model's answers. A second model learned to predict those rankings, and that became the reward.
108. Then the language model was tuned, by reinforcement learning, to earn more of that reward.
109. In their tests, people preferred the tuned model's answers to those of the original GPT-3, even though the tuned model was a hundred times smaller.
110. That method is a distant relative of Bellman's equation, not a copy of it. But it grows from the same root. Judge a step by where it leads.
111. Try it yourself. Draw a five by five dungeon on paper, and roll a die to put a cost in every room.
112. Starting from the exit, write in each room's gold number, working backwards.
113. Then ask a friend to cross it by being greedy, and compare how much health you each lose.
114. Bellman's lesson fits in one line. To plan the journey, start from where you want to end up.

## Decisions and doubts (v2 additions)

- Chess hook (owner: no cricket, it would limit the audience). The board is an illustration, not a real game.
- The maze line is hedged: "many people find it easier to trace one from the exit", not a claim that it is always faster.
- Kierkegaard is paraphrased, not quoted: the 1843 journal entry exists in several translations (Wikiquote cites
  Hannay's Papers and Journals; Austin Kleon and Shmoop give other wordings). On screen: "paraphrased; translations vary".
- Massé: his 1944 paper "Application des probabilités en chaîne à l'hydrologie statistique et au jeu des réservoirs"
  (Journal de la Société de statistique de Paris 85) and his 1946 book; Lamond & Boukhtouta say the first discussion of
  reservoir management in this framework "is usually credited to Pierre Masse ... in 1946". The video says only that he
  studied a dam's reservoir in the 1940s and that Bellman made one general method.
- Reinforcement learning: the learning picture is a simplified illustration (sampled updates towards cost + the smaller
  guess beyond), labelled on screen. Q-learning: Watkins 1989, "the core of the algorithm is a Bellman equation"
  (Wikipedia). AlphaGo Zero 2017 without human games (Silver et al. 2017, via Rust 2018). ANYmal: Hwangbo et al. 2019,
  trained in simulation and transferred, ran faster, recovered from falls. Rubik's Cube hand: OpenAI 2019, trained in
  simulation, worked on the real hand 60% of the time (the video says "not every time, but often").
- RLHF: Ouyang et al. 2022 and OpenAI's post (people rank outputs, a reward model, PPO; 1.3B InstructGPT preferred over
  175B GPT-3). The narration calls it "a distant relative of Bellman's equation, not a copy", because RLHF's
  policy-gradient tuning is not the Bellman recursion itself.
- v2 had a teaser for the next RL episode; the owner removed it in v3 (to be planned later).
- Length 12:10 (v3), past the 9-10 the owner allowed; trimmed by merging lines, not by dropping any requested point.

## Short (BellmanShort)

1. In 1950, Richard Bellman needed a name for his mathematics that his bosses would accept.
2. He called it dynamic programming. The idea behind it fits inside a game.
3. A dungeon of twenty-five rooms. Each one costs you health. The doors only open right, or down.
4. The greedy plan picks the cheapest next room every time. It starts beautifully.
5. Then it walks into a nest of monsters. Thirty-one health, gone.
6. The best route loses only eighteen. Bellman found it without trying a single route.
7. He started at the exit. But why does that work?
8. The full story is on the channel.

## Sources

- S. Dreyfus, "Richard Bellman on the birth of dynamic programming", Operations Research 50(1), 2002, 48-51 (with excerpts from Eye of the Hurricane, pp. 157, 159, 174-175): https://web.cs.miami.edu/home/odelia/teaching/csc317_fall19/syllabus/dy_birth.pdf
- J. J. O'Connor and E. F. Robertson, "Richard Ernest Bellman", MacTutor History of Mathematics: https://mathshistory.st-andrews.ac.uk/Biographies/Bellman/
- INFORMS, "Richard E. Bellman" biographical profile: https://www.informs.org/Explore/History-of-O.R.-Excellence/Biographical-Profiles/Bellman-Richard-E
- Wikipedia, "Richard E. Bellman": https://en.wikipedia.org/wiki/Richard_E._Bellman
- Wikipedia, "Bellman equation" (principle of optimality, Bellman 1957 ch. III.3; PNAS 1952 paper): https://en.wikipedia.org/wiki/Bellman_equation
- Wikipedia, "Bellman-Ford algorithm" (Bellman 1958; distance-vector routing): https://en.wikipedia.org/wiki/Bellman%E2%80%93Ford_algorithm
- Wikipedia, "Dynamic programming" (history, the word "programming"): https://en.wikipedia.org/wiki/Dynamic_programming
- US Department of Defense Historical Office, "Charles E. Wilson" (Secretary of Defense 28 January 1953 - 8 October 1957): https://history.defense.gov/Multimedia/Biographies/Article-View/Article/571268/charles-e-wilson/
- Miller Center, "Charles E. Wilson (1953-1957)": https://millercenter.org/president/eisenhower/essays/wilson-1953-secretary-of-defense
- J. Rust, "Has dynamic programming improved decision making?" (2018) (GPS routes, reinforcement learning, AlphaGo Zero): https://icare.hse.ru/data/2018/10/24/1142422445/Rust.pdf
- Conversable Economist, "Why is it called dynamic programming?" (2022), quoting Eye of the Hurricane p. 159: https://conversableeconomist.com/2022/08/24/why-is-it-called-dynamic-programming/
- Søren Kierkegaard, journal 1843 (via Wikiquote, citing A. Hannay, Papers and Journals, 1996): https://en.wikiquote.org/wiki/Kierkegaard ; https://austinkleon.com/tag/soren-kierkegaard/
- P. Massé, "Application des probabilités en chaîne à l'hydrologie statistique et au jeu des réservoirs" (1944): https://www.numdam.org/item/JSFS_1944__85__204_0/
- Wikipedia, "Pierre Massé": https://en.wikipedia.org/wiki/Pierre_Mass%C3%A9
- B. F. Lamond and A. Boukhtouta, "Water Reservoir Applications of Markov Decision Processes", Handbook of MDPs, ch. 17: https://www.ee.technion.ac.il/~adam/MDPHandBook/17.pdf
- Wikipedia, "Q-learning": https://en.wikipedia.org/wiki/Q-learning
- J. Hwangbo et al., "Learning agile and dynamic motor skills for legged robots" (2019): https://arxiv.org/abs/1901.08652
- OpenAI, "Solving Rubik's Cube with a robot hand" (2019): https://openai.com/index/solving-rubiks-cube
- L. Ouyang et al., "Training language models to follow instructions with human feedback" (2022): https://arxiv.org/abs/2203.02155
- OpenAI, "Aligning language models to follow instructions": https://openai.com/research/instruction-following
