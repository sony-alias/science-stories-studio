# I062 Ada Lovelace's Note G: twenty-five steps for a machine that was never built

Story after James Gleick, *The Information: A History, a Theory, a Flood* (2011), chapter 4 (the book was not consulted
directly; every fact below is checked against the sources listed at the end).
Scene file: `episodes/I062_note_g.py` (scenes `NoteG`, `NoteGShort`, `NoteGThumb`).
The engine drawings are schematic: the Analytical Engine was never built. The values in the store columns and the sum
on V13 come from running Note G's 25 operations in the scene file with exact fractions, for B7 in Lovelace's numbering
(B8 today), with operation 4 the right way round. The file checks with `assert`s that the run gives -1/30, that the
printed operation 4 gives a wrong answer, that the four terms are -7/18, 2/3, -7/15 and 2/9, and that written out in
full the work takes 14, 25 and 36 operations for B3, B5 and B7 (eleven more each time). The next number, B9 = 5/66, is
computed too (for the try-it).

## Narration

1. Science Stories. Ada Lovelace's Note G.
2. In the summer of 1843, a twenty-seven-year-old mathematician, Ada Lovelace, finished the last of a set of notes.
3. It included a table: twenty-five numbered steps, for a machine that did not exist.
4. The steps told it how to work out a famously awkward set of numbers, the Bernoulli numbers.
5. Her puzzle: how do you tell a machine to do something hard, when all it can do is add, subtract, multiply and divide?
6. Ten years earlier, at seventeen, she had met the inventor Charles Babbage.
7. Babbage then designed something far bolder, the Analytical Engine.
8. It had a store, columns of number wheels that held values, and a mill that did the arithmetic.
9. It would be told what to do by punched cards, borrowed from the Jacquard loom that wove patterns into cloth.
10. In 1842, the Italian engineer Luigi Menabrea described the engine in French. Lovelace translated his paper, and added notes about three times as long.
11. The engine, she wrote, weaves algebraical patterns, just as the Jacquard loom weaves flowers and leaves.
12. Note G picks one hard job, the next Bernoulli number. Each one is built from all the ones before it.
13. The obvious way is to write out every operation, one card each. But each new number needs eleven more operations, so the pile keeps growing.
14. Here is the start of her table, for B seven. The store begins with one, two, and n equal to four.
15. Step one multiplies two by n. Steps two and three make seven and nine.
16. Step four divides them: seven ninths. In the printed table, this division is written upside down, a slip that modern readers have spotted.
17. Steps five and six halve it and make it negative: the first term of a sum.
18. Then comes her key idea. Steps thirteen to twenty-three build the next term of the sum, and then the very same steps build the term after that.
19. She called a repeating group of operations a cycle. For B seven, it runs twice. For each Bernoulli number after that, one more time.
20. Today we call that a loop: the same cards, used again. The pile stops growing.
21. We ran her steps, with that one division put right. Out comes minus one thirtieth, exactly the right answer.
22. How much of this was hers? Babbage wrote that he offered to work out the Bernoulli numbers himself, and that she sent his working back, having found a grave mistake.
23. Historians still argue over who did what. Recent studies of her letters find a capable mathematician, and the notes a close collaboration.
24. Babbage had written simpler programs years before, but never published them. Hers was the first to be published, and it's often called the first computer program.
25. But her boldest idea wasn't the table. The engine's numbers could stand for other things, she wrote, and it might even compose music.
26. She also warned that the engine has no pretensions to originate anything. It can do whatever we know how to order it to perform.
27. In 1950, Alan Turing took up that warning and argued with it, in a famous paper on whether machines can think. The argument is still going.
28. [pause] Ada Lovelace died in November 1852. She was only thirty-six.
29. The engine she wrote for was never built. But every loop in every program works the way her table did: the same steps, again, until the job is done.
30. Try it yourself. Write Note G in Python: one variable for each column of the store, and one line for each of her steps.
31. Put steps thirteen to twenty-three in a loop, fix step four, and check that you get minus one thirtieth. Then ask it for the next one.
32. A machine that was never built, and a program that still runs.

## Short

1. In 1843, Ada Lovelace wrote twenty-five steps for a machine that did not exist. It was never built.
2. The machine could only add, subtract, multiply and divide. The job: the Bernoulli numbers, each one built from all the ones before.
3. Write out every step on its own card, and the pile grows with every new number.
4. Lovelace found a way to make it stop growing.
5. What was it? And why do historians still argue about who did the mathematics?
6. The full story is on the channel.

## On-screen quotations (verbatim)

- "the Analytical Engine weaves algebraical patterns just as the Jacquard-loom weaves flowers and leaves." (Note A, 1843)
- "every unit added to n … entails an additional repetition of operations (13 … 23)" (Note G, 1843; shortened with ellipses)
- "the engine might compose elaborate and scientific pieces of music of any degree of complexity or extent." (Note A)
- "The Analytical Engine has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform." (Note G)
- "… that relating to the numbers of Bernouilli, which I had offered to do to save Lady Lovelace the trouble. This she sent back to me for an amendment, having detected a grave mistake …" (Babbage, Passages from the Life of a Philosopher, 1864; his spelling)
- "about three times the length of the original memoir" (Babbage, 1864)

## Fact checks

- Born 10 December 1815; died 27 November 1852, of cancer, aged 36 (MacTutor; AMS Notices). MacTutor's text says
  "only 37", which does not fit its own dates; the video follows the dates (36).
