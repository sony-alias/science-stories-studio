# I016 The First Practical Solar Cell

Story after Jon Gertner, *The Idea Factory: Bell Labs and the Great Age of American Innovation* (Penguin Press, 2012),
credited for the story; the book was not consulted directly (no copy in the workspace). Every fact below was checked
against the sources at the end; numbers are asserted in the scene file.

Scene file: `episodes/I016_solar_cell.py` (scenes `SolarCell`, `SolarCellShort`, `SolarCellShortSafeCheck`,
`SolarCellReelCover`, `SolarCellThumb`, `SolarCellThumbB`). Voice speed 0.93, no per-line overrides.
59 narration lines, 1,326 words.

## Result

Episode 9:41 (59 narration lines, 1,326 words; narration check 59 of 59 in order; paced 140 WPM; cue drift median
106 ms, worst 550 ms; last line ends at 9:28, then a 13 s end-screen tail). Short / Reel 0:29 (3 lines; 3 of 3; paced
143 WPM). Video branch: `video/I016-20261221`. Music: default at -46 LUFS.

## Shape (SCRIPT_STYLE.md arc)

1. **Cold open:** a razor-blade-sized strip of silicon in sunlight turns a toy wheel with no fuel and no wire; the
   question (how does a sliver of crystal turn light into electricity?) comes before any name or date. Becquerel
   (1839) shows the effect is old; the problem is *how much*. Then Daryl Chapin at Bell Labs, 1953.
2. **Naive attempt:** Chapin's need (telephone equipment in remote, humid places where dry cells degrade), the
   options he weighed, and selenium at about one percent: a hundred units of sunlight in, one out.
3. **Toy-model warm-up:** one photon, one electron. The band gap as a shelf (infrared passes through, red and blue
   clear it and lose the excess as heat), the hole, and recombination: freeing electrons is easy, getting them out is
   the bottleneck.
4. **Turning point:** Ohl's cracked silicon (1940) and the p-n junction; building one (n-type, p-type, the emptied
   border, the fixed charges and the field as a slope, the one-way gate, the wire); Fuller's gallium silicon and
   Pearson's lithium dip; lithium wandering; arsenic silicon with a boron layer under 1/10,000 inch; contacts;
   April 1954 at Murray Hill, about 6 %, the Ferris wheel and radio transmitter; trade-offs: cost, uses where nothing
   else would do (Americus telephone relay, Vanguard 1, small electronics), the single-junction limit, over 40 % today.
5. **Callback:** Try it yourself with a small panel and a multimeter, then Chapin's telephone line again with a
   panel on the pole that only needs the sky; one calm subscribe line and the 13 s end-screen tail.

## Narration

### The Strip
Here's a strip of silicon about the size of a razor blade. It has no fuel, no moving parts, and no wire running back to a power station.
Put it in the sunlight, and an electric current flows out of it. It's enough to keep a small toy wheel turning, all on its own.
So how does a sliver of crystal turn light into electricity?
People had known for more than a century that light can make a little electricity. In 1839, the French physicist Edmond Becquerel saw a small voltage appear when light fell on metal plates in a liquid.
The trouble was never whether light could make a current. It was how much. And in 1953, at Bell Labs, that question landed on the desk of an engineer named Daryl Chapin.

### One Percent
Chapin was trying to power telephone equipment in remote, humid places. Out there, ordinary dry cell batteries degraded far too quickly.
He weighed other options, from small thermoelectric generators to tiny steam engines. Then he tried sunlight.
The best light-to-electricity devices of the day were selenium cells. At best, they turned about one percent of the sunlight that hit them into electrical power.
Let's see what that means. Picture a hundred units of sunlight landing on the cell. Ninety-nine of them never become electricity at all.
Chapin worked to make a better selenium cell, and it didn't work. At that rate, a panel big enough to run his equipment would have to be very large.
So what happens to the other ninety-nine units of sunlight?

