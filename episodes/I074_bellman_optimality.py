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

wof.VOICE_SPEED = float(os.environ.get("WOF_SPEED", "0.93"))   # NIGHTLY.md step 4b (owner, 2026-12-18): 0.93, paced with 0.35/0.75/1.2 s pauses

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
    # NIGHTLY.md 4b: break the long noun stack in the spoken form only (captions keep the plain spelling)
    "reinforcement learning from human feedback": "ɹˌiːɪnfˈɔːɹsmənt lˈɜːnɪŋ, fɹʌm hjˈuːmən fˈiːdbæk",
    "you live it forwards": "juː lˈɪv ɪt fˈɔːɹwɚdz",   # 'live' is a heteronym (Style Notes)
    # audio_qa.py gate: names and acronyms whose phonemes were checked and are right as the voice says them
    # (identity entries record the check without changing the audio)
    "Richard Bellman": "Richard Bellman", "Bellman": "Bellman", "Corporation": "Corporation",
    "US Air Force": "US Air Force", "Secretary of Defense": "Secretary of Defense", "Charles Wilson": "Charles Wilson",
    "Wilson": "Wilson", "Congressman": "Congressman", "January": "January", "Dynamic Programming": "Dynamic Programming",
    "Oliver Gross": "Oliver Gross", "French": "French", "Chris Watkins": "Chris Watkins", "DeepMind's": "DeepMind's",
    "Go program": "Go program", "Rubik's Cube": "Rubik's Cube", "OpenAI": "OpenAI",
    "leads deeper": "leads deeper", "where it leads": "where it leads",   # heteronym context: 'leeds'
})

# NIGHTLY.md 4b: clips scripts/audio_qa.py flagged as rushed (> 215 WPM speaking at 0.93), regenerated slower
LINE_SPEED.update({
    'It ran faster than before, and it could pick itself up after a fall.': 0.85,
    'And then the chatbots.': 0.85,
    'Judge a step by where it leads.': 0.74,
    # full-video pass (2026-12-18): the other 17 clips audio_qa.py flagged, slowed to about 205 WPM speaking
    'His first task, he later wrote, was to find a name for them. And that was harder than it sounds.': 0.86,
    "It's a good story. But the dates don't quite fit.": 0.85,
    'Is there a third way?': 0.7,
    'To the left of the exit: two, plus one, makes three.': 0.87,
    'You come in at the top left. The exit is at the bottom right.': 0.78,
    'The number in each room is how much health it costs you to pass through, the first room and the last included.':
        0.83,
    'You may have seen this trick before. A maze in a puzzle book.': 0.81,
    'But why is it allowed to work backwards like this?': 0.8,
    'The rest of the route, from that room to the exit, must itself be the best route from that room.': 0.81,
    "If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it was already "
    "the best.": 0.84,
    "But there's a catch.": 0.77,
    "The principle only works if the room you're in tells you everything that matters for the rest of the journey.":
        0.86,
    "It's the dungeon again. A town's time to the goal is one road, plus the best time from the town at the other end.":
        0.88,
    'Fill the times in backwards, from the goal.': 0.79,
    'Then ask a friend to cross it by being greedy, and compare how much health you each lose.': 0.86,
    # the Short
    'He started at the exit. But why does that work?': 0.83,
    'The full story is on the channel.': 0.76,
})

# NIGHTLY.md 4b silence after a line, in seconds from the end of its clip to the start of the next line (animations in
# between count). Every line ends on at least a 0.75 s beat (the step 4b reveal pause), except the FLOW lines that
# run straight on into the next (a spoken sum into its answer, a clause into its follow-up), which keep the standard
# 0.35 s gap. 1.2 at a section or topic turn; 1.8 / 2.4 where a big number or the principle itself needs to sink in.
# This is what brings the paced rate to the step 4b target of 135-145 WPM at speed 0.93. Matched by prefix.
B, S, H, HH = 0.75, 1.2, 1.8, 2.4
PAUSE_AFTER = [
    # 1 Setup
    ("The principle of optimality.", S), ("In the autumn of 1950", S), ("Think of a game of chess", H),
    ("They were chains of decisions", B), ("He called them multistage", B), ("His first task", B),
    ("In his telling", B), ("He chose programming", B), ("It was, in his words", B), ("It's a good story", B),
    ("Wilson only became", B), ("So memory may have polished", S),
    # 2 Dungeon
    ("To see Bellman's idea", B), ("You're in a dungeon", H), ("You come in at the top left", B),
    ("The doors only open", B), ("And every room has something", H), ("The number in each room", B),
    ("Your goal is to reach the exit", H), ("The obvious plan is to be greedy", H),
    ("By the exit, the greedy plan", H), ("Each step looked good", H), ("That's exactly what makes", S),
    ("The safe plan is to try every route", H), ("But the count explodes", HH),
    # 3 Backwards sweep
    ("So the greedy plan fails.", B), ("Is there a third way?", H),
    ("Bellman noticed something odd", B), ("At the entrance, you face", B), ("But there's one room where", B),
    ("So Bellman's idea was to start there", H), ("You may have seen this trick", B),
    ("Many people find it easier", B), ("Bellman turned that trick", B), ("Nine rooms.", B),
    ("Now let's do it Bellman's way", B), ("Now the middle room", B), ("We don't need to know", B),
    ("That's the whole rule", H), ("So the best you can possibly do", H), ("To find the route itself", S),
    ("Now the same rule, on the big dungeon", B),
    ("At the entrance, the number is eighteen", H), ("Follow the smaller numbers forwards", S),
    ("Now picture a dungeon twenty", HH),
    ("Bellman's way needs four hundred sums", HH), ("Eleven centuries, or a coffee break", S),
    # 4 Principle and catch
    ("But why is it allowed", H), ("Take the best route, and stop", B), ("The rest of the route", B),
    ("If it weren't", B), ("Bellman called this the principle", H), ("Whatever your first decision", HH),
    ("A RAND colleague", B), ("Bellman's reply", B), ("Precise or not", S), ("The idea reaches well beyond", H),
    ("Bellman's method does both", S), ("Engineers had reasoned backwards", B), ("Bellman's step was to turn", S),
    ("But there's a catch.", B), ("The principle only works if", B), ("Say you also carry healing", H),
    ("Now say you also carry keys", H), ("Each new thing to track", H), ("Bellman gave this problem a name", S),
    # 5 Networks
    ("Even so, that chain", B), ("Start with a problem Bellman wrote", H), ("Here's the question.", H),
    ("It's the dungeon again", B), ("Fill the times in backwards", B), ("The quickest trip takes", H),
    ("A version of the same method", H), ("Each router only talks", B), ("Finding the fastest route", S),
    # 6 AI and RL
    ("But the biggest heir", B), ("Now imagine you don't", B), ("That's the world of reinforcement", B),
    ("It keeps a guess", B), ("After each step, it checks", B), ("If the two disagree", B),
    ("After enough runs", H), ("One of the best-known versions", S), ("Games came first", B),
    ("It ran faster than before", B), ("The same year, a robot hand", S), ("And then the chatbots.", B),
    ("In 2022, OpenAI described", B), ("People ranked", B), ("Then the language model was tuned", B),
    ("In their tests", B), ("That method is a distant relative", B), ("Judge a step by where it leads.", HH),
    ("Try it yourself.", B), ("Starting from the exit, write", B), ("Then ask a friend", S),
]


FLOW = [
    "And he added dynamic", "A one. Then another one.", "Then the rooms ahead turn", "In his 1957 book",
    "In our dungeon, we knew", "Then robots.",
]


def pause_after(text):
    if any(text.startswith(p) for p in FLOW):
        return 0.0
    for prefix, secs in PAUSE_AFTER:
        if text.startswith(prefix):
            return secs
    return B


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


class BellmanThumbPaper(Scene):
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


class BellmanShortPaper(ShortScene):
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



class DGrid:
    """A dark dungeon grid: cells, cost numbers, gold Bellman values. Not itself a mobject: use .all()."""

    def __init__(self, g, s=0.88, center=ORIGIN):
        self.g, self.n, self.s, self.c = g, len(g), s, center
        self.v = values(g)
        self.cells, self.costs, self.vals = {}, {}, {}
        for i in range(self.n):
            for j in range(self.n):
                self.cells[i, j] = Square(s, stroke_color=DIM, stroke_width=1.5, fill_color=BG, fill_opacity=1) \
                    .move_to(self.pos(i, j))
                self.costs[i, j] = MathTex(str(g[i, j]), font_size=int(44 * s / 0.88), color=FG) \
                    .move_to(self.pos(i, j)).set_z_index(3)
        self.border = Rectangle(width=self.n * s + 0.08, height=self.n * s + 0.08, stroke_color=DIM, stroke_width=2) \
            .move_to(center)
        self._cg = VGroup(*self.cells.values())

    def pos(self, i, j):
        h = (self.n - 1) / 2
        return self.c + P((j - h) * self.s, (h - i) * self.s)

    def cells_group(self):
        return self._cg

    def corner_point(self, i, j):
        return self.pos(i, j) + P(-0.29, 0.27) * self.s / 0.88

    def corner_cost(self, i, j):
        return self.costs[i, j].animate.scale(0.45).move_to(self.corner_point(i, j)).set_opacity(0.7)

    def value_label(self, i, j, v=None):
        v = self.v[i, j] if v is None else v
        m = MathTex(str(v), font_size=int(46 * self.s / 0.88), color=GOLD) \
            .move_to(self.pos(i, j) + P(0.07, -0.07) * self.s).set_z_index(3)
        self.vals[i, j] = m
        return m

    def shade(self, path, color=GOLD, opacity=0.22):
        return VGroup(*[self.cells[p].copy().set_fill(color, opacity=opacity).set_stroke(width=0).set_z_index(1)
                        for p in path])

    def all(self):
        return VGroup(*self.cells.values(), self.border, *self.costs.values(), *self.vals.values())


ISO_K = 0.34


def iso_pt(origin, x, y, z):
    """Isometric projection: grid column x, row y, layer z."""
    return origin + np.array([(x - y) * 0.866 * ISO_K, -(x + y) * 0.5 * ISO_K + z * ISO_K * 0.5, 0])


def iso_box(center, nx=5, ny=5, nz=10, k=0.12, color=VIOLET, opacity=0.8):
    """Wireframe isometric box (outline of a value table), centred on `center`."""
    o = ORIGIN

    def q(x, y, z):
        return o + np.array([(x - y) * 0.866 * k, -(x + y) * 0.5 * k + z * k, 0])
    c = [q(x, y, z) for x in (0, nx) for y in (0, ny) for z in (0, nz)]
    edges = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    top = Polygon(q(0, 0, nz), q(nx, 0, nz), q(nx, ny, nz), q(0, ny, nz), stroke_width=0, fill_color=color,
                  fill_opacity=0.18 * opacity)
    box = VGroup(top, *[Line(c[a], c[b], color=color, stroke_width=1.2, stroke_opacity=opacity) for a, b in edges])
    return box.move_to(center)


def iso_plane(origin, z=0, color=ACT, opacity=1.0, n=5):
    cells = VGroup()
    for i in range(n):
        for j in range(n):
            cells.add(Polygon(iso_pt(origin, j, i, z), iso_pt(origin, j + 1, i, z), iso_pt(origin, j + 1, i + 1, z),
                              iso_pt(origin, j, i + 1, z), stroke_color=color, stroke_width=1.2, stroke_opacity=opacity,
                              fill_color=color, fill_opacity=0.04 * opacity))
    return cells


