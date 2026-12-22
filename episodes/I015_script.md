# I015 The Hiss That Was the Big Bang

Story after Jon Gertner, *The Idea Factory: Bell Labs and the Great Age of American Innovation* (Penguin Press, 2012),
credited for the story; the book was not consulted directly (no copy in the workspace). Every fact below was checked
against the sources at the end; numbers are asserted in the scene file.

Scene file: `episodes/I015_big_bang_hiss.py` (scenes `BigBangHiss`, `BigBangHissShort`, `BigBangHissShortSafeCheck`,
`BigBangHissReelCover`, `BigBangHissThumb`, `BigBangHissThumbB`). Voice speed 0.93, no per-line overrides.
65 narration lines, 1479 words (version 3).

## Version 3.1 (2026-12-22)

The owner spotted a glitch at about 7:08-7:10: Earth jumped about 70 px along its orbit when its fade-in ended, and
the arrows jumped about 48 px when theirs ended (a fade pauses an always_redraw object's own updates while the orbit
angle kept advancing), plus a 0.6 s fully still gap before the solar system appeared. Fixed in the scene file by
holding Earth still until both fades finish and then ramping its orbit up over a second, and by fading the solar
system in during the breath before the line; no durations changed. Only 7:07.7-7:16.7 was re-rendered (manim -n) and
spliced into the v3 video with ffmpeg; frames outside the window match v3 (mean difference 0.1 of 255, re-encoding
only), the soundtrack is byte-identical, the narration check still passes (65 of 65, 142 WPM) and loudness is
-16.0 LUFS. Video on video/I015-20261222-v3-1.

## Version 3 (2026-12-22, owner's second review in the run's session)

