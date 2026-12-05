# I096 The Machine That Hears the Rhythm (Series S01, Part 4 of 5)

Real people: Richard Feynman; Daniel Simon; Peter Shor; Umesh Vazirani; Lieven Vandersypen, Isaac Chuang and the
IBM Almaden team; Craig Gidney.
Status: script for review. About 1,290 words, roughly 9 to 10 minutes with the pictures.

## Narration

**So far**

1. Science Stories. The lock with a public key. Part four: the machine that hears the rhythm.
2. So far: RSA locks a message on a clock built from two secret primes, 61 and 53, giving a clock of size 3233.
3. Raise a number to a power on that clock, and it hops around in a cycle. The owner knows how long the cycles are,
   so the owner can get home.
   *Picture: the 3233-clock from Part 3, with 65's cycle drawn as a loop.*
4. Anyone else would have to split the clock into its primes. And that's the hard direction.

**The rhythm opens the lock**

5. But there is a second way in. Watch.
6. Go back to the small clock of fifteen. Take seven, and keep multiplying by seven. Seven, four, thirteen, one.
   Four steps, then it repeats.
   *Picture: 7 → 4 → 13 → 1 on the 15-clock.*
7. The cycle is four steps long. Go halfway round, two steps, and you land on four.
8. Now take one off four, and add one to four. [pause] Three and five.
9. Three times five is fifteen. Those are the secret primes.
   *Picture: "4 − 1 = 3", "4 + 1 = 5", then 3 × 5 = 15 lighting up.*
10. That's not luck. It works on the big clock too.
11. On the 3233-clock, sixty-five takes 780 steps to come back to one. Go halfway, 390 steps, and you land on 794.
12. Take one off: 793. Add one: 795. 793 is thirteen times sixty-one. 795 is fifteen times fifty-three.
    *Picture: 794 on the clock; 793 = 13 × 61 and 795 = 15 × 53, with 61 and 53 highlighted.*
13. Out fall the two secret primes, sixty-one and fifty-three.
14. Each of those numbers shares one of the primes with the clock, and that is quick to pull out. Sometimes the
    trick misses, and you simply try another starting number.
15. So, if you can find how long a cycle is, [pause] you can split the clock.
16. The catch: for an ordinary computer, finding the cycle means stepping around the clock, one hop at a time.
17. On a clock six hundred digits long, a cycle can be hundreds of digits long too. No computer could ever count
    that many hops.
18. Unless there was a machine that didn't have to count. One that could, in a sense, hear the rhythm.

**Feynman's challenge**

19. In May 1981, at a conference at M.I.T.'s Endicott House, Richard Feynman gave a talk about simulating physics
    with computers.
    *Picture: a stylised cameo; a country house.*
20. Ordinary computers, he argued, struggle to imitate the quantum world of atoms and light.
21. His conclusion, in his own words: "Nature isn't classical, dammit, and if you want to make a simulation of
    nature, you'd better make it quantum mechanical."
22. In other words, build computers out of quantum physics itself.

**What a qubit is**

23. So what is a quantum computer?
24. An ordinary bit is either nought or one. A light switch: off or on.
25. A qubit, a quantum bit, can be in a blend of nought and one at the same time.
    *Picture: a switch; then a dial with two arrows, one for nought and one for one, each with a length.*
26. The blend is described by two numbers called amplitudes. Think of each one as an arrow, with a length and a
    direction.
27. When you look at the qubit, you see nought or one, never both. The longer the arrow, the likelier that answer.
28. Add more qubits, and the number of arrows doubles each time. Three qubits carry eight arrows. Three hundred
    qubits carry a number of arrows ninety-one digits long.
    *Picture: arrows multiplying: 2, 4, 8, ... then a number with 91 digits.*
29. Here's the part that is often told wrongly. [pause] A quantum computer does not simply try every answer at once
    and hand you the right one.
30. When you look, you get one answer, at random. All the other arrows are gone.
31. The real trick is that arrows can add up or cancel out, like ripples on a pond.
    *Picture: two sets of ripples overlapping, crests adding, crest-and-trough cancelling.*
32. A clever program arranges things so that the arrows for wrong answers cancel, and the arrows for useful answers
    pile up. Then, when you look, you'll very probably see something useful.
