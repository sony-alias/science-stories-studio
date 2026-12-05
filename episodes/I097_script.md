# I097 Two Ways Forward (Series S01, Part 5 of 5)

Real people: Oded Regev; the Kyber team and NIST; Stephen Wiesner; Charles Bennett; Gilles Brassard; and, to close
the circle, Mary, Queen of Scots and Thomas Phelippes.
Status: script for review. About 1,290 words, roughly 9 to 10 minutes with the pictures.

## Narration

**So far**

1. Science Stories. The lock with a public key. Part five: two ways forward.
2. So far: RSA's lock depends on one hard problem, splitting a big number into its primes.
3. And the owner's way back is the rhythm of a clock. But Peter Shor showed that a big enough quantum computer
   could hear that rhythm, and split the number.
   *Picture: the prism from Part 4 turning the clock's pattern into four clean peaks.*
4. No such machine exists yet. But secrets recorded today could be opened later.
5. So the world needs new locks. There are two very different ideas. [pause] One changes the mathematics. The other
   changes the messenger.

**Answer one: equations with small mistakes**

6. Start with the mathematics.
7. Shor's trick feeds on perfect repetition. What if the hard problem had no clean rhythm to find?
8. In 2005, the computer scientist Oded Regev introduced a problem called learning with
   errors.
   *Picture: a stylised cameo; the phrase "learning with errors".*
9. It begins with something you learned at school.
10. Suppose I'm thinking of two secret numbers. I tell you: four of the first, plus one of the second, makes eleven.
    And five of the first, plus seven of the second, makes thirty-one.
    *Picture: 4x + 1y = 11; 5x + 7y = 31.*
11. With a little algebra you'd find them: two and three. Equations like this have been easy for centuries.
12. Now I add a twist. [pause] Every answer I give you is slightly wrong. Off by one, either way, and I won't tell
    you which.
    *Picture: the 11 wobbling to 12, the 31 to 30, with a small "±1" beside each.*
13. With two secret numbers, you could still guess your way there.
14. But use hundreds of secret numbers, and hundreds of slightly wrong equations, all wrapped round a clock, as RSA
    was. Now the small errors snowball. The algebra that worked at school gives nonsense.
15. Here's another way to picture it. Imagine a vast grid of points, in hundreds of directions at once. The true
    answer is one point. You're given a blurred position near it.
    *Picture: a 2D grid of dots, a fuzzy cloud near one of them; the camera pulls back to suggest more dimensions.*
16. In two directions, finding the nearest point is easy. In hundreds of directions, nobody knows a fast way. Not
    with ordinary computers, and, as far as anyone knows, not with quantum ones either.
17. "As far as anyone knows" matters here, just as it did for factoring. It's a belief, built on years of failed
    attacks. Not a proof.
18. In 2018, Regev received the Gödel Prize for that 2005 paper, which the prize committee called a simple and yet
    amazingly versatile foundation.
19. A lock built on learning with errors, called Kyber, was submitted to the U.S. standards body NIST in 2017.
20. On the thirteenth of August, 2024, NIST published it as a standard, under the name M L K E M.
    *Picture: a standards document cover, "FIPS 203", the date.*
21. And NIST's plan is to phase out RSA and its relatives: deprecated after 2030, not allowed after 2035.
    *Picture: the 2030 / 2035 timeline.*
22. That is the first answer. Keep the idea of a public lock, but build it on a different hard problem.

**Answer two: a messenger that can't be read in secret**

23. The second answer goes back further, to an idea that nobody wanted.
24. Around 1970, Stephen Wiesner wrote a paper about quantum money: banknotes that could not be copied, because
    copying them would disturb them.
    *Picture: a stylised banknote with tiny arrows printed on it in place of serial numbers.*
25. He sent it to a journal. It was rejected, probably, Brassard later wrote, because the editors found it
    incomprehensible.
26. It sat unpublished for more than a decade.
27. One afternoon in late October 1979, a young computer scientist named Gilles Brassard was swimming at the beach of
    a hotel in San Juan, Puerto Rico. He was there for a conference.
    *Picture: a stylised cameo; waves; a hotel silhouette.*
