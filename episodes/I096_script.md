# I096 The Machine That Hears the Rhythm (Series S01, Part 4 of 5)

Real people: Richard Feynman; Daniel Simon; Peter Shor; Umesh Vazirani; Lieven Vandersypen, Isaac Chuang and the
IBM Almaden team; Craig Gidney.
Status: built 2026-12-12 (see the Log). Revised before building with the Style Notes lessons to date
(one plain sentence per line, number lists as sentences, no pause inside a sentence, possessives in PRONOUNCE,
try-it before the teaser, slower voice 0.9) and the owner's choice to break Part 3's own lock (65 on 3233).

## Narration

**So far**

1. Science Stories. The lock with a public key. Part four.
2. So far, we have built RSA's lock on a clock. Two secret primes, sixty-one and fifty-three, make a clock of 3233.
3. Raise a number to a power on that clock, and it hops around in a cycle. The owner knows how long the cycles are, so the owner can get home.
4. Anyone else would have to split the clock into its primes. And that's the hard direction.

**The rhythm opens the lock**

5. But there is a second way in, and it goes through the rhythm.
6. Go back to the small clock of fifteen. Take seven, and keep multiplying by seven.
7. You land on four. Then thirteen. Then one. Four steps, and then it repeats.
8. So the cycle is four steps long. Go halfway round, two steps, and you land on four.
9. Now take one off four, and add one to four. [pause] You get three and five.
10. Three times five is fifteen. Those are the secret primes.
11. That's not luck. It works on Rivest's clock too.
12. On the 3233-clock, sixty-five takes 780 steps to come back to one. Go halfway, 390 steps, and you land on 794.
13. Take one off, and you get 793. Add one, and you get 795.
14. 793 is thirteen times sixty-one. And 795 is fifteen times fifty-three.
15. Out fall the two secret primes from the last episode. Sixty-one and fifty-three.
16. Pulling a shared prime out of two numbers is quick. Sometimes the trick misses, and you simply try another starting number.
17. So if you can find how long a cycle is, you can split the clock, and open the lock.
18. Here's the catch. For an ordinary computer, finding the cycle means stepping around the clock, one hop at a time.
19. On a clock six hundred digits long, a cycle can be hundreds of digits long too. No computer could ever count that many hops.
20. Unless there was a machine that didn't have to count. One that could, in a sense, hear the rhythm.

**Feynman's challenge**

21. To find that machine, we have to go back to 1981.
22. That May, at a conference at the Endicott House of M.I.T., Richard Feynman gave a talk about simulating physics with computers.
23. Ordinary computers, he argued, struggle to imitate the quantum world of atoms and light.
24. His conclusion became famous.
25. "Nature isn't classical, dammit, and if you want to make a simulation of nature, you'd better make it quantum mechanical."
26. In other words, build computers out of quantum physics itself.

**What a qubit is**

27. So what is a quantum computer?
28. An ordinary bit is either nought or one. Like a light switch, it is off or on.
29. A qubit, a quantum bit, can be in a blend of nought and one at the same time.
30. The blend is described by two numbers called amplitudes. Think of each one as an arrow, with a length and a direction.
31. When you look at the qubit, you see nought or one, never both. The longer the arrow, the likelier that answer.
32. Add more qubits, and the number of arrows doubles each time. Three qubits carry eight arrows.
33. Three hundred qubits carry a number of arrows ninety-one digits long.
34. Here's the part that is often told wrongly. [pause] A quantum computer does not simply try every answer at once and hand you the right one.
35. When you look, you get one answer, at random. All the other arrows are gone.
36. The real trick is that arrows can add up or cancel out, like ripples on a pond.
37. A clever program arranges things so that the arrows for wrong answers cancel, and the arrows for useful answers pile up.
38. Then, when you look, you will very probably see something useful.
39. That only works for problems with a special kind of structure. And a rhythm is exactly that kind of structure.

**Shor's week**

40. In the early 1990s, Peter Shor was a mathematician at Bell Labs in New Jersey.
41. He came across a paper by Daniel Simon, showing that a quantum computer could find a hidden repeating pattern in a certain puzzle.
42. That paper had been rejected by a major conference. Shor saw that the same idea might find the rhythm of a clock.
43. In April 1994, on a Tuesday, he gave a talk at Bell Labs on a related problem, called the discrete logarithm.
44. Word spread. Rumours of the talk passed from person to person, like a game of telephone, all the way to the computer scientist Umesh Vazirani.
45. Later that same week, Shor solved factoring too.
46. He presented the paper that autumn, at a conference in Santa Fe. Suddenly RSA had a theoretical enemy.

**How the machine hears the rhythm**

