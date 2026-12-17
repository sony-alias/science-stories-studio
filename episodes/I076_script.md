# I076 Ulam's Solitaire: the Monte Carlo idea

Story after Stanislaw Ulam, *Adventures of a Mathematician* (1976). The book itself was not consulted
directly; every fact below was checked against the sources listed at the end.
Voice: Kokoro af_heart at speed 0.9. Scenes `UlamMonteCarlo`, `UlamShort` (0:44) and `UlamThumb` in `episodes/I076_ulam_monte_carlo.py`.

v2 (2026-12-18, owner's review): three lines rewritten for cadence (the diagnosis, "lay the game out, say", the Pixar
line) and a new chapter, *Monte Carlo in machine learning*, for the Machine Learning playlist.

## Narration

**Title.** Science Stories. Ulam's solitaire.

**The morning in 1946**
- One morning in 1946, in Los Angeles, a mathematician named Stanislaw Ulam woke up and found that he could not speak.
- He had just become a professor at the University of Southern California.
- *(a beat)* Doctors found that he had encephalitis.
- That's an inflammation of the brain.
- Within hours, he was in emergency surgery.
- He survived. And while he recovered, he passed the time playing solitaire.
- His game was called Canfield. Fifty-two cards are laid out by strict rules, and most of the time, the game does not come out.
- So Ulam asked himself a simple question. What are the chances that a game of Canfield comes out?

**The obvious answer: count**
- He was a superb mathematician, so first he tried to work it out exactly, by counting.
- But think about how many ways a deck of fifty-two cards can be shuffled.
- There are fifty-two choices for the first card. Then fifty-one for the second. Then fifty for the third.
- Multiply them all the way down to one, and you get a number with sixty-eight digits.
- And every one of those deals can be played in many different ways.
- He later wrote that he spent a lot of time trying, with pure combinatorial calculations.

**The idea**
- Then he had a more practical thought.
- Why not just play the game a hundred times?
- Then simply count how many times it comes out.
- If it came out in three games of a hundred, the chance would be about three in a hundred.
- You don't calculate the answer. You sample it.

**Built up: darts and pi**
- To see why this works, let's try it on a question whose answer we already know.
- Draw a square, two units across, and fit a circle inside it, one unit in radius.
- The square's area is four. The circle's area is pi.
- So if you throw darts at random into the square, the share that land inside the circle should be pi over four.
- Multiply that share by four, and you have an estimate of pi.
- Ten darts give only a rough guess.
- A hundred darts do better. A thousand, better still.
- But notice how slowly it improves.
- Here is the error, averaged over two hundred separate runs.
- It shrinks with the square root of the number of darts. To make the error ten times smaller, you need a hundred times more darts.
- That's the price. The reward is that the method doesn't care how complicated the game is.
- If you can play it, you can sample it.

**Why it mattered: neutrons**
- Ulam saw that the new electronic computers could play such games thousands of times.
- And he thought at once of a far more serious game. Neutrons.
- During the war, Ulam had worked at Los Alamos, on the atomic bomb.
- Physicists there needed to know what neutrons do inside a lump of uranium.
- A neutron flies until it hits a nucleus. Then it may bounce off, or be swallowed, or split the nucleus and set new neutrons free.
- Every step is a matter of chance, and the possibilities branch without end.
- But you can follow one neutron at a time, rolling dice at every collision, and count what happens.
- Ulam described the idea to his colleague John von Neumann.
- In March 1947, von Neumann wrote out a plan for a computer to follow a hundred neutrons through their collisions.
- In the spring of 1948, the first of these calculations ran on the ENIAC, one of the first electronic computers.
- Von Neumann's wife, Klára, helped prepare the machine, with the physicist Nicholas Metropolis.
- Metropolis also suggested the method's name.
- Ulam had an uncle who would borrow money from relatives, because he just had to go to Monte Carlo.
- So the method was named after the casino town. The Monte Carlo method.
- Ulam was not quite the first. In the nineteen-thirties, Enrico Fermi had used the same trick in Rome, but he never published it.

**Payoff: the solitaire question**
- And Ulam's solitaire question? It is still answered his way.
- In 2013, a programmer named Jan Wolter had a computer solver play fifty thousand random deals of Canfield.
- It found a way to win about seventy-one percent of them.
- Skilled human players, he reports, win something like a third of their games.
- Ulam's question was answered by Ulam's method. Lay it out many times, and count.

