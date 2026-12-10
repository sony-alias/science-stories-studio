# I074 The Principle of Optimality: YouTube details

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261211/I074_bellman_optimality.mp4
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261211/I074_thumb.png (channel style: left, the toy grid with the greedy route (31), a red arrow, the same grid with every cost-to-finish filled in backwards and the best route shaded (18); right, "Bellman's Backwards Plan", hook "31 → 18", three italic lines)
Length 6:11 · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (67 of 67 lines)
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I074-20261211/I074_short.mp4 (0:41 · 1080×1920 · narration check passed, 8 of 8 lines)

## Title (61 characters, the limit is 100; it opens with the thumbnail's title)

Bellman's Backwards Plan: The Idea Behind Dynamic Programming

Shorter options:
- Bellman's Backwards Plan: Why the Best Route Starts at the End
- The Principle of Optimality: How Richard Bellman Planned Backwards
- Dynamic Programming: A Name Chosen to Hide the Maths

## Description (copy everything between the lines)

---
In the autumn of 1950, the 30-year-old mathematician Richard Bellman was working at the RAND Corporation, a research centre for the US Air Force, on what he called multistage decision processes: problems where every choice changes the ones still to come. His first task, he later wrote, was to find a name. In his telling, the Secretary of Defense hated the word "research", so Bellman chose "dynamic programming", something "not even a Congressman could object to". The dates don't quite fit, since Charles Wilson only took office in January 1953, but the idea behind the name has lasted.

This video follows that idea through a small grid puzzle: the greedy route that looks wonderful and then hits a wall, the 70 routes on a 5 by 5 grid and the 35 billion on a 20 by 20 one, and Bellman's way out, which is to start at the finish and work backwards, one square at a time. It also covers the principle of optimality and why it makes working backwards safe, Bellman's 1958 paper on routing and the Bellman–Ford algorithm, navigation and reinforcement learning, and the limit Bellman himself named, the curse of dimensionality.

Try it yourself: draw a 5 by 5 grid on paper and roll a die to put a cost in every square. Starting from the bottom right, write in each square's cost to finish: its own number plus the smaller of the two numbers to its right and below. Then ask a friend to cross the grid by always taking the cheaper next square, and compare the two routes.

Story after Richard Bellman, Eye of the Hurricane: An Autobiography (1984). Sources: Stuart Dreyfus, "Richard Bellman on the birth of dynamic programming", Operations Research (2002); J. J. O'Connor and E. F. Robertson, "Richard Ernest Bellman", MacTutor History of Mathematics; INFORMS, "Richard E. Bellman" biographical profile; US Department of Defense Historical Office, "Charles E. Wilson"; John Rust, "Has dynamic programming improved decision making?" (2018); Wikipedia, "Richard E. Bellman", "Bellman equation", "Bellman–Ford algorithm" and "Dynamic programming".

The silhouette is stylised, not a likeness; the grid is a toy example whose numbers were all computed, and the road network and the curse-of-dimensionality squares are illustrations.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#dynamicprogramming #bellman #mathematics #algorithms
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 The principle of optimality
0:05 Richard Bellman at RAND, 1950
0:34 A name to hide the mathematics
1:22 The grid puzzle
1:40 The greedy plan
2:06 Trying every route
2:28 Start at the end
3:46 Why working backwards works
4:39 Where it works today
5:23 The curse of dimensionality
5:42 Try it yourself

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
- https://conversableeconomist.com/2022/08/24/why-is-it-called-dynamic-programming/

## Tags (about 360 characters, the limit is 500)

Richard Bellman, dynamic programming, principle of optimality, Bellman equation, Bellman-Ford algorithm, shortest path, greedy algorithm, RAND Corporation, Eye of the Hurricane, curse of dimensionality, reinforcement learning, operations research, history of mathematics, algorithms explained, working backwards, science story, Manim

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations and diagrams, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: the narration lines are in episodes/I074_script.md. You can paste them and use YouTube's auto-sync, or keep the burnt-in subtitles alone.
- Playlist: Mathematics (the first of the reinforcement-learning and optimisation ideas)
- Licence: Standard YouTube Licence
- End screen: link I058 Euler's Impossible Walk (another route puzzle that is solved by thinking instead of trying every walk)

## Pinned comment (optional)

Challenge: on the grid in the video, change just one square so that the greedy route becomes the best route. Which square, and to what number? Then roll your own grid and tell us how much the greedy route lost by.

## Short

Upload the full video first, then the Short, so the Short can link to it.

- Title (37 characters): The Greedy Route That Lost to Bellman
- Description:

  ---
  In 1950 Richard Bellman needed a name for his mathematics, and chose dynamic programming. The idea behind it is a puzzle: on this grid, the greedy route that takes the cheapest step every time costs 31, but the best route costs 18. Bellman found it without trying every route, by starting at the end. But why does that work? The full story is in "Bellman's Backwards Plan" on the channel.

  Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

  #dynamicprogramming #bellman #mathematics #shorts
  ---

- Related video: Bellman's Backwards Plan (the full episode)
- Pinned comment: Before you watch the full video: can you find the 18 route yourself?
- Instagram Reel caption: Cross the grid, right or down only, paying the number on every square. The greedy route takes the cheapest step each time and costs 31. The best route costs 18. In 1950 Richard Bellman found a way to get it without trying every route: he started at the end. Why does that work? Full story on our YouTube channel, Ideas, Figured Out. #dynamicprogramming #mathematics #algorithms #science
- Challenge answer (for replies): raise the 1 in the top row, second square, to 5 or more; the greedy route then goes down the left side and costs 18, the best.
