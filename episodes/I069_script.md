# I069 Blood in the Veins: Poiseuille's Fourth Power

Story after Olivier Darrigol, *Worlds of Flow: A History of Hydrodynamics from the Bernoullis to Prandtl* (2005) (the
book was not consulted directly tonight; every fact below is checked against the sources listed at the end).
Scene file: `episodes/I069_poiseuille_flow.py` (scenes `PoiseuilleFlow`, `PoiseuilleShort`, `PoiseuilleThumb`).

The mercury gauge, the capillary rig, the arteriole and the straws are schematics. Every velocity profile on screen is
drawn from u(r) = u_max (1 - r^2/R^2); every ratio (x2, x1/2, x16, 1/16, radius 84% -> flow 50%, the 4x slower soap
straw) is computed from Q = pi P D^4 / (128 mu L) and checked with `assert`s in the scene file.

## Narration

1. Science Stories. Poiseuille's Fourth Power.
2. Paris, 1828. A young scientist named Jean Poiseuille wants to measure something no one can see. The force of the heart.
3. He had trained in physics and mathematics, but what fascinated him was the body, and how the heart drives the blood around it.
4. To find out, he connected an artery of an animal, a horse or a dog, to a U-shaped glass tube with mercury in it.
5. Earlier experimenters had let blood climb a long open tube. Mercury is more than thirteen times as heavy as water, so a short tube was enough.
6. He also filled the connection with a salt, potassium carbonate, to stop the blood from clotting.
7. Now the pressure in the artery could be read off the mercury. It jumped with every heartbeat, and it rose and fell as the animal breathed.
8. This was his doctoral thesis, in 1828. But it left him with a bigger question.
9. From the heart, blood flows into narrower and narrower vessels, until it reaches the finest of all, thinner than a hair.
10. What does it take to push a liquid through a tube that thin?
11. No one had a reliable answer. Earlier experiments had used wider pipes, where the flow turned turbulent, and the results were hard to read.
12. Here is the puzzle in its simplest form. Take a tube, and make it half as wide. Push with the same pressure. How much water comes through now?
13. Half as much seems natural. Or perhaps a quarter, since the opening has a quarter of the area. Keep your guess in mind.
14. Poiseuille could not use blood here. It clots. So for these experiments he used pure water instead.
15. He used glass tubes so fine that the thinnest were only three hundredths of a millimetre across. About as thin as a human hair.
16. He pushed the water through with compressed air, read the pressure on a mercury gauge, and measured how much water came out in a set time.
17. He also had to watch the temperature, because warm water flows faster than cold. He tested it from freezing up to forty-five degrees.
18. Then he changed one thing at a time.
19. Double the pressure, and twice as much water came through.
20. Make the tube twice as long, and only half as much came through.
21. Then he changed the width. And here the numbers grew astonishingly fast.
22. Make the tube twice as wide, and sixteen times as much water came through.
23. Sixteen is two, multiplied by itself four times. The flow grows with the fourth power of the width.
24. So back to our half-width tube. Not half the water. Not a quarter. One sixteenth.
25. Poiseuille wrote it as a law. The flow equals a constant, times the pressure, times the diameter to the fourth power, divided by the length.
26. He reported it to the Paris Academy of Sciences in 1840 and 1841. The Academy's reviewers asked him for more tests, with ether and with mercury.
27. Ether obeyed the same law as water. Mercury did not.
28. He was not quite alone. In 1839, the German engineer Gotthilf Hagen had found the same law, with brass pipes a few millimetres wide.
29. Poiseuille's papers show no sign that he knew. Today it is often called the Hagen-Poiseuille law.
30. But both men had found it by measuring, not by reasoning. Neither could say why the fourth power.
31. To find out why, let's work it out ourselves, from the beginning.
32. First, water touching the glass does not slide along it. It clings. At the wall, its speed is zero.
33. Second, water is slightly sticky inside too. Each thin layer drags on its neighbour, so the layers near the wall hold back the ones further in.
34. So the water moves fastest along the centre line, and slower and slower towards the wall. Drawn out, the speeds make a curve called a parabola.
35. Now the third step. Why do the speeds follow that particular curve, and not some other one?
36. Think of the water as thin sleeves, one inside the other, like the tubes of a telescope. Each sleeve slides along inside the one around it.
37. Pick out the core of water inside one of these sleeves, and ask what keeps it moving at a steady speed.
38. The pressure pushes on its flat end, the circle you would see if you cut straight across it. The bigger that circle, the bigger the push.
39. Holding it back is the rubbing of the sleeve around it, all along its side.
40. Now take a core twice as wide. Its end circle has four times the area, so the push is four times as big.
41. But the distance around its side is only twice as long. So to hold back four times the push with only twice the side, each bit of the side must rub twice as hard.
42. So the further a sleeve is from the centre, the harder it is rubbed. And in a sticky liquid, rubbing harder means sliding faster. Each sleeve slips past its neighbour faster the further out it is.
43. Now add up the slips, starting from zero at the wall. Big slips near the wall, tiny ones near the middle. Together they make exactly this curve. A parabola.
44. Now make the whole tube twice as wide. There are twice as many sleeves between the wall and the centre, and at matching places each one slips twice as fast.
45. So the water in the middle runs four times as fast.
46. And the opening has four times the area.
47. Four times as fast, through four times the area. Sixteen times the flow.
48. Halve the width, and it is a quarter of the speed through a quarter of the area. One sixteenth.
49. The full calculation came in 1860, when Eduard Hagenbach and Franz Neumann each derived the law from the equations of fluid flow. It was Hagenbach who named it after Poiseuille.
50. In their calculation, the constant comes from how sticky the liquid is. Its viscosity. And the old unit of viscosity, the poise, is named after him.
51. Now back to blood. Your body leans on this law every second.
52. The smallest arteries, the arterioles, are wrapped in muscle. They are where the circulation meets the greatest share of its resistance.
53. By the fourth power, a small squeeze goes a long way. By this law, narrow a vessel by about a sixth, and the flow falls by half.
54. So by tightening and relaxing those tiny muscles, the body sends more blood to where it is needed, and less to where it is not.
55. Real blood is not water, though.
56. Real vessels stretch a little with every heartbeat.
57. The flow does not run steadily. It pulses.
58. And blood is not a simple liquid. It is crowded with cells.
59. So for blood, Poiseuille's law is a guide, not an exact rule.
60. Try it yourself. Water rushes through a drinking straw far too fast for Poiseuille's law to hold. So use something thick and slow, like clear liquid hand soap.
61. Take a wide drinking straw and a thin coffee stirrer, about half as wide, and cut them to the same length.
62. Dip each one in the soap, put a finger over the top, and lift it out full. Hold it upright over a cup, and lift your finger.
63. Time how long each one takes to empty.
64. In each tube, the soap pushes itself through by its own weight. By our reasoning, half the width means a quarter of the speed. So the thin one should take about four times as long.
65. And a quarter of the area, at a quarter of the speed, is one sixteenth of the flow.
66. Expect rough numbers. Soap clings to the ends, and straws are not perfect tubes. But the difference should be easy to see.
67. Poiseuille set out to measure the force of the heart. He found his law by stepping away from blood altogether, and timing water through tubes as thin as a hair.
68. And the rule he found reaches far beyond our bodies.
69. In hospitals, it tells doctors how fast fluid will drip through an IV line, and how much a wider tube helps.
70. Rocket engineers, sizing the tiny holes that spray propellant into an engine, had to learn when the flow through them stays smooth, like Poiseuille's, and when it breaks up.
71. Computer chips can be cooled by water pumped through tiny channels, where the flow stays smooth, just as in his tubes.
72. And people who write software to simulate flowing fluids still test it on Poiseuille's flow, because its exact answer is known.
73. Wherever a liquid creeps smoothly through a narrow tube, the fourth power is in charge.
74. And that law is at work in every one of us.

