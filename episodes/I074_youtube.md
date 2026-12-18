# I074 The Principle of Optimality: YouTube details (dark-mode rebuild)

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261218-dark/I074_bellman_optimality_dark.mp4 (dark-mode rebuild, 2026-12-18; paper-style v3 on video/I074-20261218-v3)
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261218-dark/I074_thumb_dark.png (dark: the dungeon's greedy route in coral (-31) and the gold values swept back from the emerald exit with the best route (-18), a gold arrow running round from the exit to the entrance; "Bellman's Backwards Plan", "start at the exit", "the idea behind today's AI")
Length 13:10 (step 4b pacing re-render, 2026-12-18: speed 0.93, paced 143 WPM; music bed default at −46 LUFS; the stored files on the video branch below are the earlier 11:57 cut) · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (124 of 124 lines) · no burnt-in subtitles: upload the narration in episodes/I074_script.md as captions
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261218-dark/I074_short_dark.mp4 (0:41 · 1080×1920 · dark, no burnt-in subtitles · narration check passed, 8 of 8 lines)


## Title (61 characters, the limit is 100; curiosity-led, per the 2026-12-17 Style Notes lesson)

Why the Best Plan Starts at the End: Bellman's Backwards Plan

Other options (name-led first):
- Bellman's Backwards Plan: The Idea Behind Dynamic Programming
- Greedy Lost 31 Health. Thinking Backwards Lost 18. (Bellman, 1950)
- Bellman's Backwards Plan: From a 1950 Puzzle to Today's AI
- The Principle of Optimality: How Richard Bellman Planned Backwards

## Description (copy everything between the lines)

---
In the autumn of 1950, the 30-year-old mathematician Richard Bellman was working at the RAND Corporation, a research centre for the US Air Force, on what he called multistage decision processes: chains of decisions where every choice changes the ones still to come, like a chess move that wins a piece now and loses the game later. His first task, he later wrote, was to find a name. In his telling, the Secretary of Defense hated the word "research", so Bellman chose "dynamic programming", something "not even a Congressman could object to". The dates don't quite fit, since Charles Wilson only took office in January 1953, but the idea behind the name has lasted.

This video follows that idea through a dungeon of 25 rooms, where every room costs you health and the doors only open right or down. The greedy plan looks wonderful and then walks into a nest of monsters; trying every route is hopeless on a big dungeon. Bellman's way out is to start at the exit, the one room with nothing left to decide, and work backwards, which we do room by room on a small dungeon before sweeping the big one. It also covers the principle of optimality and why it makes working backwards safe, Kierkegaard's line about understanding life backwards, Pierre Massé's reservoirs, the curse of dimensionality, shortest routes and the Bellman–Ford algorithm, and how reinforcement learning grew from Bellman's equation: Q-learning, AlphaGo Zero, robots trained in simulation, and reinforcement learning from human feedback in language models.

Try it yourself: draw a 5 by 5 dungeon on paper and roll a die to put a cost in every room. Starting from the exit, write in each room's red number: its own cost plus the smaller of the two red numbers to its right and below. Then ask a friend to cross the dungeon by always taking the cheaper next room, and compare how much health you each lose.

Story after Richard Bellman, Eye of the Hurricane: An Autobiography (1984). Sources: Stuart Dreyfus, "Richard Bellman on the birth of dynamic programming", Operations Research (2002); J. J. O'Connor and E. F. Robertson, "Richard Ernest Bellman", MacTutor History of Mathematics; INFORMS, "Richard E. Bellman" biographical profile; US Department of Defense Historical Office, "Charles E. Wilson"; John Rust, "Has dynamic programming improved decision making?" (2018); Pierre Massé, "Application des probabilités en chaîne à l'hydrologie statistique et au jeu des réservoirs" (1944); B. F. Lamond and A. Boukhtouta, "Water Reservoir Applications of Markov Decision Processes", Handbook of Markov Decision Processes; J. Hwangbo et al., "Learning agile and dynamic motor skills for legged robots", Science Robotics (2019); OpenAI, "Solving Rubik's Cube with a robot hand" (2019); L. Ouyang et al., "Training language models to follow instructions with human feedback" (2022); Wikipedia, "Richard E. Bellman", "Bellman equation", "Bellman–Ford algorithm", "Dynamic programming", "Q-learning" and "Pierre Massé".

The silhouette is stylised, not a likeness; the dungeons are toy examples whose numbers were all computed; the chess board, maze, hourglass, dam, value tables, road network, robot and chat icons are illustrations, and the learning animation is a simplified simulation. Kierkegaard is paraphrased, since translations of his journal differ.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#dynamicprogramming #reinforcementlearning #bellman #mathematics
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 The principle of optimality
0:02 Richard Bellman at RAND, 1950
0:35 A name to hide the mathematics
1:28 The dungeon
2:10 The greedy plan
2:43 Trying every route
3:02 Start at the end
3:33 A puzzle-book maze
3:43 A small dungeon, room by room
5:37 The big dungeon, swept backwards
6:06 1,100 years or 7 minutes
6:34 The principle of optimality
7:36 Kierkegaard and Massé
8:18 The catch: the curse of dimensionality
9:08 Shortest routes and the Bellman–Ford algorithm
10:15 Reinforcement learning
11:15 Games, robots and language models
12:38 Try it yourself

## Source links (for your records or a pinned comment; not in the description)

- https://web.cs.miami.edu/home/odelia/teaching/csc317_fall19/syllabus/dy_birth.pdf (Dreyfus 2002, with the Eye of the Hurricane excerpts)
- https://mathshistory.st-andrews.ac.uk/Biographies/Bellman/
- https://www.informs.org/Explore/History-of-O.R.-Excellence/Biographical-Profiles/Bellman-Richard-E
- https://history.defense.gov/Multimedia/Biographies/Article-View/Article/571268/charles-e-wilson/
- https://millercenter.org/president/eisenhower/essays/wilson-1953-secretary-of-defense
- https://icare.hse.ru/data/2018/10/24/1142422445/Rust.pdf
- https://en.wikipedia.org/wiki/Richard_E._Bellman
- https://en.wikipedia.org/wiki/Bellman_equation
- https://en.wikipedia.org/wiki/Bellman%E2%80%93Ford_algorithm
- https://en.wikipedia.org/wiki/Dynamic_programming
- https://en.wikipedia.org/wiki/Q-learning
- https://en.wikiquote.org/wiki/Kierkegaard
- https://www.numdam.org/item/JSFS_1944__85__204_0/
- https://en.wikipedia.org/wiki/Pierre_Mass%C3%A9
- https://www.ee.technion.ac.il/~adam/MDPHandBook/17.pdf
- https://arxiv.org/abs/1901.08652
- https://openai.com/index/solving-rubiks-cube
- https://arxiv.org/abs/2203.02155
- https://openai.com/research/instruction-following
- https://conversableeconomist.com/2022/08/24/why-is-it-called-dynamic-programming/

## Tags (472 characters by YouTube's count, the limit is 500)

dynamic programming, dynamic programming explained, reinforcement learning, how AI learns, artificial intelligence, machine learning, Richard Bellman, Bellman equation, greedy algorithm, shortest path, algorithms explained, coding interview, math puzzle, principle of optimality, Q-learning, AlphaGo Zero, RLHF, robot learning, curse of dimensionality, Bellman-Ford, optimization, decision making, computer science, history of mathematics, math explained

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations and diagrams, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: none are burnt in. Upload the narration lines from episodes/I074_script.md as English captions (YouTube's auto-sync can time them).
- Playlist: Mathematics, and a new "Reinforcement learning" playlist if you start one (this is its first episode)
- Licence: Standard YouTube Licence
- End screen: link I058 Euler's Impossible Walk (no next-episode teaser in the video, per the owner)

## Pinned comment (optional)

Challenge: in the big dungeon from the video, change just one room so that the greedy plan becomes the best plan. Which room, and to what number? Then roll your own dungeon and tell us how much health the greedy plan lost.

- Challenge answer (for replies): raise the 1 in the top row, second room, to 5 or more; the greedy plan then goes down the left side and loses 18, the best.

## Short

Upload the full video first, then the Short, so the Short can link to it.

- Title (37 characters): The Greedy Route That Lost to Bellman
- Description:

  ---
  In 1950 Richard Bellman needed a name for his mathematics, and chose dynamic programming. The idea behind it fits inside a game: in a dungeon of 25 rooms, the greedy plan that always takes the cheapest next room loses 31 health, but the best route loses only 18. Bellman found it without trying a single route, by starting at the exit. But why does that work? The full story is in "Bellman's Backwards Plan" on the channel.

  Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

  #dynamicprogramming #bellman #mathematics #shorts
  ---

- Related video: Bellman's Backwards Plan (the full episode)
- Pinned comment: Before you watch the full video: can you find the route that loses only 18?
- Instagram Reel caption: A dungeon of 25 rooms. Every room costs you health, and the doors only open right or down. The greedy plan takes the cheapest next room every time and loses 31. The best route loses only 18. In 1950 Richard Bellman found it without trying a single route: he started at the exit. Why does that work? Full story on our YouTube channel, Ideas, Figured Out. #dynamicprogramming #mathematics #algorithms #science
