# I076 Ulam's Solitaire: YouTube details

Video (v2, 2026-12-18, with the machine-learning chapter): https://github.com/sony-alias/science-stories-studio/blob/video/I076-20261218/I076_ulam_monte_carlo_v2.mp4
(v1, 5:41, without it: https://github.com/sony-alias/science-stories-studio/blob/video/I076-20261212/I076_ulam_monte_carlo.mp4)
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I076-20261212/I076_thumb.png (channel style: left, the dart square with 1,500 real random darts, red inside the circle, an ace of spades at its corner and π ≈ 4 × inside/all beneath; right, "Ulam's Solitaire", red hook "play it 100 times", three italic lines)
Length 10:48 · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (113 of 113 lines)
Short (unchanged from v1): https://github.com/sony-alias/science-stories-studio/blob/video/I076-20261212/I076_short.mp4 (0:44 · 1080×1920 · narration check passed, 7 of 7 lines)

## Title (72 characters, the limit is 100; curiosity-led, per the 2026-12-17 Style Notes rule)

He Played Solitaire After Brain Surgery. It Became the Monte Carlo Method

Other options:
- Ulam's Solitaire: From a Sick Bed to Machine Learning (name-led, matches the thumbnail)
- The Card Game Behind Monte Carlo, AlphaGo and Machine Learning
- Ulam's Solitaire: How a Card Game Became the Monte Carlo Method (the v1 title)

## Description (copy everything between the lines)

---
One morning in 1946, in Los Angeles, the mathematician Stanislaw Ulam woke up unable to speak. Doctors found encephalitis, and within hours he was in emergency surgery. While he recovered, he played a solitaire game called Canfield and asked a simple question: what are the chances that a game comes out? Fifty-two cards can be shuffled in a number of ways with 68 digits, and working it out by pure counting proved too hard, so he had a more practical thought: lay it out a hundred times and simply count.

This video follows that thought from a sick bed to Los Alamos. It builds the idea with darts thrown at random into a square, where the share that lands inside a circle gives an estimate of pi, and shows why the error only shrinks with the square root of the number of darts. It then follows the idea to neutrons in a lump of uranium, von Neumann's 1947 plan to follow a hundred of them on a computer, the first runs on the ENIAC in 1948, and the name Nicholas Metropolis gave it after Ulam's uncle who "just had to go to Monte Carlo". It also covers how Canfield is answered today, and where the Monte Carlo method works now: radiation shielding and medical physics, weather forecasts, and the lighting of animated films.

The last part follows the idea into machine learning, nuances included. Stochastic gradient descent trains neural networks on small random batches, and its steps wobble by the same square-root law as the darts. The Metropolis algorithm of 1953, whose code Arianna Rosenbluth wrote, walks through what is likely using only ratios, and became Markov chain Monte Carlo, with its own catch of correlated steps and a warm-up that must be thrown away. Monte Carlo tree search judges moves by random games, from tic-tac-toe to AlphaGo, whose successor AlphaGo Zero dropped random rollouts but kept learning from sampled games. And MC dropout asks a network how sure it is by running it many times, though in a small network we trained for this video the spread grew only a little far from the data.

Try it yourself: draw a square on paper and a quarter circle from one corner, with the square's side as its radius. Drop a handful of rice over it from a height, then count the grains inside the curve and the grains in the whole square. Four times the share inside is your estimate of pi. Then use twice as much rice and see how slowly the estimate improves.

Story after Stanislaw Ulam, Adventures of a Mathematician (1976). Sources: Roger Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", Los Alamos Science (1987); Nicholas Metropolis, "The Beginning of the Monte Carlo Method", Los Alamos Science (1987); J. J. O'Connor and E. F. Robertson, "Stanisław Marcin Ulam", MacTutor History of Mathematics; Los Alamos National Laboratory, "Hitting the jackpot: the birth of the Monte Carlo method", Actinide Research Quarterly (2023); Jan Wolter, "Experimental Analysis of Canfield Solitaire", Politaire (2013); Wikipedia, "Monte Carlo method", "Monte Carlo N-Particle Transport Code", "Path tracing" and "Canfield (solitaire)". For the machine-learning part: Metropolis, Rosenbluth, Rosenbluth, Teller and Teller, "Equation of State Calculations by Fast Computing Machines", Journal of Chemical Physics (1953); Sophia Chen, APS News (2022); Robbins and Monro, "A Stochastic Approximation Method" (1951); Bottou, Curtis and Nocedal, "Optimization Methods for Large-Scale Machine Learning", SIAM Review (2018); Sutton and Barto, Reinforcement Learning: An Introduction; Silver et al., "Mastering the game of Go with deep neural networks and tree search", Nature (2016); DeepMind, "AlphaGo Zero: Starting from scratch" (2017); Gal and Ghahramani, "Dropout as a Bayesian Approximation", ICML (2016); Wikipedia, "Stochastic gradient descent", "Monte Carlo tree search", "AlphaGo Zero" and "Equation of State Calculations by Fast Computing Machines".

The silhouette is stylised, not a likeness; the card deal, the tally of a hundred games, the neutron paths, the ENIAC and the pictures of today's uses and the network drawing are illustrations, while the darts, the mini-batch gradients, the random walk, the sampled lines, the tic-tac-toe games and the dropout network are real computations with every number computed.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#montecarlo #machinelearning #ulam #probability
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 Ulam's solitaire
0:05 Los Angeles, 1946
0:48 Why counting fails
1:21 Play it a hundred times
1:38 Darts and pi
2:35 Neutrons at Los Alamos
3:15 Von Neumann, the ENIAC and the name
4:07 The solitaire question today
4:34 Where it works today
5:05 Monte Carlo in machine learning
5:13 Training on random mini-batches
6:15 Metropolis and Markov chain Monte Carlo
7:51 Monte Carlo tree search and AlphaGo
9:09 MC dropout: a network's doubt
9:57 Sampling at every level
10:10 Try it yourself

## Source links (for your records or a pinned comment; not in the description)

- https://mcnp-green.lanl.gov/pdf_files/Article_1987_LAS_Eckhardt_131--141.pdf
- https://mcnpx.lanl.gov/pdf_files/Article_1987_LAS_Metropolis_125--130.pdf
- https://mathshistory.st-andrews.ac.uk/Biographies/Ulam.html
- https://discover.lanl.gov/publications/actinide-research-quarterly/first-quarter-2023/hitting-the-jackpot-the-birth-of-the-monte-carlo-method/
- https://politaire.com/article/canfield.html
- https://en.wikipedia.org/wiki/Monte_Carlo_method
- https://en.wikipedia.org/wiki/Monte_Carlo_N-Particle_Transport_Code
- https://en.wikipedia.org/wiki/Path_tracing
- https://en.wikipedia.org/wiki/Canfield_(solitaire)
- https://en.wikipedia.org/wiki/Equation_of_State_Calculations_by_Fast_Computing_Machines
- https://www.aps.org/apsnews/2022/03/rosenbluth-metropolis-monte-carlo-algorithm
- https://en.wikipedia.org/wiki/Stochastic_gradient_descent
- https://arxiv.org/pdf/1606.04838
- https://people.cs.umass.edu/~barto/courses/cs687/Chapter%205.pdf
- https://en.wikipedia.org/wiki/Monte_Carlo_tree_search
- https://www.cs.princeton.edu/courses/archive/spring16/cos598F/Google-go-nature16.pdf
- https://deepmind.google/blog/alphago-zero-starting-from-scratch/
- https://en.wikipedia.org/wiki/AlphaGo_Zero
- http://proceedings.mlr.press/v48/gal16.pdf

## Tags (about 480 characters, the limit is 500)

Stanislaw Ulam, Monte Carlo method, machine learning, solitaire, estimate pi, random sampling, probability, von Neumann, Nicholas Metropolis, Arianna Rosenbluth, ENIAC, Los Alamos, stochastic gradient descent, mini-batch, Markov chain Monte Carlo, Metropolis algorithm, Monte Carlo tree search, AlphaGo, AlphaGo Zero, reinforcement learning, MC dropout, uncertainty, history of computing, science story

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations and diagrams, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: the narration lines are in episodes/I076_script.md. You can paste them and use YouTube's auto-sync, or keep the burnt-in subtitles alone.
- Playlist: Machine Learning (owner's choice, 2026-12-18); it also fits Mathematics
- Licence: Standard YouTube Licence
- End screen: link I074 Bellman's Backwards Plan (the Bellman equation that reinforcement learning solves, from the same era at RAND)

## Pinned comment (optional)

Challenge: do the rice experiment twice, once with a handful and once with twice as much, and post your two estimates of pi. How much closer did doubling the rice get you? Bonus: how much rice would you need to get pi right to three decimal places?

## Short

Upload the full video first, then the Short, so the Short can link to it.

- Title (41 characters): A Card Game That Changed How We Compute
- Description:

  ---
  In 1946, recovering from brain surgery, Stanislaw Ulam played solitaire and asked what the chances are that a game comes out. Counting was hopeless, so he decided to play it a hundred times and count, and within two years the same trick was running on one of the first electronic computers. How did a card game get there? The full story, all the way to machine learning, is on the channel.

  Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

  #montecarlo #ulam #mathematics #shorts
  ---

- Related video: Ulam's Solitaire (the full episode)
- Pinned comment: Try it: throw random dots into a square with a circle inside, and count. How many dots before you get 3.14?
- Instagram Reel caption: In 1946, recovering from brain surgery, the mathematician Stanislaw Ulam played solitaire and asked a simple question: what are the chances a game comes out? Counting all the shuffles was hopeless, so he played it many times and counted. Here is the same trick finding pi with random darts. Within two years it was running on one of the first electronic computers. Full story on our YouTube channel, Ideas, Figured Out. #montecarlo #mathematics #probability #science
- Challenge answer (for replies): the error shrinks like 1.64/√N, so getting within about 0.0005 of pi typically takes around ten million darts; you can land there sooner by luck.
