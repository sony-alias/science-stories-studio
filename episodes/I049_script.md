# I049 Feigenbaum's Number

Working title in Ideas: *Feigenbaum's Number* (kept).
Book: James Gleick, *Chaos: Making a New Science* (1987), credited for the story; not consulted directly in this
run. Facts were checked against the pages listed below.
Format: one plate. Field: Complexity and systems. The Idea has a *Try it yourself* (iterate the logistic map in a
spreadsheet), so the video ends with one.

## Narration

1. Science Stories. Feigenbaum's number.
2. Los Alamos, August 1975. Mitchell Feigenbaum, a young physicist in the theory division, has a new toy: an HP-65 programmable calculator.
3. He is playing with one of the simplest rules in mathematics. Take a number between zero and one. Multiply it by r, and by one minus itself. Then do it again, and again.
4. This is the logistic map. Ecologists had used it as a toy model of a population that grows, then runs short of food.
5. Turn the knob r up slowly, and watch where the numbers end up.
6. Below three, they settle on a single value.
7. Above three, they cannot settle. They flip between two values. The cycle has doubled.
8. Turn r a little more, and two becomes four. Then eight, then sixteen. Past about three point five seven, the pattern can stop repeating altogether. This is chaos.
9. Feigenbaum wanted to know exactly where each doubling happens. But the calculator was slow. Each new value took longer, until it took about half a minute.
10. So, while he waited, he stared at the values he already had. And he noticed a pattern.
11. The doublings come closer and closer together. Each gap is smaller than the one before by almost the same factor.
12. Four point seven five. Four point six six. Four point six six eight. The factor was settling on a number: about four point six six nine.
13. The obvious answer: this is a quirk of one particular parabola. A different rule should give a different number.
14. So, in October, he tried a different rule, built from the sine function instead.
15. The doublings landed in different places. But the gaps shrank by the same factor: four point six six nine.
16. Feigenbaum later wrote that he called his parents that evening, to tell them he had discovered something truly remarkable.
17. On a bigger computer at Los Alamos, he pinned the number down: four point six six nine two zero one six, and on.
18. It is now called Feigenbaum's constant, delta. Almost any rule with a single smooth hump, doubling its way into chaos, shares it.
19. Why? Zoom into the cascade, and each stage looks like a shrunken copy of the stage before. The details of the rule are forgotten. Only the hump matters.
20. The journals were not convinced. His first paper was held by referees for six months, then rejected. It finally appeared in 1978, in the Journal of Statistical Physics.
21. Then came the real test. In 1979, Albert Libchaber heated liquid helium from below, in a tiny cell, and watched its convection rolls wobble.
22. As the heating rose, the period of the wobble doubled, and doubled again, just as Feigenbaum's theory predicted.
23. In 1986, the two men shared the Wolf Prize in Physics.
24. Why does it matter? Because it shows that very different systems can follow the same timetable on the way to chaos. Measure two doublings, and you can estimate where the next ones will land.
25. Try it yourself. In a spreadsheet, put zero point five in the first cell. In the cell below, multiply r by the cell above, and by one minus it. Fill it down two hundred cells.
26. Try r of two point eight, three point two, three point five, and three point five six. Count the values the column settles into: one, two, four, eight.
27. Then try three point nine, and watch the pattern vanish.
28. A slow calculator, a patient physicist, and a number shared by almost every one-humped road to chaos.

## Short (0:43, vertical, `FeigenbaumShort`)

1. In 1975, Mitchell Feigenbaum found a number hiding inside chaos, with a slow pocket calculator.
2. Take x, multiply by r, and by one minus x. Then repeat.
3. Turn r up, and the numbers settle on one value. Then they flip between two. Then four. Then eight. Then sixteen. Then chaos.
4. His calculator was so slow that he stared at where each doubling happened.
5. The gaps between them shrink by the same factor every time: about four point six six nine.
6. Then he tried a completely different rule. The same number came back.
7. Why would two different rules share one number? The full story is on the channel.

