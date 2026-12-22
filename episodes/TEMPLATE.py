"""<Idea ID> <Working title>, a Science Stories episode (v2 dark-mode engine, kit/dark_mode.py).

Pure black, dot grid, fixed semantic palette, glow, continuous morphs, bottom-left chapter tracker, isometric 2D for
anything 3D, and NO burnt-in subtitles: keep the bottom band clear; the script goes up as YouTube captions.
Narration pacing and pronunciation follow NIGHTLY.md step 4b (speed 0.93; run scripts/audio_qa.py before rendering).
Never open the narration with "Science Stories." (every video must play cleanly as a standalone upload).

Render:  manim -qh --disable_caching --frame_rate 30 episodes/<this file>.py ExampleEpisode
Then:    scripts/finish_video.sh media/videos/<this file>/1080p30/ExampleEpisode.mp4 out/<Idea ID>.mp4
Short:   manim -qh --disable_caching -r 1080,1920 --frame_rate 30 episodes/<this file>.py ExampleShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, LINE_SPEED, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker, iso helpers

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    # "Name's": "IPA",   # possessives, initials, heteronyms, letters used as names (Style Notes)
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides. A rushed clip is reworded or
# regrouped; breathing room is self.wait() / the DarkScene BREATH (0.7 s) between beats.


class ExampleEpisode(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["Setup", "The Puzzle", "The Idea", "Today"]

    def construct(self):
        self.dark_setup()
        self.chapter(0)

        title = caps("A story worth telling", 34, FG)
        rule = glow(Line(LEFT * 3, RIGHT * 3, color=GOLD, stroke_width=1.5).next_to(title, DOWN, buff=0.35), GOLD)
        self.say("Every idea in science began with a person who was puzzled.")
        self.play(Write(title, run_time=1.6, lag_ratio=0.08))
        self.fill(Create(rule))
        self.section_pause()

        who = dark_silhouette(0.9).move_to(LEFT * 3.6 + UP * 0.35)
        note = tag("silhouette stylised, not a likeness", 11).next_to(who, DOWN, buff=0.2)
        self.say("Here is one of them.")
        self.play(FadeOut(VGroup(title, rule), shift=UP * 0.15), Create(who), FadeIn(note), run_time=1.4)
        self.hold(who)   # keep_alive() under any line longer than 5 s
        self.beat()

        # Outro (NIGHTLY.md steps 4 and 5): the closing image, one calm subscribe line, then the end-screen tail.
        # self.say("If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.")
        # self.fill(...)
        # self.end_screen_hold(keep=<the final picture>)   # 13 s, right two-thirds and top band left empty


class ExampleShort(DarkScene, ShortScene):
    """9:16 dark Short, styled like the episode. Keep text between SHORT_SAFE_TOP and SHORT_SAFE_BOTTOM."""

    def construct(self):
        self.dark_setup(vertical=True)
        hook = VGroup(caps("A person", 18, FG), caps("and a puzzle", 14, STRUCT_ACTIVE)).arrange(DOWN, buff=0.12) \
            .move_to(UP * 2.6)
        self.say("One person, one puzzle, and the idea that solved it.")
        self.fill(FadeIn(hook, shift=UP * 0.1))
        self.say("The full story is on the channel.")
        self.fill(hook.animate.set_color(GOLD))
        self.beat()
