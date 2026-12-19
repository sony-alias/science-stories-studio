"""I013 Theseus, the Mouse That Learned a Maze, v3: THE SHIPPED RELEASE (v2 dark-mode engine, kit/dark_mode.py).

Version history (all kept in the repository as read-only references; see episodes/I013_release.md):
  v1  episodes/I013_theseus_mouse.py      nightly draft, 2026-12-19
  v2  episodes/I013_theseus_mouse_v2.py   owner's first review: equal billing, legible relays, no black dips, the
                                          3 x 3 overwrite beat
  v3  this file                           owner's second review: cadence and pronunciation fixes, the explore /
                                          exploit link with on-screen callouts, a calm subscribe line and a 13 s
                                          end-screen tail, no ghosting at the hand-trick / memory change
Script: episodes/I013_v3_script.md

Story after Jimmy Soni and Rob Goodman, A Mind at Play (2017). Facts checked against Shannon's own transcript,
"Presentation of a Maze-Solving Machine" (Transactions of the Eighth Conference on Cybernetics, 1951), Time
("Mouse with a Memory", 19 May 1952), MIT Technology Review ("Mighty Mouse", 2018), the MIT Museum's catalogue
entry and IEEE Spectrum on the Micromouse contest. Script and sources: episodes/I013_v3_script.md (sources unchanged from episodes/I013_script.md)

The 5 x 5 maze is OUR reconstruction (not the layout in Shannon's film), labelled on screen. The mouse on screen runs
Shannon's rules exactly as his 1951 transcript states them (store the last exit of each square; on entering, turn
that exit a quarter turn counterclockwise, skipping the way back on that first turn; on a wall, back to the centre
and turn again; after the goal, take the stored exit first). Every number said about the maze is computed below and
checked with asserts. The relays' starting state (all arrows north) is our assumption, also labelled.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I013_theseus_mouse_v3.py TheseusMouse
Then:    scripts/finish_video.sh --music default --music-lufs -46 \
           media/videos/I013_theseus_mouse_v3/1080p30/TheseusMouse.mp4 out/I013_theseus_mouse_v3.mp4
(The Short and thumbnails are unchanged from v1 and are not re-rendered from this file.)
"""
import os
import random
import sys
from collections import deque

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    "Claude Shannon": "klˈɔːd ʃˈænən",
    "Shannon's": "ʃˈænənz",
    "Shannon": "ʃˈænən",
    "Theseus": "θˈiːsiəs",
    "IEEE Spectrum": "I triple E Spectrum",
    "IEEE": "I triple E",
    "MIT": "ˌɛmˌaɪtˈiː",
    "AT&T": "ˌeɪtˌiːəntˈiː",
    "MIT Museum's": "ˌɛmˌaɪtˈiː mjuːzˈiːəmz",
    "MIT Technology Review": "ˌɛmˌaɪtˈiː tɛknˈɑːlədʒi ɹɪvjˈuː",
    "AT&T Labs": "ˌeɪtˌiːəntˈiː lˈæbz",
    "AI": "ˌeɪˈaɪ",
    "Micromouse": "mˈaɪkɹoʊmˌaʊs",
    "counterclockwise": "kˌaʊntɚklˈɑːkwaɪz",
    # owner's v2 review: 'mistakes' came out as 'mastakes'; a secondary stress keeps the first vowel a clear 'i'
    "mistakes": "mˌɪstˈeɪks",
    "the arrows have to lead there": "ðɪ ˈæɹoʊz hˈæv tə lˈiːd ðˈɛɹ",
    "and it leads you": "ænd ɪt lˈiːdz juː",
    "where it leads": "wˈɛɹ ɪt lˈiːdz",
    "lead anywhere useful": "lˈiːd ˈɛniwɛɹ jˈuːsfəl",
    # audio_qa.py gate: names whose phonemes were checked and are right as the voice says them
    "Bell Labs": "Bell Labs", "Betty": "Betty", "Greek": "Greek", "Crete": "Crete", "New York": "New York",
    "March": "March", "Labs": "Labs",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.

# ---------------------------------------------------------------- the maze and Shannon's rules (exact)
N_, E_, S_, W_ = 0, 1, 2, 3
DX = {N_: (0, -1), E_: (1, 0), S_: (0, 1), W_: (-1, 0)}     # (column, row), rows counted downwards
ANG = {E_: 0.0, N_: PI / 2, W_: PI, S_: -PI / 2}


def rot(d):
    """A quarter turn counterclockwise (N -> W -> S -> E): Shannon's choices 'progress around counterclockwise'."""
    return (d + 3) % 4


def wkey(cell, d):
    c, r = cell
    if d in (E_, S_):
        return (cell, d)
    dc, dr = DX[d]
    return ((c + dc, r + dr), (d + 2) % 4)


def blocked(walls, n, cell, d):
    c, r = cell
    dc, dr = DX[d]
    if not (0 <= c + dc < n and 0 <= r + dr < n):
        return True
    return wkey(cell, d) in walls


def step(cell, d):
    return (cell[0] + DX[d][0], cell[1] + DX[d][1])


def make_maze(n, seed):
    """A random perfect maze (depth-first), as a set of internal wall keys ((c, r), E or S)."""
    rnd = random.Random(seed)
    walls = {((c, r), d) for c in range(n) for r in range(n) for d in (E_, S_)
             if (c + DX[d][0] < n and r + DX[d][1] < n)}
    seen, st = {(0, 0)}, [(0, 0)]
    while st:
        c, r = st[-1]
        nb = [(d, step((c, r), d)) for d in range(4) if 0 <= c + DX[d][0] < n and 0 <= r + DX[d][1] < n
              and step((c, r), d) not in seen]
        if not nb:
            st.pop()
            continue
        d, nx = rnd.choice(nb)
        walls.discard(wkey((c, r), d))
        seen.add(nx)
        st.append(nx)
    return walls, rnd


def explore(walls, n, start, goal, D=None, limit=500):
    """Shannon's exploration strategy. Returns (events, D, last-departure times, reached)."""
    D = dict(D) if D else {(c, r): N_ for c in range(n) for r in range(n)}   # our assumption: all arrows north
    s, came, ev, t, last = start, None, [], 0, {}
    while s != goal and t < limit:
        cand = rot(D[s])
        if came is not None and cand == (came + 2) % 4:   # first turn skips the way back
            cand = rot(cand)
        while blocked(walls, n, s, cand):
            ev.append(("bump", s, cand))
            cand = rot(cand)
        D[s] = cand
        last[s] = t
        t += 1
        ev.append(("move", s, cand))
        s, came = step(s, cand), cand
    return ev, D, last, s == goal


def goal_run(walls, n, start, goal, D):
    """Shannon's goal strategy: the stored exit first."""
    s, ev, seen = start, [], set()
    while s != goal:
        if s in seen:
            return ev, False
        seen.add(s)
        cand = D[s]
        while blocked(walls, n, s, cand):
            ev.append(("bump", s, cand))
            cand = rot(cand)
        ev.append(("move", s, cand))
        s = step(s, cand)
    return ev, True


def wall_follow(walls, n, start, heading, goal, limit=400):
    """Right hand on the wall. Returns (cells visited, reached goal); stops when a state repeats (a loop)."""
    s, h, path, states = start, heading, [start], set()
    for _ in range(limit):
        if s == goal:
            return path, True
        if (s, h) in states:
            return path, False
        states.add((s, h))
        for d in ((h + 1) % 4, h, (h + 3) % 4, (h + 2) % 4):
            if not blocked(walls, n, s, d):
                h, s = d, step(s, d)
                path.append(s)
                break
    return path, False


def bfs(walls, n, src):
    dist, q = {src: 0}, deque([src])
    while q:
        s = q.popleft()
        for d in range(4):
            if not blocked(walls, n, s, d):
                t = step(s, d)
                if t not in dist:
                    dist[t] = dist[s] + 1
                    q.append(t)
    return dist


def wall_segments(walls, n):
    """Every wall (internal and boundary) as a lattice segment ((x0, y0), (x1, y1)), with its key or None."""
    segs = []
    for (c, r), d in walls:
        segs.append((((c + 1, r), (c + 1, r + 1)) if d == E_ else ((c, r + 1), (c + 1, r + 1)), ((c, r), d)))
    for i in range(n):
        segs += [(((i, 0), (i + 1, 0)), None), (((i, n), (i + 1, n)), None),
                 (((0, i), (0, i + 1)), None), (((n, i), (n, i + 1)), None)]
    return segs


def outer_connected(walls, n):
    """Keys of the internal walls joined (through other walls) to the outer wall: what a hand on the wall can reach."""
    segs = wall_segments(walls, n)
    adj = {}
    for (a, b), k in segs:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    seen, q = {(0, 0)}, deque([(0, 0)])
    while q:
        p = q.popleft()
        for t in adj.get(p, []):
            if t not in seen:
                seen.add(t)
                q.append(t)
    return {k for (a, b), k in segs if k is not None and a in seen}


