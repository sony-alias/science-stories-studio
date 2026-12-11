# I076 Ulam's Solitaire: the Monte Carlo idea

Story after Stanislaw Ulam, *Adventures of a Mathematician* (1976). The book itself was not consulted
directly; every fact below was checked against the sources listed at the end.
Voice: Kokoro af_heart at speed 0.9. Scenes `UlamMonteCarlo` (5:41), `UlamShort` (0:44) and `UlamThumb` in `episodes/I076_ulam_monte_carlo.py`.

## Narration

**Title.** Science Stories. Ulam's solitaire.

**The morning in 1946**
- One morning in 1946, in Los Angeles, a mathematician named Stanislaw Ulam woke up and found that he could not speak.
- He had just become a professor at the University of Southern California.
- Doctors found encephalitis, an inflammation of the brain. Within hours, he was in emergency surgery.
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
- Why not lay the game out, say, a hundred times, and simply count how many times it comes out?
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
- And animated films are lit by tracing random paths of light. Pixar's first feature film made this way was Finding Dory, in 2016.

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
