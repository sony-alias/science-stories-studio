"""Science Stories v2 dark-mode engine: the reusable look from I074 The Principle of Optimality (2026-12-18).

A pure-black, cinematic mathematical essay: dot grid, a fixed semantic palette, simulated glow, continuous motion,
a minimal bottom-left chapter tracker, isometric 2D in place of ThreeDScene, thin line-art silhouettes, and
NO burnt-in subtitles (the bottom band stays clear; the script goes up as YouTube captions).

Use it in an episode (see episodes/TEMPLATE.py):

    from worlds_of_flow import *     # narration, PRONOUNCE, LINE_SPEED, NarratedScene, ShortScene, legacy helpers
    from dark_mode import *          # dark palette (incl. the dark GOLD), glow, dot_grid, tracker, iso helpers ...

    class MyEpisode(DarkScene, NarratedScene, MovingCameraScene):
        CHAPTERS = ["Setup", "The Puzzle", "The Idea", "Today"]
        def construct(self):
            self.dark_setup()
            ...

worlds_of_flow re-exports everything here EXCEPT `GOLD`, because older parchment episodes use Manim's own GOLD
(#F0AC5F). Through worlds_of_flow alone the dark gold is `DARK_GOLD`; `from dark_mode import *` gives `GOLD` too.
This module depends only on Manim and numpy (no import of worlds_of_flow at load time), so either import order works.
"""
from manim import *
import numpy as np

# ---------------- canvas and semantic palette (fixed: the colour always means the same thing) ----------------
DARK_BG = "#000000"        # pure black canvas
DOT_GRID = "#1E222D"       # the faint dot grid
STRUCT_DIM = "#3B4252"     # neutral structure: grid lines, inactive nodes, axes
STRUCT_ACTIVE = "#88C0D0"  # active structure: what the narration is pointing at now; silhouettes
GOLD = "#F4D06F"           # the optimal / key quantity, the "aha", headline text
CORAL = "#FF5C5C"          # traps, failures, warnings, the greedy or naive answer
EMERALD = "#50FA7B"        # goal, exit, solution, success
VIOLET = "#BD93F9"         # abstraction: dimensionality, AI / learning, "the general case"
FG = "#D8DEE9"             # the few words on screen
FAINT = "#4C566A"          # honesty labels (toy example, illustration, not a likeness)
DARK_GOLD = GOLD           # alias that survives the worlds_of_flow re-export

PALETTE = {
    "bg": DARK_BG, "dots": DOT_GRID, "dim": STRUCT_DIM, "active": STRUCT_ACTIVE, "gold": GOLD, "coral": CORAL,
    "emerald": EMERALD, "violet": VIOLET, "fg": FG, "faint": FAINT,
}

BREATH = 0.7              # SCRIPT_STYLE.md: default silence between normal-speed beats (seconds, clip end to next start)
END_SCREEN_TAIL = 13.0    # NIGHTLY.md step 5: quiet hold after the last line, so YouTube end-screen cards fit (12-15 s)
DARK_SERIF = "C059"        # editorial serif (Century Schoolbook-style); never a condensed face
ISO_K = 0.34               # isometric unit

# 9:16 Shorts frame (same numbers as worlds_of_flow.SHORT_W / SHORT_H; duplicated to keep this module standalone)
_SHORT_W, _SHORT_H = 4.5, 8.0


def _p(x, y):
    return np.array([x, y, 0.0])


# ---------------- background ----------------
def dot_grid(w=14.4, h=8.2, step=0.4, color=DOT_GRID, r=0.015):
    """The faint dot grid that sits behind everything (z-index -10)."""
    xs = np.arange(-w / 2, w / 2 + 1e-6, step)
    ys = np.arange(-h / 2, h / 2 + 1e-6, step)
    return VGroup(*[Dot([x, y, 0], radius=r, color=color) for x in xs for y in ys]).set_z_index(-10)


