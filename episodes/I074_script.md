# I074 The Principle of Optimality: how Richard Bellman learned to plan backwards

Story after Richard Bellman, *Eye of the Hurricane: An Autobiography* (World Scientific, 1984). The book was not
consulted directly: its passages on the name "dynamic programming" (p. 159) and the principle of optimality
(pp. 174-175) are taken from the excerpts reprinted in S. Dreyfus, "Richard Bellman on the birth of dynamic
programming", *Operations Research* 50(1), 2002, pp. 48-51. Every other fact is checked against the sources at the end.
Scene file: `episodes/I074_bellman_optimality.py` (scenes `BellmanOptimality`, `BellmanShort`, `BellmanThumb`).

The 5 x 5 grid is a toy example, not one of Bellman's own problems. Every number said about it is computed in the
scene file and checked with `assert`s: the greedy route costs 31 (it starts 1, 1, 1 along the top row, then has to
cross 8, 7, 8); there are 70 routes and the cheapest costs 18; the cost-to-finish values (finish 1, above it 9, left of
it 3, then 9 + min(9, 3) = 12); a 10 x 10 grid has C(18, 9) = 48,620 routes and a 20 x 20 grid C(38, 19) =
35,345,263,800 (about 35 billion), against 25 and 400 sums for the backwards method.

Voice speed 0.9 (owner's reviews). 67 lines, about 970 words, 6:11.

## Narration

1. Science Stories. The principle of optimality.
2. In the autumn of 1950, a thirty-year-old mathematician named Richard Bellman was working at the RAND Corporation, a research centre for the US Air Force.
3. His job was to study what he called multistage decision processes.
4. Problems where you make one choice, then another, then another, and every choice changes the ones still to come.
5. His first task, he later wrote, was to find a name for them. And that was harder than it sounds.
6. In his telling, the Secretary of Defense, Charles Wilson, had a pathological fear and hatred of the word research.
7. So Bellman needed a name that would hide the mathematics.
8. He chose programming, which then meant planning, not writing code.
9. And he added dynamic, because, he wrote, it's impossible to use the word dynamic in a pejorative sense.
10. It was, in his words, something not even a Congressman could object to.
11. It's a good story. But the dates don't quite fit.
12. Wilson only became Secretary of Defense in January 1953, and Bellman was already publishing on dynamic programming in 1952.
13. So memory may have polished the story. What isn't in doubt is the idea behind the name.
14. Here's a small version of the kind of problem he faced.
15. A grid of squares. Each number is the cost of stepping on that square, say, minutes of travel.
16. Start at the top left. Finish at the bottom right. You may only move right or down.
17. What's the cheapest route?
18. The obvious plan is to be greedy. At every step, take the cheaper of the two next squares.
19. A one. Then another one. Then another. It looks wonderful.
20. Then it runs into a wall of big numbers, and there's no way back.
21. The greedy route costs thirty-one.
22. Each choice looked good on its own. But a choice now changes which choices you get later.
23. That's exactly what makes a problem multistage.
24. The safe plan is to try every route. On this grid there are seventy of them, and the best costs eighteen.
25. But the count explodes. A ten by ten grid has forty-eight thousand, six hundred and twenty routes.
26. A twenty by twenty grid has about thirty-five billion.
27. Real planning problems are far bigger still. Trying everything is hopeless.
28. Bellman's idea was to start at the end.
29. Stand on the finish square. The cost to finish from here is just its own number. One.
30. Step back to the square above it. From there, the only way is down, so its cost to finish is eight plus one. Nine.
31. And for the square to its left: two plus one. Three.
32. Now the key step. Take a square with two choices, like this one.
33. Its cost to finish is its own number, plus the smaller of the two red numbers next to it, to the right or below.
34. Nine, plus the smaller of nine and three. Twelve.
35. We never need to look further ahead, because those two numbers already hold the best of everything beyond them.
36. So we sweep backwards, one diagonal at a time, filling in every square.
37. Each square takes one small addition and one comparison.
38. At the start, the number is eighteen. The cheapest route costs eighteen.
39. To find the route itself, walk forwards, always stepping onto the neighbour with the smaller red number.
40. It slips down the left side and never touches the wall.
41. Twenty-five squares, twenty-five small sums, instead of seventy routes.
42. And on the twenty by twenty grid, four hundred sums instead of thirty-five billion routes.
43. But why is it allowed to work backwards like this?
44. Take the best route, and stop anywhere along it.
45. The rest of the route, from that point to the finish, must itself be the best route from that point.
46. If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it was already the best.
47. Bellman called this the principle of optimality.
48. In his 1957 book, Dynamic Programming, he put it this way.
49. Whatever your first decision, the decisions that remain must be the best ones from wherever that first decision leaves you.
50. When a RAND colleague, Oliver Gross, objected that the principle was not rigorous, Bellman, as he tells it, replied. Of course not. It's not even precise.
51. But it captures exactly what matters. One big decision can be broken into a chain of small ones, and solved from the end.
52. That chain of small decisions shows up everywhere today.
53. In 1958, in a paper called On a Routing Problem, Bellman used the same idea to find the shortest route through a network.
54. A version of it, now called the Bellman-Ford algorithm, is used in protocols that route traffic between computers.
55. Finding the fastest route in a navigation app is the same kind of problem.
56. And in reinforcement learning, where a program learns by trial and reward, at its core is a recursion called the Bellman equation.
57. The value of where you are is what you gain now, plus the value of where your choice takes you.
58. DeepMind's Go program, AlphaGo Zero, learned that way.
59. Bellman also named the method's great weakness.
60. If describing where you are takes one number, ten squares might do.
61. With two numbers, you need a hundred. With three, a thousand.
62. With ten, ten billion. The table of values grows too large to fill.
63. He called it the curse of dimensionality.
64. Try it yourself. Draw a five by five grid on paper, and roll a die to put a cost in every square.
65. Starting from the bottom right, write in each square's cost to finish, working backwards.
66. Then ask a friend to find a route by being greedy, and compare.
67. Bellman's lesson fits in one line. To plan the journey, start from where you want to end up.

## Decisions and doubts

- The naming story is told as Bellman's own account ("in his telling", "he later wrote"), with the dates that do
  not fit stated plainly: Charles E. Wilson became Secretary of Defense on 28 January 1953 (US DoD Historical Office;
  Miller Center), while Bellman placed the naming in the autumn of 1950 and his paper "On the Theory of Dynamic
  Programming" appeared in PNAS in August 1952 (MacTutor; Wikipedia, Bellman equation). Hence "memory may have
  polished the story".
- "Programming then meant planning, not writing code": Wikipedia's Dynamic programming article (the sense of a
  military schedule for training or logistics); this part of the page was read only as a summary, not verbatim. The
  on-screen note says "planning, a schedule of actions".
