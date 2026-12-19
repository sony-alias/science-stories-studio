"""I024 1202: The Alarm on the Way to the Moon, v4 (v2 dark-mode engine, kit/dark_mode.py).

A fresh rebuild on the current main standards (NIGHTLY.md, SCRIPT_STYLE.md, Style Notes as of 2026-12-19). It does
not replace or touch the earlier versions, which stay as read-only references (see episodes/I024_release.md):
  v1  2026-11-20 nightly draft (3:43, parchment)          video/I024-20261120
  v2  2026-12-07 first-principles rebuild (12:46)          video/I024-20261207-v2   episodes/I024_apollo_1202.py
  v3  2026-12-07 narration fixes (12:52)                    video/I024-20261207-v3   episodes/I024_apollo_1202.py
  v4  this file (dark mode, puzzle-first, SCRIPT_STYLE arc) video/I024-20261219-v4
Script and sources: episodes/I024_v4_script.md (facts reused from episodes/I024_script.md, which they were checked
against; new facts for the Today chapter are listed there).

Story after David A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008), credited for the story; the
book was not consulted directly. Every number the narration says is computed or asserted below.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I024_apollo_1202_v4.py Alarm1202V4
Then:    scripts/finish_video.sh --music default --music-lufs -46 \
           media/videos/I024_apollo_1202_v4/1080p30/Alarm1202V4.mp4 out/I024_apollo_1202_v4.mp4
Thumbs:  manim -qh -s -r 1920,1080 episodes/I024_apollo_1202_v4.py Alarm1202V4Thumb   (and Alarm1202V4ThumbB)
Short / Reel, its cover and safe-zone check: episodes/I024_launch.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  narration, PRONOUNCE, NarratedScene, ShortScene
from dark_mode import *  # noqa: E402,F401,F403  dark palette (GOLD is the dark gold here), glow, tracker

wof.VOICE_SPEED = 0.93   # NIGHTLY.md step 4b

PRONOUNCE.update({
    # initials without full stops (Style Notes): M.I.T. as three letters
    "M.I.T.": "ˌɛmˌaɪtˈiː",
    "JPL": "ˌdʒeɪpˌiːˈɛl",
    "AUTOSAR": "ˈɔːɾoʊsˌɑːɹ",
    # a name being introduced gets its own sentence and its own pause (Style Notes, I024 v2 review)
    "SERVICER": "Servicer",
    "Eyles's": "ˈaɪlzɪz",
    "Eyles": "ˈaɪlz",
    "Garman's": "ɡˈɑːɹmənz",
    "Laning's": "lˈeɪnɪŋz",
    "Laning": "lˈeɪnɪŋ",
    "Armstrong's": "ˈɑːɹmstɹɔːŋz",
    "Aldrin": "ˈɔːldɹɪn",
    "Kranz": "kɹˈænz",
    "Grumman": "ɡɹˈʌmən",
    "sixteen sixty-eight": "sˈɪkstiːn sˈɪksti ˈeɪt",
    "spacecraft": "spˈeɪskɹæft",
    # names whose phonemes were checked and are right as the voice says them (audio_qa.py gate)
    "Neil Armstrong": "Neil Armstrong", "Armstrong": "Armstrong", "Buzz Aldrin": "Buzz Aldrin",
    "Apollo": "Apollo", "Moon": "Moon", "Eagle": "Eagle", "Houston": "Houston", "Mission Control": "Mission Control",
    "Steve Bales": "Steve Bales", "Bales": "Bales", "Jack Garman": "Jack Garman", "Garman": "Garman",
    "Gene Kranz": "Gene Kranz", "Charlie Duke": "Charlie Duke", "Duke": "Duke", "Flight": "Flight",
    "Margaret Hamilton": "Margaret Hamilton", "Apollo Guidance Computer": "Apollo Guidance Computer",
    "Hal Laning": "Hal Laning", "Don Eyles": "Don Eyles", "George Silver": "George Silver",
    "Tranquility Base": "Tranquility Base", "Python": "Python", "Mars": "Mars", "Pathfinder": "Pathfinder",
    "July": "July", "Earth": "Earth",
})
# One voice speed for the whole episode (SCRIPT_STYLE.md): no LINE_SPEED overrides.

MONO = "DejaVu Sans Mono"


def P(x, y):
    return np.array([x, y, 0.0])


# ---------------------------------------------------------------- the numbers, computed and checked at render time
MEM_CYCLE_US = 11.72                     # memory cycle (Wikipedia, AGC; Eyles: 11.7). Narration: "about twelve millionths"
ADD_CYCLES = 2                           # single-precision add = two memory cycles (Eyles)
ADDS_PER_S = 1e6 / (ADD_CYCLES * MEM_CYCLE_US)
assert 40_000 < ADDS_PER_S < 45_000      # "roughly forty thousand additions a second"
ERASABLE_WORDS = 2048                    # Block II erasable memory (Wikipedia)
CORE_SETS, VAC_AREAS = 8, 5              # Eyles (Adler's ALSJ note says 7: the screen says "per Eyles")
CDU_RATE = 6400                          # pulses a second, per angle, at the maximum rate (Eyles)
ANGLES = 2
CEILING = ANGLES * CDU_RATE * MEM_CYCLE_US * 1e-6
assert abs(CEILING - 0.150) < 0.001      # "at the very top rate, that's fifteen percent of every second"
assert abs(ANGLES * CDU_RATE * 12e-6 - 0.154) < 0.001   # the rounded "twelve millionths" still gives about fifteen
TEAM_FIGURE, GRUMMAN_MAX = 0.13, 0.1336  # Eyles's team's working figure; Grumman's post-flight maximum (Eyles)
SPARE_EARLY, SPARE_LATER, SPARE_1668 = 0.15, 0.13, 0.10   # Eyles: >15 %, about 13 %, 10 % or less with V16 N68
assert SPARE_1668 < TEAM_FIGURE < CEILING  # "Ten percent spare. About thirteen percent stolen."

PDI, ALARM1, GO1 = (102, 33, 7), (102, 38, 26), (102, 38, 53)   # ALSJ transcript times


def secs(t):
    return t[0] * 3600 + t[1] * 60 + t[2]


assert secs(GO1) - secs(ALARM1) == 27                    # "Twenty-seven seconds later"
assert 5 * 60 <= secs(ALARM1) - secs(PDI) < 6 * 60       # "Five minutes into the descent"
assert secs((102, 42, 19)) - secs((102, 39, 14)) in range(180, 190)   # 1201 "three minutes later"
assert 1997 - 1969 == 28                                 # "Twenty-eight years later"

# ---------------------------------------------------------------- the toy world (clerk, ten minutes a round)
# The same four jobs run through the warm-up, the Try it yourself code and its plot (our own toy, not Apollo code).
TOY_JOBS = {"guidance": (1, 3, True), "steering": (2, 2, True), "engine": (3, 2, True), "display": (9, 2, False)}
TOY_TIME = 10
assert TOY_TIME - sum(c for _, c, _ in TOY_JOBS.values()) == 1          # "That leaves one minute spare."
SURPRISE = ("surprise", 5, 2)                                           # name, priority, cost


def serve(order, costs, time=TOY_TIME):
    """Serve jobs in this order until the time runs out; returns (done, left)."""
    done, left = [], []
    for j in order:
        if not left and costs[j] <= time:
            time -= costs[j]
            done.append(j)
        else:
            left.append(j)
    return done, left


_costs = {k: v[1] for k, v in TOY_JOBS.items()} | {SURPRISE[0]: SURPRISE[2]}
_prio = {k: v[0] for k, v in TOY_JOBS.items()} | {SURPRISE[0]: SURPRISE[1]}
FCFS_ORDER = ["display", "surprise", "engine", "steering", "guidance"]        # the order they happen to arrive
FCFS_DONE, FCFS_LEFT = serve(FCFS_ORDER, _costs)
assert FCFS_LEFT == ["guidance"]                    # first come, first served: guidance runs out of time
PRIO_ORDER = sorted(FCFS_ORDER, key=lambda j: _prio[j])
PRIO_DONE, PRIO_LEFT = serve(PRIO_ORDER, _costs)
assert PRIO_LEFT == ["display"]                     # priorities: only the display waits


def toy_run(thief, restart=True, display_vital=False, n=40):
    jobs = dict(TOY_JOBS)
    if display_vital:
        jobs["display"] = (9, 2, True)
    queue, hist, alarms, guid_missed = [], [], [], 0
    for tick in range(n):
        queue += list(jobs)
        queue.sort(key=lambda j: jobs[j][0])
        time = TOY_TIME * (1 - thief)
        while queue and jobs[queue[0]][1] <= time:
            time -= jobs[queue.pop(0)][1]
        guid_missed += "guidance" in queue
        if len(queue) > 8 and restart:
            alarms.append(tick)
            queue = [j for j in queue if jobs[j][2]]
        hist.append(len(queue))
    return hist, alarms, guid_missed


H0, A0, M0 = toy_run(0.0)
H1, A1, M1 = toy_run(0.13)
assert max(H0) == 0 and not A0 and M0 == 0          # no thief: nothing waits
assert A1 == [8, 17, 26, 35] and M1 == 0            # thief: a 1202 every ninth round, guidance never misses
H2, A2, _ = toy_run(0.13, restart=False)
assert H2[-1] == 40 and not A2                      # no restart: the pile just grows

TOY_CODE = [
    'jobs = {"guidance": (1, 3, True), "steering": (2, 2, True),',
    '        "engine": (3, 2, True), "display": (9, 2, False)}',
    'queue = []',
    'for tick in range(40):',
    '    queue += list(jobs)',
    '    queue.sort(key=lambda j: jobs[j][0])       # priority',
    '    time = 10 * (1 - 0.13)                     # the thief',
    '    while queue and jobs[queue[0]][1] <= time:',
    '        time -= jobs[queue.pop(0)][1]',
    '    if len(queue) > 8:                         # 1202',
    '        queue = [j for j in queue if jobs[j][2]]   # restart',
    '    print(tick, len(queue))',
]


# ---------------------------------------------------------------- type helpers
def serif(text, size=24, color=FG, italic=False, bold=False):
    return Text(text, font=DARK_SERIF, font_size=size, color=color, slant=ITALIC if italic else NORMAL,
                weight=BOLD if bold else NORMAL)


def mono(text, size=16, color=FG):
    return Text(text, font=MONO, font_size=size, color=color)


def quote(text, size=26, color=FG):
    return serif("\u201c" + text + "\u201d", size, color, italic=True)


def stamp_time(t):
    return mono(t, 13, FAINT)


# ---------------------------------------------------------------- blueprint drawings (schematic)
def hatch_rect(x0, y0, x1, y1, step=0.11, color=STRUCT_ACTIVE, opacity=0.35, width=0.8):
    """Diagonal hatching clipped to an axis-aligned rectangle (cutaway look)."""
    lines = VGroup()
    c = (y0 - x1)
    while c < y1 - x0:
        pts = []
        for x in (x0, x1):                     # y = x + c on the vertical edges
            y = x + c
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append(P(x, y))
        for y in (y0, y1):                     # and on the horizontal edges
            x = y - c
            if x0 - 1e-9 <= x <= x1 + 1e-9:
                pts.append(P(x, y))
        if len(pts) >= 2:
            pts.sort(key=lambda p: p[0])
            if np.linalg.norm(pts[-1] - pts[0]) > 1e-3:
                lines.add(Line(pts[0], pts[-1], color=color, stroke_width=width, stroke_opacity=opacity))
        c += step
    return lines


def bp_poly(*pts, fill_op=0.55, width=1.5):
    return Polygon(*pts, stroke_color=STRUCT_ACTIVE, stroke_width=width, fill_color=STRUCT_DIM, fill_opacity=fill_op)


def lunar_module(s=1.0):
    """Schematic lunar module blueprint; index 1 is the engine bell (for the flame)."""
    desc = bp_poly(P(-0.75, 0.0), P(0.75, 0.0), P(0.9, 0.25), P(0.9, 0.55), P(-0.9, 0.55), P(-0.9, 0.25))
    hat = hatch_rect(-0.7, 0.06, 0.7, 0.5, step=0.12)
    asc = bp_poly(P(-0.6, 0.55), P(0.55, 0.55), P(0.7, 0.85), P(0.45, 1.25), P(-0.2, 1.3), P(-0.65, 1.0),
                  fill_op=0.3)
    window = Polygon(P(-0.45, 0.95), P(-0.15, 1.12), P(-0.12, 0.88), P(-0.42, 0.78), stroke_color=STRUCT_ACTIVE,
                     stroke_width=1.2, fill_color=DARK_BG, fill_opacity=1)
    dish = VGroup(Line(P(0.3, 1.27), P(0.45, 1.55), color=STRUCT_ACTIVE, stroke_width=1.3),
                  Arc(radius=0.14, start_angle=PI * 0.1, angle=PI * 0.8, color=STRUCT_ACTIVE, stroke_width=1.6)
                  .move_to(P(0.5, 1.6)))
    legs = VGroup()
    for sx in (-1, 1):
        legs.add(Line(P(sx * 0.8, 0.3), P(sx * 1.25, -0.45), color=STRUCT_ACTIVE, stroke_width=1.8))
        legs.add(Line(P(sx * 0.6, 0.0), P(sx * 1.2, -0.42), color=STRUCT_ACTIVE, stroke_width=1.1))
        legs.add(Ellipse(width=0.32, height=0.09, stroke_color=STRUCT_ACTIVE, stroke_width=1.4, fill_color=DARK_BG,
                         fill_opacity=1).move_to(P(sx * 1.27, -0.48)))
    bell = Polygon(P(-0.16, 0.0), P(0.16, 0.0), P(0.26, -0.3), P(-0.26, -0.3), stroke_color=STRUCT_ACTIVE,
                   stroke_width=1.3, fill_color=STRUCT_DIM, fill_opacity=0.8)
    return VGroup(legs, bell, desc, hat, asc, window, dish).scale(s)


def flame(lm, s=1.0):
    """Engine plume below the bell, along the LM's own down direction (an active force: glowing coral-gold)."""
    b = lm[1].get_center()
    d = lm[1].get_center() - lm[2].get_center()
    d = d / max(np.linalg.norm(d), 1e-6)
    side = np.array([-d[1], d[0], 0])
    tip = b + d * 0.75 * s
    base = b + d * 0.12 * s
    poly = Polygon(base + side * 0.17 * s, base - side * 0.17 * s, tip, stroke_width=0, fill_color=GOLD,
                   fill_opacity=0.55)
    return poly


