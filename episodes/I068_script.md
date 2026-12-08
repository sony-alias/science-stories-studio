# I068 The Bernoulli Family Feud: a father, a son, and why running water pushes less

Story after Olivier Darrigol, *Worlds of Flow: A History of Hydrodynamics from the Bernoullis to Prandtl* (2005) (the
book was not consulted directly tonight; every fact below is checked against the sources listed at the end).
Scene file: `episodes/I068_bernoulli_feud.py` (scenes `BernoulliFeud`, `BernoulliFeudShort`, `BernoulliFeudThumb`).

The apparatus is Daniel Bernoulli's experiment as he describes it in his St Petersburg paper of 1729 (printed 1735),
drawn schematically: a box of water, a short horizontal iron pipe near its bottom, a glass tube standing on a small hole
in the middle of the pipe, and caps with openings of different sizes at the pipe's end. The level in the glass tube is
always drawn from Daniel's own formula, h = a (1 - (n/m)^2), with n/m the ratio of the opening's area to the pipe's.
His three measured drops are checked in the scene file (`assert`s): with water 115 lines deep (9 pollicares 7 lines)
and a pipe 7 lines across, openings of 2 1/5, 3 2/5 and 5 lines give a (d/D)^4 = 1.12, 6.40 and 29.9 lines; he
measured "a little more than one line", "six lines and two thirds" and 28 lines, and himself predicted "around 29" for
the last (its hole was "five lines, or somewhat less").

## Narration

1. Science Stories. The Bernoulli Family Feud.
2. In 1738, a book about moving water came out with an unusual line on its title page.
3. Daniel Bernoulli. Son of Johann.
4. Soon after, Daniel's father, Johann, published a book on the same subject. And he dated it 1732.
5. Six years before his son's.
6. Historians agree that the date was false. Johann's book really appeared after Daniel's, though the sources disagree on the exact year.
7. Why would a famous mathematician backdate his own book? To understand that, we need the idea that father and son were fighting over.
8. Go back to Saint Petersburg, in Russia, around 1729. Daniel is twenty-nine, working at the city's new Academy of Sciences.
9. He asks a question that sounds simple. When water runs through a pipe, how hard does it push on the pipe's walls?
10. When the water stands still, the answer is easy. The push on a wall depends only on how deep the water is.
11. But what happens once the water starts to move?
12. So he built an experiment. A wooden box of water, about nine and a half inches deep. Near the bottom, a short iron pipe sticks out sideways.
13. In the middle of the pipe, he made a tiny hole, and stood a glass tube upright over it. The height of the water in the glass shows how hard the water pushes on the wall.
14. Cover the end of the pipe, and the water in the glass tube rises to the same level as the box. Still water, full push.
15. Now let the water run. What happens in the glass tube?
16. You might guess that the push gets stronger. Running water hits things harder, after all.
17. Daniel predicted the opposite. And when he opened the pipe, the water in the glass tube fell.
18. Why would moving water push less? Here is his reasoning, one step at a time.
19. Daniel thought about motion the way his father had taught him, with something they called live force. Today we would call it energy.
20. Water that falls through a height gains just enough speed to climb back up that same height. Height can be traded for speed, and speed for height.
21. Water leaving the end of the pipe has fallen through the whole depth of the box. All of that height has become speed.
22. Now look inside the pipe, before the end. The opening at the end is smaller than the pipe.
23. The same amount of water must pass every point each second. So in the wide pipe the water moves slowly, and at the narrow opening it rushes.
24. Slow water has used up only a little of the height. The rest is still there, and that is what pushes on the wall.
25. Open the end wider. The water in the pipe speeds up, more of the height is spent on speed, and less is left to push.
26. Where the flow speeds up, the pressure falls.
27. Daniel turned this into a formula. The height in the glass tube is the depth of the box, times one, minus the square of the opening's area over the pipe's.
28. With the end covered, the ratio is zero, and the water stands at full height.
29. With the end wide open, the ratio is one, and the push on the wall disappears.
30. Then he tested it in front of the Academy. He fitted the end of the pipe with caps that had holes of different sizes, and measured how far the water in the glass tube fell.
31. He measured in lines. One line is a twelfth of an inch.
32. With the smallest hole, the water fell a little more than one line. The formula gives about one.
33. With a middle hole, it fell six and two thirds lines. The formula gives a little over six.
34. With the largest hole, it fell twenty-eight lines. Daniel's own prediction was about twenty-nine.
35. Running water pushes on the walls less, not more. That is the heart of what we now call Bernoulli's principle.
36. Daniel spent years turning this into a whole book about moving fluids. He called it Hydrodynamica, and the field still carries that name.
37. He had almost finished it in 1734, when father and son both entered the prize competition of the Paris Academy of Sciences. The two entries were declared joint winners.
38. Johann was furious that his son had been ranked as his equal. Daniel, now back home in Basel, found himself banned from his father's house.
39. Then came Hydraulica, with its false date of 1732. It made it look as if Daniel had learned from his father, and not the other way round.
40. Still, Johann's book was not empty. Historians credit it with real progress, and it helped inspire Leonhard Euler.
41. In 1752, Euler wrote the law in the form we use today. Pressure, plus half the density times the speed squared, stays the same along the flow.
42. But it is Daniel's name that it carries.
43. And it is all around you. The Venturi meter measures the flow in a pipe from the pressure drop at a narrow throat.
44. And the small tube on an aircraft's nose, the pitot tube, compares the pressure of air rammed to a stop with the pressure of the air flowing past, to tell the pilots how fast they are flying.
45. Try it yourself. You can rebuild Daniel's experiment with a plastic bottle and two clear drinking straws.
46. Push one straw through the side of the bottle near the bottom, so that it sticks out flat, and seal around it with glue or putty.
47. Make a small hole in the top of that straw, stand the second straw upright over it, and seal that too.
48. Fill the bottle over a sink. With a finger over the end of the flat straw, the water in the upright straw climbs to the level in the bottle.
49. Take your finger away, and watch it fall.
50. Then tape over the end, prick a small hole in the tape, and see how much less it falls.
51. Compare your drops with Daniel's formula. Real straws have friction, so expect the water to fall a little more than the formula says.
52. Here were a father and a son who never fully made peace, and an idea that kept the son's name.