## Short

1. In 1828, Jean Poiseuille measured the force of the heart with a tube of mercury.
2. Then he wondered how blood gets through vessels finer than a hair.
3. So he timed water flowing through glass tubes about as thin as a hair.
4. Here is the puzzle. Make a tube half as wide, and push just as hard. How much less water comes through?
5. Half as much? A quarter, because the opening is a quarter of the size?
6. Poiseuille's answer was far smaller than either. And the reason hides in how water moves inside the tube.
7. So how much less? And why?
8. The full story is on the channel.

## Decisions

- **v2, owner's review on 2026-12-10 (in the run's session):** "Third, why that shape?" (about 4:09) sounded odd, so it
  became "Now the third step. Why do the speeds follow that particular curve...". The rod-of-water explanation was
  unclear, so it was rebuilt: the water as nested sleeves (a telescope); a dye line that bends into the curve; one core
  pushed on its end and rubbed on its side; a core twice as wide has 4x the end area but only 2x the side, so each bit
  of side must rub twice as hard; in a sticky liquid rubbing harder means slipping faster, so slips grow with distance
  from the centre; adding them from the wall gives the parabola; twice the tube = twice as many sleeves, each slipping
  twice as fast at matching places = 4x the centre speed. The hurried caveat line is now four short lines with pauses.
  A new ending, at the owner's request, says where the rule reaches beyond biology, using only links found in sources:
  IV drip rates (Wikipedia, Hagen-Poiseuille equation); rocket-injector holes, where engineers measured when the flow
  stays laminar (Riebling and Powell, JPL, 1969: "laminar-like flow ... feasible only at Reynolds numbers of 400 or
  below"); chip cooling in laminar microchannels (Phillips, Lincoln Laboratory Journal, 1988); Poiseuille flow as a
  standard benchmark for fluid-simulation code (Bacza, Tomczak and Matyka, arXiv 2312.14742). The video does not claim
  that rocket engines as a whole run on Poiseuille's law. Three thumbnail options added (PoiseuilleThumbA/B/C).

- **The "why" is built from first principles,** in three steps (no slip at the wall; each layer drags its neighbour;
  a force balance on a central rod of water, push on its end ~ r^2 against drag on its side ~ r, so the drag per unit
  side grows ~ r and the profile is a parabola). Then: twice the width -> centre speed x4 and area x4 -> flow x16. This
  is the standard derivation in words; it is not attributed to Poiseuille, who found the law by measurement.
- **Try it yourself changed** from the Idea's "time water through tubes of different widths from a syringe". Worked
  numbers show why: water draining by gravity through a 6 mm straw would move at metres per second (Reynolds number in
  the thousands, turbulent), so the D^4 law would not show; and a syringe's own narrow tip would dominate the flow.
  Instead, a straw and a stirrer about half as wide, each filled with liquid soap and left to drain under its own
  weight. For a column draining itself, both the weight and the drag grow with its height, so it falls at a steady mean
  speed rho g r^2 / (8 mu): half the width gives a quarter of the speed (about 4x as long to empty), and a quarter of the
  area at a quarter of the speed gives 1/16 of the flow. The video says to expect rough numbers.
- **Not said, because not confirmed tonight:** the often-quoted 1838 date for his first results (only Wikipedia gives
  it); a full memoir "in 1846" (one source says 1846, the DSB gives 1840-41 for the Comptes rendus papers, so the video
  says "1840 and 1841"); tube lengths; the details of his bulb and timing; Stokes's 1845 work (left out to keep one
  thread); Wiedemann (1856). Hagen is called "German engineer" (DSB: G. H. L. Hagen; Wikipedia names him in the law).
