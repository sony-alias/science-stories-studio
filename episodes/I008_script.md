# I008 v2 The Wind Tunnel in a Bicycle Shop

Owner's request (2026-12-24): remake the 2026-11-14 episode under the current rules (NIGHTLY.md, SCRIPT_STYLE.md, the
v2 dark-mode engine and the Style Notes). The parchment v1 stays unchanged in `episodes/I008_wright_wind_tunnel.py`;
its script is in git history (this file's earlier version).

Story after David McCullough, *The Wright Brothers* (Simon & Schuster, 2015), credited for the story; the book itself
was not consulted directly (no copy in the workspace). Every fact below was checked against the sources at the end; the
key numbers are asserted in the scene file.

Scene file: `episodes/I008_wind_tunnel_v2.py` (scenes `WindTunnelV2`, `WindTunnelV2Short`, `WindTunnelV2ShortSafeCheck`,
`WindTunnelV2ReelCover`, `WindTunnelV2Thumb`, `WindTunnelV2ThumbB`). Voice speed 0.93, no per-line overrides.
55 narration lines, 1,274 words.

## Result

Episode 9:07 (55 narration lines, 1,274 words; narration check 55 of 55 in order; paced 143 WPM; cue drift median 120 ms, worst 514 ms; motion QA 0 failures; last line ends at 8:54, then a 13 s end-screen tail). Short / Reel 0:31 (3 lines; 3 of 3; paced 140 WPM; motion QA 0 failures). Video branch: `video/I008-20261224-v2`. Music: default at -46 LUFS. Thumbnails: template B (single anomaly: the missing lift over glowing streamlines), A/B variable the hook.

## Shape (SCRIPT_STYLE.md arc)

1. **Cold open:** the 1901 glider flying as a kite in 3D (schematic). It was designed to lift 250 lb (itself and a
   pilot) in a 15 mph wind; it barely lifted its own 100 lb. The question, before any name or date: where did the lift
   go? Then the brothers, and the promise of a six-foot box.
2. **The story:** Kill Devil Hills, the 1900 glider that also fell short, the 1901 wing and its camber (1 in 12, then
   flattened toward 1 in 18), about a third of the predicted lift, and Orville's later memory of Wilbur's "thousand
   years".
3. **Naive attempt and toy model:** the lift equation everyone used, L = k S V² C_L, with Lilienthal's tables for C_L
   and Smeaton's 0.005 for k. The toy world: a one-foot square of card held flat to the wind (0.005 lb at 1 mph, 2 lb at
   20 mph). The bottleneck: from the dunes, there's no telling whether the constant, the tables or the glider is wrong.
4. **Turning point:** Chanute and the Chicago talk; the bicycle-wheel test; the tunnel in 3D (schematic); the lift
   balance, which sets the wing's lift against the push on flat plates (our card), so k and V² cancel and C_L is read
   from an angle. 200+ surfaces; aspect ratio and thin wings; the answer: Lilienthal's tables held for his long wing,
   the Wrights' stubby wing lifted less, and k was about two-thirds of 0.005, which alone made predictions 1.5 times too
   high. The 1908 Century quotation.
5. **Payoff, today, try it, callback:** the 1902 glider (32 ft, 700 to 1,000 glides), 17 December 1903; wind tunnels
   today in three fields (NASA Ames' 80 by 120 ft section, more than 5,000 times the Wrights' opening; Formula One's
   rationed tunnel time; the Burj Khalifa reshaped by tunnel tests); the cardboard tunnel with a ruler balance; back to
   the six-foot box over glowing streamlines. The like-and-subscribe line and the 13 s end-screen tail.

## Narration

### 0. Missing Lift (cold open)

- Here's a glider, twenty-two feet from tip to tip, flying as a kite on a sand dune. It was designed with the best published numbers to lift itself and a pilot.
- By those numbers, a fifteen mile an hour wind should hold up two hundred and fifty pounds. In that wind, it could barely lift its own hundred.
- Two careful builders, the best numbers available. So where did the lift go?
- The glider belonged to two bicycle makers from Dayton, Ohio. Wilbur and Orville Wright had built it from the same tables every designer of flying machines used.
- Finding the mistake took them a single autumn, and a wooden box about six feet long.

### 1. The Dunes

- This was the summer of 1901, at Kill Devil Hills, on the North Carolina coast. The brothers came for the steady wind and the soft sand.
- It wasn't the first disappointment. Their 1900 glider had also lifted less than their sums promised, and they'd flown it mostly as a kite.
- In 1901 they made the wing bigger and gave it a deeper curve, about one in twelve, like Otto Lilienthal's. On the dunes, they flattened it back toward one in eighteen.
- It still lifted only about a third of what they'd calculated.
- Years later, Orville remembered his brother saying that men wouldn't fly in a thousand years.

