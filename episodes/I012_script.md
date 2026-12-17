# I012 · Inventing the Bit

Book: Jimmy Soni and Rob Goodman, *A Mind at Play: How Claude Shannon Invented the Information Age*
(New York: Simon & Schuster, 2017). Told in our own words.
Field: Engineering. Scene file: `episodes/I012_inventing_the_bit.py`, scene `InventingTheBit`
(Short `InventingTheBitShort`, thumbnail `InventingTheBitThumb`). Voice speed 0.9.

## Narration

1. Science Stories. Inventing the bit.
2. New Jersey, 1948.
3. Claude Shannon is a thirty-two-year-old mathematician at Bell Labs, the research laboratory of the American telephone company.
4. Colleagues remembered him riding a unicycle through the halls, sometimes juggling as he went.
5. His company moved messages for a living, along wires and through the air.
6. Everyone talked about information.
7. But nobody could say how much of it a message really held.
8. Think of a parcel at the post office.
9. You put it on a scale, and the weight tells you what it will cost to send.
10. Shannon wanted a scale like that for messages.
11. So what would you weigh?
12. The obvious answer is to count the letters.
13. But picture a town in the middle of a desert, where a friend sends you the forecast each morning.
14. One morning it says sunny.
15. You learn almost nothing. You knew that already.
16. Another morning it says snow.
17. That is real news.
18. Five letters against four, yet the shorter word tells you far more.
19. So counting letters is not the answer.
20. Shannon made a bold choice. He set meaning aside.
21. In his paper, he wrote that the meaning of a message is irrelevant to the engineering problem.
22. What matters is that the message was chosen from a set of possible messages.
23. Information is about how many possibilities the message rules out.
24. To see what that means, play a game.
25. I pick one of eight cards, and you may ask only yes-or-no questions.
26. How many questions do you need?
27. Ask whether it is in the left half. Whatever I answer, four cards are gone.
28. Ask again, and only two remain.
29. One more question, and you have it.
30. Three questions for eight cards.
31. With sixteen cards, you would need four. Each answer cuts the choices in half.
32. Shannon made that single answer his unit of information.
33. One yes-or-no choice, between two equally likely options.
34. He called it a binary digit.
35. Or, more briefly, a bit.
36. The short word was suggested by his colleague, John Tukey.
37. And a switch that is either on or off can store exactly one bit.
38. To count the bits, count how many times you can halve the choices.
39. Mathematicians call that the logarithm, base two.
40. But in the desert, the choices were not equal.
41. Sunny was almost certain. Snow was rare.
42. Shannon's answer was to measure surprise.
43. Picture a bent coin that lands heads nine times out of ten.
44. When it lands heads, you shrug.
45. When it lands tails, you sit up.
46. Shannon measured surprise in the same halvings.
47. An outcome with a one in two chance is worth one bit.
48. One in four is worth two bits. One in eight is worth three.
49. So the rare tails, at one in ten, is worth about three and a third bits.
50. And the common heads is worth only a small fraction of a bit.
51. Now flip the coin again and again, and average the surprise.
52. Mostly small surprises, and now and then a big one.
53. The average settles just under half a bit per flip.
54. That average is what Shannon called entropy.
55. The name comes from physics, where a formula of the same shape appears in the study of heat and gases.
56. A story told years later says the mathematician John von Neumann urged him to use it, because it would give him an edge in any debate.
57. Now let the coin's bias change slowly, and watch the entropy.
58. A coin that always lands heads tells you nothing at all. Zero bits.
59. As the coin gets fairer, the surprise grows.
60. A fair coin is the most uncertain coin there is. One full bit.
61. Every other coin lies somewhere on this arch.
62. Here is why this matters.
63. Entropy is the true weight of a message.
64. Shannon proved that no code can send a source in fewer bits than its entropy, on average.
65. He also showed that codes can come as close to that limit as you like.
66. A thousand flips of our bent coin do not need a thousand bits.
67. About four hundred and seventy will do.
68. The predictable part can be squeezed out.
69. Then Shannon put English itself on the scale.
70. With twenty-six letters and a space, a truly random letter would carry almost five bits.
71. But English is not random. After the letter Q, you can almost bet on the letter U.
72. To measure how predictable it is, Shannon invented a game.
73. Take a sentence from a book, and hide it from a friend.
74. They guess it one letter at a time. When they are wrong, they guess again.
75. You write down how many guesses each letter took.
76. Most letters fall on the first guess.
77. In one of his runs, the right letter came on the first try seventy-nine times out of a hundred and two.
78. His wife, Betty, helped with the experiments.
79. When the guesser could see a long stretch of text, Shannon's estimate came to roughly one bit per letter.
80. By his estimate, about three quarters of written English is redundant.
81. Is that waste?
82. Not at all.
83. Redundancy is what lets you understand a message with letters missing.
84. And that leads to the second big idea in his paper.
85. Every real line is noisy. Wires crackle, and signals fade.
86. Shannon proved that every noisy channel has a speed limit. He called it the capacity.
87. Below that limit, clever codes can add redundancy back, so that errors become as rare as you like.
88. Above it, no code can do that.
89. He proved such codes exist, but he did not say how to build them.
90. Engineers spent the next half century chasing his limit, and today's best codes come close to it.
91. Today his measure is at work far beyond the telephone.
92. In computing, the gzip format shrinks files by squeezing out their predictable patterns.
93. In space, the Voyager probes sent home their pictures of Jupiter and Saturn wrapped in error-correcting codes.
94. In biology, geneticists draw sequence logos that measure each position of DNA in bits.
95. With four letters to choose from, a position can hold at most two bits.
96. And in artificial intelligence, Shannon's guessing game is essentially what large language models are trained to play.
97. Try it yourself.
98. Pick a sentence from any book, and let a friend guess it letter by letter.
99. Count how often they are right on the first try.
100. Then do the same with a string of random letters, and compare.
101. The difference you find is the redundancy Shannon measured.
102. Next time your phone suggests the next word as you type, notice what it is doing.
103. It is playing Shannon's game.
104. And every message it sends is weighed, in bits, on the scale he built in 1948.

