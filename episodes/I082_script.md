# I082 Katherine Johnson's Orbit Check: the rule that times every orbit

Idea I082, "Counting Orbits by Hand". Story after Margot Lee Shetterly, *Hidden Figures* (William Morrow, 2016). The
book itself was not consulted tonight; the story follows Shetterly's own biography of Katherine Johnson on NASA's site,
checked against the MacTutor biography (St Andrews), the NTRS record of the 1960 report (NASA TN D-233) and NASA's
Mercury-Atlas 6 mission page. The orbit figures come from the NSSDC Earth and Moon fact sheets, GPS.gov, NASA's ISS
facts and NASA's Catalog of Earth Satellite Orbits; Kepler's third law from NASA's "Orbits and Kepler's Laws".
Voice: Kokoro af_heart at speed 0.9. Scenes `JohnsonOrbits` (8:17, v2), `JohnsonShort` (0:40) and `JohnsonThumb` in
`episodes/I082_johnson_orbits.py`.

## Narration

**Title**
- Science Stories. Katherine Johnson's orbit check.

**Hook: February 1962**
- In February 1962, John Glenn was about to become the first American to orbit the Earth.
- The equations for his flight had been programmed into an electronic computer.
- Before he flew, Glenn asked for one more check.
- He wanted a mathematician named Katherine Johnson to run the same numbers, by hand, on her desktop calculating machine.
- As Katherine Johnson remembered it, Glenn told them this.
- If she says they're good, then I'm ready to go.
- So who was she? And what do the numbers of an orbit actually tell you?

**Who she was**
- Katherine Johnson was born in 1918, in White Sulphur Springs, West Virginia.
- By the age of thirteen, she was attending the high school on the campus of West Virginia State College.
- She graduated from that college in 1937, with highest honors, in mathematics and French.
- In 1953, she went to work at the Langley laboratory in Virginia.
- It was run by NACA, the agency that later became NASA.
- In those days, a computer was a person, someone whose job was to do the calculations.
- She began in the West Area Computing section, an all-Black group in a segregated laboratory, led by Dorothy Vaughan.
- Just two weeks in, Vaughan sent her to the Flight Research Division. She stayed there.
- In 1960, she and the engineer Ted Skopinski wrote a report on how to launch a satellite so that it passes over a chosen place on Earth.
- It was the first time a woman in her division had been credited as an author of a research report.

**The puzzle**
- Here is the kind of puzzle she worked on. A capsule is fired into space.
- Where will it be in an hour? And where will it come down?
- To answer that, you first need to know why it stays up at all.
- You might think a spacecraft stays up because it is beyond the pull of gravity.
- It isn't. At Glenn's height, gravity was still more than nine tenths as strong as on the ground.
- So why doesn't it fall?
- It does fall.
- It just never lands.

**The cannonball picture (computed)**
- Imagine throwing a ball sideways from the top of a very tall tower.
- But the Earth is round. Throw it fast enough, and the ground curves away beneath the ball, as fast as the ball falls towards it.
- It falls all the way around, again and again. That is an orbit.

**How fast?**
- How fast is fast enough? Picture the satellite on a circle, a distance r from the centre of the Earth.
- Gravity pulls it towards the centre. It gets weaker with distance, falling with the square of r.
- To bend a straight path into a circle, you need a pull that grows with the square of the speed.
- In an orbit, the two are exactly equal. That fixes the speed.
- Low above the Earth, it comes to about seventeen and a half thousand miles an hour. Nearly eight kilometres every second.

**The period**
- Now the time for one lap. It is the distance around the circle, divided by the speed.
- Put in the speed, and the time for one lap depends on just one thing, the size of the orbit.
- Higher up, the satellite has further to go, and it also moves more slowly.
- Here is what that means. Make the orbit twice as big, and one lap takes nearly three times as long.
- That is two, raised to the power of one and a half.

**Kepler and Newton**
- Johannes Kepler found this rule for the planets in 1619, long before anyone could explain it.
- The square of the time for one lap goes up with the cube of the orbit's size.
- Kepler's laws helped Isaac Newton build his theory of gravity, and that theory gives the formula we just built.

**Ellipses**
- Real orbits are usually not circles, but ellipses.
- Then the size that counts is the average of the lowest and the highest distances, both measured from the centre of the Earth.

**Test it on Glenn's flight**
- Let's test it on Glenn's flight. His capsule's lowest point was about a hundred miles up.
- Its highest was about a hundred and sixty-two miles.
- Add the Earth's radius, and take the average. That is about six thousand five hundred and eighty kilometres from the centre.
- Put that into the formula, and one lap comes out at just over eighty-eight and a half minutes.
- NASA's record of the flight gives eighty-eight minutes and twenty-nine seconds.
- A rule found from the planets, checked against a spacecraft, to within a few seconds.

**One straight line: real orbits**
- Now let's try the same rule on some very different orbits.
- Glenn's capsule. An Earth-watching satellite seven hundred and five kilometres up takes about ninety-nine minutes.
- The GPS satellites circle the Earth twice a day.
- Weather satellites far out, about thirty-six thousand kilometres up, take almost exactly a day.
- And the Moon takes about twenty-seven days.
- On a scale like this, they all fall on one straight line. And that line is the formula.