def dark_background(scene=None):
    """16:9: sets the scene's camera to pure black (if a scene is given) and returns the dot grid to add."""
    if scene is not None:
        scene.camera.background_color = DARK_BG
    return dot_grid()


def dark_background_vertical(scene=None):
    """9:16 Shorts: pure black plus a finer dot grid sized to the 4.5 x 8 frame. Returns the grid to add."""
    if scene is not None:
        scene.camera.background_color = DARK_BG
    return dot_grid(w=_SHORT_W + 0.1, h=_SHORT_H + 0.2, step=0.3)


# ---------------- glow ----------------
def glow(mob, color=None, widths=(12, 6), opacities=(0.08, 0.25)):
    """Simulated glow: two wider, faint copies of the stroke underneath (stroke + 12 @ 0.08, stroke + 6 @ 0.25).
    Returns VGroup(underlay_12, underlay_6, mob); animate the group (Create, FadeIn) as one thing."""
    col = color or mob.get_stroke_color()
    base_w = max(mob.get_stroke_width(), 1)
    unders = [mob.copy().set_fill(opacity=0).set_stroke(col, width=base_w + w, opacity=o)
              for w, o in zip(widths, opacities)]
    return VGroup(*unders, mob)


def glow_dot(point, color=GOLD, r=0.08):
    """A dot with a two-ring halo (walkers, packets, agents)."""
    core = Dot(point, radius=r, color=color)
    halo = VGroup(Dot(point, radius=r * 3.2, color=color, fill_opacity=0.08),
                  Dot(point, radius=r * 1.9, color=color, fill_opacity=0.22))
    return VGroup(halo, core)


# ---------------- type ----------------
def caps(text, size=22, color=FG, spacing=0.06, weight=NORMAL):
    """Letter-spaced small-caps label in the editorial serif."""
    t = " ".join(text.upper()) if spacing else text.upper()
    return Text(t, font=DARK_SERIF, font_size=size, color=color, weight=weight)


def tag(text, size=13, color=FAINT):
    """Tiny italic honesty label ('toy example', 'illustration', 'silhouette stylised, not a likeness')."""
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC)


def callout(text, color=GOLD, size=30):
    """A restrained on-screen callout for a term the narration is saying right now (jargon, a coined name, a
    psychological word): italic editorial serif with a thin underline in the same colour. Show it while the word is
    spoken (DarkScene.cue) and keep to the semantic palette (gold = the one accent, coral = failure, violet = AI)."""
    t = Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC)
    rule = Line(t.get_corner(DL), t.get_corner(DR), color=color, stroke_width=1.5).shift(DOWN * 0.1)
    return VGroup(t, rule)


# ---------------- keep the picture alive ----------------
def keep_alive(mob, pulse=0.025, drift=0.04, period=5.0, phase=0.0):
    """Subtle continuous life for anything on screen under a long line (> 5 s): a slow scale breath of +-pulse
    and a slow figure-of-eight drift of `drift` units. Exact and non-cumulative. Undo with still(mob)."""
    state = {"t": phase, "s": 1.0, "d": np.zeros(3)}

    def upd(m, dt):
        state["t"] += dt
        w = TAU * state["t"] / period
        s = 1 + pulse * np.sin(w)
        d = drift * np.array([np.sin(w), 0.5 * np.sin(2 * w), 0])
        m.shift(d - state["d"])
        m.scale(s / state["s"])
        state["s"], state["d"] = s, d

    mob._keep_alive = (upd, state)
    mob.add_updater(upd)
    return mob


def still(mob):
    """Stop keep_alive() and put the mobject back exactly where it was."""
    upd, state = getattr(mob, "_keep_alive", (None, None))
    if upd is None:
        return mob
    mob.remove_updater(upd)
    mob.scale(1 / state["s"]).shift(-state["d"])
    del mob._keep_alive
    return mob


