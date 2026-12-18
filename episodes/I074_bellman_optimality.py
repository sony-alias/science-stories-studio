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
    "Søren Kierkegaard": "sˈɜːɹən kˈɪɹkəɡˌɑːɹd",
    "Pierre Massé": "pjˈɛɹ mæsˈeɪ",
    "ANYmal": "ˈɛnimˌæl",
    "Q-learning": "kjˈuː lˈɜːnɪŋ",
    "GPT-3": "dʒˌiːpˌiːtˈiː θɹˈiː",
    "Watkins": "wˈɑːtkɪnz",
    "A RAND colleague": "ɐ ɹˈænd kˈɑːliːɡ",
    "1940s": "nˈaɪntiːn fˈɔːɹɾiz",
    "you live it forwards": "juː lˈɪv ɪt fˈɔːɹwɚdz",   # 'live' is a heteronym (Style Notes)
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


# ---------------- the small 3 x 3 dungeon, walked through square by square ----------------
G3 = np.array([[2, 1, 1],
               [3, 6, 7],
               [1, 2, 1]])
V3 = values(G3)
GREEDY3 = greedy(G3)
BEST3 = best_path(V3)
assert sum(G3[p] for p in GREEDY3) == 12 and GREEDY3 == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
assert V3.tolist() == [[9, 10, 9], [7, 9, 8], [4, 3, 1]]       # every sum said aloud
assert sum(G3[p] for p in BEST3) == 9 == min(all_route_costs(G3))
# the order the narration fills the small dungeon, and what it says
FILL3 = [(2, 2), (1, 2), (2, 1), (2, 0), (0, 2), (1, 1), (1, 0), (0, 1), (0, 0)]

# ---------------- the clocks: one route or one sum per second ----------------
YEARS_ALL = math.comb(38, 19) / (365.25 * 24 * 3600)
assert 1100 < YEARS_ALL < 1150                                   # "about eleven hundred years"
assert 400 / 60 < 7                                              # "under seven minutes"
# potions and keys: 25 rooms x 10 x 10 ...
assert 25 * 10 == 250 and 25 * 10 * 10 == 2500 and 25 * 10 ** 10 == 250_000_000_000

# ---------------- the road network (schematic) ----------------
ROADS = [("S", "a", 4), ("S", "b", 2), ("a", "c", 3), ("b", "c", 6), ("b", "d", 3), ("c", "T", 4), ("d", "T", 2),
         ("a", "b", 1)]


def road_times(roads, goal="T"):
    nodes = {u for u, v, w in roads} | {v for u, v, w in roads}
    d = {n: 10 ** 9 for n in nodes}
    d[goal] = 0
    for _ in range(len(nodes)):
        for u, v, w in roads:
            d[u] = min(d[u], w + d[v])
            d[v] = min(d[v], w + d[u])
    return d


TT = road_times(ROADS)
assert TT == {"S": 7, "a": 6, "b": 5, "c": 4, "d": 2, "T": 0}


def maze(n=7, seed=1950):
    """A perfect maze on an n x n grid (depth-first), and the path from the exit back to the entrance."""
    rng = np.random.default_rng(seed)
    open_ = set()
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        c = stack[-1]
        nb = [(c[0] + di, c[1] + dj) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= c[0] + di < n and 0 <= c[1] + dj < n and (c[0] + di, c[1] + dj) not in seen]
        if nb:
            k = nb[rng.integers(len(nb))]
            open_.add(frozenset((c, k)))
            seen.add(k)
            stack.append(k)
        else:
            stack.pop()
    prev = {(n - 1, n - 1): None}
    q = [(n - 1, n - 1)]
    while q:
        c = q.pop(0)
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = (c[0] + di, c[1] + dj)
            if k not in prev and frozenset((c, k)) in open_:
                prev[k] = c
                q.append(k)
    path = [(0, 0)]
    while path[-1] != (n - 1, n - 1):
        path.append(prev[path[-1]])
    return open_, path[::-1]          # from the exit back to the entrance


def learn_snapshots(g, episodes=(1, 4, 40), alpha=0.5, seed=3):
    """Guesses of each room's cost-to-finish, learned by walking (random doors), updated towards
    cost + the smaller guess beyond. Snapshots after the given numbers of runs. Illustration only."""
    rng = np.random.default_rng(seed)
    n = len(g)
    est = np.zeros((n, n))
    snaps = {}
    for ep in range(1, max(episodes) + 1):
        i = j = 0
        while True:
            nb = ([(i + 1, j)] if i + 1 < n else []) + ([(i, j + 1)] if j + 1 < n else [])
            target = g[i, j] + (min(est[p] for p in nb) if nb else 0)
            est[i, j] += alpha * (target - est[i, j])
            if not nb:
                break
            i, j = nb[rng.integers(len(nb))]
        if ep in episodes:
            snaps[ep] = np.rint(est).astype(int)
    return snaps


SNAPS = learn_snapshots(G3)
assert SNAPS[40].tolist() == V3.tolist()                        # "the guesses settle on the true values"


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
        self.v = values(g)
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
        v = self.v[i, j] if v is None else v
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