**The turning Earth (ground track, computed)**
- Now the part that made this work so hard. While the capsule goes around once, the Earth turns underneath it.
- In each of Glenn's laps, the Earth turned by about twenty-two degrees. So every lap crossed the ground further west.
- Her 1960 report dealt with exactly this. It turned a position in orbit into latitude and longitude on a rotating Earth.
- To say where a capsule would be, and where it would come down, you had to follow it around a turning planet, one step at a time.

**Glenn flies**
- For Glenn's flight, she worked through the same equations as the computer, step by step, on her calculating machine.
- On the twentieth of February, 1962, Glenn flew. He circled the Earth three times, in four hours and fifty-five minutes.
- He came down in the Atlantic, about eight hundred miles southeast of Bermuda, and a navy destroyer picked him up.

**Later life**
- Her later calculations helped the Apollo lunar module meet up with the command module, in orbit around the Moon.
- She wrote or co-wrote more than twenty research reports, and retired from NASA in 1986.
- In 2015, at the age of ninety-seven, she was awarded the Presidential Medal of Freedom.
- Katherine Johnson died in February 2020.
- She was a hundred and one.

**Today**
- The same rule is at work all around us today.
- GPS satellites fly about twenty thousand two hundred kilometres up, so each one circles the Earth twice a day.
- Weather satellites that seem to hang over one spot sit at the height where one lap takes a day, so they turn with the Earth.
- And astronomers use Newton's version of the same rule to weigh moons, stars that orbit each other, and even black holes.

**Try it yourself**
- Try it yourself. Open a spreadsheet.
- In the first column, type the height of a satellite above the ground, in kilometres.
- In the next, add six thousand three hundred and seventy-one, the Earth's radius, to get the distance from the centre.
- In the third, cube that distance, and divide by three hundred and ninety-eight thousand six hundred.
- Take the square root, and multiply by two pi. That gives seconds. Divide by sixty for minutes.
- Check it on a satellite seven hundred and five kilometres up. You should get about ninety-nine minutes.
- Then try twenty thousand two hundred, for GPS. And then hunt for the height where one lap takes a whole day.
- Your spreadsheet does in a blink what Katherine Johnson once worked out by hand.

**Close**
- In 1962, an electronic computer had worked out how to send a man around the Earth.
- But the astronaut was ready to go only when Katherine Johnson said the numbers were good.

## Short

- In 1962, before John Glenn flew around the Earth, he asked for one mathematician to check the computer's numbers.
- Her name was Katherine Johnson. She checked them by hand, on a desk calculator.
- Behind those numbers is a hidden rule. The higher a satellite flies, the longer each lap takes.
- Glenn's lap took eighty-eight minutes. The Moon's takes about twenty-seven days.
- Same Earth, same gravity. Only the size of the orbit is different.
- So what is the rule? And how do you check a computer with a desk calculator?
- The full story is on the channel.

## Computed on screen (asserted at render time)

- Glenn's orbit: 100 x 162.2 statute miles (NASA) = 160.9 x 261.0 km; with Earth's mean radius 6,371 km the
  semi-major axis is 6,582 km. T = 2 pi sqrt(a^3/GM) with GM = 398,600 km^3/s^2 gives 88.57 min; NASA's period is
  88 min 29 s (88.48 min). Using the equatorial radius (6,378 km) gives 88.7 min; either way within 15 seconds.