Changes from version 2 (video/I015-20261222-v2): nothing freezes during pauses any more (a time-based updater keeps
every frame rendering, so the noise traces and particles move continuously); the horn turns with a slow, steady
camera drift instead of a quick swing at "a twenty-foot horn"; "so hot" now starts its own sentence ("It was so hot
that atoms couldn't hold together."); the fog chapter is rebuilt: a 3D region of space with galaxies at fixed
places, shrinking as the clock runs backward and turning hot, a zoom into the hot gas, labels for free electrons and
for light scattered again and again with one light particle's zigzag traced, a fast-forward timeline from one second
to 400,000 years (time marks only, log scale), electrons that settle onto orbits and keep circling ("electron orbits
drawn schematically"), and Earth on its orbit in a schematic solar system with the light converging on it, then a
pull-back to the sphere where the fog cleared; the "everywhere" line is split in two ("That's why the hiss came from
everywhere, at every hour and in every season." / "We're sitting inside the leftover light of that fog, and it
reaches us from every side."); the outro is the new standard line: "If you enjoyed this story, please like the
video, and subscribe for more of the lesser-known human stories behind science, engineering and math."

## Version 2 (2026-12-22, owner's review in the run's session)

Changes from the 2026-12-20 draft (video/I015-20261220): the 2D cone drawing is replaced by a 3D horn-reflector
built from the real proportions (Wikipedia, Holmdel Horn Antenna: 50 ft long, 20 x 20 ft aperture, aluminum,
30 ft elevation wheel round the midsection, 30 ft circular turntable track, receiver cab at the narrow end, curved
reflector a segment of a paraboloid), with a new labelled anatomy beat; the hot/cold noise trace now visibly grows
and shrinks with the temperature; the joint taping is shown on the 3D horn's real panel joints; "scooped" sits
clear of the call arc; the blackbody axis arrow no longer covers the 100 mm label; the charger box fits its word;
reworded lines: the noise-budget opener, "give or take one degree", "The answer came by way of a conversation",
"side by side", "run Penzias and Wilson's hunt yourself", and "Be honest about what's left".

## Result (first draft, 2026-12-20)

Episode 10:02 (62 narration lines, 1,388 words; narration check 62 of 62 in order; paced 141 WPM; cue drift median
120 ms, worst 519 ms; last line ends at 9:49, then a 13.1 s end-screen tail). Short / Reel 0:28 (3 lines, 58 words;
3 of 3; paced 145 WPM). Video branch: `video/I015-20261220`. Music: default at -46 LUFS.

## Shape (SCRIPT_STYLE.md arc)

1. **Cold open:** a quiet antenna pointed at empty sky hears a hiss that never changes; the question (where is the
   noise coming from?) comes before the names, the place or the date.
2. **Naive attempt:** the noise budget. Atmosphere (about 2.3 K) plus walls and ground (about 1 K) should give a
   little over 3 K; the horn reads about 3.5 K more. The suspects are ruled out one by one: New York City, the Milky
   Way, the Sun and the seasons, the 1962 high-altitude nuclear test, and the antenna itself (the pigeons and the
   spring 1965 cleaning).
3. **Toy-model warm-up:** a warm wire's jiggling electrons, noise power rising in step with temperature
   (P = kTB), why engineers measure noise in kelvin, and the liquid-helium cold load with its switch.
4. **Turning point:** Burke, Peebles and Dicke; the fog of the early universe clearing about 400,000 years after the
   Big Bang at nearly 3,000 degrees; the stretch of about a thousand times; 3,000 / 1,000 = about 3; the blackbody
   curve (one point at 7.35 cm, then COBE's whole curve), 2.725 K today; the Nobel prizes of 1978 and 2006 and the
   ripples of about a hundred-thousandth of a degree.
5. **Callback:** Try it yourself with a radio between stations (a noise budget by ear), then the horn again, with
   the light arriving from every direction; one calm subscribe line and the 13 s end-screen tail.

## Narration

### The Hiss
Point a very quiet antenna at an empty patch of sky, and it should hear almost nothing. This one heard a faint, steady hiss.
Turn it to another patch of sky, and the hiss is still there. Day or night, summer or winter, it never changes.
If the sky is empty, and the antenna is quiet, then where is that noise coming from?
The answer was the oldest light in the universe. But that's not where the story starts. The two men who found it spent about a year trying to scrub it out of their antenna.
The men were Arno Penzias and Robert Wilson, radio astronomers at Bell Labs in Holmdel, New Jersey. Their antenna was a twenty-foot horn.
It was built in 1960, for signals bounced off a balloon satellite called Echo.
Radio waves enter a square opening, bounce off a curved reflector, and travel down the horn. At its narrow end, they reach a receiver in a small cab.
The whole structure turns on a circular track, and a big wheel tilts the opening up and down the sky.
By 1963, the satellite work was done, and the horn was free. Penzias and Wilson wanted to turn it on the sky, to measure faint radio signals from space.
To do that, they had to know exactly how much noise their own equipment made. And that's where the trouble started.

### Noise in Degrees
Here's the idea we need. Anything warm is full of jiggling electrons, and jiggling charges send out a little radio noise.
Heat it up, and the jiggling gets stronger, so the noise gets louder. Cool it down, and the noise fades.
In fact, the noise power rises in step with the temperature. Double the temperature, and you double the noise.
So radio engineers do something clever. They measure noise in degrees.
They count from absolute zero, the coldest anything can be, in a unit called the kelvin. Room temperature is about three hundred kelvin.
Penzias built a reference to compare against. It sat in a bath of liquid helium, only a few degrees above absolute zero, so its noise was tiny and known.
A switch flipped the receiver back and forth between the sky and the cold load. Any difference between the two would show up on the receiver.
So let's build the antenna's noise budget, with the opening facing straight up. The first item is the atmosphere. It glows faintly, and that's worth a little over two kelvin.
The antenna's own walls and the ground nearby add about one more. So the budget comes to a little over three kelvin.
What they measured was more than that, by about three and a half kelvin. The figure was uncertain by about a degree either way, but the extra noise never went away.
Three and a half degrees is a tiny amount of energy. So why didn't they simply ignore it?
Because a careful measurement can't have a leftover nobody understands. Either the antenna was faulty, or something out there was real.

### The Suspects
So they went hunting, one suspect at a time. First, New York City, with all its radio noise, sits not far away, just beyond the horizon.
They pointed the horn toward the city and around the horizon. The hiss didn't follow the city.
Next, our own galaxy, the Milky Way. But the hiss came just as strongly from directions far away from it.
What about the Sun and the planets? As the Earth swung around the Sun through the seasons, the hiss didn't budge.
There was a stranger suspect too. In 1962, a high-altitude nuclear test had filled space near the Earth with charged particles, and they were slowly draining away.
If those particles were the cause, the hiss should gradually fade. But a year later, it hadn't changed at all.
That left the antenna itself. And inside the horn, they found a pair of pigeons.
The birds had been roosting in the narrow end of the horn. Wilson later described what they'd left behind as a white material familiar to all city dwellers.
The pigeons were trapped and removed, though they kept flying back. The droppings were cleaned out, and the hiss dropped only a little.
In the spring of 1965, they cleaned the whole horn and taped over its riveted joints with aluminum. Again, it made only a small difference.
So the hiss wasn't coming from the antenna, or the city, or the galaxy. Where else is there?

### The Phone Call
Help came from an ordinary chat between colleagues. Penzias told a fellow radio astronomer, Bernard Burke of M.I.T., about the noise he couldn't explain.
Burke had heard about a theorist at Princeton, Jim Peebles. Peebles had worked out that the early universe should have left a glow, still filling space today.
Penzias called Peebles's boss, Robert Dicke. Dicke's group was preparing an experiment to search for exactly that glow.
As the story is usually told, Dicke hung up the phone and told his colleagues they'd been scooped.
In July 1965, the two groups published their papers together, in the same issue of the Astrophysical Journal. One letter gave the measurement, and the other explained what it might mean.

### The Fog
Here's how a glow from the early universe ends up as a hiss in New Jersey. To see the connection, we'll run the clock backward.
The universe is expanding, so in the past everything was packed closer together. And squeezed gas heats up, like the air in a bicycle pump.
Go back far enough, and the universe was a hot, glowing gas. It was so hot that atoms couldn't hold together. Electrons and nuclei flew around separately.
Free electrons are very good at scattering light. Light couldn't travel far before bouncing off one, so the universe was like a fog.
Then, about four hundred thousand years after the Big Bang, the gas had cooled to nearly three thousand degrees. Electrons settled onto nuclei, and atoms formed.
Atoms barely scatter that light. So the fog cleared, and the light flew off in every direction. It's been flying ever since.
That's why the hiss came from everywhere, at every hour and in every season.
We're sitting inside the leftover light of that fog, and it reaches us from every side.

### The Curve
But here's the puzzle. That light left a gas at nearly three thousand degrees.
So why does that same light, arriving today, look like just a few degrees?
While the light has been traveling, space itself has stretched. Since the fog cleared, the universe has grown about a thousand times.
The light's waves have stretched with it, each one about a thousand times longer. And longer waves mean cooler light.
Divide nearly three thousand degrees by a thousand, and you land at about three. That's the hiss in the horn.
There's one more test, and it's the strongest. Light from a hot, glowing body has a very particular shape across its wavelengths, called a blackbody spectrum.
Heat or cool the body, and the whole curve slides, but it keeps the same shape. The cosmic glow should have exactly this shape.
Penzias and Wilson had measured just one point, at waves about seven centimeters long, far out on the curve's tail.
In 1989, NASA launched a satellite called COBE to measure the whole curve. It found a blackbody, matching the prediction to about fifty parts in a million.
Today, that glow is measured at just under two and three quarter kelvin.
Penzias and Wilson shared the Nobel Prize in physics for 1978. In 2006, the prize went to John Mather and George Smoot, for the curve and its tiny ripples.
Those ripples are about a hundred-thousandth of a degree. Cosmologists see in them the first hints of where galaxies would later form.

### Try It
Here's a way to repeat their search at home, with nothing more than a cheap radio. Tune it between stations, turn the volume up, and capture the hiss with your phone.
Then change one thing at a time. Pull in the antenna, then stretch it out. Move the radio next to a laptop charger, then far away from everything.
Write down every suspect, and cross off each one that doesn't change the hiss. That's a noise budget, done by ear.
Some hiss will remain whatever you do. Most of it comes from your radio's own warm electronics. Hearing the Big Bang took a horn, a maser and a bath of liquid helium.

### The Horn
So the next time a radio hisses between stations, think of that horn in New Jersey. Two men scrubbed it clean and chased off the pigeons, and the hiss stayed.
It stayed because it wasn't in the horn at all. It was the light of the early universe, arriving from every direction at once.
If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.

## Short

In 1964, two astronomers at Bell Labs couldn't get rid of a hiss in their antenna. It came from every direction, day and night.
They ruled out the city, the galaxy and the Sun. They even evicted a pair of pigeons from the horn.
The hiss stayed. So what was it? The full story is on the channel.

## Try it yourself

Tune a cheap AM or FM radio between stations, turn the volume up and capture the hiss with a phone. Change one thing
at a time (antenna pushed in or pulled out, the radio next to a laptop charger or far from everything, a hand on the
antenna, another room) and write down which changes alter the hiss. Most of what remains is the radio's own warm
electronics: hearing the cosmic background took a cooled maser receiver, a horn and a liquid-helium reference.

## Fact check

| Claim in the narration | Source |
|---|---|
| Penzias and Wilson, radio astronomers at Bell Labs, Holmdel, New Jersey; 20-foot horn | Wilson, Nobel lecture (1978); APS Historic Site: Holmdel Horn Antenna |
| Built in 1960 for signals bounced off the Echo satellite | Wilson, Nobel lecture; APS News (July 2002) |
| By 1963 no longer needed for satellite work; prepared for radio astronomy | Wilson, Nobel lecture |
| Used for the discovery in 1964 and 1965 | APS Holmdel page; Wikipedia, Discovery of CMB |
| Liquid-helium cold load (4.2 K bath), switch between antenna and cold load | Wilson, Nobel lecture |
| Atmosphere about 2.3 K, walls and ground about 1 K (0.9 K in the paper) | Wilson, Nobel lecture; Penzias and Wilson (1965) via Wikipedia |
| Excess about 3.5 K, maximum error about 1 K (lecture: 3.4 +- 1 K) | Penzias and Wilson (1965); Wilson, Nobel lecture |
| Isotropic, free of seasonal variation | Penzias and Wilson (1965), quoted in Wilson's lecture |
| New York City, the horizon, the Milky Way, discrete sources and the solar system ruled out | Wilson, Nobel lecture |
| 1962 nuclear test radiation ruled out because the excess was unchanged after about a year | Wilson, Nobel lecture |
| Pigeons roosting in the narrow part of the horn; "a white material familiar to all city dwellers"; only a small reduction after cleaning | Wilson, Nobel lecture (quotation verbatim) |
| Pigeons trapped; kept flying back | APS News (2002); APS Holmdel page |
| Spring 1965: horn cleaned, aluminum tape over riveted joints, only a minor reduction | Wilson, Nobel lecture |
| Penzias talked with Bernard Burke of MIT, who knew of Peebles's work; Penzias called Dicke | Wilson, Nobel lecture; Wikipedia |
| Dicke's group preparing its own experiment | APS Holmdel page ("about to design an experiment"); Wilson lecture (Roll and Wilkinson) |
| "Scooped": wording differs between sources ("We've been scooped" / "well boys, we've been scooped"), so the narration says "as the story is usually told" and reports it indirectly | APS News (2002); APS Holmdel page |
| Side-by-side letters, Astrophysical Journal, July 1965 | Wilson, Nobel lecture; Wikipedia (ApJ 142, 414-419 and 419-421) |
| About 400,000 years after the Big Bang; universe about a thousandth its present size | NASA Imagine the Universe, "A foggy universe" |
| Nearly 3,000 degrees when the light was emitted | Nobel Foundation, 2006 press release ("almost 3,000 degrees") |
| COBE launched 1989; blackbody to a precision of 50 parts per million | NASA, J. Mather, "Measuring the Big Bang with the COBE satellite"; Nobel 2006 press release |
| 2.725 K today (narrated "just under two and three quarter kelvin") | Fixsen (2009), 2.72548 +- 0.00057 K |
| Nobel Prize 1978 (Penzias and Wilson, shared with Kapitsa for other work); 2006 Mather and Smoot; variations about a hundred-thousandth of a degree | Nobel Foundation; Wikipedia |
| 7.35 cm wavelength (4,080 MHz) | Wilson, Nobel lecture; paper title |
| (v2) Waves enter a square opening, reflect off a curved reflector, run down the horn to a receiver in a cab at the narrow end; the structure turns on a circular track and a big wheel changes the elevation; 50 ft aluminum horn, 20 ft aperture | Wikipedia, Holmdel Horn Antenna |
| (v2) Same issue of the Astrophysical Journal | Wikipedia (ApJ 142, 414-419 and 419-421, July 1965) |

Left out because no fetched source confirmed it: a share of old TV static from the background; the exact Dicke
wording; pigeons being mailed away; the date of the phone call; Ken Turner's role; the 1948 Alpher-Herman prediction.
"Cosmologists see in them the first hints of where galaxies would later form" is the mainstream interpretation and is
worded as an interpretation.

On screen: the horn, the switch, the budget bars, the fog and the sky map are schematic; the blackbody curve is
computed from Planck's law at the stated temperatures; the COBE points are an illustration (labelled), not the data.

## Sources

- Robert W. Wilson, "The Cosmic Microwave Background Radiation", Nobel lecture, 8 December 1978:
  https://nobelprize.org/prizes/physics/1978/wilson/lecture (PDF copy read:
  https://122.physics.ucdavis.edu/course/cosmology/sites/default/files/files/CMB/Wilson-nobel-lecture.pdf)
- A. A. Penzias and R. W. Wilson, "A Measurement of Excess Antenna Temperature at 4080 Mc/s", Astrophysical Journal
  142, 419 (1965): https://ui.adsabs.harvard.edu/abs/1965ApJ...142..419P/abstract
- APS News, "This Month in Physics History: Discovery of the Cosmic Microwave Background" (July 2002):
  https://www.aps.org/apsnews/2002/07/discovery-cosmic-microwave-background
- APS Historic Sites, Holmdel Horn Antenna: https://www.aps.org/funding-recognition/historic-sites/holmdel-horn-antenna
- Wikipedia, Discovery of cosmic microwave background radiation:
  https://en.wikipedia.org/wiki/Discovery_of_cosmic_microwave_background_radiation
- NASA Imagine the Universe, "A foggy universe":
  https://imagine.gsfc.nasa.gov/observatories/satellite/wmap/foggy_universe.html
- Nobel Foundation, press release, Nobel Prize in Physics 2006: https://www.nobelprize.org/prizes/physics/2006/press-release/
- J. Mather, "Measuring the Big Bang with the COBE satellite", NASA:
  https://science.nasa.gov/missions/explorer/measuring-the-big-bang-with-the-cobe-satellite
- D. J. Fixsen, "The Temperature of the Cosmic Microwave Background" (2009): https://arxiv.org/abs/0911.1955
- Wikipedia, Holmdel Horn Antenna (dimensions, mounting, cab; version 2 drawing): https://en.wikipedia.org/wiki/Holmdel_Horn_Antenna