### One Photon
To answer that, let's shrink the problem down to one particle of light, called a photon, and one electron inside the crystal.
In silicon, each electron is held in the bonds between atoms. To carry a current, it has to be knocked loose, up to a higher energy, where it's free to move.
Picture it as lifting a heavy ball up onto a shelf. The height of that shelf is a fixed amount of energy. It's called the band gap.
If a photon has less energy than the gap, it can't lift the electron at all. It passes straight through the silicon.
If it has more, the electron jumps up, and the extra energy is shaken off as heat. Only the height of the shelf is ever kept.
In silicon, that shelf is about as high as the energy of infrared light, just beyond what our eyes can see.
Red light clears the shelf with a little to spare. Blue light clears it easily, and wastes the rest as heat.
But here's the real catch. Even once the electron is free, it leaves a gap behind in the bonds, a missing electron called a hole.
The free electron wanders, and sooner or later it falls back into a hole. Its energy turns into heat, and no current ever leaves the crystal.
That's the bottleneck. Light can free electrons easily. What's hard is getting them out before they fall back.

### The Junction
The way out had turned up by accident, in 1940. A Bell Labs researcher, Russell Ohl, was testing a silicon sample with a crack in the middle.
The crack marked a border between two regions with different impurities. On one side the silicon was doped positive, and on the other, negative.
Ohl had made a p-n junction without meaning to. His cell was about one percent efficient, no better than selenium.
So what does a junction actually do inside the crystal?
Let's build one. Add a trace of an element like arsenic to silicon, and you get spare electrons that can move around. That's called n-type.
Add a trace of boron instead, and you get missing electrons, holes, that can move too. That's p-type.
Now press the two together. Near the border, spare electrons drift across and fill holes, and the region between empties out.
That leaves a fixed charge on each side, and between them an electric field. It acts like a slope, always pointing the same way.
Now let a photon free an electron near that border. The field sweeps the electron to the n side, and the hole to the p side, before they can meet again.
Connect a wire from one side to the other, and the electrons flow around it, back to the holes. That flow is the current.
So the junction is the one-way gate the crystal was missing. And it has to sit close to the surface, because light fades as it goes deeper into the silicon.

### The Recipe
Meanwhile, two other Bell Labs scientists were working with silicon. They were Calvin Fuller, a chemist, and Gerald Pearson, a physicist.
Fuller gave Pearson a piece of silicon containing gallium. Pearson dipped it in lithium, which made a junction close to the surface.
Then he connected a meter and shone a light on it. To their surprise, the needle jumped.
Pearson went to Chapin and told him to stop working on selenium. Chapin switched to silicon.
Their first problem was that lithium wouldn't stay put. Even at room temperature, it crept deeper into the silicon, and it carried the junction away from the light.
So they changed the recipe. They started with silicon containing arsenic, and they treated its surface with boron gas.
The boron formed a layer less than one ten-thousandth of an inch thick. That's far thinner than a human hair.
Getting good electrical contacts onto the silicon was another struggle. But with the arsenic and boron cells, they finally managed it.

### The Unveiling
Bell Labs announced the solar cell in April 1954, at Murray Hill, New Jersey.
A panel of the new cells turned a small toy Ferris wheel. It also powered a radio transmitter.
The cells turned about six percent of the sunlight into electrical power. That's roughly fifteen times better than the earlier devices.
Back to our hundred units of sunlight. Selenium kept about one of them. The silicon cell kept six.
The New York Times carried the story on its front page. The paper wrote that the silicon cell may mark the beginning of a new era.
Bell's scientists believed the figure could be raised to ten percent. By one estimate, cells covering a square yard could produce about fifty watts.

