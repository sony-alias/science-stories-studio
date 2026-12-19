# I010 v3 · Why Every Propeller Is Twisted

Working title in the Sheet: *A Propeller Is a Spinning Wing*.
Book: David McCullough, *The Wright Brothers* (New York: Simon & Schuster, 2015). Told in our own words; the book itself
was not read, so every fact below was checked against the sources listed at the end, above all the Wrights' own 1908
article in *The Century Magazine*.
Field: Engineering. Scene file: `episodes/I010_propeller_twist_v3.py`, scene `PropellerTwist`; launch assets
`episodes/I010_launch.py` (thumbnails `PropellerThumbV3` / `PropellerThumbV3B`, Reel `PropellerReel`, cover
`PropellerReelCover`). Voice speed 0.93 throughout (no per-line overrides). Branch `episode/I010-v3`.

v3 is the owner's revision of v2 (`episodes/I010_propeller_twist.py`, `episodes/I010_script.md`, both unchanged), on
2026-12-19: both brothers named in full ("Wilbur Wright and Orville Wright"); "replicas of the Wright propellers"; no
safety notes or "ask an adult" lines; the calm one-sentence subscribe beat and a 13 s end-screen tail; the 1902 glider
and the 1903 machine as a restrained three-quarter 3D blueprint (`kit/proj3d.py`, subtle camera drift, level labels),
with the pilot lying face down on the lower wing and a colour-coded three-part breakdown (wings and lift in emerald,
the front elevator and pitch in cyan, the rear rudder with the hip cradle and the warping cables, roll and yaw, in
gold), fading from wireframe to a slate silhouette.

## Narration

### The Twist

1. Look closely at the propeller on a small plane, and you'll notice something odd. The blade isn't flat. It twists, steep near the hub and almost flat at the tip.
2. A flat blade would be simpler to make. So why does every propeller carry this twist?
3. In the winter of 1902, Wilbur Wright and Orville Wright, two bicycle makers from Dayton, Ohio, needed the answer. Their glider already flew, and now they wanted to give it an engine.
4. That glider already had what a flying machine needs. Two long wings give it lift, and a small elevator in front pitches the nose up or down.
5. At the back, a rudder works together with cables that twist the wingtips, to roll and turn the machine. The pilot lies face down on the lower wing, in a cradle at his hips.
6. They expected the propeller to be the easy part. Ships had used screw propellers for about a century, so surely the theory was written down somewhere.
7. But it wasn't, at least not in any form they could use. In their own words, the marine engineers had only empirical formulas, which were rules of thumb drawn from experiments.

### No Theory

8. Ships' propellers were found by cut and try. Build one, test it, change it, and try again.
9. The Wrights couldn't work that way. In December, Wilbur wrote to ten engine makers for a light motor, and in the end they built their own, with their mechanic, Charlie Taylor.
10. With so little power to spare, a poor propeller would simply mean no flight. So they set out to design it on paper, from calculation alone.
11. And the moment they tried, the problem slipped through their fingers. The machine moves forward, the air streams backward, and the blades whirl sideways.
12. In their words, there was nothing standing still. So where do you even start?
13. The obvious idea is right there in the name. A screw propeller should pull itself through the air the way a wood screw pulls itself into a plank, one thread forward with every turn.
14. If air worked like wood, the Wrights could simply choose the thread and know how far each turn would carry them. But air isn't solid, so a propeller always moves forward less than one thread per turn.
15. That shortfall is called slip, and it isn't a flaw. It means the blades are shoving air backward, and shoving air backward is what pushes the machine forward.
16. But the screw picture can't say how big that push is, or how much engine power it costs. That was the one thing the Wrights had to know, so they went looking for a better picture.

### A Spinning Wing