- Gravity at that distance: (6371/6582)^2 = 0.937, said as "more than nine tenths".
- Earth's turn per lap: 88.48 min / 1,436.07 min (sidereal day 23.9345 h) x 360 = 22.2 degrees.
- Plot points (measured periods): Glenn 88 min 29 s (NASA); Aqua 705 km, about 99 min, and a weather satellite at
  42,164 km from the centre, 23 h 56 min 4 s (NASA orbits catalog); GPS twice a day (GPS.gov; 26,560 km from the
  centre per the orbits catalog); Moon 384,400 km, revolution period 27.3217 days (NSSDC). The formula gives 98.7 min,
  11.97 h, 23.93 h and 27.45 days: each Earth satellite within 1 %, the Moon within 0.5 % (the Moon's own mass,
  which Newton's version of the law includes, accounts for the gap; said on screen as "a hair below the line").
- Ground track: a simplified circular orbit at 32.5 degrees (NASA: inclination 32.54) starting at Cape Canaveral
  (28.5 N, 80.6 W), Earth turning beneath; labelled simplified, no coastlines.
- Spreadsheet rows: 705 km -> 98.7 min; 20,200 km -> 718.4 min (about 12 h); 35,786 km -> 1,435.7 min (the
  challenge answer, close to 1,436 min).
- Ground-track scene (v2): a capsule dot traces the three laps continuously; the southbound equator crossings of
  laps 1 to 3 are computed at 33.7 E, 11.5 E and 10.7 W in the simplified model, and marked 22 degrees apart;
  one dot every 4 minutes along lap 3 for "one step at a time".
- Cannonball paths: integrated numerically under inverse-square gravity; tower and speeds not to scale (labelled).

## Decisions and doubts

- Glenn's words are given as Johnson remembered them ("If she says they're good, then I'm ready to go"), as in
  Shetterly's NASA biography; the "get the girl" phrase is left out of the narration.
- The computer is called "an electronic computer", not named: tonight's sources do not name the machine.
- The time Johnson spent on the check is not given (not in tonight's sources), nor any claim about how closely her
  numbers matched the computer's; the narration says only that Glenn flew.
- Reports: NASA says she wrote or co-wrote 26; MacTutor says 21 papers; the narration says "more than twenty".
- High school: Shetterly says "By 13, she was attending the high school on the campus of ... West Virginia State
  College"; MacTutor gives 1928 to 1932. The narration follows Shetterly.
- West Area Computing: Shetterly calls it "the all-black West Area Computing section ... headed by fellow West
  Virginian Dorothy Vaughan"; the narration says "an all-Black group in a segregated laboratory".
- "Newton's version of the same rule" weighing "moons, stars that orbit each other, and even black holes" follows
  NASA's "Orbits and Kepler's Laws" page.
- Newton's cannonball is shown as a thought experiment, not attributed (no source read tonight for the attribution).
- Try it yourself: the Idea's spreadsheet exercise, with the Earth's GM and mean radius from NSSDC.

## Sources

1. M. L. Shetterly, "Katherine Johnson Biography", NASA (2016, updated 2024): born 26 August 1918, White Sulphur
   Springs; high school on the West Virginia State College campus by 13, college at 18, graduated with highest honors
   in 1937 (B.S. mathematics and French); the all-black West Area Computing section headed by Dorothy Vaughan; Langley
   from June 1953; after two weeks assigned to the Flight Research Division; the 1960 report with Ted Skopinski, the
   first time a woman in the Flight Research Division received credit as an author of a research report; trajectory
   analysis for Shepard's May 1961 flight; Glenn asked engineers to "get the girl" to run the same numbers through the
   same equations programmed into the computer, by hand, on her desktop mechanical calculating machine, "If she says
   they're good ... then I'm ready to go"; calculations that helped synch Apollo's Lunar Module with the lunar-orbiting
   Command and Service Module; 26 research reports; retired 1986; Presidential Medal of Freedom 2015 at 97; died
   24 February 2020 at 101. https://nasa.gov/centers-and-facilities/langley/katherine-johnson-biography/
2. J. J. O'Connor and E. F. Robertson, "Katherine Coleman Goble Johnson", MacTutor History of Mathematics (St Andrews,
   2020): born 26 August 1918; B.S. summa cum laude in mathematics and French, 1937; NACA 1953, Flight Research
   Division; the 1960 report, "the first time a woman in our division had her name on something"; used for Shepard's
   and Glenn's flights; 21 papers; retired 1986; Medal of Freedom 16 November 2015; died 24 February 2020.
   https://mathshistory.st-andrews.ac.uk/Biographies/Johnson_Katherine/
3. T. H. Skopinski and K. G. Johnson, "Determination of Azimuth Angle at Burnout for Placing a Satellite Over a
   Selected Earth Position", NASA TN D-233 (September 1960), NTRS record: satellite position in the orbital plane
   related to latitude and longitude on a rotating Earth. https://ntrs.nasa.gov/citations/19980227091
4. NASA, "Mercury-Atlas 6 (Friendship 7)": 20 February 1962; 3 orbits; 4 h 55 min 23 s; period 88 min 29 s;
   altitude 162.2 x 100 statute miles; inclination 32.54; velocity 17,544 mph; landed 800 miles southeast of Bermuda,
   recovered by the destroyer USS Noa. https://www.nasa.gov/mission/mercury-atlas-6-friendship-7
5. NSSDC, "Earth Fact Sheet": GM 0.39860 x 10^6 km^3/s^2; volumetric mean radius 6,371 km; sidereal rotation
   23.9345 h. https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html
6. NSSDC, "Moon Fact Sheet": semimajor axis 0.3844 x 10^6 km; revolution period 27.3217 days.
   https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
7. GPS.gov, "Space Segment": medium Earth orbit at about 20,200 km; each satellite circles the Earth twice a day.
   https://www.gps.gov/systems/gps/space
8. NASA Earth Observatory, "Catalog of Earth Satellite Orbits" (2009, updated 2025): the height of the orbit
   determines how quickly the satellite moves; Aqua about 705 km up, about 99 minutes; 42,164 km from the centre
   (about 36,000 km up), 23 h 56 min 4 s; semi-synchronous 26,560 km from the centre, 12 hours.
   https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits
9. NASA, "Orbits and Kepler's Laws": the third law in Harmonices Mundi (1619); period squared proportional to the
   semi-major axis cubed; the laws instrumental in Newton's theory of gravitation; Newton's version used for the
   masses of moons, stars that orbit each other and black holes.
   https://science.nasa.gov/solar-system/orbits-and-keplers-laws
10. NASA, "Space Station Facts and Figures": 16 orbits in 24 hours, about every 90 minutes (background check of the
    rule; not shown on screen). https://www.nasa.gov/international-space-station/space-station-facts-and-figures/