- **"Doctoral thesis, 1828":** Wikipedia says D.Sc. with the dissertation "Recherches sur la force du coeur aortique";
  the DSB says "doctor of science". The video says "doctoral thesis", not "medical degree".
- "Thinnest only three hundredths of a millimetre": the DSB gives diameters from 0.03 mm to 0.14 mm. "About as thin as
  a human hair" is a comparison (hair is roughly a few hundredths to about a tenth of a millimetre), not a claim about
  his tubes.
- "Mercury is more than thirteen times as heavy as water" (13.6, standard).
- Arterioles: "the greatest share of its resistance" (StatPearls: "the arterioles occupy the greatest vascular
  resistance"). "Narrow by about a sixth, flow falls by half" is the law applied (0.84^4 = 0.498), labelled "by this
  law"; the following line says real blood departs from it (vessels stretch, pulsatile flow, cells).
- The constant: Q = pi P D^4 / (128 mu L), so k = pi / (128 mu); the narration says the constant "comes from" the
  viscosity.

## Fact checks

- Jean Leonard Marie Poiseuille, born 22 April 1797 in Paris, died 26 December 1869 in Paris; Ecole Polytechnique
  1815-16, "trained in physics and mathematics" (Wikipedia; DSB via Encyclopedia.com; Arizona).
- 1828 dissertation, "Recherches sur la force du coeur aortique"; he "invented the U-tube mercury manometer (or
  hemodynamometer) to measure arterial blood pressures in horses and dogs" (Wikipedia). "using a mercury manometer
  instead of the long tube and by filling potassium carbonate into the connection to the artery in order to prevent
  coagulation"; pressure "rises and falls on expiration and inspiration" (DSB).
