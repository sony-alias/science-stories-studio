# I048 Lorenz's Coffee Break

Working title in Ideas: *Lorenz's Coffee Break* (kept).
Book: James Gleick, *Chaos: Making a New Science* (1987), credited for the story; not consulted directly in this
run. Facts were checked against the pages listed below.
Format: one plate, narration as below. Field: Complexity and systems. The Idea has a *Try it yourself*, so the
video ends with one (code the Lorenz equations and nudge the starting point).

## Narration

1. Science Stories. Lorenz's coffee break.
2. Winter, 1961. Edward Lorenz, a meteorologist at M.I.T., is running a weather model on a computer.
3. The machine is a Royal McBee, slow by today's standards. His weather is just twelve numbers, stepped forward by a set of equations.
4. Line after line, the computer prints the numbers out, and the weather rises and falls.
5. One day he wants to see a run again, for longer. To save time, he starts it from the middle, typing in numbers from the printout.
6. Then he walks down the hall for a cup of coffee.
7. About an hour later he comes back, and finds a different forecast.
8. The new run starts on top of the old one. Then it drifts. Within a few simulated months, all resemblance is gone.
9. The obvious answer: the machine is faulty. Lorenz at first suspected a bad vacuum tube.
10. But nothing had failed. The difference was in the numbers he typed.
11. The memory kept six decimal places: zero point five oh six one two seven. The printout showed three: zero point five oh six.
12. He had changed one number by about one part in four thousand. And that tiny change had grown until it was as big as the weather itself.
13. In 1963 he published a smaller system, just three numbers, simplified from Barry Saltzman's model of a fluid heated from below.
14. X measures how fast the fluid rolls. Y and Z measure how its temperature is spread out.
15. Follow one state, and it loops around two wings, never settling and never repeating exactly.
16. Now start two states that differ only in the fourth decimal place, just like Lorenz's rounding.
17. For a while they travel together. Then the gap grows, roughly doubling again and again, until they are on different wings.
18. Each step follows exact rules. There is no randomness at all. Yet tiny errors grow, so the far future cannot be forecast.
19. This is sensitive dependence on initial conditions.
20. In his 1963 paper, Lorenz concluded that, because observations are never perfect, precise very long-range forecasting would seem to be nonexistent.
21. The paper was ignored at first. In its first ten years, it was cited only three times outside meteorology.
22. In 1972, a talk he gave carried a title suggested by Philip Merilees: does the flap of a butterfly's wings in Brazil set off a tornado in Texas?
23. Earlier, Lorenz had used a seagull. The butterfly stuck.
24. Lorenz went on to estimate a limit for detailed weather forecasts: around two weeks, perhaps three.
25. So forecasters changed their question. Since 1992, the European weather centre has run ensembles: many forecasts, each started slightly differently. In 2017 it ran fifty-one.
26. When the forecasts agree, confidence is high. When they spread apart, the future is uncertain.
27. Try it yourself. Write the three equations in Python, with sigma ten, r twenty-eight and b eight-thirds.
28. Step them forward in tiny time steps, and plot x against z. The butterfly will draw itself.
29. Then run it again with x changed by one part in a million, and plot the distance between the two runs. When do they part?
30. A rounded number, a cup of coffee, and the discovery that exact rules do not mean a predictable future.

## On-screen facts and where they come from

| Claim | Source |
|---|---|
| Winter of 1961; Lorenz a meteorology professor at MIT | APS News (Jan 2003) "winter of 1961"; Technology Review (2011); Science News (2013); Britannica |
| Computer: Royal McBee (LGP-30), "extremely slow and crude by today's standards" | APS News; LGP-30 named in the 1963 paper, p. 133 |
| Weather model of 12 variables / 12 differential equations | APS News; Technology Review |
| Restarted mid-run from printout values; memory held .506127, printout showed .506 | APS News; Technology Review; Britannica; Science News |
| Went for a cup of coffee, came back an hour later | APS News (hour); Technology Review (coffee) |
| Resemblance gone within a few simulated months ("over two months" in TR) | APS News; Technology Review |
| First suspected a bad vacuum tube; no malfunction | APS News |
| 1963 paper "Deterministic Nonperiodic Flow", J. Atmos. Sci. 20, from p. 130; three variables simplified from Saltzman (1962) convection; σ = 10, b = 8/3, r = 28; LGP-30 | the paper (scispace PDF), pp. 130–136 |
| "precise very-long-range forecasting would seem to be nonexistent" | Science News, quoting the 1963 paper |
| Cited only three times outside meteorology in the following decade | Technology Review; Science News |
| 1972 AAAS talk "Predictability: Does the Flap of a Butterfly's Wings in Brazil Set Off a Tornado in Texas?", title by Philip Merilees (29 Dec 1972, Washington) | Technology Review; Britannica; Science News |
| Seagull used earlier | Science News; Technology Review |
| Limit for detailed forecasts: two weeks (TR, 1965 conclusion) to about three weeks (SN, by 1969) | Technology Review; Science News — given as "around two weeks, perhaps three" |
| ECMWF ensembles since 1992; 51 forecasts, 50 with slightly perturbed initial conditions (2017 fact sheet) | ECMWF fact sheet (2017) |
| Lorenz 1917–2008 | Technology Review |

Computed and asserted at render time (top of the episode file): the attractor and all trajectories are integrated
with RK4 (dt = 0.005) from the 1963 equations with σ = 10, r = 28, b = 8/3; 0.000127 / 0.506127 ≈ 1 part in 4,000;
the rerun from a state rounded to three decimals departs from the original; the two-state gap grows exponentially
(fitted rate between 0.6 and 1.1 per time unit, i.e. doubling roughly every 0.6 to 1.2 units).

Illustrative, and labelled so on screen: the "two forecasts" chart uses one variable of the 1963 three-variable
system, not Lorenz's 1961 twelve-variable model, and its time axis is in model units; the ensemble picture is 51
copies of the three-variable system, not ECMWF's model; the silhouette is stylised, not a likeness; the printout
numbers other than .506127 / .506 are invented for the picture.

Kept out or hedged: Lorenz's exact words at the moment of discovery (no source quotes them); the exact forecast
limit (sources give two weeks and three weeks, so both are said); whether the twelve-variable printout showed
exactly the value .506127 for a particular variable (sources say "one variable" or give it as an example).

## Sources

- https://aps.org/publications/apsnews/200301/history.cfm
- https://www.technologyreview.com/2011/02/22/196987/when-the-butterfly-effect-took-flight/
- https://www.sciencenews.org/article/born-half-century-ago-chaos-theory-languished-years
- https://britannica.com/science/butterfly-effect
- https://scispace.com/pdf/deterministic-nonperiodic-flow-1k20vjsax3.pdf (E. N. Lorenz, Deterministic Nonperiodic Flow, J. Atmos. Sci. 20, 1963)
- https://www.ecmwf.int/en/about/media-centre/focus/2017/fact-sheet-ensemble-weather-forecasting
- J. Gleick, *Chaos: Making a New Science* (1987), credited for the story; not consulted directly