# the big maze: seed 689 with two extra walls knocked out (so it has a loop and an island round the goal)
BIG_N, START, GOAL = 5, (0, 4), (2, 2)
BIG, _ = make_maze(BIG_N, 689)
_rnd = random.Random(689 * 7 + 1)
for _ in range(2):
    BIG.discard(_rnd.choice(sorted(BIG)))
EV1, D1, LAST1, OK1 = explore(BIG, BIG_N, START, GOAL)
EV2, OK2 = goal_run(BIG, BIG_N, START, GOAL, D1)
MOVES1 = sum(e[0] == "move" for e in EV1)
BUMPS1 = sum(e[0] == "bump" for e in EV1)
MOVES2 = sum(e[0] == "move" for e in EV2)
WF_PATH, WF_OK = wall_follow(BIG, BIG_N, START, E_, GOAL)
OUTER = outer_connected(BIG, BIG_N)
ISLAND = {k for k in BIG if k not in OUTER}
GOAL_WALLS = {wkey(GOAL, d) for d in range(4) if not (blocked(BIG, BIG_N, GOAL, d) is False)} & BIG
assert OK1 and OK2 and not WF_OK
assert (MOVES1, BUMPS1, MOVES2) == (26, 22, 8)            # said in narration: twenty-six, twenty-two, eight
assert MOVES2 == bfs(BIG, BIG_N, START)[GOAL]              # the second run is also the shortest route here
assert GOAL not in WF_PATH and GOAL_WALLS and GOAL_WALLS <= ISLAND   # the hand never reaches the goal's walls
assert all(BUMPS2 == 0 for BUMPS2 in [sum(e[0] == "bump" for e in EV2)])
# the proof: following the stored exit always lands on a square left later (or the goal)
for cell, t in LAST1.items():
    nxt = step(cell, D1[cell])
    assert nxt == GOAL or LAST1[nxt] > t

# a start the mouse has never visited: explore until a familiar square, then the stored arrows
def explore_until_known(walls, n, start, D, known, goal):
    D = dict(D)
    s, came, ev = start, None, []
    while s not in known and s != goal:
        cand = rot(D[s])
        if came is not None and cand == (came + 2) % 4:
            cand = rot(cand)
        while blocked(walls, n, s, cand):
            ev.append(("bump", s, cand))
            cand = rot(cand)
        D[s] = cand
        ev.append(("move", s, cand))
        s, came = step(s, cand), cand
    return ev, D, s


NEW_START = (4, 0)
assert NEW_START not in LAST1
EV3a, D3, KNOWN_HIT = explore_until_known(BIG, BIG_N, NEW_START, D1, set(LAST1), GOAL)
EV3b, OK3 = goal_run(BIG, BIG_N, KNOWN_HIT, GOAL, D3)
assert OK3 and KNOWN_HIT in LAST1 and not any(e[0] == "bump" for e in EV3b)


# the tiny 3 x 3 warm-up maze
TINY_N, TSTART, TGOAL = 3, (0, 2), (2, 0)
TINY = {((0, 0), S_), ((1, 0), E_), ((1, 1), E_), ((1, 1), S_)}
TEV, TD, TLAST, TOK = explore(TINY, TINY_N, TSTART, TGOAL)
TEV2, TOK2 = goal_run(TINY, TINY_N, TSTART, TGOAL, TD)
assert TOK and TOK2
assert TEV[:3] == [("bump", (0, 2), W_), ("bump", (0, 2), S_), ("move", (0, 2), E_)]
assert TEV[3] == ("bump", (1, 2), S_)   # entering from the west: north turns to west = the way back, skipped

# the vicious circle (illustration of Shannon's 1951 demonstration): four squares whose arrows point round a ring
RING_N = 4
RING_WALLS = {((0, 0), E_), ((0, 1), E_), ((0, 1), S_), ((1, 1), S_), ((2, 1), S_), ((2, 0), E_), ((3, 1), S_),
              ((0, 2), E_), ((1, 2), E_), ((2, 2), E_)}
RING = [(1, 0), (2, 0), (2, 1), (1, 1)]
RING_D = {(1, 0): E_, (2, 0): S_, (2, 1): W_, (1, 1): N_}
RING_GOAL = (3, 1)
assert not blocked(RING_WALLS, RING_N, (2, 1), E_)          # the way out is open, but the arrow points elsewhere
_rd = {(c, r): N_ for c in range(RING_N) for r in range(RING_N)}
_rd.update(RING_D)
REV, _, _, ROK = explore(RING_WALLS, RING_N, (1, 0), RING_GOAL, D=_rd)
assert ROK
assert 6 * 4 == 24                                            # 'about six times round' = the twenty-fourth count

# the Micromouse maze: 16 x 16 with a 2 x 2 goal room in the middle
MM_N = 16
MM, _ = make_maze(MM_N, 1977)
for c, r, d in ((7, 7, E_), (7, 8, E_), (7, 7, S_), (8, 7, S_)):
    MM.discard(((c, r), d))
MM_DIST = bfs(MM, MM_N, (7, 7))


# ---------------------------------------------------------------- drawing
def P(x, y):
    return np.array([x, y, 0.0])


def blueprint_wall(a, b, color=STRUCT_ACTIVE, w=0.085):
    """A partition as a slate strip with a thin cyan outline (engineering blueprint style)."""
    a, b = np.array(a), np.array(b)
    length = np.linalg.norm(b - a) + w
    r = Rectangle(width=length, height=w, fill_color=STRUCT_DIM, fill_opacity=1, stroke_color=color,
                  stroke_width=1.3)
    if abs(b[0] - a[0]) < 1e-6:
        r.rotate(PI / 2)
    return r.move_to((a + b) / 2)


def mouse_mob(scale=1.0):
    """Theseus as a blueprint: wooden body (slate), copper-wire whiskers, facing east."""
    body = Ellipse(width=0.46, height=0.30, fill_color=STRUCT_DIM, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                   stroke_width=1.6)
    nose = Dot(body.get_right() + LEFT * 0.02, radius=0.03, color=FG)
    ears = VGroup(*[Circle(radius=0.06, fill_color=STRUCT_DIM, fill_opacity=1, stroke_color=STRUCT_ACTIVE,
                           stroke_width=1.2).move_to(body.get_center() + P(0.08, s * 0.13)) for s in (1, -1)])
    wh = VGroup(*[Line(body.get_right() + LEFT * 0.05, body.get_right() + P(0.16, s * 0.1), color=GOLD,
                       stroke_width=1.2, stroke_opacity=0.8) for s in (1, -1)])
    tail = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.4).set_points_smoothly(
        [body.get_left() + P(0.02, 0), body.get_left() + P(-0.12, 0.06), body.get_left() + P(-0.22, -0.02)])
    m = VGroup(tail, ears, body, nose, wh).scale(scale)
    m.heading = E_
    return m.set_z_index(6)


def arrow_glyph(center, d, s, color=STRUCT_DIM, width=2.6):
    v = P(*DX[d]) * np.array([1, -1, 0])
    a = Arrow(center - v * s * 0.26, center + v * s * 0.26, buff=0, color=color, stroke_width=width,
              max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=12)
    return a.set_z_index(2)


def goal_pin(center, s):
    ring = Circle(radius=s * 0.26, color=EMERALD, stroke_width=3)
    core = Dot(center, radius=s * 0.08, color=EMERALD)
    return glow(VGroup(ring.move_to(center), core), EMERALD).set_z_index(3)


class MazeView(VGroup):
    """A maze drawn on the dark floor. Cells, partitions, a memory arrow per square, an optional goal pin."""

    def __init__(self, walls, n, s=1.0, center=ORIGIN, goal=None, arrows=True, island_color=None):
        super().__init__()
        self.walls, self.n, self.s = walls, n, s
        o = np.array(center) + P(-n * s / 2, n * s / 2)
        self.floor = VGroup(*[Square(s, stroke_color=STRUCT_DIM, stroke_width=0.8, fill_color=DARK_BG,
                                     fill_opacity=1).move_to(o + P((c + 0.5) * s, -(r + 0.5) * s))
                              for r in range(n) for c in range(n)])
        self.wall_mobs = {}
        parts = VGroup()
        for (a, b), k in wall_segments(walls, n):
            m = blueprint_wall(self.lp(a), self.lp(b), w=0.085 * min(1.0, s / 0.75))
            parts.add(m)
            self.wall_mobs[(a, b)] = m
            if k is not None:
                self.wall_mobs[k] = m
        self.parts = parts.set_z_index(4)
        self.add(self.floor, self.parts)
        self.arrows = {}
        if arrows:
            self.arrow_grp = VGroup()
            for r in range(n):
                for c in range(n):
                    a = arrow_glyph(self.c((c, r)), N_, s)
                    self.arrows[(c, r)] = a
                    self.arrow_grp.add(a)
            self.add(self.arrow_grp)
        self.goal = None
        if goal is not None:
            self.goal = goal_pin(self.c(goal), s)
            self.add(self.goal)

    def _geom(self):
        # live geometry, so the maze can be moved or scaled after it is built
        sq = self.floor[0]
        return sq.get_corner(UL), sq.width

    def lp(self, p):
        o, s = self._geom()
        return o + P(p[0] * s, -p[1] * s)

    def c(self, cell):
        o, s = self._geom()
        return o + P((cell[0] + 0.5) * s, -(cell[1] + 0.5) * s)

    def edge_line(self, cell, d):
        v = P(*DX[d]) * np.array([1, -1, 0])
        s = self._geom()[1]
        mid = self.c(cell) + v * s / 2
        perp = np.array([-v[1], v[0], 0])
        return Line(mid - perp * s * 0.45, mid + perp * s * 0.45, color=CORAL, stroke_width=5)


