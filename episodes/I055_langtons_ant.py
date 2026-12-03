"""I055 Langton's Ant and the Edge of Chaos, a Science Stories episode.

After M. Mitchell Waldrop, Complexity: The Emerging Science at the Edge of Order and Chaos (1992).
Script and sources: episodes/I055_script.md
Every ant pattern is computed here by running the real rules; the key numbers are checked with asserts.

Render:  manim -qh --frame_rate 30 episodes/I055_langtons_ant.py LangtonsAnt
Then:    scripts/finish_video.sh media/videos/I055_langtons_ant/1080p30/LangtonsAnt.mp4 out/I055_langtons_ant.mp4
Thumb:   manim -qh -s episodes/I055_langtons_ant.py LangtonsAntThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I055_langtons_ant.py LangtonsAntShort
"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

PRONOUNCE.update({
    "Langton's": "lˈæŋtənz",
    "Langton": "lˈæŋtən",
    "Anahí": "ɑnɑˈi",
    "Gajardo": "ɡɑhˈɑɹdoʊ",
    "Andrés": "ɑndɹˈeɪs",
    "Moreira": "moʊɹˈeɪɹə",
    "Goles": "ɡˈoʊlɛs",
    "Conway's": "kˈɑnweɪz",
})

DX = [0, 1, 0, -1]   # heading 0 up, 1 right, 2 down, 3 left (y up)
DY = [1, 0, -1, 0]


class Ant:
    """Langton's ant on an unbounded grid. White square: turn right; black: turn left; flip; step forward."""

    def __init__(self, black=()):
        self.g = defaultdict(int)
        for c in black:
            self.g[tuple(c)] = 1
        self.x = self.y = 0
        self.d = 0
        self.n = 0
        self.path = [(0, 0, 0)]

    def step(self):
        c = (self.x, self.y)
        self.d = (self.d + 1) % 4 if self.g[c] == 0 else (self.d - 1) % 4
        self.g[c] ^= 1
        self.x += DX[self.d]
        self.y += DY[self.d]
        self.n += 1
        self.path.append((self.x, self.y, self.d))

    def run_to(self, n):
        n = int(n)
        while self.n < n:
            self.step()
        return self

    def black(self):
        return [c for c, v in self.g.items() if v]

    def bbox(self):
        p = np.array(self.path)[:, :2]
        return p[:, 0].min(), p[:, 0].max(), p[:, 1].min(), p[:, 1].max()


def highway_onset(ant, period=104):
    p = np.array(ant.path)
    diff = p[period:, :2] - p[:-period, :2]
    ok = (diff == diff[-1]).all(1) & (p[period:, 2] == p[:-period, 2])
    assert ok[-1500:].all(), "no highway yet"
    return int(np.where(~ok)[0].max() + 1), diff[-1]


# ---------- checks: the pictures cannot disagree with the words ----------
_A = Ant().run_to(12000)
ONSET, SHIFT = highway_onset(_A)
assert ONSET == 9977 and tuple(abs(SHIFT)) == (2, 2), (ONSET, SHIFT)
_p = np.array(_A.path)
assert (_p[ONSET + 104, :2] - _p[ONSET, :2] == SHIFT).all()

STARTS = {}            # three random starts we ran ourselves (12 of 12 random starts tried built a highway)
for seed in (4, 8, 0):
    r = np.random.default_rng(seed)
    cells = sorted(set(map(tuple, r.integers(-3, 4, (8, 2)))))
    a = Ant(cells).run_to(30000)
    on, _ = highway_onset(a)
    STARTS[seed] = (cells, on)
assert [STARTS[s][1] for s in (4, 8, 0)] == [1770, 3683, 13980]


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def hex_rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


C_PAPER = hex_rgb("#f6eedb")
C_INK = hex_rgb(INK)
C_GRID = hex_rgb(PAPER_DARK)
WIN = (-54, 32, -46, 26)      # grid window that holds the whole pattern up to step 11,700


def ant_image(ant, x0, x1, y0, y1, height, center, px=6, grid=True):
    """Engraved-look raster of the grid window [x0,x1] x [y0,y1]: px pixels per cell with a faint cell line."""
    w, h = x1 - x0 + 1, y1 - y0 + 1
    arr = np.empty((h * px, w * px, 4), np.uint8)
    arr[:] = C_PAPER + [255 if grid else 0]
    if px >= 4 and grid:
        arr[::px, :, :] = C_GRID + [255]
        arr[:, ::px, :] = C_GRID + [255]
    for (cx, cy) in ant.black():
        if x0 <= cx <= x1 and y0 <= cy <= y1:
            r, c = (y1 - cy) * px, (cx - x0) * px
            arr[r + 1:r + px, c + 1:c + px] = C_INK + [255]
    img = ImageMobject(arr)
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    img.height = height
    img.move_to(center)
    return img