def moon_ground(y=-2.4, w=13.6, seed=3):
    rng = np.random.default_rng(seed)
    xs = np.linspace(-w / 2, w / 2, 70)
    ys = y + 0.07 * np.sin(xs * 2.1) + 0.04 * np.sin(xs * 5.3)
    line = VMobject(stroke_color=FG, stroke_width=1.6).set_points_smoothly([P(x, yy) for x, yy in zip(xs, ys)])
    craters = VGroup(*[Ellipse(width=wd, height=wd * 0.2, stroke_color=STRUCT_DIM, stroke_width=1.3)
                       .move_to(P(x * w / 13.6, y - 0.25 - 0.1 * rng.random())) for x, wd in
                       [(-5.0, 0.9), (-1.9, 0.5), (2.4, 1.1), (5.2, 0.6)]])
    return VGroup(line, craters)


LAMPS = ["UPLINK", "TEMP", "NO ATT", "GIMBAL", "STBY", "PROG", "KEY REL", "RESTART"]


def dsky(code="", alarm=False, s=1.0):
    """Schematic display-keyboard: body, eight lamps (PROG lit coral in an alarm), a screen, keys.
    Index map: [0] body, [1] lamps, [2] screen, [3] code, [4] label, [5] keys, [6] alarm halo."""
    body = RoundedRectangle(corner_radius=0.08, width=3.0, height=2.6, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                            fill_color=STRUCT_DIM, fill_opacity=0.35)
    lamps = VGroup()
    for n in LAMPS:
        on = alarm and n == "PROG"
        r = RoundedRectangle(corner_radius=0.03, width=0.62, height=0.24, stroke_color=CORAL if on else STRUCT_DIM,
                             stroke_width=1.2, fill_color=CORAL if on else DARK_BG, fill_opacity=0.55 if on else 1)
        lamps.add(VGroup(r, Text(n, font="Inter", font_size=7, color=DARK_BG if on else FAINT).move_to(r)))
    lamps.arrange_in_grid(4, 2, buff=(0.08, 0.08)).move_to(body.get_center() + P(-0.85, 0.35))
    screen = Rectangle(width=1.3, height=1.5, stroke_color=STRUCT_ACTIVE, stroke_width=1.1, fill_color=DARK_BG,
                       fill_opacity=1).move_to(body.get_center() + P(0.65, 0.35))
    col = CORAL if alarm else FG
    digits = Text(code or "    ", font=MONO, font_size=34, color=col).move_to(screen.get_center() + P(0, -0.08))
    lab = Text("PROG ALARM" if alarm else "", font="Inter", font_size=8, color=CORAL).next_to(digits, UP, buff=0.12)
    keys = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.26, height=0.2, stroke_color=STRUCT_DIM,
                                     stroke_width=1, fill_color=DARK_BG, fill_opacity=1) for _ in range(14)])
    keys.arrange_in_grid(2, 7, buff=0.06).move_to(body.get_center() + P(0, -0.9))
    halo = Rectangle(width=1.2, height=0.62, stroke_width=0, fill_color=CORAL,
                     fill_opacity=0.13 if alarm else 0).move_to(digits)
    return VGroup(body, lamps, screen, digits, lab, keys, halo).scale(s)


