# I095 The Lock With a Public Key (Series S01, Part 3 of 5)

Real people: Whitfield Diffie; Martin Hellman; Ron Rivest; Adi Shamir; Leonard Adleman; Pierre de Fermat; Leonhard
Euler; Martin Gardner; Derek Atkins, Michael Graff, Arjen Lenstra and Paul Leyland (RSA-129, 1994); James Ellis;
Clifford Cocks.
Replaces I092 (same title, rebuilt from scratch for beginners).
Status: built 2026-12-07 (see the Log). Revised before building with the owner's Part 2 feedback and Style Notes.

## Narration

**So far**

1. Science Stories. The lock with a public key. Part three.
2. So far: every secret used to need a key carried by a courier. Mary's courier betrayed her. Enigma's key sheets
   were captured at sea.
3. And we found a one-way street. Multiplying two big primes is easy. [pause] Splitting the answer apart is
   extraordinarily hard.
   *Picture: 61 × 53 → 3233, with a broken arrow pointing back.*
4. Now we need the way back. And the people who found it.

**Diffie's long search**

5. In 1973 and 1974, a young researcher named Whitfield Diffie travelled around the United States, talking to
   anyone who could tell him about cryptography.
   *Picture: a stylised cameo; a map of the US with a route criss-crossing it.*
6. He was obsessed with the courier problem. How could strangers on a computer network share a secret?
7. In the autumn of 1974, at Stanford, he met a professor named Martin Hellman. The meeting was planned for half an
   hour.
8. They began working together. In November 1976 they published a paper called "New Directions in Cryptography".
   *Picture: the title, the journal, the date.*
9. It described a new kind of lock. Not one key, but two.
10. A public key, which you hand out to everyone, and which can only lock. [pause] And a private key, which you keep,
    and which unlocks.
    *Picture: an open padlock being copied many times and handed out; a single key kept in a pocket.*
11. If Mary had had one, she could have sent Babington her open padlock. Gifford could have copied it a thousand
    times. It would only have let him lock things, never open them.
12. But Diffie and Hellman had not yet found a lock that worked this way for any message. The idea was there. The
    mechanism was missing.

**More than forty broken locks**

13. At M.I.T., three researchers took up the challenge: Ron Rivest, Adi Shamir and Leonard Adleman.
    *Picture: three stylised cameos.*
14. Rivest and Shamir would come up with a scheme. Adleman, the mathematician, would find the hole in it.
15. Again and again. More than forty times.
16. Then, in April 1977, the three of them spent Passover evening at a student's house. Afterwards Rivest went
    home, and could not sleep.
    *Picture: a night window, a desk lamp switching on.*
17. By morning, he had the core of the idea. It used the one-way street from the last episode, and a clock.

**Clock arithmetic**

18. Here is the clock.
19. On an ordinary clock, if it's ten o'clock and you add five hours, you don't get fifteen. You get three. You go
    round, and keep only what's left over.
    *Picture: a 12-hour clock face, a hand sweeping from 10 forward 5 to 3.*
20. Mathematicians do the same with any size of clock. We'll use a small one first, with fifteen positions, nought to
    fourteen.
    *Picture: a 15-position clock.*
21. Now, instead of adding, multiply. Start at two, and keep doubling.
22. Double two, and you get four. Double again: eight. Again: sixteen. But sixteen is past fifteen, so it wraps
    round to one.
    *Picture: a marker hopping 2 → 4 → 8 → 1 on the 15-clock, leaving a glowing trail.*
23. And from one, the same four steps begin again. Round and round, for ever.
24. Try seven. Seven times seven is forty-nine, which wraps round to four. Four times seven is twenty-eight, which
    wraps to thirteen. And thirteen times seven lands on one.
    *Picture: a second marker for 7: 7 → 4 → 13 → 1.*
25. On this clock, the powers of every number run in a cycle and come back to where they started.
26. And here is the remarkable part. Fifteen is three times five. Take one off each: two and four. Multiply them:
    eight.
27. On the fifteen-clock, every cycle fits exactly into eight steps. So if you take any number and raise it to the
    power nine, eight plus one, you land right back on that number.
    *Picture: all fifteen positions, each sending an arrow round its cycle and back home; "x^9 = x".*
28. Pierre de Fermat noticed the seed of this in 1640, in a letter to a friend. Leonhard Euler proved it in 1736,
    and later carried the idea over to clocks whose size is not a prime, like this one.
29. It had sat in number theory for two hundred years. [pause] Rivest found a job for it.

**Rivest's lock**

30. Now the real lock. Take two primes, sixty-one and fifty-three. Multiply them: 3233. That's the size of the clock.
    *Picture: the 3233 from Part 2 dropping into place as the clock's size.*
31. Take one off each prime, and multiply: sixty times fifty-two is 3120.
32. On the 3233-clock, every cycle fits into 3120 steps. Go round by 3120, plus one more, and any number comes back
    to itself.