33. That only works for problems with a special kind of structure. And a rhythm is exactly that kind of structure.

**Shor's week**

34. In the early 1990s, Peter Shor was a mathematician at Bell Labs in New Jersey.
    *Picture: a stylised cameo; a modernist lab building.*
35. He came across a paper by Daniel Simon showing that a quantum computer could find a hidden repeating pattern in a
    certain puzzle. The paper had been rejected by a major conference.
36. Shor saw that the same idea might find the rhythm of a clock.
37. In April 1994, on a Tuesday, he gave a talk at Bell Labs on a related problem, called the discrete logarithm.
38. Word spread. Rumours of the talk passed from person to person, like a game of telephone, all the way to the
    computer scientist Umesh Vazirani.
39. Later that same week, Shor solved factoring too.
40. He presented the paper that autumn at a conference in Santa Fe. Suddenly RSA had a theoretical enemy.

**How the machine hears the rhythm**

41. Here is the idea, on the clock of fifteen.
42. First, put a set of qubits into an equal blend of every starting number: nought, one, two, three, all the way to
    fifteen. Sixteen arrows, all the same.
    *Picture: sixteen equal arrows in a row, labelled 0 to 15.*
43. Then, in one sweep, compute seven to the power of each of those numbers, on the fifteen-clock.
44. Every arrow is now tied to a clock position: one, seven, four, thirteen, one, seven, four, thirteen... The
    rhythm is in there.
    *Picture: under each arrow, its clock position, colour-coded so the repeating pattern of four colours shows.*
45. But you can't just look. Looking would give you one random number, and the rhythm would be lost.
46. So Shor's program does one more step, called the quantum Fourier transform.
47. It's like holding a prism up to the pattern. A prism splits light into its colours. This splits a pattern into
    its rhythms.
    *Picture: the colour-coded row passing through a prism, fanning out into sixteen slots.*
48. The arrows for rhythms that don't fit the pattern cancel out. The arrows for the true rhythm pile up.
49. On the fifteen-clock, all the weight lands on just four answers: nought, four, eight and twelve. Evenly spaced,
    four apart.
    *Picture: sixteen slots, twelve empty, four tall bars at 0, 4, 8, 12.*
50. Sixteen slots, four apart: the rhythm is four. [pause] And four is the cycle we needed.
51. From there it's the same as before. Halfway round lands on four. Three and five.
52. For a 617-digit clock, a large enough quantum computer would do the same thing, in days instead of longer than
    the age of the universe.

**The machines we actually have**

53. So has anyone done it?
54. In December 2001, a team at IBM's Almaden Research Center and Stanford, led by Lieven Vandersypen and Isaac
    Chuang, ran Shor's algorithm on a quantum computer made of molecules, each with seven atomic nuclei acting
    as qubits.
    *Picture: a stylised molecule with seven glowing nuclei.*
55. It found that fifteen is three times five.
56. A milestone. But it used simplifications, and as the researchers themselves said, the method could not easily
    be scaled up.
57. Qubits are fragile. Heat, vibration and stray light knock the arrows off course, and errors creep in.
58. To keep a big calculation on track, you have to keep correcting those errors as you go, using many noisy
    qubits to protect each reliable one.
59. In 2019, an estimate for breaking a 2048-bit RSA key was eight hours, with twenty million noisy qubits.
60. In May 2025, Craig Gidney of Google estimated it could be done in under a week, with under a million noisy
    qubits, if each operation went wrong only about one time in a thousand.
    *Picture: two bars, 20 million and under 1 million, shrinking.*
61. No machine anywhere near that size has been publicly reported. But the estimate keeps falling.

**Why that matters today**

62. And here's the uncomfortable part. A message doesn't have to be broken today to be in danger today.
63. Europol describes it as harvest now, decrypt later: encrypted data collected today, with the intent to decrypt
    it once quantum computers can.
    *Picture: locked envelopes being copied into a vault, with a clock ticking above it.*
64. A secret that must stay secret for twenty years is already at risk, if it travels under RSA.
65. So the question for the last part is this.
66. If a quantum computer can hear the rhythm of the clock, what do we lock things with instead?
67. There are two answers. One uses new mathematics. The other uses physics itself.