def console(w=2.4):
    desk = Polygon(P(-w / 2, 0), P(w / 2, 0), P(w / 2 - 0.15, 0.35), P(-w / 2 + 0.15, 0.35),
                   stroke_color=STRUCT_ACTIVE, stroke_width=1.3, fill_color=STRUCT_DIM, fill_opacity=0.5)
    tower = Rectangle(width=w - 0.3, height=0.9, stroke_color=STRUCT_ACTIVE, stroke_width=1.3, fill_color=STRUCT_DIM,
                      fill_opacity=0.25).next_to(desk, UP, buff=0)
    scr = VGroup(*[Rectangle(width=0.55, height=0.45, stroke_color=STRUCT_ACTIVE, stroke_width=1, fill_color=DARK_BG,
                             fill_opacity=1) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to(tower)
    return VGroup(desk, tower, scr)


def person(name, sub, scale=0.55):
    sil = dark_silhouette(scale)
    nm = serif(name, 20, FG).next_to(sil, DOWN, buff=0.14)
    sb = caps(sub, 11, FAINT).next_to(nm, DOWN, buff=0.07)
    return VGroup(sil, nm, sb)


def chip(s=1.0):
    """The guidance computer as a slate box with pins (schematic)."""
    box = RoundedRectangle(corner_radius=0.08, width=2.0, height=1.3, stroke_color=STRUCT_ACTIVE, stroke_width=1.5,
                           fill_color=STRUCT_DIM, fill_opacity=0.45)
    hat = hatch_rect(-0.9, -0.55, 0.9, 0.55, step=0.14, opacity=0.22)
    pins = VGroup(*[Line(P(x, 0.65), P(x, 0.82), color=STRUCT_ACTIVE, stroke_width=1.2) for x in np.linspace(-0.8, 0.8, 9)],
                  *[Line(P(x, -0.65), P(x, -0.82), color=STRUCT_ACTIVE, stroke_width=1.2) for x in np.linspace(-0.8, 0.8, 9)])
    return VGroup(box, hat, pins).scale(s)


def boulder(x, y, r):
    pts = [P(x + r * np.cos(a) * (1 + 0.15 * np.sin(3 * a)), y + 0.6 * r * np.sin(a) * (1 + 0.1 * np.cos(5 * a)))
           for a in np.linspace(0, 2 * PI, 14)[:-1]]
    return Polygon(*pts, stroke_color=CORAL, stroke_width=1.3, fill_color=STRUCT_DIM, fill_opacity=0.7)


def radar_dish(s=1.0):
    mount = VGroup(Line(P(0, -0.9), P(0, -0.1), color=STRUCT_ACTIVE, stroke_width=1.6),
                   Polygon(P(-0.35, -0.9), P(0.35, -0.9), P(0.2, -0.7), P(-0.2, -0.7), stroke_color=STRUCT_ACTIVE,
                           stroke_width=1.3, fill_color=STRUCT_DIM, fill_opacity=0.6))
    dish = VGroup(Arc(radius=0.75, start_angle=PI * 0.62, angle=PI * 0.76, color=STRUCT_ACTIVE, stroke_width=2.2)
                  .rotate(-PI / 2).move_to(P(0.25, 0.25)),
                  Line(P(0.1, 0.25), P(0.85, 0.25), color=STRUCT_ACTIVE, stroke_width=1.2),
                  Dot(P(0.88, 0.25), radius=0.05, color=STRUCT_ACTIVE))
    return VGroup(mount, dish).scale(s)


# ---------------------------------------------------------------- the toy world: cards, chairs, rounds
JOB_COL = {"guidance": STRUCT_ACTIVE, "steering": STRUCT_ACTIVE, "engine": STRUCT_ACTIVE, "display": FG,
           "surprise": VIOLET, "SERVICER": STRUCT_ACTIVE, "other": FAINT}


def job_card(name, w=1.75, h=0.42, prio=None, color=None):
    col = color or JOB_COL.get(name, FG)
    r = RoundedRectangle(corner_radius=0.06, width=w, height=h, stroke_color=col, stroke_width=1.6,
                         fill_color=DARK_BG, fill_opacity=1)
    t = caps(name, 12, col, spacing=0.04).move_to(r)
    if t.width > w - (0.5 if prio is not None else 0.15):
        t.scale_to_fit_width(w - (0.5 if prio is not None else 0.15))
    g = VGroup(r, t)
    if prio is not None:
        t.shift(LEFT * 0.14)
        badge = VGroup(Circle(radius=0.12, stroke_color=col, stroke_width=1.2, fill_color=STRUCT_DIM, fill_opacity=1),
                       MathTex(str(prio), font_size=20, color=FG)).move_to(r.get_right() + P(-0.2, 0))
        g.add(badge)
    return g


def chair_row(n=8, w=0.62, h=0.62, gap=0.14, center=ORIGIN):
    row = VGroup(*[RoundedRectangle(corner_radius=0.07, width=w, height=h, stroke_color=STRUCT_DIM, stroke_width=1.6,
                                    fill_color=DARK_BG, fill_opacity=1) for _ in range(n)])
    return row.arrange(RIGHT, buff=gap).move_to(center)


def seat(chair, color, label=None):
    """A filled chair: the job sitting in it."""
    s = RoundedRectangle(corner_radius=0.06, width=chair.width - 0.12, height=chair.height - 0.12, stroke_width=0,
                         fill_color=color, fill_opacity=0.45).move_to(chair)
    if label:
        t = caps(label, 9, FG, spacing=0.02).move_to(s)
        if t.width > s.width - 0.06:
            t.scale_to_fit_width(s.width - 0.06)
        return VGroup(s, t)
    return VGroup(s)


def minute_bar(parts, x0=-4.0, y=0.0, unit=0.8, h=0.55):
    """parts: [(name, minutes, colour)], drawn as one round of ten minutes (one cell per minute)."""
    g = VGroup()
    x = x0
    for name, m, col in parts:
        r = Rectangle(width=unit * m, height=h, stroke_color=col, stroke_width=1.5, fill_color=col,
                      fill_opacity=0.25).move_to(P(x + unit * m / 2, y))
        t = caps(name, 11, FG, spacing=0.03).move_to(r)
        if t.width > r.width - 0.1:
            t.scale_to_fit_width(max(r.width - 0.1, 0.05))
        g.add(VGroup(r, t))
        x += unit * m
    return g


def ten_cells(x0=-4.0, y=0.0, unit=0.8, h=0.55):
    cells = VGroup(*[Rectangle(width=unit, height=h, stroke_color=STRUCT_DIM, stroke_width=1.2)
                     .move_to(P(x0 + unit * (k + 0.5), y)) for k in range(TOY_TIME)])
    ticks = VGroup(*[MathTex(str(k), font_size=18, color=FAINT).move_to(P(x0 + unit * k, y - h / 2 - 0.2))
                     for k in range(0, TOY_TIME + 1, 2)])
    return VGroup(cells, ticks)


BAR_W = 10.0


def two_second_bar(y, parts, x0=-5.0, h=0.6):
    """One real round of two seconds; parts: [(name, fraction, colour, opacity)]. Proportions schematic."""
    g = VGroup()
    x = x0
    for name, f, col, op in parts:
        r = Rectangle(width=BAR_W * f, height=h, stroke_color=col, stroke_width=1.5, fill_color=col,
                      fill_opacity=op).move_to(P(x + BAR_W * f / 2, y))
        t = caps(name, 12, FG, spacing=0.03).move_to(r)
        if t.width > r.width - 0.12:
            t.scale_to_fit_width(max(r.width - 0.12, 0.05))
        g.add(VGroup(r, t))
        x += BAR_W * f
    return g


# ---------------------------------------------------------------- the episode
class Alarm1202V4(DarkScene, NarratedScene, MovingCameraScene):
    CHAPTERS = ["The Alarm", "Houston", "The Loop", "Priorities", "The Thief", "The Pile-up", "The Restart",
                "The Landing", "Today"]

    # NIGHTLY.md 4b: silence before each line, counted from the previous clip's end (animations in between count).
    # The 0.7 s breath alone runs well above 145 WPM paced; a longer default hold lets each picture land.
    LONG_GAP = 1.6
    DATE_GAP = 1.9
    FLOW = ("Every two seconds", "Run the same round", "Then a new job", "So they sent pulses", "Contact light",
            "Three minutes later")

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

    def clear(self, *keep, run_time=0.7):
        fam = set()
        for k in keep:
            fam |= set(k.get_family())
        gone = [m for m in self.mobjects if m is not self.dots and m is not self.tracker and m not in fam]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.dark_setup()
        self.cold_open()
        self.houston()
        self.the_loop()
        self.priorities()
        self.the_thief()
        self.pile_up()
        self.restart()
        self.landing()
        self.today()

    # 0 ---------------------------------------------------------------- the puzzle first
    def cold_open(self):
        self.chapter(0)
        ground = moon_ground(y=-2.55)
        lm = lunar_module(0.75).rotate(1.0).move_to(P(-4.6, 1.6))
        fl = flame(lm, 0.75)
        ky = dsky().scale(1.05).move_to(P(3.0, 0.5))
        self.say("A computer is landing a spacecraft on the Moon. Five minutes into the descent, it flashes a "
                 "warning on the crew's display.")
        self.play(Create(ground[0]), FadeIn(ground[1]), FadeIn(lm), FadeIn(fl), run_time=1.4)
        self.play(VGroup(lm, fl).animate.shift(P(1.6, -1.0)).rotate(-0.2), FadeIn(ky, shift=LEFT * 0.2),
                  run_time=2.4, rate_func=linear)
        self.fill(VGroup(lm, fl).animate.shift(P(0.7, -0.4)), rate_func=linear)
        ky2 = dsky("1202", alarm=True).scale(1.05).move_to(ky)
        num = MathTex(r"1202", font_size=64, color=CORAL).move_to(P(3.0, 2.55))
        self.say("Its code is 1202. The crew doesn't know what it means.")
        self.play(Transform(ky, ky2), run_time=0.4)
        self.play(FadeIn(num, scale=1.15), Flash(ky2[3], color=CORAL, line_length=0.22, num_lines=14), run_time=0.8)
        self.fill(ky[6].animate.set_fill(opacity=0.22), rate_func=there_and_back)
        self.beat()

        q_abort = VGroup(caps("abort", 20, CORAL), serif("give up the landing", 16, FAINT, italic=True)) \
            .arrange(DOWN, buff=0.1).move_to(P(-3.6, -1.1))
        q_go = VGroup(caps("keep going", 20, STRUCT_ACTIVE), serif("trust the computer", 16, FAINT, italic=True)) \
            .arrange(DOWN, buff=0.1).move_to(P(0.0, -1.1))
        qm = MathTex(r"?", font_size=60, color=GOLD).move_to(P(-1.8, -1.05))
        self.say("Should they trust a computer that says it's overloaded, or abort the landing?")
        self.play(VGroup(lm, fl).animate.fade(0.65), FadeIn(q_abort, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(q_go, shift=UP * 0.1), run_time=0.6)
        self.fill(FadeIn(qm, scale=1.2))
        self.beat()

        # now the place, the date and the people
        title = VGroup(caps("Apollo 11", 26, FG), MathTex(r"20\ \text{July}\ 1969", font_size=34, color=FG)) \
            .arrange(DOWN, buff=0.14).move_to(P(-3.4, 2.3))
        t1 = VGroup(stamp_time("102:38:26"), quote("Program alarm.", 24, CORAL)).arrange(RIGHT, buff=0.25)
        t2 = VGroup(stamp_time("102:38:30"), quote("It's a 1202.", 24, CORAL)).arrange(RIGHT, buff=0.25)
        log = VGroup(t1, t2).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P(-3.3, 0.9))
        who = caps("Armstrong, from Eagle", 11, FAINT).next_to(log, DOWN, buff=0.18, aligned_edge=LEFT)
        self.say("This is Apollo 11, on the twentieth of July, 1969. Neil Armstrong and Buzz Aldrin are in the lunar "
                 "module, Eagle, and Armstrong's voice reaches Houston.")
        self.play(FadeOut(VGroup(q_abort, q_go, qm)), FadeOut(num), FadeOut(VGroup(lm, fl)),
                  FadeIn(title, shift=DOWN * 0.1), run_time=0.9)
        self.cue("This is Apollo 11, on the twentieth of July, 1969.")
        self.play(FadeIn(t1, shift=RIGHT * 0.1), FadeIn(who), run_time=0.6)
        self.fill(FadeIn(t2, shift=RIGHT * 0.1))

        clock = DecimalNumber(0, num_decimal_places=0, font_size=60, color=FG).move_to(P(-3.6, -0.9))
        unit = caps("seconds", 13, FAINT).move_to(P(-2.45, -1.05))
        tk = ValueTracker(0)
        clock.add_updater(lambda m: m.set_value(tk.get_value()))
        go = VGroup(stamp_time("102:38:53"), quote("We're go on that alarm.", 26, EMERALD)) \
            .arrange(RIGHT, buff=0.25).move_to(P(-3.0, -1.95))
        self.say("Armstrong asks Houston for a reading on the alarm. Twenty-seven seconds later, the answer comes "
                 "back. We're go on that alarm.")
        self.add(clock, unit)
        self.play(tk.animate.set_value(27), run_time=3.2, rate_func=linear)
        clock.clear_updaters()
        self.fill(FadeIn(go, shift=UP * 0.1), clock.animate.set_color(EMERALD))
        self.section_pause()

        pair = VGroup(dark_silhouette(0.42), dark_silhouette(0.42)).arrange(RIGHT, buff=0.2).move_to(P(-3.0, 0.3))
        pair_t = caps("two young engineers", 13, FG).next_to(pair, DOWN, buff=0.2)
        cp = chip(0.95).move_to(P(3.0, 0.3))
        cp_t = caps("one small computer", 13, FG).next_to(cp, DOWN, buff=0.35)
        tg = tag("silhouettes stylised, not likenesses", 11).next_to(pair_t, DOWN, buff=0.12)
        self.say("To see why go was right, we need two stories. One is about two young engineers on the ground. The "
                 "other is about how a small computer decides what to do next.")
        self.clear(run_time=0.7)
        self.play(FadeIn(pair), FadeIn(pair_t), FadeIn(tg), run_time=0.8)
        self.cue("To see why go was right, we need two stories. One is about two young engineers on the ground.")
        self.fill(FadeIn(cp), FadeIn(cp_t))
        self.section_pause()

    # 1 ---------------------------------------------------------------- Houston
    def houston(self):
        self.chapter(1)
        bales = person("Steve Bales", "guidance officer, 26").move_to(P(-3.4, 0.6))
        garman = person("Jack Garman", "computer specialist, 24").move_to(P(1.0, 0.6))
        c1 = console(2.2).next_to(bales, DOWN, buff=0.15)
        c2 = console(2.2).next_to(garman, DOWN, buff=0.15)
        loop = DashedLine(P(-2.2, 1.5), P(-0.2, 1.5), dash_length=0.08, color=STRUCT_ACTIVE, stroke_width=1.5)
        loop_t = caps("same voice loop", 10, FAINT).next_to(loop, UP, buff=0.08)
        tg = tag("silhouettes stylised, not likenesses", 11).move_to(P(4.6, -2.6))
        self.say("In Mission Control, the call belongs to the guidance officer, Steve Bales, who's twenty-six.")
        self.clear(run_time=0.6)
        self.play(FadeIn(bales), FadeIn(c1), FadeIn(tg), run_time=0.9)
        self.fill(Indicate(bales[1], color=FG, scale_factor=1.05))
        self.say("In a back room, his computer specialist, Jack Garman, is listening in. Garman is twenty-four.")
        self.play(FadeIn(garman), FadeIn(c2), run_time=0.9)
        self.fill(Create(loop), FadeIn(loop_t))

        sim = VGroup(caps("practice landing", 14, FG), MathTex(r"5\ \text{July}\ 1969", font_size=30, color=FG)) \
            .arrange(DOWN, buff=0.1).move_to(P(4.6, 2.2))
        k1201 = dsky("1201", alarm=True).scale(0.6).move_to(P(4.6, 0.3))
        self.say("Fifteen days earlier, they'd been in exactly this spot, in a practice landing. The training team "
                 "slipped an alarm into the run, a 1201.")
        self.play(FadeIn(sim, shift=DOWN * 0.1), run_time=0.7)
        self.cue("Fifteen days earlier, they'd been in exactly this spot, in a practice landing.")
        self.fill(FadeIn(k1201, scale=0.9))
        ab = VGroup(caps("abort", 22, CORAL), serif("the wrong call", 16, CORAL, italic=True)).arrange(DOWN, buff=0.08) \
            .move_to(P(4.6, -1.35))
        self.say("Bales didn't know what it meant, so to be safe, he called an abort. It was the wrong call. The alarm "
                 "wasn't dangerous, and a good landing was thrown away.")
        self.play(Indicate(bales[0], color=CORAL, scale_factor=1.03), run_time=0.8)
        self.fill(FadeIn(ab, shift=UP * 0.1))

        lst = VGroup(caps("program alarms", 13, FG),
                     mono("1201  executive overflow  ...", 13), mono("1202  executive overflow  ...", 13),
                     mono("....  ....", 13, FAINT)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        frame = SurroundingRectangle(lst, buff=0.22, color=STRUCT_ACTIVE, stroke_width=1.2, corner_radius=0.05)
        sheet = VGroup(frame, lst).move_to(P(4.4, 0.2))
        recon = tag("our reconstruction, not his sheet", 11).next_to(sheet, DOWN, buff=0.12)
        self.say("Flight director Gene Kranz had them go through every alarm the computer could raise. Garman wrote "
                 "the list by hand, with what to do for each one.")
        self.play(FadeOut(VGroup(sim, k1201, ab)), run_time=0.6)
        self.fill(Create(frame), Write(lst, run_time=2.0), FadeIn(recon))
        self.section_pause()

        ky = dsky("1202", alarm=True).scale(0.62).move_to(P(4.4, 2.35))
        hl = SurroundingRectangle(lst[2], buff=0.06, color=CORAL, stroke_width=1.5)
        rule = VGroup(quote("If it doesn't recur too often,", 18, FG), quote("we're fine.", 18, FG)) \
            .arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(sheet, DOWN, buff=0.45).shift(LEFT * 0.2)
        co = callout("executive overflow", CORAL, 26).move_to(P(-1.2, -2.55))
        self.say("So now, as 1202 comes down from the Moon, Garman checks his list. Executive overflow. If it doesn't "
                 "recur too often, we're fine.")
        self.play(FadeIn(ky, shift=DOWN * 0.2), FadeOut(recon), run_time=0.7)
        self.play(Create(hl), run_time=0.5)
        self.cue("So now, as 1202 comes down from the Moon, Garman checks his list.")
        self.play(FadeIn(co), run_time=0.5)
        self.fill(FadeIn(rule, shift=UP * 0.1))
        go = quote("We're go on that, Flight.", 24, EMERALD).move_to(P(-3.4, 2.65))
        self.say("Bales makes the call. We're go on that, Flight.")
        self.play(FadeOut(co), FadeIn(go, shift=DOWN * 0.1), run_time=0.7)
        self.fill(Indicate(go, color=EMERALD, scale_factor=1.05))
        self.beat()
        q = serif("What is an executive overflow?", 34, FG).move_to(P(0, 0.4))
        q2 = serif("And why was it safe to carry on?", 26, FAINT, italic=True).next_to(q, DOWN, buff=0.3)
        self.say("But what is an executive overflow? And why was it safe to carry on?")
        self.clear(run_time=0.7)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.7)
        self.fill(FadeIn(q2))
        self.section_pause()

    # 2 ---------------------------------------------------------------- the two-second loop
    def the_loop(self):
        self.chapter(2)
        ground = moon_ground(y=-2.5)
        path = VMobject(stroke_color=STRUCT_DIM, stroke_width=1.5).set_points_smoothly(
            [P(-6.2, 2.4), P(-3.5, 1.7), P(-0.5, 0.4), P(1.8, -1.3), P(2.6, -2.3)])
        lm = lunar_module(0.55).rotate(1.2).move_to(path.point_from_proportion(0.05))
        v = Arrow(ORIGIN, RIGHT * 1.4, buff=0, color=FG, stroke_width=3, max_tip_length_to_length_ratio=0.15)
        v.add_updater(lambda m: m.put_start_and_end_on(lm.get_center() + RIGHT * 0.55,
                                                       lm.get_center() + RIGHT * 1.9))
        vt = caps("sideways, very fast", 11, FG)
        vt.add_updater(lambda m: m.next_to(v, UP, buff=0.08))
        self.say("Start with the job. Eagle is falling towards the Moon and moving sideways very fast. One engine has "
                 "to take away almost all of that speed, on fuel that lasts only minutes.")
        self.clear(run_time=0.6)
        self.play(Create(ground[0]), FadeIn(ground[1]), Create(path), FadeIn(lm), run_time=1.2)
        self.add(v, vt)
        self.play(FadeIn(v), FadeIn(vt), run_time=0.4)
        a = ValueTracker(0.05)
        lm.add_updater(lambda m: m.move_to(path.point_from_proportion(a.get_value())))
        self.fill(a.animate.set_value(0.42), rate_func=linear)
        lm.clear_updaters()
        v.clear_updaters()
        vt.clear_updaters()

        steps = ["measure", "work out", "decide", "command"]
        R = 1.45
        ctr = P(2.6, 0.55)
        nodes = VGroup()
        for i, s_ in enumerate(steps):
            ang = PI / 2 - i * PI / 2
            pos = ctr + R * np.array([np.cos(ang), np.sin(ang), 0])
            nodes.add(VGroup(Circle(radius=0.5, stroke_color=STRUCT_DIM, stroke_width=1.5, fill_color=DARK_BG,
                                    fill_opacity=1).move_to(pos), caps(s_, 11, FG).move_to(pos)))
        ring = Circle(radius=R, color=STRUCT_DIM, stroke_width=1.2).move_to(ctr)
        two = MathTex(r"2\ \text{s}", font_size=40, color=FG).move_to(ctr)
        self.say("That's far too much arithmetic to do by hand, so the computer runs a loop, all the way down.")
        self.play(VGroup(ground, path, lm, v, vt).animate.fade(0.75), run_time=0.6)
        self.play(Create(ring), LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.2), FadeIn(two), run_time=1.6)
        dot = glow_dot(ring.point_from_proportion(0), STRUCT_ACTIVE, 0.07)
        self.add(dot)
        self.fill(MoveAlongPath(dot, ring.copy().rotate(PI / 2, about_point=ctr).reverse_direction()),
                  rate_func=linear)

        def light(i):
            return nodes[i][0].animate.set_stroke(STRUCT_ACTIVE, width=2.5)

        self.say("Every two seconds, it measures how the spacecraft has been pushed. It works out where they are and "
                 "how fast they're going. Then it decides how to point the engine and how hard to fire it.")
        loop_path = ring.copy().rotate(PI / 2, about_point=ctr).reverse_direction()
        self.play(light(0), MoveAlongPath(dot, loop_path), run_time=2.0, rate_func=linear)
        self.play(light(1), MoveAlongPath(dot, loop_path), run_time=2.0, rate_func=linear)
        self.play(light(2), light(3), MoveAlongPath(dot, loop_path), run_time=2.0, rate_func=linear)
        self.fill(MoveAlongPath(dot, loop_path), rate_func=linear)

        team = VGroup(caps("M.I.T.", 16, FG), serif("a team under the direction of", 15, FAINT, italic=True),
                      serif("Margaret Hamilton", 22, FG)).arrange(DOWN, buff=0.1).move_to(P(-3.6, 1.9))
        serv = VGroup(serif("SERVICER", 40, STRUCT_ACTIVE), caps("the biggest job in the loop", 11, FAINT)) \
            .arrange(DOWN, buff=0.12).move_to(P(-3.6, -0.3))
        self.say("The software was written at M.I.T., by a team under the direction of Margaret Hamilton. The biggest "
                 "job in that loop has a name. SERVICER.")
        self.play(FadeOut(VGroup(ground, path, lm, v, vt)), FadeIn(team, shift=DOWN * 0.1), run_time=0.8)
        self.cue("The software was written at M.I.T., by a team under the direction of Margaret Hamilton. The biggest "
                 "job in that loop has a name.")
        self.play(FadeIn(serv[0], scale=1.1), run_time=0.5)
        self.fill(FadeIn(serv[1]), ring.animate.set_stroke(STRUCT_ACTIVE, width=2.4))
        self.section_pause()

        cp = chip(1.3).move_to(P(-3.4, 0.4))
        cpt = VGroup(caps("Apollo Guidance Computer", 13, FG), caps("one processor", 11, FAINT)) \
            .arrange(DOWN, buff=0.08).next_to(cp, DOWN, buff=0.4)
        cyc = MathTex(r"11.7\ \mu\text{s}", font_size=40, color=FG).move_to(P(2.6, 1.6))
        cyc_t = caps("one trip to memory", 11, FAINT).next_to(cyc, DOWN, buff=0.12)
        self.say("Now the machine itself. The Apollo Guidance Computer has one processor, so it can only do one thing "
                 "at a time. One trip to its memory takes about twelve millionths of a second.")
        self.clear(run_time=0.6)
        self.play(FadeIn(cp), FadeIn(cpt), run_time=0.9)
        self.cue("Now the machine itself. The Apollo Guidance Computer has one processor, so it can only do one thing "
                 "at a time.")
        self.fill(Write(cyc), FadeIn(cyc_t))
        adds = MathTex(r"\approx 40\,000", r"\ \text{additions a second}", font_size=34, color=FG).move_to(P(2.6, 0.2))
        mem = MathTex(r"2048", r"\ \text{words to write on}", font_size=34, color=FG).move_to(P(2.6, -1.0))
        pad = VGroup(*[Rectangle(width=0.16, height=0.1, stroke_color=STRUCT_DIM, stroke_width=0.6)
                       for _ in range(64)]).arrange_in_grid(4, 16, buff=0.03).move_to(P(2.6, -1.85))
        self.say("That's roughly forty thousand additions a second. And it has just two thousand and forty-eight "
                 "words of memory it can write to.")
        self.play(FadeIn(adds, shift=UP * 0.1), run_time=0.7)
        self.cue("That's roughly forty thousand additions a second.")
        self.play(FadeIn(mem, shift=UP * 0.1), run_time=0.6)
        self.fill(LaggedStart(*[FadeIn(c) for c in pad], lag_ratio=0.02))
        self.beat()
        q = serif("How does one processor share its time?", 30, FG).move_to(P(1.2, 2.9))
        self.say("So how does one processor share its time between many jobs, without losing the one that matters "
                 "most?")
        self.play(VGroup(adds, mem, pad, cyc, cyc_t).animate.fade(0.7), run_time=0.6)
        self.fill(FadeIn(q, shift=DOWN * 0.1), cp[0].animate.set_stroke(GOLD, width=2.2))
        self.section_pause()

    # 3 ---------------------------------------------------------------- priorities: the clerk and the waiting room
    def priorities(self):
        self.chapter(3)
        clerk = dark_silhouette(0.42).move_to(P(4.3, 1.4))
        desk = Line(P(3.4, 0.55), P(5.2, 0.55), color=STRUCT_ACTIVE, stroke_width=2)
        clerk_t = caps("one clerk", 12, FG).next_to(desk, DOWN, buff=0.15)
        names = ["guidance", "steering", "engine", "display"]
        cards = VGroup(*[job_card(n) for n in names]).arrange(DOWN, buff=0.16).move_to(P(-4.6, 0.9))
        tg = tag("toy example", 11).move_to(P(-4.6, 2.75))
        self.say("Picture an office with one clerk, and a waiting room. Every job is a visitor, and the clerk can only "
                 "see one visitor at a time.")
        self.clear(run_time=0.6)
        self.play(FadeIn(clerk), Create(desk), FadeIn(clerk_t), FadeIn(tg), run_time=0.9)
        self.fill(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in cards], lag_ratio=0.25))

        cells = ten_cells(x0=-4.0, y=-1.55, unit=0.8)
        rnd = caps("one round: ten minutes", 12, FAINT).next_to(cells, UP, buff=0.12).align_to(cells, LEFT)
        bar = minute_bar([("guidance", 3, STRUCT_ACTIVE), ("steering", 2, STRUCT_ACTIVE), ("engine", 2, STRUCT_ACTIVE),
                          ("display", 2, FG)], x0=-4.0, y=-1.55)
        spare = Rectangle(width=0.8, height=0.55, stroke_color=EMERALD, stroke_width=1.5).move_to(P(-4.0 + 9.4 * 0.8 - 0.32 * 0 + 0.0, -1.55))
        spare.move_to(P(-4.0 + 0.8 * 9.5, -1.55))
        spare_t = caps("spare", 10, EMERALD).next_to(spare, UP, buff=0.08)
        self.say("Let's make it small. Each round, the clerk has ten minutes. Guidance needs three minutes, steering "
                 "two, the engine two, and the display two. That leaves one minute spare.")
        self.play(FadeIn(cells), FadeIn(rnd), run_time=0.7)
        self.cue("Let's make it small. Each round, the clerk has ten minutes.")
        for k in range(4):
            self.play(TransformFromCopy(cards[k], bar[k]), run_time=0.75)
        self.cue("Let's make it small. Each round, the clerk has ten minutes. Guidance needs three minutes, steering "
                 "two, the engine two, and the display two.")
        self.fill(Create(spare), FadeIn(spare_t))

        sur = job_card("surprise", color=VIOLET).next_to(cards, DOWN, buff=0.16)
        fifo = caps("first come, first served", 14, FG).move_to(P(1.0, 2.55))
        self.say("The simplest rule is first come, first served. It's fair. Now add one surprise visitor who needs two "
                 "minutes.")
        self.play(FadeIn(fifo), FadeOut(bar), FadeOut(spare), FadeOut(spare_t), run_time=0.7)
        self.cue("The simplest rule is first come, first served. It's fair.")
        self.fill(FadeIn(sur, shift=RIGHT * 0.2))
        allc = {n: c for n, c in zip(names, cards)} | {"surprise": sur}
        order = FCFS_ORDER
        fbar = minute_bar([(n, _costs[n], JOB_COL[n]) for n in FCFS_DONE], x0=-4.0, y=-1.55)
        late = job_card("guidance", w=2.0, color=CORAL).move_to(P(4.3, -1.55))
        late_t = caps("out of time", 11, CORAL).next_to(late, UP, buff=0.1)
        self.say("If the display and the surprise happen to arrive first, everyone else gets pushed back. And the job "
                 "that steers the spacecraft runs out of time.")
        for n, b in zip(FCFS_DONE, fbar):
            self.play(TransformFromCopy(allc[n], b), run_time=0.55)
        self.play(TransformFromCopy(allc["guidance"], late), run_time=0.6)
        self.fill(FadeIn(late_t), Indicate(late, color=CORAL, scale_factor=1.06))
        self.beat()

        badges = VGroup(*[job_card(n, prio=_prio[n], color=JOB_COL[n]).move_to(allc[n]) for n in names + ["surprise"]])
        laning = VGroup(serif("Hal Laning", 22, FG), caps("M.I.T.", 11, FAINT)).arrange(DOWN, buff=0.06) \
            .move_to(P(1.0, 1.7))
        co = callout("priority", GOLD, 28).move_to(P(1.0, 0.8))
        self.say("In the early days at M.I.T., Hal Laning wrote a better rule for this computer. Every job carries a "
                 "priority, and the clerk always sees the most important visitor who's waiting.")
        self.play(FadeOut(VGroup(fbar, late, late_t, fifo)), FadeIn(laning, shift=DOWN * 0.1), run_time=0.8)
        self.cue("In the early days at M.I.T., Hal Laning wrote a better rule for this computer.")
        self.play(*[Transform(allc[n], b) for n, b in zip(names + ["surprise"], badges)], FadeIn(co), run_time=1.0)
        sorted_col = VGroup(*[allc[n] for n in PRIO_ORDER])        # the column re-sorts itself by priority
        self.fill(sorted_col.animate.arrange(DOWN, buff=0.16).move_to(P(-4.6, 0.6)))

        pbar = minute_bar([(n, _costs[n], JOB_COL[n]) for n in PRIO_DONE], x0=-4.0, y=-1.55)
        wait = job_card("display", w=1.8, color=FG).move_to(P(4.3, -1.55))
        wait_t = caps("waits", 11, FAINT).next_to(wait, UP, buff=0.1)
        self.say("Run the same round again. Guidance goes first, then steering and the engine, then the surprise. "
                 "Under too much load, it's the least important job, the display, that waits.")
        self.play(FadeOut(co), run_time=0.3)
        for n, b in zip(PRIO_DONE, pbar):
            self.play(TransformFromCopy(allc[n], b), run_time=0.55)
        self.fill(TransformFromCopy(allc["display"], wait), FadeIn(wait_t))
        self.wait(0.4)
        self.play(Indicate(pbar[0], color=EMERALD, scale_factor=1.04), wait.animate.set_opacity(0.5), run_time=0.8)
        self.section_pause()

        # setting work aside needs memory: core sets, eight chairs
        chairs = chair_row(8, center=P(0.6, -1.75))
        ch_t = caps("the waiting room", 12, FAINT).next_to(chairs, UP, buff=0.18)
        note = VGroup(mono("where it stopped", 13, FG), mono("the numbers it was using", 13, FG)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        nbox = SurroundingRectangle(note, buff=0.15, color=STRUCT_ACTIVE, stroke_width=1.2, corner_radius=0.05)
        notes = VGroup(nbox, note).move_to(P(1.2, 1.0))
        self.say("If a more important visitor walks in, the clerk sets the current job aside for later. But setting a "
                 "job aside needs memory, to note where it stopped and the numbers it was using.")
        self.play(FadeOut(VGroup(pbar, wait, wait_t, cells, rnd, laning)), run_time=0.6)
        self.play(Indicate(allc["guidance"], color=STRUCT_ACTIVE), allc["engine"].animate.shift(RIGHT * 0.5),
                  run_time=0.9)
        self.cue("If a more important visitor walks in, the clerk sets the current job aside for later.")
        self.fill(Create(nbox), FadeIn(note))
        co2 = callout("core set", GOLD, 28).move_to(P(1.2, 1.95))
        eight = MathTex(r"8", font_size=44, color=FG).next_to(chairs, RIGHT, buff=0.35)
        self.say("Each waiting job gets a small block for those notes, called a core set. With so little memory, there "
                 "are only eight of them. Eight chairs in the waiting room.")
        self.play(FadeIn(co2), run_time=0.5)
        self.cue("Each waiting job gets a small block for those notes, called a core set. With so little memory, there "
                 "are only eight of them.")
        self.play(FadeIn(ch_t), LaggedStart(*[FadeIn(c, scale=0.9) for c in chairs], lag_ratio=0.1), FadeIn(eight),
                  run_time=1.2)
        per = tag("per Eyles; one account says seven", 11).next_to(eight, DOWN, buff=0.12)
        self.fill(FadeIn(per))

        vac = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.95, height=0.42, stroke_color=STRUCT_DIM,
                                        stroke_width=1.4) for _ in range(5)]).arrange(RIGHT, buff=0.12) \
            .move_to(P(0.6, -0.65))
        vac_t = caps("bigger scratch areas: five", 11, FAINT).next_to(vac, UP, buff=0.12)
        self.say("Heavier jobs also need a bigger scratch area, and there are only five of those. If every chair is "
                 "taken when a new job arrives, the computer can't even begin it.")
        self.play(FadeOut(VGroup(notes, co2)), FadeIn(vac), FadeIn(vac_t), run_time=0.9)
        self.cue("Heavier jobs also need a bigger scratch area, and there are only five of those.")
        seats = VGroup(*[seat(c, STRUCT_ACTIVE) for c in chairs])
        self.play(LaggedStart(*[FadeIn(s_) for s_ in seats], lag_ratio=0.15), run_time=1.4)
        nj = job_card("new job", w=1.5, color=CORAL).move_to(P(5.3, -1.75))
        self.fill(FadeIn(nj, shift=LEFT * 0.3))
        c1202 = VGroup(MathTex(r"1202", font_size=40, color=CORAL), caps("no core set free", 11, CORAL)) \
            .arrange(DOWN, buff=0.08).move_to(P(-1.0, 1.35))
        c1201 = VGroup(MathTex(r"1201", font_size=40, color=CORAL), caps("no scratch area free", 11, CORAL)) \
            .arrange(DOWN, buff=0.08).move_to(P(2.15, 1.35))
        co3 = callout("executive overflow", CORAL, 26).move_to(P(0.8, 2.65))
        self.say("That's an executive overflow. With no core set free, the alarm is 1202. With no scratch area free, "
                 "it's 1201.")
        self.play(FadeIn(co3), Wiggle(nj, scale_value=1.08), run_time=0.9)
        self.cue("That's an executive overflow. With no core set free, the alarm is 1202.")
        self.play(FadeIn(c1202, shift=UP * 0.1), run_time=0.5)
        self.fill(FadeIn(c1201, shift=UP * 0.1))
        self.say("So the whole landing comes down to one thing. Each two-second loop has to finish inside its two "
                 "seconds.")
        self.play(FadeOut(VGroup(co3, c1201, c1202, per)), seats.animate.set_opacity(0.0), nj.animate.set_opacity(0.0),
                  run_time=0.7)
        two = MathTex(r"\text{finish inside } 2\ \text{s}", font_size=40, color=FG).move_to(P(0.6, 1.6))
        self.fill(FadeIn(two), Circumscribe(two, color=GOLD, buff=0.15))
        self.section_pause()

    # 4 ---------------------------------------------------------------- the thief
    def the_thief(self):
        self.chapter(4)
        base = [("SERVICER", 0.58, STRUCT_ACTIVE, 0.3), ("other jobs", 0.32, FAINT, 0.25)]
        bar = two_second_bar(1.2, base + [("spare", 0.10, EMERALD, 0.15)])
        ends = VGroup(MathTex(r"0", font_size=26, color=FAINT).next_to(bar, LEFT, buff=0.15),
                      MathTex(r"2\ \text{s}", font_size=26, color=FAINT).next_to(bar, RIGHT, buff=0.15))
        sch = tag("one round, proportions schematic", 11).next_to(bar, UP, buff=0.2).align_to(bar, LEFT)
        self.say("Here's one real round of two seconds. SERVICER takes the biggest share, the smaller jobs take most "
                 "of the rest, and a sliver is spare.")
        self.clear(run_time=0.6)
        self.play(FadeIn(ends), FadeIn(sch), run_time=0.4)
        for seg in bar:
            self.play(GrowFromEdge(seg, LEFT), run_time=0.8)
        self.fill(Indicate(bar[2], color=EMERALD, scale_factor=1.08))

        sp = VGroup(MathTex(r"> 15\%", font_size=34, color=FG), MathTex(r"\approx 13\%", font_size=34, color=FG),
                    MathTex(r"\le 10\%", font_size=34, color=EMERALD)).arrange(RIGHT, buff=0.9).move_to(P(0, -0.3))
        sp_t = VGroup(caps("early in the descent", 10, FAINT), caps("then", 10, FAINT),
                      caps("one extra display running", 10, FAINT))
        for t_, m_ in zip(sp_t, sp):
            t_.next_to(m_, DOWN, buff=0.15)
        src = tag("spare time, per Don Eyles", 11).next_to(sp_t, DOWN, buff=0.25)
        self.say("Don Eyles, one of the young programmers who wrote that software, puts the spare time at over fifteen "
                 "percent early on, then about thirteen. With one extra display running, it was ten percent or less.")
        self.play(FadeIn(sp[0]), FadeIn(sp_t[0]), FadeIn(src), run_time=0.6)
        self.cue("Don Eyles, one of the young programmers who wrote that software, puts the spare time at over fifteen "
                 "percent early on, then about thirteen.")
        self.play(FadeIn(sp[1]), FadeIn(sp_t[1]), run_time=0.5)
        bar_small = two_second_bar(1.2, [("SERVICER", 0.58, STRUCT_ACTIVE, 0.3), ("other jobs", 0.32, FAINT, 0.25),
                                         ("display", 0.03, FG, 0.25), ("spare", 0.07, EMERALD, 0.15)])
        self.fill(FadeIn(sp[2]), FadeIn(sp_t[2]), Transform(bar, bar_small))
        self.say("Ten percent. That's the whole safety margin. And something was about to steal it.")
        self.play(FadeOut(VGroup(sp[:2], sp_t[:2], src)), run_time=0.5)
        self.fill(Circumscribe(bar[3], color=GOLD, buff=0.08))
        self.section_pause()

        # how a computer feels the world: pulses and cycle stealing
        wheel = VGroup(Circle(radius=0.75, color=STRUCT_ACTIVE, stroke_width=1.6),
                       *[Line(P(0.62 * np.cos(a), 0.62 * np.sin(a)), P(0.75 * np.cos(a), 0.75 * np.sin(a)),
                              color=STRUCT_ACTIVE, stroke_width=1.2) for a in np.linspace(0, TAU, 24, endpoint=False)],
                       Line(ORIGIN, P(0, 0.6), color=FG, stroke_width=2)).move_to(P(-4.6, -1.2))
        wheel_t = caps("a sensor", 11, FAINT).next_to(wheel, DOWN, buff=0.15)
        wire = Line(P(-3.75, -1.2), P(0.2, -1.2), color=STRUCT_DIM, stroke_width=1.5)
        reg = VGroup(RoundedRectangle(corner_radius=0.05, width=1.6, height=0.7, stroke_color=STRUCT_ACTIVE,
                                      stroke_width=1.5), ).move_to(P(1.1, -1.2))
        cnt = Integer(0, font_size=34, color=FG).move_to(reg)
        reg_t = caps("counter in memory", 11, FAINT).next_to(reg, DOWN, buff=0.15)
        ang = ValueTracker(0)
        wheel_base = wheel.copy()

        def spin(m):
            m.become(wheel_base.copy().rotate(-ang.get_value(), about_point=wheel_base.get_center()))
        wheel.add_updater(spin)
        cnt.add_updater(lambda m: m.set_value(int(ang.get_value() / (TAU / 24))))
        pulses = always_redraw(lambda: VGroup(*[
            Dot(P(-3.75 + ((ang.get_value() / (TAU / 24) - k) * 0.9) % 3.95, -1.2), radius=0.05, color=GOLD)
            for k in range(5)]))
        self.say("To catch the thief, we first need to know how a computer feels the world. Many sensors don't send "
                 "numbers. They send pulses, one for each tiny step that the thing they're watching moves.")
        self.play(bar.animate.scale(0.8).move_to(P(0.4, 2.3)), FadeOut(VGroup(sp[2], sp_t[2], ends, sch)),
                  run_time=0.8)
        self.play(FadeIn(wheel), FadeIn(wheel_t), Create(wire), FadeIn(reg), FadeIn(cnt), FadeIn(reg_t), run_time=0.9)
        self.cue("To catch the thief, we first need to know how a computer feels the world. Many sensors don't send "
                 "numbers.")
        self.add(pulses)
        self.fill(ang.animate.set_value(TAU * 0.75), rate_func=linear)

        tl = VGroup(*[Rectangle(width=0.36, height=0.32, stroke_color=STRUCT_ACTIVE, stroke_width=1, fill_color=STRUCT_ACTIVE,
                                fill_opacity=0.25) for _ in range(14)]).arrange(RIGHT, buff=0.04).move_to(P(2.0, 0.55))
        tl_t = caps("the program's instructions", 10, FAINT).next_to(tl, UP, buff=0.1)
        steals = VGroup(*[Rectangle(width=0.1, height=0.32, stroke_width=0, fill_color=CORAL, fill_opacity=0.9)
                          .move_to(tl[k].get_right() + RIGHT * 0.02) for k in (1, 3, 4, 6, 8, 9, 11)])
        self.say("The hardware counts these pulses for the software. Each pulse makes the computer pause between two "
                 "instructions, add one to a counter, and carry on. The programs just get a little less time.")
        self.play(FadeIn(tl), FadeIn(tl_t), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(s_, scale=0.5) for s_ in steals], lag_ratio=0.25),
                  ang.animate.set_value(TAU * 1.6), run_time=3.0, rate_func=linear)
        self.fill(ang.animate.set_value(TAU * 2.1), rate_func=linear)
        co = callout("cycle stealing", CORAL, 28).move_to(P(-4.0, 1.1))
        cost = MathTex(r"11.7\ \mu\text{s}", r"\ \text{each}", font_size=32, color=CORAL).next_to(steals, DOWN, buff=0.35)
        self.say("Engineers call this cycle stealing. Each count costs one trip to memory, about twelve millionths of "
                 "a second.")
        self.play(ang.animate.set_value(TAU * 2.4), FadeIn(co), run_time=1.2, rate_func=linear)
        self.cue("Engineers call this cycle stealing.")
        self.fill(FadeIn(cost, shift=UP * 0.1), ang.animate.set_value(TAU * 2.9), rate_func=linear)
        wheel.clear_updaters()
        cnt.clear_updaters()
        self.remove(pulses)
        self.section_pause()

        # the rendezvous radar
        lm = lunar_module(1.2).move_to(P(-3.6, -0.3))
        dish = radar_dish(0.75).move_to(lm[6].get_center() + P(0.55, 0.6))
        rr = VGroup(caps("rendezvous radar", 13, FG), serif("for the way back up", 15, FAINT, italic=True)) \
            .arrange(DOWN, buff=0.06).move_to(P(-0.5, 2.0))
        arrow = Arrow(rr.get_left() + LEFT * 0.1, dish.get_right() + RIGHT * 0.05, buff=0.1, color=STRUCT_ACTIVE,
                      stroke_width=2, max_tip_length_to_length_ratio=0.12)
        on = VGroup(caps("left on during the landing", 11, FG), serif("ready in case of an abort", 15, FAINT,
                                                                       italic=True)).arrange(DOWN, buff=0.06) \
            .move_to(P(-0.5, 0.9))
        self.say("Now meet the suspect, the rendezvous radar. It was meant for the trip back up, but during the landing "
                 "it was left switched on, ready in case of an abort.")
        self.play(FadeOut(VGroup(wheel, wheel_t, wire, reg, cnt, reg_t, tl, tl_t, steals, co, cost)),
                  bar.animate.set_opacity(0.0), run_time=0.7)
        self.play(FadeIn(lm), FadeIn(dish), run_time=0.8)
        self.play(FadeIn(rr), GrowArrow(arrow), run_time=0.8)
        self.cue("Now meet the suspect, the rendezvous radar.")
        self.fill(FadeIn(on, shift=UP * 0.1))

        arc1 = Arc(radius=0.55, start_angle=-0.2, angle=1.2, color=GOLD, stroke_width=2).move_to(dish.get_center() + P(0.1, -0.5))
        arc2 = Arc(radius=0.4, start_angle=PI / 2, angle=1.1, color=STRUCT_ACTIVE, stroke_width=2).move_to(dish.get_center() + P(-0.5, 0.1))
        a_t = VGroup(caps("left and right", 10, FG), caps("up and down", 10, FG)).arrange(DOWN, buff=0.1, aligned_edge=LEFT) \
            .move_to(P(-0.4, -0.4))
        self.say("Two devices measured which way its antenna was pointing, and they reported to the computer in "
                 "exactly these pulses.")
        self.play(FadeOut(on), Create(arc1), Create(arc2), FadeIn(a_t), run_time=1.0)
        self.fill(Rotate(dish[1], 0.25, about_point=dish[1].get_left()), rate_func=there_and_back)

        ax = Axes(x_range=[0, 2.6, 1], y_range=[-1.2, 1.2, 1], x_length=4.8, y_length=1.5, tips=False,
                  axis_config={"stroke_color": STRUCT_DIM, "stroke_width": 1}).move_to(P(3.6, 0.1))
        ph = ValueTracker(0.0)
        w1 = always_redraw(lambda: ax.plot(lambda t: np.sin(TAU * t), x_range=[0, 2.6], color=FG, stroke_width=2))
        w2 = always_redraw(lambda: ax.plot(lambda t: np.sin(TAU * t - ph.get_value()), x_range=[0, 2.6],
                                           color=STRUCT_ACTIVE, stroke_width=2))
        lab = VGroup(caps("computer: 800 hertz", 10, FG), caps("radar electronics: 800 hertz", 10, STRUCT_ACTIVE)) \
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(ax, UP, buff=0.2)
        self.say("The radar electronics and the computer both ran on eight hundred hertz power. The design document "
                 "said the two supplies had to match in frequency. It didn't say they also had to be in step.")
        self.play(FadeOut(VGroup(rr, arrow)), Create(ax), FadeIn(lab), run_time=0.8)
        self.add(w1, w2)
        same = VGroup(caps("same frequency", 11, EMERALD), caps("in step?", 11, FAINT)).arrange(RIGHT, buff=0.6) \
            .next_to(ax, DOWN, buff=0.25)
        self.cue("The radar electronics and the computer both ran on eight hundred hertz power. The design document "
                 "said the two supplies had to match in frequency.")
        self.play(FadeIn(same[0]), run_time=0.4)
        self.fill(FadeIn(same[1]))
        notstep = caps("out of step", 11, CORAL).move_to(same[1])
        self.say("On Apollo 11, they were out of step. The devices measuring the antenna's angles mistook that "
                 "mismatch for movement. To them, the antenna never stopped moving.")
        self.play(ph.animate.set_value(1.3), Transform(same[1], notstep), run_time=1.4)
        jit = ValueTracker(0)
        dish_base = dish[1].copy()
        dish[1].add_updater(lambda m: m.become(dish_base.copy().rotate(0.06 * np.sin(jit.get_value() * 9),
                                                                         about_point=dish_base.get_left())))
        self.fill(jit.animate.set_value(6), rate_func=linear)

        rate = MathTex(r"6400", r"\ \text{pulses a second, each}", font_size=30, color=CORAL).move_to(P(3.2, -2.2))
        self.say("So they sent pulses nearly all the time, at their top rate. That's six thousand four hundred a second, "
                 "for each angle.")
        stream = always_redraw(lambda: VGroup(*[
            Dot(P(-1.0 + ((jit.get_value() * 1.6 - k * 0.35) % 3.2), -1.55), radius=0.04, color=CORAL)
            for k in range(9)]))
        self.add(stream)
        self.play(jit.animate.set_value(9), run_time=1.6, rate_func=linear)
        self.fill(FadeIn(rate, shift=UP * 0.1), jit.animate.set_value(12), rate_func=linear)
        dish[1].clear_updaters()
        self.remove(stream)
        self.section_pause()

        # the arithmetic of the theft, reconciled
        eq = MathTex(r"2", r"\times", r"6400", r"\times", r"11.7\ \mu\text{s}", r"=", r"0.150\ \text{s}",
                     font_size=42, color=FG).move_to(P(0, 1.9))
        eq[6].set_color(CORAL)
        per_s = caps("of every second", 12, CORAL).next_to(eq[6], DOWN, buff=0.12)
        self.say("Let's add it up. Two angles, each sending six thousand four hundred pulses a second, and each pulse "
                 "costing twelve millionths of a second. At the very top rate, that's fifteen percent of every second, "
                 "gone.")
        self.clear(run_time=0.7)
        self.play(Write(eq[0]), run_time=0.5)
        self.play(Write(eq[1:3]), run_time=0.7)
        self.play(Write(eq[3:5]), run_time=0.7)
        self.cue("Let's add it up. Two angles, each sending six thousand four hundred pulses a second, and each pulse "
                 "costing twelve millionths of a second.")
        self.fill(Write(eq[5:]), FadeIn(per_s))

        rows = VGroup(
            VGroup(MathTex(r"15.0\%", font_size=34, color=CORAL), caps("ceiling, at the top rate (our arithmetic)", 11, FG)),
            VGroup(MathTex(r"13\%", font_size=34, color=CORAL), caps("Eyles's team's working figure, at the time", 11, FG)),
            VGroup(MathTex(r"\le 13.36\%", font_size=34, color=CORAL), caps("Grumman's tests afterwards", 11, FG)))
        for r_ in rows:
            r_.arrange(RIGHT, buff=0.35)
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(P(0, -0.5))
        self.say("That's the ceiling. Eyles's team, working it out at the time, used thirteen percent, and tests by "
                 "Grumman afterwards found at most just over thirteen.")
        self.play(FadeIn(rows[0], shift=UP * 0.1), run_time=0.6)
        self.cue("That's the ceiling. Eyles's team, working it out at the time, used thirteen percent,")
        self.play(FadeIn(rows[1], shift=UP * 0.1), run_time=0.6)
        self.fill(FadeIn(rows[2], shift=UP * 0.1))

        final = two_second_bar(-0.4, [("SERVICER", 0.58, STRUCT_ACTIVE, 0.3), ("other jobs", 0.32, FAINT, 0.25),
                                      ("display", 0.03, FG, 0.25), ("spare", 0.07, EMERALD, 0.15)], x0=-5.6)
        theft = VGroup(Rectangle(width=BAR_W * 0.13, height=0.6, stroke_color=CORAL, stroke_width=1.5,
                                 fill_color=CORAL, fill_opacity=0.3),
                       hatch_rect(-BAR_W * 0.065, -0.3, BAR_W * 0.065, 0.3, step=0.1, color=CORAL, opacity=0.7))
        theft.move_to(P(-5.6 + BAR_W * 0.065, -1.3))
        th_t = caps("stolen", 11, CORAL).next_to(theft, DOWN, buff=0.1)
        end_line = DashedLine(P(-5.6 + BAR_W, 0.3), P(-5.6 + BAR_W, -2.1), dash_length=0.08, color=FG, stroke_width=1.5)
        end_t = MathTex(r"2\ \text{s}", font_size=26, color=FG).next_to(end_line, UP, buff=0.08)
        self.say("Ten percent spare. About thirteen percent stolen. The loop no longer fits in its two seconds.")
        self.play(FadeOut(VGroup(rows, per_s)), eq.animate.scale(0.7).move_to(P(0, 2.7)), run_time=0.6)
        self.play(FadeIn(final), Create(end_line), FadeIn(end_t), run_time=0.8)
        self.play(FadeIn(theft), FadeIn(th_t), run_time=0.6)
        pushed = VGroup(final, theft, th_t)
        self.fill(final.animate.shift(RIGHT * BAR_W * 0.13), theft.animate.shift(UP * 0.9).set_opacity(0.8),
                  th_t.animate.shift(UP * 0.9))
        self.wait(0.2)
        over = Rectangle(width=BAR_W * 0.06, height=0.7, stroke_color=CORAL, stroke_width=2).move_to(
            P(-5.6 + BAR_W + BAR_W * 0.03, -0.4))
        self.play(Create(over), run_time=0.4)
        self.section_pause()

    # 5 ---------------------------------------------------------------- the pile-up
    def pile_up(self):
        self.chapter(5)
        x0, W = -5.4, 2.0          # four rounds of two seconds across the frame
        rounds = VGroup(*[DashedLine(P(x0 + k * W, 2.4), P(x0 + k * W, -0.2), dash_length=0.07, color=STRUCT_DIM,
                                     stroke_width=1.2) for k in range(6)])
        r_lab = VGroup(*[caps(f"round {k + 1}", 10, FAINT).move_to(P(x0 + k * W + W / 2, 2.6)) for k in range(5)])
        chairs = chair_row(8, w=0.68, h=0.62, gap=0.16, center=P(-0.2, -1.6))
        ch_t = caps("eight chairs", 11, FAINT).next_to(chairs, LEFT, buff=0.3)
        others = VGroup(*[seat(chairs[k], FAINT, "other") for k in range(4)])
        nts = tag("other jobs holding four chairs: schematic, not to scale", 11).next_to(chairs, DOWN, buff=0.2)
        self.say("Watch what happens. SERVICER starts, but the stolen time pushes it past the end of its two seconds.")
        self.clear(run_time=0.6)
        self.play(Create(rounds), FadeIn(r_lab), FadeIn(chairs), FadeIn(ch_t), FadeIn(others), FadeIn(nts),
                  run_time=1.0)
        copies, seats_ = VGroup(), VGroup()

        def copy_bar(k, extra):
            y = 1.9 - k * 0.48
            start = x0 + k * W
            length = W * 0.95 + extra
            r = Rectangle(width=length, height=0.36, stroke_color=STRUCT_ACTIVE, stroke_width=1.3,
                          fill_color=STRUCT_ACTIVE, fill_opacity=0.25).move_to(P(start + length / 2, y))
            t = caps(f"SERVICER copy {k + 1}", 9, FG).move_to(P(start + 0.95, y))
            return VGroup(r, t)

        b0 = copy_bar(0, 0.6)
        self.play(GrowFromEdge(b0, LEFT), run_time=1.6, rate_func=linear)
        self.fill(Indicate(b0[0], color=CORAL, scale_factor=1.02))
        copies.add(b0)
        s0 = seat(chairs[4], STRUCT_ACTIVE, "copy 1")
        self.play(FadeIn(s0), run_time=0.4)
        seats_.add(s0)
        self.say("Right on time, the next round starts a fresh copy of SERVICER. The old copy is still running and "
                 "still holding its chair, so the new copy takes another.")
        b1 = copy_bar(1, 1.3)
        self.play(GrowFromEdge(b1, LEFT), run_time=1.8, rate_func=linear)
        self.cue("Right on time, the next round starts a fresh copy of SERVICER.")
        s1 = seat(chairs[5], STRUCT_ACTIVE, "copy 2")
        self.fill(FadeIn(s1), Indicate(seats_[0], color=STRUCT_ACTIVE))
        copies.add(b1)
        seats_.add(s1)
        self.say("Every round, the shortfall grows, and another unfinished copy takes another chair. Then a new job "
                 "arrives, and there's nowhere to put it.")
        for k in (2, 3):
            bk = copy_bar(k, 1.3 + 0.7 * (k - 1))
            self.play(GrowFromEdge(bk, LEFT), run_time=1.1, rate_func=linear)
            sk = seat(chairs[4 + k], STRUCT_ACTIVE, f"copy {k + 1}")
            self.play(FadeIn(sk), run_time=0.35)
            copies.add(bk)
            seats_.add(sk)
        nj = job_card("new job", w=1.4, color=CORAL).move_to(P(5.6, -1.6))
        self.fill(FadeIn(nj, shift=LEFT * 0.4))
        self.beat()
        alarm = dsky("1202", alarm=True).scale(0.52).move_to(P(5.75, 1.75))
        self.say("Every chair is full. That's an executive overflow, and the alarm is 1202.")
        self.play(Wiggle(nj), Indicate(chairs, color=CORAL, scale_factor=1.02), run_time=0.9)
        self.fill(FadeIn(alarm, scale=0.9))
        self.store = (chairs, others, seats_, copies, nj, alarm, rounds, r_lab, ch_t, nts)
        self.section_pause()

    # 6 ---------------------------------------------------------------- the restart
    def restart(self):
        self.chapter(6)
        chairs, others, seats_, copies, nj, alarm, rounds, r_lab, ch_t, nts = self.store
        co = callout("software restart", EMERALD, 28).move_to(P(-3.0, 2.85))
        self.say("Here's the clever part. The computer doesn't freeze, and it doesn't give up. It restarts its own "
                 "software.")
        self.play(FadeOut(VGroup(rounds, r_lab)), copies.animate.fade(0.6), run_time=0.7)
        self.cue("Here's the clever part. The computer doesn't freeze, and it doesn't give up.")
        self.fill(FadeIn(co), Flash(chairs.get_center(), color=EMERALD, line_length=0.4, num_lines=16, flash_radius=1.6))
        self.say("A restart empties the whole waiting room. Then it brings back only the jobs that were marked as "
                 "vital, and just the newest copy of each, from the last checkpoint it saved.")
        self.play(FadeOut(seats_), FadeOut(others), FadeOut(copies), FadeOut(nj), run_time=1.0)
        self.cue("A restart empties the whole waiting room.")
        vital = VGroup(seat(chairs[0], EMERALD, "guidance"), seat(chairs[1], EMERALD, "navigation"),
                       seat(chairs[2], EMERALD, "SERVICER"))
        newest = caps("newest copy only", 10, EMERALD).next_to(chairs[2], UP, buff=0.22)
        self.fill(LaggedStart(*[FadeIn(v_, scale=0.85) for v_ in vital], lag_ratio=0.35), FadeIn(newest))
        disp = job_card("the display", w=1.9, color=FG).move_to(P(2.6, 0.4))
        gone = caps("not vital: dropped", 10, FAINT).next_to(disp, DOWN, buff=0.12)
        self.say("Navigation and guidance come straight back. Anything not marked vital simply disappears. On Apollo "
                 "11, one of those was the display Aldrin had been watching.")
        self.play(Indicate(vital, color=EMERALD, scale_factor=1.04), run_time=0.8)
        self.play(FadeIn(disp), FadeIn(gone), run_time=0.6)
        self.cue("Navigation and guidance come straight back. Anything not marked vital simply disappears.")
        self.fill(disp.animate.fade(0.85))

        loadbar = two_second_bar(1.4, [("SERVICER", 0.58, STRUCT_ACTIVE, 0.3), ("other jobs", 0.29, FAINT, 0.25),
                                       ("spare", 0.13, EMERALD, 0.15)], x0=-5.0)
        loadbar.shift(DOWN * 0.4)
        self.say("The stale copies are gone, the load drops, and the landing carries on. In its own way, the alarm was "
                 "the computer saying, I'm overloaded, so I've dropped the least important work.")
        self.play(FadeOut(VGroup(disp, gone, newest, co)), FadeOut(alarm), FadeIn(loadbar), run_time=0.9)
        self.cue("The stale copies are gone, the load drops, and the landing carries on.")
        msg = quote("I'm overloaded, so I've dropped the least important work.", 22, FG).move_to(P(0, 2.2))
        self.fill(FadeIn(msg, shift=DOWN * 0.1), Indicate(loadbar[2], color=EMERALD))
        self.beat()

        rule = VGroup(caps("go", 16, EMERALD), serif("a 1202 now and then: shedding load, keeping priorities", 18, FG)) \
            .arrange(RIGHT, buff=0.3).move_to(P(0, 0.2))
        stop = VGroup(caps("abort", 16, CORAL), serif("alarms all the time, or wrong guidance numbers", 18, FG)) \
            .arrange(RIGHT, buff=0.3).next_to(rule, DOWN, buff=0.3).align_to(rule, LEFT)
        self.say("That's why Garman's rule made sense. A 1202 now and then means the computer is shedding load and "
                 "keeping its priorities. Only if the alarms came constantly, or the guidance numbers went wrong, "
                 "would it be time to abort.")
        self.play(FadeOut(VGroup(loadbar, vital, chairs, ch_t, nts)), msg.animate.fade(0.6),
                  run_time=0.7)
        self.play(FadeIn(rule, shift=RIGHT * 0.1), run_time=0.7)
        self.cue("That's why Garman's rule made sense. A 1202 now and then means the computer is shedding load and "
                 "keeping its priorities.")
        self.fill(FadeIn(stop, shift=RIGHT * 0.1))
        self.section_pause()

    # 7 ---------------------------------------------------------------- the landing
    def landing(self):
        self.chapter(7)
        ground = moon_ground(y=-2.45)
        path = VMobject(stroke_color=STRUCT_DIM, stroke_width=1.3).set_points_smoothly(
            [P(-6.0, 2.2), P(-3.4, 1.6), P(-0.8, 0.5), P(1.4, -0.7), P(3.2, -1.6), P(4.6, -2.05)])
        lm = lunar_module(0.5)
        lm_base = lm.copy()
        a = ValueTracker(0.0)

        def follow(m):
            al = min(max(a.get_value(), 0.0), 0.999)
            p0 = path.point_from_proportion(al)
            p1 = path.point_from_proportion(min(al + 0.01, 1.0))
            tang = p1 - p0
            ang = np.arctan2(tang[1], tang[0])
            # the engine points along the motion (braking); upright as the path turns vertical near the ground
            tilt = (ang + PI / 2) * (1 - al ** 3)
            m.become(lm_base.copy().rotate(tilt).move_to(p0 + UP * 0.1))
        lm.add_updater(follow)
        log = VGroup(VGroup(stamp_time("102:39:14"), serif("Aldrin: it comes up with a 16 68 up (the extra display)", 17, FG, italic=True))
                     .arrange(RIGHT, buff=0.2)).move_to(P(-1.6, 3.0))
        self.say("Back on board, Aldrin spots a pattern. The alarm seems to come up whenever the extra display is "
                 "running.")
        self.clear(run_time=0.6)
        self.play(Create(ground[0]), FadeIn(ground[1]), Create(path), run_time=1.0)
        self.add(lm)
        self.play(FadeIn(log, shift=DOWN * 0.1), a.animate.set_value(0.12), run_time=1.0, rate_func=linear)
        self.fill(a.animate.set_value(0.25), rate_func=linear)

        k1 = VGroup(stamp_time("102:42:19"), MathTex(r"1201", font_size=30, color=CORAL),
                    serif("Same type. We're go.", 17, EMERALD, italic=True)).arrange(RIGHT, buff=0.25)
        tally = VGroup(*[MathTex(c, font_size=26, color=CORAL) for c in ("1202", "1202", "1201", "1202", "1202")]) \
            .arrange(RIGHT, buff=0.3)
        tally_t = caps("five alarms in all", 10, FAINT)
        tbox = VGroup(tally, tally_t).arrange(DOWN, buff=0.1).move_to(P(4.6, 2.2))
        k1.next_to(log, DOWN, buff=0.2).align_to(log, LEFT)
        self.say("Four more alarms follow, and one of them is a 1201. Duke answers within seconds. Same type, we're "
                 "go.")
        self.play(FadeIn(k1, shift=DOWN * 0.1), a.animate.set_value(0.4), run_time=1.6, rate_func=linear)
        self.fill(a.animate.set_value(0.48), FadeIn(tbox[1]), FadeIn(tally[:3]), rate_func=linear)
        self.say("Each time, the computer restarts, drops what it can spare, and carries on.")
        self.play(FadeIn(tally[3:]), a.animate.set_value(0.55), run_time=1.0, rate_func=linear)
        self.fill(a.animate.set_value(0.62), Indicate(tally, color=CORAL, scale_factor=1.05), rate_func=linear)

        crater = Ellipse(width=2.0, height=0.4, stroke_color=CORAL, stroke_width=1.5).move_to(P(3.2, -2.55))
        rocks = VGroup(*[boulder(x, y, r) for x, y, r in
                         [(2.5, -2.35, 0.16), (2.9, -2.4, 0.11), (3.4, -2.33, 0.18), (3.9, -2.4, 0.12),
                          (2.2, -2.45, 0.09)]])
        target = DashedLine(P(1.4, -0.7), P(3.2, -2.35), dash_length=0.07, color=CORAL, stroke_width=1.3)
        self.say("Then a new problem. The spot the computer is steering them to is a crater, surrounded by boulders. "
                 "Armstrong takes over part of the control and flies on, looking for a smooth place to land.")
        self.play(FadeOut(VGroup(log, k1)), Create(crater), FadeIn(rocks), Create(target), run_time=1.0)
        self.cue("Then a new problem. The spot the computer is steering them to is a crater, surrounded by boulders.")
        self.fill(a.animate.set_value(0.86), rate_func=linear)

        gauge = Rectangle(width=0.4, height=2.0, stroke_color=STRUCT_ACTIVE, stroke_width=1.4).move_to(P(-5.2, -0.6))
        fuel = ValueTracker(1.0)
        level = always_redraw(lambda: Rectangle(width=0.34, height=max(1.94 * fuel.get_value(), 0.01), stroke_width=0,
                                                fill_color=GOLD if fuel.get_value() > 0.3 else CORAL, fill_opacity=0.6)
                              .align_to(gauge.get_bottom() + UP * 0.03, DOWN).set_x(gauge.get_x()))
        g_t = caps("fuel", 11, FAINT).next_to(gauge, DOWN, buff=0.15)
        call = MathTex(r"60\ \text{s}", font_size=38, color=FG).next_to(gauge, RIGHT, buff=0.35)
        call2 = MathTex(r"30\ \text{s}", font_size=38, color=CORAL).move_to(call)
        self.say("The fuel is running down. Houston calls sixty seconds, the time left before they must land or "
                 "abort. Then thirty.")
        self.play(FadeIn(gauge), FadeIn(g_t), FadeIn(level), FadeOut(tbox), run_time=0.6)
        self.play(FadeIn(call), fuel.animate.set_value(0.5), a.animate.set_value(0.93), run_time=2.4, rate_func=linear)
        self.fill(Transform(call, call2), fuel.animate.set_value(0.25), a.animate.set_value(0.985), rate_func=linear)
        flash = Dot(path.get_end() + DOWN * 0.15, radius=0.05, color=EMERALD)
        landed = VGroup(quote("Houston, Tranquility Base here.", 22, FG), quote("The Eagle has landed.", 26, EMERALD)) \
            .arrange(DOWN, buff=0.12).move_to(P(0.2, 2.2))
        self.say("Contact light. Houston, Tranquility Base here. The Eagle has landed.")
        self.play(a.animate.set_value(0.999), run_time=0.8)
        lm.clear_updaters()
        self.play(Flash(flash, color=EMERALD, line_length=0.3, num_lines=14), run_time=0.6)
        self.fill(FadeIn(landed, shift=DOWN * 0.1), FadeOut(target))
        level.clear_updaters()
        res = VGroup(MathTex(r"\approx 45\ \text{s}", font_size=34, color=FG), caps("of fuel left", 10, FAINT),
                     MathTex(r"\approx 20\ \text{s}", font_size=26, color=FAINT), caps("needed for an abort", 9, FAINT)) \
            .arrange(DOWN, buff=0.08).next_to(gauge, RIGHT, buff=0.35)
        self.play(FadeOut(call), FadeIn(res, shift=UP * 0.1), run_time=0.8)
        self.section_pause()

        # the hunt for the thief
        silver = person("George Silver", "M.I.T.").move_to(P(-3.8, 0.4))
        tg = tag("silhouette stylised, not a likeness", 11).next_to(silver, DOWN, buff=0.12)
        lm_keep = VGroup(lm, ground, rocks, crater)
        self.say("At M.I.T., George Silver worked out that something was stealing the computer's time. He remembered "
                 "it happening before, in a test of an earlier lunar module.")
        self.play(FadeOut(VGroup(path, landed, res, gauge, level, g_t)), lm_keep.animate.fade(0.85),
                  run_time=0.7)
        self.play(FadeIn(silver), FadeIn(tg), run_time=0.8)
        dish = radar_dish(0.8).move_to(P(1.4, 0.6))
        dtag = caps("rendezvous radar", 11, CORAL).next_to(dish, DOWN, buff=0.15)
        self.play(FadeIn(dish), FadeIn(dtag), run_time=0.7)
        self.fill(Indicate(dish, color=CORAL, scale_factor=1.06))
        when = VGroup(MathTex(r"21\ \text{July}", font_size=32, color=FG),
                      caps("less than an hour before lift-off", 11, FAINT)).arrange(DOWN, buff=0.1).move_to(P(4.6, 1.6))
        sw = VGroup(caps("radar switch", 11, FG), caps("set the other way", 11, EMERALD)) \
            .arrange(DOWN, buff=0.06).move_to(P(4.6, -0.2))
        self.say("The warning reached Houston less than an hour before Eagle lifted off. For the climb back up, the "
                 "radar switch was set the other way.")
        self.play(FadeIn(when, shift=DOWN * 0.1), run_time=0.7)
        self.cue("The warning reached Houston less than an hour before Eagle lifted off.")
        self.fill(FadeIn(sw), dtag.animate.set_color(EMERALD))
        fix = VGroup(caps("seen in testing", 11, FG), caps("written down", 11, FG), caps("never fixed", 11, CORAL)) \
            .arrange(RIGHT, buff=0.5).move_to(P(1.0, -1.15))
        later = caps("later flights: software zeroes the radar counters", 11, EMERALD).next_to(fix, DOWN, buff=0.2)
        self.say("It had been seen in testing and written down, but never fixed. Later flights got software that "
                 "zeroed the radar counters when they weren't needed.")
        self.play(LaggedStart(*[FadeIn(f_) for f_ in fix], lag_ratio=0.4), run_time=1.4)
        self.cue("It had been seen in testing and written down, but never fixed.")
        self.fill(FadeIn(later, shift=UP * 0.1))
        self.section_pause()

    # 8 ---------------------------------------------------------------- today, try it, the close
    def today(self):
        self.chapter(8)
        # Mars Pathfinder, 1997 (Reeves, JPL; Jones, RISKS 19.49)
        lander = VGroup(bp_poly(P(-0.9, -0.4), P(0.9, -0.4), P(0, 0.75), fill_op=0.4),
                        *[bp_poly(P(sx * 0.9, -0.4), P(sx * 1.9, -0.65), P(sx * 1.2, 0.2), fill_op=0.25)
                          for sx in (-1, 1)],
                        hatch_rect(-0.45, -0.35, 0.45, 0.15, step=0.12)).move_to(P(-4.3, 0.3))
        mars = VGroup(caps("Mars Pathfinder", 14, FG), MathTex(r"\text{July } 1997", font_size=30, color=FG)) \
            .arrange(DOWN, buff=0.1).next_to(lander, UP, buff=0.4)
        resets = VGroup(*[MathTex(r"\text{reset}", font_size=24, color=CORAL) for _ in range(3)]) \
            .arrange(DOWN, buff=0.12).next_to(lander, DOWN, buff=0.4)
        self.say("Twenty-eight years later, the same kind of problem turned up on Mars. In July 1997, a few days after "
                 "landing, the Pathfinder lander began resetting itself.")
        self.clear(run_time=0.7)
        self.play(FadeIn(lander), FadeIn(mars), run_time=1.0)
        self.cue("Twenty-eight years later, the same kind of problem turned up on Mars.")
        self.fill(LaggedStart(*[FadeIn(r_, shift=DOWN * 0.1) for r_ in resets], lag_ratio=0.4))

        lanes = VGroup()
        for k, (nm, col) in enumerate([("top priority", STRUCT_ACTIVE), ("middle", FG), ("low: weather", FAINT)]):
            y = 1.3 - k * 0.85
            lanes.add(VGroup(caps(nm, 10, col).move_to(P(-0.2, y), aligned_edge=LEFT).shift(LEFT * 1.4),
                             Line(P(0.4, y), P(6.0, y), color=STRUCT_DIM, stroke_width=1)))
        low_hold = Rectangle(width=1.4, height=0.34, stroke_color=FAINT, fill_color=FAINT, fill_opacity=0.3,
                             stroke_width=1.2).move_to(P(1.2, 1.3 - 1.7))
        lock = caps("holds a shared resource", 9, FG).next_to(low_hold, DOWN, buff=0.08)
        mid = Rectangle(width=3.0, height=0.34, stroke_color=FG, fill_color=FG, fill_opacity=0.2,
                        stroke_width=1.2).move_to(P(3.6, 1.3 - 0.85))
        top_wait = DashedLine(P(1.9, 1.3), P(5.8, 1.3), dash_length=0.08, color=CORAL, stroke_width=2.5)
        tw = caps("waiting", 9, CORAL).next_to(top_wait, UP, buff=0.08)
        tg = tag("schematic", 11).move_to(P(5.6, 2.1))
        self.say("Its computer also ran jobs by priority. A low-priority weather job was holding something that a "
                 "top-priority job needed, while a middle job kept running.")
        self.play(FadeIn(lanes), FadeIn(tg), run_time=0.8)
        self.play(FadeIn(low_hold), FadeIn(lock), run_time=0.6)
        self.cue("Its computer also ran jobs by priority.")
        self.play(Create(top_wait), FadeIn(tw), run_time=0.6)
        self.fill(GrowFromEdge(mid, LEFT))
        co = callout("priority inversion", CORAL, 26).move_to(P(3.0, -1.3))
        self.say("The top job missed its deadline, and a watchdog reset the whole computer. Engineers call it priority "
                 "inversion.")
        self.play(Indicate(top_wait, color=CORAL), Flash(lander.get_center(), color=CORAL, flash_radius=1.0),
                  run_time=1.0)
        self.cue("The top job missed its deadline, and a watchdog reset the whole computer.")
        self.fill(FadeIn(co))
        fixed = VGroup(caps("reproduced on a copy of the lander", 10, FG), caps("small patch sent from Earth", 10, FG),
                       caps("no more resets", 11, EMERALD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT) \
            .move_to(P(3.0, -2.3))
        self.say("At JPL, engineers reproduced it on a copy of the lander and fixed it from Earth with a small patch. "
                 "After that, the resets stopped.")
        self.play(FadeOut(co), run_time=0.3)
        self.play(FadeIn(fixed[0]), run_time=0.6)
        self.play(FadeIn(fixed[1]), top_wait.animate.set_color(EMERALD), tw.animate.set_opacity(0), run_time=0.8)
        self.fill(FadeIn(fixed[2]), resets.animate.set_opacity(0.15))
        self.section_pause()

        # cars
        body = VMobject(stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_DIM, fill_opacity=0.4)
        body.set_points_as_corners([P(-2.0, -0.3), P(-2.0, 0.15), P(-1.2, 0.25), P(-0.6, 0.75), P(0.8, 0.75),
                                    P(1.4, 0.25), P(2.1, 0.15), P(2.1, -0.3), P(-2.0, -0.3)])
        wheels = VGroup(*[Circle(radius=0.32, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=DARK_BG,
                                 fill_opacity=1).move_to(P(x, -0.32)) for x in (-1.15, 1.25)])
        ecu = RoundedRectangle(corner_radius=0.04, width=0.5, height=0.3, stroke_color=EMERALD, stroke_width=1.5) \
            .move_to(P(-1.5, 0.0))
        car = VGroup(body, wheels, glow(ecu, EMERALD)).move_to(P(-3.6, 0.3))
        ecu_t = caps("control unit", 10, FG).next_to(car, DOWN, buff=0.3)
        tasks = VGroup(*[job_card(f"task {c}", w=1.6, prio=p, color=STRUCT_ACTIVE if p == 1 else FAINT)
                         for c, p in (("A", 1), ("B", 2), ("C", 3))]).arrange(DOWN, buff=0.16).move_to(P(2.6, 0.5))
        runs = caps("the most important ready task runs", 11, EMERALD).next_to(tasks, DOWN, buff=0.3)
        std = caps("AUTOSAR", 14, FG).next_to(tasks, UP, buff=0.3)
        tg2 = tag("illustration", 11).next_to(ecu_t, DOWN, buff=0.1)
        self.say("Closer to home, the computers inside a car often follow the same plan. A widely used standard for "
                 "car control units, AUTOSAR, always runs the most important task that's ready.")
        self.clear(run_time=0.7)
        self.play(FadeIn(car), FadeIn(ecu_t), FadeIn(tg2), run_time=1.0)
        self.cue("Closer to home, the computers inside a car often follow the same plan.")
        self.play(FadeIn(std), LaggedStart(*[FadeIn(t_, shift=LEFT * 0.2) for t_ in tasks], lag_ratio=0.3), run_time=1.2)
        self.fill(FadeIn(runs), Indicate(tasks[0], color=EMERALD))
        three = VGroup(caps("priorities", 16, FG), caps("restarts that keep the vital work", 16, FG),
                       caps("people who had practised", 16, FG)).arrange(DOWN, buff=0.35).move_to(P(0, 0.3))
        nums = VGroup(*[MathTex(str(i + 1), font_size=34, color=STRUCT_ACTIVE).next_to(three[i], LEFT, buff=0.4)
                        for i in range(3)])
        self.say("So what saved Apollo 11 wasn't luck. It was priorities, restarts that kept the vital work, and people "
                 "who had practised enough to know which alarms mattered.")
        self.clear(run_time=0.6)
        self.play(FadeIn(three[0]), FadeIn(nums[0]), run_time=0.6)
        self.cue("So what saved Apollo 11 wasn't luck. It was priorities,")
        self.play(FadeIn(three[1]), FadeIn(nums[1]), run_time=0.6)
        self.fill(FadeIn(three[2]), FadeIn(nums[2]))
        self.section_pause()

        # Try it yourself: the toy as code, and its real output
        code = VGroup(*[mono(l, 12, FG) for l in TOY_CODE]).arrange(DOWN, buff=0.09, aligned_edge=LEFT)
        cbox = SurroundingRectangle(code, buff=0.2, color=STRUCT_DIM, stroke_width=1.2, corner_radius=0.05)
        card = VGroup(cbox, code).scale_to_fit_width(6.4).move_to(P(-3.2, 0.5))
        ctag = tag("our own toy, not Apollo code", 11).next_to(card, DOWN, buff=0.12)
        tiy = caps("try it yourself", 14, GOLD).next_to(card, UP, buff=0.25).align_to(card, LEFT)
        self.say("Try it yourself. You can rebuild Laning's idea in about a dozen lines of Python. Make four jobs, each "
                 "with a priority, a cost, and a flag for whether it's vital.")
        self.clear(run_time=0.6)
        self.play(FadeIn(tiy), Create(cbox), run_time=0.7)
        self.cue("Try it yourself. You can rebuild Laning's idea in about a dozen lines of Python.")
        self.play(FadeIn(code[:2]), FadeIn(ctag), run_time=0.8)
        self.fill(Indicate(code[:2], color=STRUCT_ACTIVE, scale_factor=1.02))
        self.say("Give the computer ten units of time each round, and serve the most important job first. Then add a "
                 "thief that takes thirteen percent, and call it a 1202 whenever more than eight jobs are waiting.")
        self.play(FadeIn(code[2:6]), run_time=0.9)
        self.cue("Give the computer ten units of time each round, and serve the most important job first.")
        self.play(FadeIn(code[6:9]), run_time=0.8)
        self.fill(FadeIn(code[9:]), code[6].animate.set_color(CORAL), code[9].animate.set_color(CORAL))

        ax = Axes(x_range=[0, 40, 10], y_range=[0, 10, 2], x_length=5.2, y_length=3.0, tips=False,
                  axis_config={"stroke_color": STRUCT_DIM, "stroke_width": 1.2, "include_numbers": True,
                               "font_size": 18, "color": FAINT}).move_to(P(3.3, 0.4))
        xl = caps("round", 10, FAINT).next_to(ax, DOWN, buff=0.3).align_to(ax, RIGHT)
        yl = caps("jobs waiting", 10, FAINT).next_to(ax, UP, buff=0.12).align_to(ax, LEFT)
        eight = DashedLine(ax.c2p(0, 8), ax.c2p(40, 8), dash_length=0.08, color=FAINT, stroke_width=1.2)
        eight_t = caps("eight chairs", 9, FAINT).next_to(ax.c2p(40, 8), DOWN, buff=0.1).shift(LEFT * 0.45)
        line = ax.plot_line_graph(list(range(40)), H1, line_color=STRUCT_ACTIVE, add_vertex_dots=False,
                                  stroke_width=2.5)
        marks = VGroup(*[MathTex(r"1202", font_size=18, color=CORAL).next_to(ax.c2p(t, 9.0), UP, buff=0.02)
                         for t in A1])
        guid = VGroup(*[Line(ax.c2p(t, -1.9), ax.c2p(t, -1.65), color=EMERALD, stroke_width=2) for t in range(40)])
        guid_t = caps("guidance ran every round", 9, EMERALD).next_to(guid, DOWN, buff=0.12).align_to(ax, LEFT)
        self.say("On a 1202, restart, and keep only the vital jobs. Plot the queue, and you'll see guidance run every "
                 "single round, while the display never gets a turn.")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(eight), FadeIn(eight_t), run_time=1.0)
        self.play(Create(line), run_time=2.6, rate_func=linear)
        self.play(FadeIn(marks), run_time=0.5)
        self.fill(FadeIn(guid), FadeIn(guid_t))
        ax2_line = ax.plot_line_graph(list(range(40)), [min(h, 10) for h in H2], line_color=CORAL,
                                      add_vertex_dots=False, stroke_width=2.5)
        nor = caps("no restart: the pile just grows", 9, CORAL).next_to(ax.c2p(40, 10), UP, buff=0.15) \
            .align_to(ax, RIGHT)
        self.say("Then take the restart away, and watch what breaks.")
        self.play(line.animate.set_stroke(opacity=0.3), marks.animate.set_opacity(0.3), run_time=0.4)
        self.fill(Create(ax2_line), FadeIn(nor))
        self.section_pause()

        # close: back to the opening picture, now quiet
        ground = moon_ground(y=-2.2, w=4.2).shift(LEFT * 3.0)
        lm = lunar_module(0.85).move_to(P(-3.2, -1.35))
        ky = dsky("1202", alarm=True).scale(0.9).move_to(P(2.8, 0.6))
        self.say("Five times on the way down, the computer had more work than it could handle. Each time, it let go "
                 "of what could wait, and kept flying the landing.")
        self.clear(run_time=0.7)
        self.play(Create(ground[0]), FadeIn(ground[1]), FadeIn(lm), FadeIn(ky), run_time=1.2)
        self.cue("Five times on the way down, the computer had more work than it could handle.")
        quiet = dsky("", alarm=False).scale(0.9).move_to(ky)
        self.fill(Transform(ky, quiet))
        earth = VGroup(Circle(radius=0.32, stroke_color=STRUCT_ACTIVE, stroke_width=1.6, fill_color=STRUCT_ACTIVE,
                              fill_opacity=0.12),
                       Arc(radius=0.32, start_angle=-PI / 2, angle=PI, stroke_color=STRUCT_ACTIVE, stroke_width=0,
                           fill_color=DARK_BG, fill_opacity=0.6)).move_to(P(-1.2, 1.9))
        self.say("And in Houston, the people listening knew which alarms mattered, because fifteen days earlier, "
                 "they'd got one wrong in practice.")
        self.play(FadeIn(earth), run_time=1.0)
        self.fill(FadeOut(ky), Indicate(earth, color=STRUCT_ACTIVE, scale_factor=1.08))
        self.wait(1.2)
        final = VGroup(ground, lm, earth)
        self.say("If this breakdown earned a like, subscribe for more engineering stories from first principles.")
        self.play(final.animate.scale_to_fit_width(3.2).move_to(P(-4.4, -0.2)), run_time=2.0)
        self.end_screen_hold(keep=final, seconds=END_SCREEN_TAIL)