def cell_point(cx, cy, x0, x1, y0, y1, height, center):
    s = height / (y1 - y0 + 1)
    return center + np.array([(cx - (x0 + x1) / 2) * s, (cy - (y0 + y1) / 2) * s, 0])


def ant_marker(size=0.3, color=RED_INK):
    return Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(size / 2).stretch(0.8, 0)


class AntView:
    """A live view of one ant: always_redraw image, red ant marker, driven by a ValueTracker of steps."""

    def __init__(self, ant, window, height, center, px=6, marker=0.22):
        self.ant, self.win, self.h, self.c, self.px, self.ms = ant, window, height, center, px, marker
        self.t = ValueTracker(ant.n)

    def draw(self):
        self.ant.run_to(self.t.get_value())
        x0, x1, y0, y1 = self.win
        g = Group(ant_image(self.ant, x0, x1, y0, y1, self.h, self.c, self.px))
        if x0 <= self.ant.x <= x1 and y0 <= self.ant.y <= y1:
            m = ant_marker(self.ms).rotate(-PI / 2 * self.ant.d)
            g.add(m.move_to(cell_point(self.ant.x, self.ant.y, x0, x1, y0, y1, self.h, self.c)))
        return g

    def mob(self):
        g = self.draw()

        def upd(m):
            new = self.draw()
            m.remove(*m.submobjects)
            m.add(*new.submobjects)
        g.add_updater(upd)
        return g


def square_grid(n, size, center):
    """n x n engraved squares (n odd), cell (0,0) in the middle. Returns VGroup and a dict (cx,cy)->Square."""
    g, cells = VGroup(), {}
    k = n // 2
    for cx in range(-k, k + 1):
        for cy in range(-k, k + 1):
            s = Square(size, stroke_color=SEPIA, stroke_width=1.2, fill_color="#f6eedb", fill_opacity=1) \
                .move_to(center + np.array([cx * size, cy * size, 0]))
            g.add(s)
            cells[(cx, cy)] = s
    return g, cells


def life_step(cells):
    nb = defaultdict(int)
    for (x, y) in cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    nb[(x + dx, y + dy)] += 1
    return {c for c, k in nb.items() if k == 3 or (k == 2 and c in cells)}


