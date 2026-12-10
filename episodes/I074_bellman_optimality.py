"""I074 The Principle of Optimality, a Science Stories episode.

Story after Richard Bellman, Eye of the Hurricane: An Autobiography (1984), as excerpted in S. Dreyfus,
"Richard Bellman on the birth of dynamic programming", Operations Research 50(1), 2002.
Script and sources: episodes/I074_script.md
The 5 x 5 grid is a toy example (not one of Bellman's problems). Every number said about it (the greedy cost,
the 70 routes, the best cost, the values) is computed below and checked with asserts.

Render:  manim -qh --frame_rate 30 episodes/I074_bellman_optimality.py BellmanOptimality
Then:    scripts/finish_video.sh media/videos/I074_bellman_optimality/1080p30/BellmanOptimality.mp4 out/I074_bellman_optimality.mp4
Thumb:   manim -qh -s episodes/I074_bellman_optimality.py BellmanThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I074_bellman_optimality.py BellmanShort
"""
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Bellman's": "bˈɛlmənz",
    "RAND": "ɹˈænd",
    "Bellman-Ford": "bˈɛlmən fˈɔːɹd",
    "AlphaGo Zero": "ˈælfəɡˌoʊ zˈɪɹoʊ",
    "multistage": "mˌʌltistˈeɪdʒ",
    "a RAND colleague": "ɐ ɹˈænd kˈɑːliːɡ",      # otherwise "a" is split off before RAND and read as the letter A
})

# ---------------- the toy grid, and every number said about it ----------------
G = np.array([
    [3, 1, 1, 1, 9],
    [4, 7, 6, 1, 8],
    [2, 3, 8, 9, 7],
    [1, 2, 2, 9, 8],
    [6, 4, 1, 2, 1]])
N = 5


def values(g):
    n = len(g)
    v = np.zeros_like(g)
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            nb = ([v[i + 1, j]] if i + 1 < n else []) + ([v[i, j + 1]] if j + 1 < n else [])
            v[i, j] = g[i, j] + (min(nb) if nb else 0)
    return v


V = values(G)


def greedy(g):
    n = len(g)
    i = j = 0
    path = [(0, 0)]
    while (i, j) != (n - 1, n - 1):
        opts = ([(g[i, j + 1], i, j + 1)] if j + 1 < n else []) + ([(g[i + 1, j], i + 1, j)] if i + 1 < n else [])
        _, i, j = min(opts)
        path.append((i, j))
    return path


def best_path(v):
    n = len(v)
    i = j = 0
    path = [(0, 0)]
    while (i, j) != (n - 1, n - 1):
        opts = ([(v[i, j + 1], i, j + 1)] if j + 1 < n else []) + ([(v[i + 1, j], i + 1, j)] if i + 1 < n else [])
        _, i, j = min(opts)
        path.append((i, j))
    return path


def all_route_costs(g):
    n = len(g)
    out = []
    for downs in itertools.combinations(range(2 * n - 2), n - 1):
        i = j = 0
        s = g[0, 0]
        for k in range(2 * n - 2):
            if k in downs:
                i += 1
            else:
                j += 1
            s += g[i, j]
        out.append(s)
    return out


GREEDY = greedy(G)
BEST = best_path(V)
COSTS = all_route_costs(G)
assert sum(G[p] for p in GREEDY) == 31                       # "The greedy route costs thirty-one."
assert [G[p] for p in GREEDY[1:4]] == [1, 1, 1]               # "A one. Then another one. Then another."
assert len(COSTS) == 70 and min(COSTS) == 18 == V[0, 0]       # "seventy of them, and the best costs eighteen"
assert sum(G[p] for p in BEST) == 18
assert math.comb(18, 9) == 48620                              # 10 x 10 grid
assert round(math.comb(38, 19) / 1e9) == 35                   # 20 x 20 grid: about thirty-five billion
assert V[4, 4] == 1 and V[3, 4] == 9 and V[4, 3] == 3 and V[3, 3] == 12   # the first squares filled in
assert BEST[:4] == [(0, 0), (1, 0), (2, 0), (3, 0)]           # "slips down the left side"
assert all(G[p] < 8 for p in BEST)                            # ...and avoids the wall of nines and eights
DIE = np.random.default_rng(6).integers(1, 7, size=(5, 5))   # the try-it grid: costs from a die
assert DIE.min() >= 1 and DIE.max() <= 6
SPLIT = 4                                                     # stop on the best route at BEST[4] = (3, 1)
assert BEST[SPLIT] == (3, 1)


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def bellman_cameo(scale=0.85):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)          # no moustache: a plain 1950s profile, stylised
    return c