class TheseusBase:
    """Shared motion helpers for the episode and the Short."""

    def turn_to(self, m, d, rt=0.08):
        delta = ANG[d] - ANG[m.heading]
        delta = (delta + PI) % TAU - PI
        m.heading = d
        if abs(delta) > 1e-3:
            self.play(Rotate(m, delta, about_point=m[2].get_center()), run_time=rt)

    def run_events(self, view, m, events, t=0.22, counters=None, color=STRUCT_ACTIVE, arrows=True, trail=None):
        """Play Shannon-rule events: bumps flash the wall coral and bounce the mouse; moves update the square's arrow."""
        for kind, cell, d in events:
            self.turn_to(m, d, rt=t * 0.35)
            v = P(*DX[d]) * np.array([1, -1, 0]) * view._geom()[1]
            if kind == "bump":
                fl = glow(view.edge_line(cell, d), CORAL).set_z_index(5)
                if counters and "bump" in counters:
                    counters["bump"].set_value(counters["bump"].get_value() + 1)
                self.add(fl)
                self.play(m.animate(rate_func=there_and_back).shift(v * 0.28), fl.animate.set_opacity(0),
                          run_time=t)
                self.remove(fl)
            else:
                anims = [m.animate.shift(v)]
                if arrows and cell in view.arrows:
                    new = arrow_glyph(view.c(cell), d, view._geom()[1], color=color)
                    anims.append(Transform(view.arrows[cell], new))
                if trail is not None:
                    seg = Line(view.c(cell), view.c(cell) + v, color=trail, stroke_width=3, stroke_opacity=0.55)
                    anims.append(Create(seg))
                if counters and "move" in counters:
                    counters["move"].set_value(counters["move"].get_value() + 1)
                self.play(*anims, run_time=t)


def counter(label, color=FG, size=30):
    num = Integer(0, color=color, font_size=size + 8)
    lab = caps(label, 13, FAINT)
    return VGroup(num, lab).arrange(DOWN, buff=0.08), num


def relay_mob(on=False, s=1.0):
    """A relay: a coil (slate, cyan outline), a switch arm and a contact. On: the coil is energised (cyan fill), the
    arm is pulled flat onto the contact and both turn emerald. Off: the arm is lifted clear of a dim contact."""
    coil = Rectangle(width=0.28, height=0.16, fill_color=STRUCT_ACTIVE if on else STRUCT_DIM,
                     fill_opacity=0.55 if on else 1, stroke_color=STRUCT_ACTIVE, stroke_width=1.1)
    wind = VGroup(*[Line(coil.get_top() + P(x, 0), coil.get_bottom() + P(x, 0), color=STRUCT_ACTIVE,
                         stroke_width=0.6, stroke_opacity=0.6) for x in (-0.08, 0, 0.08)])
    pivot = coil.get_top() + P(-0.14, 0.08)
    arm = Line(pivot, pivot + (P(0.28, 0) if on else P(0.25, 0.13)), color=EMERALD if on else FG,
               stroke_width=1.8 if on else 1.4)
    contact = Dot(pivot + P(0.3, 0), radius=0.03, color=EMERALD if on else STRUCT_DIM)
    return VGroup(coil, wind, arm, contact).scale(s)