28. There he met another guest, the physicist Charles Bennett, who told him about Wiesner's idea.
29. That conversation became a partnership. In 1984, in Bangalore, they published a scheme for sharing a secret key
    using single particles of light. It's known as BB84.

**How BB84 works**

30. Here's how it works. Light can be polarised: its waves can vibrate in one direction.
31. You can measure polarisation with a filter. But there's a catch, and the whole scheme rests on it.
32. There are two kinds of filter. Call them the plus filter, which checks for up-down or left-right, and the cross
    filter, which checks for the two diagonals.
    *Picture: a "+" filter and a "×" filter; photons drawn as small arrows.*
33. Send a photon tilted up-down, and the plus filter reads it perfectly. But put it through the cross filter, and
    the answer is a coin toss. And the photon is changed by the measurement.
    *Picture: an up-down photon through "+", coming out up-down; through "×", coming out randomly diagonal.*
34. So Bennett and Brassard's sender picks, for each photon, a random filter and a random bit, and sends it.
35. The receiver doesn't know which filter was used. So for each photon, the receiver guesses a filter, and writes
    down what comes out.
36. Afterwards, they talk in public. Not about the bits, only about the filters. "Plus." "Cross." "Plus."
    *Picture: two columns of filter symbols, with matching rows ticked and the rest struck through.*
37. Wherever they happened to choose the same filter, the bits must agree. They keep those, and throw the rest away.
38. What's left is a shared secret key, and it was never sent as a whole. It grew out of random choices on both ends.

**Catching the listener**

39. Now suppose someone taps the line.
40. Think of Thomas Phelippes, copying Mary's letters in secret. That worked because reading a letter leaves no mark.
41. But a photon is not a letter. To learn its bit, the eavesdropper must measure it, with a filter. And they don't
    know which one to use.
42. Half the time they guess the wrong filter, and change the photon. Then, half of those times, the receiver reads
    the wrong bit.
43. So on the bits the two ends keep, about one in four comes out wrong.
    *Picture: a row of kept bits; a quarter of them flash red.*
44. The two ends simply compare a sample of their bits in public. If too many disagree, someone was listening. They
    throw the key away and try again.
45. For the first time, [pause] the act of listening leaves a mark.
46. In late October 1989, Bennett and Brassard's team sent the first secret quantum key, across thirty-two and a half
    centimetres.
47. Since then, keys have been shared over tens of kilometres of optical fibre, and over more than a thousand
    kilometres between a satellite and the ground.
48. In March 2026, Bennett and Brassard were named winners of the Turing Award, for establishing the foundations of
    quantum information science.

**The honest limits**

49. So is the problem solved? Not quite.
50. Quantum key sharing only shares the key. The message itself is then locked with ordinary encryption.
51. It needs special equipment and a direct path for the light, or relay stations that have to be trusted, and a
    satellite relay knows the key it helps to make.
52. And real devices are not perfect. Brassard himself has said that hackers have broken into practical systems by
    attacking the equipment, not the physics.
53. That is why most of the world's traffic is moving to the first answer: new mathematical locks, which run on
    ordinary computers.
54. Two ways forward. [pause] One trusts a hard problem. The other trusts the laws of physics.

**Back to the beginning**

55. Go back to 1586, and Mary's barrels of beer.
56. Her secret failed for two reasons. Her key had to be carried, and her letters could be copied without a trace.
    *Picture: Gifford's barrel, Phelippes's desk, from Part 1.*
57. Four centuries later, both problems have answers.
58. A public lock means there is no key to carry. Phelippes could copy Mary's padlock a thousand times, and never open
    a single letter.
59. And light that changes when it's measured means the copying itself would leave a mark.
60. It took Caesar's shifting alphabet, al-Kindi's counting, Jevons's puzzle, Cole's Sundays, a sleepless night
    after Passover, a clock of 3233, a prism that hears rhythms, and a conversation in the sea off Puerto Rico.
61. And the question that began it all is still the right one. How can two people who have never met keep a secret,
    when anyone might be listening?

**Try it yourself**

62. Try it yourself. You need three polarising filters, from old sunglasses or a cheap kit.
63. Cross two filters at right angles, and the light goes dark. Now slide the third between them, at a slant. Light
    comes back.
    *Picture: two crossed filters, dark; a third at 45 degrees slid in, a bright window appears.*