**Where it works today**
- That idea now works in many fields.
- Los Alamos still develops a Monte Carlo code called MCNP. It is used for radiation shielding, reactor design and medical physics.
- Weather forecasters run their models many times from slightly different starts, to see how sure a forecast is.
- And animated films are lit by tracing random paths of light.
- Pixar first made a whole film this way in 2016.
- That film was Finding Dory.

**Monte Carlo in machine learning** (new in v2)
- Ulam's idea is also at the heart of machine learning.
- It turns up there in at least four different ways.

*1. Learning from a random handful*
- The first is how most neural networks learn.
- A network makes predictions, and we measure how wrong they are, on average.
- To improve, it needs to know which way to nudge each of its settings to make that average error smaller.
- That direction is called the gradient.
- But training data can hold millions of examples. Measuring them all at every step is far too slow.
- So the network takes a small random handful of examples, called a mini-batch, and estimates the direction from those alone.
- That's Ulam's trick again. Don't calculate the average. Sample it.
- It's called stochastic gradient descent, and it's the standard way to train neural networks.
- Here's the nuance. Each step points roughly the right way, but it wobbles.
- With four examples in a batch, the arrows scatter widely. With sixty-four, they scatter about four times less.
- It's the same square-root law as the darts.
- So in practice, many quick, wobbly steps usually beat a few slow, exact ones.

*2. A walk through what is likely*
- The second idea came out of Los Alamos in 1953.
- Five scientists published a way to simulate how atoms arrange themselves. It ran on a Los Alamos computer called the MANIAC.
- Nicholas Metropolis was the first author.
- But Marshall Rosenbluth later said that he and his wife, Arianna, did almost all the work. Arianna wrote all the code.
- Their method is a walk that wanders through the possibilities, and spends more time where they are more likely.
- At each step, it proposes a small random move.
- If the new spot is more likely, it always goes there.
- If it's less likely, it goes there only sometimes. The chance is how likely the new spot is, divided by how likely the old one is.
- Here's the subtle part. The rule only ever compares two spots. So you never need the total of all the probabilities, which is often impossible to calculate.
- Count where the walker spends its time, and the shape of the whole landscape appears.
- This family of methods is called Markov chain Monte Carlo. It became a cornerstone of modern data science.
- In machine learning, it lets you keep many models instead of one. Here, the walker samples lines that fit eight points.
- Near the data, they agree. Far from it, they fan out. The spread shows what the data can't tell you.
- But there's a catch. Each step starts from the last one, so neighbouring samples are alike.
- And the first steps still remember where the walk began, so they are thrown away.

*3. Judging moves with random games*
- Third, games. From the early nineteen-nineties, programmers tried Ulam's trick on the game of Go.
- In 2006, Rémi Coulom gave it a name. Monte Carlo tree search.
- To judge a move, play many random games from it, right to the end, and count how often you win.
- Here it is on tic-tac-toe. Three hundred random games after each possible move.
- One move wins far more often than the rest. It's the move a good player would choose.
- Reinforcement learning often judges a position the same way, by averaging the rewards of many complete games.
- In 2016, a program from DeepMind called AlphaGo joined this search to neural networks, and beat the professional player Lee Sedol, four games to one.
- It still played fast random games to help judge each position.
- Its successor, AlphaGo Zero, dropped those random games entirely. A neural network judged each position instead.
- It learned only by playing against itself, starting from completely random play.
- Then it beat the version that had beaten Lee Sedol, a hundred games to nothing.
- The random games were gone. The sampling wasn't. It learned from millions of its own games.

*4. Measuring a network's doubt*
- Fourth, doubt. In 2016, Yarin Gal and Zoubin Ghahramani showed a cheap way to ask a network how sure it is.
- Many networks are trained with dropout, which switches off random parts of the network at each step.
- They kept dropout switched on when making predictions, and ran the same input through many times.
- Each run gives a slightly different answer. The average is the prediction. The spread is the doubt.
- They called it MC dropout. The M C stands for Monte Carlo.
- The nuance is that it's only an approximation.
- Far from the training data, the spread should be much wider. In a small network we trained for this video, it was only a little wider.
- So it's a useful warning light, not an exact measurement.

*Wrap*
- So machine learning samples at every level. It samples to train, to believe, to play, and to doubt.
- And every time, it pays Ulam's price. To halve the noise, you need four times the samples.