# ---------------------------------------------------------------- the episode
class TheseusMouse(TheseusBase, DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Mouse", "The Hand Trick", "Memory", "The Way Home", "Neurosis", "Today"]

    # NIGHTLY.md 4b: silence before each line (seconds from the previous clip's end, animations in between count).
    # The 0.7 s breath alone gives about 156 WPM paced; a longer default hold lets each picture land and brings the
    # paced rate into 135-145. Lines that run straight on from the one before keep the plain breath.
    LONG_GAP = 1.9
    DATE_GAP = 2.4     # a breather after a line that carries a year (1948, 1950, 1951 ...), so the date lands
    FLOW = ("It bumps, backs up", "Then it turns", "Now let it run", "The brain is made")

    def say(self, text, gap=None):
        import re
        if gap is None:
            if getattr(self, "_last_had_year", False):
                gap = self.DATE_GAP
            elif text.startswith(self.FLOW):
                gap = self.BREATH
            else:
                gap = self.LONG_GAP
        self._last_had_year = bool(re.search(r"\b(19|20)\d\d\b", text))
        super().say(text, gap=gap)

    def construct(self):
        self.dark_setup()
        self.open_mouse()
        self.hand_trick()
        self.memory()
        self.way_home()
        self.neurosis()
        self.today()

    # 1 ----------------------------------------------------------------
    def open_mouse(self):
        self.chapter(0)
        mz = MazeView(BIG, BIG_N, s=1.0, center=P(2.6, 0.25), goal=GOAL)
        for a in mz.arrows.values():
            a.set_opacity(0)
        recon = tag("our reconstruction of a 25-square maze, not the film's layout", 12).next_to(mz, DOWN, buff=0.18)
        yr = VGroup(caps("Bell Labs", 16, FG), MathTex(r"1952", font_size=34, color=FG)).arrange(DOWN, buff=0.12) \
            .move_to(P(-4.3, 1.6))
        m = mouse_mob().move_to(mz.c(START))
        self.say("In 1952, Bell Labs made a short film about a mouse. It's put down in a maze it has never seen, "
                 "and it starts bumping into walls.")
        self.play(FadeIn(mz.floor), Create(mz.parts, lag_ratio=0.02), FadeIn(yr, shift=UP * 0.1), run_time=1.6)
        self.play(FadeIn(m), FadeIn(mz.goal), FadeIn(recon), run_time=0.6)
        bumps, bnum = counter("bumps", CORAL)
        moves, mnum = counter("moves", FG)
        cnt = VGroup(moves, bumps).arrange(RIGHT, buff=0.6).move_to(P(-4.3, -0.4))
        self.play(FadeIn(cnt), run_time=0.4)
        self.run_events(mz, m, EV1[:20], t=0.2, counters={"move": mnum, "bump": bnum}, arrows=False)
        self.say("It bumps, backs up, turns, and tries again. And eventually, it finds the goal.")
        self.run_events(mz, m, EV1[20:], t=0.2, counters={"move": mnum, "bump": bnum}, arrows=False)
        self.play(Flash(mz.c(GOAL), color=EMERALD, line_length=0.25, num_lines=12), run_time=0.6)
        self.beat()

        self.say("Then it's put back where it started. And this time, it runs straight to the goal, "
                 "without a single wrong turn.")
        mnum.set_value(0)
        bnum.set_value(0)
        self.play(m.animate.move_to(mz.c(START)), run_time=0.8)
        self.turn_to(m, E_, rt=0.2)
        path = VMobject(stroke_color=EMERALD, stroke_width=4).set_points_as_corners(
            [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2])
        self.run_events(mz, m, EV2, t=0.38, counters={"move": mnum}, arrows=False)
        path = glow(path, EMERALD)
        self.play(Create(path), run_time=0.8)
        self.beat()

        # the mouse up close
        self.say("That would be impressive for a real mouse. But this one is made of wood, with a magnet inside, "
                 "and whiskers of copper wire.")
        big = mouse_mob(scale=4.6).move_to(P(-3.7, 0.2))
        big.heading = E_
        lab_w = caps("wood", 14, FG).next_to(big, UP, buff=0.3).shift(LEFT * 0.6)
        mag = Rectangle(width=0.9, height=0.25, fill_color=CORAL, fill_opacity=0.25, stroke_color=CORAL,
                        stroke_width=1.5).move_to(big[2].get_center())
        lab_m = caps("bar magnet", 13, CORAL).next_to(big, DOWN, buff=0.3)
        lab_c = caps("copper whiskers", 13, GOLD).next_to(big[4], UP, buff=0.55).shift(RIGHT * 0.6)
        self.play(FadeOut(VGroup(cnt, yr)), FadeOut(path), VGroup(mz.floor, mz.parts, mz.goal, m, recon).animate.set_opacity(0.3),
                  TransformFromCopy(m, big), run_time=1.0)
        self.play(FadeIn(lab_w), Create(mag), FadeIn(lab_m), run_time=0.8)
        self.fill(FadeIn(lab_c), Indicate(big[4], color=GOLD, scale_factor=1.15))

        self.say("Its brain isn't in its head at all. Instead, it sits under the floor.")
        self.play(FadeOut(VGroup(big, lab_w, mag, lab_m, lab_c)),
                  VGroup(mz.floor, mz.parts, mz.goal, m, recon).animate.set_opacity(1), run_time=0.6)
        self.play(FadeOut(recon), VGroup(mz, m).animate.scale(0.5).move_to(P(4.6, 2.0)), run_time=0.9)
        rnd = random.Random(13)
        bank_on = [rnd.random() < 0.4 for _ in range(75)]
        relays = VGroup(*[relay_mob(on=o, s=1.05) for o in bank_on]) \
            .arrange_in_grid(5, 15, buff=(0.12, 0.22)).move_to(P(2.55, -1.05))
        floor_line = Line(relays.get_corner(UL) + P(-0.2, 0.3), relays.get_corner(UR) + P(0.2, 0.3),
                          color=STRUCT_DIM, stroke_width=2)
        under = caps("about 75 relays, under the floor", 15, FG).next_to(relays, DOWN, buff=0.25)
        self.fill(Create(floor_line), LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in relays], lag_ratio=0.012),
                  FadeIn(under))

        # one relay, big enough to read on a phone
        hero = relay_mob(False, 4.2).move_to(P(-4.0, -0.4))
        lab_coil = caps("electromagnet", 14, STRUCT_ACTIVE).next_to(hero, DOWN, buff=0.3)
        lab_sw = caps("switch", 14, FG).next_to(hero, UP, buff=0.3)
        self.say("The brain is made of about seventy-five relays. Each relay is a switch that an electromagnet flips.")
        self.play(TransformFromCopy(relays[0], hero), run_time=0.8)
        self.play(FadeIn(lab_coil), FadeIn(lab_sw), run_time=0.5)
        self.cue("The brain is made of about seventy-five relays.")
        for on in (True, False, True):
            new_bank = [relay_mob(on=not o if rnd.random() < 0.25 else o, s=1.05).move_to(r)
                        for o, r in zip(bank_on, relays)]
            self.play(Transform(hero, relay_mob(on, 4.2).move_to(hero)),
                      *[Transform(r, nb) for r, nb in zip(relays, new_bank)], run_time=0.45)
            self.wait(0.35)
        self.vo_wait()
        self.wait(0.4)

        self.say("Those switches can't see, and they can't think.")
        self.fill(Indicate(relays, color=STRUCT_ACTIVE, scale_factor=1.03), hero.animate.set_opacity(0.6))
        self.wait(0.35)
        self.say("So how, exactly, could a pile of switches learn its way through a maze?")
        self.fill(Circumscribe(relays, color=GOLD, buff=0.12))
        self.beat()

        # Shannon and Betty, equal billing: same size, same stroke, same colour, side by side; no gap to black
        silC = dark_silhouette(0.85)
        silB = dark_silhouette(0.85, profile=[(-x, y) for x, y in wof.PROFILE])
        silB.set_height(silC.height)
        silC.move_to(P(-5.05, 0.55))
        silB.move_to(P(-1.85, 0.55))
        nameC = caps("Claude Shannon", 15, FG).next_to(silC, DOWN, buff=0.25)
        nameB = caps("Betty Shannon", 15, FG).next_to(silB, DOWN, buff=0.25)
        nameB.match_y(nameC)
        paper = VGroup(caps("A Mathematical Theory of Communication", 14, STRUCT_ACTIVE),
                       MathTex(r"1948", font_size=34, color=STRUCT_ACTIVE)).arrange(DOWN, buff=0.15) \
            .move_to(P(3.2, 0.6))
        box = SurroundingRectangle(paper, color=STRUCT_DIM, buff=0.3, stroke_width=1.2)
        self.play(FadeOut(VGroup(relays, floor_line, under, hero, lab_coil, lab_sw, mz, m)),
                  Create(silC), FadeIn(nameC, shift=UP * 0.1), run_time=1.3)
        self.say("The man who built it was Claude Shannon. In 1948, he'd written the paper that founded "
                 "information theory.")
        self.play(Indicate(nameC, color=STRUCT_ACTIVE, scale_factor=1.05), run_time=0.8)
        self.fill(FadeIn(paper, shift=UP * 0.1), Create(box))
        self.wait(0.6)

        self.say("In 1950 he built this maze at home, with help from his wife, Betty. She was a mathematician at "
                 "Bell Labs too.")
        mz2 = MazeView(BIG, BIG_N, s=0.6, center=P(3.2, -0.35), goal=GOAL, arrows=False)
        yr50 = MathTex(r"1950", font_size=34, color=FG).next_to(mz2, UP, buff=0.3)
        self.play(ReplacementTransform(VGroup(paper, box), mz2), FadeIn(yr50, shift=DOWN * 0.1), run_time=1.1)
        self.cue("In 1950 he built this maze at home, with help from his wife, Betty.")
        self.fill(Create(silB), FadeIn(nameB, shift=UP * 0.1))
        self.wait(0.6)

        self.say("He named the mouse Theseus, after the Greek hero who went into the labyrinth of Crete. "
                 "In the myth, Theseus found his way back out by following a thread.")
        self.play(FadeOut(VGroup(silC, silB, nameC, nameB, yr50)), mz2.animate.scale(1.5).move_to(P(2.4, 0.2)),
                  run_time=1.0)
        th = Text("Theseus", font=DARK_SERIF, font_size=54, color=FG).move_to(P(-4.0, 1.2))
        self.play(Write(th), run_time=0.8)
        self.cue("He named the mouse Theseus, after the Greek hero who went into the labyrinth of Crete.")
        pts = [mz2.c(START)] + [mz2.c(step(c, d)) for k, c, d in EV1 if k == "move"]
        thread = VMobject(stroke_color=GOLD, stroke_width=2.5).set_points_smoothly(pts)
        thread = glow(thread, GOLD)
        self.fill(Create(thread), rate_func=linear)

        self.say("Shannon's mouse carries no thread. Whatever it learns has to be written into those switches.")
        self.fill(FadeOut(thread), Circumscribe(mz2, color=STRUCT_ACTIVE, buff=0.1))
        self.section_pause()
        self.op_out = VGroup(th, mz2)     # cross-dissolved into the next scene, never faded to black first

    # 2 ----------------------------------------------------------------
    def hand_trick(self):
        self.chapter(1)
        mz = MazeView(BIG, BIG_N, s=1.0, center=P(2.6, 0.25), goal=None, arrows=False)
        hand = VGroup(caps("right hand on the wall", 16, FG), tag("the rule most of us learn as children", 12)) \
            .arrange(DOWN, buff=0.12).move_to(P(-4.0, 1.8))
        self.play(FadeOut(self.op_out), FadeIn(mz), run_time=1.0)
        self.say("Let's begin with a trick most of us learned as children. Put one hand on a wall. Then never ever "
                 "let it go.")
        self.play(FadeIn(hand, shift=UP * 0.1), run_time=0.8)
        dot = glow_dot(mz.c(START), color=CORAL, r=0.09).set_z_index(6)
        self.fill(FadeIn(dot))

        # where the wall follower goes (the loop)
        loop_pts = [mz.c(c) for c in WF_PATH]
        trace = VMobject(stroke_color=CORAL, stroke_width=3, stroke_opacity=0.7).set_points_as_corners(loop_pts)
        self.say("In a lot of mazes, that works! Keep following the wall, and sooner or later, you'll visit every "
                 "place it touches.")
        self.play(Indicate(hand[0], color=EMERALD, scale_factor=1.06), run_time=0.9)
        self.cue("In a lot of mazes, that works!")
        self.play(MoveAlongPath(dot, trace), Create(trace), run_time=6.0, rate_func=linear)
        self.vo_wait()
        self.wait(0.4)

        self.say("Now, look at where Shannon could put the goal. It sits on a pin, and you can plug that pin into "
                 "any of the twenty-five squares. Even the middle ones.")
        pin = goal_pin(mz.c((4, 0)), 1.0)
        self.play(FadeIn(pin), run_time=0.6)
        self.play(pin.animate.move_to(mz.c(GOAL)), run_time=1.6, path_arc=-0.6)
        self.hold(pin)

        island = VGroup(*[mz.wall_mobs[k] for k in ISLAND])
        self.say("If the walls around the goal don't touch the outer wall, your hand never reaches them. "
                 "You walk the same loop forever.")
        self.play(island.animate.set_stroke(GOLD, width=2.2), run_time=0.8)
        lap = VGroup(MathTex(r"\text{lap}\ 1", font_size=44, color=CORAL)).move_to(P(-4.0, 0.2))
        self.play(FadeIn(lap), MoveAlongPath(dot, trace), run_time=5.0, rate_func=linear)
        self.play(Transform(lap, MathTex(r"\text{lap}\ 2", font_size=44, color=CORAL).move_to(lap)),
                  MoveAlongPath(dot, trace), run_time=4.0, rate_func=linear)
        self.vo_wait()
        self.wait(0.4)

        self.say("And there's a second problem. Even when the trick works, the second run is exactly as slow "
                 "as the first, because a hand remembers nothing.")
        self.play(Transform(lap, MathTex(r"\text{run}\ 2 = \text{run}\ 1", font_size=44, color=CORAL).move_to(lap)),
                  run_time=0.6)
        self.fill(MoveAlongPath(dot, trace), rate_func=linear)

        self.say("Shannon wanted a machine that could solve any maze, and get faster with practice. "
                 "For that, it needed memory.")
        mem = Text("memory", font=DARK_SERIF, font_size=52, color=FG).move_to(P(-4.0, 0.6))
        ul = Line(mem.get_corner(DL), mem.get_corner(DR), color=GOLD, stroke_width=2.5).shift(DOWN * 0.16)
        # no cross-dissolve between the two words (it ghosted): the label leaves first, then 'memory' arrives
        self.play(FadeOut(VGroup(trace, dot, lap, hand)), island.animate.set_stroke(STRUCT_ACTIVE, width=1.3),
                  run_time=0.6)
        self.play(FadeIn(mem, shift=UP * 0.1), run_time=0.6)
        self.fill(Create(ul))
        self.section_pause()
        self.mem_out = VGroup(mem, ul, pin)
        self.mz_hand = mz

    # 3 ----------------------------------------------------------------
    def memory(self):
        self.chapter(2)
        mz = self.mz_hand
        arr = VGroup(*[arrow_glyph(mz.c((c, r)), N_, 1.0) for r in range(BIG_N) for c in range(BIG_N)])
        self.play(FadeOut(self.mem_out), LaggedStart(*[FadeIn(a, scale=0.6) for a in arr], lag_ratio=0.03),
                  run_time=1.4)
        self.say("Here's what Shannon's mouse remembers. For every square, just one thing. "
                 "The direction it took the last time it left that square.")
        ex = arrow_glyph(mz.c((1, 4)), E_, 1.0, color=STRUCT_ACTIVE)
        one = caps("one arrow per square", 16, FG).move_to(P(-4.0, 0.6))
        self.play(Circumscribe(mz.floor[21], color=STRUCT_ACTIVE, buff=0.02), FadeIn(one, shift=UP * 0.1),
                  run_time=1.2)
        self.fill(Transform(arr[21], ex))

        # two relays -> four directions (bigger relays, one row at a time)
        self.say("There are four directions to choose from. Two switches, each on or off, give exactly four "
                 "combinations.")
        self.play(FadeOut(arr), FadeOut(one), mz.animate.scale(0.5).move_to(P(4.6, 2.0)), run_time=0.9)
        rows = VGroup()
        for i, d in enumerate([N_, E_, S_, W_]):
            a, b = (i >> 1) & 1, i & 1
            r = VGroup(relay_mob(bool(a), 2.3), relay_mob(bool(b), 2.3),
                       MathTex(r"\rightarrow", font_size=40, color=FAINT),
                       arrow_glyph(ORIGIN, d, 1.7, color=STRUCT_ACTIVE, width=4),
                       caps(["north", "east", "south", "west"][i], 16, FG)).arrange(RIGHT, buff=0.4)
            rows.add(r)
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(P(-1.6, -0.25))
        enc = tag("One possible code. Any fixed pairing would work.", 13).next_to(rows, DOWN, buff=0.3)
        self.fill(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in rows], lag_ratio=0.35), FadeIn(enc))

        # fifty relays shown where they belong: two in every square of the maze
        self.say("So each square gets two relays. Twenty-five squares need fifty of them, and that's the mouse's "
                 "whole memory.")
        self.play(FadeOut(VGroup(rows, enc)), mz.animate.scale(2.0).move_to(P(2.6, 0.25)), run_time=1.0)
        pairs = VGroup(*[VGroup(relay_mob(bool((c + r) % 2), 1.0), relay_mob(bool((c * r) % 3 == 1), 1.0))
                         .arrange(RIGHT, buff=0.08).move_to(mz.c((c, r)))
                         for r in range(BIG_N) for c in range(BIG_N)])
        eq = MathTex(r"25 \times 2 = 50", font_size=56, color=FG).move_to(P(-4.0, 0.6))
        self.play(LaggedStart(*[FadeIn(p, scale=0.8) for p in pairs], lag_ratio=0.04), run_time=1.6)
        self.fill(FadeIn(eq, shift=UP * 0.1))
        self.section_pause()

        # the exploring rule on the tiny maze (cross-dissolve, no dip)
        tz = MazeView(TINY, TINY_N, s=1.45, center=P(2.9, 0.1), goal=TGOAL)
        tm = mouse_mob(1.3).move_to(tz.c(TSTART))
        assume = tag("starting arrows all point north: our assumption", 12).next_to(tz, DOWN, buff=0.18)
        self.play(FadeOut(VGroup(pairs, eq, mz)), FadeIn(tz), FadeIn(tm), FadeIn(assume), run_time=1.2)
        head = caps("Shannon's exploring rule", 16, GOLD).move_to(P(-3.7, 2.1))
        self.say("Now the rule for exploring. Let's watch it on a tiny maze, just three squares by three.")
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.6)
        self.fill(Circumscribe(tz, color=STRUCT_ACTIVE, buff=0.1))

        rule_txt = ["1  turn the stored arrow a quarter", "2  wall? back to centre, turn again",
                    "3  leaving: store the exit", "4  first turn skips the way back"]
        rule = VGroup(*[caps(t, 14, FG) for t in rule_txt]).arrange(DOWN, buff=0.32, aligned_edge=LEFT) \
            .move_to(P(-3.7, 0.5))

        def show_rule(k):
            # the new rule slides in at full strength; the earlier ones stay, a little dimmer
            return [FadeIn(rule[k], shift=RIGHT * 0.15)] + [rule[j].animate.set_opacity(0.55) for j in range(k)]

        ghost = tz.arrows[TSTART].copy().set_color(GOLD).scale(1.3).set_z_index(8)

        def preview(d, color=GOLD):
            # a gold arrow shows the next try before the mouse makes it, so the viewer can call the move
            target = arrow_glyph(tz.c(ghost_cell[0]), d, 1.45, color=color, width=4).scale(1.3).set_z_index(8)
            self.play(Transform(ghost, target), run_time=0.45)
            self.wait(0.5)

        ghost_cell = [TSTART]
        self.say("When the mouse enters a square, it looks up the arrow stored there and turns it a quarter turn, "
                 "counterclockwise. That's its first guess.")
        self.play(*show_rule(0), run_time=0.6)
        self.play(FadeIn(ghost), run_time=0.3)
        self.cue("When the mouse enters a square, it looks up the arrow stored there and turns it a quarter turn, "
                 "counterclockwise.")
        self.play(Rotate(ghost, PI / 2, about_point=tz.c(TSTART)), run_time=1.0)
        self.hold(ghost, tm)

        self.say("If its whisker touches a wall, the mouse goes back to the middle of the square. Then it turns "
                 "another quarter.")
        self.play(*show_rule(1), run_time=0.6)
        self.run_events(tz, tm, TEV[0:1], t=1.0)
        preview(S_)
        self.run_events(tz, tm, TEV[1:2], t=1.0)
        preview(E_)
        self.hold(tm)

        self.say("Whenever it leaves a square, the relays store that exit. The new arrow overwrites the old one.")
        self.play(*show_rule(2), FadeOut(ghost), run_time=0.6)
        self.run_events(tz, tm, TEV[2:3], t=1.1)
        self.fill(Indicate(tz.arrows[TSTART], color=STRUCT_ACTIVE, scale_factor=1.4))

        self.say("There's one more rule. If that first guess points back the way it came, the mouse skips it, "
                 "and turns once more.")
        self.play(*show_rule(3), run_time=0.6)
        ghost_cell[0] = (1, 2)
        ghost = arrow_glyph(tz.c((1, 2)), N_, 1.45, color=GOLD, width=4).scale(1.3).set_z_index(8)
        self.play(FadeIn(ghost), run_time=0.3)
        preview(W_, color=CORAL)
        cross = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(CORAL, width=4).scale(0.18) \
            .move_to(tz.c((1, 2)) + LEFT * 0.38).set_z_index(9)
        self.play(Create(cross), run_time=0.4)
        self.play(FadeOut(cross), run_time=0.3)
        preview(S_)
        self.run_events(tz, tm, TEV[3:4], t=1.0)
        self.play(FadeOut(ghost), run_time=0.3)
        self.hold(tm)

        self.say("Now let it run. Each time the mouse leaves a square, one arrow changes.")
        self.play(rule.animate.set_opacity(0.55), run_time=0.3)
        self.run_events(tz, tm, TEV[4:13], t=0.42)
        self.vo_wait()

        # the aha: a wrong turn gets overwritten
        focus = (1, 2)
        dead = Square(1.45 * 0.92, stroke_width=0, fill_color=CORAL, fill_opacity=0.16).move_to(tz.c((0, 1)))
        ring = Square(1.45 * 0.96, color=GOLD, stroke_width=4).move_to(tz.c(focus)).set_z_index(7)
        self.say("Look at the bottom middle square. Its arrow now points west, back toward a dead end.")
        self.play(Create(ring), run_time=0.7)
        self.play(tz.arrows[focus].animate.set_color(CORAL), FadeIn(dead), run_time=0.7)
        dead_lab = caps("dead end", 12, CORAL).move_to(tz.c((0, 1)) + UP * 0.52).set_z_index(9)
        self.fill(FadeIn(dead_lab))
        self.run_events(tz, tm, TEV[13:20], t=0.42)
        self.vo_wait()
        self.wait(0.4)

        self.say("On its next pass, the mouse leaves that square heading east. The arrow into the dead end is "
                 "overwritten.")
        self.run_events(tz, tm, TEV[20:21], t=1.4, color=EMERALD)
        self.play(Flash(tz.c(focus), color=EMERALD, line_length=0.25, num_lines=12), run_time=0.6)
        self.hold(ring, tm)
        self.wait(0.4)

        self.say("So mistakes don't pile up. Each square keeps only its latest exit, and the latest exits point the "
                 "way forward.")
        self.play(FadeOut(dead), FadeOut(dead_lab), ring.animate.set_stroke(opacity=0), run_time=0.6)
        self.run_events(tz, tm, TEV[21:], t=0.5)
        self.play(Flash(tz.c(TGOAL), color=EMERALD, line_length=0.3), run_time=0.5)
        self.vo_wait()
        self.wait(0.5)

        self.say("Shannon found that skipping the way back mattered. Without it, the search took about three times "
                 "as long.")
        x3 = MathTex(r"\times 3", font_size=60, color=CORAL).move_to(P(-3.8, -1.4))
        self.fill(FadeIn(x3, scale=0.7))

        self.say("And he said this rule would solve any maze, even one with loops, like the island that beat the "
                 "hand trick.")
        self.play(FadeOut(VGroup(x3, rule, head, tz, tm, assume, ring)), FadeIn(mz), run_time=0.9)
        q = VGroup(caps("any maze", 18, FG), tag("simply or multiply connected (Shannon, 1951)", 12)) \
            .arrange(DOWN, buff=0.12).move_to(P(-4.0, 1.6))
        self.fill(FadeIn(q))
        self.section_pause()
        self.play(FadeOut(q), run_time=0.4)
        self.mz_big = mz

    # 4 ----------------------------------------------------------------
    def way_home(self):
        self.chapter(3)
        old = self.mz_big
        mz = MazeView(BIG, BIG_N, s=1.0, center=P(2.6, 0.25), goal=GOAL)
        self.remove(old)
        self.add(mz)
        m = mouse_mob().move_to(mz.c(START))
        moves, mnum = counter("moves", FG)
        bumps, bnum = counter("bumps", CORAL)
        cnt = VGroup(moves, bumps).arrange(RIGHT, buff=0.6).move_to(P(-4.3, 1.4))
        self.say("Now back to the big maze, with the goal on its island. Here's the first run again, "
                 "every bump included.")
        self.play(FadeIn(m), FadeIn(cnt), run_time=0.6)
        self.run_events(mz, m, EV1, t=0.17, counters={"move": mnum, "bump": bnum})
        self.vo_wait()

        self.say("It took the mouse twenty-six moves, and twenty-two bumps, to find the goal.")
        self.fill(Indicate(cnt, color=GOLD, scale_factor=1.1))

        self.say("When it reaches the goal, a relay locks in, and the mouse changes strategy. From now on, its first "
                 "choice in every square is simply the stored arrow.")
        lock = VGroup(relay_mob(True, 2.2), caps("goal relay locks in", 13, EMERALD)).arrange(DOWN, buff=0.2) \
            .move_to(P(-4.3, -0.6))
        self.play(FadeIn(lock), run_time=0.6)
        self.fill(LaggedStart(*[Indicate(mz.arrows[c], color=STRUCT_ACTIVE, scale_factor=1.3) for c in LAST1],
                              lag_ratio=0.05))
        self.wait(0.4)

        self.say("But why should following old arrows lead anywhere useful?")
        self.fill(FadeOut(lock))
        self.beat()

        self.say("Think about what each arrow means. It's the last way the mouse ever left that square, on its way "
                 "to the goal.")
        stamps = VGroup()
        for cell, t in LAST1.items():
            stamps.add(MathTex(str(t + 1), font_size=20, color=FAINT).move_to(mz.c(cell) + P(-0.3, 0.3)))
        self.fill(LaggedStart(*[FadeIn(s) for s in stamps], lag_ratio=0.04))
        when = tag("number = the move on which the mouse last left that square", 11).next_to(mz, DOWN, buff=0.18)
        self.add(when)

        self.say("Follow an arrow, and you land in a square the mouse left even later. Every step moves you forward "
                 "in time, so you can never come round in a circle.")
        chain = [START]
        while chain[-1] != GOAL:
            chain.append(step(chain[-1], D1[chain[-1]]))
        hl = []
        for c in chain[:-1]:
            s = [x for x, (cell, _) in zip(stamps, LAST1.items()) if cell == c][0]
            hl.append(s)
        self.play(LaggedStart(*[s.animate.set_color(EMERALD).scale(1.4) for s in hl], lag_ratio=0.5),
                  run_time=self.rest())

        self.say("And the final square, where the mouse stops, is the goal itself. So the arrows have to lead there.")
        self.fill(Flash(mz.c(GOAL), color=EMERALD, line_length=0.3, num_lines=14),
                  mz.goal.animate.scale(1.25))
        self.beat()

        self.say("That's the second run. Eight moves, no bumps, and not one detour into a dead end.")
        mnum.set_value(0)
        bnum.set_value(0)
        self.play(m.animate.move_to(mz.c(START)), FadeOut(when), run_time=0.6)
        self.run_events(mz, m, EV2, t=0.4, counters={"move": mnum}, color=EMERALD)
        path = VMobject(stroke_color=EMERALD, stroke_width=4).set_points_as_corners(
            [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2])
        path = glow(path, EMERALD)
        self.play(Create(path), run_time=0.6)
        self.vo_wait()

        self.say("In Shannon's real maze, Bell Labs said the second run took twelve to fifteen seconds, "
                 "without a single false move.")
        rel = VGroup(MathTex(r"12 - 15\ \text{s}", font_size=44, color=EMERALD),
                     tag("Bell Labs press release, quoted by the MIT Museum", 11)).arrange(DOWN, buff=0.15) \
            .move_to(P(-4.3, -1.3))
        self.fill(FadeIn(rel, shift=UP * 0.1))

        self.say("And if you start the mouse somewhere it has never been, it explores until it reaches a square it "
                 "knows. From there, it runs straight home.")
        self.play(FadeOut(VGroup(rel, stamps, path)), FadeOut(m), run_time=0.5)
        m.move_to(mz.c(NEW_START))
        self.play(FadeIn(m), Flash(mz.c(NEW_START), color=STRUCT_ACTIVE, line_length=0.2), run_time=0.5)
        self.run_events(mz, m, EV3a, t=0.3)
        self.play(Indicate(mz.arrows[KNOWN_HIT], color=EMERALD, scale_factor=1.5),
                  run_time=0.5)
        self.run_events(mz, m, EV3b, t=0.3, color=EMERALD)
        self.section_pause()
        self.wh_out = VGroup(mz, m, cnt)

    # 5 ----------------------------------------------------------------
    def neurosis(self):
        self.chapter(4)
        rz = MazeView(RING_WALLS, RING_N, s=1.1, center=P(2.6, 0.2), goal=RING_GOAL)
        for c, d in RING_D.items():
            rz.arrows[c].become(arrow_glyph(rz.c(c), d, 1.1, color=STRUCT_ACTIVE))
        for c, a in rz.arrows.items():
            if c not in RING_D:
                a.set_opacity(0.35)
        self.play(FadeOut(self.wh_out), FadeIn(rz), run_time=1.2)
        self.say("But there's a catch. The arrows only describe the maze as it was.")
        self.fill(LaggedStart(*[Indicate(rz.arrows[c], color=GOLD, scale_factor=1.3) for c in RING_D],
                              lag_ratio=0.2))

        self.say("In March 1951, Shannon showed the mouse to a meeting of scientists in New York. He moved the walls "
                 "so that its old arrows led round in a circle.")
        where = VGroup(caps("New York", 16, FG), MathTex(r"\text{March}\ 1951", font_size=30, color=FG)) \
            .arrange(DOWN, buff=0.12).move_to(P(-4.2, 1.8))
        ill = tag("illustration of Shannon's demonstration", 11).next_to(rz, DOWN, buff=0.18)
        self.play(FadeIn(where), FadeIn(ill), run_time=0.8)
        ring = VMobject(stroke_color=CORAL, stroke_width=3).set_points_smoothly(
            [rz.c(c) for c in RING + [RING[0]]])
        ring = glow(ring, CORAL)
        self.fill(Create(ring))

        m = mouse_mob(1.1).move_to(rz.c(RING[0]))
        cnum = Integer(0, font_size=64, color=FG).move_to(P(-4.2, -0.2))
        clab = caps("loop counter", 13, FAINT).next_to(cnum, DOWN, buff=0.15)
        self.say("The mouse went round, and round, and round. Shannon called it a vicious circle. One listener called "
                 "it a neurosis.")
        self.play(FadeIn(m), FadeIn(cnum), FadeIn(clab), run_time=0.5)
        lap_ev = [("move", c, RING_D[c]) for c in RING]
        self.run_events(rz, m, lap_ev, t=0.32, counters={"move": cnum}, arrows=False)
        self.cue("The mouse went round, and round, and round.")
        vc = callout("vicious circle", CORAL, 30).move_to(P(-4.2, -1.6))
        self.play(FadeIn(vc, shift=UP * 0.1), run_time=0.5)
        self.run_events(rz, m, lap_ev, t=0.32, counters={"move": cnum}, arrows=False)
        self.cue("The mouse went round, and round, and round. Shannon called it a vicious circle.")
        nz = callout("neurosis", GOLD, 30).move_to(P(-4.2, -2.3))
        self.play(FadeIn(nz, shift=UP * 0.1), run_time=0.5)
        self.run_events(rz, m, lap_ev, t=0.32, counters={"move": cnum}, arrows=False)
        self.vo_wait()

        self.say("Shannon had built in a cure. The relay circuit included a counter that watched for the loop. "
                 "At the twenty-fourth count, the mouse broke out.")
        self.play(FadeOut(VGroup(vc, nz)), run_time=0.5)
        for _ in range(3):
            self.run_events(rz, m, lap_ev, t=0.26, counters={"move": cnum}, arrows=False)
        self.play(Flash(cnum, color=STRUCT_ACTIVE), cnum.animate.set_color(STRUCT_ACTIVE), run_time=0.5)
        self.vo_wait()

        self.say("That's about six times round the circle. Then it drops back to the exploring rule, which can "
                 "always find a way.")
        self.play(FadeOut(ring), *[rz.arrows[c].animate.set_color(STRUCT_DIM) for c in RING], run_time=0.5)
        self.run_events(rz, m, REV, t=0.25)
        self.play(Flash(rz.c(RING_GOAL), color=EMERALD, line_length=0.3), run_time=0.5)
        self.vo_wait()

        self.say("Memory makes the mouse fast. But it's the counter, the willingness to forget, that keeps it from "
                 "getting stuck when the world changes.")
        left = VGroup(caps("memory", 18, STRUCT_ACTIVE), caps("fast", 13, FG)).arrange(DOWN, buff=0.1)
        right = VGroup(caps("forgetting", 18, EMERALD), caps("never stuck", 13, FG)).arrange(DOWN, buff=0.1)
        pair = VGroup(left, right).arrange(RIGHT, buff=0.9).move_to(P(-4.0, -2.2))
        self.fill(FadeIn(pair, shift=UP * 0.1))

        # the same trade-off in today's learning machines (an analogy, said as one; violet = AI in the palette)
        rl = VGroup(callout("exploration", VIOLET, 28), MathTex(r"\text{vs}", font_size=30, color=FAINT),
                    callout("exploitation", VIOLET, 28)).arrange(RIGHT, buff=0.3).move_to(P(-3.9, 1.7))
        self.say("Today's learning machines face the same trade-off. Researchers call it exploration versus "
                 "exploitation.")
        self.play(FadeOut(VGroup(where, cnum, clab)), run_time=0.5)
        self.cue("Today's learning machines face the same trade-off.")
        self.fill(FadeIn(rl, shift=DOWN * 0.1))
        defs = VGroup(VGroup(caps("exploit", 14, VIOLET), tag("use what you already know", 14)).arrange(RIGHT, buff=0.25),
                      VGroup(caps("explore", 14, VIOLET), tag("try something new", 14)).arrange(RIGHT, buff=0.25)) \
            .arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(P(-3.9, 0.55))
        self.say("Exploiting means using what you already know. Exploring means trying something new.")
        self.play(FadeIn(defs[0], shift=RIGHT * 0.1), run_time=0.5)
        self.cue("Exploiting means using what you already know.")
        self.fill(FadeIn(defs[1], shift=RIGHT * 0.1))
        loop = VMobject(stroke_color=CORAL, stroke_width=3).set_points_smoothly([rz.c(c) for c in RING + [RING[0]]])
        loop = glow(loop, CORAL)
        self.say("Lean too hard on what it remembers, and a learning machine can circle a stale habit, like the mouse "
                 "in its loop.")
        self.play(Create(loop), run_time=1.2)
        self.fill(Indicate(defs[0], color=CORAL, scale_factor=1.05))
        self.section_pause()
        self.nz_out = VGroup(rz, m, ill, pair, rl, defs, loop)

    # 6 ----------------------------------------------------------------
    def today(self):
        self.chapter(5)
        mz = MazeView(BIG, BIG_N, s=0.8, center=P(2.6, 0.2), goal=GOAL, arrows=False)
        mz.parts.set_opacity(0.5)
        self.play(FadeOut(self.nz_out), FadeIn(mz), run_time=1.2)
        self.say("Theseus still exists. It no longer works, but it's part of the MIT Museum's collection.")
        mus = VGroup(caps("MIT Museum", 16, FG), tag("the original maze no longer runs", 12)).arrange(DOWN, buff=0.12) \
            .move_to(P(-4.0, 1.4))
        self.fill(FadeIn(mus), FadeOut(mz.goal))

        self.say("Its idea kept running. In 1977, the magazine IEEE Spectrum announced a contest for tiny robot mice "
                 "that solve a maze on their own.")
        s = 0.34
        mm = MazeView(MM, MM_N, s=s, center=P(2.6, 0.15), arrows=False)
        for p in mm.parts:
            p.set_stroke(width=0.6)
        room = Square(2 * s, stroke_color=EMERALD, stroke_width=3).move_to(mm.lp((8, 8)))
        spec = VGroup(caps("Micromouse", 18, FG), MathTex(r"1977", font_size=30, color=FG)) \
            .arrange(DOWN, buff=0.12).move_to(P(-4.0, 1.4))
        self.play(FadeOut(mz), FadeIn(mm), ReplacementTransform(mus, spec), run_time=1.0)
        self.fill(Circumscribe(mm, color=STRUCT_ACTIVE, buff=0.08))

        self.say("The first finals were held in New York in 1979. The standard maze is sixteen squares by sixteen, "
                 "with the goal in the middle.")
        sz = VGroup(MathTex(r"16 \times 16", font_size=40, color=FG), caps("goal in the centre", 13, EMERALD)) \
            .arrange(DOWN, buff=0.15).move_to(P(-4.0, -0.2))
        fin = MathTex(r"\text{finals}\ 1979", font_size=28, color=FAINT).next_to(spec, DOWN, buff=0.2)
        self.play(FadeIn(fin), run_time=0.5)
        room = glow(room, EMERALD)
        self.fill(Create(room), FadeIn(sz))

        self.say("Many competition mice use versions of a method called flood fill. It works out how far every "
                 "square is from the goal, like water spreading outwards.")
        mx = max(MM_DIST.values())
        waves = {}
        for cell, dd in MM_DIST.items():
            waves.setdefault(dd // 3, []).append(cell)
        fills = VGroup()
        anims = []
        for k in sorted(waves):
            grp = VGroup(*[Square(s * 0.92, stroke_width=0, fill_color=STRUCT_ACTIVE,
                                  fill_opacity=0.55 * (1 - MM_DIST[c] / (mx + 4))).move_to(mm.c(c))
                           for c in waves[k]])
            fills.add(grp)
            anims.append(FadeIn(grp))
        fills.set_z_index(1)
        ff = tag("flood fill on a random 16 x 16 maze (illustration)", 11).next_to(mm, DOWN, buff=0.15)
        self.play(FadeIn(ff), run_time=0.3)
        self.fill(LaggedStart(*anims, lag_ratio=0.25))

        self.say("In 2018, a researcher at AT&T Labs told MIT Technology Review that Theseus inspired the whole field "
                 "of AI. That's a big claim, but it was one of the earliest machines to learn from its own mistakes.")
        quote = VGroup(Text("\u201cinspired the whole field of AI\u201d", font=DARK_SERIF, font_size=26, color=FG,
                            slant=ITALIC),
                       tag("AT&T Labs researcher, in MIT Technology Review, 2018", 11)).arrange(DOWN, buff=0.15) \
            .move_to(P(-3.6, -1.8))
        self.play(FadeOut(sz), run_time=0.3)
        self.fill(FadeIn(quote, shift=UP * 0.1))
        self.section_pause()
        # try it yourself (cross-dissolve: the contest maze gives way to a hand-drawn one)
        tz = MazeView(BIG, BIG_N, s=0.95, center=P(2.6, 0.2), goal=GOAL, arrows=False)
        tz.floor.set_stroke(FG, opacity=0.25)
        tiy = VGroup(caps("try it yourself", 18, GOLD), tag("squared paper, a pencil, a coin", 12)) \
            .arrange(DOWN, buff=0.12).move_to(P(-4.0, 2.0))
        self.play(FadeOut(VGroup(mm, room, fills, ff, quote, spec, fin)), FadeIn(tz.floor), FadeIn(tiy),
                  run_time=1.0)
        self.say("Try it yourself. Draw a five by five maze on squared paper, and put the goal on an island in the "
                 "middle.")
        self.fill(Create(tz.parts, lag_ratio=0.05), FadeIn(tz.goal))

        self.say("First, trace it with one finger on the wall, and watch the hand trick fail. Then sketch Shannon's "
                 "rule with a pencil, one arrow per square, and count your moves on the first run and the second.")
        dot = glow_dot(tz.c(START), color=CORAL, r=0.08).set_z_index(6)
        trace = VMobject().set_points_as_corners([tz.c(c) for c in WF_PATH])
        self.play(FadeIn(dot), MoveAlongPath(dot, trace), run_time=4.0, rate_func=linear)
        self.play(FadeOut(dot), run_time=0.3)
        tally = VGroup(MathTex(r"\text{run}\ 1:\ 26", font_size=32, color=FG),
                       MathTex(r"\text{run}\ 2:\ 8", font_size=32, color=EMERALD)).arrange(DOWN, buff=0.2,
                                                                                          aligned_edge=LEFT) \
            .move_to(P(-4.0, 0.0))
        arrs = VGroup(*[arrow_glyph(tz.c(c), D1[c], 0.95, color=STRUCT_ACTIVE) for c in LAST1])
        self.fill(LaggedStart(*[FadeIn(a) for a in arrs], lag_ratio=0.08), FadeIn(tally))

        self.say("If you'd like to build it, a small wheeled robot with two touch switches can follow a wall. "
                 "The real challenge is giving it Shannon's arrows.")
        bot = VGroup(RoundedRectangle(corner_radius=0.12, width=1.3, height=0.9, fill_color=STRUCT_DIM,
                                      fill_opacity=1, stroke_color=STRUCT_ACTIVE, stroke_width=1.4),
                     *[Rectangle(width=0.35, height=0.12, fill_color=DARK_BG, fill_opacity=1,
                                 stroke_color=STRUCT_ACTIVE, stroke_width=1).move_to(P(0, s2 * 0.52))
                       for s2 in (1, -1)],
                     *[Line(P(0.65, s2 * 0.25), P(0.95, s2 * 0.4), color=GOLD, stroke_width=1.6) for s2 in (1, -1)]) \
            .move_to(P(-4.0, -1.9))
        botl = caps("two touch switches", 12, FAINT).next_to(bot, DOWN, buff=0.15)
        self.fill(FadeIn(bot), FadeIn(botl))
        self.section_pause()

        # close: the thread written into the floor
        self.say("Theseus, in the myth, needed a thread to find his way home. Shannon's mouse wove its thread into "
                 "the floor, one arrow at a time.")
        self.play(FadeOut(VGroup(tiy, tally, bot, botl)), run_time=0.5)
        m = mouse_mob(0.95).move_to(tz.c(START))
        self.add(m)
        path = VMobject(stroke_color=GOLD, stroke_width=3).set_points_smoothly(
            [tz.c(START)] + [tz.c(step(c, d)) for _, c, d in EV2])
        path = glow(path, GOLD)
        self.play(Create(path), *[a.animate.set_color(EMERALD) for a in arrs], run_time=2.0)
        self.run_events(tz, m, EV2, t=0.35, arrows=False)
        self.vo_wait()
        self.wait(1.5)

        # one calm subscribe line (no sound effect, nothing bouncing), then the quiet end-screen tail (NIGHTLY.md 5)
        final = VGroup(tz, arrs, path, m)
        self.say("If you enjoyed this, liking the video and subscribing helps more people find these stories.")
        self.play(final.animate.scale_to_fit_width(3.2).move_to(P(-4.4, -0.2)), run_time=2.0)
        self.end_screen_hold(keep=final, seconds=END_SCREEN_TAIL)


# ---------------------------------------------------------------- the Short
class TheseusShort(TheseusBase, DarkScene, ShortScene):
    """9:16 dark Short. Text between SHORT_SAFE_TOP and SHORT_SAFE_BOTTOM, at most 3.8 units wide."""

    def construct(self):
        self.dark_setup(vertical=True)
        top = VGroup(Text("Claude Shannon", font=DARK_SERIF, font_size=26, color=FG),
                     caps("Bell Labs  1950", 12, FAINT)).arrange(DOWN, buff=0.1).move_to(P(0, 2.85))
        mz = MazeView(BIG, BIG_N, s=0.72, center=P(0, 0.55), goal=GOAL)
        for a in mz.arrows.values():
            a.set_opacity(0)
        m = mouse_mob(0.75).move_to(mz.c(START))
        self.say("In 1950, Claude Shannon built a mouse that learns a maze. On its first run, it bumps into wall "
                 "after wall.")
        self.play(FadeIn(top), FadeIn(mz), FadeIn(m), run_time=0.8)
        self.run_events(mz, m, EV1[:24], t=0.15, arrows=False)

        self.say("Its brain is about seventy-five relays under the floor. And each square of the maze remembers just "
                 "one thing.")
        self.run_events(mz, m, EV1[24:], t=0.15, arrows=False)
        for a in mz.arrows.values():
            a.set_opacity(1)
        self.play(*[Transform(mz.arrows[c], arrow_glyph(mz.c(c), D1[c], 0.72, color=STRUCT_ACTIVE)) for c in LAST1],
                  run_time=0.8)
        lab = caps("one arrow per square", 13, GOLD).move_to(P(0, -1.6))
        self.fill(FadeIn(lab))

        self.say("Then it's put back at the start. This time, it runs straight to the goal, with no bumps and no "
                 "wrong turns.")
        self.play(m.animate.move_to(mz.c(START)), run_time=0.5)
        self.run_events(mz, m, EV2, t=0.32, arrows=False)
        self.play(Flash(mz.c(GOAL), color=EMERALD, line_length=0.2), run_time=0.4)
        self.vo_wait()

        self.say("Bell Labs said its second run took twelve to fifteen seconds, without a single false move.")
        secs = MathTex(r"12 - 15\ \text{s}", font_size=40, color=EMERALD).move_to(P(0, -2.0))
        self.fill(FadeIn(secs, shift=UP * 0.1))
        self.play(FadeOut(secs), run_time=0.4)

        self.say("Just one stored direction per square. So how can that be enough to find the way home, every time?")
        self.fill(Indicate(lab, color=GOLD, scale_factor=1.1))
        self.beat()

        self.say("The answer fits in one small idea. The full story is on the channel.")
        card = VGroup(Text("Ideas, Figured Out", font=DARK_SERIF, font_size=26, color=FG),
                      caps("the people behind the ideas", 11, FAINT)).arrange(DOWN, buff=0.12).move_to(P(0, -2.1))
        self.fill(FadeOut(lab), FadeIn(card))
        self.wait(1.0)


# ---------------------------------------------------------------- thumbnails
def _thumb(hook_lines, accent_word_idx):
    """Template D (pure visual): the hook on the left; on the right the maze blueprint with the stored arrows and
    the second run as one glowing curve."""
    g = VGroup()
    mz = MazeView(BIG, BIG_N, s=1.08, center=P(3.2, 0.35), goal=GOAL)
    for c, a in mz.arrows.items():
        if c in LAST1:
            a.become(arrow_glyph(mz.c(c), D1[c], 1.12, color=STRUCT_ACTIVE, width=3))
        else:
            a.set_opacity(0)
    path = VMobject(stroke_color=EMERALD, stroke_width=6).set_points_smoothly(
        [mz.c(START)] + [mz.c(step(c, d)) for _, c, d in EV2])
    m = mouse_mob(1.35).move_to(mz.c(START) + RIGHT * 0.08)
    g.add(mz, glow(path, EMERALD), m)
    words = VGroup(*[Text(t, font=DARK_SERIF, font_size=84, color=FG, weight=BOLD) for t in hook_lines]) \
        .arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    acc = words[accent_word_idx]
    ul = Line(acc.get_corner(DL), acc.get_corner(DR), color=GOLD, stroke_width=6).shift(DOWN * 0.16)
    sub = MathTex(r"75\ \text{relays} \;\rightarrow\; 0\ \text{wrong turns}", font_size=40, color=STRUCT_ACTIVE)
    left = VGroup(VGroup(words, ul), sub).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
    left.scale_to_fit_width(min(left.width, 5.6)).move_to(P(-3.6, 0.2))
    g.add(left)
    return g


class TheseusThumb(Scene):
    """A: template D (pure visual: the learned arrows and the one glowing second run), hook 'One Arrow / Per Square' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["One Arrow", "Per Square"], 0))


class TheseusThumbB(Scene):
    """B: template D, hook 'Second Run: / No Mistakes' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Second Run:", "No Mistakes"], 1))