## On-screen notes and fact checks

- Shannon's age: born 30 April 1916 (MacTutor; IEEE Spectrum); the paper appeared in July and October 1948, so he
  was 32. Birthplace is given differently by sources (Gaylord in MacTutor, Petoskey in Scientific American), so the
  video does not name it.
- Bell Labs from 1941 (MacTutor: "joined AT&T Bell Telephones in New Jersey in 1941"; IEEE Spectrum). "The research
  laboratory of the American telephone company" is our plain description of Bell Telephone Laboratories (AT&T).
- Unicycle and juggling: MacTutor quotes a colleague on him "riding his unicycle down the halls at night"; Scientific
  American: "riding in the halls on a unicycle, sometimes juggling as well". The drawing is stylised.
- Quotations on screen are verbatim from Shannon (1948): "These semantic aspects of communication are irrelevant to
  the engineering problem."; "the actual message is one selected from a set of possible messages" (narrated as a
  paraphrase); "binary digits, or more briefly bits, a word suggested by J. W. Tukey"; "A device with two stable
  positions, such as a relay or a flip-flop circuit, can store one bit of information" (narrated as a paraphrase);
  "The form of H will be recognized as that of entropy as defined in certain formulations of statistical mechanics".
- The desert forecast, the parcel scale and the card game are our own illustrations. The "news" bars under SUNNY
  and SNOW are labelled qualitative.
- Numbers computed and asserted in the scene file: log2 8 = 3, log2 16 = 4; surprise of 1/2, 1/4, 1/8 = 1, 2, 3 bits;
  a 1-in-10 outcome = 3.32 bits, a 9-in-10 outcome = 0.15 bits; the bent coin's entropy = 0.469 bits per flip;
  1,000 flips ≈ 469 bits ("about four hundred and seventy"); log2 27 = 4.75 bits. The fifty flips on screen are
  chosen with exactly five tails so the running average ends on the true entropy.