- Interest in blood flow in narrow tubes / smaller vessels (Wikipedia; Arizona). Earlier experiments in larger tubes
  "were disturbed by turbulence" (DSB). Blood not used; water forced through with compressed air (Arizona; DSB:
  distilled water).
- Capillaries 0.03 mm to 0.14 mm; temperature from 0 C to 45 C; law Q = k D^4 p / L with p in mm of mercury; not
  valid below a certain length (DSB). The DSB's temperature formula has positive coefficients, so at a given pressure
  warmer water flows faster.
- Comptes rendus 11 (1840) and 12 (1841); reviewed by Arago, Piobert and Regnault, who asked for tests with ether and
  mercury; ether gave the same law, mercury "obeyed a different law" (DSB).
- Hagen, 1839, brass tubes 2.5 mm to 6 mm, "the same law"; Poiseuille and his reviewers "indicated at no point any
  knowledge of Hagen's researches" (DSB).
- Neumann and Hagenbach derived it independently in 1860; "In 1860 Jacob Eduard Hagenbach named the law after
  Poiseuille" (DSB).
- The poise, CGS unit of viscosity, named after him (Wikipedia).
- Poiseuille Q = dP pi r^4 / (8 L eta); "a small change in vessel radius will have a very large influence (4th power)";
  pressure regulated "by regulating the radii of vessels (e.g., arterioles and metarterioles)" (UMN). Arterioles carry
  the greatest resistance; vessels are elastic, unlike the rigid tube of the equation (StatPearls).

## Sources

- Dictionary of Scientific Biography, "Poiseuille, Jean Leonard Marie" (Encyclopedia.com): https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/poiseuille-jean-leonard-marie
- Wikipedia, "Jean Leonard Marie Poiseuille": https://en.wikipedia.org/wiki/Jean_L%C3%A9onard_Marie_Poiseuille
- University of Arizona, Mathematics and Biology, "Poiseuille: history": https://math.arizona.edu/~system/archives/maw1999/blood/poiseuille/history.htm
- University of Minnesota, Atlas of Human Cardiac Anatomy, "Blood flow": https://www.vhlab.umn.edu/atlas/physiology-tutorial/blood-flow.shtml
- StatPearls, vascular resistance and blood flow (article 31012): https://www.statpearls.com/point-of-care/31012
- Wikipedia, "Hagen-Poiseuille equation" (applications; history): https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation
- R. W. Riebling and W. B. Powell, "The Hydraulic Characteristics of Flow Through Miniature Slot Orifices", JPL (1969): https://ntrs.nasa.gov/api/citations/19690028312/downloads/19690028312.pdf
- R. J. Phillips, "Microchannel Heat Sinks", Lincoln Laboratory Journal 1 (1988): https://archive.ll.mit.edu/publications/journal/pdf/vol01_no1/1.1.3.microchannelheatsinks.pdf
- M. Bacza, T. Tomczak, M. Matyka, "The lattice Boltzmann method for fluid flows at relaxation time equal one: performance study", arXiv: https://arxiv.org/pdf/2312.14742
- Olivier Darrigol, Worlds of Flow (2005): credited for the story; not consulted directly.
- Not reached: Sutera and Skalak, "The history of Poiseuille's law", Annual Review of Fluid Mechanics 25 (1993)
  (fetch refused).
