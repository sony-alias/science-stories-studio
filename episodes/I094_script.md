# I094 Easy One Way, Hard the Other (Series S01, Part 2 of 5)

Real people: William Stanley Jevons; Derrick Norman Lehmer; Frank Nelson Cole (and E. T. Bell, who asked him the
famous question); Solomon Golomb; Carl Pomerance; John Pollard.
Status: script for review. About 990 words, roughly 7 to 8 minutes with the pictures.

## Narration

**So far**

1. Science Stories. The lock with a public key. Part two: easy one way, hard the other.
2. So far: for two thousand years, every secret message needed a shared key. And the key had to be carried, by a
   courier who could be bribed, followed or captured.
   *Picture: Gifford's barrel and the Enigma key sheet from Part 1, side by side.*
3. To get rid of the courier, we need something strange: a lock that anyone can snap shut, but only one person can
   open.
4. That needs a step that is easy to do, [pause] and very hard to undo.

**Jevons's challenge**

5. In 1874, an English economist and logician, William Stanley Jevons, published a book called The Principles of
   Science.
   *Picture: a stylised cameo; a book spine with the title and year.*
6. In it he asked his readers a question. Which two numbers, multiplied together, make eight billion, six hundred
   and sixteen million, four hundred and sixty thousand, seven hundred and ninety-nine?
   *Picture: 8,616,460,799 written large.*
7. And he added that he thought it unlikely anyone but himself would ever know.
8. He was making a point about direction. Some things are easy to do and hard to undo.
9. Here is the easy direction. [pause] Jevons's two numbers were 89,681 and 96,079.
10. Multiply them with pencil and paper. Five digits times five digits is twenty-five little multiplications, and
    some adding. A patient student finishes in a few minutes.
    *Picture: long multiplication filling in, row by row, ending in 8,616,460,799.*
11. Now the hard direction. You are handed only the answer: 8,616,460,799.
12. Where do you start?

**Why there is no road back**

13. Multiplying mixes two numbers into one, and the result keeps no seams. Nothing in 8,616,460,799 points to
    89,681.
14. It's like stirring two paints together. Mixing takes a second. Getting the two colours back out is another
    matter.
    *Picture: a blue and a yellow swirl merging into green.*
15. The last digit gives a small clue. A number ending in nine must come from two factors ending in one and nine,
    three and three, or seven and seven. That rules some things out, but it leaves a huge number of possibilities.
16. So the only sure method is the slow one. [pause] Try dividing by every prime, one at a time, and see which one
    goes in exactly.
17. Let's do it with a small number first, one we'll meet again: 3233.
    *Picture: 3233 at the top; candidate primes 2, 3, 5, 7, 11 ... each tried and crossed out.*
18. Two? No. Three? No. Five, seven, eleven, thirteen... no, no, no.
19. On the sixteenth prime, fifty-three, it divides exactly. 3233 is 53 times 61.
20. Now Jevons's number. To reach his smaller factor, you would have to try 8,687 primes.
21. If each trial division took you a minute, that's about six days of work, without stopping to sleep.
    *Picture: a counter running up to 8,687; a clock face spinning through six days.*
22. Jevons wasn't wrong that it was hard. He was only wrong about "ever". In 1903, the mathematician Derrick
    Norman Lehmer published the factors.
23. And in 1996, Solomon Golomb showed that a clever person could have done it by hand, with a few tricks.

**Three years of Sundays**

24. The same year as Lehmer, 1903, another mathematician, Frank Nelson Cole, gave a talk at a meeting of the
    American Mathematical Society in New York.
    *Picture: a stylised cameo at a blackboard.*
25. Its title was "On the factoring of large numbers". The number was two to the power sixty-seven, minus one. A
    number twenty-one digits long.
26. For two hundred years, people had wondered whether it was prime.
27. According to the story, Cole spoke not a word. He worked out two to the sixty-seventh, and subtracted one.
28. Then, on the other side of the board, he multiplied two numbers together, by hand. 193,707,721 times
    761,838,257,287.
    *Picture: both results chalked out, digit for digit, then matching.*
29. The two results matched. He sat down. The room applauded.
30. Years later, the mathematician E. T. Bell asked Cole how long it had taken him to find those factors.
31. Cole's answer: "Three years of Sundays."
32. Checking took an afternoon at the blackboard. [pause] Finding took three years.
33. That gap is the whole story of this series.

**How fast the gap grows**

34. Here is why the gap matters, and why it gets worse as the numbers grow.
35. Multiplying: every extra digit adds a little more work. Two 300-digit numbers take about ninety thousand small
    multiplications. A computer does that faster than you can blink.
    *Picture: two long grey bars of digits; a counter "90,000 digit-products"; a tick.*
36. Undoing it by trial division: every two extra digits make the search about ten times longer.
    *Picture: a table that grows down the screen: 4 digits, 16 primes; 10 digits, 8,687 primes; 21 digits,
    10,749,692 primes; 617 digits, ...*
