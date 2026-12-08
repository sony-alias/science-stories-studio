# I064 Madhava's Pi: how to stop an endless sum early, and still be right

Story after George Gheverghese Joseph, *The Crest of the Peacock: Non-European Roots of Mathematics* (1991) (the book
was not consulted directly; every fact below is checked against the sources listed at the end).
Scene file: `episodes/I064_madhava_pi.py` (scenes `MadhavaPi`, `MadhavaPiShort`, `MadhavaPiThumb`).
Every value said or shown about the series is computed in the scene file (exact fractions, then mpmath at 40 digits)
and checked with `assert`s: the partial sums 4, 2.667, 3.467, 2.895; ten terms 3.0418; fifty terms 3.12; ten terms
with the three corrections giving 3, 5 and 6 correct decimals; the third correction's error at ten terms (5.2e-8) and
at fifty terms (7.2e-13, below a trillionth); the tail after ten terms within 3% of half the first missing term; the
quoted circumference 2,827,433,388,233 against the true 2,827,433,388,230.81 (rounds to ...231, so off by 2), and its
ratio correct to ten decimals; and the digit words read from the right (33, 2, 8, 8, 3).
The number lines, the tail bars, the palm leaves and the silhouette are illustrations (labelled on screen). The
correction formulas are shown in modern notation (pi/4 form, n = number of terms kept).

## Narration

1. Science Stories. Madhava's Pi.
2. Around the year 1400, in Kerala, on the south-west coast of India, an astronomer named Madhava had a formula for pi that was perfect, and almost useless.
3. Perfect, because it is exact. Useless, because it never ends, and it crawls.
4. He lived in a village called Sangamagrama. Historians still argue about exactly where it was.
5. None of his own writing on this subject survives.
6. We know it because later Kerala mathematicians wrote it down, and named him as its source.
7. Nilakantha, in a book finished in 1501.
8. And Jyeshthadeva, a few decades later, who explained the proofs in Malayalam, the local language.
9. Here is the formula. Start with one, take away a third, add a fifth, take away a seventh, and keep going, forever.
10. Multiply the total by four, and you get pi.
11. Let's try it. One term gives four.
12. Two terms give two point six seven.
13. Three terms give three point four seven.
14. Each new term jumps to the other side of pi, and the jumps shrink very slowly.
15. After ten terms, we have three point zero four. It is still wrong in the first decimal place.
16. After fifty terms, three point one two.
17. To get ten decimal places right this way, you would need more than five billion terms.
18. For an astronomer working by hand, that was never an option.
19. So he asked a different question. If I stop here, how much am I missing?
20. Look at what we threw away. The missing tail is the next term, minus the one after, plus the one after that, and so on.
21. Add the tail up, piece by piece, and it keeps landing closer to one place: about half of the first missing term.
22. So stop, and add half a step. That is the idea behind the first correction.
23. Written today, it looks like this. Keep n terms, then add or subtract a correction.
24. With no correction, ten terms give three point zero four.
25. The first correction is one over four n. Now the same ten terms give three point one four one eight. Three correct decimals instead of none.
26. But half a step is only a guess. The Kerala texts go further. They correct the correction.
27. The second is n over four n squared plus one. Five correct decimals.
28. The third is n squared plus one, over four n cubed plus five n. Six correct decimals, from just ten terms.
29. The plain series would need millions of terms to do that.
30. With fifty terms and the third correction, the error falls below one part in a trillion.
31. How did he find these formulas? Nobody is sure. The texts give a line of reasoning, but historians still debate how the exact forms were reached.
32. Later writers also quote one of Madhava's results as a verse, with its digits written as words, like gods for thirty-three and eyes for two.
33. For a circle nine hundred billion units across, it gives the distance around as a thirteen-digit number.
34. Divide, and you get pi correct to ten decimal places.
35. The last digit is off by two. Nobody knows why. One historian suggests a simple slip in a very long calculation.
36. In Europe, the same kind of series turned up much later. James Gregory found the general form in 1671, and Leibniz found this one in 1673.
37. Today it is often called the Madhava-Leibniz series. Whether any Kerala work reached Europe is still debated.
38. His real trick is everywhere today. Whenever a computer adds up a series, it has to decide when to stop, and estimate what it left out.
39. Guess the tail, correct for it, and a slow sum becomes a fast one.
40. Try it yourself. In a spreadsheet, put the terms of Madhava's series in one column, and the running total in the next.
41. Then add his three corrections, and count how many terms each one needs to reach three point one four one five nine.
42. An endless sum, and a man who would not wait for the end.