## Short

1. Around 1729, Daniel Bernoulli asked a simple question. When water runs through a pipe, how hard does it push on the walls?
2. He stood a glass tube on a pipe. With the end covered, the water in the glass climbed to the level in the box.
3. Then he let the water run. You might guess the push gets stronger.
4. Instead, the water in the glass tube fell.
5. Years later, his father published a book on the same subject, and dated it six years before his son's.
6. Why does running water push less? And why would a father backdate a book?
7. The full story is on the channel.

## Decisions

- **Try it yourself changed.** The Idea's suggestion (blow across a strip of paper held under your lip and watch it
  rise) is the classic demonstration whose usual "faster air, lower pressure" explanation Wikipedia's article on
  Bernoulli's principle describes as flawed (the paper also rises when the faster air is underneath; moving air is not
  at lower pressure just because it moves). Instead the video rebuilds Daniel's own experiment with a bottle and two
  straws, which tests his formula directly, and warns that friction makes the real drop a little larger.
- The Hydraulica's real publication year differs between sources (1739 MacTutor and APS; 1742 in Johann's Opera
  omnia per the DSB footnote; 1743 Wikipedia). The narration says only that it appeared after Daniel's book and that
  the sources disagree; the screen says "sources give 1739 to 1743".
- The famous quotation from Daniel's letter to Euler about his father stealing his work could not be confirmed in a
  source tonight, so it is not used. No quotation appears in the video except the title-page line, given in English.
- Euler's 1752 form is shown as p + 1/2 rho v^2 + rho g z = constant, labelled "along the flow, for steady flow without
  friction". The narration names only the pressure and speed terms.