17. The brothers' answer was this. A propeller is simply a wing, travelling in a spiral course.
18. And wings were something they knew. In 1901, they'd measured wing shapes in a wind tunnel they built in their bicycle shop.
19. Let's start with one small piece of wing. Air meets it at a slight angle, called the angle of attack, and the wing feels a push across the stream. That push is lift.
20. Tilt it a little more, and the lift grows. But tilt it too far, and the smooth flow breaks away from the top. The wing stalls.
21. Now stand that wing on its end, and swing it around a shaft. Its lift now points forward, along the shaft. That forward lift is thrust.
22. But a spinning wing has a problem. It's one that a glider's wing never meets.

### Every Slice

23. Follow two small slices of one blade, one close to the hub and one near the tip. As the propeller turns, each goes round its circle, while the whole machine carries them forward at about thirty miles an hour.
24. So each slice travels a spiral, just as the brothers said. But they aren't the same spiral.
25. Unroll one turn of each, and it becomes a simple slope. Both slices move forward the same distance, but the tip sweeps a far bigger circle in the same time.
26. At five or six turns a second, the tip of a Wright propeller moves at around a hundred miles an hour. That's more than three times the speed of the machine itself.
27. So near the hub, the air arrives steeply, about fifty-six degrees off the plane the blade turns in. At the tip, it arrives almost side-on, at about sixteen degrees.
28. Now give the whole blade one flat setting, right for the tip. Near the hub, the air strikes the back of the blade, and that part pushes the wrong way.
29. The fix is to twist the blade, so every slice meets its own wind at the same small angle. Steep near the hub, almost flat at the tip. That's the twist you saw at the start.
30. Each slice is a little wing, with its own speed and its own wind. Add up their forward pushes, and you have the propeller's thrust. Add up their drag, and you know how hard the engine has to work.

### The Trade-off

31. There's a catch, though. Those angles depend on how fast the machine is moving forward, so a fixed twist is exactly right at only one speed.
32. Fly slower than that, and the air meets every slice at a steeper angle of attack. Much of the blade stalls, starting near the hub.
33. Go faster than the design speed, and the angles shrink, until the tip stops pushing at all.
34. That's why many modern aircraft have propellers whose blades can turn in the hub, so a pilot or a governor keeps that small angle as the speed changes. The Wrights' blades were fixed, so they had to choose one speed and design for it.

### Carved by Hand

35. Working all this out took the brothers several months. Orville later wrote that some arguments ended with each brother converted to the other's side, and no closer to agreeing.
36. Early in 1903, they built a bigger wind tunnel and tested model propellers a little over two feet long. Then they carved the real thing.
37. Each propeller was glued up from layers of spruce and shaped by hand with a hatchet and a drawknife. Each was about eight and a half feet from tip to tip, with cloth over the tips.
38. There were two of them behind the wings, turning in opposite directions, so their twisting effects on the machine cancelled out. To make one turn backwards, they simply crossed one of the drive chains.
39. By their own measure, the propellers turned sixty-six percent of the engine's work into useful push. They wrote that this was about a third more than Hiram Maxim or Samuel Langley had managed.
40. On the seventeenth of December, 1903, at Kill Devil Hills, the engine and two hand-carved propellers carried Orville into the air. The flight lasted twelve seconds and covered a hundred and twenty feet.

### Today

41. A hundred years later, engineers at Old Dominion University tested replicas of the Wright propellers in a full-scale wind tunnel in Virginia. Their test manager, Robert Ash, said the Wright propellers were twenty years ahead of their time.
42. Today the same idea is at work wherever blades meet moving air. Every aircraft propeller is a twisted wing, and helicopter rotor blades are built with a twist from root to tip.
43. And some new wind turbine blades are even built to twist as they bend, to ease the load in strong gusts.
44. Here's how to feel the twist for yourself. Mount a small hobby motor and its battery on a block, so its propeller blows straight up, and stand it on a kitchen scale zeroed with the motor off.
45. Cut two propellers of the same size from a plastic lid, or carve or print them. Give one flat blades, and twist the other, steep near the hub and almost flat at the tip.
46. Switch it on and read the scale. The extra grams are the thrust.
47. Which one pushes harder? And what happens if you twist the blades the wrong way round?
48. So next time you see a small plane start its engine, look along one blade, from the hub out to the tip. That twist is the Wrights' puzzle, carved into the wood.
49. The machine moving forward, the air flying backward, the blades turning sideways. Nothing stands still, but every slice of the blade meets its own wind, just right.
50. If this breakdown earned a like, subscribe for more engineering stories from first principles.

