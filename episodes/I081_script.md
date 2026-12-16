# I081 Hickam's Wild Rockets: why a rocket flies straight

Idea I081, "Coalwood Boys Build a Rocket". Story after Homer Hickam, *Rocket Boys* (Delacorte, 1998), filmed as
*October Sky* (1999). The memoir itself was not consulted tonight; the story follows Hickam's own earlier account,
"The Big Creek Missile Agency" (*Air & Space*, March 1995), from which the book grew, checked against two
encyclopedias and ASME. The physics follows NASA Glenn's Beginner's Guide to Aeronautics and the Estes stability
handout.
Voice: Kokoro af_heart at speed 0.9. Scenes `HickamRockets` (5:36, v2), `HickamShort` (0:41) and `HickamThumb` in
`episodes/I081_hickam_rockets.py`.

## Narration

**Title**
- Science Stories. Hickam's wild rockets.

**Coalwood, october 1957**
- In October 1957, in the coal-mining town of Coalwood, West Virginia, people went outside on a cold autumn night to look at the sky.
- They were looking for Sputnik, the first artificial satellite, launched by the Soviet Union on the fourth of October.
- Among the watchers was a fourteen-year-old boy named Homer Hickam.
- His father was the superintendent of the mine.
- Homer made up his mind. He was going to build a rocket.

**The fence**
- His first try was a flashlight case, packed with the powder from thirty cherry bombs, and set on top of the backyard fence.
- When it lit, it was not the rocket that lifted off.
- It was the fence.

**The team, the book, the failures**
- Homer and five friends called themselves the Big Creek Missile Agency.
- Their chemistry and physics teacher, Miss Riley, found them a real engineering book, Principles of Guided Missile Design.
- Even so, by Homer's own count, their first eleven rockets failed.
- Some burst apart. Others just lay on their side and spat fire.
- And one bounced off a tree, and chased them through the woods.

**The puzzle**
- A rocket that goes up is one thing. A rocket that goes up straight is a harder puzzle.
- So why does one rocket fly like an arrow, while another loops and tumbles?

**The obvious answer: more power**
- The obvious answer is more power. A stronger push should hold it on course.
- But the engine's push runs along the rocket's own body.
- Wherever the nose points, the push goes with it.
- A bigger motor only makes a crooked flight go faster.

**Two special points**
- To see what really steers a rocket, we need two special points.
- The first is the centre of gravity, the point where the whole rocket balances.
- If anything twists the rocket in flight, it turns about this point.
- The second point is the centre of pressure.
- Imagine the air pushing on the rocket's side. This is where all that push acts, on average.
- One simple way to find it is to trace the rocket's outline on card, cut it out, and find where the flat cut-out balances.
- The fins add a lot of side area at the back, so they pull this point backwards.

**The gust: stable and unstable**
- Now imagine a gust tips the nose a little.
- The air now pushes on the rocket's side, at the centre of pressure.
- If the centre of pressure is behind the centre of gravity, that push swings the tail back.
- That brings the nose back into line.
- It is the same trick that turns a weather vane to face the wind.
- But if the centre of pressure is ahead of the centre of gravity, the same push turns the nose further away.
- Each tilt makes a bigger tilt, and the rocket goes head over heels.

**The rule as torque**
- The turning push is simply the side force times the gap between the two points.
- Which way it turns depends only on which point is in front. So the whole rule fits on a card.
- One guide for model rockets asks for a gap of at least half the rocket's width.
- There are two ways to get there. Bigger fins, set further back, or a little extra weight in the nose.

**Two flights, computed**
- Here are two rockets with the same body, and the same motor. Only the fins are different.
- Small fins. The centre of pressure sits ahead, and the rocket turns over.
- Big fins. The centre of pressure sits behind. The rocket wobbles, and then it settles.