- Source-coding claim ("no code can send a source in fewer bits than its entropy, on average; codes can come as close
  as you like") is the standard statement of Shannon's noiseless coding theorem (1948, Part I), simplified.
- Von Neumann and the word "entropy": reported in John Horgan's IEEE Spectrum profile; it is a story told later, and
  the narration and the card say so. Not presented as certain.
- Guessing game: described from Shannon (1951). His multiple-guess run: "Out of 102 symbols the subject guessed
  right on the first guess 79 times". The sentence SNOW IN THE DESERT and its guess counts are our illustration,
  labelled "illustration, not Shannon's data".
- Betty: the 1951 paper thanks "Mrs. Mary E. Shannon" for help with the experimental work; they married on
  27 March 1949 (MacTutor). The paper does not say who the subjects were, so the video says only that she helped.
- "Roughly one bit per letter" and "about three quarters redundant": Shannon (1951), "of the order of one bit per
  letter, with a corresponding redundancy of roughly 75%", for statistics over long stretches (up to 100 letters).
  On screen marked "Shannon's estimate". (His 1948 paper gave about 50% for structure over about eight letters.)
- Noisy channel: Shannon (1948), Theorem 11: with capacity C and source entropy rate H ≤ C, transmission is possible
  "with an arbitrarily small frequency of errors"; if H > C it is not. The 1948 proof did not give a practical code.
  "Today's best codes come close to it": Costello and Forney (2006), turbo and LDPC codes approach the Shannon limit
  "at least in many cases of practical interest". The on-screen "the 1990s: codes near the limit" refers to turbo
  codes (1993) and the rediscovery of LDPC codes, per that review.
- gzip: RFC 1951, DEFLATE "compresses data using a combination of the LZ77 algorithm and Huffman coding", compatible
  with gzip.
- Voyager: John D. Cook (2025), "Images transmitted from Jupiter and Saturn were encoded using Golay codes"; later
  Reed-Solomon. The probe drawing is schematic.
- Sequence logos: Schneider and Stephens (1990), stack height is "the information content (measured in bits)". Two
  bits maximum for DNA follows from log2 4 = 2. The logo on screen is schematic, not real data.
- AI: Scheibner, Smith and Bialek (2025): "performance at the guessing game is essentially the objective function
  for training large language models."
- Silhouette and drawings are stylised, not likenesses.
- Not used because not confirmed tonight: Shannon's 1939 letter to Vannevar Bush; the Raymond Chandler story; the
  exact relay count; Betty as the subject of the experiments.

## Sources

- C. E. Shannon, "A Mathematical Theory of Communication", Bell System Technical Journal 27 (July and October 1948):
  https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf
- C. E. Shannon, "Prediction and Entropy of Printed English", Bell System Technical Journal (January 1951), pp. 50–64:
  https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf
- MacTutor History of Mathematics, "Claude Elwood Shannon": https://mathshistory.st-andrews.ac.uk/Biographies/Shannon/
- J. Horgan, "Claude Shannon: Tinkerer, Prankster, and Father of Information Theory", IEEE Spectrum (1992,
  republished 2016): https://spectrum.ieee.org/tech-history/cyberspace/claude-shannon-tinkerer-prankster-and-father-of-information-theory
- Scientific American, "Claude E. Shannon: Founder of Information Theory" (2002):
  https://www.scientificamerican.com/article/claude-e-shannon-founder/
- P. Deutsch, RFC 1951, "DEFLATE Compressed Data Format Specification version 1.3" (1996):
  https://www.rfc-editor.org/rfc/rfc1951.txt
- T. D. Schneider and R. M. Stephens, "Sequence logos: a new way to display consensus sequences", Nucleic Acids
  Research 18 (1990): https://pmc.ncbi.nlm.nih.gov/articles/PMC332411
- J. D. Cook, "Advantages of Reed-Solomon codes over Golay codes" (2025):
  https://www.johndcook.com/blog/2025/03/24/reed-solomon-golay/
- D. J. Costello and G. D. Forney, "Channel Coding: The Road to Channel Capacity" (2006): https://arxiv.org/pdf/cs/0611112
- C. Scheibner, L. M. Smith and W. Bialek, "Large language models and the entropy of English" (2025):
  https://arxiv.org/html/2512.24969v1
- Book credited for the story (not consulted directly in this run): J. Soni and R. Goodman, *A Mind at Play*
  (Simon & Schuster, 2017).

## Short (vertical, scene `InventingTheBitShort`)

1. In 1948, a mathematician named Claude Shannon published a way to weigh a message.
2. Not its paper, and not its meaning. The information inside it.
3. His unit was the answer to a single yes-or-no question.
4. He called it a bit.
5. A coin that always lands heads tells you nothing at all.
6. Make it fairer, and the surprise grows, until a fair coin is worth one full bit.
7. Every other coin lies somewhere on this arch.
8. Then he turned his scale on English, with a game of guessing the next letter.
9. So how many bits does each letter of English really carry?
10. The full story is on the channel.