**Try it yourself**
- Try it yourself. Draw a square on paper, and a quarter circle from one corner, with the square's side as its radius.
- Drop a handful of rice over it, and count the grains inside the curve, and the grains in the whole square.
- Four times the share inside is your estimate of pi. Then use twice as much rice, and see how slowly it improves.
- Ulam's lesson fits in one line. When a problem is too hard to calculate, play it many times, and count.

## Short

- In 1946, while recovering from brain surgery, the mathematician Stanislaw Ulam played solitaire, and asked a question.
- What are the chances that a game comes out?
- Counting was hopeless. Fifty-two cards can be shuffled in a number of ways with sixty-eight digits.
- So he had another idea. Play it a hundred times, and count.
- Here's the same trick on a circle. Throw random darts into a square, count the ones inside, and pi appears.
- Within two years, this trick was running on one of the first electronic computers, following neutrons. How did a card game get there?
- The full story is on the channel.

## On screen, illustrative or computed

- Ulam's portrait is a stylised silhouette, not a likeness.
- The card layout is a schematic Canfield deal; the tally of a hundred games is an illustration, not real games.
- 52! = 80,658,175,170,943,878,571,660,636,856,403,766,975,289,505,440,883,277,824,000,000,000,000 (68 digits), computed.
- The darts are a real pseudo-random sample (seed 7): 10 darts give 2.8, 100 give 3.12, 1,000 give 3.116,
  3,000 shown on screen. The error plot is the root-mean-square error of 200 independent runs, computed,
  against 1.64/√N (1.64 = 4·√(p(1−p)), p = π/4).
- Neutron paths, the weather ensemble and the light paths are schematics.
- Machine-learning chapter, all computed in the scene file and checked with asserts:
  - Gradients: a toy line fit to 2,000 points (y = 1.5x + 0.5 + noise). 40 mini-batches of 4 and of 64 from the
    same starting guess; their scatter (RMS) differs by 3.9 times (1/√16 = 1/4). The path is 40 steps with
    batches of 8 and ends within 0.15 of the bottom of the error bowl.
  - Metropolis walk: 6,000 steps on a made-up two-hill landscape, first 100 thrown away; 60% of the kept steps lie
    near the big hill, 14% near the small one. 30 lines sampled for 8 points: spread ±0.10 at the data, ±0.70 at x = 2.
  - Tic-tac-toe (X at 0 and 8, O at 2 and 4, X to move): X wins out of 300 random games after each move:
    square 1: 61, 3: 113, 5: 65, 6: 204, 7: 132. Square 6 blocks O's diagonal and makes two threats.
  - MC dropout: a 1-128-128-1 tanh network with dropout 0.2, trained on 44 noisy points of sin(1.4x) between
    -2.2 and 2.2; 100 passes at x = 1.2 give average 0.99 (true 0.99), spread ±0.14; at x = 3.8, spread ±0.18,
    only 1.3 times wider. The network drawing is a schematic.

## Sources

1. R. Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", *Los Alamos Science* 15 (1987), 131-141:
   Ulam's 1983 remarks (1946, convalescing, Canfield, 52 cards, "pure combinatorial calculations",
   "lay it out say one hundred times and simply observe and count", fast computers, neutron diffusion, described
   to von Neumann); von Neumann's March 1947 letter to Richtmyer (100 neutrons through 100 collisions, ENIAC).
   https://mcnp-green.lanl.gov/pdf_files/Article_1987_LAS_Eckhardt_131--141.pdf
2. N. Metropolis, "The Beginning of the Monte Carlo Method", *Los Alamos Science* 15 (1987), 125-130: the name
   and Ulam's uncle ("just had to go to Monte Carlo"); letter of 11 March 1947; Klari von Neumann and Metropolis
   reprogramming the ENIAC; Fermi's earlier, unnamed use in Rome.
   https://mcnpx.lanl.gov/pdf_files/Article_1987_LAS_Metropolis_125--130.pdf
3. MacTutor History of Mathematics, "Stanisław Marcin Ulam": born 13 April 1909; 1946 Los Angeles, newly appointed
   professor at USC, unable to speak, operation after diagnosis of encephalitis (quoting G.-C. Rota); the solitaire
   quotation; *Adventures of a Mathematician* (1976). https://mathshistory.st-andrews.ac.uk/Biographies/Ulam.html
