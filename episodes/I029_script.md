# I029 A Margin Too Small: script (v2 dark-mode episode)

Episode file: `episodes/I029_fermat_margin.py` (scene `FermatMargin`). Story after Simon Singh, *Fermat's Enigma* (1997).
One narration call per paragraph below (SCRIPT_STYLE.md beats). Voice af_heart, speed 0.93, 0.7 s between beats, 1.2 s at section turns. No burnt-in subtitles: upload this text as YouTube captions.


## 1. Cold open: the anomaly

Here's a curve that's full of perfect points. Every dot on this circle comes from a right triangle with whole-number sides, like three, four and five.

That's the equation x squared plus y squared equals z squared. It has infinitely many whole-number answers.

Now change one number. Make the squares into cubes.

Every single point falls off the curve. Search as far as you like, and you won't find one.

In the sixteen-thirties, a French lawyer named Pierre de Fermat claimed it's never possible, for cubes or for any higher power.

He wrote it in the margin of an ancient Greek book on numbers, Diophantus's Arithmetica. Then he added one infuriating line.

His note said, I have a truly marvellous demonstration of this proposition, which this margin is too narrow to contain.

Finding out what really fitted in that margin would take mathematicians more than three and a half centuries.


## 2. The naive fix: just search

So why not just search? Let's try cubes. Pick two whole numbers, cube them, add them, and see if the total's a cube.

Six cubed plus eight cubed is seven hundred and twenty-eight. Nine cubed is seven hundred and twenty-nine.

Missed by one. And nine cubed plus ten cubed makes one thousand, seven hundred and twenty-nine. Twelve cubed is just one less.

By the early nineteen-nineties, the theorem had been proved, exponent by exponent, for every prime up to four million. But a search can't prove a never. There's always a bigger number you haven't tried.


## 3. Toy model: infinite descent

Fermat did leave one real proof, for fourth powers. It uses a trick now called infinite descent.

Suppose a closely related equation had a whole-number solution. Fermat showed it would always hand you a smaller one.

And that smaller one hands you a smaller one again, forever. But whole numbers can't shrink forever. Sooner or later they'd have to go below one.

So the first solution never existed. That settles fourth powers, and with them every exponent divisible by four.

Euler handled cubes in 1770, though his proof needed patching. Then, in 1847, Ernst Kummer proved it for a whole family he called regular primes.

But his method broke on thirty-seven, fifty-nine and sixty-seven, and on infinitely many primes beyond. Case by case, the job could never end.


## 4. Turning point: the bridge

The way through came from a direction nobody expected. Around 1955, two Japanese mathematicians, Yutaka Taniyama and Goro Shimura, suspected a hidden bridge between two distant worlds of mathematics.

On one side are elliptic curves, smooth loops like this one. On the other are modular forms, functions with an almost impossible amount of symmetry.

In 1984, Gerhard Frey noticed something strange. If Fermat's equation had a solution, you could build an elliptic curve so odd that it couldn't sit on that bridge at all.

In 1986, Ken Ribet proved Frey right. So if the bridge really held for curves like these, Fermat's solutions couldn't exist.

Andrew Wiles heard the news and went to work, in secret, for seven years.

On the twenty-third of June 1993, at the Isaac Newton Institute in Cambridge, he ended a series of lectures by announcing a proof.

Then, during checking, a gap turned up. For about a year, it wouldn't close.

On the nineteenth of September 1994, working with Richard Taylor, Wiles saw how to repair it.

The proof filled the whole May 1995 issue of the Annals of Mathematics. It runs to more than a hundred pages.

And it rests on mathematics that didn't exist in Fermat's day. Wiles has said Fermat couldn't possibly have had this proof, and that he probably fooled himself.


## 5. Callback

So here's the scale of it. One line in a margin, and more than a hundred pages to answer it, three and a half centuries later.

Wiles first met Fermat's note as a ten-year-old, in a library book in Cambridge. It was called The Last Problem, by Eric Temple Bell.

About thirty years later, he proved why the curve from the start has no perfect points at all.


## Try it yourself

Try it yourself. Write a short program that cubes every pair of whole numbers up to a thousand, and looks for sums that miss a cube by exactly one.

You'll find six, eight and nine straight away, and nine, ten and twelve. You'll never find a miss of zero.

## Sources

- MacTutor, "Fermat's last theorem" (University of St Andrews): margin note in his copy of Diophantus's *Arithmetica*, around the 1630s; Fermat's surviving proof (right-triangle area not a square, from which n = 4 follows); Euler's 1770 n = 3 proof and its fallacy; Kummer 1847, regular primes, the irregular primes 37, 59, 67 below 100; Jensen 1915, infinitely many irregular primes; 23 June 1993 announcement at the Isaac Newton Institute; that Fermat may have realised his proof was wrong. https://mathshistory.st-andrews.ac.uk/HistTopics/Fermat's_last_theorem/
- MacTutor, "Andrew John Wiles": aged ten, E. T. Bell's *The Last Problem* in his local public library; seven years of work; Frey's curve y^2 = x(x - a^n)(x + b^n); 19 September 1994; Richard Taylor; *Annals of Mathematics* 1995. https://mathshistory.st-andrews.ac.uk/Biographies/Wiles/
- Simon Singh, "Who is Andrew Wiles?": ten years old, Milton Road library (Cambridge), *The Last Problem* by Eric Temple Bell; seven years in complete secrecy; Ribet and Frey's bridge. https://simonsingh.net/books/fermats-last-theorem/who-is-andrew-wiles
- NOVA (PBS), "Andrew Wiles on Solving Fermat" (2000): the note's English wording ("I have a truly marvelous demonstration of this proposition which this margin is too narrow to contain"); Wiles: "Fermat couldn't possibly have had this proof" and "I think he fooled himself into thinking he had a proof." https://www.pbs.org/wgbh/nova/article/andrew-wiles-fermat/
- NSF, "350 years later, Fermat's last theorem finally...": Ribet 1986; 23 June 1993; an error in part of the argument; fixed about a year later with Richard Taylor; more than a hundred pages. https://www.nsf.gov/news/350-years-later-fermats-last-theorem-finally
- Wikipedia, "Fermat's Last Theorem": note around 1637, published in the 1670 edition by his son; Fermat's infinite descent; Frey 1984; Ribet 1986; Shimura and Taniyama around 1955; proved for all prime exponents up to four million before Wiles. https://en.wikipedia.org/wiki/Fermat%27s_Last_Theorem
- Wikipedia, "Wiles's proof of Fermat's Last Theorem": error found September 1993; 19 September 1994; the two papers filled the May 1995 issue of *Annals of Mathematics* (Wiles, vol. 141, pp. 443-551; Taylor and Wiles, pp. 553-572). https://en.wikipedia.org/wiki/Wiles%27s_proof_of_Fermat%27s_Last_Theorem

## What's illustrative or uncertain

- The modular-form picture is an illustration of symmetry, not a plot of a real modular form; the elliptic curves are drawn with small stand-in numbers, not a real Frey curve.
- The note's date: sources give "around 1630" (MacTutor) and "around 1637" (Wikipedia), so the script says "the sixteen-thirties".
- Years Wiles worked in secret: most sources say seven (Singh, MacTutor, NSF); NOVA quotes him saying eight. The script says seven.
- Silhouettes are stylised, not likenesses. The near misses (6, 8, 9 and 9, 10, 12) are checked by asserts in the episode file.