class BellmanOptimality(NarratedScene, MovingCameraScene):
    """Dark-mode rebuild (owner's brief and storyboard, approved 2026-12-18). No burnt-in subtitles: the script goes
    up as YouTube captions. Every narration line is unchanged from v3, so the cached audio and timing carry over."""

    def construct(self):
        self.camera.background_color = BG
        want = os.environ.get("I074_SECTIONS", "1,2,3,4,5,6")
        self.sections = {int(x) for x in want.split(",") if x.strip()}
        self.tracker = Tracker()
        frame = self.camera.frame
        base_w = self.tracker.width

        def follow(m):
            k = frame.width / config.frame_width
            m.set(width=base_w * k)
            m.move_to(frame.get_center() + np.array([-frame.width / 2 + (0.45 * k) + m.width / 2,
                                                     -frame.height / 2 + 0.38 * k, 0]))
        self.tracker.add_updater(follow)
        self.add(self.tracker)
        self.dots = dot_grid().set_opacity(0)
        self.add(self.dots)
        for k, fn in enumerate([self.s1_setup, self.s2_dungeon, self.s3_sweep, self.s4_principle, self.s5_networks,
                                self.s6_rl], start=1):
            if k in self.sections:
                fn()

    # ---------------- helpers ----------------
    def say(self, text):
        """Narration only (no subtitles): starts the line; animations that follow play under it. First holds the
        silence that PAUSE_AFTER asks for after the previous line (NIGHTLY.md 4b), counting any animation since."""
        self.vo_wait()
        prev = getattr(self, "_prev_line", None)
        if prev is not None:
            short = pause_after(prev) - (self.renderer.time - self._prev_clip_end)
            if short > 0.03:
                self.wait(short)
        self._line_start, self._cur_line = self.renderer.time, text
        self.vo(text)
        self._prev_line = text
        self._prev_clip_end = getattr(self, "_vo_end", self.renderer.time) - self.VO_GAP

    def cue(self, upto):
        """SCRIPT_STYLE.md: inside a grouped beat, wait until the voice has finished `upto` (the call's opening
        sentence or sentences), so the next picture change lands on the sentence it belongs to. Timed from the
        same words synthesised on their own, at the grouped line's speed."""
        import soundfile as sf
        sp = LINE_SPEED.get(self._cur_line, wof.VOICE_SPEED)
        had = upto in LINE_SPEED
        LINE_SPEED.setdefault(upto, sp)
        try:
            path, _ = speak(upto)
        finally:
            if not had:
                LINE_SPEED.pop(upto, None)
        a, sr = sf.read(path)
        a = a.mean(axis=1) if a.ndim > 1 else a
        nz = np.nonzero(np.abs(a) > 1e-3)[0]
        t = self._line_start + ((nz[-1] / sr) if len(nz) else len(a) / sr) + 0.05
        if t - self.renderer.time > 0.03:
            self.wait(t - self.renderer.time)

    def rest(self):
        return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

    def fill(self, *anims, min_t=0.6, rate_func=None):
        """Play anims over whatever is left of the current line (so nothing sits still). Each animation keeps its own
        easing unless rate_func is given (Indicate must keep its there-and-back)."""
        kw = {} if rate_func is None else {"rate_func": rate_func}
        self.play(*anims, run_time=max(min_t, self.rest() - 0.05), **kw)

    def show_dots(self, on=True):
        return self.dots.animate.set_opacity(1 if on else 0)

    def beat(self):
        """NIGHTLY.md 4b: 0.75 s after a rhetorical question or key reveal (0.35 s gap + 0.4 s)."""
        self.vo_wait()
        self.wait(0.4)

    def section_pause(self):
        """NIGHTLY.md 4b: 1.2 s at a section transition (0.35 s gap + 0.85 s)."""
        self.vo_wait()
        self.wait(0.85)

    # ================= Section 1: Setup (0:00-1:29) =================
    def s1_setup(self):
        frame = self.camera.frame
        self.play(self.tracker.set_active(0), run_time=0.01)
        # 0:00 title
        title = caps("The Principle of Optimality", 34, FG)
        rule = Line(LEFT * 3.2, RIGHT * 3.2, color=GOLD, stroke_width=1.5).next_to(title, DOWN, buff=0.35)
        self.say("The principle of optimality.")             # owner: no "Science Stories." at the start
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
        pick = [1, 0, 2, 1, 1]
        path = [emap[k, pick[k], pick[k + 1]] for k in range(4)]
        gold_path = VGroup(*[glow(e.copy().set_stroke(GOLD, width=3), GOLD) for e in path])
        self.say("Bellman worked on problems like that. They were chains of decisions, where each choice shapes the "
                 "next one.")
        self.play(FadeOut(VGroup(wq, wk, br, hit, ill)), FadeOut(VGroup(sil, who, stl), shift=LEFT * 0.3),
                  *[sq.animate.move_to(t).scale(0.25).set_fill(opacity=0) for sq, t in zip(squares, targets)],
                  run_time=1.4)
        self.play(FadeOut(board), FadeIn(dots), Create(edges, lag_ratio=0.02), run_time=0.9)
        self.cue("Bellman worked on problems like that.")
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

    # ================= shared builders for sections 2-6 =================
    def ensure_glyph(self):
        if getattr(self, "glyph", None) is None:
            self.glyph = mini_board(P(5.9, 3.0), size=0.7, opacity=0.6)
            self.add(self.glyph)

    def frame_reset(self, rt=1.0):
        return self.camera.frame.animate.set(width=config.frame_width).move_to(ORIGIN)

    # ================= Section 2: The dungeon (1:29-2:51) =================
    def s2_dungeon(self):
        frame = self.camera.frame
        self.ensure_glyph()
        self.play(self.tracker.set_active(1), run_time=0.4)
        board = mini_board(P(-2.4, 0.1), size=4.4)
        self.say("To see Bellman's idea, let's play a game.")
        self.play(ReplacementTransform(self.glyph, board), self.show_dots(True), run_time=1.6)
        self.glyph = None
        self.fill(board.animate.set_stroke(ACT, opacity=0.6), rate_func=there_and_back)
        self.vo_wait()

        g = DGrid(G, s=0.88, center=P(-2.4, 0.1))
        self.g = g
        self.say("You're in a dungeon of twenty-five rooms, laid out in a five by five grid.")
        self.play(ReplacementTransform(board, g.cells_group()), run_time=1.6)
        self.add(g.border)
        self.play(Create(g.border), run_time=0.6)
        self.fill(LaggedStart(*[c.animate.set_stroke(ACT) for c in g.cells.values()], lag_ratio=0.04),
                  rate_func=there_and_back)
        self.vo_wait()

        ent = glow(g.cells[0, 0].copy().set_fill(opacity=0).set_stroke(ACT, width=3), ACT)
        ext = glow(g.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        l_in = caps("in", 13, ACT).next_to(g.cells[0, 0], UP, buff=0.12)
        l_ex = caps("exit", 13, EMER).next_to(g.cells[4, 4], DOWN, buff=0.12)
        self.ent, self.ext, self.l_in, self.l_ex = ent, ext, l_in, l_ex
        self.say("You come in at the top left. The exit is at the bottom right.")
        self.play(FadeIn(ent), FadeIn(l_in), run_time=0.8)
        self.wait(max(0.3, self.rest() - 1.6))
        self.play(FadeIn(ext), FadeIn(l_ex), run_time=0.8)
        self.vo_wait()

        chev = VGroup()
        for (i, j), c in g.cells.items():
            if j < 4:
                chev.add(Arrow(c.get_center(), c.get_center() + RIGHT * 0.3, buff=0, color=ACT, stroke_width=2,
                               max_tip_length_to_length_ratio=0.5).shift(RIGHT * 0.12))
            if i < 4:
                chev.add(Arrow(c.get_center(), c.get_center() + DOWN * 0.3, buff=0, color=ACT, stroke_width=2,
                               max_tip_length_to_length_ratio=0.5).shift(DOWN * 0.12))
        self.say("The doors only open to the right, or downwards. Once you're through a door, there's no going back.")
        self.play(LaggedStart(*[FadeIn(a, shift=a.get_vector() * 0.3) for a in chev], lag_ratio=0.03), run_time=1.8)
        self.fill(FadeOut(chev, lag_ratio=0.02))
        self.vo_wait()

        self.say("And every room has something in it that hurts. A trap, a monster, a swarm of bats.")
        order = sorted(g.cells.values(), key=lambda m: m.get_x() + m.get_y() * 0.3)
        self.fill(LaggedStart(*[c.animate(rate_func=there_and_back).set_stroke(CORAL, width=3) for c in order],
                              lag_ratio=0.05))
        self.vo_wait()
        self.say("The number in each room is how much health it costs you to pass through, the first room and the "
                 "last included.")
        self.fill(LaggedStart(*[FadeIn(t, scale=1.6) for t in g.costs.values()], lag_ratio=0.05), min_t=2.0)
        self.vo_wait()
        goal = VGroup(caps("goal", 12, FAINT), MathTex(r"\min\ \text{health lost}", font_size=34, color=FG)) \
            .arrange(DOWN, buff=0.12).move_to(P(3.3, 1.9))
        self.say("Your goal is to reach the exit losing as little health as possible. Which way should you go?")
        self.play(FadeIn(goal, shift=UP * 0.1), run_time=0.9)
        self.fill(Indicate(ent, color=ACT, scale_factor=1.08), rate_func=there_and_back)
        self.vo_wait()

        # 2:06 greedy
        hl = VGroup(caps("health lost", 12, FAINT), MathTex("0", font_size=60, color=CORAL)) \
            .arrange(DOWN, buff=0.15).move_to(P(3.3, 0.2))
        self.say("The obvious plan is to be greedy. In every room, step into the cheaper of the two rooms ahead.")
        self.play(FadeOut(goal), FadeIn(hl), run_time=0.8)
        walker = glow_dot(g.pos(0, 0), CORAL, r=0.1).set_z_index(8)
        trail = VGroup(g.shade([GREEDY[0]], CORAL, 0.25))
        total = [int(G[GREEDY[0]])]
        self.play(FadeIn(walker, scale=2), FadeIn(trail), Transform(hl[1], MathTex(str(total[0]), font_size=60,
                                                                                    color=CORAL).move_to(hl[1])),
                  run_time=0.8)
        self.fill(Indicate(walker, color=CORAL), rate_func=there_and_back)
        self.vo_wait()

        def step(k, rt):
            p = GREEDY[k]
            c = g.shade([p], CORAL, 0.25)
            trail.add(c)
            total[0] += int(G[p])
            self.play(walker.animate.move_to(g.pos(*p)), FadeIn(c),
                      Transform(hl[1], MathTex(str(total[0]), font_size=60, color=CORAL).move_to(hl[1])),
                      Flash(g.pos(*p), color=CORAL, line_length=0.12, num_lines=10, flash_radius=0.3),
                      run_time=rt)

        self.say("A one. Then another one. Then another. It looks wonderful.")
        for k in (1, 2, 3):
            step(k, 0.95)
        self.fill(walker.animate.scale(1.25), rate_func=there_and_back)
        self.vo_wait()
        nest = [(0, 4), (1, 4), (2, 3), (2, 4), (3, 3), (3, 4)]
        nest_g = VGroup(*[glow(g.cells[p].copy().set_fill(opacity=0).set_stroke(CORAL, width=2.5).scale(0.9), CORAL)
                          for p in nest]).set_z_index(5)
        self.say("Then the rooms ahead turn into a nest of monsters, and every door leads deeper in.")
        self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in nest_g], lag_ratio=0.12), run_time=1.4)
        for k in range(4, len(GREEDY)):
            step(k, 0.55)
        self.vo_wait()
        self.say("By the exit, the greedy plan has cost you thirty-one health.")
        self.play(Indicate(hl[1], color=CORAL, scale_factor=1.3), run_time=1.0)
        self.fill(trail.animate.set_fill(opacity=0.4), rate_func=there_and_back)
        self.vo_wait()
        self.say("Each step looked good on its own. But every door you choose changes which doors you'll have later.")
        firsts = VGroup(*[g.costs[p] for p in GREEDY[1:4]])
        self.play(Indicate(firsts, color=GOLD, scale_factor=1.25), run_time=1.4)
        self.fill(Indicate(VGroup(*[g.costs[p] for p in nest]), color=CORAL, scale_factor=1.2))
        self.vo_wait()
        ms = caps("multistage", 16, GOLD).move_to(P(3.3, -1.4))
        self.say("That's exactly what makes a problem multistage.")
        self.fill(FadeIn(ms, shift=UP * 0.1))
        self.vo_wait()

        # 2:35 seventy routes, then the explosion
        routes = []
        for downs in itertools.combinations(range(8), 4):
            i = j = 0
            pts = [g.pos(0, 0)]
            for k in range(8):
                if k in downs:
                    i += 1
                else:
                    j += 1
                pts.append(g.pos(i, j))
            routes.append(VMobject(stroke_color=ACT, stroke_width=1.6, stroke_opacity=0.35).set_points_as_corners(pts)
                          .set_z_index(2))
        assert len(routes) == 70
        best_cells = VGroup(*[g.cells[p].copy().set_fill(GOLD, opacity=0.22).set_stroke(GOLD, width=2.5)
                              .set_z_index(1) for p in BEST])
        cnt = VGroup(caps("routes", 12, FAINT), MathTex("70", font_size=60, color=ACT)).arrange(DOWN, buff=0.15) \
            .move_to(P(3.3, 0.2))
        best_l = VGroup(caps("best", 12, FAINT), MathTex("18", font_size=44, color=GOLD)).arrange(DOWN, buff=0.1) \
            .move_to(P(3.3, -1.6))
        self.say("The safe plan is to try every route. In this dungeon there are seventy of them, and the best costs "
                 "eighteen.")
        self.play(FadeOut(VGroup(walker, trail, nest_g, ms)), ReplacementTransform(hl, cnt), run_time=0.8)
        for w in range(5):
            batch = routes[w * 14:(w + 1) * 14]
            self.play(LaggedStart(*[ShowPassingFlash(r.copy().set_stroke(ACT, width=2.4, opacity=0.9),
                                                     time_width=0.6) for r in batch], lag_ratio=0.08),
                      *[FadeIn(r) for r in batch], run_time=0.75)
        self.play(FadeIn(best_cells), FadeIn(best_l), VGroup(*routes).animate.set_stroke(opacity=0.12),
                  run_time=0.8)
        self.vo_wait()
        rgrp = VGroup(*routes)
        self.say("But the count explodes. Ten rooms by ten has nearly fifty thousand routes. Twenty by twenty, about "
                 "thirty-five billion.")
        s = g.s
        tile10 = VGroup(*[Square(s, stroke_color=DIM, stroke_width=1).move_to(g.pos(i, j))
                          for i in range(10) for j in range(10) if not (i < 5 and j < 5)])
        tile20 = VGroup(*[Square(s, stroke_color=DIM, stroke_width=1.5).move_to(g.pos(i, j))
                          for i in range(20) for j in range(20) if not (i < 10 and j < 10)])
        c10 = g.pos(4.5, 4.5)
        self.play(FadeOut(VGroup(cnt, best_l)), FadeIn(tile10, lag_ratio=0.01),
                  frame.animate.set(width=config.frame_width * 2.05).move_to(c10 + RIGHT * 2.2), run_time=1.6)
        n10 = MathTex(r"48{,}620", font_size=60 * 2.05, color=ACT).move_to(c10 + RIGHT * 6.6 + UP * 1.0)
        self.play(FadeIn(n10, scale=0.8), run_time=0.7)
        self.wait(max(0.3, self.rest() - 4.2))
        c20 = g.pos(9.5, 9.5)
        self.play(FadeIn(tile20, lag_ratio=0.002), FadeOut(n10),
                  frame.animate.set(width=config.frame_width * 4.1).move_to(c20 + RIGHT * 4.4), run_time=1.6)
        n20 = MathTex(r"\approx 3.5\times10^{10}", font_size=60 * 4.1, color=CORAL).move_to(c20 + RIGHT * 13.5
                                                                                            + UP * 2.0)
        self.play(FadeIn(n20, scale=0.8), run_time=0.7)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(tile10, tile20, n20)), frame.animate.set(width=config.frame_width).move_to(ORIGIN),
                  rgrp.animate.set_stroke(opacity=0.25), run_time=1.4)
        self.routes, self.best_cells = rgrp, best_cells

    # ================= Section 3: Backwards sweep (2:51-6:01) =================
    def s3_sweep(self):
        frame = self.camera.frame
        if not hasattr(self, "g"):
            self.g = DGrid(G, s=0.88, center=P(-2.4, 0.1))
            self.add(self.g.all(), self.dots.set_opacity(1))
            for t in self.g.costs.values():
                self.add(t)
            self.ent = glow(self.g.cells[0, 0].copy().set_fill(opacity=0).set_stroke(ACT, width=3), ACT)
            self.ext = glow(self.g.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
            self.l_in = caps("in", 13, ACT).next_to(self.g.cells[0, 0], UP, buff=0.12)
            self.l_ex = caps("exit", 13, EMER).next_to(self.g.cells[4, 4], DOWN, buff=0.12)
            self.add(self.ent, self.ext, self.l_in, self.l_ex)
            self.routes = VGroup()
            self.best_cells = VGroup()
        g = self.g
        self.play(self.tracker.set_active(2), run_time=0.4)
        ghost = g.shade(GREEDY, CORAL, 0.3)
        dim_all = VGroup(*g.costs.values(), self.ent, self.ext, self.l_in, self.l_ex)
        qm = MathTex("?", font_size=90, color=FG).move_to(P(3.3, 0.3))
        self.say("So the greedy plan fails. And trying every route is hopeless.")
        self.play(FadeIn(ghost), FadeOut(self.best_cells), run_time=0.6)
        self.play(ghost.animate.set_fill(opacity=0), run_time=0.6)
        self.cue("So the greedy plan fails.")
        self.play(Indicate(self.routes, color=ACT, scale_factor=1.0), run_time=0.6)
        self.play(FadeOut(self.routes, lag_ratio=0.02), run_time=0.8)
        self.remove(ghost)
        self.vo_wait()
        self.play(dim_all.animate.set_opacity(0.15), self.dots.animate.set_opacity(0.4), run_time=0.8)
        self.wait(0.75)                                   # the dramatic pause before the question
        self.say("Is there a third way?")
        self.play(FadeIn(qm, scale=0.7), run_time=0.8)
        self.vo_wait()
        self.say("Bellman noticed something odd about the problem.")
        self.play(FadeOut(qm), dim_all.animate.set_opacity(1), self.dots.animate.set_opacity(1), run_time=1.0)
        self.fill(Indicate(g.border, color=ACT, scale_factor=1.0), rate_func=there_and_back)
        self.vo_wait()
        two = VGroup(*[glow(Arrow(g.pos(0, 0), g.pos(*q), buff=0.28, color=ACT, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.3), ACT) for q in ((0, 1), (1, 0))])
        self.say("At the entrance, you face the most choices, and you know the least about what's ahead.")
        self.play(Create(two), Indicate(self.ent, color=ACT), run_time=1.0)
        fog = VGroup(*[g.cells[p].copy().set_fill(BG, opacity=0.55).set_stroke(width=0).set_z_index(6)
                       for p in g.cells if p != (0, 0) and p != (0, 1) and p != (1, 0)])
        self.fill(FadeIn(fog, lag_ratio=0.03))
        self.vo_wait()
        ring = glow(Circle(radius=0.55, color=EMER, stroke_width=3).move_to(g.pos(4, 4)), EMER).set_z_index(7)
        self.say("But there's one room where there's nothing left to decide. That room is the exit.")
        self.play(FadeOut(two), FadeOut(fog), frame.animate.set(width=config.frame_width * 0.62)
                  .move_to(g.pos(4, 4) + LEFT * 0.6 + UP * 0.4), run_time=2.0)
        self.play(Indicate(self.ext, color=EMER, scale_factor=1.0), rate_func=there_and_back, run_time=0.8)
        self.cue("But there's one room where there's nothing left to decide.")
        self.play(FadeIn(ring, scale=1.4), Flash(g.pos(4, 4), color=EMER, flash_radius=0.6, num_lines=14),
                  run_time=1.0)
        self.vo_wait()
        back = glow(Arrow(g.pos(4, 4) + UL * 0.2, g.pos(2.6, 2.6), buff=0, color=GOLD, stroke_width=4,
                          max_tip_length_to_length_ratio=0.15), GOLD).set_z_index(7)
        self.say("So Bellman's idea was to start there, at the end, and work backwards.")
        self.play(GrowArrow(back[-1]), FadeIn(back[:-1]), run_time=1.2)
        self.fill(frame.animate.set(width=config.frame_width).move_to(ORIGIN))
        self.vo_wait()
        if os.environ.get("I074_AUDITION"):        # voice audition: stop after the rewritten "third way" passage
            self.wait(1.0)
            return

        # 3:18 the maze
        open_, mpath = maze()
        mn, ms = 7, 0.6
        mo = P(-2.4 - 3 * ms, 0.1 + 3 * ms)

        def mc(i, j):
            return mo + P(j * ms, -i * ms)
        walls = VGroup()
        for i in range(mn):
            for j in range(mn):
                c = mc(i, j)
                if j + 1 < mn and frozenset(((i, j), (i, j + 1))) not in open_:
                    walls.add(Line(c + P(ms / 2, ms / 2), c + P(ms / 2, -ms / 2), color=ACT, stroke_width=2))
                if i + 1 < mn and frozenset(((i, j), (i + 1, j))) not in open_:
                    walls.add(Line(c + P(-ms / 2, -ms / 2), c + P(ms / 2, -ms / 2), color=ACT, stroke_width=2))
        outer = VGroup(Line(mc(0, 0) + P(-ms / 2, -ms / 2), mc(6, 0) + P(-ms / 2, -ms / 2), color=ACT),
                       Line(mc(0, 0) + P(-ms / 2, ms / 2), mc(0, 6) + P(ms / 2, ms / 2), color=ACT),
                       Line(mc(0, 6) + P(ms / 2, ms / 2), mc(5, 6) + P(ms / 2, -ms / 2), color=ACT),
                       Line(mc(6, 0) + P(-ms / 2, -ms / 2), mc(6, 6) + P(ms / 2, -ms / 2), color=ACT)) \
            .set_stroke(width=3)
        mz = VGroup(outer, walls)
        trace = VMobject(stroke_color=GOLD, stroke_width=4).set_points_as_corners([mc(*p) for p in mpath])
        mtag = tag("a puzzle-book maze (illustration)", 12).next_to(mz, DOWN, buff=0.2)
        out_l = caps("exit", 12, EMER).next_to(mc(6, 6), RIGHT, buff=0.45)
        self.say("You may have seen this trick before. A maze in a puzzle book.")
        self.play(FadeOut(VGroup(ring, back)), FadeOut(VGroup(*g.costs.values())),
                  ReplacementTransform(VGroup(*g.cells.values(), g.border), mz),
                  FadeOut(VGroup(self.ent, self.ext, self.l_in, self.l_ex)), FadeIn(mtag), FadeIn(out_l),
                  run_time=1.8)
        self.vo_wait()
        self.say("Many people find it easier to trace one from the exit, back to the start.")
        tr_g = glow(trace, GOLD)
        self.fill(Create(tr_g), rate_func=linear, min_t=2.0)
        self.vo_wait()
        self.say("Bellman turned that trick into mathematics. Let's try it on a smaller dungeon first.")
        self.fill(mz.animate.set_stroke(opacity=0.35), rate_func=there_and_back)
        self.vo_wait()

        # 3:33 the small dungeon, room by room
        g3 = DGrid(G3, s=1.35, center=P(-2.6, 0.0))
        e3 = glow(g3.cells[2, 2].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        i3l = caps("in", 13, ACT).next_to(g3.cells[0, 0], UP, buff=0.12)
        e3l = caps("exit", 13, EMER).next_to(g3.cells[2, 2], DOWN, buff=0.12)
        self.say("Nine rooms. The greedy plan here goes right, right, and then has to walk into the seven. It loses "
                 "twelve.")
        self.play(FadeOut(VGroup(tr_g, mtag, out_l)), ReplacementTransform(mz, g3.cells_group()), run_time=1.4)
        self.play(FadeIn(g3.border), LaggedStart(*[FadeIn(t, scale=1.4) for t in g3.costs.values()], lag_ratio=0.06),
                  FadeIn(e3), FadeIn(i3l), FadeIn(e3l), run_time=1.0)
        gs = g3.shade(GREEDY3, CORAL, 0.28)
        m12 = MathTex(r"-12", font_size=56, color=CORAL).move_to(P(3.2, 1.6))
        self.play(LaggedStart(*[FadeIn(c) for c in gs], lag_ratio=0.5), run_time=max(1.2, self.rest() - 1.0))
        self.play(FadeIn(m12, shift=LEFT * 0.2), run_time=0.6)
        self.beat()
        key = VGroup(MathTex(r"V", font_size=48, color=GOLD), tag("least health lost from this room to the exit",
                                                                     14, FG)).arrange(RIGHT, buff=0.25) \
            .move_to(P(3.0, 2.7))
        self.say("Now let's do it Bellman's way. In each room, we'll write one gold number: the least health you can "
                 "possibly lose from that room to the exit.")
        self.play(FadeOut(gs), m12.animate.scale(0.6).move_to(P(5.6, 2.7)).set_opacity(0.6), run_time=0.8)
        self.fill(FadeIn(key, shift=DOWN * 0.1))
        self.vo_wait()

        ssum = [None]

        def show_sum(tex):
            m = MathTex(tex, font_size=58, color=FG).move_to(P(3.0, 0.3))
            anims = [FadeIn(m, shift=UP * 0.15)]
            if ssum[0] is not None:
                anims.append(FadeOut(ssum[0], shift=UP * 0.15))
            ssum[0] = m
            return anims

        def drop(i, j):
            v = g3.value_label(i, j)
            src = ssum[0][0][-len(str(V3[i, j])):].copy() if ssum[0] is not None else v.copy()
            self.play(g3.corner_cost(i, j), ReplacementTransform(src, v), Flash(g3.pos(i, j), color=GOLD,
                                                                              flash_radius=0.45, num_lines=10),
                      run_time=0.8)

        arrows = VGroup()

        def door(a, b):
            ar = glow(Arrow(g3.pos(*a), g3.pos(*b), buff=0.4, color=GOLD, stroke_width=3,
                            max_tip_length_to_length_ratio=0.25), GOLD).set_z_index(6)
            arrows.add(ar)
            return FadeIn(ar)

        def answer(full, cell):
            """SCRIPT_STYLE.md: the answer ends the sum's own sentence ("Seven, plus one, makes eight."); call this right
            after self.cue(<the words before the answer>), so the answer lands as it's said."""
            self.play(*show_sum(full), run_time=0.5)
            drop(*cell)
            self.vo_wait()

        start = "Start in the exit. From here, there's nothing left to cross but the exit room itself."
        self.say(start + " So its gold number is one.")
        self.play(Indicate(e3, color=EMER, scale_factor=1.0), run_time=1.2)
        self.cue(start + " So its gold number is")
        answer(r"1", (2, 2))
        above = "The room above it has only one door left, down into the exit."
        self.say(above + " Seven, plus one, makes eight.")
        self.play(door((1, 2), (2, 2)), run_time=0.7)
        self.cue(above)
        self.play(*show_sum(r"7 + 1"), run_time=0.7)
        self.cue(above + " Seven, plus one, makes")
        answer(r"7 + 1 = 8", (1, 2))
        self.say("To the left of the exit: two, plus one, makes three.")
        self.play(door((2, 1), (2, 2)), *show_sum(r"2 + 1"), run_time=0.8)
        self.cue("To the left of the exit: two, plus one, makes")
        answer(r"2 + 1 = 3", (2, 1))
        self.say("And beyond it: one, plus three, makes four.")
        self.play(door((2, 0), (2, 1)), *show_sum(r"1 + 3"), run_time=0.8)
        self.cue("And beyond it: one, plus three, makes")
        answer(r"1 + 3 = 4", (2, 0))
        top = "The top right room can only go down:"
        self.say(top + " one, plus eight, makes nine.")
        self.play(door((0, 2), (1, 2)), run_time=0.7)
        self.cue(top)
        self.play(*show_sum(r"1 + 8"), run_time=0.7)
        self.cue(top + " one, plus eight, makes")
        answer(r"1 + 8 = 9", (0, 2))
        mid = glow(g3.cells[1, 1].copy().set_fill(opacity=0).set_stroke(GOLD, width=3), GOLD).set_z_index(6)
        d1 = glow(Arrow(g3.pos(1, 1), g3.pos(1, 2), buff=0.4, color=ACT, stroke_width=3,
                        max_tip_length_to_length_ratio=0.25), ACT).set_z_index(6)
        d2 = glow(Arrow(g3.pos(1, 1), g3.pos(2, 1), buff=0.4, color=ACT, stroke_width=3,
                        max_tip_length_to_length_ratio=0.25), ACT).set_z_index(6)
        self.say("Now the middle room. This is the interesting one, because it has two doors. To the right, a room "
                 "worth eight. Below, a room worth three.")
        self.play(FadeOut(arrows), FadeIn(mid), *show_sum(r"6 + \min(\,?\,,\ ?\,)"), run_time=1.0)
        self.wait(max(0.3, self.rest() - 3.6))
        self.play(FadeIn(d1), Indicate(g3.vals[1, 2], color=GOLD, scale_factor=1.35), run_time=0.9)
        self.play(FadeIn(d2), Indicate(g3.vals[2, 1], color=GOLD, scale_factor=1.35), run_time=0.9)
        self.vo_wait()
        self.say("We don't need to know anything beyond those two rooms. Their gold numbers already hold the best of "
                 "everything that comes after.")
        beyond = VGroup(g3.vals[2, 2], g3.vals[2, 0])
        self.play(beyond.animate.set_opacity(0.25), run_time=0.8)
        self.fill(Indicate(VGroup(g3.vals[1, 2], g3.vals[2, 1]), color=GOLD, scale_factor=1.2),
                  rate_func=there_and_back)
        self.play(beyond.animate.set_opacity(1), run_time=0.3)
        self.beat()
        mid_sum = "So the middle room costs its own six, plus the smaller of eight and three."
        self.say(mid_sum + " That's nine.")
        self.play(*show_sum(r"6 + \min(8,\ 3)"), run_time=1.0)
        self.cue(mid_sum)
        answer(r"6 + \min(8,\ 3) = 9", (1, 1))
        rule = MathTex(r"V", r"=", r"c", r"+", r"\min(V_{\rightarrow},\ V_{\downarrow})", font_size=50, color=GOLD) \
            .move_to(P(3.0, 1.55))
        rule_g = glow(SurroundingRectangle(rule, color=GOLD, buff=0.2, corner_radius=0.08, stroke_width=1.5), GOLD)
        self.say("That's the whole rule. Your own cost, plus the smaller gold number through the next door.")
        self.play(FadeOut(VGroup(mid, d1, d2)), Write(rule), run_time=1.4)
        self.fill(Create(rule_g))
        self.beat()
        self.say("The room on the left: three, plus the smaller of nine and four. That's seven.")
        self.play(*show_sum(r"3 + \min(9,\ 4)"), run_time=1.0)
        self.cue("The room on the left: three, plus the smaller of nine and four.")
        answer(r"3 + \min(9,\ 4) = 7", (1, 0))
        self.say("The room at the top: one, plus the smaller of nine and nine. That's ten.")
        self.play(*show_sum(r"1 + \min(9,\ 9)"), run_time=1.0)
        self.cue("The room at the top: one, plus the smaller of nine and nine.")
        answer(r"1 + \min(9,\ 9) = 10", (0, 1))
        self.say("And the entrance: two, plus the smaller of ten and seven. That's nine.")
        self.play(*show_sum(r"2 + \min(10,\ 7)"), run_time=1.0)
        self.cue("And the entrance: two, plus the smaller of ten and seven.")
        answer(r"2 + \min(10,\ 7) = 9", (0, 0))
        r0 = glow(Circle(radius=0.55, color=GOLD, stroke_width=3).move_to(g3.pos(0, 0)), GOLD).set_z_index(7)
        nine = MathTex(r"-9", font_size=56, color=GOLD).move_to(P(3.0, 0.3))
        self.say("So the best you can possibly do is lose nine. Greedy lost twelve.")
        self.play(FadeIn(r0, scale=1.3), FadeOut(ssum[0]), FadeIn(nine), run_time=0.9)
        self.fill(m12.animate.set_opacity(1).scale(1.3), rate_func=there_and_back)
        self.beat()
        bsh = VGroup(*[g3.cells[p].copy().set_fill(GOLD, opacity=0.2).set_stroke(GOLD, width=3).set_z_index(1)
                       for p in BEST3])
        first = "To find the route itself, walk forwards, always through the door to the smaller gold number."
        self.say(first + " You never tried a single route. The best one simply fell out of the numbers.")
        self.play(FadeOut(r0), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(c) for c in bsh], lag_ratio=0.6), rate_func=linear,
                  run_time=max(1.0, self._line_start + speak(first)[1] - self.renderer.time - 0.3))
        self.cue(first)
        self.fill(Indicate(VGroup(*[g3.vals[p] for p in BEST3]), color=GOLD, scale_factor=1.2),
                  rate_func=there_and_back)
        self.vo_wait()

        # 5:09 pull back: the small dungeon becomes the big one, swept in diagonal waves
        g5 = DGrid(G, s=0.88, center=P(-2.4, 0.1))
        self.g = g5
        e5 = glow(g5.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        i5l = caps("in", 13, ACT).next_to(g5.cells[0, 0], UP, buff=0.12)
        e5l = caps("exit", 13, EMER).next_to(g5.cells[4, 4], DOWN, buff=0.12)
        corner = [(i, j) for i in range(2, 5) for j in range(2, 5)]
        self.say("Now the same rule, on the big dungeon. We sweep backwards from the exit, one diagonal at a time.")
        self.play(FadeOut(VGroup(bsh, *g3.vals.values(), *g3.costs.values(), nine, m12, key, e3, i3l, e3l,
                                 g3.border)),
                  *[ReplacementTransform(g3.cells[a], g5.cells[b])
                    for a, b in zip([(i, j) for i in range(3) for j in range(3)], corner)],
                  *[FadeIn(g5.cells[p]) for p in g5.cells if p not in corner],
                  rule.animate.scale(0.8).move_to(P(3.2, 2.4)), FadeOut(rule_g), run_time=1.6)
        self.play(FadeIn(g5.border), LaggedStart(*[FadeIn(t) for t in g5.costs.values()], lag_ratio=0.02),
                  FadeIn(e5), FadeIn(i5l), FadeIn(e5l), run_time=1.0)
        self.vo_wait()
        for d in range(8, -1, -1):
            diag = [(i, d - i) for i in range(5) if 0 <= d - i < 5]
            self.play(*[g5.corner_cost(i, j) for i, j in diag],
                      *[FadeIn(g5.value_label(i, j), scale=1.4) for i, j in diag],
                      *[Flash(g5.pos(i, j), color=GOLD, flash_radius=0.32, num_lines=8, line_length=0.1)
                        for i, j in diag], run_time=0.7)
        r18 = glow(Circle(radius=0.38, color=GOLD, stroke_width=3).move_to(g5.pos(0, 0)), GOLD).set_z_index(7)
        cmp = VGroup(VGroup(caps("greedy", 12, FAINT), MathTex("31", font_size=48, color=CORAL).set_opacity(0.5))
                     .arrange(DOWN, buff=0.1),
                     VGroup(caps("backwards", 12, FAINT), MathTex("18", font_size=64, color=GOLD))
                     .arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=0.9, aligned_edge=DOWN).move_to(P(3.2, 0.3))
        self.say("At the entrance, the number is eighteen. Greedy lost thirty-one. The best route loses only eighteen.")
        self.play(FadeIn(r18, scale=1.4), Flash(g5.pos(0, 0), color=GOLD, flash_radius=0.5), run_time=0.9)
        self.fill(FadeIn(cmp, lag_ratio=0.4))
        self.vo_wait()
        bcells = VGroup(*[g5.cells[p].copy().set_fill(GOLD, opacity=0.2).set_stroke(GOLD, width=3).set_z_index(1)
                          for p in BEST])
        self.say("Follow the smaller numbers forwards, and the route slips down the left side, never going near the "
                 "monsters.")
        self.fill(LaggedStart(*[FadeIn(c) for c in bcells], lag_ratio=0.5), rate_func=linear)
        self.vo_wait()
        self.big = dict(g=g5, e=e5, il=i5l, el=e5l, r18=r18, cmp=cmp, best=bcells, rule=rule)

        # 5:36 eleven centuries or seven minutes
        self.say("Now picture a dungeon twenty rooms by twenty. If you checked one route every second, day and night, "
                 "trying them all would take about eleven hundred years.")
        self.play(FadeOut(VGroup(g5.all(), e5, i5l, e5l, r18, cmp, bcells, rule)),
                  self.show_dots(False), run_time=1.0)
        div = Line(UP * 2.6, DOWN * 2.6, color=DIM, stroke_width=1)
        g20 = VGroup(*[Dot(P(0.8 + 0.2 * j, 1.9 - 0.2 * i), radius=0.035, color=DIM) for i in range(20)
                       for j in range(20)])
        self.play(Create(div), FadeIn(g20, lag_ratio=0.002), run_time=1.6)
        self.cue("Now picture a dungeon twenty rooms by twenty.")
        hg = VGroup(Polygon(P(-0.55, 0.8), P(0.55, 0.8), P(0.07, 0.05), P(-0.07, 0.05)),
                    Polygon(P(-0.07, -0.05), P(0.07, -0.05), P(0.55, -0.8), P(-0.55, -0.8)),
                    Line(P(-0.7, 0.8), P(0.7, 0.8)), Line(P(-0.7, -0.8), P(0.7, -0.8))) \
            .set_stroke(ACT, width=2).set_fill(opacity=0).move_to(P(-4.6, 0.6))
        sand = Polygon(P(-0.45, -0.8), P(0.45, -0.8), P(0.0, -0.45), color=CORAL, fill_opacity=0.5,
                       stroke_width=0).move_to(P(-4.6, 0.0))
        yrs = ValueTracker(0)
        cnt = always_redraw(lambda: MathTex(r"%s\ \text{yr}" % f"{int(yrs.get_value()):,}".replace(",", "{,}"),
                                            font_size=52, color=CORAL).move_to(P(-2.4, 0.6)))
        lab_l = caps("every route · 1 per second", 11, FAINT).move_to(P(-3.4, -1.6))
        self.play(Create(hg), FadeIn(cnt), FadeIn(lab_l), run_time=0.9)
        self.play(yrs.animate.set_value(1120), FadeIn(sand), run_time=max(2.0, self.rest() - 1.0),
                  rate_func=rate_functions.ease_in_expo)
        cnt.clear_updaters()
        approx = MathTex(r"\approx 1{,}100\ \text{yr}", font_size=52, color=CORAL).move_to(cnt)
        self.play(ReplacementTransform(cnt, approx), run_time=0.5)
        self.vo_wait()
        lab_r = caps("400 sums · 1 per second", 11, FAINT).move_to(P(2.9, -2.3))
        mins = MathTex(r"<7\ \text{min}", font_size=52, color=GOLD).move_to(P(6.0, 0.0))
        self.say("Bellman's way needs four hundred sums. Even doing one sum every second, that takes under seven "
                 "minutes.")
        diags = [[g20[i * 20 + j] for i in range(20) for j in range(20) if i + j == d] for d in range(38, -1, -1)]
        self.play(FadeIn(lab_r), run_time=0.4)
        self.play(LaggedStart(*[AnimationGroup(*[dd.animate.set_color(GOLD).scale(1.3) for dd in dg])
                                for dg in diags], lag_ratio=0.12), run_time=max(2.0, self.rest() - 1.2))
        self.play(FadeIn(mins, shift=LEFT * 0.2), run_time=0.6)
        self.vo_wait()
        self.say("Eleven centuries, or a coffee break. That's the difference between trying and thinking backwards.")
        self.play(VGroup(hg, sand, approx, lab_l).animate.set_opacity(0.25), run_time=1.0)
        self.fill(Indicate(mins, color=GOLD, scale_factor=1.2), rate_func=there_and_back)
        self.vo_wait()
        self.play(FadeOut(VGroup(hg, sand, approx, lab_l, lab_r, mins, g20, div)), run_time=0.8)

    # ================= Section 4: Principle & catch (6:01-8:22) =================
    def big_dungeon(self, best=True):
        g = DGrid(G, s=0.88, center=P(-2.4, 0.1))
        for (i, j) in g.cells:
            g.costs[i, j].scale(0.45).move_to(g.corner_point(i, j))
            g.value_label(i, j)
        e = glow(g.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        b = VGroup(*[g.cells[p].copy().set_fill(GOLD, opacity=0.2).set_stroke(GOLD, width=3).set_z_index(1)
                     for p in BEST]) if best else VGroup()
        return g, VGroup(g.all(), e, b), b

    def s4_principle(self):
        frame = self.camera.frame
        self.play(self.tracker.set_active(3), run_time=0.4)
        g, allg, bcells = self.big_dungeon()
        self.say("But why is it allowed to work backwards like this?")
        self.play(FadeIn(allg), self.show_dots(True), run_time=1.2)
        self.fill(Indicate(bcells, color=GOLD, scale_factor=1.0), rate_func=there_and_back)
        self.vo_wait()
        stop = glow(Circle(radius=0.38, color=FG, stroke_width=3).move_to(g.pos(*BEST[SPLIT])), FG).set_z_index(7)
        self.say("Take the best route, and stop anywhere along it.")
        self.play(FadeIn(stop, scale=1.6), run_time=0.9)
        self.fill(stop.animate.scale(1.1), rate_func=there_and_back)
        self.vo_wait()
        tail = VGroup(*[glow(g.cells[p].copy().set_fill(GOLD, opacity=0.35).set_stroke(GOLD, width=4), GOLD)
                        .set_z_index(2) for p in BEST[SPLIT:]])
        self.say("The rest of the route, from that room to the exit, must itself be the best route from that room.")
        self.fill(LaggedStart(*[FadeIn(t) for t in tail], lag_ratio=0.4))
        self.vo_wait()
        alt = [BEST[SPLIT], (3, 2), (3, 3), (4, 3), (4, 4)]
        alt_l = DashedVMobject(VMobject(stroke_color=CORAL, stroke_width=4).set_points_as_corners(
            [g.pos(i, j) + P(0.22, 0.22) for i, j in alt]), num_dashes=22).set_z_index(8)
        tot = MathTex("18", font_size=60, color=GOLD).move_to(P(3.2, 0.6))
        less = MathTex("<18", font_size=60, color=CORAL).move_to(P(3.2, 0.6))
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(CORAL, width=5).scale(0.4).move_to(less)
        self.say("If it weren't, you could swap in the better ending, and the whole route would get cheaper. But it "
                 "was already the best.")
        self.play(FadeIn(tot), Create(alt_l), run_time=1.4)
        self.play(ReplacementTransform(tot, less), run_time=0.8)
        self.wait(max(0.3, self.rest() - 1.4))
        self.play(Create(x), alt_l.animate.set_opacity(0.2), run_time=0.8)
        self.vo_wait()
        name = caps("principle of optimality", 22, GOLD).move_to(P(2.9, 2.6))
        self.say("Bellman called this the principle of optimality.")
        self.play(FadeOut(VGroup(less, x, alt_l)), Write(name), run_time=1.4)
        self.fill(Indicate(tail, color=GOLD, scale_factor=1.0), rate_func=there_and_back)
        self.vo_wait()
        quote = VGroup(tag("“… the remaining decisions must constitute", 18, FG),
                       tag("an optimal policy …”", 18, FG),
                       tag("Bellman, Dynamic Programming (1957), ch. III.3", 11, FAINT)) \
            .arrange(DOWN, buff=0.1).move_to(P(2.9, 1.2))
        self.say("In his 1957 book, Dynamic Programming, he put it this way.")
        self.fill(FadeIn(quote, shift=UP * 0.1, lag_ratio=0.2))
        self.vo_wait()
        self.say("Whatever your first decision, the decisions that remain must be the best ones from wherever that "
                 "first decision leaves you.")
        first = glow(Arrow(g.pos(0, 0), g.pos(1, 0), buff=0.3, color=ACT, stroke_width=3,
                           max_tip_length_to_length_ratio=0.3), ACT).set_z_index(8)
        self.play(FadeIn(first), run_time=0.8)
        self.fill(LaggedStart(*[Indicate(g.vals[p], color=GOLD, scale_factor=1.25) for p in BEST[1:]],
                              lag_ratio=0.2))
        self.vo_wait()
        q1 = VGroup(tag("“not rigorous”", 20, FG), tag("Oliver Gross", 11, FAINT)).arrange(DOWN, buff=0.06) \
            .move_to(P(1.9, -0.6))
        q2 = VGroup(tag("“not even precise”", 20, GOLD), tag("Bellman, as he tells it", 11, FAINT)) \
            .arrange(DOWN, buff=0.06).move_to(P(4.1, -1.3))
        self.say("A RAND colleague, Oliver Gross, objected. The principle, he said, wasn't rigorous.")
        self.play(FadeOut(first), run_time=0.4)
        self.fill(FadeIn(q1, shift=RIGHT * 0.15))
        self.vo_wait()
        self.say("Bellman's reply, as he tells it, was this. Of course not. It's not even precise.")
        self.wait(max(0.3, self.rest() - 2.4))
        self.play(FadeIn(q2, shift=LEFT * 0.15), run_time=0.8)
        self.vo_wait()
        self.say("Precise or not, it captures something deep. One big decision can be broken into a chain of small "
                 "ones, and solved from the end.")
        self.play(FadeOut(VGroup(q1, q2, quote)), run_time=0.8)
        self.fill(LaggedStart(*[Indicate(g.vals[p], color=GOLD, scale_factor=1.2)
                                for p in reversed(BEST)], lag_ratio=0.15))
        self.vo_wait()

        # 6:56 Kierkegaard: understood backwards, lived forwards
        axis = Line(P(-5, 0), P(5, 0), color=DIM, stroke_width=1.5)
        beads = VGroup(*[Dot(P(-4.5 + 1.125 * k, 0), radius=0.09, color=DIM) for k in range(9)])
        und = glow(Arrow(P(4.6, 0.55), P(-4.6, 0.55), buff=0, color=GOLD, stroke_width=3), GOLD)
        liv = glow(Arrow(P(-4.6, -0.55), P(4.6, -0.55), buff=0, color=ACT, stroke_width=3), ACT)
        ul = caps("understood", 14, GOLD).next_to(und, UP, buff=0.15)
        ll = caps("lived", 14, ACT).next_to(liv, DOWN, buff=0.15)
        ktag = tag("Søren Kierkegaard, journal, 1843 · paraphrased; translations vary", 12).move_to(P(0, -2.4))
        self.say("The idea reaches well beyond mathematics. In his journal in 1843, the philosopher Søren Kierkegaard "
                 "wrote that life must be understood backwards, but it has to be lived forwards.")
        self.play(FadeOut(VGroup(allg, stop, tail, name)), self.show_dots(False), run_time=1.0)
        self.play(Create(axis), FadeIn(beads, lag_ratio=0.1), FadeIn(ktag), run_time=1.2)
        self.wait(max(0.3, self.rest() - 4.2))
        self.play(GrowArrow(und[-1]), FadeIn(und[:-1]), FadeIn(ul), run_time=1.2)
        self.play(GrowArrow(liv[-1]), FadeIn(liv[:-1]), FadeIn(ll), run_time=1.2)
        self.vo_wait()
        self.say("Bellman's method does both. You understand the problem backwards, from the end. Then you live it "
                 "forwards, one room at a time.")
        self.play(LaggedStart(*[b.animate.set_color(GOLD).scale(1.3) for b in reversed(beads)], lag_ratio=0.15),
                  run_time=2.2)
        self.wait(max(0.3, self.rest() - 2.6))
        walker = glow_dot(beads[0].get_center(), ACT, r=0.09).set_z_index(5)
        self.play(FadeIn(walker), run_time=0.3)
        self.play(walker.animate.move_to(beads[-1].get_center()), run_time=max(1.5, self.rest() - 0.2),
                  rate_func=linear)
        self.vo_wait()

        # 7:18 Massé's reservoir
        dam = Polygon(P(0.2, -1.4), P(0.7, 1.0), P(1.0, 1.0), P(1.0, -1.4), stroke_color=ACT, stroke_width=2.5)
        ground = Line(P(-3.6, -1.4), P(3.6, -1.4), color=DIM, stroke_width=2)
        lvl = ValueTracker(0.55)
        water = always_redraw(lambda: Polygon(
            P(-3.4, -1.4), P(-3.4, -1.4 + 2.2 * lvl.get_value()),
            P(0.2 + 0.5 * (2.2 * lvl.get_value()) / 2.4, -1.4 + 2.2 * lvl.get_value()), P(0.2, -1.4),
            stroke_width=0, fill_color=ACT, fill_opacity=0.22))
        rel = glow(Arrow(P(1.0, -1.1), P(2.6, -1.1), buff=0, color=ACT, stroke_width=3), ACT)
        now = caps("now", 13, ACT).next_to(rel, UP, buff=0.12)
        later = caps("later", 13, GOLD).move_to(P(-1.7, 1.25))
        mt = VGroup(caps("Pierre Massé", 15, FG), caps("1940s", 12, FAINT)).arrange(DOWN, buff=0.1) \
            .move_to(P(4.6, 1.6))
        sch = tag("schematic", 11).move_to(P(-1.6, -1.75))
        self.say("Engineers had reasoned backwards before, too. In the 1940s, the French engineer Pierre Massé "
                 "studied a dam's reservoir. Release water now, or keep it for later?")
        self.play(FadeOut(VGroup(axis, beads, und, liv, ul, ll, ktag, walker)), run_time=0.8)
        self.play(Create(ground), Create(dam), FadeIn(water), FadeIn(mt), FadeIn(sch), run_time=1.4)
        self.wait(max(0.3, self.rest() - 3.4))
        self.play(GrowArrow(rel[-1]), FadeIn(rel[:-1]), FadeIn(now), lvl.animate.set_value(0.4), run_time=1.4)
        self.play(FadeIn(later), lvl.animate.set_value(0.8), run_time=1.6)
        self.vo_wait()
        chain = VGroup(*[Dot(P(-3 + 1.5 * k, 2.4), radius=0.07, color=GOLD) for k in range(5)])
        links = VGroup(*[Line(chain[k].get_center(), chain[k + 1].get_center(), color=GOLD, stroke_width=2)
                         for k in range(4)])
        self.say("Bellman's step was to turn reasoning like this into one general method, for any chain of "
                 "decisions.")
        self.play(lvl.animate.set_value(0.5), FadeIn(chain, lag_ratio=0.2), Create(links), run_time=1.6)
        self.fill(Indicate(VGroup(chain, links), color=GOLD, scale_factor=1.05), rate_func=there_and_back)
        self.vo_wait()
        water.clear_updaters()
        self.play(FadeOut(VGroup(dam, ground, water, rel, now, later, mt, sch, chain, links)), run_time=0.8)

        # 7:37 the catch: isometric extrusion
        catch = caps("the catch", 20, CORAL).move_to(P(0, 2.9))
        self.say("But there's a catch.")
        self.play(FadeIn(catch), run_time=0.6)
        self.vo_wait()
        base = iso_plane(P(-3.2, -1.2), z=0, color=ACT)
        flat = DGrid(G, s=0.6, center=P(-3.2, 0.2))
        n25 = VGroup(caps("numbers", 11, FAINT), MathTex("25", font_size=50, color=FG)).arrange(DOWN, buff=0.1) \
            .move_to(P(4.6, 1.4))
        self.say("The principle only works if the room you're in tells you everything that matters for the rest of "
                 "the journey.")
        self.play(FadeIn(flat.cells_group()), run_time=0.8)
        self.play(ReplacementTransform(flat.cells_group(), base), FadeIn(n25), run_time=1.6)
        self.fill(Indicate(base, color=ACT, scale_factor=1.0), rate_func=there_and_back)
        self.vo_wait()
        stack = VGroup(*[iso_plane(P(-3.2, -1.2), z=k, color=VIOLET, opacity=0.9 - 0.06 * k) for k in range(1, 10)])
        n250 = MathTex("250", font_size=50, color=VIOLET).move_to(n25[1])
        pl = caps("potions 0–9", 11, VIOLET).next_to(stack, LEFT, buff=0.2)
        self.say("Say you also carry healing potions. Now the best plan depends on how many you have left, so every "
                 "room needs ten numbers, one for each count. Two hundred and fifty in all.")
        self.play(LaggedStart(*[TransformFromCopy(base, st) for st in stack], lag_ratio=0.12), run_time=2.4)
        self.play(FadeIn(pl), run_time=0.5)
        self.wait(max(0.3, self.rest() - 1.0))
        self.play(ReplacementTransform(n25[1], n250), run_time=0.8)
        self.vo_wait()
        layers = VGroup(base, stack)
        block = VGroup(*[layers.copy().set_stroke(VIOLET, opacity=0.25 + 0.05 * k).shift(k * np.array([0.42, 0.2, 0]))
                         for k in range(1, 10)])
        n2500 = MathTex(r"2{,}500", font_size=50, color=VIOLET).move_to(n25[1])
        kl = caps("keys 0–9", 11, VIOLET).move_to(P(2.0, -2.6))
        self.say("Now say you also carry keys for locked doors, anywhere from none to nine. Every count of potions now "
                 "needs ten numbers, one for each count of keys. That's two and a half thousand.")
        self.play(LaggedStart(*[TransformFromCopy(layers, b) for b in block], lag_ratio=0.15), run_time=3.0)
        self.play(FadeIn(kl), run_time=0.5)
        self.wait(max(0.3, self.rest() - 1.0))
        self.play(ReplacementTransform(n250, n2500), run_time=0.8)
        self.vo_wait()
        cube = VGroup(layers, block, pl, kl)
        n_big = MathTex(r"2.5\times10^{11}", font_size=50, color=VIOLET).move_to(n25[1])
        self.say("Each new thing to track multiplies the table. Track ten such things, and you need two hundred and "
                 "fifty billion numbers.")
        tiles = VGroup(*[iso_box(P(-5.4 + 1.5 * a, 1.6 - 1.2 * b), 5, 10, 10, k=0.075,
                                 opacity=0.9 if (a, b) == (0, 0) else 0.55)
                         for a in range(6) for b in range(3)])
        self.play(ReplacementTransform(cube, tiles[0]), FadeOut(catch), n25[0].animate.move_to(P(5.3, 0.9)),
                  n2500.animate.move_to(P(5.3, 0.3)), run_time=1.4)
        tiles_rest = tiles[1:]
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in tiles_rest], lag_ratio=0.08), run_time=1.6)
        n_big.move_to(P(5.3, 0.3))
        self.play(ReplacementTransform(n2500, n_big), run_time=0.8)
        self.vo_wait()
        cod = caps("curse of dimensionality", 24, VIOLET).move_to(P(0, -2.6))
        cod_bg = BackgroundRectangle(cod, color=BG, fill_opacity=0.9, buff=0.2)
        self.say("Bellman gave this problem a name. He called it the curse of dimensionality.")
        self.wait(max(0.3, self.rest() - 2.0))
        self.play(FadeIn(cod_bg), Write(cod), run_time=1.4)
        self.vo_wait()
        self.cod = VGroup(tiles, cod, cod_bg, n_big, n25[0])

    # ================= Section 5: Networks (8:22-9:26) =================
    def s5_networks(self):
        self.play(self.tracker.set_active(4), run_time=0.4)
        if not hasattr(self, "cod"):
            self.cod = VGroup()
        flat = DGrid(G, s=0.88, center=P(-2.4, 0.1))
        self.say("Even so, that chain of small decisions shows up everywhere today.")
        self.play(FadeOut(self.cod), FadeIn(flat.cells_group()), FadeIn(flat.border), self.show_dots(True),
                  run_time=1.6)
        self.fill(LaggedStart(*[c.animate.set_stroke(ACT) for c in flat.cells.values()], lag_ratio=0.03),
                  rate_func=there_and_back)
        self.vo_wait()
        cities = {"S": P(-5.2, 0.4), "a": P(-3.6, 1.9), "b": P(-3.4, -1.2), "c": P(-1.3, 1.1), "d": P(-1.1, -1.6),
                  "T": P(0.8, 0.0)}
        picks = {"S": (2, 0), "a": (0, 1), "b": (4, 1), "c": (1, 3), "d": (4, 3), "T": (2, 4)}
        nodes = {k: glow_dot(cities[k], ACT, r=0.1).set_z_index(5) for k in cities}
        edges, elab = VGroup(), VGroup()
        for u, v, w in ROADS:
            l_ = Line(cities[u], cities[v], color=DIM, stroke_width=2)
            d_ = l_.get_unit_vector()
            nrm = np.array([-d_[1], d_[0], 0.0])
            if nrm[1] < 0 or (abs(nrm[1]) < 1e-6 and nrm[0] < 0):
                nrm = -nrm
            edges.add(l_)
            elab.add(MathTex(str(w), font_size=30, color=FG).move_to(l_.get_center() + nrm * 0.27))
        mtag = tag("schematic · numbers: minutes", 12).move_to(P(-2.2, -2.6))
        self.say("Start with a problem Bellman wrote about himself, in 1958. Here are some towns, joined by roads. "
                 "Each number is how many minutes a road takes.")
        rest_cells = [flat.cells[p] for p in flat.cells if p not in picks.values()]
        self.play(*[ReplacementTransform(flat.cells[picks[k]], nodes[k]) for k in cities],
                  *[FadeOut(c, scale=0.3) for c in rest_cells], FadeOut(flat.border), run_time=1.8)
        self.play(Create(edges, lag_ratio=0.15), run_time=1.6)
        self.fill(LaggedStart(*[FadeIn(e, scale=1.4) for e in elab], lag_ratio=0.1), FadeIn(mtag))
        self.vo_wait()
        self.wait(0.6)
        st = glow_dot(cities["S"], ACT, r=0.14).set_z_index(6)
        gl = glow_dot(cities["T"], EMER, r=0.14).set_z_index(6)
        fl = caps("from", 12, ACT).next_to(cities["S"], LEFT, buff=0.3)
        tl_ = caps("to", 12, EMER).next_to(cities["T"], RIGHT, buff=0.3)
        self.say("Here's the question. What's the quickest way from this town to that one?")
        self.play(FadeIn(st, scale=1.5), FadeIn(fl), run_time=0.8)
        self.wait(max(0.3, self.rest() - 1.4))
        self.play(FadeIn(gl, scale=1.5), FadeIn(tl_), run_time=0.8)
        self.vo_wait()
        rule = MathTex(r"t", r"=", r"\text{road}", r"+", r"t_{\text{next}}", font_size=46, color=GOLD) \
            .move_to(P(4.0, 1.8))
        self.say("It's the dungeon again. A town's time to the goal is one road, plus the best time from the town at "
                 "the other end.")
        self.fill(Write(rule))
        self.vo_wait()
        tv = {}

        def tlabel(k):
            m = MathTex(str(TT[k]), font_size=40, color=GOLD)
            off = {"S": DOWN, "a": UP, "b": DOWN, "c": UP, "d": DOWN, "T": DOWN}[k]
            m.next_to(cities[k], off, buff=0.22)
            tv[k] = m
            return FadeIn(m, scale=1.5)

        self.say("Fill the times in backwards, from the goal.")
        self.play(tlabel("T"), Flash(cities["T"], color=EMER, flash_radius=0.3), run_time=0.7)
        for k in ("d", "c", "b", "a", "S"):
            self.play(tlabel(k), Flash(cities[k], color=GOLD, flash_radius=0.3, num_lines=10), run_time=0.75)
        self.vo_wait()
        route = glow(VMobject(stroke_color=GOLD, stroke_width=4).set_points_as_corners(
            [cities["S"], cities["b"], cities["d"], cities["T"]]), GOLD).set_z_index(3)
        self.say("The quickest trip takes seven minutes, and following the smaller numbers traces the route.")
        self.play(Indicate(tv["S"], color=GOLD, scale_factor=1.4), run_time=0.8)
        self.fill(Create(route), rate_func=linear)
        self.vo_wait()
        routers = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.42, height=0.28, stroke_color=ACT,
                                            stroke_width=2, fill_color=BG, fill_opacity=1).move_to(cities[k])
                           .set_z_index(7) for k in cities])
        bf = caps("Bellman–Ford", 18, GOLD).move_to(P(4.0, 1.0))
        self.say("A version of the same method, now called the Bellman-Ford algorithm, is used to send traffic "
                 "between computers.")
        self.play(FadeOut(VGroup(fl, tl_, mtag)), *[ReplacementTransform(nodes[k], routers[i])
                                                    for i, k in enumerate(cities)], FadeIn(bf), run_time=1.4)
        self.fill(Indicate(routers, color=ACT, scale_factor=1.1), rate_func=there_and_back)
        self.vo_wait()
        self.say("Each router only talks to its neighbours, the way each room only looked right and down. It passes on "
                 "its best time to each destination, and the answers spread backwards from the goal.")
        order = [("T", "c"), ("T", "d"), ("d", "b"), ("c", "a"), ("c", "b"), ("b", "a"), ("b", "S"), ("a", "S")]
        for rep in range(2):
            pulses = [Dot(cities[u], radius=0.06, color=GOLD).set_z_index(9) for u, v in order]
            self.play(LaggedStart(*[MoveAlongPath(d, Line(cities[u], cities[v]), rate_func=smooth)
                                    for d, (u, v) in zip(pulses, order)], lag_ratio=0.2),
                      run_time=max(2.0, self.rest() / 2 - 0.4))
            self.play(*[FadeOut(d, scale=0.5) for d in pulses], run_time=0.3)
        self.vo_wait()
        nav = tag("navigation apps: the same kind of problem", 14, FG).move_to(P(4.0, 0.2))
        self.say("Finding the fastest route in a navigation app is the same kind of problem.")
        self.play(FadeIn(nav), run_time=0.8)
        self.fill(Indicate(route, color=GOLD, scale_factor=1.0), rate_func=there_and_back)
        self.vo_wait()
        self.net = dict(routers=routers, edges=edges, elab=elab, tv=tv, route=route, rule=rule, bf=bf, nav=nav,
                        st=st, gl=gl, cities=cities)

    # ================= Section 6: AI & RL (9:26-end) =================
    def s6_rl(self):
        self.play(self.tracker.set_active(5), run_time=0.4)
        net = getattr(self, "net", None)
        g = DGrid(G3, s=1.2, center=P(-2.8, 0.0))
        for t in g.costs.values():
            t.scale(0.45).move_to(t.get_center() + P(-0.36, 0.33))
        self.say("But the biggest heir to Bellman's idea may be in artificial intelligence.")
        if net:
            stuff = VGroup(net["edges"], net["elab"], *net["tv"].values(), net["route"], net["rule"], net["bf"],
                           net["nav"], net["st"], net["gl"])
            self.play(FadeOut(stuff), ReplacementTransform(VGroup(*net["routers"]), g.cells_group()), run_time=1.8)
        else:
            self.play(FadeIn(g.cells_group()), run_time=1.2)
        ex = glow(g.cells[2, 2].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        self.play(FadeIn(g.border), FadeIn(ex), run_time=0.6)
        self.fill(g.border.animate.set_stroke(VIOLET), rate_func=there_and_back)
        self.vo_wait()
        self.say("In our dungeon, we knew every room's cost before we started.")
        self.fill(LaggedStart(*[FadeIn(t, scale=1.3) for t in g.costs.values()], lag_ratio=0.1))
        self.vo_wait()
        self.say("Now imagine you don't. The rooms are dark, and the only way to learn what's in them is to walk in.")
        self.play(*[c.animate.set_stroke(VIOLET, opacity=0.15) for c in g.cells.values()],
                  g.border.animate.set_stroke(VIOLET, opacity=0.4), FadeOut(VGroup(*g.costs.values())),
                  run_time=1.6)
        qm = VGroup(*[MathTex("?", font_size=34, color=VIOLET).set_opacity(0.35).move_to(g.pos(*p)) for p in g.cells])
        self.fill(FadeIn(qm, lag_ratio=0.1))
        self.vo_wait()
        tr = VGroup(caps("trial", 16, VIOLET), MathTex(r"\cdot", color=FAINT), caps("reward", 16, VIOLET)) \
            .arrange(RIGHT, buff=0.25).move_to(P(3.0, 2.4))
        self.say("That's the world of reinforcement learning. A program learns by trial and reward.")
        self.fill(FadeIn(tr, shift=DOWN * 0.1, lag_ratio=0.3))
        self.vo_wait()
        gl = {}

        def guesses(arr, color=VIOLET):
            out = []
            for p in g.cells:
                m = MathTex(str(arr[p]), font_size=46, color=color).move_to(g.pos(*p) + P(0.06, -0.06))
                if p in gl:
                    out.append(Transform(gl[p], m))
                else:
                    gl[p] = m
                    out.append(FadeIn(m, scale=1.3))
            return out

        self.say("It keeps a guess for every room's gold number. At first, the guesses are just zeros.")
        self.play(FadeOut(qm), *guesses(np.zeros((3, 3), dtype=int)), run_time=1.0)
        self.fill(Indicate(VGroup(*gl.values()), color=VIOLET, scale_factor=1.15), rate_func=there_and_back)
        self.vo_wait()
        upd = MathTex(r"V", r"\leftarrow", r"V", r"+", r"\alpha", r"\big(", r"c + \min V'", r"-", r"V", r"\big)",
                      font_size=44, color=VIOLET).move_to(P(3.0, 1.2))
        upd_t = tag("simplified illustration", 11).next_to(upd, DOWN, buff=0.15)
        self.say("After each step, it checks its guess against Bellman's rule: the cost it just paid, plus its guess "
                 "for the best room beyond.")
        self.play(Write(upd), FadeIn(upd_t), run_time=1.6)
        self.fill(Indicate(upd[6], color=GOLD, scale_factor=1.2), rate_func=there_and_back)
        self.vo_wait()
        agent = glow_dot(g.pos(0, 0), VIOLET, r=0.12).set_z_index(9)
        runs = caps("runs", 11, FAINT).move_to(P(2.4, -0.5))
        rn = MathTex("0", font_size=44, color=VIOLET).next_to(runs, RIGHT, buff=0.3)
        self.say("If the two disagree, it nudges the guess. Run after run, the guesses improve.")
        self.play(FadeIn(agent, scale=2), FadeIn(runs), FadeIn(rn), run_time=0.6)
        lit = set()
        for path, ep in (([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)], 1), ([(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)], 4)):
            for p in path[1:]:
                anims = [agent.animate.move_to(g.pos(*p))]
                if p not in lit:
                    lit.add(p)
                    anims.append(g.cells[p].animate.set_stroke(VIOLET, opacity=0.8))
                self.play(*anims, run_time=0.32)
            self.play(*guesses(SNAPS[ep]), Transform(rn, MathTex(str(ep), font_size=44, color=VIOLET).move_to(rn)),
                      agent.animate.move_to(g.pos(0, 0)), run_time=0.6)
        self.vo_wait()
        self.say("After enough runs, they settle on the true values, the same gold numbers we worked out by hand.")
        self.play(*[c.animate.set_stroke(VIOLET, opacity=0.8) for c in g.cells.values()],
                  Transform(rn, MathTex("40", font_size=44, color=VIOLET).move_to(rn)), *guesses(SNAPS[40]),
                  run_time=1.6)
        self.fill(*[gl[p].animate.set_color(GOLD) for p in g.cells], FadeOut(agent))
        self.vo_wait()
        ql = VGroup(caps("Q-learning", 16, VIOLET), caps("Watkins · 1989", 11, FAINT)).arrange(DOWN, buff=0.1) \
            .move_to(P(3.0, -1.6))
        self.say("One of the best-known versions, called Q-learning, was introduced by Chris Watkins in 1989. At its "
                 "core is a Bellman equation.")
        self.play(FadeIn(ql, shift=UP * 0.1), run_time=0.9)
        self.fill(Indicate(upd, color=VIOLET, scale_factor=1.05), rate_func=there_and_back)
        self.vo_wait()
        self.play(FadeOut(VGroup(g.all(), *gl.values(), ex, tr, runs, rn, ql, upd_t)), self.show_dots(False),
                  upd.animate.scale(0.7).move_to(P(0, 2.7)).set_color(GOLD), run_time=1.0)
        eq = upd

        # 10:22 games
        go = VGroup(*[Line(P(-1, -1 + 0.25 * k), P(1, -1 + 0.25 * k)) for k in range(9)],
                    *[Line(P(-1 + 0.25 * k, -1), P(-1 + 0.25 * k, 1)) for k in range(9)]) \
            .set_stroke(VIOLET, width=1, opacity=0.6).move_to(P(-4.2, 0.4))
        stones_at = [(3, 4), (4, 4), (4, 3), (5, 5), (2, 5), (5, 3), (3, 2), (6, 4)]
        stones = [Circle(radius=0.1, stroke_color=VIOLET, stroke_width=1.5, fill_color=VIOLET if k % 2 else BG,
                         fill_opacity=1).move_to(go.get_corner(DL) + P(0.25 * a, 0.25 * b))
                  for k, (a, b) in enumerate(stones_at)]
        gl1 = VGroup(caps("games", 14, VIOLET), caps("AlphaGo Zero · 2017", 11, FAINT)).arrange(DOWN, buff=0.08) \
            .next_to(go, DOWN, buff=0.3)
        self.say("Games came first. In 2017, DeepMind's Go program, AlphaGo Zero, learned to play by reinforcement "
                 "learning, without studying a single human game.")
        self.play(Create(go, lag_ratio=0.05), FadeIn(gl1), run_time=1.4)
        self.fill(LaggedStart(*[FadeIn(s, scale=1.6) for s in stones], lag_ratio=0.35))
        self.vo_wait()
        games = VGroup(go, *stones, gl1)

        # robots
        body = RoundedRectangle(corner_radius=0.08, width=1.3, height=0.36, stroke_color=VIOLET, stroke_width=2.5,
                                fill_color=BG, fill_opacity=1)
        head = Circle(radius=0.16, stroke_color=VIOLET, stroke_width=2.5, fill_color=BG, fill_opacity=1).next_to(body, RIGHT, buff=0.02).shift(UP * 0.2)
        legs = VGroup(*[Line(P(x, -0.18), P(x, -0.8), color=VIOLET, stroke_width=3) for x in (-0.5, -0.3, 0.3, 0.5)])
        dog = VGroup(body, head, legs).move_to(P(0, 0.6))
        floor = Line(P(-1.3, 0.05), P(1.4, 0.05), color=DIM, stroke_width=1.5)
        rl1 = VGroup(caps("robots", 14, VIOLET), caps("ANYmal · 2019", 11, FAINT)).arrange(DOWN, buff=0.08) \
            .move_to(P(0, -1.2))
        self.say("Then robots. In 2019, researchers trained a four-legged robot called ANYmal in a simulation, then "
                 "moved what it learned onto the real machine.")
        self.play(games.animate.set_opacity(0.4), Create(dog), Create(floor), FadeIn(rl1), run_time=1.4)
        sim = DashedVMobject(SurroundingRectangle(dog, buff=0.25, color=VIOLET, stroke_width=1.5), num_dashes=30)
        st_ = caps("sim", 10, VIOLET).next_to(sim, UP, buff=0.08)
        self.play(Create(sim), FadeIn(st_), run_time=0.8)
        self.wait(max(0.3, self.rest() - 1.6))
        self.play(FadeOut(sim), FadeOut(st_), run_time=0.8)
        self.vo_wait()
        self.say("It ran faster than before, and it could pick itself up after a fall.")
        for _ in range(2):
            self.play(Rotate(legs[0], 0.35, about_point=legs[0].get_start()),
                      Rotate(legs[3], 0.35, about_point=legs[3].get_start()),
                      Rotate(legs[1], -0.35, about_point=legs[1].get_start()),
                      Rotate(legs[2], -0.35, about_point=legs[2].get_start()), run_time=0.35, rate_func=there_and_back)
        pivot = dog.get_corner(DR)
        self.play(Rotate(dog, -PI / 2.4, about_point=pivot), run_time=0.6)
        self.wait(0.3)
        self.play(Rotate(dog, PI / 2.4, about_point=pivot), run_time=0.8, rate_func=rush_from)
        self.vo_wait()
        cube = VGroup(*[Square(0.24, stroke_color=VIOLET, stroke_width=1.5,
                               fill_color=[VIOLET, GOLD, ACT, BG][(a * 3 + b) % 4], fill_opacity=0.5)
                        .move_to(P(0.24 * a, 0.24 * b)) for a in range(3) for b in range(3)]).move_to(P(1.45, 0.85))
        rl2 = caps("robot hand · 2019", 11, FAINT).next_to(rl1, DOWN, buff=0.1)
        self.say("The same year, a robot hand trained in simulation solved a Rubik's Cube in the real world. Not every "
                 "time, but often.")
        self.play(FadeIn(cube, scale=0.5), FadeIn(rl2), run_time=0.9)
        self.fill(Rotate(cube, PI, rate_func=smooth))
        self.section_pause()
        robots = VGroup(dog, floor, rl1, cube, rl2)

        # language models
        bubble = VGroup(RoundedRectangle(corner_radius=0.18, width=1.7, height=0.85, stroke_color=VIOLET,
                                         stroke_width=2.5, fill_color=BG, fill_opacity=1),
                        VGroup(*[Line(P(-0.55, 0.15 - 0.15 * k), P(0.55 - 0.3 * (k == 2), 0.15 - 0.15 * k),
                                      color=VIOLET, stroke_width=2) for k in range(3)]),
                        Polygon(P(-0.45, -0.42), P(-0.2, -0.42), P(-0.5, -0.7), stroke_color=VIOLET,
                                stroke_width=2.5, fill_color=BG, fill_opacity=1)).move_to(P(4.3, 0.75))
        lm1 = VGroup(caps("language models", 14, VIOLET), caps("RLHF · 2022", 11, FAINT)).arrange(DOWN, buff=0.08) \
            .move_to(P(4.3, -0.4))
        self.say("And then the chatbots.")
        self.play(robots.animate.set_opacity(0.4), Create(bubble), run_time=max(1.0, self.rest() - 0.1))
        self.beat()
        self.say("In 2022, OpenAI described a method called reinforcement learning from human feedback.")
        self.play(FadeIn(lm1), run_time=0.9)
        self.fill(Indicate(bubble, color=VIOLET, scale_factor=1.06), rate_func=there_and_back)
        self.vo_wait()
        boxes = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.08, width=1.5, height=0.5, stroke_color=c,
                                                 stroke_width=2), caps(t, 10, c, spacing=0))
                         for t, c in (("rank", FG), ("reward model", VIOLET), ("tuned model", GOLD))])
        for b in boxes:
            b[1].move_to(b[0])
        boxes.arrange(RIGHT, buff=0.55).move_to(P(1.6, -1.9))
        arr = VGroup(*[Arrow(boxes[k].get_right(), boxes[k + 1].get_left(), buff=0.08, color=FAINT, stroke_width=2,
                             max_tip_length_to_length_ratio=0.3) for k in range(2)])
        self.say("People ranked a language model's answers. A second model learned to predict those rankings, and "
                 "that became the reward.")
        self.play(FadeIn(boxes[0]), run_time=0.7)
        self.wait(max(0.3, self.rest() - 2.0))
        self.play(GrowArrow(arr[0]), FadeIn(boxes[1]), run_time=1.0)
        self.vo_wait()
        self.say("Then the language model was tuned, by reinforcement learning, to earn more of that reward.")
        self.play(GrowArrow(arr[1]), FadeIn(boxes[2]), run_time=1.0)
        self.fill(Indicate(boxes[2], color=GOLD, scale_factor=1.08), rate_func=there_and_back)
        self.vo_wait()
        bars = VGroup(Rectangle(width=0.3, height=0.06, stroke_width=0, fill_color=GOLD, fill_opacity=0.9),
                      Rectangle(width=0.3, height=1.3, stroke_width=0, fill_color=DIM, fill_opacity=0.9)) \
            .arrange(RIGHT, buff=0.45, aligned_edge=DOWN).move_to(P(5.6, -2.45), aligned_edge=DOWN)
        bl = VGroup(MathTex(r"1.3\text{B}", font_size=26, color=GOLD).next_to(bars[0], DOWN, buff=0.1),
                    MathTex(r"175\text{B}", font_size=26, color=FAINT).next_to(bars[1], DOWN, buff=0.1))
        pref = caps("preferred", 10, GOLD).next_to(bl[0], LEFT, buff=0.2)
        self.say("In their tests, people preferred the tuned model's answers to those of the original GPT-3, even "
                 "though the tuned model was a hundred times smaller.")
        self.play(games.animate.set_opacity(0.15), robots.animate.set_opacity(0.15), run_time=0.6)
        self.play(GrowFromEdge(bars[1], DOWN), FadeIn(bl[1]), run_time=0.8)
        self.play(GrowFromEdge(bars[0], DOWN), FadeIn(bl[0]), run_time=0.8)
        self.fill(FadeIn(pref, shift=DOWN * 0.1))
        self.beat()
        hair = VGroup(*[DashedLine(eq.get_bottom(), m.get_top(), color=GOLD, stroke_width=1, dash_length=0.06)
                        for m in (go, dog, bubble)])
        self.say("That method is a distant relative of Bellman's equation, not a copy of it. But it grows from the "
                 "same root.")
        self.play(games.animate.set_opacity(1), robots.animate.set_opacity(1), FadeOut(VGroup(bars, bl, pref)),
                  run_time=0.8)
        self.fill(Create(hair, lag_ratio=0.3))
        self.beat()
        self.say("Judge a step by where it leads.")
        self.fill(Indicate(eq, color=GOLD, scale_factor=1.06))
        self.section_pause()
        self.play(FadeOut(VGroup(games, robots, bubble, lm1, boxes, arr, hair, eq)), run_time=1.0)

        # 11:40 try it yourself
        die = VGroup(RoundedRectangle(corner_radius=0.12, width=0.8, height=0.8, stroke_color=FG, stroke_width=2),
                     *[Dot(P(x, y), radius=0.06, color=FG) for x, y in ((-0.2, 0.2), (0, 0), (0.2, -0.2))]) \
            .move_to(P(3.2, 1.8))
        gd = DGrid(DIE, s=0.82, center=P(-2.4, 0.1))
        ty = caps("try it yourself", 16, GOLD).move_to(P(3.2, 2.9))
        self.say("Try it yourself. Draw a five by five dungeon on paper, and roll a die to put a cost in every room.")
        self.play(FadeIn(ty), FadeIn(gd.cells_group()), FadeIn(gd.border), self.show_dots(True), FadeIn(die),
                  run_time=1.2)
        self.play(Rotate(die, TAU, rate_func=smooth), die.animate.shift(LEFT * 0.0), run_time=0.8)
        self.fill(LaggedStart(*[FadeIn(t, scale=1.5) for t in gd.costs.values()], lag_ratio=0.05))
        self.vo_wait()
        self.say("Starting from the exit, write in each room's gold number, working backwards.")
        for d in range(8, -1, -1):
            diag = [(i, d - i) for i in range(5) if 0 <= d - i < 5]
            self.play(*[gd.corner_cost(i, j) for i, j in diag],
                      *[FadeIn(gd.value_label(i, j), scale=1.3) for i, j in diag], run_time=max(0.35, (self.rest() - 0.2) / (d + 1)))
        self.vo_wait()
        gdy = greedy(DIE)
        bdy = best_path(values(DIE))
        gsh = gd.shade(gdy, CORAL, 0.3)
        bsh = VGroup(*[gd.cells[p].copy().set_fill(GOLD, opacity=0.0).set_stroke(GOLD, width=3).set_z_index(4)
                       for p in bdy])
        lose = VGroup(VGroup(caps("greedy", 11, FAINT), MathTex(str(int(sum(DIE[p] for p in gdy))), font_size=44,
                                                                color=CORAL)).arrange(DOWN, buff=0.08),
                      VGroup(caps("backwards", 11, FAINT), MathTex(str(int(values(DIE)[0, 0])), font_size=44,
                                                                   color=GOLD)).arrange(DOWN, buff=0.08)) \
            .arrange(RIGHT, buff=0.8).move_to(P(3.2, 0.0))
        self.say("Then ask a friend to cross it by being greedy, and compare how much health you each lose.")
        self.play(LaggedStart(*[FadeIn(c) for c in gsh], lag_ratio=0.3), run_time=1.6)
        self.play(LaggedStart(*[Create(c) for c in bsh], lag_ratio=0.3), run_time=1.6)
        self.fill(FadeIn(lose, lag_ratio=0.4))
        self.vo_wait()
        ex = glow(gd.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER).set_z_index(9)
        self.say("Bellman's lesson fits in one line. To plan the journey, start from where you want to end up.")
        everything = VGroup(gd.all(), gsh, bsh, lose, ty, die)
        self.play(FadeIn(ex), run_time=0.6)
        self.wait(max(0.3, self.rest() - 3.0))
        self.play(FadeOut(everything), self.show_dots(False), run_time=1.6)
        self.vo_wait()
        self.wait(0.6)
        self.play(FadeOut(ex, scale=1.5), run_time=1.0)
        end = VGroup(caps("Ideas, Figured Out", 22, FG), Line(LEFT * 1.6, RIGHT * 1.6, color=GOLD, stroke_width=1),
                     tag("story after Richard Bellman, Eye of the Hurricane (1984) · sources in the description", 13,
                         FAINT),
                     tag("silhouette stylised · dungeons are toy examples, every number computed · "
                         "other pictures are illustrations · synthetic narration", 12, FAINT)) \
            .arrange(DOWN, buff=0.25)
        self.play(FadeIn(end, lag_ratio=0.2), FadeOut(self.tracker), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), run_time=1.0)