## Short

1. Around 1400, in Kerala, the astronomer Madhava had a formula for pi that never ends.
2. Start with one, take away a third, add a fifth, take away a seventh, and never stop. Times four, it is pi.
3. But it crawls. Ten terms give three point zero four.
4. For ten correct decimals, you would need more than five billion terms.
5. Yet Madhava could stop after ten terms, and still get six decimals right.
6. How do you add up something that never ends, without adding it all?
7. The full story is on the channel.

## Fact checks

- Dates: Madhava c. 1340-1425 (Krishnachandran 2024; Wikipedia) or 1350-1425 (MacTutor); the dates are circumstantial.
  His Venvaroha uses an epoch date of 1402 CE, so "around 1400". The video says "around the year 1400".
- Sangamagrama: "commonly accepted" as Irinjalakuda, but with little concrete evidence; Krishnachandran (2024) argues
  for Kudallur on the Nila. The video says historians still argue about where it was, and shows both names.
- No surviving work of Madhava states the series (Wikipedia, Madhava series: "No surviving works of Madhava contain
  explicit statements"; MacTutor: "All the mathematical writings of Madhava have been lost"). Only astronomical
  works (Venvaroha, Sphutacandrapti) survive in full. The palm-leaf drawing is schematic.
- Attribution: Nilakantha Somayaji's Tantrasangraha, "completed in 1501" (Wikipedia, correction term), and
  Jyeshthadeva's Yuktibhasa, in Malayalam (MacTutor; Krishnachandran), dated around 1530 (Wikipedia) or 1550
  (MacTutor); the video says "a few decades later" and "16th century". Both "unambiguous" attributions per Wikipedia,
  Madhava series.
- The series pi/4 = 1 - 1/3 + 1/5 - ... (MacTutor; Wikipedia). Times four gives pi.
- "More than five billion terms" for ten correct decimals: Wikipedia, Leibniz formula for pi ("requires more than five
  billion terms").
- End corrections, with n terms kept: F1 = 1/(4n), F2 = n/(4n^2+1), F3 = (n^2+1)/(4n^3+5n) (MacTutor;
  Krishnachandran 2024, eqs. 4-6; Wikipedia, correction term). The second and third appear in Sankara Variyar's
  Yuktidipika (ch. 2, vv. 271-274, 295-296); the first is not stated explicitly in the Kerala texts but is implied in
  the reasoning for the second (Krishnachandran, Remark 1). So the narration says the *idea* of the first correction
  is half a step, and "the Kerala texts go further. They correct the correction."
- The "half a step" picture is our illustration of why the tail is about half the first missing term (checked in the
  file for ten terms). Krishnachandran describes the Kerala reasoning (Yuktibhasa) as starting from the tail being
  shared between neighbouring terms; historians judge the rationale incomplete ("not strong enough to convince
  modern mathematical scholarship"), and Wikipedia says there are "no indications on how" the third was obtained.
  Hence "Nobody is sure ... historians still debate how the exact forms were reached."
- "The plain series would need millions of terms to do that" (six correct decimals): the plain error after n terms is
  about 1/n, so six correct decimals (|error| below about 7e-7 on the right side of pi) need well over a million
  terms. In our own count, the plain sum first reads 3.14159 at term 136,121 and stays there only from about 377,000;
  six decimals need more than a million.
- The circumference 2,827,433,388,233 for diameter 9 x 10^11, quoted as Madhava's by Nilakantha and Sankara Variyar,
  in a verse in the Kriyakramakari with the digits as words (bhutasankhya), read from the right: vibudha (gods) 33,
  netra (eyes) 2, gaja (elephants) 8, ahi (serpents) 8, hutasana (fires) 3, ... (Krishnachandran 2024, "On Sankara
  Varman's (correct) and Madhava's (incorrect) values ...", sec. 7). True value 2,827,433,388,230.81, rounding to
  ...231: "in error by 2 units"; the ratio is "correct up to the 10-th decimal place". The same author: "Probably
  Madhava made a mistake in his computations!" (Updated Biography, 2024), so the narration says "One historian
  suggests a simple slip". How the value was computed is not known; the video does not claim which series was used.
- Gregory's arctangent series 1671 (letter to Collins) and Leibniz's series 1673 (Wikipedia, Madhava series and
  Leibniz formula for pi: "rediscovered by James Gregory in 1671 and Gottfried Leibniz in 1673"). "Often called the
  Madhava-Leibniz series" (Wikipedia; Krishnachandran).
- Transmission to Europe: argued by some (e.g. C. K. Raju's book), but no route has been shown in the sources read;
  the video says only that it "is still debated".
- "Whenever a computer adds up a series, it has to decide when to stop, and estimate what it left out": a general
  statement about truncating series (error estimates and series acceleration); no specific modern method is claimed.
- No portrait of Madhava exists; the silhouette is stylised and labelled.

## Pronunciations added (PRONOUNCE in the episode file)

Madhava (mˈɑːdəvə), Madhava's, Madhava-Leibniz, Sangamagrama (sˌʌŋɡəməɡɹˈɑːmə), Nilakantha (nˌiːləkˈʌntə),
Jyeshthadeva (dʒˌeɪʃtədˈeɪvə), Malayalam (mˌæləjˈɑːləm). Please check them by ear.
"three point one four one five nine" is given the phonemes the voice uses for "3.14159" ("point" unstressed):
spelled as words, the voice paused after "point" (owner's review, 2026-12-08, at about 4:14; fixed in v2).

## Thumbnail v2 (owner's request, 2026-12-08)

Scenes `MadhavaPiThumbMap` (chosen: India engraved, Kerala in red, a red pi; 'Madhava's Shortcut', '200+ years before
Europe'), `MadhavaPiThumbFirst` ('Kerala Found It First', ~1400 vs Leibniz 1673) and `MadhavaPiThumbMech` (v1's
mechanism with the map in place of the cameo). The outline is Natural Earth 1:10m in India's point of view
(`ne_10m_admin_0_countries_ind`: all of Jammu and Kashmir, Ladakh including Aksai Chin, and Arunachal Pradesh inside
India; checked), with Kerala from Natural Earth admin-1, simplified and saved in `episodes/I064_india_map.json`
(public domain). '200+ years before Europe' follows MacTutor ('over two hundred years before they were rediscovered in
Europe'); Gregory 1671, Leibniz 1673; Madhava died around 1425 on the uncertain dates, so at least about 245 years.

## Sources

- MacTutor History of Mathematics, Madhava of Sangamagrama:
  https://mathshistory.st-andrews.ac.uk/Biographies/Madhava/
- V. N. Krishnachandran, On Madhava and his correction terms for the Madhava-Leibniz series for pi, arXiv:2405.11134
  (2024): https://arxiv.org/html/2405.11134v1
- V. N. Krishnachandran, Sangamagrama Madhava: An Updated Biography, arXiv:2408.12096 (2024):
  https://arxiv.org/pdf/2408.12096
- V. N. Krishnachandran, On Sankara Varman's (correct) and Madhava's (incorrect) values for the circumferences of
  circles, arXiv:2405.11144 (2024): https://arxiv.org/html/2405.11144v1
- Wikipedia, Madhava's correction term: https://en.wikipedia.org/wiki/Madhava%27s_correction_term
- Wikipedia, Madhava series: https://en.wikipedia.org/wiki/Madhava_series
- Wikipedia, Leibniz formula for pi: https://en.wikipedia.org/wiki/Leibniz_formula_for_%CF%80
- G. G. Joseph, The Crest of the Peacock (1991), credited on the title card; not consulted directly.

## Try it yourself (in full)

In a spreadsheet: column A holds n (1, 2, 3, ...); column B the term `=(-1)^(A2-1)/(2*A2-1)`; column C the running
total `=SUM(B$2:B2)`; column D `=4*C2`. Then three more columns, each `=4*(C2+(-1)^A2*F)` with F one of
`1/(4*A2)`, `A2/(4*A2^2+1)`, `(A2^2+1)/(4*A2^3+5*A2)`. Count the rows until each column first reads 3.14159.
Answer key (our count): plain sum 136,121 terms (and it only stays there from about 377,000); first correction 34;
second 9; third 6.