64. The middle filter measures the light in a different direction, and changes it. That's the same effect that
    catches an eavesdropper in BB84.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Regev introduced LWE in 2005 | Wikipedia, Lattice-based cryptography; Wikipedia, ML-KEM |
| Regev, 2018 Gödel Prize for his 2005 paper; LWE "a simple and yet amazingly versatile foundation" | NYU Courant news (8 Mar 2018) |
| LWE: recover a secret from samples of inner products plus small errors | Regev tutorial (Naskręcki, AMU), section 50.3 |
| Lattice problems "thought to be hard to solve efficiently ... even with a quantum computer" | Wikipedia, Lattice-based cryptography |
| Kyber submitted to NIST in 2017; FIPS 203 (ML-KEM), 13 August 2024 | Wikipedia, ML-KEM |
| NIST IR 8547: quantum-vulnerable public-key algorithms deprecated after 2030, disallowed after 2035 | Quantum Computing Report (27 Oct 2026) |
| Wiesner's "Conjugate Coding", written circa 1970, rejected (IEEE Trans. Inf. Theory), "probably deemed incomprehensible", published 1983 in SIGACT News | Brassard, "Brief History of Quantum Cryptography" (arXiv quant-ph/0604072); Quanta |
| Late October 1979, swimming at a hotel beach in San Juan, at the 20th IEEE FOCS; Bennett told Brassard about Wiesner | Brassard (arXiv quant-ph/0604072); Quanta |
| BB84 devised 1983, published Bangalore, December 1984 | Brassard; Quanta; IBM |
| Two polarisation bases; wrong photons alter the key and reveal the listener | Britannica, quantum cryptography |
| First secret quantum transmission, late October 1989, 32.5 cm | Brassard (Quanta says about 30 cm) |
| Tens of kilometres of fibre; 1,200 km to a satellite; a satellite relay "would be privy of the secret key" | Brassard; Britannica |
| Quantum channel used only to establish a key | IBM ("The quantum channel is used only to establish a shared secret key") |
| "Hackers have been able to get into quantum cryptographic communication and break them" | CWI interview with Brassard (2022) |
| Turing Award to Bennett and Brassard, announced 18 March 2026 (the 2025 award), "for their essential role in establishing the foundations of quantum information science" | Quanta; IBM |

Computed: in the toy LWE example the secret is (2, 3): 4·2 + 1·3 = 11, 5·2 + 7·3 = 31; eavesdropper error rate on
kept bits = ½ (wrong basis) × ½ (wrong bit) = ¼, assuming she measures every photon in a random basis.

Still to confirm before building: exactly how Bennett and Brassard met in the water (Brassard's own account,
to quote precisely); a source for the three-polariser
demonstration (standard optics; add a university or Britannica page).

Hedged: "as far as anyone knows, not with quantum ones either" (Wikipedia: "thought to be hard"; no proof). The
late-November 2026 lattice papers (see series bible) may bear directly on line 16 and must be checked before
rendering. Line 7 ("Shor's trick feeds on perfect repetition...") is offered as intuition, not as a theorem.

## Sources

- https://en.wikipedia.org/wiki/Lattice-based_cryptography
- https://en.wikipedia.org/wiki/ML-KEM
- https://courant.nyu.edu/dynamic/news-events/news-announcements/1292/ (Regev, Gödel Prize)
- https://bnaskrecki.faculty.wmi.amu.edu.pl/phys-crypto/book/w3_lwe/regev_tutorial.html
- https://quantumcomputingreport.com/nist-releases-final-ir-8547-establishing-definitive-post-quantum-cryptography-transition-timeline-and-deprecation-schedules/
- https://ar5iv.labs.arxiv.org/html/quant-ph/0604072 (G. Brassard, Brief History of Quantum Cryptography)
- https://www.quantamagazine.org/quantum-cryptography-pioneers-win-turing-award-20260318/
- https://www.ibm.com/think/news/unbreakable-man-gilles-brassard
- https://cwi.nl/en/stories/cwi-interview-with-gilles-brassard-2022
- https://britannica.com/topic/quantum-cryptography