# ---------------- chapter tracker ----------------
class ChapterTracker(VGroup):
    """Minimal bottom-left progress bar: one small node per chapter, the active one gold with a halo, done ones
    cyan, and the chapter's name in tiny caps. set_active(k) returns an animation. pin_to(frame) keeps it in the
    corner while a MovingCamera zooms."""

    def __init__(self, chapters, x0=-6.55, y0=-3.62, dx=0.3):
        super().__init__()
        self.chapters, self.x0, self.y0, self.dx = list(chapters), x0, y0, dx
        n = len(self.chapters)
        self.line = Line(_p(x0, y0), _p(x0 + (n - 1) * dx, y0), color=STRUCT_DIM, stroke_width=1)
        self.nodes = VGroup(*[Circle(radius=0.045, color=STRUCT_DIM, stroke_width=1.2, fill_color=DARK_BG,
                                     fill_opacity=1).move_to(_p(x0 + k * dx, y0)) for k in range(n)])
        self.halo = Dot(self.nodes[0].get_center(), radius=0.13, color=GOLD, fill_opacity=0.18)
        self.label = self._label(0)
        self.add(self.line, self.halo, self.nodes, self.label)
        self.k = -1
        self.set_z_index(20)

    def _label(self, k):
        return Text(self.chapters[k].upper(), font=DARK_SERIF, font_size=11, color=GOLD) \
            .next_to(self.line, RIGHT, buff=0.18)

    def state(self, k):
        t = self.copy()
        for i, node in enumerate(t.nodes):
            if i < k:
                node.set_stroke(STRUCT_ACTIVE, opacity=0.7).set_fill(STRUCT_ACTIVE, opacity=0.45)
            elif i == k:
                node.set_stroke(GOLD, opacity=1).set_fill(GOLD, opacity=1)
            else:
                node.set_stroke(STRUCT_DIM, opacity=1).set_fill(DARK_BG, opacity=1)
        t.halo.move_to(t.nodes[k].get_center())
        t.label.become(Text(self.chapters[k].upper(), font=DARK_SERIF, font_size=11, color=GOLD)
                       .next_to(t.line, RIGHT, buff=0.18))
        return t

    def set_active(self, k):
        self.k = k
        return Transform(self, self.state(k))

    def pin_to(self, frame, margin_x=0.45, margin_y=0.38):
        """Keep the tracker the same size in the bottom-left corner of a MovingCamera frame."""
        base_w = self.width

        def follow(m):
            s = frame.width / config.frame_width
            m.set(width=base_w * s)
            m.move_to(frame.get_center() + np.array([-frame.width / 2 + margin_x * s + m.width / 2,
                                                     -frame.height / 2 + margin_y * s, 0]))
        self.add_updater(follow)
        return self


def chapter_tracker(chapters, frame=None):
    """Build the bottom-left tracker for these chapter names; pass a MovingCamera frame to pin it there."""
    t = ChapterTracker(chapters)
    return t.pin_to(frame) if frame is not None else t


# ---------------- isometric 2D (instead of ThreeDScene) ----------------
def iso_project(origin, x, y, z, k=ISO_K):
    """Isometric projection of grid column x, row y, layer z onto the screen, relative to `origin`."""
    return np.asarray(origin) + np.array([(x - y) * 0.866 * k, -(x + y) * 0.5 * k + z * k * 0.5, 0])


def iso_plane(origin, z=0, color=STRUCT_ACTIVE, opacity=1.0, n=5, k=ISO_K):
    """An n x n isometric floor of thin cells at layer z."""
    cells = VGroup()
    for i in range(n):
        for j in range(n):
            cells.add(Polygon(iso_project(origin, j, i, z, k), iso_project(origin, j + 1, i, z, k),
                              iso_project(origin, j + 1, i + 1, z, k), iso_project(origin, j, i + 1, z, k),
                              stroke_color=color, stroke_width=1.2, stroke_opacity=opacity,
                              fill_color=color, fill_opacity=0.04 * opacity))
    return cells