### 2. The Equation (toy model: a one-foot card)

- To see what went wrong, let's look at the sums they trusted. Every designer worked from one equation for lift.
- Lift is a constant, times the wing's area, times the speed squared, times a lift coefficient. The coefficient depends on the wing's shape and its angle to the wind.
- The lift coefficients came from tables, most famously Lilienthal's. The constant came from a value used since the seventeen hundreds, named after the English engineer John Smeaton.
- To feel what that constant means, take a square of card one foot on each side, and hold it flat against the wind.
- The constant says how hard the air pushes on that square at one mile an hour. The old value was five thousandths of a pound.
- Speed it up to twenty miles an hour, and the push grows with the square of the speed. Twenty times twenty is four hundred, so the push becomes two pounds.
- That square of card will come back. It's the key to how the Wrights escaped the problem.
- Here's the bottleneck. If the glider falls short, the fault could be the constant, the tables, or the glider. From the dunes, there's no way to tell which.

### 3. A Bicycle

- Octave Chanute, an engineer and the leading writer on flying machines, urged them to keep going. That August, he invited Wilbur to speak to engineers in Chicago.
- In September, Wilbur told them that the published figures didn't match what their glider did. Back in Dayton, he and Orville set out to find out why.
- Their first test used a bicycle. They fixed a spare wheel flat on the handlebars, with a small curved wing on one side and a flat plate on the other.
- Ride into still air, and the wind pushes on both. If Lilienthal's table was right, the wheel should hold still.
- Instead it swung round toward the plate. The wing was giving far less lift than the table said.
- But a bumpy street and gusts made a poor laboratory. They needed wind they could control.

### 4. The Box

- So in the autumn of 1901 they built a wooden box in the bicycle shop, about six feet long and sixteen inches square inside.
- A fan at one end, driven by the shop's engine, pushed air through it at roughly twenty-five to thirty miles an hour. A honeycomb straightener smoothed the flow.
- Inside sat small test wings cut from thin sheet steel, each one mounted on a balance made from bicycle spokes and old hacksaw blades.

### 5. The Balance (turning point)

- Here is the clever part. The balance never measured the lift in pounds.
- Instead, it set the lift of the test wing against the push of the wind on flat plates, like our square of card. The two forces turned a pointer until they matched.
- Write both forces with the same equation. The wing's lift has the constant and the speed squared, and so does the push on the plates.
- Divide one by the other, and the constant cancels. So does the speed.
- What's left is the lift coefficient, read straight from the pointer's angle and the sizes of the wing and the plates.
- The doubtful constant had dropped out of the experiment entirely.

### 6. 200 Wings

- In about two months, toward the end of 1901, they tested more than two hundred surfaces. Nearly fifty were measured at every angle from zero to forty-five degrees, in steps of two and a half.
- Curve by curve, a pattern emerged. A long, narrow wing lifted more than a short, wide one of the same area.
- Thin wings had less drag than thick ones, and a curve with its high point near the front beat a simple arc.

### 7. The Answer

- Now the bicycle shop could answer the dunes. Lilienthal's tables, it turned out, were largely sound for the wing he had measured.
- But his test wing was long and narrow, its span about six and a half times its depth. The Wrights' 1901 wing was a little over three times, and it lifted less.
- Engineers call that ratio the aspect ratio. The old tables only held for wings shaped like Lilienthal's.
- And the old constant was too big. Working back from their own glider measurements, the brothers put the true value at about two-thirds of the old one.
- That alone made every prediction about one and a half times too high.
- Years later they wrote that they'd set out with absolute faith in the existing scientific data. Then they were driven to doubt one thing after another.

### 8. 1902

- In 1902 they went back to the dunes with a glider built from their own tables. Its wings spanned thirty-two feet, long and narrow.
- Between September and October they made somewhere between seven hundred and a thousand glides. The longest went more than six hundred and twenty feet, in twenty-six seconds.
- On the seventeenth of December, 1903, they flew under power.

### 9. Today

- The box is the part that stuck. NASA's Ames research center has the largest wind tunnels in the world, now run by the U.S. Air Force.
- Its biggest test section is eighty by a hundred and twenty feet, wide enough for a full-size Boeing seven three seven. Its opening is more than five thousand times the Wrights'.
- In Formula One, wind tunnel time is rationed. The teams at the top of the championship get less of it, and the teams at the bottom get more.
- And the Burj Khalifa was reshaped after each round of wind tunnel tests, to break up the wind's push on the tower.
- Each of them still uses the brothers' trick. Measure the model in wind you control, and trust the measurement over the table.

