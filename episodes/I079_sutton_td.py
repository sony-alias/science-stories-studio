"""I079 Sutton's Guess (The Rat, the Reward and the Guess), a Science Stories episode.

Story after Richard S. Sutton and Andrew G. Barto, Reinforcement Learning: An Introduction (2nd ed., 2018),
Ch. 1, Section 1.7 "Early History of Reinforcement Learning". Facts checked against Thorndike (1898), Sutton (1988),
Schultz, Dayan and Montague (1997) and the ACM Turing Award pages (2025). Script and sources: episodes/I079_script.md
The corridor, its prediction errors and the cup game are real computations below; the kitten curve and the
dopamine spikes are schematics, labelled on screen.

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I079_sutton_td.py SuttonTD
Then:    scripts/finish_video.sh media/videos/I079_sutton_td/1080p30/SuttonTD.mp4 out/I079_sutton_td.mp4
Thumb:   manim -qh -s episodes/I079_sutton_td.py SuttonThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I079_sutton_td.py SuttonShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Edward Thorndike": "ˈɛdwɚd θˈɔːɹndaɪk",
    "Thorndike's": "θˈɔːɹndaɪks",
    "Thorndike": "θˈɔːɹndaɪk",
    "Sutton's": "sˈʌtənz",
    "Sutton": "sˈʌtən",
    "Barto": "bˈɑːɹtoʊ",
    "Amherst": "ˈæmɚst",
    "Wolfram Schultz": "wˈʊlfɹæm ʃˈʊlts",
    "Schultz": "ʃˈʊlts",
    "Peter Dayan": "pˈiːɾɚ dˈeɪən",
    "Read Montague": "ɹˈiːd mˈɑːntəɡjuː",
    "AlphaGo": "ˈælfəɡˌoʊ",
    "Turing": "tˈʊɹɪŋ",
    "ChatGPT": "tʃˈætdʒˌiːpˌiːtˈiː",
})

# ---------------- the corridor: TD(0), six squares, reward 1 at the end, step size one half ----------------
N_SQ, ALPHA = 6, 0.5


def walk(V, reward=1.0, update=True):
    """One walk left to right. Returns the prediction errors: entering (from a moment that predicts nothing),
    then one for each step off a square (the last one collects the reward)."""
    errs = [V[0] - 0.0]
    for i in range(N_SQ):
        nxt = V[i + 1] if i < N_SQ - 1 else 0.0
        r = reward if i == N_SQ - 1 else 0.0
        d = r + nxt - V[i]
        if update:
            V[i] += ALPHA * d
        errs.append(d)
    return errs


HIST_V, HIST_E = [np.zeros(N_SQ)], []
_V = np.zeros(N_SQ)
for _ in range(40):
    HIST_E.append(walk(_V))
    HIST_V.append(_V.copy())
assert list(HIST_V[1]) == [0, 0, 0, 0, 0, 0.5]                     # "jumps to one half"
assert list(HIST_V[2]) == [0, 0, 0, 0, 0.25, 0.75]
assert HIST_E[0][-1] == 1.0 and max(abs(e) for e in HIST_E[0][:-1]) == 0   # first walk: surprise only at the end
assert HIST_E[-1][0] > 0.999 and max(abs(e) for e in HIST_E[-1][1:]) < 1e-3  # after 40: surprise only on entering
OMIT_E = walk(HIST_V[-1].copy(), reward=0.0, update=False)
assert OMIT_E[-1] < -0.999                                           # missing reward: a dip

# ---------------- the cup game: favourite cup 60 %, step one tenth ----------------
CUP_P = [0.2, 0.6, 0.2]
_crng = np.random.default_rng(79)
CUP_G = [np.ones(3) / 3]
for _ in range(40):
    k = _crng.choice(3, p=CUP_P)
    s = np.zeros(3)
    s[k] = 1
    CUP_G.append(CUP_G[-1] + 0.1 * (s - CUP_G[-1]))
assert CUP_G[30].argmax() == 1 and CUP_G[40].argmax() == 1
_ok = 0
for seed in range(500):                                              # "usually": about 96 % of games
    r_ = np.random.default_rng(seed)
    g_ = np.ones(3) / 3
    for _ in range(30):
        x_ = np.zeros(3)
        x_[r_.choice(3, p=CUP_P)] = 1
        g_ += 0.1 * (x_ - g_)
    _ok += g_.argmax() == 1
assert 0.9 < _ok / 500 < 0.99


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def plain_cameo(scale=0.85):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)          # no moustache: a plain modern profile, stylised
    return c


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


def fmt(v):
    if abs(v) < 0.005:
        return "0"
    return f"{v:.2f}".rstrip("0").rstrip(".") if abs(v) < 0.995 else "1"


class Corridor(VGroup):
    """Six squares with a value bar and number in each, an entrance arrow and a reward at the end."""

    def __init__(self, center=P(0, 0.9), size=1.25, gap=0.12, bar_h=1.1):
        super().__init__()
        self.size, self.bar_h = size, bar_h
        self.sqs = VGroup(*[Square(size, stroke_color=INK, stroke_width=2.2, fill_color="#f7efdc", fill_opacity=0.8)
                            for _ in range(N_SQ)]).arrange(RIGHT, buff=gap).move_to(center)
        self.door = VGroup(Arrow(self.sqs[0].get_left() + LEFT * 0.9, self.sqs[0].get_left() + LEFT * 0.05,
                                 color=SEPIA, buff=0, stroke_width=4), note("enter", 15, SEPIA))
        self.door[1].next_to(self.door[0], UP, buff=0.05)
        g = self.sqs[-1].get_right() + RIGHT * 0.75
        self.goal = VGroup(Star(5, outer_radius=0.36, color=RED_INK, fill_color=RED_INK, fill_opacity=0.9),
                           note("reward +1", 15, RED_INK)).arrange(DOWN, buff=0.08).move_to(g)
        self.bars = VGroup()
        self.nums = VGroup()
        for s in self.sqs:
            self.bars.add(self._bar(s, 0.0))
            self.nums.add(serif("0", 26, INK).move_to(s.get_center() + UP * 0.25))
        self.add(self.sqs, self.door, self.goal, self.bars, self.nums)

    def _bar(self, s, v):
        h = max(0.001, v) * (self.size - 0.2)
        return Rectangle(width=self.size - 0.3, height=h, stroke_width=0, fill_color=RED_INK,
                         fill_opacity=0.35 if v > 0 else 0).move_to(s.get_bottom() + UP * (0.1 + h / 2))

    def set_values(self, V):
        anims = []
        for i, s in enumerate(self.sqs):
            anims.append(Transform(self.bars[i], self._bar(s, V[i])))
            anims.append(Transform(self.nums[i], serif(fmt(V[i]), 26, INK if V[i] < 0.995 else RED_INK)
                                   .move_to(s.get_center() + UP * 0.25)))
        return anims


class ErrorRow(VGroup):
    """Seven bars under the corridor: the prediction error on entering and after each step."""

    def __init__(self, cor, y=-1.15, unit=0.75):
        super().__init__()
        self.unit, self.y = unit, y
        xs = [cor.door[0].get_center()[0]] + [s.get_right()[0] + 0.06 for s in cor.sqs]
        xs[-1] = cor.goal.get_center()[0]
        self.xs = xs
        self.axis = Line(P(xs[0] - 0.6, y), P(xs[-1] + 0.6, y), color=INK, stroke_width=1.5)
        self.lbl = note("surprise (prediction error)", 15, INK).next_to(self.axis, LEFT, buff=0.15)
        self.bars = VGroup(*[self._bar(x, 0.0) for x in xs])
        self.add(self.axis, self.bars)

    def _bar(self, x, e):
        h = max(0.001, abs(e)) * self.unit
        b = Rectangle(width=0.32, height=h, stroke_width=0, fill_color=RED_INK if e >= 0 else BLUE_INK,
                      fill_opacity=0.85 if abs(e) > 0.004 else 0)
        return b.move_to(P(x, self.y + (h / 2 if e >= 0 else -h / 2)))

    def set_errors(self, E):
        return [Transform(self.bars[k], self._bar(x, e)) for k, (x, e) in enumerate(zip(self.xs, E))]


def explorer():
    return VGroup(Circle(radius=0.17, color=INK, fill_color=SEPIA, fill_opacity=1, stroke_width=2),
                  Dot(radius=0.035, color=PAPER).shift(RIGHT * 0.06 + UP * 0.04))


def cup(w=0.9, h=0.8, color=PAPER_DARK):
    body = Polygon(P(-w / 2, h / 2), P(w / 2, h / 2), P(w * 0.38, -h / 2), P(-w * 0.38, -h / 2),
                   stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=1)
    rim = Line(P(-w / 2 - 0.05, -h / 2), P(w / 2 + 0.05, -h / 2), color=INK, stroke_width=3)
    return VGroup(body, rim)


def kitten_box(center=P(-3.2, 0.6), s=1.0):
    """A slatted puzzle box (schematic), a kitten silhouette inside, food outside, a loop of cord."""
    box = Rectangle(width=2.6, height=1.9, stroke_color=INK, stroke_width=3, fill_color=PAPER_DARK, fill_opacity=0.5)
    slats = VGroup(*[Line(P(-1.3 + 0.37 * k, -0.95), P(-1.3 + 0.37 * k, 0.95), color=SEPIA, stroke_width=2)
                     for k in range(1, 7)])
    door = Rectangle(width=0.08, height=1.3, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(P(1.3, -0.3))
    body = Ellipse(width=0.9, height=0.5, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(-0.2, -0.6))
    head = Circle(radius=0.22, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0.3, -0.35))
    ears = VGroup(Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.09).move_to(P(0.2, -0.13)),
                  Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.09).move_to(P(0.4, -0.13)))
    tail = ArcBetweenPoints(P(-0.62, -0.6), P(-0.85, -0.15), angle=-0.9, color=INK, stroke_width=5)
    kitten = VGroup(body, head, ears, tail)
    cord = VGroup(Line(P(0.6, 0.95), P(0.6, 0.35), color=RED_INK, stroke_width=3),
                  Circle(radius=0.12, color=RED_INK, stroke_width=3).move_to(P(0.6, 0.23)))
    fish = VGroup(Ellipse(width=0.55, height=0.22, fill_color=SEPIA, fill_opacity=1, stroke_width=0),
                  Triangle(fill_color=SEPIA, fill_opacity=1, stroke_width=0).scale(0.1).rotate(-PI / 2)
                  .move_to(P(0.32, 0))).move_to(P(2.0, -0.82))
    plate = Ellipse(width=0.85, height=0.16, color=INK, stroke_width=2).move_to(P(2.0, -0.92))
    g = VGroup(box, slats, door, kitten, cord, plate, fish)
    g.kitten, g.cord, g.door, g.fish = kitten, cord, door, fish
    return g.scale(s).move_to(center)


class SuttonTD(NarratedScene):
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
        title = serif("Sutton’s Guess", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how machines, and brains, learn from surprise", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Richard S. Sutton and Andrew G. Barto, Reinforcement Learning: An Introduction "
                      "(2nd ed., 2018), Ch. 1", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Sutton's guess.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Thorndike's kittens =================
        kb = kitten_box(P(-2.6, 0.7), 1.15)
        kb_l = note("a puzzle box (schematic)", 14).next_to(kb, DOWN, buff=0.15)
        place = ink_card(VGroup(spaced("1898", 16, SEPIA), serif("Edward Thorndike", 28, INK),
                                note("American psychologist", 16, INK)).arrange(DOWN, buff=0.08), pad=0.28) \
            .move_to(P(3.9, 2.0))
        line("In 1898, the American psychologist Edward Thorndike shut a hungry kitten inside a wooden box.",
             FadeIn(kb[0:4]), FadeIn(place, shift=DOWN * 0.1), FadeIn(kb_l), run_time=1.0)
        done()
        line("Outside, in plain sight, he left some food.", FadeIn(kb.fish), FadeIn(kb[5]), run_time=0.8)
        self.play(Indicate(kb.fish, color=RED_INK, scale_factor=1.3), run_time=0.8)
        done()
        line("The door would open only if the kitten pulled a loop of cord.", FadeIn(kb.cord), run_time=0.8)
        self.play(Indicate(kb.cord, color=RED_INK, scale_factor=1.3), run_time=0.8)
        done()
        line("At first, the kitten clawed and pushed at everything it could reach.", run_time=0.6)
        for dx in (0.35, -0.6, 0.45, -0.2):
            self.play(kb.kitten.animate.shift(RIGHT * dx), run_time=0.45, rate_func=there_and_back)
        done()
        line("Sooner or later, by accident, it pulled the loop, and the door swung open.",
             kb.kitten.animate.shift(RIGHT * 0.25 + UP * 0.15), run_time=0.9)
        self.play(kb.cord.animate.shift(DOWN * 0.15), run_time=0.4)
        hinge = kb.door.get_top().copy()
        self.play(Rotate(kb.door, PI / 2.4, about_point=hinge), run_time=0.6)
        self.play(kb.kitten.animate.shift(RIGHT * 1.05 + DOWN * 0.15), run_time=0.9)
        done()
        self.play(kb.kitten.animate.shift(LEFT * 1.3), Rotate(kb.door, -PI / 2.4, about_point=hinge),
                  run_time=0.6)
        # schematic learning curve
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 1, 0.5], x_length=4.6, y_length=2.3,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False, "include_tip": False}) \
            .move_to(P(3.7, -0.5))
        ax_l = VGroup(note("trials", 14).next_to(ax, DOWN, buff=0.08),
                      note("time to escape", 14).rotate(PI / 2).next_to(ax, LEFT, buff=0.08))
        crng = np.random.default_rng(1898)
        ys = [min(0.97, 0.12 + 0.8 * np.exp(-t / 4.0) + crng.uniform(-0.1, 0.12)) for t in range(1, 21)]
        cdots = VGroup(*[Dot(ax.c2p(t, y), radius=0.05, color=INK) for t, y in zip(range(1, 21), ys)])
        trend = ax.plot(lambda t: 0.12 + 0.8 * np.exp(-t / 4.0), x_range=[1, 20], color=RED_INK, stroke_width=2.5)
        sch = note("schematic curve, not Thorndike’s data", 13).next_to(ax, UP, buff=0.08)
        line("Thorndike put it back in the box, again and again, and timed every escape.",
             FadeOut(place), FadeIn(ax), FadeIn(ax_l), FadeIn(sch), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in cdots], lag_ratio=0.15), run_time=max(1.0, rest() - 0.2))
        done()
        line("On average, the escapes got quicker.", Create(trend), run_time=1.2)
        done()
        line("The useless moves faded away, and the move that worked was kept.",
             Indicate(kb.cord, color=RED_INK, scale_factor=1.3), run_time=1.0)
        done()
        law = ink_card(VGroup(serif("The Law of Effect", 30, RED_INK, bold=True),
                              note("an action followed by a satisfying result", 18, INK),
                              note("becomes more likely to happen again", 18, INK)).arrange(DOWN, buff=0.08),
                       pad=0.25).move_to(P(3.7, 2.1))
        line("This rule became known as the Law of Effect.", FadeIn(law, shift=DOWN * 0.1), run_time=0.9)
        done()
        line("An action that brings a satisfying result becomes more likely to happen again.", run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(kb, kb_l, ax, ax_l, cdots, trend, sch)), law.animate.scale(0.75)
                  .move_to(P(-3.9, 2.6)), run_time=0.9)

        # ================= the puzzle: late rewards =================
        line("It is a simple rule, and it works well when the reward comes straight away.", run_time=0.8)
        done()
        moves = VGroup(*[Square(0.42, stroke_color=INK, stroke_width=1.6, fill_color="#f7efdc", fill_opacity=1)
                         for _ in range(14)]).arrange(RIGHT, buff=0.08).move_to(P(0, 0.6))
        mv_l = VGroup(*[serif(str(k + 1), 15, INK).move_to(m) for k, m in enumerate(moves)])
        win = VGroup(Star(5, outer_radius=0.3, color=RED_INK, fill_color=RED_INK, fill_opacity=0.9),
                     note("win", 16, RED_INK)).arrange(DOWN, buff=0.05).next_to(moves, RIGHT, buff=0.35)
        line("But most rewards come late.", run_time=0.7)
        done()
        line("A game of chess is won or lost only at the very end, after dozens of moves.",
             LaggedStart(*[FadeIn(m) for m in moves], lag_ratio=0.1), FadeIn(mv_l), run_time=1.6)
        self.play(FadeIn(win, scale=1.5), run_time=0.6)
        done()
        qs = VGroup(*[serif("?", 26, RED_INK, bold=True).next_to(m, UP, buff=0.12) for m in moves])
        q = serif("Which move deserves the credit?", 32, RED_INK, bold=True).move_to(P(0, -0.8))
        line("So which of those moves deserves the credit?", LaggedStart(*[FadeIn(x) for x in qs], lag_ratio=0.08),
             run_time=1.2)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        done()
        self.play(clear(), FadeOut(VGroup(moves, mv_l, win, qs, law)), q.animate.scale(0.65).move_to(P(3.4, 2.85)),
                  run_time=0.8)

        # ================= Richard Sutton =================
        rs = plain_cameo(0.9).move_to(P(-4.3, 0.7))
        rs_l = VGroup(serif("Richard S. Sutton", 26, INK), note("BA in psychology, Stanford", 15)) \
            .arrange(DOWN, buff=0.05).next_to(rs, DOWN, buff=0.2)
        sil = note("silhouette stylised, not a likeness", 12).next_to(rs_l, DOWN, buff=0.06)
        line("Eighty years after Thorndike's kittens, this puzzle caught a young man named Richard Sutton.",
             FadeIn(rs), FadeIn(rs_l[0]), FadeIn(sil), run_time=1.0)
        done()
        line("He had studied psychology at Stanford University.", FadeIn(rs_l[1]), run_time=0.8)
        done()
        um = ink_card(VGroup(spaced("1978", 16, SEPIA), serif("University of Massachusetts, Amherst", 26, INK),
                             note("Sutton begins working with Andrew Barto", 17, INK),
                             note("Barto: his PhD and postdoctoral advisor", 14, SEPIA)).arrange(DOWN, buff=0.08),
                      pad=0.28).move_to(P(1.6, 0.9))
        line("In 1978, he began working with Andrew Barto, at the University of Massachusetts in Amherst.",
             FadeIn(um, shift=UP * 0.1), run_time=0.9)
        done()
        ask = serif("How can a machine learn from rewards that arrive late?", 26, RED_INK, bold=True) \
            .move_to(P(1.6, -1.4))
        if ask.width > 8.2:
            ask.scale_to_fit_width(8.2)
        line("Together, they asked how a machine could learn from rewards that arrive late.",
             FadeIn(ask, shift=UP * 0.1), run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(um, ask, q)), run_time=0.7)

        # ================= the weather forecaster =================
        paper88 = ink_card(VGroup(note("R. S. Sutton, “Learning to Predict by the Methods of Temporal Differences”",
                                       16, INK),
                                  note("Machine Learning 3, 9–44 (1988)", 14, SEPIA)).arrange(DOWN, buff=0.06),
                           pad=0.2).move_to(P(1.6, 2.6))
        line("In a paper published in 1988, Sutton explained his answer with a weather forecast.",
             FadeIn(paper88, shift=DOWN * 0.1), run_time=0.9)
        done()
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
        xs = [-5.0 + 2.0 * k for k in range(6)]
        dcol = VGroup(*[VGroup(Rectangle(width=1.6, height=1.9, stroke_color=INK, stroke_width=1.8,
                                         fill_color="#f7efdc", fill_opacity=0.9),
                               serif(d, 22, INK, bold=True)).move_to(P(x, 0.4)) for d, x in zip(days, xs)])
        for c in dcol:
            c[1].move_to(c[0].get_top() + DOWN * 0.3)
        dcol[-1][0].set_stroke(RED_INK, width=3)
        cloud = VGroup(*[Circle(radius=r, fill_color=FADED, fill_opacity=0.8, stroke_width=0).move_to(P(dx, dy))
                         for r, dx, dy in ((0.25, -0.2, 0), (0.32, 0.1, 0.08), (0.22, 0.38, -0.02))]) \
            .move_to(dcol[-1][0].get_center() + DOWN * 0.1)
        rain = VGroup(*[Line(P(0, 0), P(-0.08, -0.25), color=BLUE_INK, stroke_width=2)
                        .move_to(cloud.get_bottom() + P(-0.25 + 0.17 * k, -0.25)) for k in range(4)])
        qsat = serif("rain on Saturday?", 22, RED_INK, italic=True).next_to(dcol, UP, buff=0.25)
        line("Imagine a forecaster who, every day of the week, predicts whether it will rain on Saturday.",
             FadeOut(rs), FadeOut(rs_l), FadeOut(sil),
             LaggedStart(*[FadeIn(c) for c in dcol], lag_ratio=0.15), FadeIn(qsat), run_time=1.6)
        done()
        fc = [30, 50, 70]
        fcm = VGroup(*[serif(f"{v}%", 34, INK, bold=True).move_to(dcol[k][0].get_center() + DOWN * 0.2)
                       for k, v in enumerate(fc)])
        ill = note("(forecasts made up for the example)", 14).next_to(qsat, RIGHT, buff=0.3)
        line("On Monday, she gives it a thirty percent chance.", FadeIn(fcm[0], scale=1.3), FadeIn(ill), run_time=0.8)
        done()
        line("On Tuesday, she says fifty.", FadeIn(fcm[1], scale=1.3), run_time=0.7)
        done()
        line("On Wednesday, seventy.", FadeIn(fcm[2], scale=1.3), run_time=0.7)
        done()
        line("The obvious way to learn is to wait for Saturday.", FadeIn(cloud), run_time=0.8)
        done()
        back = VGroup(*[CurvedArrow(dcol[-1][0].get_bottom() + DOWN * 0.05, dcol[k][0].get_bottom() + DOWN * 0.05,
                                    angle=-0.5 - 0.05 * (5 - k), color=SEPIA, stroke_width=2.2, tip_length=0.15)
                        for k in range(3)])
        line("Then you see whether it rained, and you correct every forecast of the week.", FadeIn(rain),
             run_time=0.8)
        self.play(LaggedStart(*[Create(b) for b in back], lag_ratio=0.3), run_time=1.3)
        done()
        mem = note("wait · remember every forecast · learn only at the end", 18, INK).move_to(P(0, -1.95))
        line("But that means keeping every forecast in memory, and learning nothing until the end.",
             FadeOut(ill), FadeIn(mem), run_time=0.8)
        done()
        line("Sutton's idea was to stop waiting.", FadeOut(back), FadeOut(rain), FadeOut(cloud), FadeOut(mem),
             run_time=0.8)
        done()
        nxt = VGroup(*[CurvedArrow(dcol[k + 1][0].get_top() + UP * 0.05, dcol[k][0].get_top() + UP * 0.05,
                                   angle=0.9, color=RED_INK, stroke_width=3, tip_length=0.18) for k in range(2)])
        line("Compare each day's forecast with the next day's forecast.", FadeOut(qsat), run_time=0.7)
        self.play(LaggedStart(*[Create(a) for a in nxt], lag_ratio=0.4), run_time=1.2)
        done()
        line("If Tuesday said fifty, then Monday's thirty was probably too low.",
             Indicate(fcm[1], color=RED_INK), run_time=0.9)
        self.play(Indicate(fcm[0], color=BLUE_INK), run_time=0.8)
        done()
        new_mon = serif("40%", 34, RED_INK, bold=True).move_to(fcm[0])
        nudge = note("30 → 40: halfway towards 50", 15, RED_INK).next_to(dcol[0], DOWN, buff=0.15)
        line("So nudge Monday's forecast up a little, straight away.", Transform(fcm[0], new_mon), FadeIn(nudge),
             run_time=1.0)
        done()
        teach = serif("the change from one guess to the next is the teacher", 26, RED_INK, italic=True) \
            .move_to(P(0, -1.95))
        line("The change from one guess to the next becomes the teacher.", FadeIn(teach, shift=UP * 0.1),
             run_time=0.9)
        done()
        line("He gave the method a name.", run_time=0.6)
        done()
        tdn = serif("temporal-difference learning", 40, RED_INK, bold=True).move_to(P(0, -1.95))
        line("Temporal-difference learning.", FadeOut(teach), Write(tdn), run_time=1.2)
        done()
        g2g = note("“the difference between temporally successive predictions” · Sutton (1988)", 16, INK) \
            .next_to(tdn, DOWN, buff=0.12)
        line("Put simply, you learn a guess from a guess.", FadeIn(g2g), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(dcol, fcm, nxt, nudge, tdn, g2g, paper88)), run_time=0.8)

        # ================= the corridor =================
        line("Let's watch it work, one step at a time.", run_time=0.7)
        done()
        cor = Corridor(P(0.15, 1.45))
        line("Here is a corridor of six squares.", LaggedStart(*[Create(s) for s in cor.sqs], lag_ratio=0.15),
             run_time=1.2)
        done()
        ex = explorer().move_to(cor.door[0].get_start())
        line("An explorer enters at the left, and walks to the right.", FadeIn(cor.door), FadeIn(ex), run_time=0.8)
        self.play(ex.animate.move_to(cor.sqs[0]), run_time=0.6)
        self.play(ex.animate.move_to(cor.sqs[-1]), run_time=1.6)
        done()
        line("At the far end waits a reward, worth one point.", FadeIn(cor.goal, scale=1.4), run_time=0.9)
        done()
        line("Each square holds a guess about how much reward is still to come.", FadeOut(ex),
             FadeIn(cor.bars), run_time=0.8)
        done()
        line("At the start, every guess is zero.", LaggedStart(*[FadeIn(n) for n in cor.nums], lag_ratio=0.1),
             run_time=1.0)
        done()
        # the rule, in words
        rule = VGroup(
            serif("what came next  =  reward  +  guess of the new square", 24, INK),
            serif("surprise  =  what came next  −  old guess", 24, INK),
            serif("new guess  =  old guess  +  ½ × surprise", 26, RED_INK, bold=True),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(P(0, -1.3))
        line("Here is the rule, said in words.", run_time=0.7)
        done()
        line("After each step, take the reward you just got, and add the guess of the square you are now on.",
             FadeIn(rule[0]), run_time=0.9)
        done()
        line("That is what really came next.", Indicate(rule[0][0][:14], color=RED_INK), run_time=0.9)
        done()
        line("Subtract the guess you had a moment ago.", FadeIn(rule[1]), run_time=0.8)
        done()
        line("The difference is called the prediction error.", Indicate(rule[1][0][:8], color=RED_INK),
             run_time=0.9)
        done()
        line("It is a measure of surprise.", run_time=0.6)
        done()
        line("Then move your old guess halfway towards what came next.", FadeIn(rule[2], shift=UP * 0.1),
             run_time=0.9)
        done()
        self.play(rule.animate.scale(0.62).move_to(P(3.2, -1.75)), run_time=0.8)

        def animate_walk(k, rt=0.35, show_ex=True):
            """Walk k (1-based), square by square, values updating as they happen."""
            Vb = HIST_V[k - 1].copy()
            e_ = explorer().move_to(cor.door[0].get_start())
            if show_ex:
                self.add(e_)
            for i in range(N_SQ):
                self.play(e_.animate.move_to(cor.sqs[i]), run_time=rt)
            for i in range(N_SQ):
                nxt_ = Vb[i + 1] if i < N_SQ - 1 else 0.0
                r_ = 1.0 if i == N_SQ - 1 else 0.0
                Vb[i] += ALPHA * (r_ + nxt_ - Vb[i])
            self.play(e_.animate.move_to(cor.goal[0]), *cor.set_values(Vb), run_time=rt * 2)
            self.play(FadeOut(e_), run_time=0.2)

        wk = [note("walk 1", 18, SEPIA).move_to(P(-5.3, 2.75))]

        def walk_label(k):
            new = note(f"walk {k}", 18, SEPIA).move_to(P(-5.3, 2.75))
            self.play(Transform(wk[0], new), run_time=0.2)

        line("On the first walk, nothing happens until the very last step.", FadeIn(wk[0]), run_time=0.6)
        animate_walk(1, rt=0.45)
        done()
        line("Then the reward arrives, and the last square's guess jumps to one half.",
             Indicate(cor.nums[-1], color=RED_INK, scale_factor=1.4), run_time=1.0)
        done()
        walk_label(2)
        line("On the second walk, the square before it notices.", run_time=0.6)
        animate_walk(2, rt=0.4)
        done()
        line("Its neighbour now promises more than it expected, so it raises its own guess too.",
             Indicate(cor.nums[-2], color=RED_INK, scale_factor=1.4), run_time=1.0)
        done()
        line("Walk after walk, the value spreads backwards, one square at a time.", run_time=0.4)
        for k in range(3, 6):
            walk_label(k)
            animate_walk(k, rt=0.1)
        for k in (8, 12, 18, 26, 40):
            walk_label(k)
            self.play(*cor.set_values(HIST_V[k]), run_time=0.4)
        done()
        line("No square ever waits for the end.", run_time=0.7)
        done()
        outl = VGroup(*[s_.copy().set_fill(opacity=0).set_stroke(RED_INK, width=4, opacity=0) for s_ in cor.sqs])
        self.add(outl)
        line("Each one only listens to the square in front of it.",
             LaggedStart(*[outl[i].animate(rate_func=there_and_back).set_stroke(opacity=1)
                           for i in range(5, -1, -1)], lag_ratio=0.3), run_time=2.0)
        self.remove(outl)
        done()
        self.play(FadeOut(rule), run_time=0.5)

        # ---- where the surprise happens ----
        er = ErrorRow(cor, y=-1.6)
        er_l = note("surprise", 16, RED_INK).next_to(er.axis, LEFT, buff=0.12)
        ticks = VGroup(note("enter", 13).next_to(P(er.xs[0], er.y), DOWN, buff=0.08),
                       note("reward", 13).next_to(P(er.xs[-1], er.y), DOWN, buff=0.08))
        line("Now watch where the surprise happens.", FadeIn(er), FadeIn(er_l), FadeIn(ticks),
             *cor.set_values(HIST_V[0]), Transform(wk[0], note("walk 1", 18, SEPIA).move_to(P(-5.3, 2.75))),
             run_time=0.9)
        done()
        line("On the first walk, the surprise comes at the very end, when the reward arrives.",
             *er.set_errors(HIST_E[0]), *cor.set_values(HIST_V[1]), run_time=1.2)
        done()
        line("After many walks, the reward at the end is no surprise at all.",
             *er.set_errors(HIST_E[39]), *cor.set_values(HIST_V[40]),
             Transform(wk[0], note("walk 40", 18, SEPIA).move_to(P(-5.3, 2.75))), run_time=1.5)
        done()
        line("The surprise has moved to the moment the explorer enters the corridor.",
             Indicate(er.bars[0], color=RED_INK, scale_factor=1.2), run_time=1.0)
        done()
        line("That is the first sign that a reward is on its way.", Indicate(cor.door, color=RED_INK), run_time=0.9)
        done()
        miss = Cross(cor.goal[0], stroke_color=INK, stroke_width=5)
        line("And if, one day, the reward is missing?", Create(miss), run_time=0.8)
        done()
        dip_l = note("a dip below zero", 15, BLUE_INK).next_to(P(er.xs[-1], er.y - 0.75), RIGHT, buff=0.15)
        line("Then the last step brings a negative surprise.", *er.set_errors(OMIT_E), FadeIn(dip_l), run_time=1.2)
        done()
        model3 = VGroup(er.copy(), ticks.copy())     # keep for the comparison
        self.play(clear(), FadeOut(VGroup(cor, er, er_l, ticks, miss, dip_l, wk[0])), run_time=0.8)

        # ================= dopamine =================
        line("Nine years after Sutton's paper, the same pattern turned up in a living brain.", run_time=0.8)
        done()
        ws = VGroup(serif("Wolfram Schultz", 26, INK), note("neuroscientist", 15)).arrange(DOWN, buff=0.05) \
            .move_to(P(-4.3, 2.7))
        line("Wolfram Schultz had recorded dopamine cells in the brains of monkeys.", FadeIn(ws), run_time=0.8)
        done()
        rows = []
        labels = ["before learning", "after learning", "juice held back"]
        y0s = [1.15, -0.25, -1.65]
        rx0, rx1 = -4.2, 2.6
        lt, jt = -2.6, 0.6                                       # light, juice times on the timeline
        srng = np.random.default_rng(1997)

        def raster(y, burst_at=None, dip_at=None):
            g = VGroup()
            base = np.sort(srng.uniform(rx0, rx1, 26))
            spikes = list(base)
            if dip_at is not None:
                spikes = [s for s in spikes if not (dip_at - 0.05 < s < dip_at + 0.75)]
            if burst_at is not None:
                spikes += list(burst_at + 0.08 + np.sort(srng.uniform(0, 0.35, 9)))
            for s in spikes:
                g.add(Line(P(s, y - 0.17), P(s, y + 0.17), color=INK, stroke_width=1.8))
            return g

        hdr = VGroup(VGroup(Circle(radius=0.12, color=SEPIA, fill_color="#e8c46a", fill_opacity=1),
                            note("light", 15, INK)).arrange(RIGHT, buff=0.1).move_to(P(lt, 2.15)),
                     VGroup(Circle(radius=0.12, color=RED_INK, fill_color=RED_INK, fill_opacity=0.8),
                            note("juice", 15, INK)).arrange(RIGHT, buff=0.1).move_to(P(jt, 2.15)))
        guides = VGroup(DashedLine(P(lt, 1.95), P(lt, -2.05), color=SEPIA, stroke_width=1.5),
                        DashedLine(P(jt, 1.95), P(jt, -2.05), color=RED_INK, stroke_width=1.5))
        r0 = raster(y0s[0], burst_at=jt)
        r1 = raster(y0s[1], burst_at=lt)
        r2 = raster(y0s[2], burst_at=lt, dip_at=jt)
        rlab = VGroup(*[note(t, 15, INK).move_to(P(4.6, y)) for t, y in zip(labels, y0s)])
        sch2 = note("schematic spikes, after Schultz, Dayan and Montague, Science (1997)", 13) \
            .move_to(P(-0.8, -2.45))
        line("A small light came on, and soon after, a drop of fruit juice arrived.", FadeIn(hdr), Create(guides),
             FadeIn(sch2), run_time=1.0)
        done()
        line("Before the monkey had learned the pattern, the cells fired a burst when the juice came.",
             FadeIn(r0, lag_ratio=0.05), FadeIn(rlab[0]), run_time=1.4)
        done()
        line("After learning, they fired at the light instead, and hardly reacted to the juice.",
             FadeIn(r1, lag_ratio=0.05), FadeIn(rlab[1]), run_time=1.4)
        done()
        dipbox = SurroundingRectangle(VGroup(Line(P(jt, y0s[2] - 0.2), P(jt + 0.7, y0s[2] + 0.2))),
                                      color=BLUE_INK, buff=0.06)
        line("And when the juice was held back, their firing dipped below normal, exactly when it should have come.",
             FadeIn(r2, lag_ratio=0.05), FadeIn(rlab[2]), run_time=1.4)
        self.play(Create(dipbox), run_time=0.7)
        done()
        sci = ink_card(VGroup(note("Schultz, Dayan and Montague,", 15, INK),
                              note("“A neural substrate of prediction and reward”", 15, INK),
                              note("Science 275, 1593–1599 (14 March 1997)", 13, SEPIA)).arrange(DOWN, buff=0.05),
                       pad=0.18).move_to(P(3.6, 2.6))
        line("In 1997, Schultz and two theorists, Peter Dayan and Read Montague, published the comparison in the "
             "journal Science.", FadeOut(ws), FadeIn(sci, shift=DOWN * 0.1), run_time=0.9)
        done()
        pe = serif("= the prediction error", 22, RED_INK, bold=True)
        pe.next_to(P(3.0, -0.25), RIGHT, buff=0)
        line("The cells seemed to be signalling the prediction error.", FadeOut(rlab[1]), FadeIn(pe, shift=LEFT * 0.1),
             run_time=0.9)
        done()
        self.play(clear(), FadeOut(VGroup(hdr, guides, r0, r1, r2, rlab[0], rlab[2], sch2, dipbox, sci, pe)),
                  run_time=0.8)

        # ================= where it works today =================
        head = spaced("Where it works today", 20).move_to(P(0, 3.05))
        line("Today, learning from prediction errors sits at the heart of reinforcement learning.", FadeIn(head),
             run_time=0.8)
        done()
        cx = [-4.4, 0.0, 4.4]
        # 1. brain
        brain = VGroup(Ellipse(width=2.4, height=1.6, stroke_color=INK, stroke_width=2.5, fill_color=PAPER_DARK,
                               fill_opacity=0.6),
                       *[ArcBetweenPoints(P(-0.9 + 0.45 * k, 0.5), P(-0.7 + 0.45 * k, -0.4), angle=0.8,
                                          color=SEPIA, stroke_width=2) for k in range(4)]).move_to(P(cx[0], 1.1))
        spark = Star(6, outer_radius=0.22, color=RED_INK, fill_color=RED_INK, fill_opacity=0.9) \
            .move_to(brain.get_center() + P(0.2, -0.2))
        p1 = VGroup(serif("Neuroscience", 22, INK, bold=True), note("a leading explanation of", 15, INK),
                    note("dopamine findings (ACM, 2025)", 15, INK)).arrange(DOWN, buff=0.04).move_to(P(cx[0], -0.6))
        line("In neuroscience, it is among the best explanations we have for what the dopamine system does.",
             FadeIn(brain), FadeIn(p1), run_time=0.9)
        self.play(FadeIn(spark, scale=1.6), run_time=0.6)
        done()
        # 2. Go board
        board = VGroup(Square(2.0, stroke_color=INK, stroke_width=2, fill_color="#d9b77a", fill_opacity=0.6),
                       *[Line(P(-0.8 + 0.4 * k, -0.8), P(-0.8 + 0.4 * k, 0.8), color=INK, stroke_width=1)
                         for k in range(5)],
                       *[Line(P(-0.8, -0.8 + 0.4 * k), P(0.8, -0.8 + 0.4 * k), color=INK, stroke_width=1)
                         for k in range(5)]).move_to(P(cx[1], 1.1))
        stones = VGroup(*[Circle(radius=0.15, stroke_color=INK, stroke_width=1.5, fill_color=INK if c else "#f7efdc",
                                 fill_opacity=1).move_to(board.get_center() + P(-0.8 + 0.4 * i, -0.8 + 0.4 * j))
                          for i, j, c in ((1, 2, 1), (2, 2, 0), (2, 3, 1), (3, 1, 0), (1, 1, 1), (3, 3, 0))])
        p2 = VGroup(serif("Games", 22, INK, bold=True), note("AlphaGo beat top", 15, INK),
                    note("Go players, 2016 and 2017", 15, INK)).arrange(DOWN, buff=0.04).move_to(P(cx[1], -0.6))
        line("In computing, reinforcement learning was behind AlphaGo, which beat the best human Go players in 2016 "
             "and 2017.", FadeIn(board), FadeIn(p2), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(s, scale=1.4) for s in stones], lag_ratio=0.3), run_time=max(1.0, rest() - 0.3))
        done()
        # 3. chat
        bub = VGroup(RoundedRectangle(corner_radius=0.2, width=2.2, height=0.7, stroke_color=INK, stroke_width=2,
                                      fill_color="#f7efdc", fill_opacity=1).move_to(P(cx[2] - 0.3, 1.5)),
                     RoundedRectangle(corner_radius=0.2, width=2.2, height=0.7, stroke_color=RED_INK, stroke_width=2,
                                      fill_color=PAPER_DARK, fill_opacity=1).move_to(P(cx[2] + 0.3, 0.6)))
        thumbs = note("rated by people", 18, RED_INK).move_to(bub[1].get_center())
        p3 = VGroup(serif("Chatbots", 22, INK, bold=True), note("one training stage learns", 15, INK),
                    note("from human feedback", 15, INK)).arrange(DOWN, buff=0.04).move_to(P(cx[2], -0.6))
        dots3 = VGroup(*[Line(P(-0.7 + 0.0, 0.1 - 0.2 * k), P(0.7 - 0.3 * k, 0.1 - 0.2 * k), color=FADED,
                              stroke_width=2) for k in range(2)]).move_to(bub[0])
        line("And a form of it, learning from human feedback, is one of the stages in training chatbots like "
             "ChatGPT.", FadeIn(bub), FadeIn(dots3), FadeIn(p3), run_time=0.9)
        self.play(FadeIn(thumbs), run_time=0.6)
        done()
        self.play(FadeOut(VGroup(brain, spark, p1, board, stones, p2, bub, thumbs, p3, dots3)), run_time=0.6)
        tur = ink_card(VGroup(spaced("March 2025", 16, SEPIA), serif("A. M. Turing Award (2024)", 32, INK),
                              serif("Andrew Barto and Richard Sutton", 26, RED_INK),
                              note("“for developing the conceptual and algorithmic", 18, INK),
                              note("foundations of reinforcement learning”", 18, INK)).arrange(DOWN, buff=0.1),
                       pad=0.35).move_to(P(0, 0.4))
        line("In March 2025, Sutton and Barto were named winners of the Turing Award, for laying the foundations of "
             "reinforcement learning.", FadeIn(tur, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(head, tur)), run_time=0.7)

        # ================= try it yourself =================
        ty = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        cups = VGroup(*[cup() for _ in range(3)]).arrange(RIGHT, buff=0.7).move_to(P(-3.7, 1.55))
        coin = Circle(radius=0.17, color=SEPIA, fill_color="#d9a441", fill_opacity=1, stroke_width=2) \
            .move_to(cups[1].get_bottom() + DOWN * 0.05)
        cup_n = VGroup(*[serif(str(k + 1), 18, SEPIA).next_to(c, UP, buff=0.1) for k, c in enumerate(cups)])
        line("Try it yourself, with three cups and a coin.", FadeIn(ty), FadeIn(cups), FadeIn(cup_n), run_time=0.9)
        done()
        line("Ask a friend to hide the coin under one cup each round, secretly favouring one of them.",
             cups[1].animate.shift(UP * 0.5), run_time=0.8)
        self.play(FadeIn(coin), run_time=0.4)
        self.play(cups[1].animate.shift(DOWN * 0.5), run_time=0.6)
        done()
        base_y = -1.6
        gh = 2.0

        def guess_bars(g):
            out = VGroup()
            for k, c in enumerate(cups):
                h = max(0.001, g[k] * gh)
                out.add(Rectangle(width=0.7, height=h, stroke_width=0, fill_color=RED_INK, fill_opacity=0.6)
                        .move_to(P(c.get_center()[0], base_y + h / 2)))
            return out

        def guess_nums(g):
            return VGroup(*[serif(f"{g[k]:.2f}", 20, INK).move_to(P(c.get_center()[0], base_y - 0.3))
                            for k, c in enumerate(cups)])

        gbase = Line(P(-5.6, base_y), P(-1.8, base_y), color=INK, stroke_width=1.5)
        gb = guess_bars(CUP_G[0])
        gn = guess_nums(CUP_G[0])
        steps = VGroup(
            serif("1.  Start each cup’s guess at one third.", 22, INK),
            serif("2.  After each round, score each cup:", 22, INK),
            serif("     1 if the coin was there, 0 if not.", 22, INK),
            serif("3.  Move each guess one tenth of the way", 22, INK),
            serif("     towards its score.", 22, INK),
            serif("new = old + 0.1 × (score − old)", 24, RED_INK, bold=True),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(P(2.9, 0.4))
        for k_ in (2, 4):
            steps[k_].shift(RIGHT * 0.42)
        steps.scale_to_fit_width(min(steps.width, 6.6)).set_x(2.9)
        line("Write down a guess for each cup, and start each one at one third.", FadeOut(coin), FadeIn(gbase),
             FadeIn(gb), FadeIn(gn), FadeIn(steps[0]), run_time=0.9)
        done()
        line("After each round, look at every cup.", FadeIn(steps[1]), run_time=0.7)
        done()
        line("Score it one if the coin was there, and zero if it was not.", FadeIn(steps[2]), run_time=0.8)
        done()
        line("Then move that cup's guess one tenth of the way towards its score.", FadeIn(steps[3:]), run_time=1.0)
        done()
        rl = [note("round 0", 15, SEPIA).next_to(gbase, DOWN, buff=0.5)]
        line("After thirty rounds or so, the biggest guess will usually point at your friend's favourite cup.",
             FadeIn(rl[0]), run_time=0.5)
        for t in range(1, 31):
            self.play(Transform(gb, guess_bars(CUP_G[t])), Transform(gn, guess_nums(CUP_G[t])),
                      Transform(rl[0], note(f"round {t}", 15, SEPIA).next_to(gbase, DOWN, buff=0.5)),
                      run_time=max(0.08, min(0.25, (rest() - 0.5) / 30)))
        sim_n = note("a simulated game: favourite cup hides the coin 60% of the time", 13) \
            .next_to(rl[0], DOWN, buff=0.08)
        self.play(FadeIn(sim_n), Indicate(cups[1], color=RED_INK), run_time=0.8)
        done()
        line("Every nudge you make is a prediction error.", Indicate(steps[5], color=RED_INK, scale_factor=1.08),
             run_time=0.9)
        done()
        line("It is the signal Sutton built into machines, and the one Schultz found in the brain.", run_time=0.8)
        done()
        line("Learning, it turns out, can be as simple as being a little less wrong than you were a moment ago.",
             run_time=0.8)
        done()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(ty, cups, cup_n, gbase, gb, gn, steps, rl[0], sim_n)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Sutton and Barto, Reinforcement Learning: An Introduction (2nd ed., 2018), "
                          "Section 1.7 · sources in the episode notes", 17),
                     note("facts checked against Thorndike (1898); Sutton, Machine Learning (1988); Schultz, Dayan "
                          "and Montague, Science (1997); ACM (2025)", 16),
                     note("silhouette stylised · puzzle box, learning curve, spikes and today’s uses schematic · "
                          "corridor and cup game computed · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class SuttonThumb(Scene):
    """Still: manim -qh -s episodes/I079_sutton_td.py SuttonThumb
    Channel style: left, the corridor with the real values spreading back, one formula beneath;
    right, big serif title, red hook, short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        cor = Corridor(P(-3.4, 0.55), size=0.75, gap=0.08)
        cor.door.set_opacity(0)
        for a in cor.set_values(HIST_V[5]):
            a.begin()
            a.finish()
        cor.nums.set_opacity(0)
        cor.goal[1].set_opacity(0)
        arr = CurvedArrow(cor.sqs[-1].get_top() + UP * 0.2, cor.sqs[0].get_top() + UP * 0.2, angle=0.5,
                          color=RED_INK, stroke_width=5)
        cap = note("the reward’s value spreads back", 24, SEPIA).next_to(arr, UP, buff=0.12)
        form = serif("new guess = old + ½ × surprise", 30, RED_INK, bold=True).next_to(cor.sqs, DOWN, buff=0.5)
        self.add(cor, arr, cap, form)
        title = VGroup(serif("Sutton’s", 92, INK, bold=True), serif("Guess", 92, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = serif("learn from surprise", 44, RED_INK, italic=True)
        s1 = serif("the idea that taught machines", 26, INK, italic=True)
        s2 = serif("and turned up in the brain", 26, INK, italic=True)
        s3 = serif("Richard Sutton, 1988", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.4)).move_to([3.4, 0.1, 0]).align_to(P(0.9, 0), LEFT)
        self.add(blk)


class SuttonShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I079_sutton_td.py SuttonShort"""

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

        done = self.vo_wait
        top = VGroup(serif("Richard Sutton", 24, RED_INK, bold=True), note("Amherst · from 1978", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        rs = plain_cameo(0.7).move_to(P(0, 1.35))
        sil = note("silhouette stylised", 11).next_to(rs, DOWN, buff=0.1)
        line("Richard Sutton wanted to know how a machine could learn from a reward that comes late.",
             FadeIn(top), FadeIn(rs), FadeIn(sil), run_time=0.8)
        done()
        moves = VGroup(*[Square(0.3, stroke_color=INK, stroke_width=1.4, fill_color="#f7efdc", fill_opacity=1)
                         for _ in range(8)]).arrange(RIGHT, buff=0.06).move_to(P(-0.2, 1.1))
        star = Star(5, outer_radius=0.2, color=RED_INK, fill_color=RED_INK, fill_opacity=0.9) \
            .next_to(moves, RIGHT, buff=0.15)
        q = serif("Which move earned it?", 20, RED_INK, bold=True).move_to(P(0, 0.2))
        line("A game is won only at the end. So which move earned the win?", FadeOut(rs), FadeOut(sil),
             FadeIn(moves), FadeIn(star), run_time=0.8)
        self.play(FadeIn(q), run_time=0.5)
        done()
        idea = VGroup(serif("Don’t wait.", 24, RED_INK, bold=True),
                      serif("Compare each guess", 20, INK), serif("with the next guess.", 20, INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 1.1))
        line("His answer was to stop waiting, and compare each guess with the next guess.", FadeOut(moves),
             FadeOut(star), FadeOut(q), FadeIn(idea, shift=UP * 0.1), run_time=0.8)
        done()
        cor = Corridor(P(-0.25, 1.1), size=0.52, gap=0.05)
        cor.door.set_opacity(0)
        cor.goal[1].set_opacity(0)
        cor.goal.scale(0.6).next_to(cor.sqs, RIGHT, buff=0.12)
        cnt = [note("walk 0", 15, SEPIA).move_to(P(0, 0.35))]
        line("Watch the value of a reward spread backwards along this corridor, one square at a time.",
             FadeOut(idea), FadeIn(cor.sqs), FadeIn(cor.goal), FadeIn(cor.bars), FadeIn(cnt[0]),
             run_time=0.8)
        for k in range(1, 13):
            anims = cor.set_values(HIST_V[k])[0::2]
            self.play(*anims, Transform(cnt[0], note(f"walk {k}", 15, SEPIA).move_to(P(0, 0.35))),
                      run_time=max(0.15, (rest() - 0.3) / 12))
        done()
        line("No square waits for the end. Each one learns from the square next to it.", run_time=0.7)
        done()
        mon = VGroup(serif("1997", 16, SEPIA), serif("dopamine cells", 22, INK, bold=True),
                     note("in monkey brains", 15, INK)).arrange(DOWN, buff=0.05).move_to(P(0, 3.0))
        line("Years later, scientists recording dopamine cells in monkey brains found a strangely familiar pattern.",
             FadeOut(top), FadeIn(mon), run_time=0.8)
        done()
        tease = serif("What were those cells doing?", 17, RED_INK, bold=True).move_to(P(0, 0.35))
        line("So what were those cells doing?", FadeOut(cnt[0]), FadeIn(tease), run_time=0.7)
        done()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Sutton’s Guess", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, -0.6)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1), run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