def iso_box(center, nx=5, ny=5, nz=10, k=0.12, color=VIOLET, opacity=0.8):
    """Wireframe isometric box (e.g. a value table with one more dimension), centred on `center`."""
    def q(x, y, z):
        return np.array([(x - y) * 0.866 * k, -(x + y) * 0.5 * k + z * k, 0])
    c = [q(x, y, z) for x in (0, nx) for y in (0, ny) for z in (0, nz)]
    edges = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    top = Polygon(q(0, 0, nz), q(nx, 0, nz), q(nx, ny, nz), q(0, ny, nz), stroke_width=0, fill_color=color,
                  fill_opacity=0.18 * opacity)
    box = VGroup(top, *[Line(c[a], c[b], color=color, stroke_width=1.2, stroke_opacity=opacity) for a, b in edges])
    return box.move_to(center)


# ---------------- people ----------------
def dark_silhouette(scale=1.0, color=STRUCT_ACTIVE, profile=None):
    """Thin glowing line-art profile inside a dim oval: a stylised silhouette, never a likeness. Uses the kit's
    shared PROFILE unless another list of (x, y) points is given. Label it with tag('silhouette stylised, ...')."""
    if profile is None:
        from worlds_of_flow import PROFILE as profile   # lazy, so this module never imports the kit at load time
    pts = [np.array([x, y, 0]) for x, y in profile]
    head = VMobject(stroke_color=color, stroke_width=2.2).set_points_smoothly(pts + [pts[0]])
    oval = Ellipse(width=2.5, height=3.2, stroke_color=STRUCT_DIM, stroke_width=1.5)
    head.scale(0.95).move_to(oval.get_center() + DOWN * 0.08)
    return VGroup(oval, glow(head, color)).scale(scale)


