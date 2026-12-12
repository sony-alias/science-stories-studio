# I079 Sutton's Guess: learning from the gap between guesses

Idea I079, "The Rat, the Reward and the Guess". Story after Richard S. Sutton and Andrew G. Barto, *Reinforcement
Learning: An Introduction* (2nd ed., MIT Press, 2018), Chapter 1, Section 1.7 "Early History of Reinforcement
Learning" (pp. 13-22 in that edition; the section number answers the Idea's note). The book's chapter was read
only through its table of contents and a partial text; every fact below was checked against the sources listed
at the end. The working title's "rat" became Thorndike's kitten and Schultz's monkeys, because those are the
animals in the experiments the story uses.
Voice: Kokoro af_heart at speed 0.9. Scenes `SuttonTD` (6:12), `SuttonShort` (0:39) and `SuttonThumb` in `episodes/I079_sutton_td.py`.

## Narration

**Title.** Science Stories. Sutton's guess.

**Thorndike's kittens, 1898**
- In 1898, the American psychologist Edward Thorndike shut a hungry kitten inside a wooden box.
- Outside, in plain sight, he left some food.
- The door would open only if the kitten pulled a loop of cord.
- At first, the kitten clawed and pushed at everything it could reach.
- Sooner or later, by accident, it pulled the loop, and the door swung open.
- Thorndike put it back in the box, again and again, and timed every escape.
- On average, the escapes got quicker.
- The useless moves faded away, and the move that worked was kept.
- This rule became known as the Law of Effect.
- An action that brings a satisfying result becomes more likely to happen again.

**The puzzle: rewards that come late**
- It is a simple rule, and it works well when the reward comes straight away.
- But most rewards come late.
- A game of chess is won or lost only at the very end, after dozens of moves.
- So which of those moves deserves the credit?

**Richard Sutton**
- Eighty years after Thorndike's kittens, this puzzle caught a young man named Richard Sutton.
- He had studied psychology at Stanford University.
- In 1978, he began working with Andrew Barto, at the University of Massachusetts in Amherst.
- Together, they asked how a machine could learn from rewards that arrive late.

**The weather forecaster**
- In a paper published in 1988, Sutton explained his answer with a weather forecast.
- Imagine a forecaster who, every day of the week, predicts whether it will rain on Saturday.
- On Monday, she gives it a thirty percent chance.
- On Tuesday, she says fifty.
- On Wednesday, seventy.
- The obvious way to learn is to wait for Saturday.
- Then you see whether it rained, and you correct every forecast of the week.
- But that means keeping every forecast in memory, and learning nothing until the end.
- Sutton's idea was to stop waiting.
- Compare each day's forecast with the next day's forecast.
- If Tuesday said fifty, then Monday's thirty was probably too low.
- So nudge Monday's forecast up a little, straight away.
- The change from one guess to the next becomes the teacher.
- He gave the method a name.
- Temporal-difference learning.
- Put simply, you learn a guess from a guess.

**The corridor**
- Let's watch it work, one step at a time.
- Here is a corridor of six squares.
- An explorer enters at the left, and walks to the right.
- At the far end waits a reward, worth one point.
- Each square holds a guess about how much reward is still to come.
- At the start, every guess is zero.
- Here is the rule, said in words.
- After each step, take the reward you just got, and add the guess of the square you are now on.
- That is what really came next.
- Subtract the guess you had a moment ago.
- The difference is called the prediction error.
- It is a measure of surprise.
- Then move your old guess halfway towards what came next.
- On the first walk, nothing happens until the very last step.
- Then the reward arrives, and the last square's guess jumps to one half.
- On the second walk, the square before it notices.
- Its neighbour now promises more than it expected, so it raises its own guess too.
- Walk after walk, the value spreads backwards, one square at a time.
- No square ever waits for the end.
- Each one only listens to the square in front of it.

**Where the surprise happens**
- Now watch where the surprise happens.
- On the first walk, the surprise comes at the very end, when the reward arrives.
- After many walks, the reward at the end is no surprise at all.
- The surprise has moved to the moment the explorer enters the corridor.
- That is the first sign that a reward is on its way.
- And if, one day, the reward is missing?
- Then the last step brings a negative surprise.

**In a living brain**
- Nine years after Sutton's paper, the same pattern turned up in a living brain.
- Wolfram Schultz had recorded dopamine cells in the brains of monkeys.
- A small light came on, and soon after, a drop of fruit juice arrived.
- Before the monkey had learned the pattern, the cells fired a burst when the juice came.
- After learning, they fired at the light instead, and hardly reacted to the juice.
- And when the juice was held back, their firing dipped below normal, exactly when it should have come.
- In 1997, Schultz and two theorists, Peter Dayan and Read Montague, published the comparison in the journal Science.
- The cells seemed to be signalling the prediction error.

**Where it works today**
- Today, learning from prediction errors sits at the heart of reinforcement learning.
- In neuroscience, it is among the best explanations we have for what the dopamine system does.
- In computing, reinforcement learning was behind AlphaGo, which beat the best human Go players in 2016 and 2017.
- And a form of it, learning from human feedback, is one of the stages in training chatbots like ChatGPT.
- In March 2025, Sutton and Barto were named winners of the Turing Award, for laying the foundations of reinforcement learning.

