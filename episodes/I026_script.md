# I026 The Letter to Hardy

Working title: The Letter to Hardy. Subtitle: *Ramanujan, and a series that hunts down pi.*
Story after R. Kanigel, *The Man Who Knew Infinity* (1991), credited; not consulted directly.
Format: plate, about 3 minutes, Kokoro `af_heart`. Field: mathematics.

## Narration

1. Science Stories. The letter to Hardy.
2. Cambridge, early 1913. The mathematician G. H. Hardy opens a letter from India.
3. Inside are pages of formulas. More than a hundred results, and almost no proofs.
4. The letter begins: I beg to introduce myself to you as a clerk in the Accounts Department of the Port Trust Office at Madras, on a salary of only twenty pounds per annum.
5. The writer is Srinivasa Ramanujan. He says he is about twenty-three. By his birth date, he is in fact twenty-five.
6. He has no degree. He has already written to two other Cambridge mathematicians, Hobson and Baker. Neither replied.
7. So here is the puzzle Hardy faces. A stranger, with no training and no proofs. Is this genius, or nonsense?
8. The easy answer is to put the letter aside. Two professors already had.
9. Hardy does not. He sits down with his colleague, John Littlewood, and they go through it.
10. Some formulas they recognise. Some they can prove. And some, Hardy later wrote, defeated him completely. He had never seen anything in the least like them.
11. His verdict: they must be true, because if they were not true, no one would have had the imagination to invent them.
12. To see what kind of mind this was, look at what Ramanujan did with one of the oldest problems there is. Pi.
13. Pi can be written as an infinite sum. Here is a classic one. Four. Minus four thirds. Plus four fifths. Minus four sevenths. And on, forever.
14. Each new term pulls the total back and forth across pi. But it closes in painfully slowly.
15. After ten terms, you have three point oh four. After a thousand terms, you still only have three point one four.
16. Now here is a series Ramanujan published in 1914, the year after his letter.
17. It looks like a monster. Factorials, the number eleven oh three, the number nine thousand eight hundred and one.
18. But watch what happens when we add it up.
19. The first term alone gives three point one four one five nine two. Seven correct digits.
20. Add a second term, and sixteen digits are right.
21. Every new term adds about eight more correct digits. Where the classic series crawls, this one leaps.
22. Ramanujan gave no proof of it. Seventy years later, in 1985, Bill Gosper used this series to compute more than seventeen million digits of pi.
23. And Hardy? He replied to the letter in February 1913, and in April 1914 Ramanujan arrived in England.
24. In 1918 he was elected a Fellow of the Royal Society.
24a. (pause; the timeline fades back) Two years later, back home in India, Ramanujan died. He was only thirty-two.
25. Series built on his ideas are still used to chase digits of pi today.
26. Try it yourself. Open a spreadsheet. In one column, add up the classic series, term by term.
27. In another, add up Ramanujan's series. You will only need two rows. By then, the spreadsheet has run out of digits.
28. Then count how many digits each one gets right. One crawls. One leaps.
29. A clerk's letter, a reader willing to take it seriously, and an idea that still runs on our computers.

## Short (vertical, `RamanujanShort`)

1. In 1913, a clerk in Madras named Srinivasa Ramanujan sent a letter of formulas to G. H. Hardy in Cambridge.
2. Pi can be written as an infinite sum. This classic one crawls: after a thousand terms, you still only have three point one four.
3. A year later, Ramanujan published this series. Its first term alone gives seven correct digits.
4. Each new term adds about eight more. How could anyone find a formula like that? The full story is on the channel.

Every line is drawn from the checked narration above; the Short adds no new facts ("a year later" is 1913 to the 1914 paper).

## Re-render, 2 December 2026

The first draft (video/I026-20261121) lost its narration from 0:44 to 2:08 and from 2:13 to 2:24: Manim dropped
narration lines that followed cached animations (the kit bug fixed in 01fc2fb). Re-rendered with the fixed kit and
checked with scripts/check_narration.py. Facts unchanged; line 13 now says the terms as separate sentences (Style Notes lesson on number lists).

## Revision, 2 December 2026 (owner feedback)

- "G. H. Hardy" had an awkward pause between the initials: the voice read each full stop as a sentence end. Added
  "G. H. Hardy" (and "J. E. Littlewood") to PRONOUNCE without stops.
- "He died" sounded casual: his death now has its own line, after the timeline fades back and a short pause, and
  reads "back home in India, Ramanujan died. He was only thirty-two." with a held pause after it.
- New thumbnail in the channel's style (LetterToHardyThumb), then reworked after the I011 thumbnail: a
  before-and-after illustration (the classic series crawling towards π, an arrow, one red term on π) with the
  series in red beneath, and '3.14 → 3.141592' as the red hook.

## Decisions

- The 1/pi series is not in the 1913 letter; the video says it was published in 1914, "the year after his letter".
- The 2/pi series sometimes said to be in the first letter is left out: not confirmed from the sources read.
- "Seventy years later" is 1914 to 1985 (71 years); said as "seventy years later, in 1985".
- Age: the letter says "about 23"; born 22 December 1887, so 25 on 16 January 1913 (arithmetic from the birth date).
- Hardy's "defeated me completely" quote is paraphrased in the third person.
- "Series built on his ideas are still used" is a general claim (Ramanujan-type series such as the Chudnovsky formula).
- Computations: classic (Gregory-Leibniz) series 4(1 - 1/3 + 1/5 - ...): 10 terms 3.0418, 1000 terms 3.14059. Ramanujan: k=0 gives 3.14159273 (error 7.6e-8), k=1 error 6.4e-16, k=2 error 5.7e-24 (computed with mpmath, 50 digits).

## Sources

- Ramanujan's letter to Hardy (text): https://www.globalindian.com/opinion/letter-from-s-ramanujan-to-g-h-hardy-16-january-1913-linkedin/
- S. Wolfram, Who Was Ramanujan? (2016) (date 16 Jan 1913, pages, Hardy and Littlewood, "must be true"): https://writings.stephenwolfram.com/2016/04/who-was-ramanujan/
- MacTutor biography (Port Trust from 1 March 1912, Hobson and Baker did not reply, Hardy replied 8 Feb 1913, arrived 14 April 1914, FRS 2 May 1918, died 26 April 1920): https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan
- A. Rice, IMA Mathematics Today (2020): https://ima.org.uk/13780/srinivasa-ramanujan-1887-1920-the-centenary-of-a-remarkable-mathematician/
- H. K. Strick, Ramanujan: https://mathshistory.st-andrews.ac.uk/Strick/Ramanujan.pdf
- Review of G. H. Hardy, Ramanujan: Twelve Lectures (quotes Hardy): https://cse.iitk.ac.in/users/amit/books/hardy-1999-ramanujan-twelve-lectures.html
- V. Datta, Ramanujan and pi, Bhavana (2017) (1914 Quarterly Journal paper, 8 digits per term, Gosper 17 million digits): https://bhavana.org.in/ramanujan-pi/
- J. M. Borwein, Ramanujan and Pi (2012): https://gtts.ehu.es/German/Docencia/assets/TAP/RamanujanAndPi.pdf
- S. Ramanujan, Modular equations and approximations to pi, Quart. J. Pure Appl. Math. 45 (1914) 350-372 (cited via Borwein).
- R. Kanigel, The Man Who Knew Infinity (1991), credited for the story; not consulted directly.