# ---------------- scene mixin: pacing (NIGHTLY.md 4b) and continuous motion ----------------
class DarkScene:
    """Mix in BEFORE NarratedScene / ShortScene:  class Ep(DarkScene, NarratedScene, MovingCameraScene).
    No burnt-in subtitles: say() only speaks; keep the bottom band clear for YouTube CC."""

    CHAPTERS = ["Setup", "The Idea", "Today"]
    BREATH = BREATH          # per-episode override allowed (SCRIPT_STYLE.md range 0.5-0.75); never a speed change

    def dark_setup(self, vertical=False, dots_visible=True):
        """Black camera, dot grid, and (16:9 only) the chapter tracker pinned bottom-left."""
        grid = dark_background_vertical(self) if vertical else dark_background(self)
        self.dots = grid.set_opacity(1 if dots_visible else 0)
        self.add(self.dots)
        self.tracker = None
        if not vertical:
            frame = getattr(self.camera, "frame", None)
            self.tracker = chapter_tracker(self.CHAPTERS, frame)
            self.add(self.tracker)
        # No frozen frames: Manim repeats one frame during self.wait() unless something on screen has a time-based
        # (dt) updater, so live pictures (noise traces, particles, orbits) would stop in every pause. A no-op dt
        # updater on an object that stays on screen keeps every frame rendering (the chapter tracker in 16:9, a tiny
        # invisible dot in a Short). Checked by scripts/motion_qa.py (STALL). Owner's I015 review, 2026-12-22.
        holder = self.tracker
        if holder is None:
            holder = Dot(radius=0.001, fill_opacity=0, stroke_opacity=0)
            self.add(holder)
        holder.add_updater(lambda m, dt: None)
        self._frame_ticker = holder
        return self

    def chapter(self, k):
        """Light chapter k on the tracker (instant)."""
        if self.tracker is not None:
            self.play(self.tracker.set_active(k), run_time=0.01)

    def say(self, text, gap=None):
        """Narration only (no subtitles): starts a beat after at least `gap` (default BREATH, 0.7 s) of silence since
        the previous clip ended, counting any animation in between; the animations that follow play under it.
        One voice speed for the whole episode: never pass a per-line speed (SCRIPT_STYLE.md)."""
        self.vo_wait()
        end = getattr(self, "_clip_end", None)
        if end is not None:
            short = (self.BREATH if gap is None else gap) - (self.renderer.time - end)
            if short > 0.03:
                self.wait(short)
        self._line_start = self.renderer.time
        self.vo(text)
        self._clip_end = getattr(self, "_vo_end", self.renderer.time) - getattr(self, "VO_GAP", 0.35)

    def cue(self, upto):
        """Inside a grouped beat, wait until the voice has finished `upto` (the call's opening sentence or
        sentences, word for word), so the next picture change lands on the sentence it belongs to. Timed from the
        same words synthesised on their own at the scene's speed (measured drift on I011: median 75 ms)."""
        import soundfile as sf
        from worlds_of_flow import speak
        path, _ = speak(upto)
        a, sr = sf.read(path)
        a = a.mean(axis=1) if a.ndim > 1 else a
        nz = np.nonzero(np.abs(a) > 1e-3)[0]
        t = getattr(self, "_line_start", self.renderer.time) + ((nz[-1] / sr) if len(nz) else len(a) / sr) + 0.05
        if t - self.renderer.time > 0.03:
            self.wait(t - self.renderer.time)

    def rest(self):
        """Seconds left in the current line (at least 0.3)."""
        return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

    def fill(self, *anims, min_t=0.6, rate_func=None):
        """Play anims over whatever is left of the current line, so nothing sits still."""
        kw = {} if rate_func is None else {"rate_func": rate_func}
        self.play(*anims, run_time=max(min_t, self.rest() - 0.05), **kw)

    def hold(self, *mobs, min_line=5.0):
        """Wait out the current line; if more than `min_line` seconds remain, keep_alive() the given mobjects
        meanwhile (and still() them afterwards), so a long line never sits on a frozen frame."""
        left = self.rest()
        alive = [m for m in mobs if left > min_line]
        for m in alive:
            keep_alive(m)
        self.vo_wait()
        for m in alive:
            still(m)

    def beat(self):
        """NIGHTLY.md 4b: 0.75 s after a rhetorical question or key reveal (0.35 s gap + 0.4 s)."""
        self.vo_wait()
        self.wait(0.4)

    def section_pause(self):
        """NIGHTLY.md 4b: 1.2 s at a section transition (0.35 s gap + 0.85 s)."""
        self.vo_wait()
        self.wait(0.85)

    def end_screen_hold(self, keep=None, seconds=END_SCREEN_TAIL, width=3.2, center=(-4.4, -0.2, 0)):
        """NIGHTLY.md step 5: the quiet tail for YouTube's end screen. Waits for the last line, fades everything
        except `keep` (and the dot grid), parks `keep` small in the left third, clear of the top band and of the right
        two-thirds where the Subscribe and video cards go, and lets it drift gently for `seconds` in total."""
        self.vo_wait()
        fam = set(keep.get_family()) if keep is not None else set()
        dots = getattr(self, "dots", None)
        others = [m for m in self.mobjects if m is not dots and m not in fam]
        anims = [FadeOut(m) for m in others]
        run = 1.5
        if keep is not None:
            keep.generate_target()
            keep.target.scale_to_fit_width(width).move_to(np.array(center, dtype=float))
            anims.append(MoveToTarget(keep))
        if anims:
            self.play(*anims, run_time=run)
        if keep is not None:
            keep_alive(keep, pulse=0.012, drift=0.05, period=6.0)
        self.wait(max(0.5, seconds - run))
        if keep is not None:
            still(keep)


__all__ = [
    "DARK_BG", "DOT_GRID", "STRUCT_DIM", "STRUCT_ACTIVE", "GOLD", "DARK_GOLD", "CORAL", "EMERALD", "VIOLET", "FG",
    "FAINT", "PALETTE", "DARK_SERIF", "ISO_K",
    "dot_grid", "dark_background", "dark_background_vertical", "glow", "glow_dot", "caps", "tag",
    "keep_alive", "still", "ChapterTracker", "chapter_tracker", "iso_project", "iso_plane", "iso_box",
    "dark_silhouette", "DarkScene", "BREATH", "END_SCREEN_TAIL", "callout",
]