class Grid(VGroup):
    """The toy grid: squares with their costs; values (cost to finish) can be written in red."""

    def __init__(self, s=0.82, center=P(-3.3, 0.15), g=G):
        super().__init__()
        self.s, self.c, self.g = s, center, g
        self.n = len(g)
        self.cells = {}
        self.costs = {}
        self.vals = {}
        for i in range(self.n):
            for j in range(self.n):
                sq = Square(s, stroke_color=INK, stroke_width=1.6, fill_color=PAPER, fill_opacity=0.9) \
                    .move_to(self.pos(i, j))
                t = serif(str(g[i, j]), int(34 * s / 0.82), INK).move_to(self.pos(i, j)).set_z_index(3)
                self.cells[i, j], self.costs[i, j] = sq, t
                self.add(sq, t)
        self.border = Rectangle(width=self.n * s + 0.08, height=self.n * s + 0.08, color=INK, stroke_width=2.4) \
            .move_to(center)
        self.add(self.border)
        self.start = note("start", int(15 * s / 0.82), SEPIA).next_to(self.cells[0, 0], UP, buff=0.08)
        self.finish = note("finish", int(15 * s / 0.82), SEPIA).next_to(self.cells[self.n - 1, self.n - 1], DOWN,
                                                                        buff=0.08)
        self.add(self.start, self.finish)

    def pos(self, i, j):
        h = (self.n - 1) / 2
        return self.c + P((j - h) * self.s, (h - i) * self.s)

    def corner_cost(self, i, j):
        """Shrink the cost into the top-left corner, to make room for the value."""
        t = self.costs[i, j]
        return t.animate.scale(0.5).move_to(self.pos(i, j) + P(-0.27, 0.25) * self.s / 0.82)

    def value_label(self, i, j, v=None):
        v = V[i, j] if v is None else v
        m = serif(str(v), int(32 * self.s / 0.82), RED_INK, bold=True).move_to(self.pos(i, j) + P(0.06, -0.06) * self.s) \
            .set_z_index(3)
        self.vals[i, j] = m
        return m

    def path_points(self, path):
        return [self.pos(i, j) for i, j in path]

    def shade(self, path, color=RED_INK, opacity=0.22):
        """Tint the squares of a route (the numbers stay readable on top)."""
        return VGroup(*[self.cells[p].copy().set_fill(color, opacity=opacity).set_stroke(width=0).set_z_index(1)
                        for p in path])

    def thin_route(self, path, color=RED_INK, width=3.5, opacity=0.75):
        return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity) \
            .set_points_as_corners(self.path_points(path)).set_z_index(2)


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


