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
35. Third, why that shape? Picture a rod of water running down the middle. The pressure pushes on its end. The water around it drags on its side.
36. For the rod to move steadily, the drag must balance the push. The end's area grows with the radius squared, but the side grows only with the radius.
37. So the drag on each bit of side must grow in step with the radius. The further out you go, the more steeply the speed must change.
38. Speed zero at the wall, changing more and more steeply as you go out from the middle. That is exactly a parabola.
39. Now make the tube twice as wide. The wall is twice as far from the centre, and the speed keeps building over that whole distance, twice as steeply by the end.
40. So the water in the middle runs four times as fast.
41. And the opening has four times the area.
42. Four times as fast, through four times the area. Sixteen times the flow.
43. Halve the width, and it is a quarter of the speed through a quarter of the area. One sixteenth.
44. The full calculation came in 1860, when Eduard Hagenbach and Franz Neumann each derived the law from the equations of fluid flow. It was Hagenbach who named it after Poiseuille.
45. In their calculation, the constant comes from how sticky the liquid is. Its viscosity. And the old unit of viscosity, the poise, is named after him.
46. Now back to blood. Your body leans on this law every second.
47. The smallest arteries, the arterioles, are wrapped in muscle. They are where the circulation meets the greatest share of its resistance.
48. By the fourth power, a small squeeze goes a long way. By this law, narrow a vessel by about a sixth, and the flow falls by half.
49. So by tightening and relaxing those tiny muscles, the body sends more blood to where it is needed, and less to where it is not.
50. Real blood is not water, though. Vessels stretch, the flow pulses with each heartbeat, and blood is full of cells. So here, Poiseuille's law is a guide, not an exact rule.
51. Try it yourself. Water rushes through a drinking straw far too fast for Poiseuille's law to hold. So use something thick and slow, like clear liquid hand soap.
52. Take a wide drinking straw and a thin coffee stirrer, about half as wide, and cut them to the same length.
53. Dip each one in the soap, put a finger over the top, and lift it out full. Hold it upright over a cup, and lift your finger.
54. Time how long each one takes to empty.
55. In each tube, the soap pushes itself through by its own weight. By our reasoning, half the width means a quarter of the speed. So the thin one should take about four times as long.
56. And a quarter of the area, at a quarter of the speed, is one sixteenth of the flow.
57. Expect rough numbers. Soap clings to the ends, and straws are not perfect tubes. But the difference should be easy to see.
58. Poiseuille set out to measure the force of the heart. He found his law by stepping away from blood altogether, and timing water through tubes as thin as a hair.
59. And that law is at work in every one of us.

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
- Olivier Darrigol, Worlds of Flow (2005): credited for the story; not consulted directly.
- Not reached tonight: Sutera and Skalak, "The history of Poiseuille's law", Annual Review of Fluid Mechanics 25 (1993)
  (fetch refused); Wikipedia, "Hagen-Poiseuille equation" (fetch refused).