**Auk xxxi, may 1960**
- Homer's team kept at it for more than two years.
- In May 1960, they launched Auk Thirty-One. Like all their rockets, it was named after the great auk, a bird that could not fly.
- It stood just over five feet tall, with aluminum fins bolted to its base, and a steel nozzle made in the mine's machine shop.
- At least a hundred miners and their families came to watch.
- By the team's own estimate, worked out with homemade theodolites and trigonometry, it rose nearly four miles.

**Afterwards**
- That year, Homer took their work to the National Science Fair, and won a gold medal.
- He later became a NASA engineer, and trained astronauts.
- His memoir, Rocket Boys, came out in 1998, and was made into the film October Sky.

**Today**
- The same rule still decides whether a model rocket flies straight.
- Large rockets, like the Atlas and the Titan, often fly without fins. Instead, they swivel their engine nozzles to stay pointed the right way.

**Try it yourself**
- Try it yourself. You need paper, tape, scissors, a pencil and a drinking straw.
- Roll a strip of paper round the pencil into a tube, tape it, and seal the top end with tape.
- Make three of them. Give one no fins, one tiny fins, and one big fins at the back.
- Balance each one on your finger, and mark the centre of gravity.
- Then trace its outline on card, cut it out, and balance that, to mark the centre of pressure.
- Predict which ones will fly straight. Then slide each one onto the straw, and blow sharply.
- Change the fins until the centre of pressure moves behind the centre of gravity, and watch what happens.
- And launch real rocket motors only with an adult, using a proper model rocket kit.

**Close**
- Homer Hickam's rockets began with a fence that flew.
- They ended nearly four miles up, because a group of teenagers learned where two points belong.

## Short

- In 1957, a fourteen-year-old in a West Virginia coal town set out to build a rocket.
- By Homer Hickam's own count, his team's first eleven rockets failed.
- One bounced off a tree, and chased them through the woods.
- Here are two rockets with the same body, and the same motor. Only the fins are different.
- One turns over and tumbles. The other wobbles, and then it settles.
- The answer lies in two hidden points on every rocket.
- So which two points? And how did a group of coal-town teenagers send a rocket nearly four miles up?
- The full story is on the channel.

## On screen, illustrative or computed

- Homer Hickam's portrait is a stylised silhouette, not a likeness. Coalwood, the crowd, Sputnik's path, the fence,
  the tree chase, the medal and the big rocket are stylised or schematic, and labelled so.
- The two diagram rockets are real calculations: same body (tube 4.8, nose 1.2, radius 0.3, so one width is 0.6) and
  same masses (tube 1.0, nose 0.4, motor 0.6 near the tail); only the fins differ. Centre of pressure by the cut-out
  method (the centroid of the side outline, NASA Glenn and Estes); centre of gravity from the masses. Small fins: the
  centre of pressure is 0.25 of a width ahead of the centre of gravity (unstable); big fins: 0.58 of a width behind
  (stable, above Estes's half-width rule of thumb). No fins: 0.54 ahead. All asserted in the episode file.
- The two flights use a simplified pitch model, labelled on screen: a'' = -K x margin x sin(a) - C x a', the same
  5-degree gust for both, K = 47, C = 1.6, the heading taken from the tilt. It shows the qualitative behaviour (the
  small-fin rocket passes 90 degrees within 1.4 s; the big-fin rocket wobbles and settles below 1 degree), not
  the flight of any real rocket.
- The theodolite triangle (h = d tan theta) shows the method only; the team's real angles and baseline are not used.

## Decisions

- Title "Hickam's Wild Rockets" (name plus hook, per Style Notes); the "wild" is Hickam's own account of failures.
- The one core idea is stability (centre of pressure behind centre of gravity). Thrust gets one short scene, as the
  "obvious answer" that fails, because a fixed motor pushes along the body wherever it points.
- Hickam's article does not say which failures were caused by poor fins, so the video does not claim it; it only
  says that rockets flying wild is the puzzle, and that Auk XXXI had aluminum fins bolted to its base.
- Left out: Miss Riley's death and age (not in the sources read tonight; the Style Notes ask for care with deaths, so
  better to tell it in a version where it can be checked); the "Cape Coalwood" name (one source only); the fair's
  location; the zinc-and-sulfur propellant details beyond the article; "zincoshine".