4. O. Summerscales, "Hitting the jackpot: the birth of the Monte Carlo method", Los Alamos National Laboratory,
   *Actinide Research Quarterly* (2023): emergency brain surgery within 24 hours; first ENIAC runs April-May 1948;
   Klára von Neumann's coding; the name.
   https://discover.lanl.gov/publications/actinide-research-quarterly/first-quarter-2023/hitting-the-jackpot-the-birth-of-the-monte-carlo-method/
5. J. Wolter, "Experimental Analysis of Canfield Solitaire", Politaire (2013): solver on 50,000 deals, 35,606 won
   (about 71%); skilled players claim about 35%. https://politaire.com/article/canfield.html
6. Wikipedia, "Monte Carlo method": Fermi in the 1930s, unpublished; ensemble weather forecasting.
   https://en.wikipedia.org/wiki/Monte_Carlo_method
7. Wikipedia, "Monte Carlo N-Particle Transport Code": developed by Los Alamos; shielding, reactor design, medical
   physics. https://en.wikipedia.org/wiki/Monte_Carlo_N-Particle_Transport_Code
8. Wikipedia, "Path tracing": uses the Monte Carlo method; Kajiya 1986; Pixar's first feature-length path-traced
   film, Finding Dory (2016). https://en.wikipedia.org/wiki/Path_tracing
9. Wikipedia, "Canfield (solitaire)": a game that cannot be completed successfully very often.
   https://en.wikipedia.org/wiki/Canfield_(solitaire)

Machine-learning chapter (v2)

10. Wikipedia, "Equation of State Calculations by Fast Computing Machines": Metropolis, A. W. and M. N. Rosenbluth,
    A. H. and E. Teller, J. Chem. Phys. 21, 1087 (1953); MANIAC at Los Alamos; acceptance rule (always if the energy
    falls, otherwise with probability exp(-ΔE/kT)); Marshall Rosenbluth's account that he and Arianna did the work.
    https://en.wikipedia.org/wiki/Equation_of_State_Calculations_by_Fast_Computing_Machines
11. S. Chen, "Rosenbluth, Metropolis and the Monte Carlo algorithm", APS News (March 2022): "Arianna did all the
    programming"; "he and Arianna did almost all the work"; Metropolis "provided the computer"; MCMC "a cornerstone
    of modern data science". https://www.aps.org/apsnews/2022/03/rosenbluth-metropolis-monte-carlo-algorithm
12. Wikipedia, "Stochastic gradient descent": gradient estimated from a randomly selected subset (mini-batch);
    Robbins and Monro (1951); "the de facto standard algorithm for training artificial neural networks".
    https://en.wikipedia.org/wiki/Stochastic_gradient_descent
13. L. Bottou, F. E. Curtis, J. Nocedal, "Optimization Methods for Large-Scale Machine Learning", SIAM Review (2018),
    §3.3: SG "employs information more efficiently than a batch method" and is favoured for large data under a time
    budget. https://arxiv.org/pdf/1606.04838
14. R. S. Sutton and A. G. Barto, *Reinforcement Learning: An Introduction*, ch. 5 slides: Monte Carlo methods "learn
    from complete sample returns"; "average returns observed after visits to s".
    https://people.cs.umass.edu/~barto/courses/cs687/Chapter%205.pdf
15. Wikipedia, "Monte Carlo tree search": random playouts to the end; Brügmann's Go program (1992, report 1993);
    Coulom named it in 2006; AlphaGo (2016) combined it with neural networks and beat Lee Sedol 4-1.
    https://en.wikipedia.org/wiki/Monte_Carlo_tree_search
16. D. Silver et al., "Mastering the game of Go with deep neural networks and tree search", Nature 529 (2016): MCTS
    combined with policy and value networks; leaf evaluation mixes the value network with a fast rollout.
    https://www.cs.princeton.edu/courses/archive/spring16/cos598F/Google-go-nature16.pdf
17. DeepMind, "AlphaGo Zero: Starting from scratch" (18 October 2017): no rollouts; self-play "starting from
    completely random play"; 100-0 against the version that beat Lee Sedol after three days.
    https://deepmind.google/blog/alphago-zero-starting-from-scratch/ ; Wikipedia, "AlphaGo Zero": 4.9 million
    self-play games in the first three days. https://en.wikipedia.org/wiki/AlphaGo_Zero
18. Y. Gal and Z. Ghahramani, "Dropout as a Bayesian Approximation", ICML (2016), §4: "T stochastic forward passes
    ... averaging the results"; variance from the sample variance; "We refer to this Monte Carlo estimate as MC
    dropout." http://proceedings.mlr.press/v48/gal16.pdf