47. Here is how his method works, on the clock of fifteen.
48. First, put a set of qubits into an equal blend of every starting number, from nought to fifteen. That makes sixteen arrows, all the same.
49. Then, in one sweep, compute seven to the power of each of those numbers, on the fifteen-clock.
50. Every arrow is now tied to a clock position. And those positions repeat in a rhythm of four. The rhythm is in there.
51. But you can't just look. Looking would give you one random number, and the rhythm would be lost.
52. So Shor's method does one more step, called the quantum Fourier transform.
53. Here's one way to picture it. Clap along to a drumbeat.
54. If you clap at the beat's own pace, every clap lands on a beat, and they all add up.
55. Clap at the wrong pace, and your claps drift in and out of step. Over a long song, they cancel out.
56. The quantum Fourier transform makes the arrows behave like those claps. Arrows for paces that don't fit the rhythm cancel out. Arrows for the true pace pile up.
57. On the fifteen-clock, all the weight lands on just four answers. Nought. Four. Eight. Twelve.
58. They are evenly spaced, four apart, so the rhythm is four. [pause] And four is the cycle we needed.
59. From there, it's the same as before. Halfway round lands on four, and four gives three and five.
60. For a 617-digit clock, a large enough quantum computer would do the same thing in days, instead of longer than the age of the universe.

**The machines we actually have**

61. So has anyone done it?
62. In December 2001, a team at the IBM Almaden Research Center and Stanford, led by Lieven Vandersypen and Isaac Chuang, tried it on a quantum computer made of molecules.
63. Each molecule had seven atomic nuclei acting as qubits. And it found that fifteen is three times five.
64. It was a milestone. But it used simplifications, and as the researchers said, the method could not easily be scaled up.
65. Qubits are fragile. Heat, vibration and stray light knock the arrows off course, and errors creep in.
66. To keep a big calculation on track, many noisy qubits have to work together as one reliable qubit, correcting errors as they go.
67. In December 2024, Google showed that making such a group bigger can make it more reliable, not less. That was a key step.
68. In 2019, one estimate for breaking a 2048-bit RSA key was eight hours, with twenty million noisy qubits.
69. In May 2025, Craig Gidney of Google estimated it could be done in under a week, with under a million noisy qubits.
70. That assumes each operation goes wrong only about one time in a thousand.
71. Today's best machines, in Google's words, have on the order of only a hundred to a thousand qubits.
72. As of 2026, no quantum computer has broken a key of the size used in real life. But the estimates keep falling.

**Try it yourself**

73. Try it yourself, before we go on. Take the clock of twenty-one, and start with eleven.
74. Keep multiplying by eleven, and keep the remainders, until you get back to one. Count the steps.
75. Go halfway round. Take one off and add one, and see which of those numbers share a factor with twenty-one.

**Next: two ways forward**

76. Now, here's the uncomfortable part. A message doesn't have to be broken today to be in danger today.
77. Europol calls it harvest now, decrypt later. Encrypted data is collected today, to be decrypted once quantum computers can.
78. A secret that must stay secret for twenty years is already at risk, if it travels under RSA.
79. So if a quantum computer can hear the rhythm of the clock, what do we lock things with instead?
80. There are two answers. One uses new mathematics. The other uses physics itself.
81. That's the last part.


## Short (vertical, about 45 seconds)

1. In April 1994, Peter Shor worked out how a computer that did not yet exist could break the lock that guards so many secrets.
2. The trick is a rhythm. On a clock of fifteen, powers of seven come back every four steps.
3. Halfway round lands on four. And four, one less and one more, gives three and five, the secret primes.
4. But on a real key's clock, the cycle is far too long to count. So how could a machine hear the rhythm without counting?
5. The full story is on the channel.

Picture: Shor's stylised cameo; the 15-clock with 7 hopping 4 -> 13 -> 1 -> 7; 4 - 1 = 3, 4 + 1 = 5, 3 x 5 = 15;
a red question mark; the channel card.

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
| Error correction: physical qubits working together as one high-quality logical qubit; Willow (Dec 2024): "One step up in code distance cut the logical qubit's error rate in half" | Quanta Magazine (9 Dec 2024) |
| "quantum computers with relevant error rates currently have on the order of only 100 to 1000 qubits" | Google Security blog, Tracking the Cost of Quantum Factoring (23 May 2025) |
| "As of October 2026, no quantum computer has broken an RSA or elliptic-curve key of a size in real use"; "No cryptographically-relevant quantum computer (CRQC) exists today" | Q-Day Countdown quantum records tracker (reviewed 21 Oct 2026); Gershteyn and Alber, arXiv 2606.14484 (June 2026) |
| Harvest now, decrypt later: "encrypted data is collected today with the intent to decrypt it later when quantum capabilities become available" | Europol report |

Computed and to be asserted at render time: 7 → 4 → 13 → 1 on the 15-clock (order 4), 7² ≡ 4, 4 ± 1 = 3 and 5;
order of 65 modulo 3233 is 780, 65^390 ≡ 794, 793 = 13 × 61, 795 = 15 × 53; for a 16-slot register, period-4 input
gives the Fourier peaks at 0, 4, 8, 12 with all other slots exactly zero; 2^300 has 91 digits; order of 11
modulo 21 is 6 and 11^3 ≡ 8, 7 and 9 share factors 7 and 3 with 21 (try-it answer).

Resolved before building: the hardware status and error-correction wording now rest on dated sources (Google,
May 2025; Quanta, Dec 2024; the 2026 tracker and preprint).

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
- https://www.quantamagazine.org/quantum-computers-cross-critical-error-threshold-20241209
- https://blog.google/security/tracking-cost-of-quantum-factori/
- https://qdaycountdown.com/trackers/quantum-records/
- https://arxiv.org/html/2606.14484v1