### The Limits
But the cells were expensive to make. For years, they made sense only in places with no other practical way to get electrical power.
One of the first field trials powered a rural telephone relay in Americus, Georgia. That was exactly the kind of job Chapin had in mind.
In 1958, Vanguard 1 became the first satellite powered by sunlight. Within a few years, solar cells were common on satellites.
They also found a niche in small electronics, like transistor radios.
So why not keep improving silicon until it keeps all hundred units?
Go back to the shelf. Photons below the gap pass straight through, and photons above it waste their extra energy as heat.
Sunlight is a mix of every color, so a single junction always loses some at both ends. Today, the best research cells have passed forty percent.

### Try It
You can test the junction yourself, with a small solar panel and a cheap multimeter. Measure its voltage and its current in full sun, in shade, and under a desk lamp.
Then cover part of it with card, or tilt it away from the light, one step at a time. Write down both readings, and see which one changes most.
Every reading tells the same story. Each photon that clears the gap near the junction can push one electron around your circuit.

### The Sky
Chapin wanted a power source for telephone equipment far from any wire, in places where batteries failed. What he got was a strip of silicon that only needed the sky.
Most solar panels on roofs today still work the same way. A junction sits close to the surface, waiting for the next photon.
If this breakdown earned a like, subscribe for more engineering stories from first principles.

## Short

In 1953, Daryl Chapin at Bell Labs needed power for telephone equipment in remote places. The best solar cells of the day kept only about one percent of the sunlight.
Then two colleagues tried a sliver of silicon treated with lithium. Under a light, the meter jumped.
What was hiding inside that crystal? The full story is on the channel.

## Try it yourself

Connect a small hobby solar panel to a cheap multimeter. Measure its open-circuit voltage and its short-circuit current
in full sun, in shade and under a desk lamp. Then cover part of the panel with card, or tilt it away from the light a
step at a time, write down both readings each time, and see which one changes most. (The video deliberately doesn't
give the numbers: they depend on the panel.)

## Fact check

| Claim in the narration | Source |
|---|---|
| 1839: Becquerel, two metal plates in a conducting fluid, a small voltage under light | EBSCO Research Starters, "Bell Scientists Develop the Photovoltaic Cell" |
| 1953: Chapin seeking power for telephone systems in remote humid locations where dry cells degraded too quickly | APS News (April 2009); Wikipedia, Daryl Chapin ("humid areas such as the tropics") |
| Chapin also considered thermoelectric generators and small steam engines | Wikipedia, Daryl Chapin |
| Chapin called "engineer" | APS News (Wikipedia calls him a physicist; the narration follows APS) |
| Selenium cells about one percent or less | APS ("less than one percent", Fritts); EBSCO ("about 1 percent") |
| Chapin's attempts to improve selenium failed | EBSCO ("unsuccessful"); APS ("too inefficient") |
| Photon must exceed the band gap; lower-energy photons pass through; the excess above the gap becomes heat | Wikipedia, Theory of solar cells; TU Graz, PHT.301 solar cell notes |
| Silicon band gap 1.12 eV (on screen); about 1,100 nm, infrared (computed: 1239.84 / 1.12 = 1,107 nm) | Wikipedia, Theory of solar cells; computed in the scene file |
| Electron-hole pair; recombination releases heat; the field in the space-charge region separates the pair | Penn State EME 812, 4.2 P-N Junction; TU Graz |
| Light intensity decays with depth (Beer-Lambert) | TU Graz |
| 1940: Ohl, a silicon sample with a crack; one side positively and the other negatively doped; an accidental p-n junction; about one percent efficient | APS News (2009) |
| Fuller a chemist, Pearson a physicist; Fuller's silicon with gallium; Pearson dipped it in lithium, making a p-n junction; the ammeter jumped "to their surprise" | APS News (2009); Wikipedia |
| Pearson told Chapin to stop working on selenium; Chapin switched | APS News (2009) |
| Lithium migrated at room temperature, moving the junction away from the light; arsenic and boron kept it near the surface | APS News (2009) |
| n-type silicon containing arsenic, boron gas forming a p layer "less than one 10,000th of an inch thick"; a strip about the size of a razor blade | Scientific American, June 1954 (reprinted on the SciAm blog) |
| Electrical contacts were a problem, solved with the arsenic-boron cells | APS News (2009) |
| Announced April 25, 1954, Murray Hill, New Jersey; toy Ferris wheel and radio transmitter | APS News (2009); Wikipedia (25 April 1954). SciAm (June 1954) says "unveiled last month" and EBSCO says May 1954 (National Academy of Sciences presentation), so the narration says only "April 1954" |
| About 6 percent; about 15 times earlier devices | APS; SciAm 1954; PVEducation, "Early silicon cells" |
| New York Times, front page, "may mark the beginning of a new era" | APS News (quote); Wikipedia (front page) |
| Bell scientists believed it could reach 10 percent; a square yard could give 50 watts | Scientific American, June 1954 |
| Expensive to produce | APS; Wikipedia ("prohibitive costs") |
| Americus, Georgia: a rural telephone relay test installation | Smithsonian NMAH object record; Telephone Museum. The year differs between sources (Telephone Museum dates the success to 1956, EBSCO says 1957), so no year is narrated |
| 1958, Vanguard 1, the first solar-powered satellite; niche use in small devices such as transistor radios | Wikipedia, Daryl Chapin |
| Within a few years solar cells were commonly used to power satellites | APS News (2009) |
| Today's best cells over 40 percent | APS News (2009) |