## Short / Reel

Scene `PropellerReel` in `episodes/I010_launch.py` (1080×1920, 20-35 s, centred, safe-zone captions through
`kit/shorts.py`; cover `PropellerReelCover`). Lines taken from the checked script above or the checked v2 Short.

1. Look along a propeller blade, and you'll see it twist, steep near the hub and almost flat at the tip. In 1903, the Wright brothers had to work out that shape on paper.
2. So near the hub, the air arrives steeply, about fifty-six degrees off the plane the blade turns in. At the tip, it arrives almost side-on, at about sixteen degrees.
3. So how does one blade, carved by hand from glued-up spruce, handle both of those angles?
4. The Wrights found the answer with careful arithmetic. The full story is on the channel.

## On-screen notes and decisions
- v3.1 (owner's review, 2026-12-20): the glider now arrives still, moves to the centre in one slow 2.6 s eased move,
  and turns by one continuous 0.3°/s drift (it had tilted abruptly at about 0:30 from stacked stop-start turns);
  "But it wasn't, at least not in any form they could use." grouped with the quote line for its cadence (alone it
  measured 262 WPM, rushed), and "empirical formulas, which were rules of thumb drawn from experiments" (an empirical
  formula is one fitted to experimental results, not derived from theory); the screw passage rebuilt as a step-by-step
  argument with counters (one thread per turn in wood; less than one in air; that shortfall, slip, is the blades
  shoving air backward, which is what pushes the machine forward; the screw picture can't give the size of the push or
  the engine power, which the Wrights needed). Slip as geometric minus effective pitch follows the FAA handbook; the
  2.8-of-4 threads on screen is an illustration. "wherever blades meet moving air" and "twist the blades" replace
  "a blade" (the voice ran "a blade" together).
- 1902 glider breakdown (new in v3): the front elevator for pitch, wing warping for roll worked by the pilot's hip
  cradle, and from October 1902 a movable rudder linked to the warping, so one movement of the hips warped the wings
  and turned the rudder (wright-brothers.org "Wagging Its Tail" and "The Last Piece of the Puzzle"; NASA "Aircraft
  Control, 1902 Glider"; NPS "Road to First Flight"; the same sources were checked for I009). The pilot lay prone on the
  lower wing in the hip cradle (same sources). The 3D model's proportions, the number of struts, the single rudder
  vane and the cable runs are schematic and labelled "schematic proportions"; the 1903 machine adds the engine beside
  the pilot, the chain drives and two pusher propellers behind the wings (schematic). The camera pushes in on the pilot
  during "The pilot lies face down on the lower wing", so the posture reads at phone size; the part labels fade out
  for the push-in so nothing is cut by the frame edge.
- Cold open: "the propeller on a small plane ... twists": the FAA Aviation Maintenance Technician Handbook calls a typical
  propeller blade "a twisted airfoil" and gives the reason as "the variation in speeds that each section of the blade is
  traveling". The 60° and 20° blade angles on the opening picture are our calculation for the Wrights' propeller (the air
  angle at that slice plus 4°), labelled on screen.
- "A flat blade would be simpler to make" is common sense, not a sourced claim about the Wrights.
- Winter 1902 and the engine: back in Dayton at the end of October 1902; in December 1902 Wilbur wrote to ten engine makers
  for a light gasoline motor; they built their own, machined in about six weeks (Centennial of Flight WR5; "Propellers R Us",
  which quotes their mechanic Charlie Taylor). Drawings schematic.
- "Only empirical formulas", "from calculation alone", "nothing standing still", "simply wings traveling in a spiral
  course", "several months", "66 per cent." and "about one third more than ... Maxim or Langley" are the Wrights' own words
  in the Century article, shown as quotations with their source. The video never says no propeller theory existed anywhere,
  only that they found none they could use, in their words. "Cut and try" is wright-brothers.org's phrase for the Navy's
  method.
- "Their money was their own" was cut from the draft (not checked tonight); the line says only that a poor propeller would
  mean no flight.
- The screw picture and slip are our illustration of the naive answer (slip as the shortfall from a full pitch per turn,
  as the FAA handbook defines it), not attributed to the Wrights.
- 1901 wind tunnel: see I008 ("measured wing shapes in a wind tunnel they built in their bicycle shop"). 1903 tunnel and
  model propellers about 28 inches long: wright-brothers.org "1903 Wright Propellers"; Centennial of Flight.
- The physics is computed in the scene file and asserted at render time: about 30 mph forward (NPS: airspeed 31 mph),
  about 340 turns a minute (sources give 330 to 350), 102 in tip to tip. Air meets a slice at about 56° near the hub
  (r = 0.25 m) and about 16° at the tip; tip speed about 100 to 106 mph for 330 to 350 rpm ("around a hundred miles an
  hour", "more than three times the speed of the machine"); the unrolled helix gives the same angle as the speed triangle.
- "The same small angle at every slice" (4° on screen) is our idealisation of the FAA's "most efficient AOA is a small one,
  varying from 2° to 4°" and its reason for twist; labelled. Lift arrows: thin-wing rule, force growing with speed
  squared, sizes schematic; a slice is drawn as stalled past 15° (schematic).
- Flat blade "right for the tip" is set at 24°: the air then strikes the back of the hub slices (asserted).
- Trade-off chapter: the FAA handbook says the blade angle needed to keep the small angle of attack "varies with the
  forward speed of the aircraft", with the angle set by the pilot or a governor on constant-speed propellers. At 12 mph
  (slow) at least two slices pass the schematic stall angle, starting at the hub; at 50 mph the tip's angle of attack goes
  negative (both asserted). The Wrights' propellers were fixed-pitch (Smithsonian NASM catalogue title, "Wright brothers
  propeller, fixed-pitch, 1903 Wright Flyer"). "Had to choose one speed and design for it" follows from that.
- The argument: Orville's account ("converted to the other's side, with no more agreement than when the discussion
  began", quoted on "Propellers R Us"), paraphrased as his account.
- Propellers: laminated spruce (three boards for the set that flew), hatchet and drawknife, about 8½ ft, tips covered in
  cloth (canvas or muslin in the sources); two, turning opposite ways by one crossed chain; the reason given as torque or
  gyroscopic effects, so "their twisting effects ... cancelled out". Drawn seen from behind: left counter-clockwise, right
  clockwise (NPS, wright-brothers.org).
- 66 percent and "about a third more": the Wrights' own figure and comparison (Centennial of Flight gives Langley's at
  52 percent, which would make it about 27 percent more), so both are presented as "by their own measure" / "they wrote".
  Sources differ on which set reached 66 percent, so the video doesn't say.
- 17 December 1903: 12 seconds, 120 feet (NPS). Stylised side view with a counter.
- 2003 (card and narration both say "replicas of the Wright propellers", v3): Old Dominion University engineers, replica propellers in the Langley Full-Scale Tunnel, Hampton, Virginia; Robert
  Ash, test program manager: "The Wright propellers were 20 years ahead of their time" (ODU news, December 2003;
  ScienceDaily). No measured efficiency from those tests is stated (none in tonight's sources).
- Today: aircraft propellers (FAA), helicopter blades ("Blade twist", FAA Helicopter Flying Handbook glossary), some new
  wind-turbine blades that twist as they bend to reduce the load (U.S. DOE). The video doesn't claim turbines are twisted
  for the Wrights' reason.
- Try it yourself: the Idea's small propeller on a kitchen scale, as flat against twisted blades on a hobby motor. v3
  has no safety line, on screen or spoken (owner, 2026-12-19: adult-audience channel; NIGHTLY.md step 4). The 14 g
  reading is labelled an illustration.
- No "next video" teaser (Style Notes: none unless the owner asks). v3 ends with the standard calm subscribe sentence
  and the 13 s end-screen tail (`end_screen_hold`, the blade and its slices parked small in the left third; the top
  band and right two-thirds empty for YouTube's cards).
- Pronunciation: "a hatchet and a drawknife", "replica", "Hiram Maxim", "Kill Devil Hills", "wind tunnel", "wind
  turbine", "its own wind", "read the scale", "close to the hub" set in PRONOUNCE; names checked by phonemes and mapped to
  themselves for the audio gate. Four rushed clips reworded (none slowed). v3 adds "Wilbur Wright and Orville Wright"
  (both names in full, as one mapped phrase, so nothing runs into "had a") and "replicas of the Wright propellers"
  (one mapped phrase, each word articulated).

## Sources


- D. McCullough, *The Wright Brothers*, Simon & Schuster, 2015 (story; not read).
- O. and W. Wright, "The Wright Brothers' Aeroplane", The Century Magazine, September 1908: https://invention.psychology.msstate.edu/i/Wrights/library/Century.html
- Wright Brothers Aeroplane Co., "Propellers R Us": https://www.wright-brothers.org/History_Wing/Wright_Story/Inventing_the_Airplane/Propellers_R_Us/Propellers_R_Us.htm
- Wright Brothers Aeroplane Co., "1903 Wright Propellers": https://wright-brothers.org/Information_Desk/Just_the_Facts/Engines_&_Props/1903_Props.htm
- U.S. Centennial of Flight Commission, "Wright Brothers 1903, Before the Flight" (WR5): https://centennialofflight.net/essay/Wright_Bros/1903_Before_Flight/WR5.htm
- National Park Service, "The Wright Flyer": https://www.nps.gov/articles/wrightflyer.htm
- Smithsonian NASM, "Wright brothers propeller, fixed-pitch, 1903 Wright Flyer" (catalogue title only; the page could not be fetched): https://www.airandspace.si.edu/collection-objects/wright-brothers-propeller-fixed-pitch-1903-wright-flyer/nasm_A19830381000
- Old Dominion University news, December 2003: https://www.odu.edu/news/news-archive/2003/12/ODURESEARCHERSH_1723
- ScienceDaily (NASA Langley release), 15 December 2003: https://www.sciencedaily.com/releases/2003/12/031212080639.htm
- J. H. Lienhard, The Engines of Our Ingenuity No. 1867: https://engines.egr.uh.edu/episode/1867
- NASA Glenn, Beginner's Guide to Aeronautics, Propellers: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/propellers/
- FAA, Aviation Maintenance Technician Handbook, Powerplant, chapter 7, Propellers: https://www.faa.gov/sites/faa.gov/files/09_amtp_ch7.pdf
- FAA, Helicopter Flying Handbook, glossary: https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_gloss_index.pdf
- U.S. Department of Energy, "Bends, Twists, and Flat Edges Change the Game for Wind Energy" (2023): https://www.energy.gov/eere/wind/articles/bends-twists-and-flat-edges-change-game-wind-energy
- Wright Brothers Aeroplane Co., "Wagging Its Tail": https://www.wright-brothers.org/History_Wing/Wright_Story/Inventing_the_Airplane/Wagging_Its_Tail/Wagging_Its_Tail.htm
- Wright Brothers Aeroplane Co., "The Last Piece of the Puzzle": https://www.wright-brothers.org/History_Wing/Wright_Story/Inventing_the_Airplane/Wagging_Its_Tail/Last_Piece_of_Puzzle.htm
- NASA, "Aircraft Control, 1902 Glider": https://www.nasa.gov/aeronautics/aeronautics-stem/bga/aircraft-control-1902-glider/
- National Park Service, "Road to First Flight": https://www.nps.gov/articles/roadtofirstflight.htm