- Met Charles Babbage at a party on 5 June 1833 (MacTutor); she was 17 by her birth date.
- Menabrea's paper: French, Bibliothèque Universelle de Genève, October 1842 (Babbage 1864; York edition). Her
  translation with notes A to G, signed A.A.L., in Taylor's Scientific Memoirs vol. 3, 1843, pp. 666-731; published
  August 1843 (Wikipedia). She was 27 then. Notes "about three times the length" (Babbage); AMS counts 41 pages of
  notes against a 25-page translation, "more than double", so the narration says "about".
- Menabrea is called an engineer: he was an Italian military engineer (later prime minister of Italy); not said.
- Store and mill; operation and variable cards; cards from the Jacquard loom (Babbage 1864; MacTutor). Never built
  (AMS; Wikipedia).
- Note G: 25 operation cards for n > 2 (York, verbatim). It computes B7 in her numbering, the eighth Bernoulli number,
  B8 = -1/30 today (Wikipedia; our run). Her diagram leaves the signs of the B's aside (York: "we are not considering
  the signs of any of the B's"); the on-screen note says so.
- The cycle: "every unit added to n in B2n-1, entails an additional repetition of operations (13 … 23)"; for B7 the
  cycle expression is (1…7), (8…12), 2(13…23), (24, 25) = 36 operations (York). Operation 24 transfers V13 to V24, 25
  adds one to V3 for the next number (York). Her phrase "a cycle of a cycle" is in Note G (York) but was cut from the
  narration for length.
- The bug: operation 4's division is printed the wrong way round (V5 ÷ V4 instead of V4 ÷ V5) (Wikipedia, Note G;
  Sinclair Target's reimplementation). Our run checks that the printed version gives a wrong value.
- Babbage's own account of the Bernoulli working and the "grave mistake" (Babbage 1864, p. 136, verbatim).
- Authorship debate: Bromley (1990): "no evidence that Ada ever prepared a program"; Hollings, Martin and Rice, from
  her correspondence (with De Morgan), refute Stein's low view of her mathematics; Misa (2016) calls the Notes "a
  product of an intense intellectual collaboration" (all via AMS Notices 2024). Babbage's sample programs of
  1837-1840 were never published and substantially simpler (Wikipedia, citing Bromley). "Often called the first
  computer program" (MacTutor: "what many consider"; AMS: "gone down in history as").
- Turing's 1950 paper challenged her view (AMS Notices). The section title "Lady Lovelace's Objection" in Turing's
  "Computing Machinery and Intelligence" (1950) was not checked against a source in this run, so it is not used.

## Sources

- A. A. L. (Ada Lovelace), Sketch of the Analytical Engine invented by Charles Babbage, by L. F. Menabrea, with notes
  by the translator, Scientific Memoirs 3 (1843), 666-731: https://www.yorku.ca/pclassic/Lovelace/lovelace.htm
- C. Babbage, Passages from the Life of a Philosopher (1864), ch. VIII and p. 136:
  https://gutenberg.org/cache/epub/57532/pg57532-images.html
- MacTutor History of Mathematics, Augusta Ada Byron King, Countess of Lovelace:
  https://mathshistory.st-andrews.ac.uk/Biographies/Lovelace/
- "An Enchantress of Number? Reassessing the Mathematical Reputation of Ada Lovelace", Notices of the AMS (March 2024):
  https://www.ams.org/journals/notices/202403/noti2890/noti2890.html
- Wikipedia, Note G: https://en.wikipedia.org/wiki/Note_G
- S. Target, Note G in C (reimplementation, with the operation 4 note):
  https://gist.github.com/sinclairtarget/ad18ac65d277e453da5f479d6ccfc20e
- A. Rogers, Ada Lovelace and the Bernoulli numbers (reimplementation in Julia):
  https://www.cs.ox.ac.uk/people/alex.rogers/2020/01/20/bernoulli.html
- J. Gleick, The Information (2011), credited on the title card; not consulted directly.

## Try it yourself (in full)

```python
from fractions import Fraction as F

def note_g(n, B):                       # B = [B1, B3, B5, ...] already known
    V = [F(0)] * 25
    V[1], V[2], V[3] = F(1), F(2), F(n)
    V[4] = V[5] = V[6] = V[2] * V[3]    # 1
    V[4] = V[4] - V[1]                  # 2
    V[5] = V[5] + V[1]                  # 3
    V[11] = V[4] / V[5]                 # 4 (printed the other way round)
    V[11] = V[11] / V[2]                # 5
    V[13] = V[13] - V[11]               # 6
    V[10] = V[3] - V[1]                 # 7
    V[7] = V[2] + V[7]                  # 8
    V[11] = V[6] / V[7]                 # 9
    V[12] = B[0] * V[11]                # 10
    V[13] = V[12] + V[13]               # 11
    V[10] = V[10] - V[1]                # 12
    for b in B[1:n - 1]:                # the cycle, 13 to 23
        V[6] = V[6] - V[1]; V[7] = V[1] + V[7]; V[8] = V[6] / V[7]; V[11] = V[8] * V[11]
        V[6] = V[6] - V[1]; V[7] = V[1] + V[7]; V[9] = V[6] / V[7]; V[11] = V[9] * V[11]
        V[12] = b * V[11]; V[13] = V[12] + V[13]; V[10] = V[10] - V[1]
    return -V[13]                       # 24 (with the sign)

B = [F(1, 6), F(-1, 30), F(1, 42)]
print(note_g(4, B))                     # -1/30
B.append(note_g(4, B)); print(note_g(5, B))   # 5/66, the next one
```