class BellmanOptimalityPaper(NarratedScene):
    """The paper-style v3 (kept for reference; the dark rebuild is BellmanOptimality below).
    v2 (owner's review, 2026-12-17): chess hook before 'multistage', the toy grid as a dungeon of rooms that cost
    health, 'start at the end' built as a reveal (a maze, then a 3 x 3 dungeon walked square by square), the big
    numbers as clocks, the principle with Kierkegaard, Massé and its catch (with the curse of dimensionality there),
    routing explained from scratch, a longer reinforcement-learning section (learning the values, Q-learning,
    AlphaGo Zero, robots, RLHF). v3 (owner, 2026-12-18): cadence fixes, keys explained, road numbers off the lines,
    no teaser."""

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
        self.play(clear(), run_time=0.5)
        self.wait(1.0)                                        # owner (v2 review): a real break before the chess beat

        # chess: a gain now, a loss later (illustration)
        sq = 0.34
        board = VGroup()
        for r in range(8):
            for c in range(8):
                board.add(Square(sq, stroke_width=0.6, stroke_color=INK,
                                 fill_color=SEPIA if (r + c) % 2 else PAPER, fill_opacity=0.45 if (r + c) % 2 else 0.9)
                          .move_to(P(0.55 + c * sq, 1.95 - r * sq)))
        bpos = lambda r, c: P(0.55 + c * sq, 1.95 - r * sq)    # noqa: E731
        def piece(r, c, white, letter):
            d = Circle(radius=0.13, fill_color=PAPER if white else INK, fill_opacity=1, stroke_color=INK,
                       stroke_width=1.5).move_to(bpos(r, c))
            return VGroup(d, serif(letter, 13, INK if white else PAPER, bold=True).move_to(d))
        wq = piece(5, 2, True, "Q")
        bk = piece(3, 2, False, "N")
        wk = piece(7, 6, True, "K")
        brk = piece(1, 6, False, "R")
        chess = VGroup(board, wq, bk, wk, brk).move_to(P(2.2, 0.35))
        ill = note("illustration", 12).next_to(chess, DOWN, buff=0.08)
        cap1 = note("wins a piece now…", 18, INK).next_to(chess, RIGHT, buff=0.3).shift(UP * 0.5)
        cap2 = note("…loses the game later", 18, RED_INK).next_to(cap1, DOWN, buff=0.5, aligned_edge=LEFT)
        line("Think of a game of chess. A move that wins a piece now can lose you the whole game ten moves later. "
             "Every choice changes the choices still to come.",
             FadeOut(rand), FadeIn(chess), FadeIn(ill), run_time=0.9)
        self.play(wq.animate.move_to(bk.get_center()), FadeOut(bk), FadeIn(cap1), run_time=1.0)
        self.wait(max(0.3, rest() - 1.8))
        self.play(brk.animate.move_to(wk.get_center() + UP * sq * 0), FadeOut(wk), FadeIn(cap2), run_time=1.0)
        done()
        self.play(FadeOut(VGroup(chess, ill, cap1, cap2)), run_time=0.5)

        # decision chain
        xs = [-0.6, 0.9, 2.4, 3.9, 5.4]
        ys = [0.55, -0.35, -1.25]
        nodes = {(0, 1): Dot(P(xs[0], ys[1]), radius=0.09, color=INK)}
        for k in range(1, 5):
            for r in range(3):
                nodes[k, r] = Dot(P(xs[k], ys[r]), radius=0.08, color=INK)
        edges = VGroup()
        emap = {}
        for k in range(4):
            for a in ([1] if k == 0 else [0, 1, 2]):
                for b in range(3):
                    e = Line(nodes[k, a].get_center(), nodes[k + 1, b].get_center(), color=FADED, stroke_width=1.4)
                    emap[k, a, b] = e
                    edges.add(e)
        stage_l = VGroup(*[note(f"choice {k + 1}", 14, SEPIA).move_to(P((xs[k] + xs[k + 1]) / 2, 1.0))
                           for k in range(4)])
        chain = VGroup(edges, *nodes.values())
        pick = [1, 0, 2, 1, 1]
        hl = [emap[k, pick[k], pick[k + 1]] for k in range(4)]
        self.wait(0.5)
        line("Bellman worked on problems like that.", FadeIn(chain), run_time=1.0)
        done()
        line("They were chains of decisions, where each choice shapes the next one.", FadeIn(stage_l), run_time=0.8)
        self.play(LaggedStart(*[e.animate.set_stroke(RED_INK, 4) for e in hl], lag_ratio=0.6),
                  run_time=max(1.0, rest() - 0.3))
        done()
        line("He called them multistage decision processes.", run_time=0.7)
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

        # ================= the dungeon =================
        g = Grid()
        g.start.become(note("entrance", 15, SEPIA).next_to(g.cells[0, 0], UP, buff=0.08))
        g.finish.become(note("exit", 15, SEPIA).next_to(g.cells[4, 4], DOWN, buff=0.08))
        toy = note("a toy example", 15).move_to(P(-3.3, 2.75))
        dg_t = serif("The dungeon", 34, INK, bold=True).move_to(P(2.6, 2.3))
        line("To see Bellman's idea, let's play a game.", FadeIn(dg_t, shift=UP * 0.1), FadeIn(g.border), run_time=0.8)
        done()
        rooms = VGroup(*[g.cells[i, j] for i in range(N) for j in range(N)]).copy().set_fill(opacity=0)
        line("You're in a dungeon of twenty-five rooms, laid out in a five by five grid.",
             LaggedStart(*[FadeIn(c) for c in g.cells.values()], lag_ratio=0.03), FadeIn(g.border), FadeIn(toy),
             run_time=1.6)
        done()
        line("You come in at the top left. The exit is at the bottom right.", FadeIn(g.start),
             Indicate(g.cells[0, 0], color=RED_INK), run_time=0.8)
        self.play(FadeIn(g.finish), Indicate(g.cells[4, 4], color=RED_INK), run_time=0.8)
        done()
        doors = VGroup(serif("Doors open only", 22, INK), serif("to the right or downwards.", 22, INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, 1.35))
        arrows = VGroup(Arrow(P(0, 0), P(0.6, 0), color=RED_INK, buff=0, stroke_width=5),
                        Arrow(P(0, 0), P(0, -0.6), color=RED_INK, buff=0, stroke_width=5)).arrange(RIGHT, buff=0.4) \
            .next_to(doors, DOWN, buff=0.25, aligned_edge=LEFT)
        line("The doors only open to the right, or downwards. Once you're through a door, there's no going back.",
             FadeIn(doors), FadeIn(arrows), run_time=0.9)
        done()
        hurt = VGroup(serif("Every room hurts:", 22, INK), note("a trap, a monster, a swarm of bats", 18, INK),
                      serif("the number = health it costs", 22, RED_INK)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(arrows, DOWN, buff=0.35, aligned_edge=LEFT)
        line("And every room has something in it that hurts. A trap, a monster, a swarm of bats.",
             FadeIn(hurt[:2]), run_time=0.8)
        done()
        line("The number in each room is how much health it costs you to pass through, the first room and the "
             "last included.", LaggedStart(*[FadeIn(t, scale=1.3) for t in g.costs.values()], lag_ratio=0.04),
             FadeIn(hurt[2]), run_time=1.6)
        done()
        goal = serif("Reach the exit, losing as little health as possible.", 22, RED_INK, bold=True) \
            .move_to(P(2.6, -1.95))
        goal.scale_to_fit_width(min(goal.width, 6.4)).set_x(2.6)
        line("Your goal is to reach the exit losing as little health as possible. Which way should you go?",
             FadeIn(goal, shift=UP * 0.1), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(dg_t, doors, arrows, hurt, goal)), run_time=0.6)

        # ================= greedy =================
        gr_t = VGroup(serif("The greedy plan", 28, INK, bold=True),
                      note("always step into the cheaper next room", 18)).arrange(DOWN, buff=0.08, aligned_edge=LEFT) \
            .move_to(P(2.7, 2.2))
        line("The obvious plan is to be greedy. In every room, step into the cheaper of the two rooms ahead.",
             FadeIn(gr_t), run_time=0.8)
        done()
        pts = g.path_points(GREEDY)
        walker = Circle(radius=0.3, color=RED_INK, stroke_width=4).move_to(pts[0]).set_z_index(5)
        trail = g.shade(GREEDY[:1])
        total = [G[GREEDY[0]]]
        tot_l = VGroup(note("health lost", 18), serif(str(total[0]), 40, RED_INK, bold=True)) \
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
        wall = VGroup(*[g.cells[p].copy().set_fill(opacity=0).set_stroke(SEPIA, width=5).scale(0.9).set_z_index(4)
                        for p in [(0, 4), (1, 4), (2, 3), (2, 4), (3, 3), (3, 4)]])
        line("Then the rooms ahead turn into a nest of monsters, and every door leads deeper in.", FadeIn(wall),
             run_time=0.8)
        for k in range(4, len(GREEDY)):
            step(k, 0.6)
        done()
        line("By the exit, the greedy plan has cost you thirty-one health.", Indicate(tot_l[1], color=RED_INK),
             run_time=0.8)
        done()
        lesson = VGroup(note("each step looked good on its own,", 19, INK),
                        note("but it changed the doors you had later", 19, RED_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.7, -0.6))
        line("Each step looked good on its own. But every door you choose changes which doors you'll have later.",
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
            VGroup(serif("dungeon", 20, SEPIA), serif("routes", 20, SEPIA)),
            VGroup(serif("5 × 5", 26, INK), serif("70", 26, INK)),
            VGroup(serif("10 × 10", 26, INK), serif("48,620", 26, INK)),
            VGroup(serif("20 × 20", 26, INK), serif("≈ 35 billion", 26, RED_INK, bold=True)),
        ).arrange(DOWN, buff=0.32).move_to(P(2.7, 0.5))
        for r in tab:
            r[0].set_x(1.6)
            r[1].set_x(3.9)
        rule_l = Line(P(0.9, 0), P(4.9, 0), color=INK, stroke_width=1).next_to(tab[0], DOWN, buff=0.12).set_x(2.9)
        line("The safe plan is to try every route. In this dungeon there are seventy of them, and the best costs "
             "eighteen.", FadeIn(tab[0]), FadeIn(rule_l), FadeIn(tab[1]), run_time=0.8)
        done()
        line("But the count explodes. Ten rooms by ten has nearly fifty thousand routes. Twenty by twenty, about "
             "thirty-five billion.", FadeIn(tab[2], shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 2.6))
        self.play(FadeIn(tab[3], shift=UP * 0.1), run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(tab, rule_l)), run_time=0.6)

        # ================= the reveal =================
        q3 = serif("Is there a third way?", 34, INK, bold=True).move_to(P(2.6, 1.6))
        line("So the greedy plan fails.", run_time=0.7)
        done()
        line("And trying every route is hopeless.", run_time=0.7)
        done()
        self.wait(0.7)
        line("Is there a third way?", FadeIn(q3), run_time=0.8)
        done()
        self.wait(0.6)
        line("Bellman noticed something odd about the problem.", run_time=0.7)
        done()
        many = VGroup(Arrow(g.pos(0, 0), g.pos(0, 1), color=RED_INK, buff=0.25, stroke_width=4),
                      Arrow(g.pos(0, 0), g.pos(1, 0), color=RED_INK, buff=0.25, stroke_width=4))
        odd1 = note("at the entrance: the most choices, the least known", 19, INK).move_to(P(2.6, 0.6))
        line("At the entrance, you face the most choices, and you know the least about what's ahead.",
             FadeOut(q3), Create(many), FadeIn(odd1), run_time=0.9)
        done()
        exit_ring = Circle(radius=0.42, color=RED_INK, stroke_width=5).move_to(g.pos(4, 4)).set_z_index(5)
        odd2 = note("at the exit: nothing left to decide", 19, RED_INK).move_to(P(2.6, -0.1))
        line("But there's one room where there's nothing left to decide.", FadeIn(odd2), run_time=0.8)
        done()
        line("That room is the exit.", Create(exit_ring), run_time=0.7)
        done()
        self.wait(0.5)
        big = serif("Start at the end.", 40, RED_INK, bold=True).move_to(P(2.6, -1.3))
        line("So Bellman's idea was to start there, at the end, and work backwards.", FadeIn(big, scale=1.2),
             run_time=1.0)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(g, toy, many, odd1, odd2, exit_ring, big, tot_l, tot_tag)), run_time=0.8)

        # a maze, solved from the exit
        open_, mpath = maze()
        mn, ms = 7, 0.5
        mo = P(-3.0, 2.0)
        def mc(i, j):
            return mo + P(j * ms, -i * ms)
        walls = VGroup()
        for i in range(mn):
            for j in range(mn):
                c = mc(i, j)
                if j + 1 < mn and frozenset(((i, j), (i, j + 1))) not in open_:
                    walls.add(Line(c + P(ms / 2, ms / 2), c + P(ms / 2, -ms / 2), color=INK, stroke_width=3))
                if i + 1 < mn and frozenset(((i, j), (i + 1, j))) not in open_:
                    walls.add(Line(c + P(-ms / 2, -ms / 2), c + P(ms / 2, -ms / 2), color=INK, stroke_width=3))
        outer = Rectangle(width=mn * ms, height=mn * ms, color=INK, stroke_width=4).move_to(mc(3, 3))
        gaps = VGroup(Line(mc(0, 0) + P(-ms / 2, ms / 2), mc(0, 0) + P(-ms / 2, -ms / 2), color=PAPER, stroke_width=6),
                      Line(mc(6, 6) + P(ms / 2, ms / 2), mc(6, 6) + P(ms / 2, -ms / 2), color=PAPER, stroke_width=6))
        mz = VGroup(outer, walls, gaps)
        m_in = note("in", 15, SEPIA).next_to(mc(0, 0), LEFT, buff=0.35)
        m_out = note("out", 15, RED_INK).next_to(mc(6, 6), RIGHT, buff=0.35)
        mtrace = VMobject(stroke_color=RED_INK, stroke_width=5).set_points_as_corners([mc(*p) for p in mpath])
        mz_n = note("a puzzle-book maze (illustration)", 14).next_to(outer, DOWN, buff=0.15)
        line("You may have seen this trick before. A maze in a puzzle book.", FadeIn(mz), FadeIn(m_in), FadeIn(m_out),
             FadeIn(mz_n), run_time=1.0)
        done()
        mtxt = VGroup(note("many people trace it", 22, INK), note("from the exit, back to the start", 22, RED_INK)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(P(3.2, 0.6))
        line("Many people find it easier to trace one from the exit, back to the start.", FadeIn(mtxt), run_time=0.8)
        self.play(Create(mtrace), run_time=max(2.0, rest() - 0.2), rate_func=linear)
        done()
        line("Bellman turned that trick into mathematics. Let's try it on a smaller dungeon first.", run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(mz, m_in, m_out, mtrace, mz_n, mtxt)), run_time=0.7)

        # ================= the 3 x 3 dungeon, square by square =================
        g3 = Grid(s=1.15, center=P(-3.2, 0.2), g=G3)
        g3.start.become(note("entrance", 17, SEPIA).next_to(g3.cells[0, 0], UP, buff=0.08))
        g3.finish.become(note("exit", 17, SEPIA).next_to(g3.cells[2, 2], DOWN, buff=0.08))
        key = VGroup(serif("red number:", 22, RED_INK), note("the least health you can lose", 19, INK),
                     note("from this room to the exit", 19, INK)).arrange(DOWN, buff=0.04, aligned_edge=LEFT) \
            .move_to(P(2.6, 2.2))
        line("Nine rooms. The greedy plan here goes right, right, and then has to walk into the seven. It loses "
             "twelve.", FadeIn(g3), run_time=1.0)
        gpts = VGroup(*[g3.shade([p], color=SEPIA, opacity=0.3) for p in GREEDY3])
        self.play(LaggedStart(*[FadeIn(c) for c in gpts], lag_ratio=0.5), run_time=max(1.5, rest() - 0.3))
        done()
        self.play(FadeOut(gpts), run_time=0.5)
        line("Now let's do it Bellman's way. In each room, we'll write one red number: the least health you can "
             "possibly lose from that room to the exit.", FadeIn(key), run_time=0.8)
        done()
        sumtxt = [None]

        def show_sum(tex):
            m = MathTex(tex, font_size=44, color=RED_INK).move_to(P(2.6, 0.2))
            anims = [FadeIn(m)] + ([FadeOut(sumtxt[0])] if sumtxt[0] is not None else [])
            sumtxt[0] = m
            return anims

        def fill3(i, j, rt=0.7):
            self.play(g3.corner_cost(i, j), FadeIn(g3.value_label(i, j), scale=1.3), run_time=rt)

        arrows3 = VGroup()

        def door(a, b):
            ar = Arrow(g3.pos(*a), g3.pos(*b), color=SEPIA, buff=0.32, stroke_width=4)
            arrows3.add(ar)
            return Create(ar)

        line("Start in the exit. From here, there's nothing left to cross but the exit room itself. One.",
             *show_sum(r"1"), run_time=0.8)
        self.wait(max(0.3, rest() - 1.0))
        fill3(2, 2)
        done()
        line("The room above it has only one door left, down into the exit. Seven, plus one. Eight.",
             door((1, 2), (2, 2)), *show_sum(r"7 + 1 = 8"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(1, 2)
        done()
        line("To the left of the exit: two, plus one. Three. And beyond it: one, plus three. Four.",
             door((2, 1), (2, 2)), *show_sum(r"2 + 1 = 3"), run_time=0.9)
        fill3(2, 1)
        self.wait(max(0.3, rest() - 2.0))
        self.play(door((2, 0), (2, 1)), *show_sum(r"1 + 3 = 4"), run_time=0.6)
        fill3(2, 0)
        done()
        line("The top right room can only go down: one, plus eight. Nine.", door((0, 2), (1, 2)),
             *show_sum(r"1 + 8 = 9"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(0, 2)
        done()
        hl3 = SurroundingRectangle(g3.cells[1, 1], color=RED_INK, buff=0.02, stroke_width=5)
        d1 = Arrow(g3.pos(1, 1), g3.pos(1, 2), color=SEPIA, buff=0.32, stroke_width=4)
        d2 = Arrow(g3.pos(1, 1), g3.pos(2, 1), color=SEPIA, buff=0.32, stroke_width=4)
        line("Now the middle room. This is the interesting one, because it has two doors. To the right, a room worth "
             "eight. Below, a room worth three.", FadeOut(arrows3), Create(hl3), *show_sum(r"6 + \min(\,?,\ ?\,)"),
             run_time=0.9)
        self.wait(max(0.3, rest() - 3.2))
        self.play(Create(d1), Create(d2), Indicate(g3.vals[1, 2], color=RED_INK), Indicate(g3.vals[2, 1], color=RED_INK),
                  run_time=0.9)
        done()
        line("We don't need to know anything beyond those two rooms. Their red numbers already hold the best of "
             "everything that comes after.", run_time=0.8)
        done()
        line("So the middle room costs its own six, plus the smaller of eight and three. Nine.",
             *show_sum(r"6 + \min(8,\ 3) = 9"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(1, 1)
        done()
        rule3 = MathTex(r"\text{red} = \text{cost} + \min(\text{right},\ \text{below})", font_size=38, color=INK) \
            .move_to(P(2.6, -1.0))
        line("That's the whole rule. Your own cost, plus the smaller red number through the next door.",
             FadeOut(hl3), FadeOut(d1), FadeOut(d2), FadeIn(rule3), run_time=0.9)
        done()
        line("The room on the left: three, plus the smaller of nine and four. Seven.",
             *show_sum(r"3 + \min(9,\ 4) = 7"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(1, 0)
        done()
        line("The room at the top: one, plus the smaller of nine and nine. Ten.",
             *show_sum(r"1 + \min(9,\ 9) = 10"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(0, 1)
        done()
        line("And the entrance: two, plus the smaller of ten and seven. Nine.",
             *show_sum(r"2 + \min(10,\ 7) = 9"), run_time=0.9)
        self.wait(max(0.3, rest() - 1.0))
        fill3(0, 0)
        done()
        r0 = Circle(radius=0.5, color=RED_INK, stroke_width=5).move_to(g3.pos(0, 0)).set_z_index(5)
        line("So the best you can possibly do is lose nine. Greedy lost twelve.", Create(r0), run_time=0.8)
        done()
        bsh3 = g3.shade(BEST3, opacity=0.3)
        line("To find the route itself, walk forwards, always through the door to the smaller red number.",
             run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c) for c in bsh3], lag_ratio=0.5), run_time=max(1.5, rest() - 0.3))
        done()
        line("You never tried a single route. The best one simply fell out of the numbers.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(g3, key, sumtxt[0], rule3, r0, bsh3)), run_time=0.8)
        for k in list(g3.vals):
            self.remove(g3.vals[k])

        # ================= back to the big dungeon =================
        g = Grid()
        g.start.become(note("entrance", 15, SEPIA).next_to(g.cells[0, 0], UP, buff=0.08))
        g.finish.become(note("exit", 15, SEPIA).next_to(g.cells[4, 4], DOWN, buff=0.08))
        rule5 = MathTex(r"\text{red} = \text{cost} + \min(\text{right},\ \text{below})", font_size=36, color=INK) \
            .move_to(P(2.6, 1.6))
        line("Now the same rule, on the big dungeon. We sweep backwards from the exit, one diagonal at a time.",
             FadeIn(g), FadeIn(rule5), run_time=1.0)
        done()
        filled = set()
        for d in range(2 * N - 2, -1, -1):
            sq_ = [(i, d - i) for i in range(N) if 0 <= d - i < N and (i, d - i) not in filled]
            anims = []
            for (i, j) in sq_:
                anims += [g.corner_cost(i, j), FadeIn(g.value_label(i, j), scale=1.3)]
                filled.add((i, j))
            self.play(*anims, run_time=0.7)
        ring0 = Circle(radius=0.36, color=RED_INK, stroke_width=4).move_to(g.pos(0, 0)).set_z_index(5)
        line("At the entrance, the number is eighteen. Greedy lost thirty-one. The best route loses only eighteen.",
             Create(ring0), run_time=0.8)
        done()
        bshade = g.shade(BEST)
        line("Follow the smaller numbers forwards, and the route slips down the left side, never going near the "
             "monsters.", run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in bshade], lag_ratio=0.5), run_time=max(2.0, rest() - 0.3),
                  rate_func=linear)
        done()
        self.play(clear(), FadeOut(rule5), run_time=0.5)

        # ================= let the numbers sink in =================

        def clock(center, label, sub_, color):
            face = Circle(radius=0.75, color=INK, stroke_width=3, fill_color=PAPER, fill_opacity=1).move_to(center)
            ticks = VGroup(*[Line(center + 0.62 * np.array([np.cos(a), np.sin(a), 0]),
                                  center + 0.72 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=2)
                             for a in np.linspace(0, TAU, 12, endpoint=False)])
            hand = Line(center, center + UP * 0.6, color=color, stroke_width=5)
            lab = VGroup(serif(label, 22, color, bold=True), note(sub_, 15, INK)).arrange(DOWN, buff=0.05) \
                .next_to(face, DOWN, buff=0.18)
            return VGroup(face, ticks, hand, lab)

        twenty = serif("A dungeon 20 rooms by 20", 26, INK, bold=True).move_to(P(2.6, 2.5))
        c1 = clock(P(0.9, 0.75), "about 1,100 years", "every route, one per second", SEPIA)
        c2 = clock(P(4.6, 0.75), "under 7 minutes", "Bellman’s 400 sums, one per second", RED_INK)
        line("Now picture a dungeon twenty rooms by twenty.", FadeIn(twenty), run_time=0.8)
        done()
        line("If you checked one route every second, day and night, trying them all would take about eleven "
             "hundred years.", FadeIn(c1[:3]), run_time=0.8)
        self.play(Rotate(c1[2], angle=-TAU * 14, about_point=c1[0].get_center()), FadeIn(c1[3]),
                  run_time=max(2.0, rest() - 0.2), rate_func=linear)
        done()
        self.wait(0.6)
        line("Bellman's way needs four hundred sums. Even doing one sum every second, that takes under seven "
             "minutes.", FadeIn(c2[:3]),
             run_time=0.8)
        self.play(Rotate(c2[2], angle=-TAU * 0.11, about_point=c2[0].get_center()), FadeIn(c2[3]),
                  run_time=max(1.5, rest() - 0.2))
        done()
        self.wait(0.6)
        line("Eleven centuries, or a coffee break. That's the difference between trying and thinking backwards.",
             Indicate(c2[3][0], color=RED_INK), run_time=0.8)
        done()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(twenty, c1, c2)), run_time=0.7)

        # ================= why it works: the principle =================
        why = serif("Why does working backwards work?", 26, INK, bold=True).move_to(P(3.1, 2.4))
        line("But why is it allowed to work backwards like this?", FadeIn(why), run_time=0.8)
        done()
        stop = Circle(radius=0.36, color=INK, stroke_width=5).move_to(g.pos(*BEST[SPLIT])).set_z_index(6)
        tail = g.shade(BEST[SPLIT:], color=SEPIA, opacity=0.4)
        line("Take the best route, and stop anywhere along it.", FadeIn(stop, scale=1.6), run_time=0.8)
        done()
        p1 = VGroup(note("the rest of the best route", 20, INK), note("is the best route from that room", 20, RED_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, 1.3))
        line("The rest of the route, from that room to the exit, must itself be the best route from that room.",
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
        line("A RAND colleague, Oliver Gross, objected. The principle, he said, wasn't rigorous.",
             FadeIn(gr[0]), FadeIn(gr[1]), FadeIn(gr[2][0]), FadeIn(gr[2][2]), run_time=0.9)
        done()
        line("Bellman's reply, as he tells it, was this. Of course not. It's not even precise.",
             FadeIn(gr[2][1]), run_time=0.8)
        done()
        line("Precise or not, it captures something deep. One big decision can be broken into a chain of small ones, "
             "and solved from the end.", run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(g, name, quote, gr, tail, stop, bshade, ring0)), run_time=0.9)
        for k in list(g.vals):
            self.remove(g.vals[k])

        # ================= older than mathematics: Kierkegaard, Massé =================
        kk = ink_card(VGroup(note("life must be understood backwards,", 26, INK),
                             note("but it must be lived forwards", 26, RED_INK),
                             note("Søren Kierkegaard, journal, 1843 (paraphrased; translations vary)", 14, SEPIA))
                      .arrange(DOWN, buff=0.1), pad=0.3).move_to(P(0, 1.5))
        line("The idea reaches well beyond mathematics. In his journal in 1843, the philosopher Søren Kierkegaard wrote that life must be understood "
             "backwards, but it has to be lived forwards.", FadeIn(kk, shift=UP * 0.1), run_time=1.0)
        done()
        bf = VGroup(VGroup(Arrow(P(1.5, 0), P(-1.5, 0), color=RED_INK, stroke_width=5, buff=0),
                           note("understand it backwards: fill in the numbers from the exit", 18, RED_INK)),
                    VGroup(Arrow(P(-1.5, 0), P(1.5, 0), color=INK, stroke_width=5, buff=0),
                           note("live it forwards: walk the route from the entrance", 18, INK)))
        for a in bf:
            a.arrange(RIGHT, buff=0.3)
        bf.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(P(0, -0.9))
        line("Bellman's method does both. You understand the problem backwards, from the end. Then you live it "
             "forwards, one room at a time.", FadeIn(bf[0]), run_time=0.9)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(bf[1]), run_time=0.7)
        done()
        self.play(clear(), FadeOut(VGroup(kk, bf)), run_time=0.7)
        dam = VGroup(
            Polygon(P(-1.4, -1.2), P(-0.9, 1.1), P(-0.6, 1.1), P(-0.6, -1.2), fill_color=PAPER_DARK, fill_opacity=1,
                    stroke_color=INK, stroke_width=2),
            Rectangle(width=2.6, height=1.6, fill_color=WATER, fill_opacity=0.7, stroke_width=0).move_to(P(-2.75, -0.4)),
            Line(P(-4.05, -1.2), P(-0.6, -1.2), color=INK, stroke_width=2),
            Arrow(P(-0.6, -0.9), P(0.6, -0.9), color=BLUE_INK, stroke_width=5, buff=0),
        ).move_to(P(-3.3, 0.4))
        dam_n = VGroup(note("release water now?", 18, BLUE_INK), note("or keep it for later?", 18, RED_INK)) \
            .arrange(DOWN, buff=0.05).next_to(dam, DOWN, buff=0.25)
        dam_s = note("schematic", 12).next_to(dam_n, DOWN, buff=0.08)
        massé = VGroup(serif("Pierre Massé", 28, INK, bold=True),
                       note("French engineer · reservoirs, 1940s", 17, INK),
                       note("Massé (1944, 1946); Lamond & Boukhtouta,", 13, SEPIA),
                       note("Handbook of Markov Decision Processes, ch. 17", 13, SEPIA)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, 1.0))
        line("Engineers had reasoned backwards before, too. In the 1940s, the French engineer Pierre Massé studied "
             "a dam's reservoir. Release water now, or keep it for later?", FadeIn(dam), FadeIn(massé), FadeIn(dam_s),
             run_time=1.0)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(dam_n), run_time=0.6)
        done()
        step_t = note("Bellman: one general method for all such chains", 20, RED_INK).move_to(P(2.6, -0.8))
        line("Bellman's step was to turn reasoning like this into one general method, for any chain of decisions.",
             FadeIn(step_t), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(dam, dam_n, dam_s, massé, step_t)), run_time=0.7)

        # ================= the catch: the curse of dimensionality =================
        catch = serif("The catch", 34, RED_INK, bold=True).move_to(P(0, 2.5))
        line("But there's a catch.", FadeIn(catch), run_time=0.6)
        done()
        g5 = Grid(s=0.36, center=P(-4.2, 0.4))
        g5.remove(g5.start, g5.finish)
        for t in g5.costs.values():
            t.set_opacity(0)
        c_n = note("25 rooms: 25 numbers", 17, INK).next_to(g5, DOWN, buff=0.2)
        line("The principle only works if the room you're in tells you everything that matters for the rest of the "
             "journey.", FadeIn(g5), FadeIn(c_n), run_time=0.9)
        done()
        potion = VGroup(*[g5.copy().set_stroke(opacity=0.55 - 0.04 * k).shift(P(0.07 * k, 0.07 * k)) for k in range(10)]) \
            .move_to(P(-0.6, 0.5))
        p_n = VGroup(note("+ potions, 0 to 9", 17, INK), note("250 numbers", 17, RED_INK)).arrange(DOWN, buff=0.04) \
            .next_to(potion, DOWN, buff=0.2)
        line("Say you also carry healing potions. Now the best plan depends on how many you have left, so every room "
             "needs ten red numbers, one for each count. Two hundred and fifty in all.", FadeIn(potion), run_time=0.9)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(p_n), run_time=0.6)
        done()
        keyb = VGroup(*[VGroup(*[Square(0.16, stroke_color=INK, stroke_width=0.6, stroke_opacity=0.6)
                                 for _ in range(10)]).arrange(RIGHT, buff=0.02) for _ in range(10)]) \
            .arrange(DOWN, buff=0.02).move_to(P(3.0, 0.5))
        k_n = VGroup(note("+ keys carried, 0 to 9", 17, INK), note("2,500 numbers", 17, RED_INK)).arrange(DOWN, buff=0.04) \
            .next_to(keyb, DOWN, buff=0.2)
        line("Now say you also carry keys for locked doors, anywhere from none to nine. Every count of potions now "
             "needs ten red numbers, one for each count of keys. That's two and a half thousand.", FadeIn(keyb),
             FadeIn(k_n),
             run_time=0.8)
        done()
        ten = serif("track 10 such things: 250,000,000,000 numbers", 26, RED_INK, bold=True).move_to(P(0, -2.2))
        line("Each new thing to track multiplies the table. Track ten such things, and you need two hundred and "
             "fifty billion red numbers.", FadeIn(ten, shift=UP * 0.1), run_time=0.9)
        done()
        cod = serif("the curse of dimensionality", 30, RED_INK, italic=True).move_to(P(0, 2.5))
        line("Bellman gave this problem a name. He called it the curse of dimensionality.",
             FadeOut(catch), FadeIn(cod), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(cod, g5, c_n, potion, p_n, keyb, k_n, ten)), run_time=0.7)

        # ================= where it works today: routing, from scratch =================
        head = spaced("Where it works today", 20).move_to(P(0, 3.05))
        line("Even so, that chain of small decisions shows up everywhere today.", FadeIn(head), run_time=0.8)
        done()
        cities = {"S": P(-5.4, 0.6), "a": P(-4.0, 1.9), "b": P(-3.8, -0.8), "c": P(-2.1, 1.2), "d": P(-1.9, -1.2),
                  "T": P(-0.4, 0.2)}
        net = VGroup()
        for u, v, w in ROADS:
            l_ = Line(cities[u], cities[v], color=INK, stroke_width=2)
            d_ = l_.get_unit_vector()
            nrm = np.array([-d_[1], d_[0], 0.0])
            if nrm[1] < 0 or (abs(nrm[1]) < 1e-6 and nrm[0] < 0):
                nrm = -nrm                                    # put each number above (or left of) its road
            lab = serif(str(w), 20, SEPIA).move_to(l_.get_center() + nrm * 0.24)
            net.add(l_, BackgroundRectangle(lab, color=PAPER, fill_opacity=0.9, buff=0.04), lab)
        dots = VGroup(*[Dot(p, radius=0.11, color=INK) for p in cities.values()])
        lab_s = note("from here", 15, SEPIA).next_to(cities["S"], LEFT, buff=0.2).shift(DOWN * 0.35)
        lab_t = note("to here", 15, RED_INK).next_to(cities["T"], RIGHT, buff=0.2).shift(DOWN * 0.35)
        net_n = note("towns and roads (schematic) · numbers: minutes", 14).move_to(P(-2.9, -2.2))
        line("Start with a problem Bellman wrote about himself, in 1958. Here are some towns, joined by roads. "
             "Each number is how many minutes a road takes.", FadeIn(net), FadeIn(dots), FadeIn(net_n), run_time=1.0)
        done()
        self.wait(0.8)
        line("Here's the question. What's the quickest way from this town to that one?", FadeIn(lab_s), FadeIn(lab_t),
             run_time=0.8)
        done()
        rr = VGroup(serif("It’s the dungeon again.", 26, INK, bold=True),
                    note("a town’s time to the goal =", 18, INK),
                    note("one road + the best time from the next town", 18, RED_INK)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(P(3.3, 1.6))
        line("It's the dungeon again. A town's time to the goal is one road, plus the best time from the town at "
             "the other end.", FadeIn(rr), run_time=0.9)
        done()
        tv = {}

        def tlabel(k):
            m = serif(str(TT[k]), 26, RED_INK, bold=True).next_to(cities[k], UP, buff=0.12)
            if k in ("b", "d"):
                m.next_to(cities[k], DOWN, buff=0.12)
            tv[k] = m
            return FadeIn(m, scale=1.4)

        line("Fill the times in backwards, from the goal.", tlabel("T"), run_time=0.8)
        for k in ("d", "c", "b", "a", "S"):
            self.play(tlabel(k), Indicate(dots[list(cities).index(k)], color=RED_INK), run_time=0.8)
        done()
        sp = VMobject(stroke_color=RED_INK, stroke_width=6).set_points_as_corners(
            [cities["S"], cities["b"], cities["d"], cities["T"]])
        line("The quickest trip takes seven minutes, and following the smaller numbers traces the route.",
             Create(sp), run_time=1.2)
        done()
        pap = note("Bellman, “On a routing problem”, 1958", 15, SEPIA).next_to(rr, DOWN, buff=0.25, aligned_edge=LEFT)
        self.play(FadeIn(pap), run_time=0.5)
        self.play(clear(), FadeOut(VGroup(rr, pap, lab_s, lab_t, net_n)), run_time=0.5)
        rt_t = VGroup(serif("The Bellman-Ford algorithm", 24, INK, bold=True),
                      note("each router talks only to its neighbours:", 18, INK),
                      note("“my best time to the goal is …”", 18, RED_INK),
                      note("distance-vector routing protocols", 14, SEPIA)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(P(3.2, 1.3))
        line("A version of the same method, now called the Bellman-Ford algorithm, is used to send traffic between "
             "computers.", FadeIn(rt_t[0]), run_time=0.8)
        done()
        pulses = VGroup(*[Dot(cities[v], radius=0.07, color=RED_INK) for u, v, w in ROADS])
        line("Each router only talks to its neighbours, the way each room only looked right and down. It passes on "
             "its best time to each destination, and the answers spread backwards from the goal.", FadeIn(rt_t[1:3]),
             run_time=0.8)
        self.play(LaggedStart(*[p.animate.move_to(cities[u]) for p, (u, v, w) in zip(pulses, ROADS)], lag_ratio=0.15),
                  run_time=max(1.5, rest() - 0.3))
        self.play(FadeOut(pulses), run_time=0.3)
        done()
        self.play(FadeIn(rt_t[3]), run_time=0.5)
        nav = note("finding the fastest route in a navigation app: the same kind of problem (Rust, 2018)", 15, INK) \
            .move_to(P(1.6, -1.95))
        line("Finding the fastest route in a navigation app is the same kind of problem.", FadeIn(nav), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(net, dots, sp, *tv.values(), rt_t, nav)), run_time=0.7)

        # ================= reinforcement learning =================
        rl_t = serif("Reinforcement learning", 34, INK, bold=True).move_to(P(0, 2.45))
        line("But the biggest heir to Bellman's idea may be in artificial intelligence.", FadeIn(rl_t), run_time=0.8)
        done()
        gd = Grid(s=1.0, center=P(-3.3, 0.0), g=G3)
        gd.start.become(note("entrance", 15, SEPIA).next_to(gd.cells[0, 0], UP, buff=0.08))
        gd.finish.become(note("exit", 15, SEPIA).next_to(gd.cells[2, 2], DOWN, buff=0.08))
        for p, t_ in gd.costs.items():
            t_.scale(0.5).move_to(gd.pos(*p) + P(-0.27, 0.25) * gd.s / 0.82)
        line("In our dungeon, we knew every room's cost before we started.", FadeIn(gd), run_time=0.8)
        done()
        fog = VGroup(*[gd.cells[p].copy().set_fill(INK, opacity=0.55).set_stroke(width=0).set_z_index(4)
                       for p in gd.cells])
        qm = VGroup(*[serif("?", 30, PAPER).move_to(gd.pos(*p)).set_z_index(5) for p in gd.cells])
        line("Now imagine you don't. The rooms are dark, and the only way to learn what's in them is to walk in.",
             FadeIn(fog), FadeIn(qm), run_time=1.0)
        done()
        tri = VGroup(serif("a program learns by", 24, INK), serif("trial and reward", 26, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, 1.3))
        line("That's the world of reinforcement learning. A program learns by trial and reward.", FadeIn(tri),
             run_time=0.8)
        done()
        gl = {}

        def guess_labels(arr):
            out = []
            for p in gd.cells:
                m = serif(str(arr[p]), 34, RED_INK, bold=True).move_to(gd.pos(*p) + P(0.06, -0.06)).set_z_index(6)
                if p in gl:
                    out.append(Transform(gl[p], m))
                else:
                    gl[p] = m
                    out.append(FadeIn(m))
            return out

        upd = VGroup(note("after every step, nudge the guess towards", 19, INK),
                     note("the room’s cost + the smaller guess beyond", 19, RED_INK),
                     note("(illustration: guesses after 1, 4 and 40 runs)", 13, SEPIA)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(2.6, -0.2))
        line("It keeps a guess for every room's red number. At first, the guesses are just zeros.",
             *guess_labels(np.zeros((3, 3), dtype=int)), run_time=0.8)
        done()
        line("After each step, it checks its guess against Bellman's rule: the cost it just paid, plus its guess "
             "for the best room beyond.", FadeIn(upd[:2]), run_time=0.8)
        done()
        agent = Circle(radius=0.32, color=RED_INK, stroke_width=5).move_to(gd.pos(0, 0)).set_z_index(7)
        line("If the two disagree, it nudges the guess. Run after run, the guesses improve.", FadeIn(agent),
             FadeIn(upd[2]), run_time=0.8)
        for path_, ep in (([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)], 1), ([(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)], 4)):
            for p in path_[1:]:
                self.play(agent.animate.move_to(gd.pos(*p)), FadeOut(fog[list(gd.cells).index(p)]),
                          FadeOut(qm[list(gd.cells).index(p)]), run_time=0.35)
            self.play(*guess_labels(SNAPS[ep]), agent.animate.move_to(gd.pos(0, 0)), run_time=0.6)
        self.play(FadeOut(fog), FadeOut(qm), run_time=0.4)
        done()
        line("After enough runs, they settle on the true values, the same red numbers we worked out by hand.",
             *guess_labels(SNAPS[40]), run_time=1.0)
        done()
        ql = note("Q-learning: Chris Watkins, 1989 · “the core of the algorithm is a Bellman equation”", 15, SEPIA) \
            .move_to(P(0, -2.25))
        line("One of the best-known versions, called Q-learning, was introduced by Chris Watkins in 1989. At its core "
             "is a Bellman equation.", FadeIn(ql), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(gd, agent, *gl.values(), tri, upd, ql)), run_time=0.7)

        # games, robots, language models
        def card(title_, lines_, x):
            t = serif(title_, 24, INK, bold=True)
            body = VGroup(*[note(l, 15, INK) for l in lines_]).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
            return VGroup(t, body).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(P(x, -0.9))

        board9 = VGroup(*[Line(P(-0.8, -0.8 + 0.2 * k), P(0.8, -0.8 + 0.2 * k), color=INK, stroke_width=1)
                          for k in range(9)],
                        *[Line(P(-0.8 + 0.2 * k, -0.8), P(-0.8 + 0.2 * k, 0.8), color=INK, stroke_width=1)
                          for k in range(9)])
        stones = VGroup(*[Circle(radius=0.08, fill_color=INK if k % 2 else PAPER, fill_opacity=1, stroke_color=INK,
                                 stroke_width=1).move_to(P(-0.8 + 0.2 * a, -0.8 + 0.2 * b))
                          for k, (a, b) in enumerate([(3, 4), (4, 4), (4, 3), (5, 5), (2, 5), (5, 3), (3, 2)])])
        goic = VGroup(board9, stones).move_to(P(-4.3, 1.0))
        dog = VGroup(RoundedRectangle(corner_radius=0.1, width=1.2, height=0.4, fill_color=PAPER_DARK, fill_opacity=1,
                                      stroke_color=INK, stroke_width=2),
                     *[Line(P(x, -0.2), P(x + dx, -0.8), color=INK, stroke_width=4)
                       for x, dx in ((-0.45, -0.1), (-0.3, 0.1), (0.3, -0.1), (0.45, 0.1))],
                     Circle(radius=0.17, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=2)
                     .move_to(P(0.75, 0.25))).move_to(P(0, 1.0))
        cube = VGroup(*[Square(0.22, fill_color=[RED_INK, BLUE_INK, SEPIA, PAPER][(a * 3 + b) % 4], fill_opacity=0.8,
                               stroke_color=INK, stroke_width=1.5).move_to(P(0.22 * a, 0.22 * b))
                        for a in range(3) for b in range(3)]).move_to(P(1.25, 1.0))
        robots = VGroup(dog, cube).arrange(RIGHT, buff=0.5).move_to(P(0, 1.0))
        chat = VGroup(RoundedRectangle(corner_radius=0.15, width=1.6, height=0.7, stroke_color=INK, stroke_width=2,
                                       fill_color=PAPER, fill_opacity=1),
                      VGroup(*[Line(P(-0.55, 0.15 - 0.15 * k), P(0.55 - 0.3 * (k == 2), 0.15 - 0.15 * k), color=INK,
                                    stroke_width=2) for k in range(3)]),
                      Polygon(P(-0.4, -0.35), P(-0.15, -0.35), P(-0.45, -0.6), fill_color=PAPER, fill_opacity=1,
                              stroke_color=INK, stroke_width=2)).move_to(P(4.3, 1.0))
        ic_n = note("icons are illustrations", 12).move_to(P(0, 2.0))
        c_go = card("Games", ["AlphaGo Zero (DeepMind, 2017)", "learned Go by reinforcement learning,",
                              "without human example games"], -4.3)
        line("Games came first. In 2017, DeepMind's Go program, AlphaGo Zero, learned to play by reinforcement "
             "learning, without studying a single human game.", FadeIn(goic), FadeIn(c_go), FadeIn(ic_n),
             run_time=0.9)
        done()
        c_rb = card("Robots", ["ANYmal (Hwangbo et al., 2019): trained in", "simulation, then on the real robot;",
                               "ran faster, got up after falls", "a robot hand: Rubik’s Cube (OpenAI, 2019)"], 0)
        line("Then robots. In 2019, researchers trained a four-legged robot called ANYmal in a simulation, then "
             "moved what it learned onto the real machine.", FadeIn(dog), FadeIn(c_rb[0]), FadeIn(c_rb[1][:2]),
             run_time=0.9)
        done()
        line("It ran faster than before, and it could pick itself up after a fall.", FadeIn(c_rb[1][2]),
             run_time=0.8)
        done()
        line("The same year, a robot hand trained in simulation solved a Rubik's Cube in the real world. Not every "
             "time, but often.", FadeIn(cube), FadeIn(c_rb[1][3]), run_time=0.8)
        done()
        c_lm = card("Language models", ["RLHF (Ouyang et al., 2022): people rank", "answers, a reward model learns",
                                        "the ranking, RL tunes the model"], 4.3)
        line("And then the chatbots. In 2022, OpenAI described a method called reinforcement learning from human "
             "feedback.", FadeIn(chat), FadeIn(c_lm[0]), run_time=0.8)
        done()
        line("People ranked a language model's answers. A second model learned to predict those rankings, and that "
             "became the reward.", FadeIn(c_lm[1][:2]), run_time=0.8)
        done()
        line("Then the language model was tuned, by reinforcement learning, to earn more of that reward.",
             FadeIn(c_lm[1][2]), run_time=0.8)
        done()
        res = note("1.3 billion parameters, tuned this way, preferred over the 175-billion-parameter GPT-3",
                   15, RED_INK).move_to(P(0, -2.3))
        line("In their tests, people preferred the tuned model's answers to those of the original GPT-3, even though "
             "the tuned model was a hundred times smaller.", FadeIn(res), run_time=0.8)
        done()
        line("That method is a distant relative of Bellman's equation, not a copy of it. But it grows from the same "
             "root. Judge a step by where it leads.", run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(rl_t, goic, robots, chat, ic_n, c_go, c_rb, c_lm, res, head)), run_time=0.8)

        # ================= try it yourself =================
        ty = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        g2 = Grid(s=0.6, center=P(-3.6, -0.1), g=DIE)
        g2.start.become(note("entrance", 12, SEPIA).next_to(g2.cells[0, 0], UP, buff=0.06))
        g2.finish.become(note("exit", 12, SEPIA).next_to(g2.cells[4, 4], DOWN, buff=0.06))
        dice = note("costs from a die: 1 to 6", 15).next_to(g2, DOWN, buff=0.35)
        steps = VGroup(
            serif("1.  Draw a 5 × 5 dungeon. Roll a die for each room.", 24, INK),
            serif("2.  From the exit, work backwards:", 24, INK),
            serif("     cost + the smaller red number, right or below.", 24, RED_INK),
            serif("3.  Ask a friend to cross it greedily.", 24, INK),
            serif("4.  Compare the health you each lose.", 24, INK),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(2.4, 0.2))
        steps.scale_to_fit_width(min(steps.width, 7.4)).set_x(2.4)
        line("Try it yourself. Draw a five by five dungeon on paper, and roll a die to put a cost in every room.",
             FadeIn(ty), FadeIn(g2), FadeIn(dice), FadeIn(steps[0]), run_time=1.0)
        done()
        line("Starting from the exit, write in each room's red number, working backwards.",
             FadeIn(steps[1]), FadeIn(steps[2]), run_time=0.8)
        done()
        line("Then ask a friend to cross it by being greedy, and compare how much health you each lose.",
             FadeIn(steps[3]), FadeIn(steps[4]), run_time=0.8)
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
                          "Rust (2018); US DoD Historical Office; Hwangbo et al. (2019); OpenAI (2019, 2022)", 16),
                     note("silhouette stylised · dungeon a toy example, every number computed · chess, maze, dam, "
                          "network and icons are illustrations · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


WATER = "#b9cbc6"


class BellmanThumb(Scene):
    """Still: manim -qh -s episodes/I074_bellman_optimality.py BellmanThumb
    Channel style: left, the dungeon with the greedy route (31 health lost) -> red arrow -> the red numbers filled
    backwards from the exit and the best route (18); right, big serif title, red hook, italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        ga = Grid(s=0.5, center=P(-4.6, 1.35))
        ga.start.set_opacity(0), ga.finish.set_opacity(0)
        gp = ga.shade(GREEDY, color=SEPIA, opacity=0.3)
        la = VGroup(note("greedy", 20, SEPIA), serif("−31", 40, SEPIA, bold=True), note("health", 16, SEPIA)) \
            .arrange(DOWN, buff=0.02).next_to(ga, RIGHT, buff=0.25)
        gb = Grid(s=0.5, center=P(-4.6, -1.75))
        gb.start.set_opacity(0), gb.finish.set_opacity(0)
        for i in range(N):
            for j in range(N):
                gb.costs[i, j].scale(0.5).move_to(gb.pos(i, j) + P(-0.27, 0.25) * 0.5 / 0.82)
                gb.add(gb.value_label(i, j))
        bp = gb.shade(BEST, opacity=0.32)
        lb = VGroup(note("backwards", 20, RED_INK), serif("−18", 40, RED_INK, bold=True),
                    note("health", 16, RED_INK)).arrange(DOWN, buff=0.02).next_to(gb, RIGHT, buff=0.25)
        arrow = Arrow(P(-4.6, 0.0), P(-4.6, -0.45), color=RED_INK, stroke_width=6, buff=0,
                      max_tip_length_to_length_ratio=0.45)
        self.add(ga, gp, la, arrow, gb, bp, lb)
        title = VGroup(serif("Bellman’s", 84, INK, bold=True), serif("Backwards", 84, RED_INK, bold=True),
                       serif("Plan", 84, INK, bold=True)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = MathTex(r"31 \rightarrow 18", font_size=64, color=RED_INK)
        s1 = serif("start at the exit, not the entrance", 24, INK, italic=True)
        s2 = serif("the idea behind dynamic programming", 24, INK, italic=True)
        s3 = serif("RAND, 1950 · today’s AI", 24, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 6.0)).move_to([3.1, 0.1, 0]).align_to(P(-1.0, 0), LEFT)
        self.add(blk)


class BellmanShort(ShortScene):
    """Vertical Short (v2, dungeon). Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I074_bellman_optimality.py BellmanShort"""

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

        done = self.vo_wait

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        top = VGroup(serif("Richard Bellman", 24, RED_INK, bold=True), note("RAND Corporation · 1950", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        bm = bellman_cameo(0.75).move_to(P(0, 1.2))
        sil = note("silhouette stylised", 11).next_to(bm, DOWN, buff=0.1)
        line("In 1950, Richard Bellman needed a name for his mathematics that his bosses would accept.",
             FadeIn(top), FadeIn(bm), FadeIn(sil), run_time=0.8)
        done()
        word = VGroup(serif("Dynamic", 30, RED_INK, bold=True), serif("Programming", 30, INK, bold=True)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 1.4))
        line("He called it dynamic programming. The idea behind it fits inside a game.", FadeOut(bm), FadeOut(sil),
             FadeIn(word), run_time=0.8)
        done()
        g = Grid(s=0.52, center=P(0, 0.75))
        g.remove(g.start, g.finish)
        self.play(FadeOut(word), run_time=0.4)
        q = serif("25 rooms · right or down", 17, INK).move_to(P(0, 2.4))
        line("A dungeon of twenty-five rooms. Each one costs you health. The doors only open right, or down.",
             FadeIn(g), FadeIn(q), run_time=0.8)
        done()
        pts = g.path_points(GREEDY)
        walker = Circle(radius=0.22, color=RED_INK, stroke_width=3).move_to(pts[0]).set_z_index(5)
        trail = g.shade(GREEDY[:1])
        self.add(trail)
        line("The greedy plan picks the cheapest next room every time. It starts beautifully.", FadeIn(walker),
             run_time=0.6)
        for k in range(1, 4):
            c = g.shade([GREEDY[k]])
            trail.add(c)
            self.play(walker.animate.move_to(pts[k]), FadeIn(c), run_time=0.7)
        done()
        line("Then it walks into a nest of monsters. Thirty-one health, gone.", run_time=0.6)
        for k in range(4, len(pts)):
            c = g.shade([GREEDY[k]])
            trail.add(c)
            self.play(walker.animate.move_to(pts[k]), FadeIn(c), run_time=0.4)
        done()
        tag = VGroup(serif("greedy: −31", 22, RED_INK, bold=True), note("best: −18", 18, INK)).arrange(RIGHT, buff=0.3) \
            .move_to(P(0, 2.4))
        line("The best route loses only eighteen. Bellman found it without trying a single route.",
             FadeOut(q), FadeIn(tag), run_time=0.8)
        done()
        hint = serif("He started at the exit.", 22, INK, bold=True).move_to(P(0, -0.9))
        line("He started at the exit. But why does that work?", FadeIn(hint), run_time=0.8)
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


# =====================================================================================================================
#  DARK-MODE REBUILD (owner's brief, 2026-12-18): a continuous, cinematic, dark mathematical essay.
#  Render one section for a checkpoint:  I074_SECTIONS=1 manim -ql ... BellmanOptimality
#  Sections: 1 Setup (0:00-1:29), 2 Dungeon (1:29-2:51), 3 Backwards sweep (2:51-6:01),
#            4 Principle & catch (6:01-8:22), 5 Networks (8:22-9:26), 6 AI & RL (9:26-end)
# =====================================================================================================================
BG = "#000000"
DOTC = "#1E222D"        # dot grid
DIM = "#3B4252"         # neutral structure
ACT = "#88C0D0"         # active structure
GOLD = "#F4D06F"        # optimal path, Bellman values, "aha"
CORAL = "#FF5C5C"       # greedy traps, monsters, warnings
EMER = "#50FA7B"        # exit, goal, solution
VIOLET = "#BD93F9"      # dimensionality, AI, RL
FG = "#D8DEE9"          # the few words on screen
FAINT = "#4C566A"       # honesty labels (toy example, illustration, ...)


def caps(text, size=22, color=FG, spacing=0.06, weight=NORMAL):
    """Small-caps label: upper case, letter-spaced."""
    t = " ".join(text.upper()) if spacing else text.upper()
    return Text(t, font=SERIF, font_size=size, color=color, weight=weight)


def tag(text, size=13, color=FAINT):
    """Tiny italic honesty label (illustration, toy example, ...)."""
    return Text(text, font=SERIF, font_size=size, color=color, slant=ITALIC)


def glow(mob, color=None, widths=(12, 6), opacities=(0.08, 0.25)):
    """Simulated glow: wider, faint copies of the stroke underneath. Returns VGroup(underlays..., mob)."""
    col = color or mob.get_stroke_color()
    base_w = max(mob.get_stroke_width(), 1)
    unders = []
    for w, o in zip(widths, opacities):
        u = mob.copy().set_fill(opacity=0).set_stroke(col, width=base_w + w, opacity=o)
        unders.append(u)
    return VGroup(*unders, mob)


def glow_dot(point, color, r=0.08):
    core = Dot(point, radius=r, color=color)
    halo = VGroup(Dot(point, radius=r * 3.2, color=color, fill_opacity=0.08),
                  Dot(point, radius=r * 1.9, color=color, fill_opacity=0.22))
    return VGroup(halo, core)


def dot_grid(w=14.4, h=8.2, step=0.4, color=DOTC, r=0.015):
    xs = np.arange(-w / 2, w / 2 + 1e-6, step)
    ys = np.arange(-h / 2, h / 2 + 1e-6, step)
    return VGroup(*[Dot([x, y, 0], radius=r, color=color) for x in xs for y in ys]).set_z_index(-10)


CHAPTERS = ["Setup", "The Dungeon", "Backwards Sweep", "Principle & Catch", "Networks", "AI & RL"]


class Tracker(VGroup):
    """Six-node chapter progress bar, bottom-left. set_active(k) returns an animation."""

    def __init__(self):
        super().__init__()
        self.x0, self.y0, self.dx = -6.55, -3.62, 0.3
        self.line = Line(P(self.x0, self.y0), P(self.x0 + 5 * self.dx, self.y0), color=DIM, stroke_width=1)
        self.nodes = VGroup(*[Circle(radius=0.045, color=DIM, stroke_width=1.2, fill_color=BG, fill_opacity=1)
                              .move_to(P(self.x0 + k * self.dx, self.y0)) for k in range(6)])
        self.halo = Dot(self.nodes[0].get_center(), radius=0.13, color=GOLD, fill_opacity=0.18)
        self.label = Text(CHAPTERS[0].upper(), font=SERIF, font_size=11, color=GOLD) \
            .next_to(self.line, RIGHT, buff=0.18)
        self.add(self.line, self.halo, self.nodes, self.label)
        self.k = -1
        self.set_z_index(20)

    def state(self, k):
        t = self.copy()
        for i, n in enumerate(t.nodes):
            if i < k:
                n.set_stroke(ACT, opacity=0.7).set_fill(ACT, opacity=0.45)
            elif i == k:
                n.set_stroke(GOLD, opacity=1).set_fill(GOLD, opacity=1)
            else:
                n.set_stroke(DIM, opacity=1).set_fill(BG, opacity=1)
        t.halo.move_to(t.nodes[k].get_center())
        t.label.become(Text(CHAPTERS[k].upper(), font=SERIF, font_size=11, color=GOLD)
                       .next_to(t.line, RIGHT, buff=0.18))
        return t

    def set_active(self, k):
        self.k = k
        return Transform(self, self.state(k))


def mini_board(center, size=0.9, opacity=1.0):
    """8 x 8 board as 64 squares (dim outlines, faint fill on the dark squares)."""
    s = size / 8
    sq = VGroup()
    for r in range(8):
        for c in range(8):
            dark = (r + c) % 2 == 1
            sq.add(Square(s, stroke_color=DIM, stroke_width=1, stroke_opacity=opacity,
                          fill_color=ACT if dark else BG, fill_opacity=(0.10 if dark else 0) * opacity)
                   .move_to(center + P((c - 3.5) * s, (3.5 - r) * s)))
    return sq


def line_silhouette(scale=1.0, color=ACT):
    """The kit's stylised profile, drawn as a thin glowing outline inside an oval (not a likeness)."""
    pts = [np.array([x, y, 0]) for x, y in PROFILE]
    head = VMobject(stroke_color=color, stroke_width=2.2).set_points_smoothly(pts + [pts[0]])
    oval = Ellipse(width=2.5, height=3.2, stroke_color=DIM, stroke_width=1.5)
    head.scale(0.95).move_to(oval.get_center() + DOWN * 0.08)
    return VGroup(oval, glow(head, color)).scale(scale)


class BellmanOptimality(NarratedScene, MovingCameraScene):
    """Dark-mode rebuild (owner's brief and storyboard, approved 2026-12-18). No burnt-in subtitles: the script goes
    up as YouTube captions. Every narration line is unchanged from v3, so the cached audio and timing carry over."""

    def construct(self):
        self.camera.background_color = BG
        want = os.environ.get("I074_SECTIONS", "1,2,3,4,5,6")
        self.sections = {int(x) for x in want.split(",") if x.strip()}
        self.tracker = Tracker()
        frame = self.camera.frame
        self.tracker.add_updater(lambda m: m.move_to(
            frame.get_center() + (m.get_center() - frame.get_center()) * 0 +
            np.array([-frame.width / 2 + 0.45 + m.width / 2, -frame.height / 2 + 0.38, 0])))
        self.add(self.tracker)
        self.dots = dot_grid().set_opacity(0)
        self.add(self.dots)
        for k, fn in enumerate([self.s1_setup], start=1):
            if k in self.sections:
                fn()

    # ---------------- helpers ----------------
    def say(self, text):
        """Narration only (no subtitles): starts the line; animations that follow play under it."""
        self.vo(text)

    def rest(self):
        return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

    def fill(self, *anims, min_t=0.6, rate_func=smooth):
        """Play anims over whatever is left of the current line (so nothing sits still)."""
        self.play(*anims, run_time=max(min_t, self.rest() - 0.05), rate_func=rate_func)

    def show_dots(self, on=True):
        return self.dots.animate.set_opacity(1 if on else 0)

    # ================= Section 1: Setup (0:00-1:29) =================
    def s1_setup(self):
        frame = self.camera.frame
        self.play(self.tracker.set_active(0), run_time=0.01)
        # 0:00 title
        title = caps("The Principle of Optimality", 34, FG)
        rule = Line(LEFT * 3.2, RIGHT * 3.2, color=GOLD, stroke_width=1.5).next_to(title, DOWN, buff=0.35)
        self.say("Science Stories. The principle of optimality.")
        self.play(Write(title, run_time=1.6, lag_ratio=0.08))
        rule_g = glow(rule, GOLD)
        self.play(Create(rule_g), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(title, shift=UP * 0.15), FadeOut(rule_g), run_time=0.6)

        # 0:05 Bellman at RAND, a slow push-in
        sil = line_silhouette(0.9).move_to(P(-3.6, 0.35))
        who = VGroup(caps("Richard Bellman", 18, FG), caps("RAND · 1950", 13, ACT)).arrange(DOWN, buff=0.12) \
            .next_to(sil, DOWN, buff=0.3)
        stl = tag("silhouette stylised, not a likeness", 11).next_to(who, DOWN, buff=0.1)
        self.say("In the autumn of 1950, a thirty-year-old mathematician named Richard Bellman was working at the "
                 "RAND Corporation, a research centre for the US Air Force.")
        self.play(Create(sil[0]), Create(sil[1], lag_ratio=0), run_time=1.6)
        self.play(FadeIn(who, shift=UP * 0.1), FadeIn(stl), run_time=0.8)
        self.fill(frame.animate.scale(0.9).move_to(P(-1.6, 0.2)), rate_func=linear)
        self.vo_wait()
        self.wait(1.0)                                    # the owner's break before the chess beat

        # 0:17 chess: gain now, loss later
        board = mini_board(P(2.6, 0.35), size=3.2)
        s = 3.2 / 8
        cpos = lambda r, c: P(2.6 + (c - 3.5) * s, 0.35 + (3.5 - r) * s)    # noqa: E731

        def piece(r, c, letter, color):
            ring = Circle(radius=0.15, stroke_color=color, stroke_width=2, fill_color=BG, fill_opacity=1) \
                .move_to(cpos(r, c))
            return VGroup(ring, Text(letter, font=SERIF, font_size=15, color=color).move_to(ring))
        wq, bn = piece(5, 2, "Q", FG), piece(3, 2, "N", DIM)
        wk, br = piece(7, 6, "K", FG), piece(1, 6, "R", CORAL)
        ill = tag("illustration", 11).next_to(board, DOWN, buff=0.1)
        self.say("Think of a game of chess. A move that wins a piece now can lose you the whole game ten moves "
                 "later. Every choice changes the choices still to come.")
        self.play(frame.animate.scale(1 / 0.9).move_to(ORIGIN),
                  LaggedStart(*[FadeIn(q, scale=0.6) for q in sorted(board, key=lambda m: m.get_x() - m.get_y())],
                              lag_ratio=0.015), run_time=1.6)
        self.play(FadeIn(VGroup(wq, bn, wk, br)), FadeIn(ill), run_time=0.5)
        flash = glow(Circle(radius=0.22, color=GOLD, stroke_width=2).move_to(cpos(3, 2)), GOLD)
        self.play(wq.animate.move_to(cpos(3, 2)), FadeOut(bn), run_time=0.9)
        self.play(FadeIn(flash, scale=1.4), rate_func=there_and_back, run_time=0.8)
        self.remove(flash)
        self.wait(max(0.3, self.rest() - 4.2))
        trail = DashedLine(cpos(1, 6), cpos(7, 6), color=CORAL, stroke_width=2, dash_length=0.08)
        self.play(Create(trail), br.animate.move_to(cpos(7, 6)), FadeOut(wk), run_time=1.1)
        hit = glow(Square(s, color=CORAL, stroke_width=2.5).move_to(cpos(7, 6)), CORAL)
        self.play(FadeIn(hit), FadeOut(trail), run_time=0.5)
        self.fill(Indicate(hit, color=CORAL, scale_factor=1.15), rate_func=there_and_back)
        self.vo_wait()

        # 0:28-0:38 the board flows into a chain of decisions
        xs = [-3.2, -1.6, 0.0, 1.6, 3.2]
        ys = [1.2, 0.2, -0.8]
        nodes = {(0, 1): P(xs[0], ys[1])}
        for k in range(1, 5):
            for r in range(3):
                nodes[k, r] = P(xs[k], ys[r])
        npos = list(nodes.values())
        dots = VGroup(*[Dot(p, radius=0.07, color=ACT) for p in npos])
        edges, emap = VGroup(), {}
        for k in range(4):
            for a_ in ([1] if k == 0 else [0, 1, 2]):
                for b_ in range(3):
                    e = Line(nodes[k, a_], nodes[k + 1, b_], color=DIM, stroke_width=1.5)
                    emap[k, a_, b_] = e
                    edges.add(e)
        squares = list(board)
        targets = [npos[i % len(npos)] for i in range(64)]
        self.say("Bellman worked on problems like that.")
        self.play(FadeOut(VGroup(wq, wk, br, hit, ill)), FadeOut(VGroup(sil, who, stl), shift=LEFT * 0.3),
                  *[sq.animate.move_to(t).scale(0.25).set_fill(opacity=0) for sq, t in zip(squares, targets)],
                  run_time=1.4)
        self.play(FadeOut(board), FadeIn(dots), Create(edges, lag_ratio=0.02), run_time=0.9)
        self.vo_wait()
        pick = [1, 0, 2, 1, 1]
        path = [emap[k, pick[k], pick[k + 1]] for k in range(4)]
        gold_path = VGroup(*[glow(e.copy().set_stroke(GOLD, width=3), GOLD) for e in path])
        self.say("They were chains of decisions, where each choice shapes the next one.")
        for k, gp in enumerate(gold_path):
            nxt = nodes[k + 1, pick[k + 1]]
            self.play(Create(gp), Flash(nxt, color=GOLD, line_length=0.12, num_lines=8, flash_radius=0.16),
                      run_time=max(0.5, (self.rest() - 0.2) / (4 - k)))
        self.vo_wait()
        stage = VGroup(*[caps(f"choice {k + 1}", 11, FAINT, spacing=0).move_to(P((xs[k] + xs[k + 1]) / 2, 1.75))
                         for k in range(4)])
        lab = caps("multistage", 20, GOLD).move_to(P(0, -1.9))
        self.say("He called them multistage decision processes.")
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in stage], lag_ratio=0.2), FadeIn(lab), run_time=1.2)
        self.fill(*[Indicate(gp[-1], color=GOLD, scale_factor=1.0) for gp in gold_path], rate_func=there_and_back)
        self.vo_wait()
        q = MathTex(r"?", font_size=72, color=FG).move_to(P(0, -1.9))
        self.say("His first task, he later wrote, was to find a name for them. And that was harder than it sounds.")
        self.play(ReplacementTransform(lab, q), run_time=0.8)
        self.fill(q.animate.scale(1.15).set_opacity(0.6), rate_func=there_and_back)
        self.vo_wait()

        # 0:45 the chain collapses into a small board glyph in the corner (it returns at 1:29)
        glyph = mini_board(P(5.9, 3.0), size=0.7, opacity=0.6)
        chain = VGroup(dots, edges, gold_path, stage, q)
        self.play(ReplacementTransform(chain, glyph), run_time=1.0)
        self.glyph = glyph

        # 0:45-1:09 the name
        research = caps("research", 40, CORAL).move_to(P(0, 1.3))
        strike = Line(research.get_left() + LEFT * 0.15, research.get_right() + RIGHT * 0.15, color=CORAL,
                      stroke_width=3)
        wil = tag("as Bellman told it: the Secretary of Defense, Charles Wilson", 13, FAINT) \
            .next_to(research, UP, buff=0.35)
        self.say("In his telling, the Secretary of Defense, Charles Wilson, had a pathological fear and hatred of the "
                 "word research.")
        self.play(FadeIn(wil), run_time=0.6)
        self.play(Write(research), run_time=1.2)
        self.wait(max(0.3, self.rest() - 1.4))
        strike_g = glow(strike, CORAL)
        self.play(Create(strike_g), research.animate.set_opacity(0.35), run_time=0.8)
        self.vo_wait()
        prog = caps("programming", 44, ACT).move_to(P(0, -0.35))
        prog_n = tag("in 1950: planning a schedule, not writing code", 13).next_to(prog, DOWN, buff=0.22)
        self.say("He chose programming, which then meant planning, not writing code.")
        self.play(AddTextLetterByLetter(prog, time_per_char=0.06), run_time=1.6)
        self.play(FadeIn(prog_n, shift=UP * 0.05), run_time=0.5)
        self.vo_wait()
        dyn = caps("dynamic", 44, GOLD).next_to(prog, UP, buff=0.3)
        self.say("And he added dynamic, because, he wrote, it's impossible to use the word dynamic in a pejorative "
                 "sense.")
        self.play(FadeOut(VGroup(research, wil, strike_g)), run_time=0.5)
        self.play(FadeIn(dyn, shift=DOWN * 0.6), run_time=0.9, rate_func=rush_from)
        self.fill(Indicate(dyn, color=GOLD, scale_factor=1.06), rate_func=there_and_back)
        self.vo_wait()
        dp = VGroup(dyn, prog)
        src = tag("Bellman, Eye of the Hurricane (1984), p. 159", 12).next_to(prog_n, DOWN, buff=0.15)
        self.say("It was, in his words, something not even a Congressman could object to.")
        under = glow(Line(prog.get_left(), prog.get_right(), color=GOLD, stroke_width=2).next_to(prog, DOWN, 0.08),
                     GOLD)
        self.play(Create(under), FadeIn(src), run_time=1.0)
        self.fill(dp.animate.scale(1.03), rate_func=there_and_back)
        self.vo_wait()

        # 1:09-1:29 the dates
        tl = NumberLine(x_range=[1950, 1954, 1], length=8.4, color=DIM, include_numbers=False,
                        stroke_width=1.5, tick_size=0.06).move_to(P(0, -0.6))
        yrs = VGroup(*[MathTex(str(y), font_size=26, color=FAINT).next_to(tl.n2p(y), DOWN, buff=0.18)
                       for y in range(1950, 1955)])
        self.say("It's a good story. But the dates don't quite fit.")
        self.play(FadeOut(VGroup(prog_n, src, under)), dp.animate.scale(0.45).move_to(P(0, 2.5)), run_time=0.9)
        self.play(Create(tl), LaggedStart(*[FadeIn(y) for y in yrs], lag_ratio=0.15), run_time=1.2)
        self.vo_wait()

        def tick(year, color, text, up=True):
            p = tl.n2p(year)
            mark = glow(Line(p + DOWN * 0.12, p + UP * 0.12, color=color, stroke_width=3), color)
            lab = caps(text, 12, color, spacing=0).next_to(p, UP if up else DOWN, buff=0.35 if up else 0.65)
            return VGroup(mark, lab)
        t1 = tick(1950.8, GOLD, "naming, as told")
        t3 = tick(1953.08, CORAL, "Wilson in office", up=False)
        t2 = tick(1952.6, GOLD, "first DP papers")
        self.play(FadeIn(t1, shift=DOWN * 0.1), run_time=0.6)
        self.say("Wilson only became Secretary of Defense in January 1953, and Bellman was already publishing on "
                 "dynamic programming in 1952.")
        self.play(FadeIn(t3, shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, self.rest() - 3.0))
        self.play(FadeIn(t2, shift=DOWN * 0.1), run_time=0.8)
        self.vo_wait()
        self.say("So memory may have polished the story. What isn't in doubt is the idea behind the name.")
        self.play(Indicate(t1, color=GOLD), Indicate(t2, color=GOLD), t3.animate.set_opacity(0.5), run_time=1.6)
        self.fill(FadeOut(VGroup(tl, yrs, t1, t2, t3)), dp.animate.move_to(ORIGIN).scale(1.3))
        self.vo_wait()
        self.play(FadeOut(dp, scale=0.9), run_time=0.6)