class BellmanThumb(Scene):
    """Dark-mode thumbnail. Still: manim -qh -s episodes/I074_bellman_optimality.py BellmanThumb
    Left: the dungeon, greedy route in coral (31 lost) vs the gold values swept back from the emerald exit and the
    best route (18), with a glowing gold arc running backwards from the exit. Right: title, hook, two short lines."""

    def construct(self):
        self.camera.background_color = BG
        self.add(dot_grid())
        g = DGrid(G, s=0.95, center=P(-3.6, -0.15))
        for (i, j) in g.cells:
            g.costs[i, j].scale(0.45).move_to(g.corner_point(i, j)).set_opacity(0.6)
            g.value_label(i, j)
        for p in GREEDY:
            g.cells[p].set_fill(CORAL, opacity=0.18)
        best = VGroup(*[glow(g.cells[p].copy().set_fill(GOLD, opacity=0.22).set_stroke(GOLD, width=3), GOLD)
                        for p in BEST])
        ex = glow(g.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=4), EMER)
        off = 0.7
        a0 = P(g.pos(4, 4)[0], g.border.get_bottom()[1] - off + 0.2)
        cn = P(g.border.get_left()[0] - off + 0.2, g.border.get_bottom()[1] - off + 0.2)
        a1 = P(g.border.get_left()[0] - off + 0.2, g.pos(0, 0)[1])
        r = 0.6
        path = VMobject(stroke_color=GOLD, stroke_width=4)
        path.set_points_as_corners([a0, cn + RIGHT * r])
        path.append_vectorized_mobject(ArcBetweenPoints(cn + RIGHT * r, cn + UP * r, angle=-PI / 2))
        path.add_points_as_corners([a1])
        arc = glow(path, GOLD)
        tip = Triangle(color=GOLD, fill_opacity=1, stroke_width=0).scale(0.13).rotate(0).move_to(a1 + UP * 0.08)
        self.add(g.all(), best, ex, arc, tip)
        self.add(*g.costs.values(), *g.vals.values())
        lab = VGroup(VGroup(caps("greedy", 14, CORAL, spacing=0), MathTex("-31", font_size=56, color=CORAL))
                     .arrange(DOWN, buff=0.08),
                     VGroup(caps("backwards", 14, GOLD, spacing=0), MathTex("-18", font_size=72, color=GOLD))
                     .arrange(DOWN, buff=0.08)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(P(-0.35, 0.2))
        title = VGroup(Text("Bellman’s", font=SERIF, font_size=88, color=FG, weight=BOLD),
                       Text("Backwards", font=SERIF, font_size=88, color=GOLD, weight=BOLD),
                       Text("Plan", font=SERIF, font_size=88, color=FG, weight=BOLD)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        hook = caps("start at the exit", 20, EMER)
        sub = caps("the idea behind today's AI", 16, VIOLET)
        blk = VGroup(title, hook, sub).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.4)).move_to(P(4.1, 0.1))
        self.add(lab, blk)