Every line is drawn from the checked narration above; the Short adds no new facts.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Feigenbaum born 19 Dec 1944, Philadelphia; died 30 June 2019, New York City | Physics Today obituary (2019); MacTutor; Inference (Campbell, 2020) |
| Hired in 1974 to the Theoretical (T) Division at Los Alamos; left for Cornell in 1982 | Physics Today; Inference; MacTutor |
| HP-65 programmable calculator | Physics Today; Inference; MacTutor; Wolfram (2019) |
| First found 4.669 in August 1975 | MacTutor; Wolfram ("Back at Los Alamos in August") |
| Logistic map x → r x (1 − x) | Wolfram; Inference; MacTutor |
| Slowness made him examine the doubling values; they converge geometrically at rate δ | Physics Today; Inference; MacTutor ("calculated so slowly that he could see the intermediate steps") |
| About 30 seconds per value at the later stages | Wolfram ("by n = 5 it was taking 30 seconds") — said as "about half a minute" |
| Tried a sine-based map in early October 1975; same δ to about three digits | Wolfram; MacTutor (October 1975, "a large class of period doubling mappings") |
| Called his parents that evening: "something truly remarkable" | MacTutor, quoting Feigenbaum's 1995 article; paraphrased, only the last three words quoted |
| Computed δ to more digits on a CDC computer at Los Alamos | Wolfram (11 digits, CDC 6000 series) |
| δ = 4.6692016... | Physics Today; Inference; MacTutor |
| First paper refereed for six months and rejected; published 1978 | MacTutor; Wolfram (J. Stat. Phys., 1978) |
| "Quantitative Universality for a Class of Nonlinear Transformations", J. Stat. Phys. 19 (1978) | INSPIRE-HEP record |
| May's 1976 review on the logistic map in ecology | Wolfram; MacTutor — narrated as "Ecologists had used it as a toy model" |
| Libchaber's liquid-helium convection experiments confirmed the prediction, 1979 (with Jean Maurer) | Physics Today; Inference |
| Shared the 1986 Wolf Prize in Physics with Libchaber | Physics Today; Inference |

Computed and asserted at render time (top of the episode file): the period-doubling parameters of the logistic map
(3, 3.449490, 3.544090, 3.564407, 3.568759, 3.569692) and their gap ratios (4.751, 4.656, 4.668, 4.669); the
same for r·sin(πx) (gap ratios 4.47, 4.63, 4.66, 4.67, approaching the same number); the bifurcation diagrams; the
spreadsheet recipe (200 cells from 0.5 settle into 1, 2, 4, 8 values for r = 2.8, 3.2, 3.5, 3.56, and no repeat for
3.9).

Illustrative, and labelled so on screen: the silhouette is stylised, not a likeness; the convection cell and its
wobble are a sketch, not Libchaber's data; the sine map drawn is r·sin(πx) (Wolfram reports Feigenbaum's first test
as a map built from sin x; the exact form he typed is not shown as his).

Kept out or hedged: the date and words of the phone call beyond MacTutor's quotation; the precision Libchaber
measured for δ (sources say only that the prediction was confirmed); independent discoverers (Coullet and Tresser,
Grossmann and Thomae) were not checked against a source in this run, so they are not named; the second constant
α ≈ 2.5029 is left out (only a summary source).

## Sources

- https://physicstoday.aip.org/obituaries/mitchell-jay-feigenbaum
- https://mathshistory.st-andrews.ac.uk/Biographies/Feigenbaum/
- https://writings.stephenwolfram.com/2019/07/mitchell-feigenbaum-1944-2019-4-66920160910299067185320382/
- https://inference-review.com/article/a-remembrance
- https://inspirehep.net/literature/5488 (M. J. Feigenbaum, Quantitative Universality for a Class of Nonlinear Transformations, J. Stat. Phys. 19, 1978)
- https://people.math.harvard.edu/~knill/teaching/summer2019/exhibits/feigenbaum/index.html
- J. Gleick, *Chaos: Making a New Science* (1987), credited for the story; not consulted directly