# ---------------------------------------------------------------- the Short / Reel
# The 9:16 Short / Reel master, its cover and its safe-zone check live in episodes/I024_launch.py (NIGHTLY.md 7.5:
# kit/shorts.py safe area, SafeCaptions, end_card), which imports this file without changing it.


# ---------------------------------------------------------------- thumbnails (template B: Single Anomaly + Arrow)
def _thumb(hook_lines):
    """Hero on the right: the display-keyboard as a dim blueprint with ONE glowing anomaly, the coral 1202, and one
    gold arrow pointing at it (the frame's single gold accent, so the hook's underline is cyan). Material from the
    first 15 seconds of the script."""
    g = VGroup()
    ky = dsky("1202", alarm=True).scale(1.7).move_to(P(3.4, 0.0))
    ky[0].set_stroke(STRUCT_DIM).set_fill("#15171D", opacity=1)   # opaque, so the sweep passes behind it
    for lamp in ky[1]:
        if lamp[0].get_fill_color().to_hex().upper() != CORAL.upper():
            lamp.set_opacity(0.45)
    ky[5].set_opacity(0.5)
    digits = ky[3]
    ky[1][5].set_opacity(0.6)                  # the PROG lamp stays lit but quieter: the digits are the one anomaly
    ky[6].set_opacity(0)
    scr_w = ky[2].width
    halo = VGroup(*[RoundedRectangle(corner_radius=0.1, width=min(digits.width + 0.2 + 0.1 * k, scr_w - 0.04),
                                     height=digits.height + 0.25 + 0.14 * k, stroke_width=0, fill_color=CORAL,
                                     fill_opacity=0.16 - 0.035 * k).move_to(digits) for k in range(4)])
    # one sweeping descent curve behind the hero (thin, dim): the path the alarm interrupted
    sweep = VMobject(stroke_color=STRUCT_DIM, stroke_width=2.5).set_points_smoothly(
        [P(-0.6, 3.6), P(1.2, 3.1), P(3.0, 2.2), P(5.0, 0.7), P(6.6, -1.8)])
    g.add(sweep, ky, halo, digits.copy())
    arrow = CurvedArrow(P(0.15, 2.75), digits.get_top() + P(-0.25, 0.42), angle=-1.1, color=GOLD, stroke_width=7,
                        tip_length=0.32)
    g.add(glow(arrow, GOLD))
    def hook_line(t):
        # numbers in LaTeX (thumbnail skill), words in the editorial serif
        head, _, rest = t.partition(" ")
        if head.isdigit():
            ref = Text("Sg", font=DARK_SERIF, font_size=88, weight=BOLD)
            num = MathTex(r"\mathbf{" + head + "}", color=FG).set(height=ref.height * 0.74)
            word = Text(rest, font=DARK_SERIF, font_size=88, color=FG, weight=BOLD)
            return VGroup(num, word).arrange(RIGHT, buff=0.28, aligned_edge=DOWN)
        return Text(t, font=DARK_SERIF, font_size=88, color=FG, weight=BOLD)
    words = VGroup(*[hook_line(t) for t in hook_lines]).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    ul = Line(words[-1].get_corner(DL), words[-1].get_corner(DR), color=STRUCT_ACTIVE, stroke_width=6) \
        .shift(DOWN * 0.16)
    left = VGroup(words, ul)                   # no subtitle: the title carries "Apollo 11" (8-word limit)
    left.scale_to_fit_width(min(left.width, 5.6)).move_to(P(-3.55, 0.1))
    g.add(left)
    return g


class Alarm1202V4Thumb(Scene):
    """A: template B (single anomaly + arrow: the glowing 1202), hook 'Abort or / Trust It?' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["Abort or", "Trust It?"]))


class Alarm1202V4ThumbB(Scene):
    """B: template B, hook '27 Seconds / to Decide' (A/B variable: the hook)."""

    def construct(self):
        self.camera.background_color = DARK_BG
        self.add(dot_grid(), _thumb(["27 Seconds", "to Decide"]))