37. Four digits, like 3233: sixteen tries. Ten digits, like Jevons's number: thousands. Twenty-one digits, like
    Cole's: more than ten million.
38. And a number with six hundred and seventeen digits? Even if a computer could test a trillion trillion
    candidates every second, it would need far longer than the age of the universe.
39. Not twice as long. Not a million times as long. A number of times that is itself more than two hundred and
    sixty digits long.
    *Picture: the age of the universe as a short line; the trial-division time as a line that runs off the screen
    and keeps going.*

**Cleverer than trial division**

40. Of course, mathematicians did not stop at trial division.
41. Pierre de Fermat, in the 1600s, had a method that hunts for two square numbers instead of one divisor.
42. In 1981, Carl Pomerance had the idea of using something like the ancient sieve of Eratosthenes, which crosses
    out multiples to find primes. His quadratic sieve gathered many small clues at once.
    *Picture: a grid of numbers with multiples being struck out, like the sieve of Eratosthenes.*
43. In 1988, John Pollard circulated a letter with the idea behind an even faster method, the number field sieve.
44. These methods are enormously faster than trying primes one by one. [pause] But they share the same curse.
45. Each added digit still costs more than the one before. They make the climb shallower. They don't remove the
    mountain.
    *Picture: two curves of work against digits, trial division very steep, the sieves less steep, both still rising
    faster and faster.*

**So what do we have?**

46. Here is what we have found.
47. Multiplying two large primes is easy. [pause] Splitting their product back apart is, as far as anyone knows,
    extraordinarily hard.
48. As far as anyone knows. No one has proved that a fast method doesn't exist. People have just tried very hard,
    for a very long time.
49. So we have a one-way street. Anyone can drive down it.
50. But a lock that nobody can open is useless. The person the message is for has to be able to get back.
51. In 1977, three researchers found the way back. And the secret road home goes through a clock.
52. That's the next part.

**Try it yourself**

53. Try it yourself. Take two three-digit primes, say 101 and 113, and multiply them. Time yourself.
54. Then give the answer to a friend, and time how long it takes them to find your two primes. Try again with bigger
    ones, and watch the gap grow.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Jevons, *The Principles of Science* (Macmillan, 1874), p. 123: 8,616,460,799, "I think it unlikely that anyone but myself will ever know" | MathWorld, Jevons Number; Gasarch lecture notes (UMD) |
| 8,616,460,799 = 89,681 × 96,079 | MathWorld (also checked by computer) |
| Lehmer published the factorization in 1903; Golomb (1996) showed it could be done by hand | MathWorld; Gasarch notes |
| Cole, "On the factoring of large numbers", New York meeting of the AMS; 2^67 − 1 = 193,707,721 × 761,838,257,287 | MAA; MacTutor (St Andrews) |
| Cole "spoke not a word"; "Three years of Sundays", in reply to E. T. Bell in 1911 | MAA (presented as fact, no citation; the script says "according to the story") |
| Fermat's method looks for a pair of squares | Pomerance, "A Tale of Two Sieves" (Notices AMS, Dec 1996) |
| Pomerance, early 1981: "something akin to the sieve of Eratosthenes" (quadratic sieve) | Pomerance |
| Pollard "in 1988 circulated a letter" outlining the number field sieve idea | Pomerance |

Computed and to be asserted at render time: 89,681 × 96,079 = 8,616,460,799; 8,687 primes up to 89,681 (≈ 6.0 days
at one per minute); 10,749,692 primes up to 193,707,721 (Cole's smaller factor); 3233 = 53 × 61 found on the 16th prime; 2^67 − 1 has 21 digits and equals the product above;
300 × 300 digit-products = 90,000; trial division of a 617-digit number needs ~10^308 candidates, at 10^24 per
second about 10^266 times the age of the universe (4.35 × 10^17 s).

Still to confirm before building: that people had wondered for "two hundred years" whether 2^67 − 1 was prime
(Mersenne, 1644; not yet checked in this run, may be cut); that the room applauded (part of the MAA story; check
wording).

Hedged: the silent-lecture story is told as "according to the story", because the only page read gives no
primary citation. "As far as anyone knows" is said explicitly: there is no proof that factoring is hard.

## Sources

- https://mathworld.wolfram.com/JevonsNumber.html
- https://www.cs.umd.edu/users/gasarch/COURSES/456/F20/lecfactoring/lecjevons.pdf
- https://www.maa.org/node/3675
- https://mathshistory.st-andrews.ac.uk/Biographies/Cole.html
- https://math.dartmouth.edu/~carlp/PDF/paper109.pdf (C. Pomerance, A Tale of Two Sieves, Notices of the AMS, 1996)
- S. Singh, *The Code Book* (1999), credited for the series; not consulted directly