33. So pick two numbers that multiply to one more than a multiple of 3120.
34. Seventeen and 2753 will do. Seventeen times 2753 is 46,801. That's fifteen times 3120, plus one.
    *Picture: 17 × 2753 = 46,801 = 15 × 3120 + 1, with the "+1" glowing.*
35. Seventeen is the public key. Anyone can see it, along with the clock size, 3233.
36. 2753 is the private key. Only the owner knows it.
37. Now the message. Computers store the letter A as the number sixty-five. So let's send "A".
38. To lock it, raise sixty-five to the power seventeen, on the 3233-clock. [pause] It lands on 2790.
    *Picture: 65 hopping around the clock 17 times, landing on 2790.*
39. To anyone without the private key, 2790 says nothing.
40. To unlock, the owner raises 2790 to the power 2753.
41. Together, that's raising sixty-five to the power seventeen times 2753: fifteen full laps of the clock, and one
    step more. [pause] Sixty-five comes home.
    *Picture: the marker going round fifteen laps quickly and stopping on 65; "A" appears.*

**Why it stays locked**

42. So why can't anyone else work out 2753?
43. To find it, you need 3120. To get 3120, you need sixty-one and fifty-three.
44. And to get those from 3233, you have to split it. [pause] That's the hard direction of the one-way street.
    *Picture: the chain 2753 ← 3120 ← 61 × 53 ← 3233, with the last arrow drawn as the steep climb from Part 2.*
45. With 3233, trial division gets there on the sixteenth try. With a number hundreds of digits long, nobody knows a
    fast way.
46. Rivest, Shamir and Adleman wrote it up in April 1977. Their initials gave the method its name: RSA.

**Forty quadrillion years**

47. That summer, the writer Martin Gardner described RSA in his Mathematical Games column in Scientific American.
    *Picture: a magazine column with the headline "A new kind of cipher that would take millions of years to break".*
48. He printed a challenge: a short message, locked with a clock 129 digits long, and a hundred-dollar prize.
49. Rivest estimated that splitting a 125-digit number like this would take forty quadrillion years with the methods
    of the day.
50. Seventeen years later, in April 1994, the message was opened.
51. More than six hundred volunteers had lent spare time on about sixteen hundred computers, coordinated by Derek
    Atkins, Michael Graff, Arjen Lenstra and Paul Leyland.
    *Picture: a world map with dots lighting up, each a computer.*
52. Their weapon was Carl Pomerance's quadratic sieve, from the last episode.
53. The message said: The magic words are squeamish ossifrage.
    *Picture: the decoded sentence typing itself out.*
54. RSA itself was fine. What had changed was faster computers and cleverer factoring. [pause] So the clocks grew.

**The secret twist**

55. There is a twist. In Britain, at the codebreaking agency GCHQ, James Ellis had shown around 1970 that such a
    lock should be possible.
56. And in 1973, a young mathematician there, Clifford Cocks, described what was essentially RSA.
    *Picture: a stylised cameo; a paper stamped CLASSIFIED.*
57. It stayed secret until December 1997. Cocks could tell no one.
58. Rivest, Shamir and Adleman later received the Turing Award, in 2002. Diffie and Hellman received it in 2015.

**How big is the clock today?**

59. Today a common RSA clock is 2048 binary digits long. Written in ordinary digits, that's a number six hundred and
    seventeen digits long.
    *Picture: the 617-digit number scrolling past.*
60. Every few years, someone splits a bigger number than ever before.
61. In 2020, a team split a 250-digit RSA number, using about 2700 years of computer core time.
62. And in September 2026, a 270-digit one.
63. That still leaves 2048-bit keys far out of reach. The gap between 270 digits and 617 is much bigger than it
    looks, because every extra digit costs more than the one before.
    *Picture: the bar chart of records: 129 (1994), 250 (2020), 270 (2026), with 617 far beyond.*

**Try it yourself**

64. Try it yourself, before we go on. Python has a command that does exactly this: it raises a number to a power on
    a clock.
    *Picture: `>>> pow(65, 17, 3233)` → `2790`; `>>> pow(2790, 2753, 3233)` → `65`. A label: pow(number, power,
    clock size).*
65. Ask it for sixty-five to the power seventeen, on a clock of 3233. You'll get 2790.
66. Then ask for 2790 to the power 2753, on the same clock, and watch sixty-five come back.
67. Then make keys from two primes of your own, and see how big the primes must be before your friends can't split
    the clock.

**Next: the machine that hears the rhythm**

68. But notice something about how this lock works.
69. The owner's way back is the rhythm of the clock. Everything repeats every 3120 steps.
70. If someone could find that rhythm without knowing the two primes, they could open the lock too.
71. For an ordinary computer, finding the rhythm of a 617-digit clock is, as far as anyone knows, just as hard as splitting
    the number.
72. In 1994, a mathematician at Bell Labs worked out that a very different kind of computer could hear that rhythm
    almost at once.
73. That's the next part.

## Short (vertical, about 40 seconds)