Left out because sources disagree or none was fetched: the exact day of the field trial; Chapin's 5 % target (often
quoted, not in any page read); the 11 % figure sometimes given for later cells; Vanguard 1's years of operation; any
cost per watt. "Most solar panels on roofs today still work the same way" is a general statement (most panels are
silicon p-n junction cells), not taken from a fetched source.

On screen: the strip, panels, Ferris wheel, transmitter, lattice, energy diagram, junction and cross-sections are
schematic; the photon energies are computed (700 nm red 1.77 eV, 450 nm blue 2.76 eV, 1,500 nm infrared 0.83 eV);
the spectrum is a 5,778 K blackbody drawn from Planck's law and labelled as an illustration, not measured sunlight;
the multimeter's bars in Try it are an illustration, not readings; people are stylised silhouettes.

## Sources

- APS News, "April 25, 1954: Bell Labs Demonstrates the First Practical Silicon Solar Cell" (April 2009):
  https://aps.org/apsnews/2009/04/bell-labs-silicon-solar-cell
- Wikipedia, Daryl Chapin: https://en.wikipedia.org/wiki/Daryl_Chapin
- Scientific American, "Celebrating the birth of the solar cell" (reprint of the June 1954 article):
  https://www.scientificamerican.com/blog/solar-at-home/celebrating-the-birth-of-the-solar-cell/
- Smithsonian NMAH, Experimental silicon solar cell: https://si.edu/object/experimental-silicon-solar-cell:nmah_713146
- Telephone Museum, "On This Day in Telephone History, April 27th 1956": https://telephone-museum.org/telephone-history-161
- PVEducation, Early silicon cells: https://www.pveducation.org/node/132 and the paper citation
  https://www.pveducation.org/node/293 (D. M. Chapin, C. S. Fuller and G. L. Pearson, "A New Silicon p-n Junction
  Photocell for Converting Solar Radiation into Electrical Power", J. Appl. Phys. 25, 676-677, 1954)
- EBSCO Research Starters, "Bell Scientists Develop the Photovoltaic Cell":
  https://www.ebsco.com/research-starters/history/bell-scientists-develop-photovoltaic-cell
- Wikipedia, Theory of solar cells: https://en.wikipedia.org/wiki/Theory_of_solar_cells
- Penn State EME 812, 4.2 P-N Junction: https://courses.ems.psu.edu/eme812/node/606
- TU Graz, PHT.301 Physics of Semiconductor Devices, Solar cells: https://lampz.tugraz.at/~hadley/psd/L15/solar_cell.php