**Try it yourself**
- Try it yourself, with three cups and a coin.
- Ask a friend to hide the coin under one cup each round, secretly favouring one of them.
- Write down a guess for each cup, and start each one at one third.
- After each round, look at every cup.
- Score it one if the coin was there, and zero if it was not.
- Then move that cup's guess one tenth of the way towards its score.
- After thirty rounds or so, the biggest guess will usually point at your friend's favourite cup.
- Every nudge you make is a prediction error.
- It is the signal Sutton built into machines, and the one Schultz found in the brain.
- Learning, it turns out, can be as simple as being a little less wrong than you were a moment ago.

## Short

- Richard Sutton wanted to know how a machine could learn from a reward that comes late.
- A game is won only at the end. So which move earned the win?
- His answer was to stop waiting, and compare each guess with the next guess.
- Watch the value of a reward spread backwards along this corridor, one square at a time.
- No square waits for the end. Each one learns from the square next to it.
- Years later, scientists recording dopamine cells in monkey brains found a strangely familiar pattern.
- So what were those cells doing?
- The full story is on the channel.

## On screen, illustrative or computed

- Sutton's portrait is a stylised silhouette, not a likeness. The puzzle box is a schematic.
- The kitten's learning curve is a schematic, labelled "not Thorndike's data".
- The forecaster's 30%, 50% and 70% are made up for the example (labelled); the nudge 30 -> 40 is halfway to 50.
- The corridor is a real TD(0) computation: six squares, reward 1 on leaving the last, step size 1/2, no
  discounting, the moment before entering valued at 0. Walk 1 gives the last square 0.5; walk 2 gives 0.25 and
  0.75; after 40 walks every guess is 1 and the only prediction error left is on entering (1.0). With the reward
  withheld, the last step's error is -1. All asserted in the episode file.
- The dopamine spike rows are a schematic after Fig. 1 of Schultz, Dayan and Montague (1997), labelled.
- The cup game is a simulated game (seed 79): favourite cup 60% of the time, step 1/10. Over 500 simulated
  games of 30 rounds the favourite has the biggest guess about 96% of the time, hence "usually".
- The brain, Go board and chat bubbles are schematics.

## Decisions

- Centred the story on Richard Sutton and his puzzle (credit for late rewards), with Thorndike as the
  starting point and Schultz's recordings as the payoff, because the Idea row names no single person.
- Left out TD-Gammon and any claim that AlphaGo or ChatGPT use temporal-difference learning specifically: the
  sources checked support only "reinforcement learning" for those. Left out the Rescorla-Wagner model (not read
  in a source tonight).
- No year is given for the name "Law of Effect": Wikipedia's dates conflict (1898, 1905, 1911).

## Sources

1. R. S. Sutton and A. G. Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (MIT Press, 2018), Ch. 1,
   Section 1.7 (table of contents and partial text): the three threads (trial and error from animal learning;
   optimal control; temporal differences); Thorndike's "Law of Effect"; Sutton (1988) separating TD learning
   from control. https://people.engr.tamu.edu/guni/csce421/files/RLbook2018.pdf
2. E. L. Thorndike, "Animal Intelligence: An Experimental Study of the Associative Processes in Animals",
   *Psychological Review Monograph Supplements* 2(4) (1898), excerpt reprinted in *American Psychologist* 53
   (1998): hungry animals in enclosures they escape "by some simple act, such as pulling at a loop of cord";
   "food was left outside in sight"; subjects "cats (or rather kittens), dogs and chicks"; times of successive
   trials recorded. https://www.appstate.edu/~steelekm/classes/psy5300/Documents/Thorndike1898.pdf
3. Wikipedia, "Law of effect": the cat took less and less time to escape on average; satisfying results make
   a response more likely. https://en.wikipedia.org/wiki/Law_of_effect
4. R. S. Sutton, "Learning to Predict by the Methods of Temporal Differences", *Machine Learning* 3 (1988), 9-44:
   TD methods "assign credit by means of the difference between temporally successive predictions"; the
   weatherman predicting "on each day of the week whether it will rain on the following Saturday"; less memory.
   https://jmvidal.cse.sc.edu/library/sutton88a.pdf
5. W. Schultz, P. Dayan and P. R. Montague, "A Neural Substrate of Prediction and Reward", *Science* 275 (14 March
   1997), 1593-1599: monkeys, a small light, fruit juice; bursts at unpredicted reward; after learning, bursts at
   the light and none at the reward; depression "exactly at the time" an omitted reward should have come; the
   match with the TD prediction error. https://pubmed.ncbi.nlm.nih.gov/9054347/ and
   https://web.math.princeton.edu/~sswang/fundamental-readings-for-Wang-lab-members/schultz_montague97_science.pdf
6. ACM, "2024 ACM A.M. Turing Award" (announced March 2025): citation "for developing the conceptual and algorithmic
   foundations of reinforcement learning"; Sutton's BA in psychology from Stanford, MS and PhD at UMass Amherst;
   Barto his PhD and postdoctoral advisor; collaboration began in 1978 at UMass Amherst; AlphaGo's victories over
   the best human Go players in 2016 and 2017; RLHF as the second training phase of ChatGPT; RL algorithms among
   the best explanations of findings on the dopamine system. https://awards.acm.org/about/2024-turing
7. University of Alberta, "Rich Sutton receives the 2024 ACM A.M. Turing Award" (5 March 2025).
   https://ualberta.ca/en/computing-science/news-and-events/news/2025/march/rich-sutton-receives-the-2024-acm-am-turing-award.html