- The Paris prize topic (the inclination of planetary orbits) is left out to keep one idea per video.

## Fact checks

- Daniel Bernoulli born 8 February 1700 (New Style; APS gives 29 January, Old Style) in Groningen (MacTutor, DSB).
  "Twenty-nine" in 1729 holds either way.
- St Petersburg experiments: "Experimenta coram societate instituta in confirmationem theoriae pressionum quas latera
  canalis ab aqua transfluente sustinet", Commentarii Academiae Scientiarum Imperialis Petropolitanae IV, 1729 (1735),
  pp. 194-201 (Bistafa's translation, arXiv 1902.08643). Box 1 ft x 3 ft x 14 in; water 9 poll. 7 lin.; iron pipe 7
  lines across; small hole in the middle with a short welded tube and an upright glass tube; covers with openings at
  the end; capillary rise of 5 lines deducted. "immediately the water descended in the glass tube". Done "before the
  instituted society", i.e. the Academy. Formula: pressure "(mm-nn)/mm a, and, therefore, zero, if m=n".
- Daniel's method: conservation of live force (vis viva), "descensus actualis" and "ascensus potentialis" (DSB);
  "the principle of conservation of energy which he had studied with his father in 1720" (MacTutor).
- Hydrodynamica: completed about 1734, published 1738 (DSB, MacTutor, Plus); Strasbourg imprint, Basel printer
  (Wikipedia). Title page "Daniel Bernoulli, son of Johann" (MacTutor; Plus). The field's name comes from the book's
  title (MacTutor; Wikipedia).
- 1734 Paris Academy Grand Prize shared by Daniel and Johann (MacTutor, DSB, APS). "His father was furious to think that
  his son had been rated as his equal"; "Daniel found himself back in Basel but banned from his father's house"
  (MacTutor; APS and Plus agree on the ban).
- Hydraulica predated to 1732 "to make it look as if Daniel had based Hydrodynamica on Hydraulica" (MacTutor; APS "to
  claim credit"; DSB "predated to 1732", "unjustifiable attempt to insure priority"). Real date after 1738, sources differ
  (see Decisions).
- Hydraulica "represents a certain progress, which in turn inspired Euler" (DSB).
- "it was Leonhard Euler in 1752 who derived Bernoulli's equation in its usual form" (Wikipedia, Bernoulli's principle).
- Venturi effect: narrowing raises speed and lowers pressure (Wikipedia). Pitot tube: compares the pressure of air
  brought to rest (stagnation) with the static pressure to give airspeed (standard textbook physics; schematic).
- "Their relationship never recovered from the insult" (APS), hence "never fully made peace".

## Sources

- MacTutor History of Mathematics, "Daniel Bernoulli": https://mathshistory.st-andrews.ac.uk/Biographies/Bernoulli_Daniel/
- Dictionary of Scientific Biography, "Bernoulli, Daniel" (MacTutor copy): https://mathshistory.st-andrews.ac.uk/DSB/Bernoulli_Daniel.pdf
- APS News, "This Month in Physics History: Birth of Daniel Bernoulli" (January 2020): https://www.aps.org/publications/apsnews/202001/history.cfm
- S. R. Bistafa (tr.), Daniel Bernoulli, "Experiments made before the society ... pressures which the walls of the channel sustain" (1729), arXiv (2019): https://arxiv.org/pdf/1902.08643v1
- Plus Magazine, D. A. Quinney, "Daniel Bernoulli and the making of the fluid equation" (1997): https://plus.maths.org/daniel-bernoulli-and-making-fluid-equation
- Wikipedia, "Hydrodynamica": https://en.wikipedia.org/wiki/Hydrodynamica
- Wikipedia, "Bernoulli's principle": https://en.wikipedia.org/wiki/Bernoulli%27s_principle
- Olivier Darrigol, Worlds of Flow (2005): credited for the story; not consulted directly.