SHORT_PAUSE_AFTER = [("Then it walks into a nest", H), ("The best route loses only eighteen", H),
                     ("He started at the exit.", H)]


class BellmanShort(ShortScene):
    """Dark-mode vertical Short (no burnt-in subtitles, matching the video).
    Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I074_bellman_optimality.py BellmanShort"""

    def vo(self, text):
        """NIGHTLY.md 4b: a 0.75 s beat after every line (longer where listed), counting animations since."""
        self.vo_wait()
        prev = getattr(self, "_prev_line", None)
        if prev is not None:
            want = next((v for p, v in SHORT_PAUSE_AFTER if prev.startswith(p)), B)
            short = want - (self.renderer.time - self._prev_clip_end)
            if short > 0.03:
                self.wait(short)
        super().vo(text)
        self._prev_line = text
        self._prev_clip_end = getattr(self, "_vo_end", self.renderer.time) - self.VO_GAP

    def construct(self):
        self.camera.background_color = BG
        self.add(dot_grid(w=4.6, h=8.2, step=0.3))
        done = self.vo_wait

        def rest():
            return max(0.3, self._vo_end - self.renderer.time)

        sil = line_silhouette(0.7).move_to(P(0, 1.3))
        top = VGroup(caps("Richard Bellman", 14, FG), caps("RAND · 1950", 11, ACT)).arrange(DOWN, buff=0.1) \
            .move_to(P(0, 3.1))
        self.vo("In 1950, Richard Bellman needed a name for his mathematics that his bosses would accept.")
        self.play(FadeIn(top), Create(sil), run_time=1.4)
        self.play(sil.animate.scale(1.05), run_time=max(0.5, rest() - 0.2), rate_func=there_and_back)
        done()
        dp = VGroup(caps("dynamic", 26, GOLD), caps("programming", 22, ACT)).arrange(DOWN, buff=0.15) \
            .move_to(P(0, 1.3))
        self.vo("He called it dynamic programming. The idea behind it fits inside a game.")
        self.play(ReplacementTransform(sil, dp), run_time=1.2)
        self.play(Indicate(dp[0], color=GOLD), run_time=max(0.5, rest() - 0.2))
        done()
        g = DGrid(G, s=0.68, center=P(0, 0.6))
        ex = glow(g.cells[4, 4].copy().set_fill(opacity=0).set_stroke(EMER, width=3), EMER)
        self.vo("A dungeon of twenty-five rooms. Each one costs you health. The doors only open right, or down.")
        self.play(FadeOut(dp), FadeIn(g.cells_group(), lag_ratio=0.03), FadeIn(g.border), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(t, scale=1.4) for t in g.costs.values()], lag_ratio=0.04), FadeIn(ex),
                  run_time=max(1.0, rest() - 0.2))
        done()
        walker = glow_dot(g.pos(0, 0), CORAL, r=0.09).set_z_index(8)
        trail = VGroup(g.shade([GREEDY[0]], CORAL, 0.25))
        cnt = MathTex("-3", font_size=60, color=CORAL).move_to(P(0, 3.0))
        self.vo("The greedy plan picks the cheapest next room every time. It starts beautifully.")
        self.play(FadeOut(top), FadeIn(walker, scale=2), FadeIn(trail), FadeIn(cnt), run_time=0.7)
        tot = int(G[GREEDY[0]])
        for k in range(1, 4):
            c = g.shade([GREEDY[k]], CORAL, 0.25)
            trail.add(c)
            tot += int(G[GREEDY[k]])
            self.play(walker.animate.move_to(g.pos(*GREEDY[k])), FadeIn(c),
                      Transform(cnt, MathTex(f"-{tot}", font_size=60, color=CORAL).move_to(cnt)), run_time=0.75)
        done()
        self.vo("Then it walks into a nest of monsters. Thirty-one health, gone.")
        for k in range(4, len(GREEDY)):
            c = g.shade([GREEDY[k]], CORAL, 0.25)
            trail.add(c)
            tot += int(G[GREEDY[k]])
            self.play(walker.animate.move_to(g.pos(*GREEDY[k])), FadeIn(c),
                      Transform(cnt, MathTex(f"-{tot}", font_size=60, color=CORAL).move_to(cnt)),
                      Flash(g.pos(*GREEDY[k]), color=CORAL, flash_radius=0.25), run_time=0.45)
        done()
        best = VGroup(*[g.cells[p].copy().set_fill(GOLD, opacity=0.22).set_stroke(GOLD, width=3).set_z_index(2)
                        for p in BEST])
        b18 = MathTex("-18", font_size=60, color=GOLD).move_to(P(0, 3.0))
        self.vo("The best route loses only eighteen. Bellman found it without trying a single route.")
        self.play(FadeOut(walker), trail.animate.set_fill(opacity=0.08), cnt.animate.scale(0.6).set_opacity(0.5)
                  .move_to(P(-1.2, 3.0)), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c) for c in best], lag_ratio=0.4), FadeIn(b18), run_time=max(1.0, rest() - 0.2))
        done()
        back = glow(Arrow(g.pos(4, 4), g.pos(2.2, 2.2), buff=0.2, color=GOLD, stroke_width=4,
                          max_tip_length_to_length_ratio=0.2), GOLD).set_z_index(9)
        hint = caps("start at the exit", 16, EMER).move_to(P(0, -1.6))
        self.vo("He started at the exit. But why does that work?")
        self.play(Indicate(ex, color=EMER, scale_factor=1.0), FadeIn(hint), run_time=0.9)
        self.play(GrowArrow(back[-1]), FadeIn(back[:-1]), run_time=max(0.6, rest() - 0.2))
        done()
        full = VGroup(caps("full story on the channel", 11, FAINT),
                      Text("Bellman’s Backwards Plan", font=SERIF, font_size=24, color=GOLD)).arrange(DOWN, buff=0.1) \
            .move_to(P(0, -1.6))
        self.vo("The full story is on the channel.")
        self.play(FadeOut(hint), FadeIn(full, shift=UP * 0.1), run_time=0.8)
        done()
        chan = caps("Ideas, Figured Out", 16, FG).move_to(P(0, -2.25))
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