### 10. Try It

- You can build the same test yourself. Tape a cardboard box open at both ends in front of a box fan, and that's your tunnel.
- Balance a ruler on a pencil across the top. Hang a curved card wing from one end, and a flat card facing the wind from the other.
- Tilt the wing, or swap in a longer, narrower wing of the same area, and watch which way the ruler tips.

### 11. The Box Again (close)

- A box six feet long, a fan, and a few hacksaw blades. That was enough to find the error in the numbers every designer trusted.
- If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.

## Short

Scene `WindTunnelV2Short` (safe-zone captions burnt in for Reels; cover `WindTunnelV2ReelCover`). Lines from the
checked script above; it stops on the question of how the box removed the constant.

- In 1901, the Wright brothers' glider lifted only about a third of what the published numbers promised.
- Every designer used one equation for lift, with a constant that dated from the seventeen hundreds.
- So the brothers built a six-foot wind tunnel in their bicycle shop. How did that box take the doubtful constant out of the experiment? The full story is on the channel.

## Fact check

- 1901 glider: 22 ft span, 7 ft chord, about 100 lb without the pilot; designed to lift itself and a 150 lb pilot as a
  kite in a 15 mph wind at 5 degrees; it could barely lift itself at 15 mph (NASA Glenn). Wing area 290 sq ft (NPS).
  About a third of the predicted lift (NASA Glenn; NASM).
- 1900 glider: lifted less than predicted, flown mostly as a kite with no pilot aboard (NASM; NPS).
- 1901 camber: raised from 1 in 22 to 1 in 12 (Lilienthal's) and reduced during the season to about 1 in 18 (NPS; one
  other source says 1 in 19, so "toward one in eighteen").
- Wilbur's "thousand years": Orville's later recollection; other tellings give "not within our lifetime" or "fifty
  years" (Centennial of Flight; Mississippi State invention site). Shown as a recollection, not a quotation.
- Lift equation and Smeaton coefficient: traditional value 0.005, first published by John Smeaton (1759) or derived
  by others and named for him; quoted values ranged from 0.0027 to 0.005; the Wrights found about 0.0033 from their
  glider data; modern value about 0.00326 (NASA Glenn; Centennial of Flight). The toy card: 0.005 × 1 × 20² = 2 lb.
- Octave Chanute: civil engineer, author of Progress in Flying Machines (1894); encouraged the brothers; asked Wilbur on
  29 August 1901 to speak in Chicago (NPS; Centennial of Flight). Talk "Some Aeronautical Experiments", Western Society
  of Engineers, 18 September 1901 (Britannica; Centennial of Flight). "The published figures don't match the glider"
  is our summary, labelled on screen.
- Bicycle test, autumn 1901: a wheel mounted flat on the handlebars with a curved wing and a flat plate; the wing gave
  much less lift than Lilienthal's data predicted; street conditions were hard to control (NASA Glenn).
- Tunnel: about 6 ft long, 16 in square inside; a fan belt-driven from the shop's engine; a honeycomb-type
  straightener; about 25 mph (NPS) to 25-35 mph (Franklin Institute; USAF Museum), narrated "roughly twenty-five to
  thirty"; test wings of 20-gauge sheet steel; balances of bicycle spokes and hacksaw blades (NASA Glenn; NPS).
- Lift balance: compares the model's lift with the drag of reference flat plates; Smeaton's coefficient and the speed
  cancel, C_L = (S_p / S_w) sin θ with the plate's drag coefficient taken as 1 (NASA Glenn).
- More than 200 surfaces in about two months at the end of 1901 (NPS); "nearly fifty" tabulated from 0 to 45 degrees
  at 2.5 degree intervals (Wright brothers, Century Magazine, 1908).
- Findings: high aspect ratio gives more lift; thin sections less drag; a curve with its high point about a quarter of
  the chord back beats a circular arc (NASA Glenn results). The lift curves on screen are a schematic from modern
  thin-wing theory (lifting-line correction), labelled as such.
- Lilienthal's data were largely right for his wing; his test wing's aspect ratio about 6.48, the Wrights' 1901 about
  3.3 (NASA Glenn results; 22/7 ≈ 3.1 from the span and chord). The Smeaton error alone: 0.005 / 0.0033 ≈ 1.5.
