"""Science Stories 9:16 Shorts / Reels helper (1080 x 1920), built on kit/dark_mode.py.

Keeps every word inside the area that YouTube Shorts and Instagram Reels leave clear of their own interface: the
title / account bar at the top, the caption, music and buttons at the bottom, and the like / comment / share rail on
the right. Use it in an episode file next to the full episode:

    from shorts import *        # after `from worlds_of_flow import *` and `from dark_mode import *`

    class MyShort(DarkScene, ShortScene):
        def construct(self):
            self.dark_setup(vertical=True)
            cap = SafeCaptions(self)
            cap.say("First sentence. Second sentence.")   # speaks the beat and captions it sentence by sentence
            self.fill(...)                                 # the picture change that goes with the beat
            ...
            end_card(self)                                 # "Ideas, Figured Out" inside the safe zone

Render:  manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/<file>.py MyShort
Check:   python3 scripts/check_narration.py episodes/<file>.py out/<IdeaID>_short.mp4 MyShort

The frame is 4.5 x 8 units (240 px per unit at 1080 x 1920). Captions on a Short are the one exception to the v2
"no burnt-in subtitles" rule (owner's request, 2026-12-19): Reels have no separate caption upload, so the Short
carries short safe-zone captions; the full episode still has none.
"""
import re

import numpy as np
from manim import *

from dark_mode import DARK_SERIF, FG, FAINT, GOLD, DARK_BG

# Frame and the clear area (units; x to the right, y up, origin at the centre). Measured for both apps' 2026 layouts
# with a margin: top bar ~200 px, bottom caption/buttons ~460 px, right action rail ~170 px.
SHORT_FRAME_W, SHORT_FRAME_H = 4.5, 8.0
SAFE_TOP = 2.95          # nothing above this
SAFE_BOTTOM = -2.2       # nothing below this
# Symmetric about the centre line: the right action rail sets the margin, and the left mirrors it, so the picture
# sits in the middle of the phone (an off-centre safe box made the I013 Short look shifted left; owner, 2026-12-19).
SAFE_RIGHT = 1.6         # the action rail sits to the right of this
SAFE_LEFT = -SAFE_RIGHT
SAFE_W = SAFE_RIGHT - SAFE_LEFT
SAFE_CENTER_X = 0.0
CAPTION_Y = -1.75        # captions sit low, but inside the safe area
CAPTION_CHARS = 30       # per caption line at the default size (scaled to fit SAFE_W if needed)
# a caption never ends on one of these (it moves to the next caption), so lines break where the voice would pause
WEAK_ENDS = {"a", "an", "the", "of", "to", "in", "on", "at", "for", "with", "and", "or", "but", "its", "his",
             "her", "their", "whose", "that", "which", "who", "was", "is", "it", "as", "by", "from", "into"}


def in_safe_zone(mob, tol=1e-3):
    """True if the mobject's bounding box lies inside the Shorts/Reels safe area."""
    return (mob.get_left()[0] >= SAFE_LEFT - tol and mob.get_right()[0] <= SAFE_RIGHT + tol
            and mob.get_bottom()[1] >= SAFE_BOTTOM - tol and mob.get_top()[1] <= SAFE_TOP + tol)


def fit_safe(mob, width=None, top=None, bottom=None):
    """Scale `mob` down (never up) to fit the safe width (or `width`) and the band [bottom, top], and centre it there."""
    top = SAFE_TOP if top is None else top
    bottom = SAFE_BOTTOM if bottom is None else bottom
    w = SAFE_W if width is None else width
    if mob.width > w:
        mob.scale_to_fit_width(w)
    if mob.height > top - bottom:
        mob.scale_to_fit_height(top - bottom)
    mob.move_to([SAFE_CENTER_X, (top + bottom) / 2, 0])
    return mob


def safe_guides(color="#5E2A2A"):
    """Debug overlay of the safe area (for checking stills; never leave it in a render)."""
    box = Rectangle(width=SAFE_W, height=SAFE_TOP - SAFE_BOTTOM, color=color, stroke_width=1.5)
    return box.move_to([SAFE_CENTER_X, (SAFE_TOP + SAFE_BOTTOM) / 2, 0])


def wrap(text, width=CAPTION_CHARS):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def caption_mob(text, size=24, color=FG):
    """A caption block: at most two lines of editorial serif on a faint black plate, inside the safe area."""
    lines = wrap(text.replace("'", "\u2019"))
    t = VGroup(*[Text(l, font=DARK_SERIF, font_size=size, color=color) for l in lines]).arrange(DOWN, buff=0.08)
    if t.width > SAFE_W - 0.2:
        t.scale_to_fit_width(SAFE_W - 0.2)
    plate = BackgroundRectangle(t, color=DARK_BG, fill_opacity=0.72, buff=0.1)
    g = VGroup(plate, t).move_to([SAFE_CENTER_X, CAPTION_Y, 0])
    if g.get_bottom()[1] < SAFE_BOTTOM:
        g.shift(UP * (SAFE_BOTTOM - g.get_bottom()[1]))
    return g


