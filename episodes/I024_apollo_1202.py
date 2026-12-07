"""I024 1202: The Alarm on the Way to the Moon, a Science Stories episode. Version 2, after review.

Rebuilt from first principles at the owner's request (the 3:43 first draft was too quick): what the landing
computer had to do every two seconds, how one processor shares its time by priority, core sets and the waiting
room, cycle-stealing counters, the radar's 800 Hz phase problem, the pile-up, the restart, and the landing.

After D. A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008). Script and sources: episodes/I024_script.md

Render:  manim -qh --frame_rate 30 episodes/I024_apollo_1202.py Alarm1202
Then:    scripts/finish_video.sh media/videos/I024_apollo_1202/1080p30/Alarm1202.mp4 out/I024_apollo_1202_v2.mp4
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I024_apollo_1202.py Alarm1202Short
Thumb:   manim -qh -s episodes/I024_apollo_1202.py Alarm1202Thumb
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # review: slower, clearer narration (as in I043 v2)

MONO = "DejaVu Sans Mono"
GOLD = "#b8892b"
GREEN_INK = "#3f6b3a"
MOON = "#d9cdb3"
AMBER = "#c9861a"
SCREEN = "#2b2a24"
PHOSPHOR = "#9fd38a"
GREY_BOX = "#c9c1ae"


# ---------- the numbers, computed and checked at render time ----------
MEM_CYCLE_US = 11.72                     # memory cycle (Wikipedia, AGC; Eyles: 11.7)
ADD_CYCLES = 2                           # single-precision add = two memory cycles (Eyles)
ADDS_PER_S = 1e6 / (ADD_CYCLES * MEM_CYCLE_US)
assert 40_000 < ADDS_PER_S < 45_000      # "roughly forty thousand additions a second"
ERASABLE_WORDS = 2048                    # Block II erasable memory (Wikipedia)
CORE_SETS, CORE_SET_WORDS = 8, 12        # Eyles
VAC_AREAS = 5                            # Eyles
CDU_RATE = 6400                          # pulses per second, per angle, at the maximum rate (Eyles)
ANGLES = 2                               # shaft and trunnion
STOLEN = ANGLES * CDU_RATE * MEM_CYCLE_US * 1e-6
assert abs(STOLEN - 0.150) < 0.001       # "about fifteen percent of every second"
GRUMMAN_MAX = 0.1336                     # Grumman's post-flight tests (Eyles)
PDI, ALARM1, GO1 = (102, 33, 7), (102, 38, 26), (102, 38, 53)   # ALSJ transcript times


def secs(t):
    return t[0] * 3600 + t[1] * 60 + t[2]


assert secs(GO1) - secs(ALARM1) == 27    # "twenty-seven seconds later"
assert 5 * 60 <= secs(ALARM1) - secs(PDI) < 6 * 60      # "five minutes into the descent"
assert secs((102, 42, 19)) - secs((102, 39, 14)) in range(180, 190)   # "three minutes later"


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def mono(text, size=20, color=INK):
    return Text(text.lstrip(" "), font=MONO, font_size=size, color=color)


# ---------- drawings (schematic) ----------
def lunar_module(s=1.0):
    desc = Polygon(P(-0.75, 0.0), P(0.75, 0.0), P(0.9, 0.25), P(0.9, 0.55), P(-0.9, 0.55), P(-0.9, 0.25),
                   stroke_color=INK, stroke_width=2, fill_color=GOLD, fill_opacity=0.85)
    asc = Polygon(P(-0.6, 0.55), P(0.55, 0.55), P(0.7, 0.85), P(0.45, 1.25), P(-0.2, 1.3), P(-0.65, 1.0),
                  stroke_color=INK, stroke_width=2, fill_color="#bdb6a6", fill_opacity=1)
    window = Polygon(P(-0.45, 0.95), P(-0.15, 1.12), P(-0.12, 0.88), P(-0.42, 0.78), stroke_color=INK,
                     stroke_width=1.5, fill_color=INK, fill_opacity=0.85)
    dish = VGroup(Line(P(0.3, 1.27), P(0.45, 1.55), color=INK, stroke_width=1.5),
                  Arc(radius=0.14, start_angle=PI * 0.1, angle=PI * 0.8, color=INK, stroke_width=2)
                  .move_to(P(0.5, 1.6)))
    legs = VGroup()
    for sx in (-1, 1):
        legs.add(Line(P(sx * 0.8, 0.3), P(sx * 1.25, -0.45), color=INK, stroke_width=2.5))
        legs.add(Line(P(sx * 0.6, 0.0), P(sx * 1.2, -0.42), color=INK, stroke_width=1.5))
        legs.add(Ellipse(width=0.32, height=0.09, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                         fill_opacity=1).move_to(P(sx * 1.27, -0.48)))
    bell = Polygon(P(-0.16, 0.0), P(0.16, 0.0), P(0.26, -0.3), P(-0.26, -0.3), stroke_color=INK, stroke_width=1.5,
                   fill_color=SEPIA, fill_opacity=0.7)
    return VGroup(legs, bell, desc, asc, window, dish).scale(s)


def flame(lm, s=1.0):
    b = lm[1].get_bottom()
    d = lm[1].get_bottom() - lm[2].get_center()
    d = d / max(np.linalg.norm(d), 1e-6)
    side = np.array([-d[1], d[0], 0])
    return Polygon(b + side * 0.2 * s, b - side * 0.2 * s, b + d * 0.7 * s, stroke_width=0,
                   fill_color=AMBER, fill_opacity=0.7)


def moon_surface(y=-2.4, w=13.4, bottom=-2.8):
    ground = VMobject(stroke_color=INK, stroke_width=2.5, fill_color=MOON, fill_opacity=1)
    xs = np.linspace(-w / 2, w / 2, 60)
    ys = y + 0.08 * np.sin(xs * 2.1) + 0.05 * np.sin(xs * 5.3)
    pts = [P(x, yy) for x, yy in zip(xs, ys)] + [P(w / 2, bottom), P(-w / 2, bottom)]
    ground.set_points_as_corners(pts + [pts[0]])
    craters = VGroup(*[Ellipse(width=wd, height=wd * 0.22, stroke_color=SEPIA, stroke_width=1.5).move_to(P(x, y - 0.2))
                       for x, wd in [(-4.8, 0.9), (-1.6, 0.5), (2.2, 1.1), (5.0, 0.6)]])
    return VGroup(ground, craters)


def dsky(code="1202"):
    body = RoundedRectangle(corner_radius=0.08, width=3.0, height=2.6, stroke_color=INK, stroke_width=2,
                            fill_color=GREY_BOX, fill_opacity=1)
    lamps = VGroup()
    for n in ["UPLINK", "TEMP", "NO ATT", "GIMBAL", "STBY", "PROG", "KEY REL", "RESTART"]:
        r = RoundedRectangle(corner_radius=0.03, width=0.62, height=0.24, stroke_color=INK, stroke_width=1,
                             fill_color=PAPER, fill_opacity=1)
        lamps.add(VGroup(r, Text(n, font=MONO, font_size=8, color=FADED).move_to(r)))
    lamps.arrange_in_grid(4, 2, buff=(0.08, 0.08)).move_to(body.get_center() + P(-0.85, 0.35))
    screen = Rectangle(width=1.3, height=1.5, stroke_color=INK, stroke_width=1.2, fill_color=SCREEN,
                       fill_opacity=1).move_to(body.get_center() + P(0.65, 0.35))
    digits = Text(code, font=MONO, font_size=34, color=PHOSPHOR).move_to(screen.get_center() + P(0, -0.05))
    lab = Text("ALARM", font=MONO, font_size=10, color=PHOSPHOR).next_to(digits, UP, buff=0.12)
    keys = VGroup(*[RoundedRectangle(corner_radius=0.03, width=0.26, height=0.2, stroke_color=INK, stroke_width=1,
                                     fill_color=PAPER_DARK, fill_opacity=1) for _ in range(14)])
    keys.arrange_in_grid(2, 7, buff=0.06).move_to(body.get_center() + P(0, -0.9))
    return VGroup(body, lamps, screen, digits, lab, keys)


def console(w=2.6):
    desk = Polygon(P(-w / 2, 0), P(w / 2, 0), P(w / 2 - 0.15, 0.35), P(-w / 2 + 0.15, 0.35), stroke_color=INK,
                   stroke_width=1.8, fill_color=PAPER_DARK, fill_opacity=1)
    tower = Rectangle(width=w - 0.3, height=0.9, stroke_color=INK, stroke_width=1.8, fill_color=GREY_BOX,
                      fill_opacity=1).next_to(desk, UP, buff=0)
    scr = VGroup(*[Rectangle(width=0.62, height=0.5, stroke_color=INK, stroke_width=1.2, fill_color=SCREEN,
                             fill_opacity=1) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to(tower)
    return VGroup(desk, tower, scr)


def headset_cameo(scale=0.6, flip=False):
    c = cameo("plain", scale)
    if flip:
        c.flip(UP)
    return c


def cameo_label(name, sub):
    return VGroup(serif(name, 20, INK), note(sub, 15)).arrange(DOWN, buff=0.05)


def card(text, color=INK, w=2.3, fill=PAPER, size=17, edge=None):
    r = RoundedRectangle(corner_radius=0.06, width=w, height=0.42, stroke_color=edge or color, stroke_width=1.8,
                         fill_color=fill, fill_opacity=1)
    t = serif(text, size, color).move_to(r)
    if t.width > w - 0.15:
        t.scale_to_fit_width(w - 0.15)
    return VGroup(r, t)


def job_card(name, prio, vital, w=2.4):
    col = BLUE_INK if vital else FADED
    r = RoundedRectangle(corner_radius=0.06, width=w, height=0.4, stroke_color=col, stroke_width=1.8,
                         fill_color=PAPER, fill_opacity=1)
    t = serif(name, 16, INK).move_to(r.get_center() + P(-0.15, 0))
    if t.width > w - 0.5:
        t.scale_to_fit_width(w - 0.5)
    badge = VGroup(Circle(radius=0.13, stroke_width=0, fill_color=col, fill_opacity=1),
                   Text(str(prio), font=MONO, font_size=13, color=PAPER)).move_to(r.get_right() + P(-0.22, 0))
    return VGroup(r, t, badge)


def chair(i, w=1.25, h=0.55):
    r = RoundedRectangle(corner_radius=0.05, width=w, height=h, stroke_color=INK, stroke_width=1.6,
                         fill_color=PAPER_DARK, fill_opacity=0.45)
    ticks = VGroup(*[Line(P(-w / 2 + 0.08 + k * (w - 0.16) / 11, -h / 2 + 0.05, ), P(-w / 2 + 0.08 + k * (w - 0.16) / 11,
                                                                                    -h / 2 + 0.12), color=FADED,
                          stroke_width=1) for k in range(12)])
    return VGroup(r, ticks)


def boulder(x, y, r):
    pts = [P(x + r * np.cos(a) * (1 + 0.15 * np.sin(3 * a)), y + 0.6 * r * np.sin(a) * (1 + 0.1 * np.cos(5 * a)))
           for a in np.linspace(0, 2 * PI, 14)[:-1]]
    return Polygon(*pts, stroke_color=INK, stroke_width=1.5, fill_color="#b9ab8c", fill_opacity=1)


# ---------- the two-second bar ----------
BAR_W = 10.0


def time_bar(y, parts, x0=-5.0, h=0.55, labels=True):
    """parts: list of (name, fraction, colour). Returns VGroup of segments (each VGroup(rect, label))."""
    g = VGroup()
    x = x0
    for name, f, col in parts:
        r = Rectangle(width=BAR_W * f, height=h, stroke_color=INK, stroke_width=1.2, fill_color=col,
                      fill_opacity=0.6 if col != PAPER else 0.0).move_to(P(x + BAR_W * f / 2, y))
        t = serif(name, 15, PAPER if col in (BLUE_INK, RED_INK) else INK).move_to(r)
        if t.width > r.width - 0.1:
            t.scale_to_fit_width(max(r.width - 0.1, 0.05))
        g.add(VGroup(r, t) if labels else VGroup(r))
        x += BAR_W * f
    return g


# ---------- the toy scheduler (shown in Try it yourself; plotted from this exact code) ----------
TOY_JOBS = {"guidance": (1, 3, True), "steering": (2, 2, True), "engine": (3, 2, True), "display": (9, 2, False)}


def toy_run(thief, restart=True, display_vital=False, n=40):
    jobs = dict(TOY_JOBS)
    if display_vital:
        jobs["display"] = (9, 2, True)
    queue, hist, alarms, guid_missed = [], [], [], 0
    for tick in range(n):
        queue += list(jobs)
        queue.sort(key=lambda j: jobs[j][0])
        time = 10 * (1 - thief)
        while queue and jobs[queue[0]][1] <= time:
            time -= jobs[queue.pop(0)][1]
        guid_missed += "guidance" in queue
        if len(queue) > 8 and restart:
            alarms.append(tick)
            queue = [j for j in queue if jobs[j][2]]
        hist.append(len(queue))
    return hist, alarms, guid_missed


_h0, _a0, _m0 = toy_run(0.0)
_h1, _a1, _m1 = toy_run(0.13)
assert max(_h0) == 0 and not _a0 and _m0 == 0            # no thief: nothing waits
assert _a1 and _m1 == 0 and max(_h1) <= 9                 # thief: 1202s, but guidance never misses a cycle
_h2, _a2, _ = toy_run(0.13, restart=False)
assert _h2[-1] == 40 and not _a2                          # no restart: the pile just grows
_h3, _a3, _ = toy_run(0.13, display_vital=True)
assert len(_a3) > 25                                      # display marked vital: an alarm nearly every cycle


class Alarm1202(NarratedScene):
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def wipe(*mobs, run_time=0.7):
            self.play(clear(), *[FadeOut(m) for m in mobs], run_time=run_time)

        def chapter(text):
            c = spaced(text, 16, SEPIA).move_to(P(0, 3.35))
            return c

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("1202: The Alarm on the Way to the Moon", 50)
        if title.width > 12.4:
            title.scale_to_fit_width(12.4)
        title.next_to(orn1, DOWN, buff=0.35)
        subt = serif("Apollo 11, an overloaded computer, and the people who trusted it", 26, FADED,
                     italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(subt, DOWN, buff=0.35)
        credit = note("after D. A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008)", 16
                      ).move_to([0, -2.6, 0])
        self.vo("Science Stories. 1202: the alarm on the way to the Moon.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(subt, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(series, orn1, title, subt, orn2, credit)), run_time=0.8)

        # ================= cold open =================
        surface = moon_surface()
        stars = VGroup(*[Dot(P(RNG.uniform(-6.4, 6.4), RNG.uniform(0.4, 3.4)), radius=0.018, color=FADED)
                         for _ in range(40)])
        lm = lunar_module(0.75).move_to(P(-4.6, 2.3))
        fl = always_redraw(lambda: flame(lm, 0.75))
        path = ArcBetweenPoints(P(-4.6, 2.3), P(3.6, -1.75), angle=-0.55)
        date = VGroup(spaced("20 July 1969", 18, SEPIA), serif("Eagle, descending to the Moon", 24, INK, italic=True)
                      ).arrange(DOWN, buff=0.1).move_to(P(2.6, 2.9))
        crew = note("Neil Armstrong and Buzz Aldrin on board · drawing schematic", 15).next_to(date, DOWN, buff=0.1)
        line("The twentieth of July, 1969. Neil Armstrong and Buzz Aldrin are five minutes into their descent to the "
             "surface of the Moon, in the lunar module, Eagle.", FadeIn(surface), FadeIn(stars), FadeIn(lm),
             FadeIn(date), FadeIn(crew), run_time=1.0)
        self.add(fl)
        self.play(MoveAlongPath(lm, Line(P(-4.6, 2.3), path.point_from_proportion(0.2))), run_time=4.0,
                  rate_func=linear)
        self.vo_wait()
        dk = dsky("1202").scale(0.85).move_to(P(3.3, 0.4))
        prog = dk[1][5][0]
        q1 = VGroup(mono("102:38:26", 14, FADED), serif("“Program Alarm.”", 26, RED_INK, italic=True)
                    ).arrange(RIGHT, buff=0.2)
        q2 = VGroup(mono("102:38:30", 14, FADED), serif("“It's a 1202.”", 26, RED_INK, italic=True)
                    ).arrange(RIGHT, buff=0.2)
        quotes = VGroup(q1, q2).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(P(-2.4, -0.9))
        get_l = note("hours:minutes:seconds since launch · Apollo Lunar Surface Journal", 13).next_to(
            quotes, DOWN, buff=0.1)
        line("Then a warning light comes on, and Armstrong's voice reaches Houston. Program alarm. It's a 1202.",
             FadeOut(date), FadeOut(crew), FadeIn(dk, shift=LEFT * 0.2), run_time=0.9)
        for k in range(3):
            self.play(prog.animate.set_fill(AMBER, 1), run_time=0.25)
            self.play(prog.animate.set_fill(PAPER, 1), run_time=0.25)
        self.play(prog.animate.set_fill(AMBER, 1), FadeIn(q1), FadeIn(get_l), run_time=0.4)
        self.play(FadeIn(q2), run_time=0.4)
        self.vo_wait()
        q3 = VGroup(mono("102:38:42", 14, FADED),
                    serif("“Give us a reading on the 1202 Program Alarm.”", 22, RED_INK, italic=True)
                    ).arrange(RIGHT, buff=0.2).next_to(quotes, DOWN, buff=0.12, aligned_edge=LEFT)
        line("Armstrong asks Aldrin what it is. Then he asks Houston: give us a reading on the 1202 program alarm.",
             get_l.animate.next_to(q3, DOWN, buff=0.1).align_to(q3, LEFT), run_time=0.6)
        self.play(FadeIn(q3), run_time=0.6)
        self.vo_wait()
        dilemma = VGroup(serif("keep going, and trust it?", 26, GREEN_INK), serif("or abort the landing?", 26, RED_INK)
                         ).arrange(DOWN, buff=0.1).move_to(P(-3.0, 2.85))
        line("The computer that is flying them down has just said, in its own way, that it is overloaded. Should they "
             "keep going, and trust it? Or abort, and give up the landing?", run_time=0.6)
        self.play(MoveAlongPath(lm, Line(lm.get_center(), path.point_from_proportion(0.27))), FadeIn(dilemma[0]),
                  run_time=2.4, rate_func=linear)
        self.play(FadeIn(dilemma[1]), run_time=0.8)
        self.vo_wait()
        q4 = VGroup(mono("102:38:53", 14, FADED), serif("Houston answers", 22, GREEN_INK, italic=True)
                    ).arrange(RIGHT, buff=0.2).next_to(q3, DOWN, buff=0.12, aligned_edge=LEFT)
        secs27 = serif("27 seconds", 30, GREEN_INK).next_to(dk, DOWN, buff=0.25)
        line("Twenty-seven seconds later, Houston answers. To see why that answer was right, we need two stories. One "
             "about two young engineers, and one about how a tiny computer decides what to do next.",
             FadeOut(get_l), FadeIn(q4), FadeIn(secs27), run_time=0.9)
        self.vo_wait()
        wipe(quotes, q3, q4, secs27, dilemma, dk, stars, surface, lm, fl)

        # ================= Houston =================
        con1 = console().move_to(P(-2.6, -0.9))
        con2 = console(2.2).move_to(P(3.2, -0.9))
        bales = headset_cameo(0.62).move_to(P(-2.6, 1.6))
        bales_l = cameo_label("Steve Bales", "guidance officer · age 26").next_to(bales, LEFT, buff=0.25)
        place = spaced("Mission Control, Houston", 16, SEPIA).move_to(P(-2.6, 3.25))
        line("In Mission Control, the call belongs to the guidance officer, Steve Bales. He is twenty-six years old.",
             FadeIn(place), FadeIn(con1), FadeIn(bales), FadeIn(bales_l), run_time=0.9)
        self.vo_wait()
        garman = headset_cameo(0.62, flip=True).move_to(P(3.2, 1.6))
        garman_l = cameo_label("Jack Garman", "computer support · age 24").next_to(garman, RIGHT, buff=0.25)
        room = note("a back room, on the same voice loop", 15).next_to(con2, DOWN, buff=0.15)
        wire = DashedLine(con2.get_left() + P(0, 0.4), con1.get_right() + P(0, 0.4), color=SEPIA, dash_length=0.08)
        sil_l = note("silhouettes stylised, not likenesses", 13).move_to(P(0.3, -2.55))
        line("Behind him, in a back room, his computer specialist Jack Garman listens on the same voice loop. Garman is "
             "twenty-four.", FadeIn(con2), FadeIn(garman), FadeIn(garman_l), FadeIn(room), Create(wire), FadeIn(sil_l),
             run_time=1.0)
        self.vo_wait()
        houston = VGroup(con1, con2, bales, bales_l, garman, garman_l, room, wire, place, sil_l)
        wipe(houston)

        # ---- the simulation ----
        flash = VGroup(spaced("Fifteen days earlier", 18, SEPIA), serif("5 July 1969 · a practice landing", 28, INK)
                       ).arrange(DOWN, buff=0.1).move_to(P(0, 2.85))
        sim_con = console().move_to(P(-3.2, -0.6))
        sim_b = headset_cameo(0.55).move_to(P(-3.2, 1.5))
        sim_bl = note("Bales", 15).next_to(sim_b, DOWN, buff=0.08)
        koos = headset_cameo(0.55, flip=True).move_to(P(3.4, 1.4))
        koos_l = cameo_label("Dick Koos", "simulation supervisor").next_to(koos, DOWN, buff=0.15)
        line("Fifteen days earlier, on the fifth of July, they had been in exactly this spot, in a practice landing.",
             FadeIn(flash), FadeIn(sim_con), FadeIn(sim_b), FadeIn(sim_bl), run_time=1.0)
        self.vo_wait()
        card1201 = ink_card(mono("1201", 34, RED_INK), pad=0.18).move_to(P(0.3, 1.2))
        line("The simulation supervisor, Dick Koos, slipped a computer alarm into the run: a 1201. Bales did not know "
             "what it meant. So, to be safe, he called an abort.", FadeIn(koos), FadeIn(koos_l), run_time=0.9)
        self.play(FadeIn(card1201, shift=LEFT * 0.6), run_time=0.8)
        self.play(card1201.animate.move_to(sim_con[1].get_center() + P(0, 0.05)).scale(0.7), run_time=1.0)
        abort = stamp(r"\text{ABORT}", RED_INK, size=44).move_to(P(-0.2, -0.2))
        self.wait(1.5)
        self.play(FadeIn(abort, scale=1.4), run_time=0.6)
        self.vo_wait()
        wrong = VGroup(serif("the wrong call:", 22, INK, italic=True),
                       serif("the alarm was not dangerous", 22, INK, italic=True)).arrange(DOWN, buff=0.05)
        wrong.move_to(P(2.9, -1.1))
        line("It was the wrong call. The alarm was not dangerous, and a good landing had been thrown away.",
             FadeIn(wrong), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(abort, wrong, koos, koos_l, card1201)), run_time=0.6)
        sheet_lines = VGroup(
            mono("1201  executive overflow: no work areas", 15),
            mono("1202  executive overflow: no core sets", 15),
            mono("-> GO, if it doesn't recur too often", 15, RED_INK),
            mono("....  and so on, for every alarm", 15, FADED),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        sheet = ink_card(sheet_lines, pad=0.3).move_to(P(2.0, 0.3))
        sheet_l = note("our reconstruction, not Garman's own sheet", 14).next_to(sheet, DOWN, buff=0.15)
        line("Flight director Gene Kranz had them go through every alarm the computer could raise. Garman wrote the list "
             "by hand, with what to do for each.", FadeIn(sheet, shift=UP * 0.2), FadeIn(sheet_l), run_time=1.0)
        self.vo_wait()
        wipe(flash, sim_con, sim_b, sim_bl)
        self.play(sheet.animate.move_to(P(0, 1.2)), sheet_l.animate.move_to(P(0, 0.05)), run_time=0.6)
        rule = sheet[2][2]
        box = SurroundingRectangle(rule, color=RED_INK, buff=0.06, stroke_width=2)
        line("So now, as 1202 comes down from the Moon, Garman checks his list. Executive overflow. If it doesn't recur "
             "too often, we're fine.", Create(box), run_time=0.9)
        self.vo_wait()
        go1 = serif("“We're go on that, Flight.”", 26, GREEN_INK, italic=True).move_to(P(-3.1, -1.1))
        go1_l = note("Bales, to the flight director", 14).next_to(go1, DOWN, buff=0.05)
        go2 = serif("“We're Go on that alarm.”", 26, GREEN_INK, italic=True).move_to(P(3.1, -1.1))
        go2_l = note("Charlie Duke, capsule communicator, to Eagle · 102:38:53", 14).next_to(go2, DOWN, buff=0.05)
        line("Bales calls it: we're go on that, Flight. And Charlie Duke, the capsule communicator, tells Eagle: we're "
             "go on that alarm.", FadeIn(go1), FadeIn(go1_l), run_time=0.9)
        self.wait(1.2)
        self.play(FadeIn(go2), FadeIn(go2_l), run_time=0.8)
        self.vo_wait()
        qs = VGroup(serif("What is an executive overflow?", 30, INK),
                    serif("Why would a computer overflow on the way to the Moon?", 30, INK),
                    serif("And why was it safe to carry on?", 30, RED_INK)).arrange(DOWN, buff=0.25).move_to(P(0, 0.4))
        line("But what is an executive overflow? Why would a computer overflow on the way to the Moon? And why was it "
             "safe to carry on?", FadeOut(VGroup(sheet, sheet_l, box, go1, go1_l, go2, go2_l)), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(q, shift=UP * 0.1) for q in qs], lag_ratio=0.6), run_time=2.6)
        self.vo_wait()
        wipe(qs)

        # ================= the job: a landing is a loop =================
        ch = chapter("1 · The job")
        ground = Line(P(-6.4, -2.2), P(6.4, -2.2), color=INK, stroke_width=2.5)
        lm2 = lunar_module(0.85).rotate(80 * DEGREES).move_to(P(-2.6, 0.9))
        fl2 = flame(lm2, 0.85)
        v_side = Arrow(P(-2.0, 2.3), P(2.6, 2.3), buff=0, color=BLUE_INK, stroke_width=6,
                       max_tip_length_to_length_ratio=0.06)
        v_side_l = note("moving sideways, very fast", 16, BLUE_INK).next_to(v_side, UP, buff=0.08)
        v_down = Arrow(P(-4.3, 1.6), P(-4.3, 0.5), buff=0, color=BLUE_INK, stroke_width=5,
                       max_tip_length_to_length_ratio=0.2)
        v_down_l = note("and falling", 16, BLUE_INK).next_to(v_down, LEFT, buff=0.12)
        thrust = Arrow(P(-3.4, -0.35), P(-5.8, -0.35), buff=0, color=RED_INK, stroke_width=6,
                       max_tip_length_to_length_ratio=0.12)
        thrust_l = note("one engine, pushing against the motion", 16, RED_INK).next_to(thrust, DOWN, buff=0.1
                                                                                         ).align_to(thrust, LEFT)
        target = VGroup(Line(P(3.9, -2.2), P(4.5, -2.2), color=GREEN_INK, stroke_width=6),
                        note("a gentle touchdown, here", 15, GREEN_INK).move_to(P(4.2, -1.85)))
        line("Start with the job itself. Eagle is falling towards the Moon, and moving sideways very fast. One engine, "
             "pushing against the motion, has to take away almost all of that speed, and set them down gently, on fuel "
             "that will last only minutes.", FadeIn(ch), Create(ground), FadeIn(lm2), FadeIn(fl2), run_time=0.9)
        self.play(GrowArrow(v_side), FadeIn(v_side_l), GrowArrow(v_down), FadeIn(v_down_l), run_time=1.2)
        self.play(GrowArrow(thrust), FadeIn(thrust_l), run_time=1.0)
        self.play(FadeIn(target), run_time=0.8)
        self.vo_wait()
        sketch = note("schematic, not to scale", 14).move_to(P(4.5, 2.9))
        line("That is far too much arithmetic for a pilot to do in his head. So the computer runs a loop.",
             FadeIn(sketch), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(lm2, fl2, v_side, v_side_l, v_down, v_down_l, thrust, thrust_l, target, sketch,
                                 ground)),
                  run_time=0.6)
        # the loop
        names = ["measure", "work out where we are", "decide the steering", "command the engine", "update the display"]
        ang = [90, 18, -54, -126, -198]
        R = 2.05
        C = P(0, 0.35)
        nodes = VGroup(*[card(n, INK, w=2.9) .move_to(C + R * np.array([np.cos(a * DEGREES) * 1.45,
                                                                         np.sin(a * DEGREES), 0]))
                         for n, a in zip(names, ang)])
        arcs = VGroup()
        for k in range(5):
            a0, a1 = ang[k] - 14, ang[(k + 1) % 5] + 14 - (360 if k == 4 else 0)
            pts = [C + R * np.array([np.cos(t * DEGREES) * 1.45, np.sin(t * DEGREES), 0])
                   for t in np.linspace(a0, a1, 20)]
            arc = VMobject(stroke_color=SEPIA, stroke_width=2.5).set_points_smoothly(pts)
            tip = Triangle(fill_color=SEPIA, fill_opacity=1, stroke_width=0).scale(0.08)
            d = pts[-1] - pts[-2]
            tip.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(pts[-1])
            arcs.add(VGroup(arc, tip))
        clock = VGroup(Circle(radius=0.55, stroke_color=INK, stroke_width=2.5, fill_color=PAPER, fill_opacity=1),
                       serif("2 s", 30, RED_INK)).move_to(C)
        line("Every two seconds, it measures how the spacecraft has been pushed, works out where they are and how fast "
             "they are going, decides where to point the engine and how hard to fire it, and updates the numbers on the "
             "crew's display.", FadeIn(clock), run_time=0.8)
        for k in range(5):
            self.play(FadeIn(nodes[k], scale=0.9), Create(arcs[k]), run_time=0.9)
        self.vo_wait()
        hand = Dot(color=RED_INK, radius=0.09)
        hand.move_to(nodes[0])
        loop_path = VMobject().set_points_smoothly([C + R * np.array([np.cos(t * DEGREES) * 1.45, np.sin(t * DEGREES), 0])
                                                    for t in np.linspace(90, -270, 60)])
        line("Then it starts again. Measure, work out, decide, command. Every two seconds, all the way down.",
             FadeIn(hand), run_time=0.5)
        self.play(MoveAlongPath(hand, loop_path), run_time=2.0, rate_func=linear)
        self.play(MoveAlongPath(hand, loop_path), run_time=2.0, rate_func=linear)
        self.vo_wait()
        serv = VGroup(serif("SERVICER", 34, BLUE_INK), note("the big job in the two-second loop", 15)
                      ).arrange(DOWN, buff=0.06).move_to(P(4.9, -2.3))
        team = note("landing software: M.I.T. Instrumentation Laboratory", 14).move_to(P(-4.4, -2.45))
        line("The landing software was written at M.I.T., by a team under the direction of Margaret Hamilton. They "
             "gave the biggest job in that loop a name. SERVICER. Remember it.", FadeIn(team), run_time=0.8)
        self.play(FadeIn(serv, shift=UP * 0.2), *[nodes[k][0].animate.set_stroke(BLUE_INK, width=4) for k in (1, 2, 3)],
                  run_time=1.2)
        self.vo_wait()
        wipe(ch, nodes, arcs, clock, hand, serv, team)

        # ================= the machine =================
        ch = chapter("2 · The machine")
        agc = VGroup(RoundedRectangle(corner_radius=0.1, width=3.4, height=2.0, stroke_color=INK, stroke_width=2.5,
                                      fill_color=GREY_BOX, fill_opacity=1),
                     serif("Apollo Guidance Computer", 18, INK)).move_to(P(-3.6, 1.2))
        agc[1].move_to(agc[0].get_top() + DOWN * 0.3)
        cpu = VGroup(Rectangle(width=1.7, height=0.8, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                               fill_opacity=1), serif("one processor", 18, INK)).move_to(agc[0].get_center() + P(0, -0.25))
        one = note("one thing at a time", 16, RED_INK).next_to(agc, DOWN, buff=0.15)
        line("The computer doing this is the Apollo Guidance Computer. It has one processor. It can only ever do one "
             "thing at a time.", FadeIn(ch), FadeIn(agc), FadeIn(cpu), run_time=0.9)
        self.play(FadeIn(one), run_time=0.6)
        self.vo_wait()
        tick = VGroup(serif("one trip to memory", 20, INK), serif("11.7 µs", 40, BLUE_INK),
                      note("11.72 millionths of a second", 14)).arrange(DOWN, buff=0.06).move_to(P(2.6, 2.2))
        add = MathTex(r"\text{add} = 2 \text{ trips} \approx 23.4\,\mu\text{s}", font_size=34, color=INK).move_to(
            P(2.6, 0.95))
        rate = VGroup(MathTex(r"\frac{1\ \text{s}}{23.4\ \mu\text{s}} \approx 42{,}700", font_size=38, color=RED_INK),
                      note("additions a second (our arithmetic)", 14)).arrange(DOWN, buff=0.05).move_to(P(2.6, -0.3))
        line("Its basic step, one trip to memory, takes eleven point seven microseconds. Adding two numbers takes two of "
             "those steps. So it manages roughly forty thousand additions a second.", FadeIn(tick), run_time=0.8)
        self.play(FadeIn(add), run_time=0.8)
        self.play(FadeIn(rate), run_time=0.8)
        self.vo_wait()
        grid = VGroup(*[Square(0.06, stroke_width=0.4, stroke_color=SEPIA, fill_color=PAPER, fill_opacity=1)
                        for _ in range(ERASABLE_WORDS)]).arrange_in_grid(32, 64, buff=0.01).move_to(P(0, -1.2))
        grid_l = VGroup(serif("2,048 words of working memory", 20, INK),
                        note("each square is one word · the only memory it can write to", 14)).arrange(
            DOWN, buff=0.04).next_to(grid, UP, buff=0.1)
        self.play(FadeOut(VGroup(tick, add, rate)), VGroup(agc, cpu, one).animate.scale(0.75).move_to(P(-4.9, 2.2)),
                  run_time=0.6)
        line("And it has two thousand and forty-eight words of working memory, the kind it can write to. That is all "
             "the scratch paper it has.", FadeIn(grid, lag_ratio=0.002), FadeIn(grid_l), run_time=2.0)
        self.vo_wait()
        line("So the real question is not how fast it is. It is how one processor shares its time between many jobs, "
             "without losing the one that matters most.", grid.animate.set_opacity(0.35), run_time=0.8)
        self.vo_wait()
        wipe(ch, agc, cpu, one, grid, grid_l)

        # ================= sharing one processor =================
        ch = chapter("3 · Sharing one processor")
        desk = VGroup(Rectangle(width=3.0, height=0.18, stroke_color=INK, stroke_width=2, fill_color=SEPIA,
                                fill_opacity=0.6),
                      Line(P(-1.3, -0.09), P(-1.3, -1.1), color=INK, stroke_width=2),
                      Line(P(1.3, -0.09), P(1.3, -1.1), color=INK, stroke_width=2)).move_to(P(-4.3, 0.0))
        clerk = headset_cameo(0.42).move_to(P(-4.3, 1.1))
        clerk_l = note("one clerk = one processor", 15).next_to(desk, DOWN, buff=0.55)
        names3 = [("display", 9, False), ("guidance", 1, True), ("log data", 7, False), ("steering", 2, True),
                  ("display", 9, False)]
        pile = VGroup(*[job_card(n, p, v, w=2.3) for n, p, v in names3]).arrange(DOWN, buff=0.12).move_to(P(-0.6, 0.6))
        pile_l = note("jobs waiting, in the order they arrived", 14).next_to(pile, UP, buff=0.12)
        line("Picture the jobs as cards on a desk, and one clerk who can work on one card at a time.", FadeIn(ch),
             FadeIn(desk), FadeIn(clerk), FadeIn(clerk_l), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.3) for c in pile], lag_ratio=0.25), FadeIn(pile_l),
                  run_time=1.4)
        self.vo_wait()
        # first come first served: timeline
        tl_y = -1.6
        fcfs_l = serif("first come, first served", 20, INK).move_to(P(2.7, 2.45))
        axis_t = Line(P(1.2, 1.4), P(6.2, 1.4), color=INK, stroke_width=1.5)
        deadline = VGroup(DashedLine(P(4.6, 2.1), P(4.6, 1.35), color=RED_INK, dash_length=0.08),
                          DashedLine(P(4.6, 0.0), P(4.6, -0.75), color=RED_INK, dash_length=0.08))
        dl_l = note("end of the two seconds", 13, RED_INK).move_to(P(5.65, 2.3))
        costs = [1.0, 1.3, 1.0, 0.9, 1.0]
        blocks = VGroup()
        x = 1.2
        for (n, p, v), c in zip(names3, costs):
            b = Rectangle(width=c, height=0.5, stroke_color=INK, stroke_width=1.2,
                          fill_color=BLUE_INK if v else FADED, fill_opacity=0.55).move_to(P(x + c / 2, 1.75))
            blocks.add(VGroup(b, serif(n, 15, PAPER if v else INK).move_to(b)))
            x += c
        for b in blocks:
            if b[1].width > b[0].width - 0.06:
                b[1].scale_to_fit_width(b[0].width - 0.06)
        late = note("steering finishes too late", 15, RED_INK).move_to(P(3.6, 1.05))
        line("The simplest rule is first come, first served. It's fair. But when there is too much to do, everything "
             "is late, including the card that steers the spacecraft.", FadeIn(fcfs_l), Create(axis_t),
             Create(deadline), FadeIn(dl_l), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in blocks], lag_ratio=0.6), run_time=2.4)
        self.play(Indicate(blocks[3], color=RED_INK), FadeIn(late), run_time=0.8)
        self.vo_wait()
        # priority
        laning = VGroup(serif("Hal Laning's rule", 20, INK),
                        note("every job carries a priority; the most important waiting job runs", 14)
                        ).arrange(DOWN, buff=0.04).move_to(P(3.6, 0.4))
        order = sorted(range(5), key=lambda k: names3[k][1])
        pblocks = VGroup()
        x = 1.2
        for k in order:
            n, p, v = names3[k]
            c = costs[k]
            b = Rectangle(width=c, height=0.5, stroke_color=INK, stroke_width=1.2,
                          fill_color=BLUE_INK if v else FADED, fill_opacity=0.55).move_to(P(x + c / 2, -0.35))
            lab = serif(n, 15, PAPER if v else INK).move_to(b)
            if lab.width > c - 0.06:
                lab.scale_to_fit_width(c - 0.06)
            pblocks.add(VGroup(b, lab))
            x += c
        axis_p = Line(P(1.2, -0.7), P(6.2, -0.7), color=INK, stroke_width=1.5)
        ok = note("the vital jobs are done in time; the display waits", 15, GREEN_INK).move_to(P(3.6, -1.05))
        line("In the early days at M.I.T., Hal Laning invented a better rule for this computer. Every job carries a "
             "priority. The computer always works on the most important job that is waiting.", FadeIn(laning),
             run_time=0.8)
        new_pile = VGroup(*[pile[k].copy() for k in order]).arrange(DOWN, buff=0.12).move_to(pile)
        self.play(*[Transform(pile[k], new_pile[i]) for i, k in enumerate(order)], run_time=1.2)
        self.play(Create(axis_p), LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in pblocks], lag_ratio=0.5),
                  run_time=2.2)
        self.play(FadeIn(ok), run_time=0.6)
        self.vo_wait()
        susp = VGroup(serif("a job in progress can be put aside", 18, INK),
                      note("when a more important one arrives", 14)).arrange(DOWN, buff=0.04).move_to(P(3.6, -1.9))
        line("If a more important job arrives, the one in progress is put aside, and picked up again later. Under too "
             "much load, it is the least important work that waits.", FadeIn(susp), run_time=0.8)
        self.vo_wait()
        wipe(fcfs_l, axis_t, deadline, dl_l, blocks, late, laning, pblocks, axis_p, ok, susp, pile, pile_l)

        # ---- core sets: the waiting room ----
        chairs = VGroup(*[chair(i) for i in range(CORE_SETS)]).arrange_in_grid(2, 4, buff=(0.2, 0.3)).move_to(P(2.2, 0.9))
        chairs_l = VGroup(serif("core sets", 24, INK), note("8 of them · 12 words each · per Eyles (2004)", 14)
                          ).arrange(DOWN, buff=0.04).next_to(chairs, UP, buff=0.15)
        bookmark = VGroup(mono("where it stopped", 14), mono("the numbers it was using", 14), mono("its priority", 14)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        bm_card = ink_card(bookmark, pad=0.15).move_to(P(-4.4, -0.9))
        bm_l = note("what a core set holds", 14).next_to(bm_card, UP, buff=0.08)
        line("But putting a job aside needs memory. The computer has to note where it stopped, and the numbers it was "
             "using. Each waiting job gets a small block for this, twelve words long, called a core set.",
             FadeIn(bm_card), FadeIn(bm_l), run_time=0.9)
        self.play(FadeIn(chairs[0]), FadeIn(chairs_l[0]), run_time=0.6)
        self.play(Indicate(chairs[0], color=BLUE_INK), run_time=0.8)
        self.vo_wait()
        vacs = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.0, height=0.8, stroke_color=SEPIA, stroke_width=1.6,
                                         fill_color=PAPER_DARK, fill_opacity=0.3) for _ in range(VAC_AREAS)]
                      ).arrange(RIGHT, buff=0.18).move_to(P(2.2, -1.35))
        vacs_l = VGroup(serif("scratch areas for vector arithmetic", 18, INK),
                        note("VAC areas: 5 of them · 43 words each · per Eyles", 14)).arrange(DOWN, buff=0.03
                                                                                             ).next_to(vacs, UP, buff=0.1)
        line("With so little memory, there are only eight core sets. Eight chairs in the waiting room. Jobs that do "
             "vector arithmetic also need a bigger scratch area. There are only five of those.",
             LaggedStart(*[FadeIn(c) for c in chairs[1:]], lag_ratio=0.2), FadeIn(chairs_l[1]), run_time=1.6)
        self.play(FadeIn(vacs, lag_ratio=0.2), FadeIn(vacs_l), run_time=1.2)
        self.vo_wait()
        fills = VGroup(*[card("job", BLUE_INK, w=1.05, size=14).move_to(c) for c in chairs])
        vfills = VGroup(*[card("job", BLUE_INK, w=0.85, size=14).move_to(v) for v in vacs])
        newcomer = card("new job", RED_INK, w=1.3, size=15).move_to(P(-1.6, 2.0))
        c1202 = VGroup(stamp(r"1202", RED_INK, size=40), note("no core set free", 14, RED_INK)).arrange(DOWN, buff=0.06)
        c1202.move_to(P(-2.0, 0.6))
        c1201 = VGroup(stamp(r"1201", RED_INK, size=40), note("no scratch area free", 14, RED_INK)).arrange(DOWN,
                                                                                                         buff=0.06)
        c1201.move_to(P(-2.0, -1.4))
        line("If a new job arrives and every chair is taken, the computer cannot even begin it. That is an executive "
             "overflow. With no core set free, the alarm is 1202. With no scratch area free, it is 1201.",
             FadeOut(bm_card), FadeOut(bm_l), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(f) for f in fills], lag_ratio=0.12), run_time=1.4)
        self.play(FadeIn(newcomer, shift=RIGHT * 0.3), run_time=0.6)
        self.play(newcomer.animate.shift(RIGHT * 0.5), run_time=0.3)
        self.play(newcomer.animate.shift(LEFT * 0.5), FadeIn(c1202, scale=1.3), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(f) for f in vfills], lag_ratio=0.12), run_time=1.0)
        self.play(FadeIn(c1201, scale=1.3), run_time=0.5)
        self.vo_wait()
        wipe(ch, chairs, chairs_l, vacs, vacs_l, fills, vfills, newcomer, c1202, c1201, desk, clerk, clerk_l)

        # ================= the budget =================
        ch = chapter("4 · The two-second budget")
        brace_t = VGroup(Line(P(-5, 1.55), P(5, 1.55), color=INK, stroke_width=1.5),
                         Line(P(-5, 1.45), P(-5, 1.65), color=INK, stroke_width=1.5),
                         Line(P(5, 1.45), P(5, 1.65), color=INK, stroke_width=1.5))
        brace_l = serif("two seconds", 22, INK).next_to(brace_t, UP, buff=0.1)
        line("So the whole landing depends on one thing: each two-second loop must finish inside its two seconds.",
             FadeIn(ch), Create(brace_t), FadeIn(brace_l), run_time=0.9)
        self.vo_wait()
        parts = [("SERVICER", 0.58, BLUE_INK), ("other jobs and tasks", 0.32, FADED), ("spare", 0.10, PAPER)]
        bar = time_bar(0.9, parts)
        bar_l = note("proportions schematic · spare time from Eyles", 14).next_to(bar, DOWN, buff=0.12)
        line("Let's draw one of those two seconds as a bar. Here is SERVICER, the biggest job. Here are the smaller jobs "
             "around it. And here is what is left over: the spare time.", run_time=0.4)
        for seg in bar:
            self.play(FadeIn(seg, shift=RIGHT * 0.2), run_time=1.0)
        self.play(FadeIn(bar_l), run_time=0.5)
        self.vo_wait()
        margins = VGroup(
            VGroup(serif("over 15%", 26, GREEN_INK), note("early in the descent", 14)).arrange(DOWN, buff=0.03),
            VGroup(serif("about 13%", 26, AMBER), note("once the landing radar is used", 14)).arrange(DOWN, buff=0.03),
            VGroup(serif("10% or less", 26, RED_INK), note("with one extra display running", 14)).arrange(DOWN,
                                                                                                         buff=0.03),
        ).arrange(RIGHT, buff=0.9).move_to(P(0, -0.85))
        eyles = VGroup(serif("Don Eyles", 18, INK), note("wrote the landing software · spare-time figures", 13)
                       ).arrange(DOWN, buff=0.02).move_to(P(0, -2.25))
        line("Don Eyles, one of the young programmers who wrote the landing software, puts the spare time at over "
             "fifteen percent early on, then about thirteen. With one extra display running, ten percent or less.",
             FadeIn(eyles), run_time=0.8)
        for m in margins:
            self.play(FadeIn(m, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        line("Ten percent. That is the whole safety margin. Now something starts to steal it.",
             Indicate(bar[2], color=RED_INK, scale_factor=1.15), run_time=1.0)
        self.vo_wait()
        wipe(ch, brace_t, brace_l, bar, bar_l, margins, eyles)

        # ================= the thief: counters =================
        ch = chapter("5 · The thief")
        # an angle sensor: a wheel with teeth, pulses
        wheel_c = P(-4.2, 0.7)
        wheel = VGroup(Circle(radius=0.95, stroke_color=INK, stroke_width=2.5, fill_color=PAPER_DARK, fill_opacity=0.6),
                       *[Line(wheel_c + 0.95 * np.array([np.cos(a), np.sin(a), 0]),
                              wheel_c + 1.12 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=2)
                         .shift(-wheel_c) for a in np.linspace(0, 2 * PI, 25)[:-1]]).move_to(wheel_c)
        pointer = Line(wheel_c, wheel_c + P(0.85, 0), color=RED_INK, stroke_width=3)
        sens_l = VGroup(serif("a sensor", 18, INK), note("one pulse per tiny step of movement", 14)).arrange(
            DOWN, buff=0.03).next_to(wheel, DOWN, buff=0.2)
        counter = VGroup(Rectangle(width=1.6, height=0.7, stroke_color=INK, stroke_width=2, fill_color=PAPER,
                                   fill_opacity=1), serif("counter", 14, FADED))
        counter[1].next_to(counter[0], UP, buff=0.05)
        counter.move_to(P(0.6, 0.7))
        count_val = ValueTracker(0)
        count_txt = always_redraw(lambda: mono(str(int(count_val.get_value())), 26, INK).move_to(counter[0]))
        wire = Line(wheel.get_right() + P(0.2, 0), counter.get_left(), color=SEPIA, stroke_width=2)
        line("To catch the thief, we first need to know how a computer feels the world. Many sensors do not send "
             "numbers. They send pulses. Each pulse means: the thing you are watching has moved by one tiny step.", FadeIn(ch), FadeIn(wheel), FadeIn(pointer),
             FadeIn(sens_l), Create(wire), FadeIn(counter), FadeIn(count_txt), run_time=1.0)
        for k in range(6):
            dot = Dot(wire.get_start(), radius=0.06, color=RED_INK)
            self.play(Rotate(pointer, angle=PI / 12, about_point=wheel_c), MoveAlongPath(dot, wire),
                      count_val.animate.set_value(k + 1), run_time=0.45, rate_func=linear)
            self.remove(dot)
        self.vo_wait()
        # instruction stream with stolen cycles
        prog_y = -1.75
        steps = VGroup()
        x = -5.6
        seq = "IIIcIIcIIIIcIIcI"
        for s in seq:
            w = 0.62
            col = RED_INK if s == "c" else BLUE_INK
            r = Rectangle(width=w, height=0.42, stroke_color=INK, stroke_width=1, fill_color=col, fill_opacity=0.55
                          ).move_to(P(x + w / 2, prog_y))
            lab = serif("+1" if s == "c" else "step", 12, PAPER).move_to(r)
            steps.add(VGroup(r, lab))
            x += w + 0.04
        steps_l = VGroup(note("the program's own steps", 14, BLUE_INK), note("counter steps slipped in between", 14,
                                                                             RED_INK)).arrange(RIGHT, buff=1.0
                                                                                               ).next_to(steps, UP,
                                                                                                         buff=0.12)
        cost = VGroup(serif("each +1 costs one trip to memory: 11.7 µs", 20, RED_INK),
                      note("the program never sees it; it just gets less time", 14)).arrange(DOWN, buff=0.04
                                                                                              ).next_to(steps, DOWN,
                                                                                                        buff=0.15)
        line("The hardware counts these pulses for the software. Each pulse makes the computer stop between two "
             "instructions, add one to a counter in memory, and carry on. The programs never see it happen. They just "
             "get a little less time.", FadeIn(steps_l), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.15), run_time=2.4)
        self.vo_wait()
        line("Each count costs one trip to memory: eleven point seven microseconds.", FadeIn(cost), run_time=0.8)
        self.vo_wait()
        wipe(wheel, pointer, sens_l, wire, counter, count_txt, steps, steps_l, cost)

        # ---- the rendezvous radar ----
        lm3 = lunar_module(1.25).move_to(P(-3.8, 0.3))
        rr = lm3[5]
        rr_ring = Circle(radius=0.35, stroke_color=RED_INK, stroke_width=3).move_to(rr[1].get_center())
        rr_l = VGroup(serif("rendezvous radar", 20, INK), note("for finding the command module on the way back up", 14),
                      note("on during the landing only to stay warm for an abort (Eyles)", 14)
                      ).arrange(DOWN, buff=0.03, aligned_edge=LEFT).move_to(P(1.8, 2.3)).align_to(P(-0.5, 0), LEFT)
        lead = Line(rr_ring.get_right(), rr_l.get_left() + P(-0.1, 0), color=RED_INK, stroke_width=1.5)
        line("Now, the rendezvous radar. It was meant for finding the command module later, on the way back up. During "
             "the landing it was left switched on, so it would be warm if they had to abort.", FadeIn(lm3),
             run_time=0.9)
        self.play(Create(rr_ring), Create(lead), FadeIn(rr_l), run_time=1.0)
        self.vo_wait()
        # two angles
        ant_c = P(2.2, -0.2)
        base = Rectangle(width=1.0, height=0.25, stroke_color=INK, stroke_width=2, fill_color=GREY_BOX,
                         fill_opacity=1).move_to(ant_c + P(0, -0.9))
        mast = Line(ant_c + P(0, -0.78), ant_c, color=INK, stroke_width=3)
        dishm = Arc(radius=0.55, start_angle=PI * 0.15, angle=PI * 0.7, color=INK, stroke_width=4).move_to(ant_c + P(0, 0.2))
        shaft = VGroup(Arc(radius=0.75, start_angle=-PI * 0.9, angle=PI * 0.8, color=BLUE_INK, stroke_width=2.5)
                       .move_to(ant_c + P(0, -0.95)).stretch(0.3, 1), note("angle 1 (shaft)", 14, BLUE_INK))
        shaft[1].next_to(shaft[0], DOWN, buff=0.08)
        trun = VGroup(Arc(radius=0.8, start_angle=-PI * 0.25, angle=PI * 0.5, color=BLUE_INK, stroke_width=2.5)
                      .move_to(ant_c + P(0.75, 0.2)), note("angle 2 (trunnion)", 14, BLUE_INK))
        trun[1].next_to(trun[0], RIGHT, buff=0.08)
        enc = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.5, height=0.45, stroke_color=INK, stroke_width=1.5,
                                        fill_color=PAPER, fill_opacity=1) for _ in range(2)]).arrange(DOWN, buff=0.15)
        enc.move_to(P(5.3, -1.3))
        enc_t = VGroup(*[serif(t, 13, INK).move_to(e) for t, e in zip(["angle 1 → pulses", "angle 2 → pulses"], enc)])
        line("Its two antenna angles were measured by devices that sent the computer exactly these pulses.",
             FadeIn(base), Create(mast), Create(dishm), run_time=0.8)
        self.play(FadeIn(shaft), FadeIn(trun), FadeIn(enc), FadeIn(enc_t), run_time=1.0)
        self.vo_wait()
        wipe(lm3, rr_ring, lead, rr_l)
        # 800 Hz phase
        tt = np.linspace(0, 4 * PI, 200)
        axw1 = P(-0.5, 1.5)
        axw2 = P(-0.5, 0.0)

        def wave(origin, phase, col):
            return VMobject(stroke_color=col, stroke_width=3).set_points_smoothly(
                [origin + P(t / (4 * PI) * 6.0 - 3.0, 0.45 * np.sin(t + phase)) for t in tt])
        w1 = wave(axw1, 0, BLUE_INK)
        w2 = wave(axw2, 0, BLUE_INK)
        w1_l = note("computer's 800 Hz power", 14).next_to(w1, LEFT, buff=0.1)
        w2_l = note("radar electronics' 800 Hz", 14).next_to(w2, LEFT, buff=0.1)
        doc = ink_card(VGroup(serif("design document", 16, INK), serif("✓  same frequency", 16, GREEN_INK),
                              serif("✗  in step (phase): not required", 16, RED_INK)).arrange(DOWN, buff=0.06,
                                                                                               aligned_edge=LEFT),
                       pad=0.18).move_to(P(-3.5, -1.65))
        self.play(FadeOut(VGroup(base, mast, dishm, shaft, trun)), enc.animate.move_to(P(5.3, 0.75)),
                  enc_t.animate.move_to(P(5.3, 0.75)), run_time=0.6)
        line("Both the radar electronics and the computer ran from eight hundred hertz power. The design document said "
             "the two supplies must match in frequency. It did not say they must also be in step.",
             Create(w1), Create(w2), FadeIn(w1_l), FadeIn(w2_l), run_time=1.4)
        self.play(FadeIn(doc, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        w2b = wave(axw2, PI / 2, RED_INK)
        shift_l = note("on Apollo 11: out of step by a random amount", 14, RED_INK).next_to(w2b, DOWN, buff=0.08)
        pulses = VGroup(*[Dot(radius=0.05, color=RED_INK) for _ in range(14)])
        line("On Apollo 11, they were out of step. The devices measuring the antenna's angles mistook that mismatch for "
             "movement. To them, the antenna never stopped moving. So they sent pulses nearly all the time, at their top "
             "rate: six thousand four hundred a second, for each angle.", Transform(w2, w2b), FadeIn(shift_l), run_time=1.2)
        rate_l = serif("6,400 pulses a second, each", 18, RED_INK).next_to(enc, DOWN, buff=0.2).align_to(enc, RIGHT)
        for k, d in enumerate(pulses):
            d.move_to(enc[k % 2].get_left() + P(-0.1 - 0.35 * (k // 2), 0))
        self.play(FadeIn(pulses, lag_ratio=0.1), FadeIn(rate_l), run_time=1.0)
        self.play(pulses.animate.shift(LEFT * 1.6).set_opacity(0), run_time=1.0, rate_func=linear)
        self.remove(pulses)
        self.vo_wait()
        wipe(w1, w2, w1_l, w2_l, doc, shift_l, enc, enc_t, rate_l)
        # the arithmetic
        eq = MathTex(r"2", r"\times", r"6{,}400", r"\times", r"11.72\ \mu\text{s}", r"=", r"0.150\ \text{s}",
                     font_size=56, color=INK).move_to(P(0, 1.3))
        labs = VGroup(note("angles", 15).next_to(eq[0], DOWN, buff=0.2),
                      note("pulses a second, each", 15).next_to(eq[2], DOWN, buff=0.2),
                      note("per pulse", 15).next_to(eq[4], DOWN, buff=0.2),
                      note("of every second", 15, RED_INK).next_to(eq[6], DOWN, buff=0.2))
        line("Let's add it up. Two angles. Six thousand four hundred pulses each, every second. Eleven point seven "
             "microseconds for each pulse. That comes to about fifteen percent of every second, gone.", FadeIn(ch),
             run_time=0.5)
        for idx, lab in [(0, 0), (2, 1), (4, 2)]:
            self.play(FadeIn(eq[idx]), FadeIn(labs[lab]), *([FadeIn(eq[idx + 1])] if idx < 4 else []), run_time=0.9)
        self.play(FadeIn(eq[5]), FadeIn(eq[6]), FadeIn(labs[3]), run_time=0.9)
        pct = serif("≈ 15% of the computer's time", 34, RED_INK).move_to(P(0, -0.3))
        self.play(FadeIn(pct, scale=1.1), run_time=0.8)
        self.vo_wait()
        hedge = VGroup(note("team's working figure at the time: 13%", 16),
                       note("Grumman's tests afterwards: at most 13.36%", 16),
                       note("the counters did not always run flat out", 14)).arrange(DOWN, buff=0.06).move_to(P(0, -1.5))
        line("Eyles's team, working it out at the time, used thirteen percent. Tests by Grumman afterwards found at most "
             "just over thirteen.", FadeIn(hedge), run_time=0.9)
        self.vo_wait()
        wipe(eq, labs, pct, hedge)
        # budget again
        bar2 = time_bar(1.3, [("SERVICER", 0.58, BLUE_INK), ("other jobs and tasks", 0.32, FADED),
                              ("spare", 0.10, PAPER)])
        end_l = DashedLine(P(5, 2.0), P(5, -0.2), color=INK)
        end_t = note("end of the two seconds", 13).next_to(end_l, UP, buff=0.05)
        steal = Rectangle(width=BAR_W * 0.13, height=0.55, stroke_color=RED_INK, stroke_width=1.5, fill_color=RED_INK,
                          fill_opacity=0.7).move_to(P(-5 + BAR_W * 0.065, 1.3))
        steal_t = serif("stolen ≈13%", 14, PAPER).move_to(steal)
        over = VGroup(serif("10% spare − 13% stolen = −3%", 28, RED_INK),
                      note("the loop no longer fits", 16, RED_INK)).arrange(DOWN, buff=0.06).move_to(P(0, -0.9))
        line("Ten percent spare. About thirteen percent stolen. The loop no longer fits in its two seconds.",
             FadeIn(bar2), Create(end_l), FadeIn(end_t), run_time=0.8)
        self.play(FadeIn(steal), FadeIn(steal_t), bar2.animate.shift(RIGHT * BAR_W * 0.13), run_time=1.2)
        self.play(FadeIn(over), run_time=0.7)
        self.vo_wait()
        wipe(ch, bar2, end_l, end_t, steal, steal_t, over)

        # ================= the pile-up =================
        ch = chapter("6 · The pile-up")
        cyc_w = 2.6
        x0 = -5.8
        cyc_lines = VGroup(*[DashedLine(P(x0 + k * cyc_w, 2.5), P(x0 + k * cyc_w, -0.1), color=INK, dash_length=0.07)
                             for k in range(5)])
        cyc_t = VGroup(*[note(f"cycle {k + 1}", 14).move_to(P(x0 + (k + 0.5) * cyc_w, 2.75)) for k in range(4)])
        chairs2 = VGroup(*[chair(i, w=1.25, h=0.5) for i in range(CORE_SETS)]).arrange(RIGHT, buff=0.12).move_to(
            P(0, -1.35))
        ch2_l = note("the 8 core sets", 14).next_to(chairs2, DOWN, buff=0.08)
        others = VGroup(*[card("other", FADED, w=1.1, size=13).move_to(chairs2[k]) for k in range(4)])
        others_l = note("schematic, not to scale · red ticks: time stolen by the radar · other jobs shown holding four "
                        "core sets", 13).move_to(P(0, -2.45))
        line("Watch what happens. SERVICER starts, but the stolen time pushes it past the end of its two seconds.",
             FadeIn(ch), Create(cyc_lines), FadeIn(cyc_t), FadeIn(chairs2), FadeIn(ch2_l), FadeIn(others),
             FadeIn(others_l), run_time=1.0)
        rows = [1.9, 1.3, 0.7, 0.1]
        copies = []
        seat = []
        for k in range(4):
            start = x0 + k * cyc_w
            length = cyc_w * (1.15 + 0.15 * k)
            r = Rectangle(width=length, height=0.42, stroke_color=INK, stroke_width=1.2, fill_color=BLUE_INK,
                          fill_opacity=0.45).move_to(P(start + length / 2, rows[k]))
            t = serif(f"SERVICER copy {k + 1}", 13, INK).move_to(P(start + 1.1, rows[k] + 0.08))
            slv = VGroup(*[Line(P(xx, rows[k] - 0.07), P(xx, rows[k] - 0.21), color=RED_INK, stroke_width=2.5)
                           for xx in np.arange(start + 0.12, start + length - 0.05, 0.3)])
            copies.append(VGroup(r, slv, t))
            seat.append(card(f"S{k + 1}", BLUE_INK, w=1.1, size=13).move_to(chairs2[4 + k]))
        self.play(GrowFromEdge(copies[0], LEFT), FadeIn(seat[0]), run_time=1.6)
        self.vo_wait()
        line("Right on time, the next cycle begins, and schedules a fresh copy of SERVICER. The old copy is still "
             "running, still holding its core set and its scratch area. So the new copy takes another.",
             run_time=0.5)
        self.play(GrowFromEdge(copies[1], LEFT), FadeIn(seat[1]), run_time=1.6)
        self.play(Indicate(seat[0], color=RED_INK), Indicate(seat[1], color=RED_INK), run_time=0.8)
        self.vo_wait()
        line("Every cycle, the shortfall grows, and another unfinished copy takes another chair.", run_time=0.5)
        self.play(GrowFromEdge(copies[2], LEFT), FadeIn(seat[2]), run_time=1.3)
        self.play(GrowFromEdge(copies[3], LEFT), FadeIn(seat[3]), run_time=1.3)
        self.vo_wait()
        nj = card("new SERVICER", RED_INK, w=1.8, size=13).move_to(P(-4.6, -0.45))
        st = stamp(r"1202", RED_INK, size=48).move_to(P(-2.2, -0.45)).set_z_index(5)
        line("Until a new job arrives and there is nowhere to put it. Executive overflow. 1202.",
             FadeIn(nj, shift=LEFT * 0.3), run_time=0.7)
        self.play(nj.animate.shift(DOWN * 0.25), run_time=0.3)
        self.play(nj.animate.shift(UP * 0.25), FadeIn(st, scale=1.4), run_time=0.5)
        self.vo_wait()

        # ================= the restart =================
        line("Here is the clever part. The computer does not freeze, and it does not give up. It restarts its own "
             "software.", FadeOut(nj), run_time=0.6)
        self.play(Flash(st.get_center(), color=RED_INK, line_length=0.4, num_lines=12), run_time=0.8)
        self.vo_wait()
        line("A restart throws away the whole queue. Then it rebuilds only the jobs that were marked as vital, and it "
             "rebuilds just the newest copy of each, from the last checkpoint it saved.",
             *[s.animate.set_opacity(0) for s in seat], *[o.animate.set_opacity(0) for o in others],
             *[c.animate.set_opacity(0.12) for c in copies[:3]], FadeOut(st), run_time=1.2)
        self.remove(*seat, *others)
        keep = VGroup(card("S4", BLUE_INK, w=1.1, size=13).move_to(chairs2[0]),
                      card("vital", BLUE_INK, w=1.1, size=13).move_to(chairs2[1]),
                      card("vital", BLUE_INK, w=1.1, size=13).move_to(chairs2[2]))
        chk = note("newest copy (S4) restarts from its last saved checkpoint", 14, BLUE_INK).move_to(P(3.2, -0.45))
        self.play(LaggedStart(*[FadeIn(k, shift=DOWN * 0.15) for k in keep], lag_ratio=0.3), FadeIn(chk), run_time=1.4)
        self.vo_wait()
        disp = VGroup(card("16/68 display monitor", FADED, w=2.6, size=13), note("not marked vital: gone", 14, RED_INK)
                      ).arrange(RIGHT, buff=0.2).move_to(P(-2.6, -0.45))
        cross = Cross(disp[0], stroke_color=RED_INK, stroke_width=3)
        line("Navigation and guidance come straight back. Anything not marked vital simply disappears. On Apollo 11, one "
             "of those was the display Aldrin had been watching.", FadeIn(disp), run_time=0.8)
        self.play(Create(cross), run_time=0.6)
        self.vo_wait()
        line("The pile of stale copies is gone, the load drops, and the landing goes on. The alarm was really the "
             "computer saying: I am overloaded, so I have dropped the least important work. Guidance and navigation "
             "carried on.", FadeOut(VGroup(*copies[:3])), run_time=0.8)
        self.vo_wait()
        rule2 = ink_card(VGroup(serif("why “go” was right", 20, INK),
                                serif("an alarm now and then: shedding load, keeping priorities", 17, GREEN_INK),
                                serif("abort only if: constant alarms, or guidance going wrong", 17, RED_INK)
                                ).arrange(DOWN, buff=0.08), pad=0.2).move_to(P(0, 1.3))
        line("That is why Garman's rule made sense. A 1202 now and then means the computer is shedding load and keeping "
             "its priorities. Only if the alarms came constantly, or the guidance numbers went wrong, would it be time "
             "to abort.", FadeOut(VGroup(cyc_lines, cyc_t, copies[3], chk)), FadeIn(rule2), run_time=1.0)
        self.vo_wait()
        wipe(ch, rule2, chairs2, ch2_l, others_l, keep, disp, cross)

        # ================= back to Eagle =================
        ch = chapter("7 · Back to Eagle")
        log = VGroup()

        def entry(t, who, text, col=INK):
            return VGroup(mono(t, 14, FADED), serif(who, 15, SEPIA), serif(text, 19, col, italic=True)
                          ).arrange(RIGHT, buff=0.2)
        e1 = entry("102:39:14", "Aldrin", "“Same alarm, and it appears to come up when we have a 16/68 up.”", RED_INK)
        e2 = entry("102:42:19", "Aldrin", "“Program Alarm. … 1201”", RED_INK)
        e3 = entry("102:42:25", "Duke", "“Roger. 1201 alarm. … We're Go. Same type. We're Go.”", GREEN_INK)
        e4 = entry("102:42:41", "Duke", "“Roger. 1202. We copy it.”", GREEN_INK)
        log = VGroup(e1, e2, e3, e4).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(0, 1.2))
        for e in log:
            if e.width > 12.4:
                e.scale_to_fit_width(12.4)
        log.align_to(P(-6.2, 0), LEFT)
        src = note("air-to-ground transcript, Apollo Lunar Surface Journal", 13).next_to(log, DOWN, buff=0.15
                                                                                         ).align_to(log, LEFT)
        line("Back on board, Aldrin notices a pattern. Same alarm, he says, and it appears to come up when we have a 16 "
             "68 up.", FadeIn(ch), FadeIn(e1), FadeIn(src), run_time=0.9)
        self.vo_wait()
        an = note("16/68: Verb 16, Noun 68, a display Aldrin had asked for", 15).move_to(P(0, -1.0))
        line("Later analysis agreed. With that display running, the load was enough to set off the alarm.", FadeIn(an),
             run_time=0.8)
        self.vo_wait()
        line("Three minutes later, lower down, a different number. 1201. Duke answers within seconds. Same type. We're "
             "go.", FadeOut(an), FadeIn(e2), run_time=0.8)
        self.wait(1.5)
        self.play(FadeIn(e3), run_time=0.8)
        self.vo_wait()
        lamps = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.06, width=1.3, height=0.55, stroke_color=INK,
                                                 stroke_width=1.6, fill_color=SCREEN, fill_opacity=1),
                                Text(c, font=MONO, font_size=22, color=PHOSPHOR)) for c in
                         ["1202", "1202", "1201", "1202", "1202"]]).arrange(RIGHT, buff=0.3).move_to(P(0, -1.2))
        for l_ in lamps:
            l_[1].move_to(l_[0])
        lamps_l = note("five alarms, in order (Eyles) · each followed by a restart", 14).next_to(lamps, DOWN, buff=0.1)
        line("Then 1202 again, twice. Five alarms in all. Each time, the computer restarted, dropped what it could "
             "spare, and carried on.", FadeIn(e4), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(l_, scale=1.2) for l_ in lamps], lag_ratio=0.3), FadeIn(lamps_l), run_time=1.8)
        self.vo_wait()
        wipe(log, src, lamps, lamps_l)
        # the boulders
        surf = moon_surface(-1.6, bottom=-2.7)
        crater = Ellipse(width=2.6, height=0.55, stroke_color=INK, stroke_width=2, fill_color="#c8bb9d",
                         fill_opacity=1).move_to(P(-0.6, -1.75))
        rocks = VGroup(*[boulder(x, y, r) for x, y, r in [(-2.2, -1.62, 0.16), (-1.9, -1.55, 0.11), (0.9, -1.6, 0.18),
                                                           (1.25, -1.52, 0.12), (0.6, -1.5, 0.09), (-2.6, -1.5, 0.1),
                                                           (-0.6, -1.4, 0.13)]])
        lm4 = lunar_module(0.55).move_to(P(-4.8, 1.6))
        fl4 = always_redraw(lambda: flame(lm4, 0.55))
        cr_l = note("a crater ringed by boulders, some 2 to 3 metres across · drawing schematic", 14).move_to(P(0, -2.45))
        line("And now the computer is not the only problem. The spot it is steering them to is a crater, surrounded by "
             "boulders, some two or three metres across.", FadeIn(surf), FadeIn(crater), FadeIn(rocks), FadeIn(lm4),
             FadeIn(cr_l), run_time=1.0)
        self.add(fl4)
        self.play(lm4.animate.move_to(P(-1.6, 0.6)), run_time=2.5, rate_func=linear)
        self.vo_wait()
        p66 = VGroup(mono("102:43:22", 14, FADED), note("Armstrong takes over part of the control (P66)", 15)
                     ).arrange(RIGHT, buff=0.2).move_to(P(2.6, 2.6))
        line("Armstrong takes over part of the control, and flies on, beyond the rocks, looking for a smooth place to "
             "land.", FadeIn(p66), run_time=0.7)
        self.play(lm4.animate.move_to(P(3.6, 0.3)), run_time=3.0, rate_func=smooth)
        self.vo_wait()
        gauge = VGroup(Rectangle(width=0.5, height=2.2, stroke_color=INK, stroke_width=2),
                       note("fuel", 14)).arrange(DOWN, buff=0.08).move_to(P(-5.6, 1.0))
        level = Rectangle(width=0.44, height=0.5, stroke_width=0, fill_color=AMBER, fill_opacity=0.8)
        level.move_to(gauge[0].get_bottom() + UP * 0.28)
        calls = VGroup(VGroup(mono("102:45:02", 14, FADED), serif("“60 seconds”", 24, RED_INK, italic=True)
                              ).arrange(RIGHT, buff=0.2),
                       VGroup(mono("102:45:31", 14, FADED), serif("“30 seconds”", 24, RED_INK, italic=True)
                              ).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(P(-2.6, 2.6))
        bingo = note("time left before the call: land within 20 seconds, or abort", 13).next_to(calls, DOWN, buff=0.08)
        line("The fuel is running down. Houston calls sixty seconds, the time left before they must land or abort. Then "
             "thirty.", FadeIn(gauge), FadeIn(level), FadeIn(calls[0]), FadeIn(bingo), run_time=0.8)
        self.play(level.animate.stretch_to_fit_height(0.3, about_edge=DOWN), run_time=1.5)
        self.play(FadeIn(calls[1]), level.animate.stretch_to_fit_height(0.15, about_edge=DOWN), run_time=1.5)
        self.vo_wait()
        foot = surf[0].get_top()[1] - 0.05
        contact = VGroup(mono("102:45:40", 14, FADED), serif("“Contact light.”", 24, INK, italic=True)
                         ).arrange(RIGHT, buff=0.2).move_to(P(2.6, 2.0))
        line("Contact light.", lm4.animate.shift(DOWN * (lm4.get_bottom()[1] - foot - 0.05)), FadeIn(contact),
             run_time=2.0)
        self.remove(fl4)
        self.vo_wait()
        landed = VGroup(mono("102:45:58", 14, FADED),
                        VGroup(serif("“Houston, Tranquility Base here.", 26, INK, italic=True),
                               serif("The Eagle has landed.”", 26, INK, italic=True)).arrange(DOWN, buff=0.04,
                                                                                               aligned_edge=LEFT)
                        ).arrange(RIGHT, buff=0.2).move_to(P(1.6, 1.0))
        line("Houston, Tranquility Base here. The Eagle has landed.", FadeOut(p66), FadeIn(landed), run_time=1.0)
        self.vo_wait()
        reply = note("Duke: “… You got a bunch of guys about to turn blue. We're breathing again. Thanks a lot.”", 16
                     ).move_to(P(0.6, 0.05))
        line("And Duke, in Houston: you got a bunch of guys about to turn blue. We're breathing again. Thanks a lot.",
             FadeIn(reply), run_time=0.8)
        self.vo_wait()
        fuel_l = VGroup(serif("about 45 seconds of fuel left", 22, INK),
                        note("including about 20 seconds needed for an abort · post-flight analysis, via ALSJ", 14)
                        ).arrange(DOWN, buff=0.04).move_to(P(-1.4, -0.75))
        line("Later analysis found they had landed with fuel for about forty-five seconds more, about twenty of them "
             "needed for an abort.", FadeIn(fuel_l), run_time=0.8)
        self.vo_wait()
        wipe(ch, surf, crater, rocks, lm4, cr_l, gauge, level, calls, bingo, contact, landed, reply, fuel_l)

        # ================= aftermath =================
        ch = chapter("8 · Finding the thief")
        silver = headset_cameo(0.6).move_to(P(-4.3, 1.0))
        silver_l = cameo_label("George Silver", "M.I.T. team").next_to(silver, DOWN, buff=0.12)
        idea = ink_card(VGroup(serif("something is stealing", 20, INK), serif("the computer's time", 20, INK),
                               note("…as in a test of an earlier lunar module", 14)).arrange(DOWN, buff=0.04),
                        pad=0.2).move_to(P(-0.6, 1.4))
        line("At M.I.T., the team hunted for the thief. George Silver worked out that something was "
             "stealing the computer's time, and remembered a test of an earlier lunar module where it had happened "
             "before.", FadeIn(ch), FadeIn(silver), FadeIn(silver_l), run_time=0.9)
        self.play(FadeIn(idea, shift=RIGHT * 0.2), run_time=0.9)
        self.vo_wait()
        clockc = VGroup(serif("21 July, morning", 20, INK), serif("less than an hour before lift-off", 20, RED_INK),
                        note("for the climb back up, the radar switch was in its other position", 14)
                        ).arrange(DOWN, buff=0.06).move_to(P(2.4, -0.4))
        line("The warning reached the M.I.T. people in Houston on the morning of the twenty-first of July, less than an "
             "hour before Eagle lifted off from the Moon. For the climb back up, the radar switch was in its other "
             "position, the one that does not steal time.", FadeIn(clockc), run_time=0.9)
        self.vo_wait()
        fixes = ink_card(VGroup(serif("seen in testing before, written down, never fixed", 17, INK),
                                serif("later flights: checklist changed", 17, GREEN_INK),
                                serif("software: zero the radar counters when not needed", 17, GREEN_INK)
                                ).arrange(DOWN, buff=0.06, aligned_edge=LEFT), pad=0.2).move_to(P(1.5, -1.95))
        line("The problem had been seen in testing of an earlier lunar module, and written down, but never fixed. For "
             "later flights the checklist was changed, and the software was changed to zero the radar counters when "
             "they were not needed.", FadeOut(clockc), FadeIn(fixes), run_time=0.9)
        self.vo_wait()
        wipe(ch, silver, silver_l, idea, fixes)

        # ================= why it matters =================
        ch = chapter("9 · What saved the landing")
        three = VGroup(
            ink_card(VGroup(serif("1 · Priorities", 24, INK), note("decide in advance what can wait", 15)
                            ).arrange(DOWN, buff=0.06), pad=0.25),
            ink_card(VGroup(serif("2 · Restarts", 24, INK), note("keep the vital work, drop the rest", 15)
                            ).arrange(DOWN, buff=0.06), pad=0.25),
            ink_card(VGroup(serif("3 · Practice", 24, INK), note("people who knew which alarms mattered", 15)
                            ).arrange(DOWN, buff=0.06), pad=0.25)).arrange(RIGHT, buff=0.4).move_to(P(0, 1.0))
        for c in three:
            if c.width > 4.0:
                c.scale_to_fit_width(4.0)
        three.arrange(RIGHT, buff=0.35).move_to(P(0, 1.0))
        line("So what saved the landing? Not luck. Three ideas, built in long before.", FadeIn(ch), run_time=0.7)
        self.vo_wait()
        line("First, priorities. When there is too much to do, decide in advance what can wait.",
             FadeIn(three[0], shift=UP * 0.2), run_time=0.8)
        self.vo_wait()
        line("Second, restarts that keep the vital work, and drop the rest.", FadeIn(three[1], shift=UP * 0.2),
             run_time=0.8)
        self.vo_wait()
        line("And third, people who had practised. Who knew, within seconds, which alarms mattered and which did not.",
             FadeIn(three[2], shift=UP * 0.2), run_time=0.8)
        self.vo_wait()
        today = note("today: flight computers, car controllers and phones also share time by priority", 17, RED_INK
                     ).move_to(P(0, -1.0))
        line("Today the same ideas run inside aircraft, cars and phones. Systems that must react on time are built to "
             "know what to drop when they are overloaded.", FadeIn(today), run_time=0.8)
        self.vo_wait()
        wipe(ch, three, today)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to([0, 3.2, 0])
        code_lines = [
            ("jobs = {  # name: (priority, cost, vital)", FADED),
            ('  "guidance": (1, 3, True), "steering": (2, 2, True),', INK),
            ('  "engine":   (3, 2, True), "display":  (9, 2, False)}', INK),
            ("SLOTS, BUDGET, THIEF = 8, 10, 0.13", INK),
            ("queue = []", INK),
            ("for tick in range(40):", INK),
            ("    queue += list(jobs)          # every job wanted again", INK),
            ("    queue.sort(key=lambda j: jobs[j][0])", INK),
            ("    time = BUDGET * (1 - THIEF)  # the thief's share", RED_INK),
            ("    while queue and jobs[queue[0]][1] <= time:", INK),
            ("        time -= jobs[queue.pop(0)][1]", INK),
            ("    if len(queue) > SLOTS:       # no free slot: 1202", RED_INK),
            ("        queue = [j for j in queue if jobs[j][2]]", BLUE_INK),
        ]
        code = VGroup(*[mono(t, 15, c) for t, c in code_lines]).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
        cw = mono("MMMMMMMMMM", 15).width / 10
        for (t, _), m in zip(code_lines, code):
            m.shift(RIGHT * cw * (len(t) - len(t.lstrip(" "))))
        code_card = ink_card(code, pad=0.22)
        if code_card.width > 6.9:
            code_card.scale_to_fit_width(6.9)
        code_card.move_to(P(-3.0, 0.5))
        code_l = note("our own toy, not Apollo code", 13).next_to(code_card, DOWN, buff=0.08)
        rows_ = code_card[2]
        line("Try it yourself. You can rebuild Laning's idea in about a dozen lines of Python.", FadeIn(tiy),
             FadeIn(code_card[0]), FadeIn(code_card[1]), FadeIn(code_l), run_time=0.8)
        self.vo_wait()
        line("Make four jobs, each with a priority, a cost, and a flag for whether it is vital. Give the computer ten "
             "units of time each cycle.", LaggedStart(*[FadeIn(m) for m in rows_[:4]], lag_ratio=0.3), run_time=1.6)
        self.vo_wait()
        line("Each cycle, every job is wanted again. Sort the queue so the most important job comes first, and do jobs "
             "until the time runs out.", LaggedStart(*[FadeIn(rows_[k]) for k in (4, 5, 6, 7, 9, 10)], lag_ratio=0.25),
             run_time=1.8)
        self.vo_wait()
        ax = Axes(x_range=[0, 40, 10], y_range=[0, 12, 4], x_length=4.6, y_length=2.7,
                  axis_config={"color": INK, "stroke_width": 2, "include_tip": False, "font_size": 18,
                               "decimal_number_config": {"color": INK, "num_decimal_places": 0}},
                  ).add_coordinates().move_to(P(3.6, 0.75))
        ax_x = note("cycle", 14).next_to(ax.x_axis, DOWN, buff=0.35)
        ax_y = note("jobs waiting", 14).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.35)
        slots_line = DashedLine(ax.c2p(0, 8), ax.c2p(40, 8), color=SEPIA)
        slots_t = note("8 slots", 13).next_to(ax.c2p(40, 8), RIGHT, buff=0.08)
        xs = list(range(40))
        calm = ax.plot_line_graph(xs, [h + 0.15 for h in _h0], line_color=BLUE_INK, add_vertex_dots=False,
                                  stroke_width=5)
        noreset = ax.plot_line_graph(xs[:11], _h2[:11], line_color=FADED, add_vertex_dots=False, stroke_width=3)
        saw = ax.plot_line_graph(xs, _h1, line_color=RED_INK, add_vertex_dots=False, stroke_width=3)
        marks = VGroup(*[serif("1202", 12, RED_INK).next_to(ax.c2p(t, 9), UP, buff=0.02) for t in _a1])
        plot_l = note("output of the code at left", 13).next_to(ax, UP, buff=0.12)
        legend = VGroup(note("blue: no thief, nothing waits", 13, BLUE_INK),
                        note("red: thief 13%, restart keeps vital jobs", 13, RED_INK),
                        note("grey: thief, no restart: the pile never stops growing", 13)
                        ).arrange(DOWN, buff=0.03, aligned_edge=LEFT).next_to(ax_x, DOWN, buff=0.06)
        line("Now add a thief that takes thirteen percent of the time. Leftover jobs start to pile up.",
             FadeIn(rows_[8]), Create(ax), FadeIn(ax_x), FadeIn(ax_y), FadeIn(plot_l), run_time=1.0)
        self.play(Create(calm), FadeIn(legend[0]), Create(slots_line), FadeIn(slots_t), run_time=1.0)
        self.play(Create(noreset), FadeIn(legend[2]), run_time=1.6, rate_func=linear)
        self.vo_wait()
        line("If the pile grows past eight, you have a 1202. Restart, keeping only the vital jobs.",
             FadeIn(rows_[11]), FadeIn(rows_[12]), run_time=0.8)
        self.play(Create(saw), FadeIn(legend[1]), run_time=2.0, rate_func=linear)
        self.play(FadeIn(marks, lag_ratio=0.2), run_time=0.8)
        self.vo_wait()
        okk = note("guidance ran every cycle · the display never did", 14, BLUE_INK).next_to(legend, DOWN, buff=0.05)
        line("Run it, and plot the queue. Guidance runs every single cycle. The display never gets a turn. Then try "
             "changing the numbers. Make the display vital, or take the restart away, and watch what breaks.",
             FadeIn(okk), run_time=0.8)
        self.vo_wait()
        wipe(tiy, code_card, code_l, ax, ax_x, ax_y, slots_line, slots_t, calm, noreset, saw, marks, plot_l, legend, okk)

        # ================= close =================
        last = VGroup(serif("On the way to the Moon, the computer was overloaded five times.", 30, INK),
                      serif("It never lost track of what mattered most.", 30, INK),
                      serif("And neither did the people listening to it.", 30, RED_INK)).arrange(DOWN, buff=0.25)
        last.move_to([0, 0.6, 0])
        line("On the way to the Moon, the computer was overloaded five times. It never lost track of what mattered "
             "most. And neither did the people listening to it.", FadeIn(last, lag_ratio=0.4), run_time=2.4)
        self.vo_wait()
        self.play(clear(), FadeOut(last), run_time=0.8)
        end = VGroup(serif("Science Stories", 40, INK), ornament(2.6),
                     note("story after D. A. Mindell, Digital Apollo: Human and Machine in Spaceflight (2008) · sources "
                          "in the episode notes", 17),
                     note("facts checked against D. Eyles, Tales from the Lunar Module Guidance Computer (2004), the "
                          "Apollo Lunar Surface Journal, NASA SP-350, collectSPACE, Space.com, Monash Lens, Air & Space "
                          "and Wikipedia", 15),
                     note("silhouettes stylised, not likenesses · spacecraft, consoles, bars and the pile-up drawn "
                          "schematically · Manim · synthetic narration", 15)).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(3.0)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


# ===================================================================================================
class Alarm1202Thumb(Scene):
    """Channel-style thumbnail. Render:  manim -qh -s episodes/I024_apollo_1202.py Alarm1202Thumb"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # left: the two-second bar that no longer fits, the thief's slivers, and the alarm
        bx0, bw, by = -6.1, 5.3, 1.5
        segs = [(0.58, BLUE_INK, "SERVICER"), (0.32, FADED, "other jobs"), (0.10, PAPER, "spare")]
        bar = VGroup()
        x = bx0
        for f, col, n in segs:
            r = Rectangle(width=bw * f, height=0.7, stroke_color=INK, stroke_width=2, fill_color=col,
                          fill_opacity=0.6 if col != PAPER else 0).move_to(P(x + bw * f / 2, by))
            t = serif(n, 18, PAPER if col == BLUE_INK else INK).move_to(r)
            if t.width > r.width - 0.1:
                t.scale_to_fit_width(r.width - 0.1)
            bar.add(VGroup(r, t))
            x += bw * f
        end = DashedLine(P(bx0 + bw, by + 0.75), P(bx0 + bw, -1.4), color=INK, stroke_width=2.5)
        sec = serif("2 seconds", 20, INK).next_to(VGroup(bar), UP, buff=0.12)
        bar2 = bar.copy().shift(DOWN * 1.35 + RIGHT * bw * 0.13)
        steal = Rectangle(width=bw * 0.13, height=0.7, stroke_width=0, fill_color=RED_INK, fill_opacity=0.85
                          ).move_to(P(bx0 + bw * 0.065, by - 1.35))
        steal_t = serif("radar", 16, PAPER).move_to(steal)
        arrow = Arrow(P(bx0 + 1.2, by - 0.42), P(bx0 + 1.2, by - 0.95), buff=0, color=RED_INK, stroke_width=6,
                      max_tip_length_to_length_ratio=0.45)
        over = serif("doesn't fit", 22, RED_INK, italic=True).next_to(bar2, DOWN, buff=0.12).align_to(bar2, RIGHT)
        dk = dsky("1202").scale(0.62).move_to(P(-4.6, -1.95))
        dk[1][5][0].set_fill(AMBER, 1)
        st = stamp(r"1202", RED_INK, size=54).move_to(P(-1.9, -1.95))
        left = VGroup(bar, end, sec, bar2, steal, steal_t, arrow, over, dk, st)
        # right: title
        t1 = serif("The 1202", 78, INK, bold=True)
        t2 = serif("Alarm", 78, INK, bold=True)
        hook = serif("13% of its time, stolen", 34, RED_INK, bold=True)
        s1 = serif("why Apollo 11's computer overloaded", 24, INK, italic=True)
        s2 = serif("and why Houston said “go”", 24, SEPIA, italic=True)
        s3 = serif("20 July 1969", 22, FADED, italic=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.25,
                                                                                      aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.6))
        block.move_to(P(3.6, 0.1)).align_to(P(0.75, 0), LEFT)
        self.add(left, block)