- Quotation: "Having set out with absolute faith in the existing scientific data, we were driven to doubt one thing
  after another ..." (Orville and Wilbur Wright, "The Wright Brothers' Aëroplane", The Century Magazine, September
  1908).
- 1902 glider: 32 ft span, 305 sq ft, aspect ratio about 6.7; 700 to 1,000 glides between 19 September and 24 October
  1902; longest 622½ ft in 26 s (NASM; NPS; Britannica). Powered flight 17 December 1903.
- NASA Ames NFAC: the two largest wind tunnels in the world, 40 by 80 ft and 80 by 120 ft; the larger fits a full-scale
  Boeing 737; operated by the U.S. Air Force (NASA). (80 × 120) / (16/12)² = 5,400.
- Formula One: aerodynamic testing allowance (wind tunnel and CFD) set on a sliding scale by championship position since
  2021, the leaders getting less (formula1.com). Percentages changed for 2026, so none are quoted; the bars are
  labelled schematic.
- Burj Khalifa: several rounds of wind-tunnel tests, the tower reshaped after each and its orientation chosen from the
  results, reducing wind forces by "confusing the wind" (Baker, Korista and Novak, SOM, CTBUH 2008).
- Silhouettes are stylised, not likenesses. The glider and tunnel are drawn from their documented dimensions,
  "schematic, proportions approximate". The closing streamlines are exact potential flow around a Joukowski wing
  (illustration).

## Sources

- D. McCullough, The Wright Brothers, Simon & Schuster, 2015 (story).
- NASA Glenn, Wright 1901 glider tests: https://www.grc.nasa.gov/WWW/K-12/airplane/wrights/test1901.html
- NASA Glenn, 1901 lift calculation: https://www.grc.nasa.gov/www/K-12/airplane/wrights/liftold.html
- NASA Glenn, Smeaton coefficient: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/smeaton-coefficient
- NASA Glenn, 1901 bicycle tests: https://www.grc.nasa.gov/www/K-12/airplane/wrights/biketest.html
- NASA Glenn, lift balance operation: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-balance-operation
- NASA Glenn, wind tunnel results: https://www.grc.nasa.gov/www/K-12/airplane/wrights/results.html
- NASA Glenn, the Wright wind tunnel: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/wind-tunnel/
- Smithsonian NASM, 1900 glider: https://si.edu/object/1900-wright-glider-reproduction:nasm_A20050452000
- Smithsonian NASM, Wings of the Wright brothers: https://airandspace.si.edu/stories/editorial/wings-wright-brothers-present
- Smithsonian NASM, 1902 glider: https://airandspace.si.edu/collection-objects/1902-wright-glider-reproduction/nasm_I20031236001
- NPS Historical Handbook 34 (1900 glider, 1901 glider, tunnel, 1902): https://npshistory.com/handbooks/historical/34/hh34g.htm ; https://npshistory.com/handbooks/historical/34/hh34h.htm ; https://npshistory.com/handbooks/historical/34/hh34i.htm ; https://npshistory.com/handbooks/historical/34/hh34j.htm
- NPS, Octave Chanute: https://www.nps.gov/people/chanute.htm
- Centennial of Flight, Smeaton: https://centennialofflight.net/essay/Dictionary/Smeaton/DI75.htm
- Centennial of Flight, 1901 chronology: https://www.centennialofflight.net/chrono/1901.htm
- Britannica, Wright brothers: https://www.britannica.com/biography/Wright-brothers/Early-glider-experiments
- Britannica, Wright glider of 1902: https://www.britannica.com/topic/Wright-glider-of-1902
- Wright brothers, "The Wright Brothers' Aëroplane", Century Magazine, 1908: https://invention.psychology.msstate.edu/inventors/i/Wrights/library/Century.html
- Franklin Institute, wind tunnel replica: https://fi.edu/en/science-and-education/collection/wind-tunnel
- NASA Ames, wind tunnels: https://www.nasa.gov/centers-and-facilities/ames/testing-on-the-ground-before-you-fly-wind-tunnels-at-nasa-ames/
- Formula 1, sliding-scale aero testing: https://www.formula1.com/en/latest/article/how-f1s-new-sliding-scale-aero-testing-rules-work-and-what-impact-they-will.pn0sG8N4A0cjbNRbdYx8a
- Baker, Korista, Novak, Engineering the World's Tallest: Burj Dubai (CTBUH 2008): https://global.ctbuh.org/resources/papers/download/1326-engineering-the-worlds-tallest-burj-bubai.pdf