class LangtonsAnt(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)

        caption = [None]

        def say(text):
            self.vo(text)
            lines = wrap_two(text) if NARRATE else [text]
            new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
            if new.width > 12.6:
                new.scale_to_fit_width(12.6)
            new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
            if caption[0] is None:
                anim = FadeIn(new, shift=UP * 0.1)
            else:
                anim = AnimationGroup(FadeOut(caption[0], shift=UP * 0.1, run_time=0.3), FadeIn(new, shift=UP * 0.1),
                                      lag_ratio=0.55)
            caption[0] = new
            return anim

        def clear():
            self.vo_wait()
            if caption[0] is None:
                return Wait(0.01)
            old, caption[0] = caption[0], None
            return FadeOut(old)

        def line(text, *anims, run_time=0.8, **kw):
            self.play(say(text), *anims, run_time=run_time, **kw)

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Langton's Ant", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("two rules, ten thousand steps, and a road out of chaos", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after M. Mitchell Waldrop, Complexity: The Emerging Science at the Edge of Order and "
                      "Chaos (1992)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Langton's ant.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Chris Langton =================
        cl = cameo("collar", 0.9).move_to(P(-4.3, 0.75))
        cl_l = VGroup(serif("Chris Langton", 26, INK), note("graduate student, University of Michigan", 15)) \
            .arrange(DOWN, buff=0.05).next_to(cl, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(cl_l, DOWN, buff=0.08)
        line("In the nineteen-eighties, Chris Langton was a graduate student at the University of Michigan, with an "
             "unusual question.", FadeIn(cl), FadeIn(cl_l), FadeIn(sil_n), run_time=1.0)
        self.vo_wait()

        # the Game of Life on a hospital computer
        lg_size = 0.26
        lg_center = P(2.0, 0.9)
        lg_grid = VGroup(*[Square(lg_size, stroke_color=SEPIA, stroke_width=0.8, stroke_opacity=0.6)
                           .move_to(lg_center + np.array([i * lg_size, j * lg_size, 0]))
                           for i in range(-10, 11) for j in range(-6, 7)])
        life = [{(-8, 5), (-7, 4), (-9, 3), (-8, 3), (-7, 3)}]   # a glider
        for _ in range(40):
            life.append(life_step(life[-1]))
        lt = ValueTracker(0)

        def life_draw():
            cells = life[int(min(lt.get_value(), len(life) - 1))]
            return VGroup(*[Square(lg_size * 0.86, stroke_width=0, fill_color=INK, fill_opacity=1)
                            .move_to(lg_center + np.array([x * lg_size, y * lg_size, 0]))
                            for (x, y) in cells if -10 <= x <= 10 and -6 <= y <= 6])
        life_m = always_redraw(life_draw)
        life_h = note("John Conway's Game of Life: a 'glider' (illustration)", 15, INK) \
            .next_to(lg_grid, UP, buff=0.15)
        place = note("Massachusetts General Hospital, Boston", 15, SEPIA).next_to(lg_grid, DOWN, buff=0.15)
        line("Years before, working as a hospital orderly in Boston, he had watched John Conway's Game of Life run on "
             "a computer: dots on a screen that seemed to move like living things.",
             FadeIn(lg_grid), FadeIn(life_m), FadeIn(life_h), FadeIn(place), run_time=1.0)
        self.play(lt.animate.set_value(len(life) - 1), run_time=rest(), rate_func=linear)
        life_m.clear_updaters()
        q1 = ink_card(VGroup(serif("“The hardware didn't matter.”", 28, RED_INK, italic=True),
                             note("Langton, as quoted by Kevin Kelly, Out of Control (1994)", 14, INK))
                      .arrange(DOWN, buff=0.12), pad=0.25).move_to(P(2.0, 0.9))
        line("It struck him that the pattern mattered, not the machine. As he later put it, the hardware didn't "
             "matter.", FadeOut(VGroup(lg_grid, life_m, life_h, place)), run_time=0.8)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(q1, scale=1.05), run_time=0.8)
        self.vo_wait()

        # the crash
        bones = serif("35", 80, RED_INK, bold=True).move_to(P(1.0, 1.2))
        bones_l = note("bones broken in a hang-gliding crash", 17, INK).next_to(bones, DOWN, buff=0.1)
        q2 = note("“I had a personal experience of what growing a mind feels like.”", 17, INK) \
            .move_to(P(2.0, -0.9))
        q2_s = note("Langton, quoted by Kelly", 13).next_to(q2, DOWN, buff=0.08)
        glider = VGroup(Line(P(-0.7, 0), P(0.7, 0), color=INK, stroke_width=3),
                        Polygon(P(-0.9, 0.05), P(0, 0.45), P(0.9, 0.05), stroke_color=INK, stroke_width=2,
                                fill_color=PAPER_DARK, fill_opacity=1)).scale(0.8).move_to(P(3.6, 1.3))
        line("A hang-gliding crash once broke thirty-five of his bones. Recovering, he said, felt like a mind growing "
             "back.", FadeOut(q1), FadeIn(glider, shift=DOWN * 0.3 + RIGHT * 0.3), run_time=0.9)
        self.play(FadeIn(bones, scale=1.3), FadeIn(bones_l), glider.animate.set_opacity(0.35), run_time=0.8)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(q2), FadeIn(q2_s), run_time=0.8)
        self.vo_wait()

        qcard = ink_card(VGroup(serif("Could simple rules, run on a machine,", 28, INK),
                                serif("make something that behaves like life?", 28, RED_INK))
                         .arrange(DOWN, buff=0.1), pad=0.28).move_to(P(1.9, 0.5))
        line("His question: could simple rules, run on a machine, produce something that behaves like life?",
             FadeOut(VGroup(bones, bones_l, q2, q2_s, glider)), FadeIn(qcard, scale=1.05), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cl, cl_l, sil_n, qcard)), run_time=0.7)

        # ================= the ant and its two rules =================
        head = spaced("The ant · 1986", 18, SEPIA).move_to(P(0, 3.05))
        size = 0.42
        g_center = P(-3.0, -0.05)
        grid, cells = square_grid(13, size, g_center)
        ant = Ant()
        marker = ant_marker(0.34).move_to(g_center)
        line("In 1986, he described one of the simplest creatures you could imagine. An ant, on a grid of white "
             "squares.", FadeIn(head), FadeIn(grid), run_time=1.0)
        self.play(FadeIn(marker, scale=1.5), run_time=0.6)
        self.vo_wait()

        def rule_card(sq_fill, turn, color):
            sq = Square(0.5, stroke_color=SEPIA, stroke_width=1.5, fill_color=sq_fill, fill_opacity=1)
            arr = CurvedArrow(P(0, 0), P(0.5 if turn == "right" else -0.5, 0.45), angle=-PI / 2 if turn == "right"
                              else PI / 2, color=RED_INK, stroke_width=4, tip_length=0.16)
            arr.move_to(P(0, 0))
            txt = VGroup(serif(f"on {'white' if sq_fill != INK else 'black'}:", 24, INK),
                         serif(f"turn {turn}", 30, color)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            return VGroup(VGroup(sq, arr), txt).arrange(RIGHT, buff=0.35)

        r1 = rule_card("#f6eedb", "right", RED_INK).move_to(P(3.3, 1.6))
        r2 = rule_card(INK, "left", RED_INK).move_to(P(3.3, 0.25))
        r2[0][1].set_color(PAPER)
        r3 = VGroup(serif("then flip the square's colour,", 24, INK),
                    serif("and step forward", 24, INK)).arrange(DOWN, buff=0.06).move_to(P(3.3, -1.15))
        line("On a white square, the ant turns right. On a black square, it turns left.", FadeIn(r1, shift=LEFT * 0.2),
             run_time=0.8)
        self.wait(max(0.3, rest() - 2.4))
        self.play(FadeIn(r2, shift=LEFT * 0.2), run_time=0.8)
        self.vo_wait()

        def step_anim(rt):
            c = (ant.x, ant.y)
            was_white = ant.g[c] == 0
            ant.step()
            sq = cells.get(c)
            anims = []
            if sq is not None:
                anims.append(sq.animate.set_fill(INK if was_white else "#f6eedb"))
            target = g_center + np.array([ant.x * size, ant.y * size, 0])
            anims.append(marker.animate.move_to(target).rotate(-PI / 2 if was_white else PI / 2))
            self.play(*anims, run_time=rt)

        line("Either way, it flips the colour of the square, and steps forward. That is all.", FadeIn(r3), run_time=0.8)
        n_slow = 6
        for k in range(n_slow):
            step_anim(max(0.35, (rest() - 0.2) / (n_slow - k)) if k < n_slow - 1 else 0.4)
        self.vo_wait()

        # ================= the obvious guess, and the first few hundred steps =================
        guess = ink_card(VGroup(note("the obvious guess", 15, INK), serif("simple rules,", 28, INK),
                                serif("simple behaviour", 28, RED_INK)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(3.3, 0.2))
        line("What should two rules this simple do? Surely something simple. A loop, perhaps, or a neat repeating "
             "shape.", FadeOut(VGroup(r1, r2, r3)), FadeIn(guess, scale=1.05), run_time=0.9)
        for k in range(8):
            step_anim(0.22)
        self.vo_wait()

        # switch to the fast view: same ant, same state
        win1 = (-8, 8, -8, 8)
        view1 = AntView(ant, win1, 5.6, P(-3.0, -0.05), px=10, marker=0.28)
        v1 = view1.mob()
        self.play(FadeOut(grid), FadeOut(marker), FadeIn(v1), run_time=0.5)
        cnt = always_redraw(lambda: VGroup(note("step", 16, INK), serif(f"{int(view1.t.get_value()):,}", 40, RED_INK))
                            .arrange(DOWN, buff=0.05).move_to(P(3.3, 2.1)))
        phase1 = serif("simplicity", 30, INK, italic=True).move_to(P(3.3, 0.9))
        line("And for the first few hundred steps, that is what you see. Small, tidy, often symmetrical patterns.",
             FadeOut(guess), FadeIn(cnt), FadeIn(phase1), run_time=0.8)
        for stop in (184, 236, 386):
            self.play(view1.t.animate.set_value(stop), run_time=max(1.0, rest() / 4), rate_func=linear)
            self.wait(0.6)
        self.vo_wait()

        # ================= chaos =================
        win2 = WIN
        view2 = AntView(ant, win2, 5.6, P(-2.6, -0.05), px=6, marker=0.2)
        v2 = view2.mob()
        cnt.clear_updaters()
        cnt2 = always_redraw(lambda: VGroup(note("step", 16, INK), serif(f"{int(view2.t.get_value()):,}", 40, RED_INK))
                             .arrange(DOWN, buff=0.05).move_to(P(4.1, 2.1)))
        phase2 = serif("chaos", 30, RED_INK, italic=True).move_to(P(4.1, 0.9))
        v1.clear_updaters()
        line("Then it falls apart. For thousands of steps, the ant wanders and builds an irregular mess, with no "
             "pattern you can see.", FadeOut(v1), FadeIn(v2), FadeOut(cnt), FadeIn(cnt2), FadeOut(phase1),
             FadeIn(phase2), run_time=0.8)
        self.play(view2.t.animate.set_value(6500), run_time=max(2.0, rest()), rate_func=smooth)
        line("Keep watching. After nine thousand, nine hundred and seventy-seven steps, something changes.",
             view2.t.animate.set_value(ONSET - 400), run_time=1.0, rate_func=linear)
        self.play(view2.t.animate.set_value(ONSET), run_time=max(0.5, rest() - 0.3), rate_func=linear)
        self.vo_wait()

        # ================= the highway =================
        phase3 = serif("a highway", 30, BLUE_INK, italic=True).move_to(P(4.1, 0.9))
        line("The ant starts building a road. The same hundred and four steps, over and over, each time carrying it "
             "two squares along a diagonal.", FadeOut(phase2), FadeIn(phase3), view2.t.animate.set_value(ONSET + 208),
             run_time=1.5, rate_func=linear)
        self.play(view2.t.animate.set_value(ONSET + 1250), run_time=max(1.0, rest() - 2.0), rate_func=linear)
        per = VGroup(serif("104 steps", 30, BLUE_INK), note("then the same again,", 16, INK),
                     note("two squares further along", 16, INK)).arrange(DOWN, buff=0.06).move_to(P(4.1, -0.5))
        self.play(FadeIn(per), run_time=0.8)
        self.vo_wait()
        x0, x1, y0, y1 = win2
        p_on = cell_point(_p[ONSET, 0], _p[ONSET, 1], x0, x1, y0, y1, 5.6, P(-2.6, -0.05))
        hw = Arrow(p_on + P(0.25, -0.25), p_on + P(-1.9, -2.4), buff=0, color=BLUE_INK, stroke_width=4,
                   max_tip_length_to_length_ratio=0.08)
        line("It never stops. The road runs on forever.", Create(hw), view2.t.animate.set_value(ONSET + 1700),
             run_time=max(1.5, rest()), rate_func=linear)
        self.vo_wait()
        v2.clear_updaters()
        cnt2.clear_updaters()
        self.play(clear(), FadeOut(Group(v2, cnt2, phase3, per, hw, head)), run_time=0.7)

        # ================= the puzzle: no shortcut =================
        head = spaced("The puzzle", 18, SEPIA).move_to(P(0, 3.05))
        rules_s = ink_card(VGroup(serif("white: turn right", 26, INK), serif("black: turn left", 26, INK),
                                  serif("flip, step forward", 26, INK)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(-3.6, 0.6))
        missing = VGroup(serif("roads?", 30, RED_INK, italic=True), serif("9,977?", 30, RED_INK, italic=True),
                         serif("104?", 30, RED_INK, italic=True)).arrange(DOWN, buff=0.25).move_to(P(0.2, 0.6))
        run_it = ink_card(VGroup(serif("To find out,", 28, INK), serif("run it.", 36, RED_INK, bold=True))
                          .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(3.9, 0.6))
        line("Here is the puzzle. The rules say nothing about roads, or about ten thousand steps. To find out what the "
             "ant will do, you have to run it.", FadeIn(head), FadeIn(rules_s), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in missing], lag_ratio=0.4), run_time=1.6)
        self.wait(max(0.3, rest() - 1.0))
        self.play(FadeIn(run_it, scale=1.05), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(rules_s, missing, run_it)), run_time=0.5)

        # ================= other starts =================
        views, labels, cnts = [], VGroup(), []
        xs = (-4.4, 0.0, 4.4)
        for k, seed in enumerate((4, 8, 0)):
            cells0, on = STARTS[seed]
            fa = Ant(cells0).run_to(on + 1400)
            bx0, bx1, by0, by1 = fa.bbox()
            side = max(bx1 - bx0, by1 - by0) + 4
            cxm, cym = (bx0 + bx1) // 2, (by0 + by1) // 2
            win = (cxm - side // 2, cxm - side // 2 + side, cym - side // 2, cym - side // 2 + side)
            vw = AntView(Ant(cells0), win, 3.2, P(xs[k], 0.75), px=4, marker=0.12)
            views.append((vw, on))
            labels.add(VGroup(note(f"start {k + 1}: {len(cells0)} black squares", 14, INK),
                              serif(f"highway from step {on:,}", 20, BLUE_INK))
                       .arrange(DOWN, buff=0.04).move_to(P(xs[k], -1.25)))
        mobs = [vw.mob() for vw, _ in views]
        ours = note("three random starts we ran ourselves (all 12 we tried built a highway)", 14).move_to(P(0, 2.6))
        line("Start the ant on other patterns of black squares, and every finite start people have tried ends on a "
             "highway. But no one has proved that it always will.", *[FadeIn(m) for m in mobs], FadeIn(ours),
             run_time=0.8)
        d = max(3.0, rest() - 2.2)
        self.play(*[vw.t.animate.set_value(on + 1400) for vw, on in views], run_time=d, rate_func=linear)
        self.play(FadeIn(labels), run_time=0.8)
        self.vo_wait()
        for m in mobs:
            m.clear_updaters()
        unproved = stamp(r"\text{not proved}", size=40).move_to(P(4.6, 2.5))
        proved = ink_card(VGroup(note("proved", 15, INK), serif("the ant can never stay trapped", 24, INK),
                                 serif("inside a finite region", 24, INK)).arrange(DOWN, buff=0.06), pad=0.22) \
            .move_to(P(0, -1.55))
        self.play(FadeIn(unproved, scale=1.3), run_time=0.6)
        line("What has been proved is smaller: the ant can never stay trapped inside a finite region.",
             FadeOut(labels), FadeIn(proved, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(Group(*mobs, ours, unproved, proved, head)), run_time=0.6)

        # ================= universal =================
        head = spaced("A computer in disguise", 18, SEPIA).move_to(P(0, 3.05))
        names = VGroup(serif("Anahí Gajardo · Andrés Moreira · Eric Goles", 28, INK),
                       note("Discrete Applied Mathematics (2002)", 15)).arrange(DOWN, buff=0.08).move_to(P(0, 2.2))
        # an AND gate and an OR gate feeding a NOT, drawn plainly
        def gate(label, pos):
            body = VGroup(Line(P(-0.45, 0.35), P(0.05, 0.35), color=INK, stroke_width=3),
                          Line(P(-0.45, -0.35), P(0.05, -0.35), color=INK, stroke_width=3),
                          Line(P(-0.45, 0.35), P(-0.45, -0.35), color=INK, stroke_width=3),
                          Arc(radius=0.35, start_angle=-PI / 2, angle=PI, color=INK, stroke_width=3)
                          .move_arc_center_to(P(0.05, 0)))
            t = serif(label, 18, RED_INK).move_to(P(-0.1, 0))
            return VGroup(body, t).move_to(pos)
        g1, g2, g3 = gate("AND", P(-1.5, 0.9)), gate("OR", P(-1.5, -0.6)), gate("AND", P(0.6, 0.15))
        wires = VGroup(*[Line(a, b, color=SEPIA, stroke_width=2.5) for a, b in (
            (P(-2.8, 1.1), P(-1.95, 1.1)), (P(-2.8, 0.7), P(-1.95, 0.7)), (P(-2.8, -0.4), P(-1.95, -0.4)),
            (P(-2.8, -0.8), P(-1.95, -0.8)), (P(-1.05, 0.9), P(0.15, 0.35)), (P(-1.05, -0.6), P(0.15, -0.05)),
            (P(1.05, 0.15), P(1.9, 0.15)))])
        circ = VGroup(g1, g2, g3, wires).shift(LEFT * 2.2)
        circ_l = note("any logic circuit (schematic)", 15, INK).next_to(circ, DOWN, buff=0.25)
        eq = MathTex(r"\Rightarrow", font_size=60, color=RED_INK).move_to(P(0.4, 0.15))
        small = Ant().run_to(ONSET + 700)
        img = ant_image(small, *WIN, 2.8, P(3.6, 0.15), px=4)
        img_l = note("an ant's trail (illustration)", 15, INK).next_to(img, DOWN, buff=0.15)
        univ = serif("In principle: a universal computer", 28, RED_INK).move_to(P(0, -2.25))
        line("And in 2002, Anahí Gajardo, Andrés Moreira and Eric Goles showed that, with the right starting pattern, "
             "the ant's path can compute any logic circuit.", FadeIn(head), FadeIn(names), run_time=0.8)
        self.play(Create(wires), FadeIn(VGroup(g1, g2, g3)), FadeIn(circ_l), run_time=1.5)
        self.play(FadeIn(eq), FadeIn(img), FadeIn(img_l), run_time=0.8)
        self.vo_wait()
        line("In principle, the ant is a universal computer.", FadeIn(univ, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(Group(head, names, circ, circ_l, eq, img, img_l, univ)), run_time=0.6)

        # ================= Los Alamos, 1987, and the edge of chaos =================
        cl2 = cameo("collar", 0.8).move_to(P(-4.6, 0.9))
        cl2_l = VGroup(serif("Chris Langton", 24, INK), note("silhouette stylised", 12)).arrange(DOWN, buff=0.05) \
            .next_to(cl2, DOWN, buff=0.2)
        ws = ink_card(VGroup(note("Los Alamos, New Mexico · September 1987", 15, INK),
                             serif("the first workshop on", 26, INK),
                             serif("Artificial Life", 34, RED_INK)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(1.2, 1.6))
        line("In September 1987, Langton gathered scientists at Los Alamos for the first workshop on artificial life.",
             FadeIn(cl2), FadeIn(cl2_l), FadeIn(ws, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        bar_y = -0.6
        bar = VGroup(*[Rectangle(width=0.1, height=0.4, stroke_width=0,
                                 fill_color=interpolate_color(ManimColor(BLUE_INK), ManimColor(RED_INK), i / 79),
                                 fill_opacity=0.75).move_to(P(-2.8 + 0.1 * i, bar_y)) for i in range(80)])
        lo = note("frozen order", 17, BLUE_INK).next_to(bar, DOWN, buff=0.15).align_to(bar, LEFT)
        hi = note("chaos", 17, RED_INK).next_to(bar, DOWN, buff=0.15).align_to(bar, RIGHT)
        edge = VGroup(Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI)
                      .move_to(P(1.15, bar_y + 0.38)),
                      serif("the edge of chaos", 26, INK, italic=True).move_to(P(1.15, bar_y + 0.75)))
        cite = note("Langton, “Computation at the edge of chaos”, Physica D (1990) · his idea, not a law", 13) \
            .move_to(P(1.2, -1.95))
        line("He argued that life-like complexity is found at the boundary between frozen order and chaos. He called "
             "it the edge of chaos.", FadeIn(bar), FadeIn(lo), FadeIn(hi), run_time=1.0)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(edge, shift=DOWN * 0.1), FadeIn(cite), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cl2, cl2_l, ws, bar, lo, hi, edge, cite)), run_time=0.6)

        # ================= why it matters =================
        why = VGroup(serif("Simple local rules", 32, INK),
                     serif("do not promise simple behaviour.", 32, RED_INK)).arrange(DOWN, buff=0.14).move_to(P(0, 1.2))
        ex = VGroup(*[note(t, 20, INK) for t in ("traffic", "markets", "software")]).arrange(RIGHT, buff=1.4) \
            .move_to(P(0, -0.4))
        line("Why does this matter now? Simple local rules do not promise simple behaviour. In traffic, in markets and "
             "in software, small rules can add up to surprises.", FadeIn(why[0]), run_time=0.8)
        self.play(FadeIn(why[1]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.1) for e in ex], lag_ratio=0.4), run_time=1.2)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(why, ex)), run_time=0.6)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code_lines = [
            "grid = set()                   # the black squares",
            "x, y, d = 0, 0, 0              # d: 0 up, 1 right, 2 down, 3 left",
            "for step in range(11000):",
            "    if (x, y) in grid:  d = (d - 1) % 4; grid.remove((x, y))",
            "    else:               d = (d + 1) % 4; grid.add((x, y))",
            "    x += [0, 1, 0, -1][d];  y += [1, 0, -1, 0][d]",
        ]
        code = VGroup(*[Text(c.strip(), font="DejaVu Sans Mono", font_size=19, color=INK) for c in code_lines]) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        ch_w = Text("x" * 20, font="DejaVu Sans Mono", font_size=19).width / 20
        for t, c in zip(code, code_lines):      # Pango drops leading spaces, so indent by hand
            t.shift(RIGHT * ch_w * (len(c) - len(c.lstrip(" "))))
        code_c = ink_card(code, pad=0.3).move_to(P(0, 1.0))
        line("Try it yourself. Code Langton's ant. It takes only a handful of lines.", FadeIn(tiy), FadeIn(code_c),
             run_time=1.0)
        self.vo_wait()
        chal = VGroup(serif("1. Scatter a few black squares: when does the highway start?", 22, INK),
                      serif("2. Add a third colour (turn left, left, right...): what grows?", 22, RED_INK)) \
            .arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(P(0, -1.65))
        line("Then change the start. Scatter a few black squares, and count how long the ant takes to find its "
             "highway. Or give it a third colour, and see what it builds.", FadeIn(chal[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(chal[1]), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, code_c, chal)), run_time=0.6)

        # ================= close =================
        fin = Ant().run_to(11700)
        img_f = ant_image(fin, *WIN, 4.6, P(0, 0.7), px=6)
        last = VGroup(serif("Two rules, ten thousand steps of mess, and then a road.", 28, INK),
                      serif("Nobody told the ant to build it.", 28, RED_INK)).arrange(DOWN, buff=0.12) \
            .move_to(P(0, -2.25))
        line("Two rules, ten thousand steps of mess, and then a road. Nobody told the ant to build it.",
             FadeIn(img_f), FadeIn(last[0]), run_time=1.2)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.5)
        self.play(clear(), FadeOut(Group(img_f, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after M. M. Waldrop, Complexity (1992) · sources in the episode notes", 17),
                     note("facts checked against Langton, Physica D (1986); Gajardo, Moreira & Goles, Discrete Appl. "
                          "Math. (2002); K. Kelly, Out of Control (1994); MathWorld; and others", 16),
                     note("silhouettes stylised · every ant pattern computed from the two rules · circuit schematic · "
                          "Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class LangtonsAntThumb(Scene):
    """Still: manim -qh -s episodes/I055_langtons_ant.py LangtonsAntThumb"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # left: chaos at step 9,977 -> red arrow -> the highway at step 11,700 (both computed)
        a1 = Ant().run_to(ONSET)
        a2 = Ant().run_to(11700)
        bx = a1.bbox()
        before = ant_image(a1, bx[0] - 1, bx[1] + 1, bx[2] - 1, bx[3] + 1, 2.3, P(-5.05, 1.25), px=6, grid=False)
        bx2 = a2.bbox()
        after = ant_image(a2, bx2[0] - 1, bx2[1] + 1, bx2[2] - 1, bx2[3] + 1, 2.9, P(-1.75, -0.75), px=6,
                          grid=False)
        b_l = serif("step 9,977: chaos", 24, INK, italic=True).next_to(before, UP, buff=0.12)
        a_l = serif("then a highway, forever", 24, BLUE_INK, italic=True).next_to(after, DOWN, buff=0.12)
        arrow = CurvedArrow(before.get_right() + RIGHT * 0.15 + DOWN * 0.1, after.get_top() + UP * 0.15 + RIGHT * 0.3,
                            angle=-PI / 3, color=RED_INK, stroke_width=7, tip_length=0.3)
        rules = MathTex(r"\text{white}\to\text{right}\quad\text{black}\to\text{left}", font_size=34, color=RED_INK) \
            .move_to(P(-2.6, -3.0))
        # right: title block
        t1 = serif("Langton's", 74, INK, bold=True)
        t2 = serif("Ant", 74, INK, bold=True)
        hook = serif("2 rules → a road", 50, RED_INK, bold=True)
        s1 = serif("ten thousand steps of chaos, then order", 24, INK, italic=True)
        s2 = serif("a graduate student's tiny creature", 24, SEPIA, italic=True)
        s3 = serif("University of Michigan, 1986", 22, FADED, italic=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.28,
                                                                                     aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.0))
        block.move_to([4.0, 0.15, 0]).align_to(np.array([1.25, 0, 0]), LEFT)
        self.add(before, b_l, arrow, after, a_l, rules, block)


class LangtonsAntShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I055_langtons_ant.py LangtonsAntShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text, 25)]).arrange(DOWN, buff=0.07)
            if new.width > 3.8:
                new.scale_to_fit_width(3.8)
            new.move_to([0, -1.85, 0])
            if new.get_top()[1] > -1.3:
                new.shift(DOWN * (new.get_top()[1] + 1.3))
            bg = BackgroundRectangle(new, color=PAPER, fill_opacity=0.85, buff=0.08)
            new = VGroup(bg, new)
            anim = FadeIn(new, shift=UP * 0.08) if caption[0] is None else \
                AnimationGroup(FadeOut(caption[0], run_time=0.25), FadeIn(new, shift=UP * 0.08), lag_ratio=0.5)
            caption[0] = new
            return anim

        def line(text, *anims, run_time=0.8, **kw):
            self.play(say(text), *anims, run_time=run_time, **kw)

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        top = VGroup(serif("Langton's Ant", 28, RED_INK, bold=True), note("University of Michigan, 1986", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        size = 0.3
        g_center = P(0, 0.4)
        grid, cells = square_grid(9, size, g_center)
        ant = Ant()
        marker = ant_marker(0.28).move_to(g_center)
        line("In 1986, Chris Langton invented an ant with just two rules.", FadeIn(top), FadeIn(grid),
             FadeIn(marker), run_time=1.0)
        self.vo_wait()

        rules = VGroup(serif("white: turn right", 20, INK), serif("black: turn left", 20, INK),
                       note("flip the colour, step forward", 15, RED_INK)).arrange(DOWN, buff=0.05) \
            .move_to(P(0, 2.2))

        def step_anim(rt):
            c = (ant.x, ant.y)
            was_white = ant.g[c] == 0
            ant.step()
            anims = []
            if c in cells:
                anims.append(cells[c].animate.set_fill(INK if was_white else "#f6eedb"))
            anims.append(marker.animate.move_to(g_center + np.array([ant.x * size, ant.y * size, 0]))
                         .rotate(-PI / 2 if was_white else PI / 2))
            self.play(*anims, run_time=rt)

        line("On a white square, turn right. On a black square, turn left. Flip the colour, and step forward.",
             FadeOut(top[1]), FadeIn(rules), run_time=0.8)
        k = 0
        while rest() > 0.5 and k < 16:
            step_anim(0.32)
            k += 1
        self.vo_wait()

        view = AntView(ant, WIN, 3.2, P(0, 0.75), px=6, marker=0.14)
        vm = view.mob()
        cnt = always_redraw(lambda: serif(f"step {int(view.t.get_value()):,}", 24, RED_INK).move_to(P(0, 2.95)))
        line("For a few hundred steps, you get tidy patterns. Then thousands of steps of chaos.",
             FadeOut(VGroup(grid, marker, rules, top[0])), FadeIn(vm), FadeIn(cnt), run_time=0.6)
        self.play(view.t.animate.set_value(400), run_time=1.6, rate_func=linear)
        self.play(view.t.animate.set_value(7000), run_time=max(1.0, rest()), rate_func=smooth)
        line("Then, after nine thousand, nine hundred and seventy-seven steps, it starts building a road, and it "
             "never stops.", view.t.animate.set_value(ONSET), run_time=2.2, rate_func=linear)
        self.play(view.t.animate.set_value(11700), run_time=max(1.0, rest()), rate_func=linear)
        vm.clear_updaters()
        cnt.clear_updaters()
        nothing = ink_card(VGroup(note("the rules mention", 14, INK), serif("no road", 22, RED_INK, bold=True))
                           .arrange(DOWN, buff=0.04), pad=0.14).move_to(P(-1.0, 2.0))
        line("Nothing in the two rules says road. You only find it by running them.", FadeIn(nothing, scale=1.1),
             run_time=0.8)
        self.vo_wait()

        q = VGroup(serif("Does every start", 24, INK), serif("end on a road?", 24, RED_INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.85))
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA), serif("Langton's Ant", 22, INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, -0.85))
        line("Does every start end on a road? Nobody has proved it. The full story is on the channel.",
             FadeOut(cnt), FadeOut(nothing), FadeIn(q), run_time=0.8)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), FadeOut(full), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