def sentences(text):
    parts = re.split(r"(?<=[.?!])\s+", text.strip())
    return [p for p in parts if p]


class SafeCaptions:
    """Speaks a beat with scene.say() and captions it one sentence at a time, timed with scene.cue() (DarkScene).
    Long sentences are split at a comma so a caption never runs past two lines."""

    def __init__(self, scene, size=24):
        self.scene, self.size, self.cur = scene, size, None

    def _chunks(self, sentence):
        """Split a sentence into captions of at most two lines: pack words greedily, and if a comma falls in the
        last few words of a full caption, break there instead, so captions follow the voice's own pauses."""
        words, out, cur = sentence.split(), [], []
        for w in words:
            if cur and len(wrap(" ".join(cur + [w]))) > 2:
                commas = [k for k, x in enumerate(cur[:-1]) if x.endswith(",")]
                if commas and len(cur) - (commas[-1] + 1) <= 8:
                    k = commas[-1] + 1
                    out.append(" ".join(cur[:k]))
                    cur = cur[k:]
                else:
                    out.append(" ".join(cur))
                    cur = []
            cur.append(w)
        if cur:
            out.append(" ".join(cur))
        # no caption ends on a weak word: move it (and any weak words before it) to the next caption
        for i in range(len(out) - 1):
            ws = out[i].split()
            moved = []
            while len(ws) > 1 and ws[-1].lower().strip(",") in WEAK_ENDS and not ws[-1].endswith(","):
                moved.insert(0, ws.pop())
            if moved:
                out[i] = " ".join(ws)
                out[i + 1] = " ".join(moved) + " " + out[i + 1]
        # no orphan: if the last caption is one or two words, rebalance it with the one before
        if len(out) > 1 and len(out[-1].split()) <= 2:
            both = (out[-2] + " " + out[-1]).split()
            for k in range(len(both) // 2, 0, -1):
                a, b = " ".join(both[:k]), " ".join(both[k:])
                if (len(wrap(a)) <= 2 and len(wrap(b)) <= 2 and len(b.split()) > 2
                        and both[k - 1].lower().strip(",") not in WEAK_ENDS):
                    out[-2:] = [a, b]
                    break
        return out

    def _swap(self, text, extra=()):
        new = caption_mob(text, self.size)
        anims = [FadeIn(new, run_time=0.2)]
        if self.cur is not None:
            anims.append(FadeOut(self.cur, run_time=0.15))
        extra = list(extra)
        self.scene.play(*anims, *extra, run_time=0.7 if extra else 0.2)
        self.cur = new

    def say(self, text, on=None):
        """Speak the beat and caption it chunk by chunk. say() returns only when the beat has been captioned, so a
        picture change written after it lands after the line. To land it on the words it belongs to, pass
        on={"<words a caption starts with>": [animations]}: they play together with that caption's swap
        (for example on={"At the tip": [FadeIn(tip)]})."""
        sc = self.scene
        on = dict(on or {})
        sc.say(text)
        done = ""
        for s in sentences(text):
            for chunk in self._chunks(s):
                key = next((k for k in on if chunk.startswith(k)), None)
                extra = on.pop(key) if key is not None else []
                self._swap(chunk, extra)
                done = (done + " " + chunk).strip()
                if done != text.strip():
                    sc.cue(done)
        for leftover in on.values():          # keys that matched no caption start still play, at the end
            sc.play(*leftover, run_time=0.7)

    def clear(self):
        if self.cur is not None:
            self.scene.play(FadeOut(self.cur), run_time=0.3)
            self.cur = None


def end_card(scene, title="Ideas, Figured Out", sub="the people behind the ideas"):
    """The dark channel card, inside the safe area."""
    card = VGroup(Text(title, font=DARK_SERIF, font_size=30, color=FG),
                  Text(" ".join(sub.upper()), font=DARK_SERIF, font_size=11, color=FAINT)).arrange(DOWN, buff=0.14)
    if card.width > SAFE_W - 0.2:
        card.scale_to_fit_width(SAFE_W - 0.2)
    card.move_to([SAFE_CENTER_X, 0.2, 0])
    scene.play(FadeIn(card, shift=UP * 0.1), run_time=0.8)
    return card


__all__ = [
    "SHORT_FRAME_W", "SHORT_FRAME_H", "SAFE_TOP", "SAFE_BOTTOM", "SAFE_LEFT", "SAFE_RIGHT", "SAFE_W", "SAFE_CENTER_X",
    "CAPTION_Y", "in_safe_zone", "fit_safe", "safe_guides", "caption_mob", "SafeCaptions", "end_card",
]
