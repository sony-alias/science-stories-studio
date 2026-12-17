# I074 The Principle of Optimality: how Richard Bellman learned to plan backwards (v2)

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

1. Science Stories. The principle of optimality.
2. In the autumn of 1950, a thirty-year-old mathematician named Richard Bellman was working at the RAND Corporation, a research centre for the US Air Force.
3. Think of a game of chess. A move that wins a piece now can lose you the whole game ten moves later. Every choice changes the choices still to come.
4. Bellman worked on problems like that, chains of decisions where each one shapes the next. He called them multistage decision processes.
5. His first task, he later wrote, was to find a name for them. And that was harder than it sounds.
6. In his telling, the Secretary of Defense, Charles Wilson, had a pathological fear and hatred of the word research.
7. He chose programming, which then meant planning, not writing code.
8. And he added dynamic, because, he wrote, it's impossible to use the word dynamic in a pejorative sense.
9. It was, in his words, something not even a Congressman could object to.
10. It's a good story. But the dates don't quite fit.
11. Wilson only became Secretary of Defense in January 1953, and Bellman was already publishing on dynamic programming in 1952.
12. So memory may have polished the story. What isn't in doubt is the idea behind the name.
13. To see Bellman's idea, let's play a game.
14. You're in a dungeon of twenty-five rooms, laid out in a five by five grid.
15. You come in at the top left. The exit is at the bottom right.
16. The doors only open to the right, or downwards. Once you're through a door, there's no going back.
17. And every room has something in it that hurts. A trap, a monster, a swarm of bats.
18. The number in each room is how much health it costs you to pass through, the first room and the last included.
19. Your goal is to reach the exit losing as little health as possible. Which way should you go?
20. The obvious plan is to be greedy. In every room, step into the cheaper of the two rooms ahead.
21. A one. Then another one. Then another. It looks wonderful.
22. Then the rooms ahead turn into a nest of monsters, and every door leads deeper in.
23. By the exit, the greedy plan has cost you thirty-one health.
24. Each step looked good on its own. But every door you choose changes which doors you'll have later.
25. That's exactly what makes a problem multistage.
26. The safe plan is to try every route. In this dungeon there are seventy of them, and the best costs eighteen.
27. But the count explodes. Ten rooms by ten has nearly fifty thousand routes. Twenty by twenty, about thirty-five billion.
28. Greedy fails. Trying everything is hopeless. Is there a third way?
29. Bellman noticed something odd about the problem.
30. At the entrance, you face the most choices, and you know the least about what's ahead.
31. But there's one room where there's nothing left to decide.
32. The exit.
33. So Bellman's idea was to start there, at the end, and work backwards.
34. You may have seen this trick before. A maze in a puzzle book.
35. Many people find it easier to trace one from the exit, back to the start.
36. Bellman turned that trick into mathematics. Let's try it on a smaller dungeon first.
37. Nine rooms. The greedy plan here goes right, right, and then has to walk into the seven. It loses twelve.
38. Now let's do it Bellman's way. In each room, we'll write one red number: the least health you can possibly lose from that room to the exit.
39. Start in the exit. From here, there's nothing left to cross but the exit room itself. One.
40. The room above it has only one door left, down into the exit. Seven, plus one. Eight.
41. To the left of the exit: two, plus one. Three. And beyond it: one, plus three. Four.
42. The top right room can only go down: one, plus eight. Nine.
43. Now the middle room. This is the interesting one, because it has two doors. To the right, a room worth eight. Below, a room worth three.
44. We don't need to know anything beyond those two rooms. Their red numbers already hold the best of everything that comes after.
45. So the middle room costs its own six, plus the smaller of eight and three. Nine.
46. That's the whole rule. Your own cost, plus the smaller red number through the next door.
47. The room on the left: three, plus the smaller of nine and four. Seven.
48. The room at the top: one, plus the smaller of nine and nine. Ten.
49. And the entrance: two, plus the smaller of ten and seven. Nine.
50. So the best you can possibly do is lose nine. Greedy lost twelve.
51. And the route itself? Walk forwards, always through the door to the smaller red number.
52. You never tried a single route. The best one simply fell out of the numbers.
53. Now the same rule, on the big dungeon. We sweep backwards from the exit, one diagonal at a time.
54. At the entrance, the number is eighteen. Greedy lost thirty-one. The best route loses only eighteen.
55. Follow the smaller numbers forwards, and the route slips down the left side, never going near the monsters.
56. Now picture a dungeon twenty rooms by twenty.
57. If you checked one route every second, day and night, trying them all would take about eleven hundred years.
58. Bellman's way needs four hundred sums. At one a second, that's under seven minutes.
59. Eleven centuries, or a coffee break. That's the difference between trying and thinking backwards.
60. But why is it allowed to work backwards like this?
61. Take the best route, and stop anywhere along it.
62. The rest of the route, from that room to the exit, must itself be the best route from that room.
63. If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it was already the best.
64. Bellman called this the principle of optimality.
65. In his 1957 book, Dynamic Programming, he put it this way.
66. Whatever your first decision, the decisions that remain must be the best ones from wherever that first decision leaves you.
67. A RAND colleague, Oliver Gross, objected. The principle, he said, wasn't rigorous.
68. Bellman's reply, as he tells it, was this. Of course not. It's not even precise.
69. Precise or not, it captures something deep. One big decision can be broken into a chain of small ones, and solved from the end.
70. The idea reaches well beyond mathematics. In his journal in 1843, the philosopher Søren Kierkegaard wrote that life must be understood backwards, but it has to be lived forwards.
71. Bellman's method does both. You understand the problem backwards, from the end. Then you live it forwards, one room at a time.
72. Engineers had reasoned backwards before, too. In the 1940s, the French engineer Pierre Massé studied a dam's reservoir. Release water now, or keep it for later?
73. Bellman's step was to turn reasoning like this into one general method, for any chain of decisions.
74. But there's a catch.
75. The principle only works if the room you're in tells you everything that matters for the rest of the journey.
76. Say you also carry healing potions. Now the best plan depends on how many you have left, so every room needs ten red numbers, one for each count. Two hundred and fifty in all.
77. Add keys, from zero to nine, and it's two and a half thousand.
78. Each new thing to track multiplies the table. Track ten such things, and you need two hundred and fifty billion red numbers.
79. Bellman gave this problem a name. He called it the curse of dimensionality.
80. Even so, that chain of small decisions shows up everywhere today.
81. Start with a problem Bellman wrote about himself, in 1958. Here are some towns, joined by roads. Each number is how many minutes a road takes.
82. What's the quickest way from this town to that one?
83. It's the dungeon again. A town's time to the goal is one road, plus the best time from the town at the other end.
84. Fill the times in backwards, from the goal.
85. The quickest trip takes seven minutes, and following the smaller numbers traces the route.
86. A version of the same method, now called the Bellman-Ford algorithm, is used to send traffic between computers.
87. Each router only talks to its neighbours, the way each room only looked right and down. It passes on its best time to each destination, and the answers spread backwards from the goal.
88. Finding the fastest route in a navigation app is the same kind of problem.
89. But the biggest heir to Bellman's idea may be in artificial intelligence.
90. In our dungeon, we knew every room's cost before we started.
91. Now imagine you don't. The rooms are dark, and the only way to learn what's in them is to walk in.
92. That's the world of reinforcement learning. A program learns by trial and reward.
93. It keeps a guess for every room's red number. At first, the guesses are just zeros.
94. After each step, it checks its guess against Bellman's rule: the cost it just paid, plus its guess for the best room beyond.
95. If the two disagree, it nudges the guess. Run after run, the guesses improve.
96. After enough runs, they settle on the true values, the same red numbers we worked out by hand.
97. One of the best-known versions, called Q-learning, was introduced by Chris Watkins in 1989. At its core is a Bellman equation.
98. Games came first. In 2017, DeepMind's Go program, AlphaGo Zero, learned to play by reinforcement learning, without studying a single human game.
99. Then robots. In 2019, researchers trained a four-legged robot called ANYmal in a simulation, then moved what it learned onto the real machine.
100. It ran faster than before, and it could pick itself up after a fall.
101. The same year, a robot hand trained in simulation solved a Rubik's Cube in the real world. Not every time, but often.
102. And then the chatbots. In 2022, OpenAI described a method called reinforcement learning from human feedback.
103. People ranked a language model's answers. A second model learned to predict those rankings, and that became the reward.
104. Then the language model was tuned, by reinforcement learning, to earn more of that reward.
105. In their tests, people preferred the tuned model's answers to those of the original GPT-3, even though the tuned model was a hundred times smaller.
106. That method is a distant relative of Bellman's equation, not a copy of it. But it grows from the same root. Judge a step by where it leads.
107. Try it yourself. Draw a five by five dungeon on paper, and roll a die to put a cost in every room.
108. Starting from the exit, write in each room's red number, working backwards.
109. Then ask a friend to cross it by being greedy, and compare how much health you each lose.
110. Bellman's lesson fits in one line. To plan the journey, start from where you want to end up.
111. Next in this series: the idea of learning by trial and reward is much older than computers. It starts with animals.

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
- The teaser points to I079 (learning from reward, starting with animals), which is queued, without a date.
- Length about 12 minutes, past the 9-10 the owner allowed; trimmed by merging lines, not by dropping any requested point.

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