**Try it yourself**

68. Try it yourself. On paper, take the clock of twenty-one, and start with eleven. Keep multiplying by eleven, and
    keep the remainders, until you get back to one.
69. Count the steps. Go halfway round. Take one off and add one, and see which of those numbers share a factor with
    twenty-one.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Feynman's talk at the Physics of Computation Conference, MIT Endicott House, May 1981; published 1982 in the Int. J. Theor. Phys. | arXiv 2405.03366 (on Feynman's paper) |
| "Nature isn't classical, dammit, and if you want to make a simulation of nature, you'd better make it quantum mechanical" | IBM Research blog (QC40) |
| Shor at Bell Labs; inspired by Dan Simon's paper, which the STOC committee rejected | Shor, "The Early Days of Quantum Computation" (arXiv 2208.09964); Physics Today interview |
| Tuesday talk in April 1994 on discrete log; rumours ("a game of telephone") reached Umesh Vazirani; factoring "later that week" | Physics Today; Shor (arXiv 2208.09964) |
| FOCS 1994 in Santa Fe | Shor (arXiv 2208.09964); Nature 414 references |
| Factoring reduces to finding the period of a^x mod N; gcd of a^(r/2) ± 1 with N gives factors; can fail and be repeated | Rieffel and Polak, "An Introduction to Quantum Computing for Non-Physicists" (arXiv quant-ph/9809016) |
| IBM Almaden and Stanford, Vandersypen et al., Nature 414, 883 (Dec 2001): seven spin-1/2 nuclei, factored 15 = 3 × 5 | Nature; IBM blog; Physics Today (2002) |
| Simplified version of Shor's algorithm (Chuang); "cannot easily be scaled up" | IBM blog (2022); Physics Today (2002) |
| 2019 estimate: eight hours with 20 million noisy qubits; 2025: under a week with under a million noisy qubits, assuming a 0.1% gate error rate | Gidney, arXiv 2505.15917 |
| Harvest now, decrypt later: "encrypted data is collected today with the intent to decrypt it later when quantum capabilities become available" | Europol report |

Computed and to be asserted at render time: 7 → 4 → 13 → 1 on the 15-clock (order 4), 7² ≡ 4, 4 ± 1 = 3 and 5;
order of 65 modulo 3233 is 780, 65^390 ≡ 794, 793 = 13 × 61, 795 = 15 × 53; for a 16-slot register, period-4 input
gives the Fourier peaks at 0, 4, 8, 12 with all other slots exactly zero; 2^300 has 91 digits; order of 11
modulo 21 is 6 and 11^3 ≡ 8, 7 and 9 share factors 7 and 3 with 21 (try-it answer).

Still to confirm before building: that "no machine anywhere near that size has been publicly reported" (true to
general knowledge in 2026; needs a dated source); the plain description of error correction ("many noisy qubits to
protect each reliable one"; consistent with Gidney's paper, check wording).

Hedged or left out: "IBM factored 21 in 2012" (not confirmed; left out); the November 2026 rumours about RSA-2048
(see series bible; left out); Europol notes there are no widely publicised specific harvest-now cases, so the
script describes the risk, not a known incident. The prism is an analogy and is labelled as such on screen.

## Sources

- https://arxiv.org/html/2405.03366v1
- https://research.ibm.com/blog/qc40-physics-computation
- https://physicstoday.aip.org/features/peter-shor-on-the-genesis-of-shors-algorithm
- https://ar5iv.labs.arxiv.org/html/2208.09964 (P. Shor, The Early Days of Quantum Computation)
- https://arxiv.org/pdf/quant-ph/9809016 (Rieffel and Polak)
- https://www.nature.com/articles/414883a (Vandersypen et al., Nature 414, 883, 2001)
- https://www.ibm.com/quantum/blog/factor-15-shors-algorithm
- https://physicstoday.aip.org/news/a-quantum-computer-has-now-factored
- https://arxiv.org/abs/2505.15917 (C. Gidney, 2025)
- https://www.europol.europa.eu/cms/sites/default/files/documents/Harvest-now-decrypt-later.pdf
