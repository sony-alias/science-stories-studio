# I092 The Lock With a Public Key

Working title in Ideas: *The Lock With a Public Key* (added on 2026-11-30 at the owner's request: RSA-2048, from
the history and human story).
Book: Simon Singh, *The Code Book* (1999), credited for the story; not consulted directly in this run. Facts were
checked against the pages listed below. Follows I039 (Diffie-Hellman).
Field: Mathematics. Ends with a *Try it yourself* in Python.

## Narration

1. Science Stories. The lock with a public key.
2. M.I.T., 1977. Ron Rivest, Adi Shamir and Leonard Adleman are chasing an idea that sounds impossible.
3. In 1976, Whitfield Diffie and Martin Hellman had described public-key cryptography: a lock anyone can snap shut, but only one person can open.
4. It needed a one-way function, easy to compute but hard to undo without a secret. No published scheme could yet encrypt with one.
5. Rivest and Shamir proposed schemes, and Adleman, the mathematician, kept breaking them. More than forty fell.
6. Then, in April 1977, after a Passover dinner at a student's house, Rivest went home and could not sleep. By morning he had the core of the idea.
7. The trick: multiplying two large primes is easy. Splitting the product back into them is hard.
8. A tiny lock. Take the primes sixty-one and fifty-three. Their product, n, is 3233, and it is public.
9. From the primes, only you can work out sixty times fifty-two: 3120.
10. Choose a public exponent, e equals seventeen. The private key, d, is 2753, because seventeen times 2753 is one more than a multiple of 3120.
11. To lock the message sixty-five, anyone raises it to the seventeenth power, divides by 3233, and keeps the remainder: 2790.
12. To unlock, raise 2790 to the power 2753, keep the remainder, and sixty-five comes back.
13. Finding d needs 3120, and that needs the primes inside 3233.
14. For 3233, that takes a moment. For a number hundreds of digits long, nobody knows a fast way.
15. In August 1977, Martin Gardner published the scheme in Scientific American, with a 129-digit challenge and a hundred-dollar prize.
16. His headline said such a cipher would take millions of years to break. The message was decoded in April 1994. Keys had to grow.
17. The twist: in 1973, Clifford Cocks, at Britain's codebreaking agency GCHQ, had described essentially the same system. It stayed secret until 1997.
18. Today a common key is 2048 bits: a number about six hundred and seventeen digits long.
19. In 2020, a team factored a 250-digit challenge number, using about 2700 years of computer core time.
20. In 2025, Craig Gidney of Google estimated that a machine with under a million noisy qubits could break a 2048-bit key in under a week. None that large exists yet.
21. So NIST's plan says keys like these should be deprecated after 2030 and disallowed after 2035, replaced by post-quantum methods.
22. Try it yourself. In Python, pow of sixty-five, seventeen, 3233 gives 2790. Pow of 2790, 2753, 3233 gives sixty-five back.
23. Then build keys from your own primes, and time how long splitting n takes as they grow.
24. A sleepless night after a Passover dinner, and a lock that still guards secrets today.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Rivest, Shamir and Adleman at MIT; MIT memo April 1977 | Gardner (Scientific American, Aug 1977); SciLogs (HLF) |
| Diffie and Hellman, "New Directions in Cryptography", IEEE Trans. Inf. Theory, Nov 1976 | livinginternet.com |
| Diffie and Hellman had not yet given a general-purpose encryption system | SciLogs (HLF) |
| Adleman kept breaking Rivest's and Shamir's proposals; more than 40 candidates | SciLogs (breaking); livinginternet (more than 40) |
| Passover dinner at a student's house; Rivest could not sleep; core of the idea by morning | SciLogs (HLF) |
| Gardner's column, Aug 1977: 129-digit n, $100 prize, headline "...would take millions of years to break" | Gardner (Scientific American, Aug 1977) |
| Challenge decoded April 1994 | Gardner PDF (editorial note) |
| Clifford Cocks, GCHQ, 1973, essentially RSA; released 1 December 1997 | Schneier (1998); livinginternet; GCHQ (James Ellis page) |
| Paper in Communications of the ACM, February 1978 | livinginternet |
| Turing Award 2002 | SciLogs (HLF) |
| RSA-250: two 125-digit primes, 829 bits, about 2,700 core-years; announced March 2020 | UC San Diego CSE news |
| Gidney (Google), May 2025: under a week, under a million noisy qubits (an estimate, with assumptions) | arXiv 2505.15917; Google Research |
| NIST IR 8547 (final): quantum-vulnerable public-key algorithms deprecated after 2030, disallowed after 2035 | Quantum Computing Report (27 Oct 2026), on NIST IR 8547 |

Computed and asserted at render time (top of the episode file): 61 x 53 = 3233; (61 - 1)(53 - 1) = 3120;
17 x 2753 = 15 x 3120 + 1; 65^17 = 6599743590836592050933837890625 and 65^17 mod 3233 = 2790; 2790^2753 mod 3233 = 65;
a 2048-bit number has 617 decimal digits.

Kept out or hedged: the "40 quadrillion years" figure often linked to Gardner's column (not in the pages read; only
the headline's "millions of years" is used); "The Magic Words are Squeamish Ossifrage" and the number of volunteers
in 1994 (not in the pages read); how long Cocks took (not in the pages read); the exact patent dates; the full title
of the 1978 paper; the 112-bit security level of RSA-2048 (not on the page read). GCHQ's priority claim is reported
as GCHQ released it in 1997; one source notes it cannot be independently verified. Gidney's figure is an estimate,
said as such. Whether a larger RSA number has been factored since 2020 was not checked, so the video says only
"in 2020".

## Sources

- https://www2.math.upenn.edu/~kazdan/210S19/Notes/crypto/Gardner-RSA-1977.pdf (M. Gardner, Scientific American, August 1977)
- https://scilogs.spektrum.de/hlf/the-internet-chronicles-part-9-of-12-rsa-and-prime-numbers/
- https://www.livinginternet.com/i/is_crypt_pkc_inv.htm
- https://www.schneier.com/essays/archives/1998/04/the_secret_story_of.html
- https://www.gchq.gov.uk/person/james-ellis
- https://cr.yp.to/patents/us/4405829.html
- https://cse.ucsd.edu/about/news/new-record-set-cryptographic-challenge
- https://arxiv.org/abs/2505.15917 (C. Gidney, How to factor 2048 bit RSA integers with less than a million noisy qubits, 2025)
- https://quantumcomputingreport.com/nist-releases-final-ir-8547-establishing-definitive-post-quantum-cryptography-transition-timeline-and-deprecation-schedules/
- S. Singh, *The Code Book* (1999), credited for the story; not consulted directly