class BellmanOptimality(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)
        caption = [None]

        def say(text):
            self.vo(text)
            new = subtitle_group(text)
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

        def done():
            self.vo_wait()

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("The Principle of Optimality", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how Richard Bellman learned to plan backwards", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Richard Bellman, Eye of the Hurricane: An Autobiography (1984)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. The principle of optimality.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Bellman at RAND, 1950 =================
        bm = bellman_cameo(0.9).move_to(P(-4.4, 0.9))
        bm_l = VGroup(serif("Richard Bellman", 26, INK), note("aged 30 · mathematician", 15)) \
            .arrange(DOWN, buff=0.05).next_to(bm, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(bm_l, DOWN, buff=0.08)
        rand = ink_card(VGroup(spaced("Autumn 1950", 16, SEPIA), serif("the RAND Corporation", 28, INK),
                               note("a research centre working for the US Air Force", 17, INK))
                        .arrange(DOWN, buff=0.1), pad=0.3).move_to(P(1.9, 1.6))
        line("In the autumn of 1950, a thirty-year-old mathematician named Richard Bellman was working at the "
             "RAND Corporation, a research centre for the US Air Force.", FadeIn(bm), FadeIn(bm_l), FadeIn(sil_n),
             run_time=1.0)
        self.play(FadeIn(rand, shift=UP * 0.1), run_time=0.8)
        done()

        # decision chain: stages of choices
        xs = [-0.6, 0.9, 2.4, 3.9, 5.4]
        ys = [0.55, -0.35, -1.25]
        nodes = {(0, 1): Dot(P(xs[0], ys[1]), radius=0.09, color=INK)}
        for k in range(1, 5):
            for r in range(3):
                nodes[k, r] = Dot(P(xs[k], ys[r]), radius=0.08, color=INK)
        edges = VGroup()
        emap = {}
        for k in range(4):
            srcs = [1] if k == 0 else [0, 1, 2]
            for a in srcs:
                for b in range(3):
                    e = Line(nodes[k, a].get_center(), nodes[k + 1, b].get_center(), color=FADED, stroke_width=1.4)
                    emap[k, a, b] = e
                    edges.add(e)
        stage_l = VGroup(*[note(f"choice {k + 1}", 14, SEPIA).move_to(P((xs[k] + xs[k + 1]) / 2, 1.0))
                           for k in range(4)])
        chain = VGroup(edges, *nodes.values())
        line("His job was to study what he called multistage decision processes.", FadeOut(rand),
             FadeIn(chain), run_time=1.0)
        done()
        pick = [1, 0, 2, 1, 1]
        hl = [emap[k, pick[k], pick[k + 1]] for k in range(4)]
        line("Problems where you make one choice, then another, then another, and every choice changes the ones "
             "still to come.", FadeIn(stage_l), run_time=0.8)
        self.play(LaggedStart(*[e.animate.set_stroke(RED_INK, 4) for e in hl], lag_ratio=0.6),
                  run_time=max(1.0, rest() - 0.3))
        done()
        line("His first task, he later wrote, was to find a name for them. And that was harder than it sounds.",
             run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(chain, stage_l)), run_time=0.6)

        # ================= the name =================
        q1 = ink_card(VGroup(note("“a pathological fear and hatred", 24, INK),
                             note("of the word, research”", 24, RED_INK),
                             note("Bellman, Eye of the Hurricane (1984), p. 159", 13, INK)).arrange(DOWN, buff=0.08),
                      pad=0.25).move_to(P(1.9, 1.5))
        wil = note("his description of the Secretary of Defense, Charles Wilson", 15, SEPIA).next_to(q1, DOWN, buff=0.15)
        line("In his telling, the Secretary of Defense, Charles Wilson, had a pathological fear and hatred of the "
             "word research.", FadeIn(q1, shift=DOWN * 0.1), FadeIn(wil), run_time=0.9)
        done()
        line("So Bellman needed a name that would hide the mathematics.", run_time=0.7)
        done()
        w_prog = serif("Programming", 46, INK, bold=True).move_to(P(1.9, -0.8))
        w_prog_n = note("in 1950: planning, a schedule of actions, not computer code", 16).next_to(w_prog, DOWN, buff=0.1)
        line("He chose programming, which then meant planning, not writing code.",
             FadeOut(q1), FadeOut(wil), FadeIn(w_prog, shift=UP * 0.1), FadeIn(w_prog_n), run_time=0.9)
        done()
        w_dyn = serif("Dynamic", 46, RED_INK, bold=True).next_to(w_prog, UP, buff=0.25)
        line("And he added dynamic, because, he wrote, it's impossible to use the word dynamic in a pejorative sense.",
             FadeIn(w_dyn, shift=DOWN * 0.1), run_time=0.9)
        done()
        q2 = ink_card(VGroup(note("“It was something not even", 24, INK), note("a Congressman could object to.”", 24, RED_INK))
                      .arrange(DOWN, buff=0.06), pad=0.22).move_to(P(1.9, 2.3))
        line("It was, in his words, something not even a Congressman could object to.",
             FadeIn(q2, shift=DOWN * 0.1), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(q2, w_dyn, w_prog, w_prog_n)), run_time=0.6)
        tl = NumberLine(x_range=[1950, 1954, 1], length=6.4, color=INK, include_numbers=False,
                        stroke_width=2).move_to(P(1.9, 0.6))
        yrs = VGroup(*[serif(str(y), 18, INK).next_to(tl.n2p(y), DOWN, buff=0.15) for y in range(1950, 1955)])
        m1 = VGroup(Dot(tl.n2p(1950.8), color=SEPIA), note("the naming, as he told it", 15, SEPIA))
        m1[1].next_to(m1[0], UP, buff=0.15)
        m2 = VGroup(Dot(tl.n2p(1952.6), color=SEPIA), note("first papers on dynamic programming", 15, SEPIA))
        m2[1].next_to(m2[0], UP, buff=0.55)
        m3 = VGroup(Dot(tl.n2p(1953.08), color=RED_INK), note("Wilson becomes Secretary of Defense", 15, RED_INK))
        m3[1].next_to(m3[0], DOWN, buff=0.6)
        line("It's a good story. But the dates don't quite fit.", Create(tl), FadeIn(yrs), FadeIn(m1), run_time=1.0)
        done()
        line("Wilson only became Secretary of Defense in January 1953, and Bellman was already publishing on "
             "dynamic programming in 1952.", FadeIn(m3, shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 3.0))
        self.play(FadeIn(m2, shift=DOWN * 0.1), run_time=0.7)
        done()
        line("So memory may have polished the story. What isn't in doubt is the idea behind the name.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(tl, yrs, m1, m2, m3, bm, bm_l, sil_n)), run_time=0.8)

        # ================= the puzzle =================
        g = Grid()
        toy = note("a toy example", 15).move_to(P(-3.3, 2.75))
        line("Here's a small version of the kind of problem he faced.", FadeIn(g), FadeIn(toy), run_time=1.0)
        done()
        rule = VGroup(serif("Each number:", 24, INK), serif("the cost of stepping there", 24, INK),
                      note("say, minutes of travel", 18)).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(P(2.6, 1.6))
        line("A grid of squares. Each number is the cost of stepping on that square, say, minutes of travel.",
             FadeIn(rule), run_time=0.8)
        done()
        moves = VGroup(serif("Start top left, finish bottom right.", 22, INK),
                       serif("Move only right or down.", 22, INK)).arrange(DOWN, buff=0.08, aligned_edge=LEFT) \
            .next_to(rule, DOWN, buff=0.45, aligned_edge=LEFT)
        arrows = VGroup(Arrow(P(0, 0), P(0.6, 0), color=RED_INK, buff=0, stroke_width=5),
                        Arrow(P(0, 0), P(0, -0.6), color=RED_INK, buff=0, stroke_width=5)).arrange(RIGHT, buff=0.4) \
            .next_to(moves, DOWN, buff=0.3, aligned_edge=LEFT)
        line("Start at the top left. Finish at the bottom right. You may only move right or down.",
             FadeIn(moves), Indicate(g.cells[0, 0], color=RED_INK), run_time=0.9)
        self.play(FadeIn(arrows), Indicate(g.cells[4, 4], color=RED_INK), run_time=0.8)
        done()
        qq = serif("What’s the cheapest route?", 30, RED_INK, bold=True).next_to(arrows, DOWN, buff=0.4,
                                                                              aligned_edge=LEFT)
        line("What's the cheapest route?", FadeIn(qq, shift=UP * 0.1), run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(rule, moves, arrows, qq)), run_time=0.6)

        # ================= greedy =================
        gr_t = VGroup(serif("The greedy plan", 28, INK, bold=True),
                      note("take the cheaper of the two next squares", 18)).arrange(DOWN, buff=0.08, aligned_edge=LEFT) \
            .move_to(P(2.7, 2.2))
        line("The obvious plan is to be greedy. At every step, take the cheaper of the two next squares.",
             FadeIn(gr_t), run_time=0.8)
        done()
        pts = g.path_points(GREEDY)
        walker = Circle(radius=0.3, color=RED_INK, stroke_width=4).move_to(pts[0]).set_z_index(5)
        trail = g.shade(GREEDY[:1])
        total = [G[GREEDY[0]]]
        tot_l = VGroup(note("cost so far", 18), serif(str(total[0]), 40, RED_INK, bold=True)) \
            .arrange(RIGHT, buff=0.25).move_to(P(2.5, 0.6))
        self.add(trail)
        line("A one. Then another one. Then another. It looks wonderful.", FadeIn(walker, scale=1.5), FadeIn(tot_l),
             run_time=0.6)

        def step(k, rt):
            c = g.shade([GREEDY[k]])
            trail.add(c)
            total[0] += G[GREEDY[k]]
            nl = serif(str(total[0]), 40, RED_INK, bold=True).move_to(tot_l[1])
            self.play(walker.animate.move_to(pts[k]), FadeIn(c), Transform(tot_l[1], nl),
                      Indicate(g.costs[GREEDY[k]], color=RED_INK, scale_factor=1.3), run_time=rt)

        for k in (1, 2, 3):
            step(k, 0.9)
        done()
        wall = VGroup(*[g.cells[p].copy().set_fill(opacity=0).set_stroke(SEPIA, width=5).scale(0.9).set_z_index(4) for p in
                        [(0, 4), (1, 4), (2, 3), (2, 4), (3, 3), (3, 4)]])
        line("Then it runs into a wall of big numbers, and there's no way back.", FadeIn(wall), run_time=0.8)
        for k in range(4, len(GREEDY)):
            step(k, 0.6)
        done()
        line("The greedy route costs thirty-one.", Indicate(tot_l[1], color=RED_INK), run_time=0.8)
        done()
        lesson = VGroup(note("each choice looked good on its own,", 19, INK),
                        note("but it changed the choices that came later", 19, RED_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.7, -0.6))
        line("Each choice looked good on its own. But a choice now changes which choices you get later.",
             FadeIn(lesson), run_time=0.8)
        done()
        line("That's exactly what makes a problem multistage.", run_time=0.6)
        done()
        g_route = VGroup(trail, walker)
        self.play(clear(), FadeOut(VGroup(gr_t, lesson, wall)), FadeOut(g_route),
                  tot_l.animate.scale(0.7).move_to(P(2.0, 2.7)), run_time=0.7)
        tot_tag = note("greedy:", 16).next_to(tot_l, LEFT, buff=0.15)
        tot_l[0].set_opacity(0)
        self.add(tot_tag)

        # ================= brute force =================
        tab = VGroup(
            VGroup(serif("grid", 20, SEPIA), serif("routes", 20, SEPIA)),
            VGroup(serif("5 × 5", 26, INK), serif("70", 26, INK)),
            VGroup(serif("10 × 10", 26, INK), serif("48,620", 26, INK)),
            VGroup(serif("20 × 20", 26, INK), serif("≈ 35 billion", 26, RED_INK, bold=True)),
        )
        for r in tab:
            r[0].move_to(P(1.6, 0)), r[1].move_to(P(3.9, 0))
        tab.arrange(DOWN, buff=0.32).move_to(P(2.7, 0.5))
        for r in tab:
            r[0].set_x(1.6)
            r[1].set_x(3.9)
        rule_l = Line(P(0.9, 0), P(4.9, 0), color=INK, stroke_width=1).next_to(tab[0], DOWN, buff=0.12).set_x(2.9)
        line("The safe plan is to try every route. On this grid there are seventy of them, and the best costs "
             "eighteen.", FadeIn(tab[0]), FadeIn(rule_l), FadeIn(tab[1]), run_time=0.8)
        done()
        line("But the count explodes. A ten by ten grid has forty-eight thousand, six hundred and twenty routes.",
             FadeIn(tab[2], shift=UP * 0.1), run_time=0.8)
        done()
        line("A twenty by twenty grid has about thirty-five billion.", FadeIn(tab[3], shift=UP * 0.1), run_time=0.8)
        done()
        line("Real planning problems are far bigger still. Trying everything is hopeless.", run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(tab, rule_l)), run_time=0.6)

        # ================= backwards =================
        back_t = serif("Start at the end.", 34, RED_INK, bold=True).move_to(P(2.6, 2.0))
        line("Bellman's idea was to start at the end.", FadeIn(back_t, shift=UP * 0.1), run_time=0.8)
        done()
        val_key = VGroup(serif("red number:", 20, RED_INK), note("cheapest cost from here to the finish", 18, INK)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to(P(2.6, 1.05))

        def fill(i, j, rt=0.6):
            self.play(g.corner_cost(i, j), FadeIn(g.value_label(i, j), scale=1.3), run_time=rt)

        line("Stand on the finish square. The cost to finish from here is just its own number. One.",
             FadeIn(val_key), run_time=0.8)
        self.wait(max(0.3, rest() - 1.0))
        fill(4, 4)
        done()
        arr_d = Arrow(g.pos(3, 4), g.pos(4, 4), color=RED_INK, buff=0.22, stroke_width=4)
        line("Step back to the square above it. From there, the only way is down, so its cost to finish is eight "
             "plus one. Nine.", Create(arr_d), run_time=0.8)
        self.wait(max(0.3, rest() - 1.0))
        fill(3, 4)
        done()
        arr_r = Arrow(g.pos(4, 3), g.pos(4, 4), color=RED_INK, buff=0.22, stroke_width=4)
        line("And for the square to its left: two plus one. Three.", FadeOut(arr_d), Create(arr_r), run_time=0.8)
        self.wait(max(0.3, rest() - 1.0))
        fill(4, 3)
        done()
        hl = SurroundingRectangle(g.cells[3, 3], color=RED_INK, buff=0.02, stroke_width=4)
        line("Now the key step. Take a square with two choices, like this one.", FadeOut(arr_r), Create(hl),
             run_time=0.8)
        done()
        a1 = Arrow(g.pos(3, 3), g.pos(3, 4), color=SEPIA, buff=0.22, stroke_width=4)
        a2 = Arrow(g.pos(3, 3), g.pos(4, 3), color=SEPIA, buff=0.22, stroke_width=4)
        eq = MathTex(r"V = \text{cost} + \min(V_{\rightarrow},\, V_{\downarrow})", font_size=40, color=INK) \
            .move_to(P(2.6, -0.1))
        line("Its cost to finish is its own number, plus the smaller of the two red numbers next to it, to the right "
             "or below.", Create(a1), Create(a2), FadeIn(eq), run_time=0.9)
        done()
        eq2 = MathTex(r"9 + \min(9,\, 3) = 12", font_size=40, color=RED_INK).next_to(eq, DOWN, buff=0.3)
        line("Nine, plus the smaller of nine and three. Twelve.", FadeIn(eq2), run_time=0.8)
        self.wait(max(0.3, rest() - 1.0))
        fill(3, 3)
        done()
        line("We never need to look further ahead, because those two numbers already hold the best of everything "
             "beyond them.", FadeOut(a1), FadeOut(a2), FadeOut(hl), run_time=0.7)
        done()
        line("So we sweep backwards, one diagonal at a time, filling in every square.", FadeOut(eq2), run_time=0.7)
        filled = {(4, 4), (3, 4), (4, 3), (3, 3)}
        for d in range(2 * N - 3, -1, -1):
            sq = [(i, d - i) for i in range(N) if 0 <= d - i < N and (i, d - i) not in filled]
            if not sq:
                continue
            anims = []
            for (i, j) in sq:
                anims += [g.corner_cost(i, j), FadeIn(g.value_label(i, j), scale=1.3)]
                filled.add((i, j))
            self.play(*anims, run_time=0.75)
        done()
        line("Each square takes one small addition and one comparison.", run_time=0.6)
        done()
        ring0 = Circle(radius=0.36, color=RED_INK, stroke_width=4).move_to(g.pos(0, 0))
        line("At the start, the number is eighteen. The cheapest route costs eighteen.", Create(ring0),
             run_time=0.8)
        done()
        bpts = g.path_points(BEST)
        bshade = g.shade(BEST)
        broute = VGroup(bshade)
        line("To find the route itself, walk forwards, always stepping onto the neighbour with the smaller red number.",
             run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in bshade], lag_ratio=0.5),
                  run_time=max(2.0, rest() - 0.3), rate_func=linear)
        done()
        line("It slips down the left side and never touches the wall.", run_time=0.8)
        done()
        cmp = VGroup(
            VGroup(serif("grid", 20, SEPIA), serif("routes", 20, SEPIA), serif("sums", 20, SEPIA)),
            VGroup(serif("5 × 5", 24, INK), serif("70", 24, INK), serif("25", 24, RED_INK, bold=True)),
            VGroup(serif("20 × 20", 24, INK), serif("≈ 35 billion", 24, INK), serif("400", 24, RED_INK, bold=True)),
        ).arrange(DOWN, buff=0.28)
        for r in cmp:
            r[0].set_x(1.3), r[1].set_x(3.15), r[2].set_x(5.0)
        cmp.move_to(P(3.15, -1.3))
        self.play(FadeOut(eq), FadeOut(back_t), FadeOut(val_key), run_time=0.5)
        cmp.move_to(P(3.15, 1.1))
        line("Twenty-five squares, twenty-five small sums, instead of seventy routes.", FadeIn(cmp[0]),
             FadeIn(cmp[1]), run_time=0.8)
        done()
        line("And on the twenty by twenty grid, four hundred sums instead of thirty-five billion routes.",
             FadeIn(cmp[2], shift=UP * 0.1), run_time=0.8)
        done()
        self.play(clear(), FadeOut(cmp), FadeOut(ring0), FadeOut(VGroup(tot_l, tot_tag)), run_time=0.6)

        # ================= why it works: the principle =================
        why = serif("Why does working backwards work?", 26, INK, bold=True).move_to(P(3.1, 2.4))
        line("But why is it allowed to work backwards like this?", FadeIn(why), run_time=0.8)
        done()
        stop = Circle(radius=0.36, color=INK, stroke_width=5).move_to(g.pos(*BEST[SPLIT])).set_z_index(6)
        tail = g.shade(BEST[SPLIT:], color=SEPIA, opacity=0.4)
        line("Take the best route, and stop anywhere along it.", FadeIn(stop, scale=1.6), run_time=0.8)
        done()
        p1 = VGroup(note("the rest of the best route", 20, INK), note("is the best route from that point", 20, RED_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, 1.3))
        line("The rest of the route, from that point to the finish, must itself be the best route from that point.",
             FadeIn(tail), FadeIn(p1), run_time=1.0)
        done()
        alt = [BEST[SPLIT], (3, 2), (3, 3), (4, 3), (4, 4)]
        alt_l = DashedVMobject(VMobject(stroke_color=SEPIA, stroke_width=5).set_points_as_corners(
            [g.pos(i, j) + P(0.2, 0.2) for i, j in alt]), num_dashes=18).set_z_index(6)
        p2 = VGroup(note("suppose a cheaper ending existed:", 20, SEPIA),
                    note("swap it in, and the whole route gets cheaper", 20, INK),
                    note("but the route was already the best", 20, RED_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, -0.2))
        line("If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it was "
             "already the best.", Create(alt_l), FadeIn(p2[0]), run_time=1.0)
        self.wait(max(0.3, rest() - 4.5))
        self.play(FadeIn(p2[1]), run_time=0.6)
        self.wait(max(0.3, rest() - 2.0))
        cross = Cross(alt_l, stroke_color=RED_INK, stroke_width=4).scale(0.5)
        self.play(FadeIn(p2[2]), Create(cross), run_time=0.7)
        done()
        name = serif("The Principle of Optimality", 34, RED_INK, bold=True).move_to(P(2.6, 2.4))
        line("Bellman called this the principle of optimality.", FadeOut(why), FadeIn(name, shift=UP * 0.1),
             FadeOut(alt_l), FadeOut(cross), FadeOut(p2), FadeOut(p1), run_time=0.9)
        done()
        quote = ink_card(VGroup(
            note("“An optimal policy has the property that whatever", 19, INK),
            note("the initial state and initial decision are, the remaining", 19, INK),
            note("decisions must constitute an optimal policy with regard", 19, INK),
            note("to the state resulting from the first decision.”", 19, INK),
            note("Bellman, Dynamic Programming (1957), ch. III.3", 13, SEPIA)).arrange(DOWN, buff=0.06), pad=0.22)
        quote.scale_to_fit_width(6.0).move_to(P(3.3, 0.45))
        line("In his 1957 book, Dynamic Programming, he put it this way.", FadeIn(quote, shift=UP * 0.1),
             run_time=0.9)
        done()
        line("Whatever your first decision, the decisions that remain must be the best ones from wherever that first "
             "decision leaves you.", run_time=0.9)
        done()
        gr = ink_card(VGroup(note("Oliver Gross: “The principle is not rigorous.”", 19, INK),
                             note("Bellman: “Of course not. It’s not even precise.”", 19, RED_INK),
                             note("as Bellman tells it, Eye of the Hurricane, pp. 174–175", 13, SEPIA))
                      .arrange(DOWN, buff=0.08), pad=0.22).move_to(P(3.3, -1.75))
        line("When a RAND colleague, Oliver Gross, objected that the principle was not rigorous, Bellman, as he tells "
             "it, replied. Of course not. It's not even precise.", FadeIn(gr, shift=UP * 0.1), run_time=0.9)
        done()
        line("But it captures exactly what matters. One big decision can be broken into a chain of small ones, and "
             "solved from the end.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(g, toy, name, quote, gr, tail, stop, broute)), run_time=0.9)
        for k in list(g.vals):
            self.remove(g.vals[k])

        # ================= where it works today =================
        head = spaced("Where it works today", 20).move_to(P(0, 3.05))
        line("That chain of small decisions shows up everywhere today.", FadeIn(head), run_time=0.8)
        done()
        # a small road network, shortest route in red (schematic)
        cities = {"S": P(-5.6, 1.1), "a": P(-4.4, 2.3), "b": P(-4.2, -0.1), "c": P(-2.8, 1.5), "d": P(-2.6, -0.6),
                  "T": P(-1.3, 0.8)}
        roads = [("S", "a", 4), ("S", "b", 2), ("a", "c", 3), ("b", "c", 6), ("b", "d", 3), ("c", "T", 4),
                 ("d", "T", 2), ("a", "b", 1)]
        net = VGroup()
        for u, v, w in roads:
            l_ = Line(cities[u], cities[v], color=INK, stroke_width=2)
            net.add(l_, serif(str(w), 16, SEPIA).move_to(l_.get_center() + P(0.12, 0.15)))
        for k, p in cities.items():
            net.add(Dot(p, radius=0.09, color=INK))
        sp = VMobject(stroke_color=RED_INK, stroke_width=5).set_points_as_corners(
            [cities["S"], cities["b"], cities["d"], cities["T"]])
        net_l = VGroup(serif("Shortest routes", 24, INK, bold=True),
                       note("Bellman, “On a routing problem”, 1958", 15),
                       note("Bellman–Ford: used in distance-vector", 15),
                       note("routing protocols on computer networks", 15),
                       note("network schematic", 12)).arrange(DOWN, buff=0.05, aligned_edge=LEFT) \
            .move_to(P(-3.5, -1.85))
        line("In 1958, in a paper called On a Routing Problem, Bellman used the same idea to find the shortest "
             "route through a network.", FadeIn(net), FadeIn(net_l[:2]), run_time=1.0)
        self.play(Create(sp), run_time=max(1.0, rest() - 0.3))
        done()
        line("A version of it, now called the Bellman-Ford algorithm, is used in protocols that route traffic between "
             "computers.", FadeIn(net_l[2:]), run_time=0.8)
        done()
        nav = VGroup(serif("Route-finding", 24, INK, bold=True), note("“the fastest route to a destination”:", 15),
                     note("the same kind of problem (Rust, 2018)", 15)).arrange(DOWN, buff=0.05, aligned_edge=LEFT) \
            .move_to(P(0.7, 1.9))
        line("Finding the fastest route in a navigation app is the same kind of problem.", FadeIn(nav), run_time=0.8)
        done()
        beq = MathTex(r"V(s) = \max_{a}\,\big[\, r(s,a) + V(s') \,\big]", font_size=38, color=INK)
        beq_n = note("the Bellman equation (simplified: no chance, no discounting)", 14)
        rl = VGroup(serif("Reinforcement learning", 24, INK, bold=True), beq, beq_n) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(P(3.6, -0.6))
        line("And in reinforcement learning, where a program learns by trial and reward, at its core is a recursion "
             "called the Bellman equation.", FadeIn(rl[0]), run_time=0.8)
        done()
        line("The value of where you are is what you gain now, plus the value of where your choice takes you.",
             FadeIn(beq), FadeIn(beq_n), run_time=0.9)
        done()
        go = VGroup(note("DeepMind’s AlphaGo Zero learned Go", 15, SEPIA),
                    note("by reinforcement learning (Silver et al., 2017)", 15, SEPIA)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT).next_to(rl, DOWN, buff=0.2, aligned_edge=LEFT)
        line("DeepMind's Go program, AlphaGo Zero, learned that way.", FadeIn(go), run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(net, sp, net_l, nav, rl, go)), run_time=0.7)

        # ================= the curse =================
        cr_t = serif("The curse of dimensionality", 34, RED_INK, bold=True).move_to(P(0, 2.3))
        line("Bellman also named the method's great weakness.", FadeIn(cr_t), run_time=0.8)
        done()
        row1 = VGroup(*[Square(0.32, stroke_color=INK, stroke_width=1.2) for _ in range(10)]).arrange(RIGHT, buff=0)
        sq2 = VGroup(*[Square(0.16, stroke_color=INK, stroke_width=0.8) for _ in range(100)]) \
            .arrange_in_grid(10, 10, buff=0)
        cube = VGroup(*[sq2.copy().set_stroke(opacity=0.5 - 0.04 * k).shift(P(0.09 * k, 0.09 * k)) for k in range(10)])
        trio = VGroup(VGroup(row1, serif("1 number: 10 squares", 18, INK)).arrange(DOWN, buff=0.25),
                      VGroup(sq2, serif("2 numbers: 100", 18, INK)).arrange(DOWN, buff=0.25),
                      VGroup(cube, serif("3 numbers: 1,000", 18, INK)).arrange(DOWN, buff=0.25)) \
            .arrange(RIGHT, buff=0.9, aligned_edge=DOWN).move_to(P(0, 0.1))
        ten = serif("10 numbers: 10,000,000,000", 26, RED_INK, bold=True).move_to(P(0, -2.2))
        line("If describing where you are takes one number, ten squares might do.", FadeIn(trio[0]), run_time=0.8)
        done()
        line("With two numbers, you need a hundred. With three, a thousand.", FadeIn(trio[1]), run_time=0.8)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(trio[2]), run_time=0.7)
        done()
        line("With ten, ten billion. The table of values grows too large to fill.", FadeIn(ten, shift=UP * 0.1),
             run_time=0.8)
        done()
        line("He called it the curse of dimensionality.", Indicate(cr_t, color=RED_INK), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(cr_t, trio, ten, head)), run_time=0.7)

        # ================= try it yourself =================
        ty = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        g2 = Grid(s=0.6, center=P(-3.6, -0.1), g=DIE)
        dice = note("costs from a die: 1 to 6", 15).next_to(g2, DOWN, buff=0.35)
        steps = VGroup(
            serif("1.  Draw a 5 × 5 grid. Roll a die for each square.", 24, INK),
            serif("2.  From the bottom right, work backwards:", 24, INK),
            serif("     cost + the smaller red number, right or below.", 24, RED_INK),
            serif("3.  Ask a friend to plan forwards, greedily.", 24, INK),
            serif("4.  Compare the two routes.", 24, INK),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(2.4, 0.2))
        steps.scale_to_fit_width(min(steps.width, 7.4)).set_x(2.4)
        line("Try it yourself. Draw a five by five grid on paper, and roll a die to put a cost in every square.",
             FadeIn(ty), FadeIn(g2), FadeIn(dice), FadeIn(steps[0]), run_time=1.0)
        done()
        line("Starting from the bottom right, write in each square's cost to finish, working backwards.",
             FadeIn(steps[1]), FadeIn(steps[2]), run_time=0.8)
        done()
        line("Then ask a friend to find a route by being greedy, and compare.", FadeIn(steps[3]), FadeIn(steps[4]),
             run_time=0.8)
        done()
        line("Bellman's lesson fits in one line. To plan the journey, start from where you want to end up.",
             run_time=0.8)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(ty, g2, dice, steps)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Richard Bellman, Eye of the Hurricane: An Autobiography (1984) · sources in the "
                          "episode notes", 17),
                     note("facts checked against Dreyfus, Operations Research (2002); MacTutor; INFORMS; Wikipedia; "
                          "Rust (2018); US DoD Historical Office", 16),
                     note("silhouette stylised · grid a toy example, every number computed · network schematic · "
                          "Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class BellmanThumb(Scene):
    """Still: manim -qh -s episodes/I074_bellman_optimality.py BellmanThumb
    Channel style: left, the grid with the greedy route (faded, 31) -> red arrow -> the values filled backwards and
    the best route in red (18); right, big serif title, red hook, italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        ga = Grid(s=0.5, center=P(-4.6, 1.35))
        ga.start.set_opacity(0), ga.finish.set_opacity(0)
        gp = ga.shade(GREEDY, color=SEPIA, opacity=0.3)
        la = VGroup(note("greedy", 20, SEPIA), serif("31", 40, SEPIA, bold=True)).arrange(DOWN, buff=0.02) \
            .next_to(ga, RIGHT, buff=0.25)
        gb = Grid(s=0.5, center=P(-4.6, -1.75))
        gb.start.set_opacity(0), gb.finish.set_opacity(0)
        for i in range(N):
            for j in range(N):
                gb.costs[i, j].scale(0.5).move_to(gb.pos(i, j) + P(-0.27, 0.25) * 0.5 / 0.82)
                gb.add(gb.value_label(i, j))
        bp = gb.shade(BEST, opacity=0.32)
        lb = VGroup(note("backwards", 20, RED_INK), serif("18", 40, RED_INK, bold=True)).arrange(DOWN, buff=0.02) \
            .next_to(gb, RIGHT, buff=0.25)
        arrow = Arrow(P(-4.6, 0.0), P(-4.6, -0.45), color=RED_INK, stroke_width=6, buff=0,
                      max_tip_length_to_length_ratio=0.45)
        self.add(ga, gp, la, arrow, gb, bp, lb)
        title = VGroup(serif("Bellman’s", 84, INK, bold=True), serif("Backwards", 84, RED_INK, bold=True),
                       serif("Plan", 84, INK, bold=True)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = MathTex(r"31 \rightarrow 18", font_size=64, color=RED_INK)
        s1 = serif("the idea behind dynamic programming", 24, INK, italic=True)
        s2 = serif("a name chosen to hide the maths", 24, INK, italic=True)
        s3 = serif("RAND, 1950", 24, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 6.0)).move_to([3.1, 0.1, 0]).align_to(P(-1.0, 0), LEFT)
        self.add(blk)


class BellmanShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I074_bellman_optimality.py BellmanShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text.replace("'", "’"), 25)]) \
                .arrange(DOWN, buff=0.07)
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

        top = VGroup(serif("Richard Bellman", 24, RED_INK, bold=True), note("RAND Corporation · 1950", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        word = VGroup(serif("Dynamic", 30, RED_INK, bold=True), serif("Programming", 30, INK, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 1.4))
        hide = note("a name chosen to hide the maths", 15, SEPIA).next_to(word, DOWN, buff=0.15)
        bm = bellman_cameo(0.75).move_to(P(0, 1.2))
        sil = note("silhouette stylised", 11).next_to(bm, DOWN, buff=0.1)
        line("In 1950, Richard Bellman needed a name for his mathematics that his bosses would accept.",
             FadeIn(top), FadeIn(bm), FadeIn(sil), run_time=0.8)
        done = self.vo_wait
        done()
        line("He called it dynamic programming. But the idea behind the name was a puzzle.", FadeOut(bm), FadeOut(sil),
             FadeIn(word),
             FadeIn(hide), run_time=0.8)
        done()
        g = Grid(s=0.52, center=P(0, 0.75))
        g.remove(g.start, g.finish)
        self.play(FadeOut(word), FadeOut(hide), run_time=0.4)
        q = serif("Cheapest route? Right or down.", 17, INK).move_to(P(0, 2.4))
        line("Cross this grid, right or down only, paying the number on every square. What's the cheapest route?",
             FadeIn(g), FadeIn(q), run_time=0.8)
        done()
        pts = g.path_points(GREEDY)
        walker = Circle(radius=0.22, color=RED_INK, stroke_width=3).move_to(pts[0]).set_z_index(5)
        trail = g.shade(GREEDY[:1])
        self.add(trail)
        line("The greedy plan takes the cheapest next step each time. It starts beautifully.", FadeIn(walker),
             run_time=0.6)
        for k in range(1, 4):
            c = g.shade([GREEDY[k]])
            trail.add(c)
            self.play(walker.animate.move_to(pts[k]), FadeIn(c), run_time=0.7)
        done()
        line("Then it hits a wall of big numbers. Thirty-one in all.", run_time=0.6)
        for k in range(4, len(pts)):
            c = g.shade([GREEDY[k]])
            trail.add(c)
            self.play(walker.animate.move_to(pts[k]), FadeIn(c), run_time=0.4)
        done()
        tag = VGroup(serif("greedy: 31", 22, RED_INK, bold=True), note("best: 18", 18, INK)).arrange(RIGHT, buff=0.3) \
            .move_to(P(0, 2.4))
        line("The best route costs eighteen. Bellman found a way to get it without trying every route.",
             FadeOut(q), FadeIn(tag), run_time=0.8)
        done()
        hint = serif("He started at the end.", 22, INK, bold=True).move_to(P(0, -0.9))
        line("He started at the end. But why does that work?", FadeIn(hint), run_time=0.8)
        done()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Bellman’s Backwards Plan", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, -1.0)).set_z_index(6)
        line("The full story is on the channel.", FadeOut(hint), FadeIn(full, shift=UP * 0.1), run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
