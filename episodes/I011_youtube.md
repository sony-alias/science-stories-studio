# I011 The Most Important Master's Thesis: YouTube details

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I011-20261202/I011_shannon_switches.mp4
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I011-20261202-thumb2/I011_thumb.png ("Shannon's Shortcut": a tangle of relays becoming A·(B+C), 4 → 3. The earlier "Philosophy + Circuits" thumbnail is on video/I011-20261202.)
Length 3:23 · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (all lines present, in order)
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I011-20261202/I011_short.mp4 (0:42 · 1080×1920 · narration check passed, 9 of 9 lines)

Revision of 2026-12-02: the switch name "A" is now said as the letter ("ay"), not "uh" (owner's feedback: 2:37, "the carry is simply A and B"; also fixed at 1:18, 1:27 and 1:59). New thumbnail on philosophy + circuits. Short added.

## Title (63 characters, the limit is 100)

How a Philosophy Class Gave Us Digital Circuits: Claude Shannon

Shorter options:
- The Most Important Master's Thesis (Claude Shannon, 1937)
- A Switch Is a Sentence: Shannon's 1937 Idea

## Description (copy everything between the lines)

---
In 1937, Claude Shannon was a twenty-one-year-old graduate student at MIT, looking after Vannevar Bush's differential analyzer, a room-sized machine of shafts, gears and spinning discs run by a complicated circuit full of relays. Wiring a few relays is easy to reason about; wiring a hundred is not. Shannon wanted a way to calculate with switches, and the answer came from a philosophy class he had taken at the University of Michigan, where he met George Boole's algebra of true and false.

This video follows that story to Shannon's insight: a switch is a statement. Two switches in a row make AND, two side by side make OR, and a relay that springs open makes NOT. Once a circuit is an equation, it can be simplified, and his thesis went the other way too, designing an electric combination lock and a circuit that adds in binary. It also covers why it matters now: the chips in your phone hold billions of tiny switches, still designed with the same algebra.

Try it yourself: take a small battery pack, an LED with a resistor, and two switches. Wire them in a row and the LED lights only when both are on, an AND gate. Wire them side by side and either one will do, an OR gate. Then build a lock with three two-way switches, for the secret code 1-0-1. A two-way switch has a middle pin, a "1" side and a "0" side. Connect the battery's plus to A's middle pin, A's "1" side to B's middle pin, B's "0" side to C's middle pin, and C's "1" side through the resistor to the LED's long leg, with the short leg back to the battery's minus; leave the other three side pins unconnected. Write the equation first: lamp = A and (not B) and C. Predict which of the eight settings lights the LED (only 1-0-1 should), then test it. Then change the code to 0-1-1: which wires move?

Story after Jimmy Soni and Rob Goodman, A Mind at Play (2017). Sources: Claude E. Shannon, A Symbolic Analysis of Relay and Switching Circuits, MIT thesis (1937); Bentley Historical Library, University of Michigan, "The Elegant Philosophy of Ones and Zeros" (2022); John Horgan, "Claude Shannon: Tinkerer, Prankster, and Father of Information Theory", IEEE Spectrum (1992); University College Cork, George Boole 200, "Boole and engineering"; Christian Science Monitor, "How Claude Shannon's master thesis changed our world" (2016).

The silhouettes are stylised, not likenesses; the differential analyzer is a schematic; the circuit simplification and the half-adder are textbook examples written in modern notation, not figures from the thesis, which counted the other way round (zero for a closed circuit).

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#booleanlogic #claudeshannon #engineering #sciencehistory
---

## The lock, as a picture for a pinned comment or community post

Plain text, safe in any font:

```
SECRET CODE 1-0-1     lamp = A and (not B) and C

battery +  →  A middle
A "1"      →  B middle
B "0"      →  C middle
C "1"      →  resistor  →  LED long leg
LED short leg  →  battery −
(A "0", B "1" and C "0" stay unconnected)

A B C → lamp
0 0 0 → off      1 0 0 → off
0 0 1 → off      1 0 1 → ON
0 1 0 → off      1 1 0 → off
0 1 1 → off      1 1 1 → off
```

Sketch (lines up only in a fixed-width font, for example a community-post image):

```
            A              B              C
 (+)──────o mid        ┌─o mid        ┌─o mid
          ├─o 1 ───────┘ ├─o 1  (x)   │ ├─o 1 ───[330 Ω]───▶|───(−)
          └─o 0  (x)     └─o 0 ───────┘ └─o 0  (x)          LED
 (x) = leave unconnected · each middle pin connects to its 1 side or its 0 side, never both
```

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 MIT, 1937: a room-sized machine
0:23 Relays, and a tangle of switches
0:49 A philosophy class: Boole's true and false
1:09 A switch is a statement: AND and OR
1:34 NOT, and Shannon's own notation
1:53 A circuit is an equation
2:16 Designing by algebra: a lock and a binary adder
2:39 "No one else was familiar with both", and why it matters now
2:57 Try it yourself

## Source links (for your records or a pinned comment; not in the description)

- https://fab.cba.mit.edu/classes/862.16/notes/computation/Shannon-1937.pdf (MIT DSpace record: https://dspace.mit.edu/handle/1721.1/11173)
- https://bentley.umich.edu/news-events/magazine/the-elegant-philosophy-of-ones-and-zeros
- https://spectrum.ieee.org/tech-history/cyberspace/claude-shannon-tinkerer-prankster-and-father-of-information-theory
- https://georgeboole.com/boole/legacy/engineering
- https://www.csmonitor.com/Technology/2016/0430/How-Claude-Shannon-s-master-thesis-changed-our-world

## Tags (about 360 characters, the limit is 500)

Claude Shannon, master's thesis, A Symbolic Analysis of Relay and Switching Circuits, Boolean algebra, George Boole, logic gates, AND gate, OR gate, relay circuits, switching circuits, digital logic, MIT, differential analyzer, Vannevar Bush, half adder, binary, philosophy and engineering, A Mind at Play, science history, Manim

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: the narration lines are in episodes/I011_script.md. You can paste them and use YouTube's auto-sync, or keep the burnt-in subtitles alone.
- Playlist: Engineering (alongside I008 The Wind Tunnel in a Bicycle Shop and I014 The Transistor's Messy Birth)
- Licence: Standard YouTube Licence
- End screen: link I014 The Transistor's Messy Birth (the switch that replaced the relay) as the next video

## Pinned comment (optional)

Challenge: build the 1-0-1 lock from the end of the video with three two-way switches. Then change it to open for 0-1-1. Write your new equation here before you test it.

## Short

Upload the full video first, then the Short, so the Short can link to it.

Title (44 characters): A Philosophy Class That Changed Engineering

Description (copy everything between the lines)

---
In 1937, a twenty-one-year-old Claude Shannon saw that a switch could be a sentence of logic, thanks to a philosophy class. Closed is true, open is false; in a row is AND, side by side is OR. So what did that algebra let him build? The full story is in "The Most Important Master's Thesis" on the channel.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#booleanlogic #claudeshannon #engineering #shorts
---

Settings
- Related video: The Most Important Master's Thesis (the full video). This shows a link to it on the Short.
- Category Education · not made for kids · same "altered or synthetic content" answer as the full video.
- Thumbnail: pick the frame with the glowing lamp and "lamp = A and B" (about 0:19).

Pinned comment: Philosophy class + relay switches = digital logic. Which unlikely subject has helped you in a different field?

## Instagram Reel (the same Short file works)

Caption: In 1937, Claude Shannon took the logic he had met in a philosophy class and applied it to electrical switches. Closed is true. Open is false. In a row is AND. Side by side is OR. Full story on YouTube: Ideas, Figured Out.
Hashtags: #booleanlogic #claudeshannon #engineering #sciencehistory #logic