- The principle of optimality is quoted on screen in Bellman's 1957 wording (Dynamic Programming, ch. III.3, as given
  in Wikipedia's Bellman equation article) and paraphrased in the narration.
- The Oliver Gross exchange is Bellman's own account (Eye of the Hurricane pp. 174-175, via Dreyfus 2002), and the
  narration says "as he tells it". That Gross was a RAND colleague is from the same excerpt's context.
- The 1958 paper is named ("On a Routing Problem", Quarterly of Applied Mathematics 16) without describing its example.
- Bellman-Ford: "a distributed variant ... is used in distance-vector routing protocols" such as RIP (Wikipedia).
- Navigation: Rust (2018) gives GPS route-finding as a dynamic-programming example. Reinforcement learning and
  AlphaGo Zero: Rust (2018), quoting Silver et al. (2017); the Bellman equation as a recursion for expected rewards in
  Markov decision processes (Wikipedia). The on-screen equation is marked as simplified (no chance, no discounting).
- Curse of dimensionality: coined by Bellman (Wikipedia, Richard E. Bellman). The 10 / 100 / 1,000 / 10 billion figures
  are an illustration of ten values per number.
- Left out: his 1973 brain tumour and his death in 1984 (not needed for the story); the PhD year (sources say 1946 or
  1947); his first RAND summer (1948 or 1949 depending on source).
- Mathematics field, but the Idea has a Try it yourself, so it is kept: a die-rolled grid solved backwards.

## Short (BellmanShort, 0:41)

1. In 1950, Richard Bellman needed a name for his mathematics that his bosses would accept.
2. He called it dynamic programming. But the idea behind the name was a puzzle.
3. Cross this grid, right or down only, paying the number on every square. What's the cheapest route?
4. The greedy plan takes the cheapest next step each time. It starts beautifully.
5. Then it hits a wall of big numbers. Thirty-one in all.
6. The best route costs eighteen. Bellman found a way to get it without trying every route.
7. He started at the end. But why does that work?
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