# ===================================================================================================
class Alarm1202Short(ShortScene):
    """Vertical Short. Render:  manim -qh -r 1080,1920 --frame_rate 30 episodes/I024_apollo_1202.py Alarm1202Short"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text, 27)]).arrange(DOWN, buff=0.07)
            if new.width > 3.8:
                new.scale_to_fit_width(3.8)
            new.move_to([0, -1.85, 0])
            if new.get_top()[1] > -1.15:
                new.shift(DOWN * (new.get_top()[1] + 1.15))
            bg = BackgroundRectangle(new, color=PAPER, fill_opacity=0.85, buff=0.08)
            new = VGroup(bg, new)
            anim = FadeIn(new, shift=UP * 0.08) if caption[0] is None else \
                AnimationGroup(FadeOut(caption[0], run_time=0.25), FadeIn(new, shift=UP * 0.08), lag_ratio=0.5)
            caption[0] = new
            return anim

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        lm = lunar_module(0.45).move_to(P(-0.9, 2.3))
        dk = dsky("1202").scale(0.55).move_to(P(0.95, 2.2))
        prog = dk[1][5][0]
        tag = note("Apollo 11 · 20 July 1969 · drawings schematic", 11).move_to(P(0, 1.2))
        line("The twentieth of July, 1969. Five minutes from the Moon, Apollo 11's computer flashes an alarm. 1202.",
             FadeIn(lm), FadeIn(dk), FadeIn(tag), run_time=0.9)
        for _ in range(2):
            self.play(prog.animate.set_fill(AMBER, 1), run_time=0.25)
            self.play(prog.animate.set_fill(PAPER, 1), run_time=0.25)
        self.play(prog.animate.set_fill(AMBER, 1), run_time=0.25)
        self.vo_wait()
        # the bar
        bw, bx0, by = 3.0, -1.85, 0.8
        segs = [(0.58, BLUE_INK, "guidance"), (0.32, FADED, "other"), (0.10, PAPER, "spare")]
        bar = VGroup()
        x = bx0
        for f, col, n in segs:
            r = Rectangle(width=bw * f, height=0.45, stroke_color=INK, stroke_width=1.5, fill_color=col,
                          fill_opacity=0.6 if col != PAPER else 0).move_to(P(x + bw * f / 2, by))
            t = serif(n, 12, PAPER if col == BLUE_INK else INK).move_to(r)
            if t.width > r.width - 0.06:
                t.scale_to_fit_width(r.width - 0.06)
            bar.add(VGroup(r, t))
            x += bw * f
        end = DashedLine(P(bx0 + bw, by + 0.35), P(bx0 + bw, by - 0.35), color=INK)
        sec = note("two seconds of computer time", 12).next_to(bar, UP, buff=0.08)
        line("Every two seconds, the computer ran its whole landing loop, with only about ten percent of the time to "
             "spare.", FadeOut(tag), FadeIn(bar), Create(end), FadeIn(sec), run_time=1.0)
        self.vo_wait()
        steal = Rectangle(width=bw * 0.13, height=0.45, stroke_width=0, fill_color=RED_INK, fill_opacity=0.85
                          ).move_to(P(bx0 + bw * 0.065, by))
        st_t = serif("radar", 11, PAPER).move_to(steal)
        line("Then a radar, switched on just in case, began stealing thirteen percent of its time.",
             FadeIn(steal), FadeIn(st_t), bar.animate.shift(RIGHT * bw * 0.13), run_time=1.2)
        over = serif("it no longer fits", 18, RED_INK, italic=True).move_to(P(-0.2, by - 0.5))
        self.play(FadeIn(over), run_time=0.5)
        self.vo_wait()
        q = VGroup(serif("abort?", 26, RED_INK), serif("or trust it?", 26, GREEN_INK)).arrange(DOWN, buff=0.08
                                                                                                ).move_to(P(0, -0.35))
        line("Unfinished jobs began to pile up, until there was nowhere to put the next one. Alarm.", run_time=0.6)
        self.vo_wait()
        line("In Houston, a twenty-six-year-old had seconds to decide. Abort the landing, or trust a computer that said "
             "it was overloaded?", FadeOut(over), FadeIn(q, lag_ratio=0.4), run_time=1.0)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)).arrange(
            DOWN, buff=0.06).move_to(P(0, -0.35))
        line("The full story is on the channel.", FadeOut(q), FadeIn(chan), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