- Names: the team is named as in Hickam's 1995 article (Billy Rose, Jimmy Carroll); e-WV gives Willie Rose and
  Jim O'Dell Carroll; the card uses "Jimmy O'Dell Carroll". The teacher is "Miss Riley" (Freda in the article,
  Freida Joy in e-WV).
- The medal: e-WV says "top prize", ASME "gold", the Encyclopedia of Alabama "gold and silver medals in propulsion";
  the narration says "a gold medal".
- "Nearly four miles" is said as the team's own estimate.
- Try it yourself: the Idea's card rocket made safe and cheap as a paper straw rocket (no motors), with the balance
  and cut-out tests; real motors only with an adult and a proper kit (the Idea's safety note).

## Sources

1. H. H. Hickam Jr., "The Big Creek Missile Agency", *Air & Space* (March 1995): Sputnik, aged 14, townspeople out
   to watch; Coalwood a miners' town of about 1,200; the flashlight case and 30 cherry bombs on the backyard fence,
   "it wasn't our rocket that lifted off, but the fence"; the six boys; "Big Creek Missile Agency"; Miss Riley and
   *Principles of Guided Missile Design*; "Our first 11 rockets failed"; blow up or lie on its side and spew; the
   rocket that ricocheted off a tree and chased them through the woods; the great auk; Auk XXXI, May 1960, just over
   five feet tall, 1.75 inches wide, aluminum fins bolted to the base, steel converging-diverging nozzle made in the
   mine machine shop; at least a hundred miners and families; theodolites, trigonometry, nearly four miles.
   https://www.smithsonianmag.com/air-space-magazine/the-big-creek-missile-agency-85069719/
2. e-WV: The West Virginia Encyclopedia, "Homer Hickam" (rev. 2024): born 1943 in Coalwood; father the mine
   superintendent; Sputnik 4 October 1957; top prize at the 1960 National Science Fair; NASA 1981-1998; *Rocket
   Boys* 1998; *October Sky* 1999. https://www.wvencyclopedia.org/entries/101
3. Encyclopedia of Alabama, "Homer Hickam" (2024): gold and silver medals in propulsion at the 1960 National Science
   Fair; Marshall Space Flight Center 1981-1998. https://encyclopediaofalabama.org/article/homer-hickam/
4. ASME, "The Man Who Lived October Sky" (2012): gold at the 1960 National Science Fair; joined NASA at 38; trained
   astronauts. https://asme.org/topics-resources/content/the-man-who-lived-october-sky
5. NASA Glenn, Beginner's Guide to Aeronautics, "Rocket Stability Condition": centre of pressure below the centre of
   gravity; add nose weight or fin area; swing test; full-scale rockets such as Delta, Titan and Atlas pivot their
   nozzles instead of using fins. https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/conditions-for-rocket-stability/
6. NASA Glenn, "Rocket Stability": the rocket rotates about its centre of gravity; restoring force.
   https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/rocket-stability
7. NASA Glenn, "Rocket Center of Pressure": the cardboard cut-out method and why it works.
   https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/rocket-center-of-pressure/
8. V. Estes, "Rocket Stability" (handout, UW ENGR 100): fins larger or further back move the centre of pressure
   rearward; cut-out balanced on a knife edge; at least one half the diameter (calibre) of separation; the weather
   vane; an unstable model goes "head over heels".
   https://courses.washington.edu/engr100/All_Sections/Rocket/HTML%20Handouts/01d_hnd_Rocket_Stability.htm
9. NASA Glenn K-12, "Model Rocket Stability" (T. Benson): restoring and de-stabilizing torques.
   https://www.grc.nasa.gov/www/k-12/VirtualAero/BottleRocket/airplane/rktstab.html