1. In 1976, two researchers described a lock that anyone can snap shut, but only one person can open.
2. Nobody had published a way to build it.
3. In April 1977, after a Passover dinner, Ron Rivest couldn't sleep. By morning he had the idea, and it worked like a clock.
4. Lock the letter A, stored as sixty-five, and it hops round the clock seventeen times. It lands on 2790.
5. Anyone can lock a letter this way. So how does the owner, and only the owner, get it back?
6. The full story is on the channel.

Picture: the padlock snapping shut and the key; then 65 ("A") hopping round the small 3233 example clock
seventeen times to 2790 (labelled as an example); a red question mark; the channel card.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Diffie's travels in 1973 and 1974 to meet other scientists | ACM Turing Award page (Diffie) |
| Fall 1974 meeting at Stanford, planned as half an hour; key distribution as motivation | ACM Turing Award page (Hellman) |
| "New Directions in Cryptography", IEEE Trans. Inf. Theory, November 1976 | ACM (Hellman); livinginternet |
| Diffie and Hellman had not yet given a general-purpose encryption system | SciLogs (HLF) |
| Rivest and Shamir proposed, Adleman broke them; more than 40 candidates | SciLogs; livinginternet |
| Passover dinner at a student's house; Rivest could not sleep; the core of the idea by morning | SciLogs |
| MIT memo, April 1977 | Gardner (Scientific American, Aug 1977) |
| Fermat stated his theorem in a letter of 18 October 1640 to Frénicle; Euler published the first known proof in 1736 | Pengelley (arXiv 2502.11165); Britannica |
| Euler later treated moduli that are not prime (Theoremata arithmetica nova methodo demonstrata, Novi Commentarii 8, 1763) | Euler, E271 (German translation, arXiv 1203.1993) |
| Gardner's column, August 1977; headline; 129-digit n; $100 | Gardner PDF; Wikipedia, The Magic Words are Squeamish Ossifrage |
| Rivest's 1977 estimate: 40 quadrillion years for a 125-digit semiprime | Wikipedia, The Magic Words are Squeamish Ossifrage |
| Opened April 1994; more than 600 volunteers, about 1,600 machines; Atkins, Graff, Lenstra, Leyland; quadratic sieve; plaintext | Wikipedia (two pages); Pomerance |
| Ellis: existence proof January 1970; Cocks, 1973, essentially RSA; GCHQ released it 1 December 1997 | livinginternet; Schneier; GCHQ |
| Turing Awards: RSA 2002; Diffie and Hellman 2015 | SciLogs; ACM |
| RSA-250, 829 bits, about 2,700 core-years, 2020 | UC San Diego |
| A 270-digit RSA challenge number (RSA-896) reported factored in September 2026; its own announcement says it does not affect deployed 2048-bit keys | saweis.net; postquantum.com; Wikipedia, RSA numbers (not independently reproduced). By the owner's decision the video gives only the size and date, not the name |

Computed and to be asserted at render time: 2,4,8,1 and 7,4,13,1 on the 15-clock; x^9 ≡ x (mod 15) for all x;
x^46801 ≡ x (mod 3233) for all x; 17 × 2753 = 46,801 = 15 × 3120 + 1; 65^17 mod 3233 = 2790; 2790^2753 mod 3233 = 65;
the cycle of 65 on the 3233-clock is 780 steps (a quarter of 3120); chr(65) = "A"; 2048-bit numbers have 617
digits.

Resolved before building: Euler's later work is cited as E271 (1763), which sets out to treat moduli that are
not prime; the narration gives no date for it. The memo date is Gardner's (April 1977).

Hedged: the 2026 record is given by size and date only (owner's decision, 2026-12-07). "Every cycle fits into 3120 steps" is the plain form of
Euler's theorem; the cycle can be shorter (65's is 780), which "fits into" covers.

## Sources

- https://amturing.acm.org/award_recipient/diffie_8371646
- https://amturing.acm.org/award_recipient/hellman_4055781
- https://scilogs.spektrum.de/hlf/the-internet-chronicles-part-9-of-12-rsa-and-prime-numbers/
- https://www.livinginternet.com/i/is_crypt_pkc_inv.htm
- https://www2.math.upenn.edu/~kazdan/210S19/Notes/crypto/Gardner-RSA-1977.pdf
- https://arxiv.org/html/2502.11165v1 (Pengelley, How did Fermat discover his theorem?)
- https://britannica.com/science/Fermats-theorem
- https://ar5iv.arxiv.org/html/1203.1993 (Euler, E271, 1763, German translation)
- https://en.wikipedia.org/wiki/The_Magic_Words_are_Squeamish_Ossifrage
- https://en.wikipedia.org/wiki/RSA_numbers
- https://math.dartmouth.edu/~carlp/PDF/paper109.pdf
- https://www.schneier.com/essays/archives/1998/04/the_secret_story_of.html
- https://www.gchq.gov.uk/person/james-ellis
- https://cse.ucsd.edu/about/news/new-record-set-cryptographic-challenge
- https://saweis.net/posts/rsa-896.html
- https://postquantum.com/security-pqc/rsa-896-factored-claude-gpus/
