"""I053 The Wobbly Bridge, a Science Stories episode.

After S. Strogatz, Sync: The Emerging Science of Spontaneous Order (2003).
Script and sources: episodes/I053_script.md
Model data: python3 episodes/I053_model.py  (writes episodes/I053_model.npz, read below)

Render:  manim -qh --frame_rate 30 episodes/I053_wobbly_bridge.py WobblyBridge
Then:    scripts/finish_video.sh media/videos/I053_wobbly_bridge/1080p30/WobblyBridge.mp4 out/I053_wobbly_bridge.mp4
Thumb:   manim -qh -s episodes/I053_wobbly_bridge.py WobblyThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I053_wobbly_bridge.py WobblyShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

PRONOUNCE.update({
    "Arup": "ˈɑːɹʌp",
    "Caro": "kˈɑːɹoʊ",
    "Strogatz": "stɹˈoʊɡæts",
    "Thames": "tˈɛmz",
    "Macdonald": "məkdˈɑːnəld",
})

# ---------- model data (episodes/I053_model.py), checked so the pictures cannot disagree with the words ----------
_D = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "I053_model.npz"))
SWEEP = _D["sweep"]                     # N, steady sway amplitude (m), order parameter R
CALM, WOBBLE = _D["calm"], _D["wobble"]  # rows every 0.05 s: t, N, x, A, R, psi, 40 walker phases
_below = SWEEP[SWEEP[:, 0] <= 150]
_above = SWEEP[SWEEP[:, 0] >= 160]
assert _below[:, 1].max() < 0.005 and _below[1:, 2].max() < 0.3      # up to 150 walkers: under 5 mm, not in step
assert _above[:, 1].min() > 0.015 and _above[:, 2].min() > 0.3       # from 160: sway and synchrony together
assert CALM[:, 3].max() < 0.006                                     # 120 walkers: the deck barely moves
assert WOBBLE[WOBBLE[:, 0] < 40, 3].max() < 0.01 and WOBBLE[-400:, 3].mean() > 0.06 and WOBBLE[-400:, 4].mean() > 0.7
DT_REC = float(CALM[1, 0] - CALM[0, 0])

# plan-view geometry: spans 81, 144, 108 m drawn to scale over 11 units
L_TOT = 333.0
S_U = 11.0 / L_TOT
XA = -5.5 + 81 * S_U          # north pier (St Paul's side, left)
XB = XA + 144 * S_U           # south pier


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def row(run, s):
    i = int(np.clip(round(s / DT_REC), 0, len(run) - 1))
    return run[i]


# ---------- drawings ----------
def elevation(y_deck=0.5, with_banks=True):
    """Side view of the bridge, schematic: deck, Y-shaped piers, shallow cables, river, two landmarks."""
    g = VGroup()
    water = Rectangle(width=11.4, height=1.0, stroke_width=0, fill_color="#c9d3cf", fill_opacity=0.55) \
        .move_to(P(0, y_deck - 1.55))
    waves = VGroup(*[FunctionGraph(lambda x, k=k: 0.04 * np.sin(4 * x + k), x_range=[-5.4, 5.4], color=BLUE_INK,
                                   stroke_width=1.2, stroke_opacity=0.6).shift(UP * (y_deck - 1.15 - 0.25 * k))
                     for k in range(3)])
    deck = Rectangle(width=11.0, height=0.09, stroke_color=INK, stroke_width=2, fill_color=SEPIA, fill_opacity=0.9) \
        .move_to(P(0, y_deck))
    piers = VGroup()
    for xp in (XA, XB):
        piers.add(Line(P(xp, y_deck - 2.0), P(xp, y_deck - 0.35), color=INK, stroke_width=5),
                  Line(P(xp, y_deck - 0.35), P(xp - 0.28, y_deck + 0.12), color=INK, stroke_width=3),
                  Line(P(xp, y_deck - 0.35), P(xp + 0.28, y_deck + 0.12), color=INK, stroke_width=3))
    cables = VGroup()
    for x0, x1 in ((-5.5, XA), (XA, XB), (XB, 5.5)):
        cables.add(FunctionGraph(lambda x, a=x0, b=x1: y_deck + 0.12 - 0.1 * np.sin(PI * (x - a) / (b - a)),
                                 x_range=[x0, x1], color=INK, stroke_width=1.6))
    g.add(water, waves, piers, deck, cables)
    if with_banks:
        dome = VGroup(Rectangle(width=1.0, height=0.6, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                                fill_opacity=1),
                      Arc(radius=0.36, start_angle=0, angle=PI, color=INK, stroke_width=2, fill_color=PAPER_DARK,
                          fill_opacity=1).shift(UP * 0.3),
                      Line(P(0, 0.66), P(0, 0.9), color=INK, stroke_width=2)).move_to(P(-6.2, y_deck + 0.45))
        tate = VGroup(Rectangle(width=1.0, height=0.7, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                                fill_opacity=1),
                      Rectangle(width=0.18, height=1.0, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                                fill_opacity=1).shift(UP * 0.85)).move_to(P(6.2, y_deck + 0.55))
        banks = VGroup(Line(P(-7.0, y_deck - 0.05), P(-5.5, y_deck - 0.05), color=INK, stroke_width=3),
                       Line(P(5.5, y_deck - 0.05), P(7.0, y_deck - 0.05), color=INK, stroke_width=3))
        g.add(banks, dome, tate)
        g.dome, g.tate = dome, tate
    g.deck = deck
    return g


def plan_deck(disp=lambda x: 0.0, y0=1.2, width=0.34, color=SEPIA):
    """Top view of the deck. disp(x) is the sideways shift (in units) at x."""
    xs = np.linspace(-5.5, 5.5, 120)
    top = [P(x, y0 + width / 2 + disp(x)) for x in xs]
    bot = [P(x, y0 - width / 2 + disp(x)) for x in xs[::-1]]
    poly = Polygon(*(top + bot), stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=0.35)
    piers = VGroup(*[Square(0.16, stroke_color=INK, stroke_width=2, fill_color=INK, fill_opacity=1)
                     .move_to(P(xp, y0)) for xp in (XA, XB)])
    return VGroup(poly, piers)


def mode_shape(x):
    """First sideways mode of the central span (schematic): zero at the piers, largest mid-span."""
    return np.where((x > XA) & (x < XB), np.sin(PI * (x - XA) / (XB - XA)), 0.0)


RNG_W = np.random.default_rng(2000)
WALK_X = np.sort(RNG_W.uniform(XA + 0.25, XB - 0.25, 40))
WALK_Y = RNG_W.uniform(-0.11, 0.11, 40)
GAIN = 7.5               # units of sideways shift per metre of sway (so about 0.6 units for 80 mm): exaggerated


class Playback:
    """Plays a recorded model run on the plan-view deck: time compressed, sways slowed for viewing."""

    def __init__(self, run, y0=1.2, vis_hz=0.7):
        self.run, self.y0 = run, y0
        self.s = ValueTracker(0.0)      # simulated seconds
        self.vis = ValueTracker(0.0)    # visual phase (radians)
        self.vis_hz = vis_hz

    def deck(self):
        def draw():
            r = row(self.run, self.s.get_value())
            amp = GAIN * r[3] * np.sin(self.vis.get_value())
            d = plan_deck(lambda x: amp * float(mode_shape(np.array([x]))[0]), y0=self.y0)
            dots = VGroup()
            for i in range(40):
                own = 0.07 * np.sin(r[6 + i] - r[5] + self.vis.get_value())
                yy = self.y0 + WALK_Y[i] + amp * float(mode_shape(np.array([WALK_X[i]]))[0]) + own
                dots.add(Dot(P(WALK_X[i], yy), radius=0.045, color=RED_INK if i % 5 == 0 else INK))
            return VGroup(d, dots)
        return always_redraw(draw)

    def play(self, scene, s1, seconds):
        scene.play(self.s.animate.set_value(s1),
                   self.vis.animate.increment_value(TAU * self.vis_hz * seconds), run_time=seconds, rate_func=linear)


def flow_arrow(a, b, color=SEPIA):
    return CurvedArrow(a, b, angle=-PI / 4, color=color, stroke_width=3, tip_length=0.2)


class WobblyBridge(NarratedScene):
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
        title = serif("The Wobbly Bridge", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("a crowd, a footbridge, and a rhythm nobody planned", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after S. Strogatz, Sync: The Emerging Science of Spontaneous Order (2003)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. The wobbly bridge.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= London, June 2000 =================
        place = spaced("London · 10 June 2000", 18, SEPIA).move_to(P(0, 3.05))
        el = elevation(0.6).scale(0.86, about_point=P(0, 0.6))
        el_banks = VGroup(*[m for m in el.submobjects if m is not el.deck])
        sp_l = note("St Paul's Cathedral", 15, INK).next_to(el.dome, UP, buff=0.12)
        tm_l = note("Tate Modern", 15, INK).next_to(el.tate, UP, buff=0.12)
        spans = VGroup(*[note(t, 14, SEPIA).move_to(P(0.86 * x, -0.25)) for t, x in
                         (("81 m", (-5.5 + XA) / 2), ("144 m", (XA + XB) / 2), ("108 m", (XB + 5.5) / 2))])
        sch = note("elevation, schematic", 13).move_to(P(5.3, -2.55))
        line("London, the tenth of June, two thousand. A new footbridge opens across the Thames: a thin blade of steel "
             "from St Paul's Cathedral to the Tate Modern.", FadeIn(place), FadeIn(el_banks), run_time=1.0)
        self.play(GrowFromEdge(el.deck, LEFT), run_time=1.6)
        self.play(FadeIn(sp_l), FadeIn(tm_l), FadeIn(spans), FadeIn(sch), run_time=0.8)
        self.vo_wait()

        rng = np.random.default_rng(10)
        crowd = VGroup(*[Dot(P(0.86 * rng.uniform(-5.4, 5.4), 0.6 + 0.1 + rng.uniform(0, 0.05)), radius=0.035,
                             color=INK if k % 7 else RED_INK) for k in range(220)])
        count = VGroup(serif("up to 100,000", 30, RED_INK), note("crossed on the first day", 15, INK),
                       serif("up to 2,000", 30, RED_INK), note("on the deck at once", 15, INK)) \
            .arrange(DOWN, buff=0.08)
        VGroup(count[0], count[1]).arrange(DOWN, buff=0.06).move_to(P(-2.0, 2.05))
        VGroup(count[2], count[3]).arrange(DOWN, buff=0.06).move_to(P(2.0, 2.05))
        src = note("figures from the engineers, Arup", 13).move_to(P(0, 1.45))
        line("By its engineers' count, up to a hundred thousand people cross it that first day, with up to two "
             "thousand on the deck at once.", LaggedStart(*[FadeIn(d) for d in crowd], lag_ratio=0.01),
             FadeIn(count[:2]), run_time=2.5)
        self.play(FadeIn(count[2:]), FadeIn(src), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(count, src, spans, sch)), run_time=0.6)

        # the sway, seen from above
        plan_head = spaced("Seen from above", 18, SEPIA).move_to(P(0, 3.05))
        sway = ValueTracker(0.0)
        amp_t = ValueTracker(0.0)
        deck_p = always_redraw(lambda: plan_deck(lambda x: amp_t.get_value() * np.sin(sway.get_value())
                                                 * float(mode_shape(np.array([x]))[0]), y0=1.2))
        crowd_p = always_redraw(lambda: VGroup(*[
            Dot(P(x, 1.2 + y + amp_t.get_value() * np.sin(sway.get_value()) * float(mode_shape(np.array([x]))[0])),
                radius=0.035, color=INK) for x, y in zip(np.linspace(-5.3, 5.3, 90),
                                                          np.random.default_rng(3).uniform(-0.12, 0.12, 90))]))
        side = DoubleArrow(P(0, 2.2), P(0, 0.2), color=RED_INK, stroke_width=3, tip_length=0.15).shift(RIGHT * 0.5 * (XA + XB))
        side_l = note("sideways, up to about 7 cm (drawn exaggerated)", 16, RED_INK).move_to(P(0, -0.55))
        line("And the bridge begins to sway. Not up and down, but sideways, by up to about seven centimetres.",
             FadeOut(VGroup(el, el_banks, crowd, sp_l, tm_l)), FadeOut(place), FadeIn(plan_head), FadeIn(deck_p),
             FadeIn(crowd_p), run_time=1.0)
        self.play(amp_t.animate.set_value(0.55), sway.animate.increment_value(2 * TAU), run_time=2.6, rate_func=linear)
        self.play(FadeIn(side), FadeIn(side_l), sway.animate.increment_value(TAU * rest() / 1.3), run_time=rest(),
                  rate_func=linear)
        closed = stamp(r"\text{closed 12 June 2000}", size=36).move_to(P(0, -1.6))
        line("Two days later, it is closed.", FadeIn(closed, scale=1.3), amp_t.animate.set_value(0.0),
             sway.animate.increment_value(TAU * 0.8), run_time=1.2, rate_func=linear)
        self.vo_wait()
        self.wait(0.3)
        self.play(clear(), FadeOut(VGroup(plan_head, deck_p, crowd_p, side, side_l, closed)), run_time=0.7)

        # ================= the puzzle =================
        tf = cameo("collar", 0.9).move_to(P(-4.3, 0.75))
        tf_l = VGroup(serif("Tony Fitzpatrick", 26, INK), note("engineer, Arup", 15)).arrange(DOWN, buff=0.05) \
            .next_to(tf, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(tf_l, DOWN, buff=0.08)
        team = VGroup(note("designed by", 15), serif("Arup  ·  Foster and Partners  ·  Anthony Caro", 22, INK),
                      note("engineers · architects · sculptor", 14)).arrange(DOWN, buff=0.1).move_to(P(1.7, 1.7))
        q = ink_card(VGroup(serif("Why would a crowd", 30, INK), serif("push all together?", 30, RED_INK))
                     .arrange(DOWN, buff=0.1), pad=0.25).move_to(P(1.7, -0.4))
        line("Tony Fitzpatrick and his colleagues at Arup, the bridge's engineers, now have a puzzle.", FadeIn(tf), FadeIn(tf_l), FadeIn(sil_n),
             run_time=1.0)
        self.play(FadeIn(team, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(q, scale=1.05), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tf, tf_l, sil_n, team, q)), run_time=0.7)

        # ================= the obvious answer: random pushes cancel =================
        head = spaced("The obvious answer", 18, SEPIA).move_to(P(0, 3.05))
        rng = np.random.default_rng(7)
        n_w = 24
        rates = rng.normal(1.0, 0.12, n_w)
        phs = rng.uniform(0, TAU, n_w)
        tt = ValueTracker(0.0)
        grid = [P(-5.0 + 0.9 * (k % 12), 1.6 - 1.25 * (k // 12)) for k in range(n_w)]

        def pushes():
            g = VGroup()
            for k in range(n_w):
                v = np.sin(TAU * rates[k] * tt.get_value() + phs[k])
                c = grid[k]
                g.add(Dot(c, radius=0.07, color=INK))
                if abs(v) > 0.08:
                    g.add(Arrow(c, c + UP * 0.45 * v, buff=0, color=SEPIA, stroke_width=3,
                                max_tip_length_to_length_ratio=0.35))
            tot = sum(np.sin(TAU * rates[k] * tt.get_value() + phs[k]) for k in range(n_w))
            base = P(0, -1.3)
            g.add(Line(base + LEFT * 2.5, base + RIGHT * 2.5, color=INK, stroke_width=2))
            if abs(tot) > 0.1:
                g.add(Arrow(base, base + UP * 0.12 * tot, buff=0, color=RED_INK, stroke_width=6,
                            max_tip_length_to_length_ratio=0.3))
            return g

        pv = always_redraw(pushes)
        tot_l = note("total sideways push of 24 walkers, each at their own pace", 15, RED_INK).move_to(P(0, -2.05))
        each_l = note("each walker's push, sideways (arrows)", 15, SEPIA).move_to(P(0, 2.45))
        line("The obvious answer says a crowd cannot do this. Thousands of people, each walking at their own pace, "
             "push the deck at random. Their pushes should cancel out.", FadeIn(head), FadeIn(pv), FadeIn(each_l),
             FadeIn(tot_l), run_time=1.0)
        self.play(tt.animate.set_value(rest() * 0.9), run_time=rest(), rate_func=linear)
        pv.clear_updaters()
        self.play(clear(), FadeOut(VGroup(head, pv, each_l, tot_l)), run_time=0.6)

        # ================= walking sways you sideways =================
        head = spaced("The missing piece", 18, SEPIA).move_to(P(0, 3.05))
        steps = 6
        foot = VGroup()
        for k in range(steps):
            side_y = 0.45 if k % 2 == 0 else -0.45
            f = Ellipse(width=0.55, height=0.26, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                        fill_opacity=1).move_to(P(-4.5 + 1.6 * k, 0.9 + side_y))
            lab = note("left" if k % 2 == 0 else "right", 13, INK).next_to(f, UP if k % 2 == 0 else DOWN, buff=0.08)
            foot.add(VGroup(f, lab))
        path = FunctionGraph(lambda x: 0.9 + 0.3 * np.cos(PI * (x + 4.5) / 1.6), x_range=[-4.5, 3.5],
                             color=RED_INK, stroke_width=3)
        body = Dot(P(-4.5, 1.2), radius=0.12, color=RED_INK)
        body_l = note("your body's path, seen from above", 15, RED_INK).move_to(P(4.9, 1.75))
        line("Here is the missing piece. When you walk, your body sways a little to the side. Left foot, right foot, "
             "left again: one sway for every two steps.", FadeIn(head), FadeIn(body), FadeIn(body_l), run_time=0.8)
        dur = max(2.0, rest())
        self.play(LaggedStart(*[FadeIn(f) for f in foot], lag_ratio=0.5), Create(path),
                  MoveAlongPath(body, path), run_time=dur, rate_func=linear)
        brace = BraceBetweenPoints(P(-4.5, -0.15), P(-1.3, -0.15), DOWN, color=INK)
        brace_l = note("two steps = one sideways sway, out and back", 16, INK).next_to(brace, DOWN, buff=0.1)
        deck_line = Line(P(-5.5, -1.95), P(5.5, -1.95), color=SEPIA, stroke_width=8)
        push = ValueTracker(0.0)
        push_a = always_redraw(lambda: Arrow(P(0, -1.95), P(0, -1.95 + 0.5 * np.sin(push.get_value())), buff=0,
                                             color=RED_INK, stroke_width=5, max_tip_length_to_length_ratio=0.35)
                               if abs(np.sin(push.get_value())) > 0.1 else VGroup())
        push_l = note("the deck feels a small push, to the side and back", 15, RED_INK).move_to(P(3.6, -1.45))
        line("So every walker pushes the deck gently to the side and back.",
             GrowFromCenter(brace), FadeIn(brace_l), run_time=0.8)
        self.add(push_a)
        self.play(FadeIn(deck_line), FadeIn(push_l), push.animate.increment_value(TAU), run_time=1.2,
                  rate_func=linear)
        self.play(push.animate.increment_value(TAU * rest() / 1.2), run_time=rest(), rate_func=linear)
        push_a.clear_updaters()
        self.play(FadeOut(VGroup(foot, path, body, body_l, brace, brace_l, deck_line, push_a, push_l)), run_time=0.6)

        # rhythms: the bridge's sideways frequencies against a walker's
        nl = NumberLine(x_range=[0, 1.4, 0.2], length=10, color=INK, include_numbers=False, stroke_width=2) \
            .move_to(P(0, 0.2))
        nums = VGroup(*[note(f"{v:.1f}", 14, INK).next_to(nl.n2p(v), DOWN, buff=0.12) for v in np.arange(0, 1.41, 0.2)])
        unit = note("sways per second", 15, INK).next_to(nl, DOWN, buff=0.55)
        band = Rectangle(width=nl.n2p(1.0)[0] - nl.n2p(0.5)[0], height=0.5, stroke_width=0, fill_color=SEPIA,
                         fill_opacity=0.25).move_to(nl.n2p(0.75))
        band_l = note("normal walking: about 0.5 to 1.0 sideways sways a second", 15, SEPIA).next_to(band, DOWN,
                                                                                                 buff=0.95)
        modes = VGroup()
        for f, lab, dy in ((0.49, "centre span 0.49", 0.95), (0.77, "south span 0.77", 1.45), (1.05, "north span 1.05", 0.95)):
            modes.add(VGroup(Line(nl.n2p(f) + DOWN * 0.2, nl.n2p(f) + UP * (dy - 0.15), color=RED_INK, stroke_width=3),
                             note(lab, 15, RED_INK).move_to(nl.n2p(f) + UP * (dy + 0.1))))
        br_l = note("the bridge's own sideways rhythms (Arup)", 16, RED_INK).move_to(P(0, 2.45))
        line("And the bridge had slow sideways rhythms of its own, in the same range as a walker's sway.", Create(nl), FadeIn(nums), FadeIn(unit), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in modes], lag_ratio=0.4), FadeIn(br_l), run_time=1.6)
        self.play(FadeIn(band), FadeIn(band_l), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(head, nl, nums, unit, band, band_l, modes, br_l)), run_time=0.6)

        # ================= the feedback loop =================
        head = spaced("A feedback loop", 18, SEPIA).move_to(P(0, 3.05))
        nodes_txt = ["the deck sways", "walkers time their\nsteps with the sway", "their pushes\nline up",
                     "the sway grows"]
        pos = [P(-3.6, 1.6), P(-0.3, 1.6), P(-0.3, -1.1), P(-3.6, -1.1)]
        nodes = VGroup(*[ink_card(VGroup(*[serif(t, 20, RED_INK if k == 3 else INK) for t in txt.split("\n")])
                                  .arrange(DOWN, buff=0.04), pad=0.18).move_to(p)
                         for k, (txt, p) in enumerate(zip(nodes_txt, pos))])
        arrows = VGroup(
            Arrow(nodes[0].get_right(), nodes[1].get_left(), buff=0.1, color=SEPIA, stroke_width=3),
            Arrow(nodes[1].get_bottom(), nodes[2].get_top(), buff=0.1, color=SEPIA, stroke_width=3),
            Arrow(nodes[2].get_left(), nodes[3].get_right(), buff=0.1, color=SEPIA, stroke_width=3),
            Arrow(nodes[3].get_top(), nodes[0].get_bottom(), buff=0.1, color=RED_INK, stroke_width=4))
        line("Now let the deck move. On a swaying floor, people steady themselves by timing their steps with the sway.",
             FadeIn(head), FadeIn(nodes[0]), run_time=0.8)
        self.play(GrowArrow(arrows[0]), FadeIn(nodes[1], shift=RIGHT * 0.1), run_time=0.9)
        self.vo_wait()
        line("But stepping with the sway pushes the deck in time with it. The sway grows. More people fall into step. "
             "It is a feedback loop.", GrowArrow(arrows[1]), FadeIn(nodes[2], shift=DOWN * 0.1), run_time=1.0)
        self.play(GrowArrow(arrows[2]), FadeIn(nodes[3], shift=LEFT * 0.1), run_time=1.0)
        self.wait(max(0.3, rest() - 2.0))
        self.play(GrowArrow(arrows[3]), Indicate(nodes[0], color=RED_INK), run_time=1.0)
        self.vo_wait()
        fkv = ink_card(VGroup(note("Arup's finding, per walker on average", 14, INK),
                              MathTex(r"F = k \times V", font_size=52, color=RED_INK),
                              note("sideways push  =  constant  ×  deck's sideways speed", 14, INK),
                              serif("“negative dampers”", 24, RED_INK, italic=True)).arrange(DOWN, buff=0.14),
                       pad=0.25).move_to(P(4.4, 0.25))
        line("Arup found that each walker's average sideways push grows with how fast the deck moves. The walkers act "
             "like negative dampers: they feed the motion instead of soaking it up.",
             FadeIn(fkv, shift=LEFT * 0.2), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(head, nodes, arrows, fkv)), run_time=0.6)

        # ================= Arup's crowd tests =================
        head = spaced("Testing with crowds", 18, SEPIA).move_to(P(0, 3.05))
        nl2 = NumberLine(x_range=[0, 300, 50], length=10, color=INK, include_numbers=False, stroke_width=2) \
            .move_to(P(0, 0.4))
        nums2 = VGroup(*[note(f"{v}", 14, INK).next_to(nl2.n2p(v), DOWN, buff=0.12) for v in range(0, 301, 50)])
        unit2 = note("people walking on the deck", 15, INK).next_to(nl2, DOWN, buff=0.55)
        fill = ValueTracker(0)
        walkers = always_redraw(lambda: VGroup(*[
            Dot(nl2.n2p(k) + UP * (0.35 + 0.18 * ((k * 7) % 5)), radius=0.03, color=INK if k < 160 else RED_INK)
            for k in range(0, int(fill.get_value()), 3)]))
        test_l = note("test crowds of up to 275 people", 16, INK).move_to(P(0, 2.4))
        line("So they tested the bridge with crowds of up to two hundred and seventy-five people.",
             FadeIn(head), Create(nl2), FadeIn(nums2), FadeIn(unit2), FadeIn(test_l), run_time=0.8)
        self.add(walkers)
        self.play(fill.animate.set_value(275), run_time=rest(), rate_func=linear)
        crit = DashedLine(nl2.n2p(160) + DOWN * 0.3, nl2.n2p(160) + UP * 1.5, color=RED_INK, stroke_width=3)
        crit_l = serif("≈ 160", 30, RED_INK).next_to(crit, UP, buff=0.08)
        still_l = note("deck nearly still", 17, INK).move_to(nl2.n2p(75) + DOWN * 1.35)
        grow_l = note("sway builds", 17, RED_INK).move_to(nl2.n2p(230) + DOWN * 1.35)
        cite = note("critical number reported by Cornell (2005) from tests on the bridge", 13).move_to(P(0, -1.75))
        line("Below a critical number, the deck stays nearly still. Above it, the sway builds. For this bridge, the "
             "critical crowd was as low as about a hundred and sixty people.", FadeOut(test_l), FadeIn(still_l),
             run_time=0.8)
        self.play(FadeIn(grow_l), run_time=0.8)
        self.wait(1.5)
        self.play(Create(crit), FadeIn(crit_l), FadeIn(cite), run_time=1.0)
        self.vo_wait()
        walkers.clear_updaters()
        self.play(clear(), FadeOut(VGroup(head, nl2, nums2, unit2, walkers, crit, crit_l, still_l, grow_l, cite)),
                  run_time=0.6)

        # ================= Strogatz =================
        sg = cameo("collar", 0.9).flip(UP).move_to(P(-4.3, 0.75))
        sg_l = VGroup(serif("Steven Strogatz", 26, INK), note("mathematician, Cornell University", 15)) \
            .arrange(DOWN, buff=0.05).next_to(sg, DOWN, buff=0.22)
        sil2 = note("silhouette stylised, not a likeness", 12).next_to(sg_l, DOWN, buff=0.08)
        rng = np.random.default_rng(3)
        flies = VGroup(*[Dot(P(rng.uniform(-0.8, 5.8), rng.uniform(0.2, 2.6)), radius=0.06, color="#a87a12")
                         for _ in range(30)])
        fl_l = note("things that fall into step: fireflies, clocks (illustration)", 14).move_to(P(2.5, -0.1))
        line("In America, Steven Strogatz recognised the pattern. He studies things that fall into step, from "
             "fireflies to pendulum clocks.", FadeIn(sg), FadeIn(sg_l), FadeIn(sil2), FadeIn(flies.set_opacity(0.3)),
             FadeIn(fl_l), run_time=1.0)
        for _ in range(3):
            self.play(flies.animate.set_opacity(1.0), run_time=0.35)
            self.play(flies.animate.set_opacity(0.3), run_time=0.75)
        self.vo_wait()
        paper_c = note("Strogatz, Abrams, McRobie, Eckhardt & Ott, Nature 438, 43 (2005)", 14, INK).move_to(P(2.5, 2.7))
        eq1 = MathTex(r"M\ddot{x} + B\dot{x} + Kx", r"= G\sum_i \sin\theta_i", font_size=40, color=INK) \
            .move_to(P(2.5, 1.6))
        eq1_l = note("the bridge: a lightly damped spring, pushed by every walker", 15, SEPIA).next_to(eq1, DOWN, 0.15)
        eq2 = MathTex(r"\dot{\theta}_i = \Omega_i", r"+ C\,A\sin(\psi - \theta_i + \alpha)", font_size=40, color=INK) \
            .move_to(P(2.5, 0.05))
        eq2[1].set_color(RED_INK)
        eq2_l = VGroup(note("walker i: its own natural pace  Ω", 15, SEPIA),
                       note("nudged by the sway (size A, timing ψ)", 15, RED_INK)).arrange(DOWN, buff=0.05) \
            .next_to(eq2, DOWN, 0.15)
        line("In 2005, he and four colleagues published a model in Nature. The bridge is a lightly damped spring.",
             FadeOut(VGroup(flies, fl_l)), FadeIn(paper_c), run_time=0.8)
        self.play(Write(eq1), FadeIn(eq1_l), run_time=1.6)
        self.vo_wait()
        line("Each walker is a rhythm with its own natural pace. And each walker's timing is nudged by the bridge's "
             "sway.", Write(eq2[0]), run_time=1.0)
        self.play(Write(eq2[1]), FadeIn(eq2_l), run_time=1.4)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(sg, sg_l, sil2, paper_c, eq1, eq1_l, eq2, eq2_l)), run_time=0.6)

        # ================= our simulation =================
        def sim_panel(run, label):
            pb = Playback(run, y0=1.75)
            ax = Axes(x_range=[0, 400, 100], y_range=[0, 100, 50], x_length=9.0, y_length=1.9, tips=False,
                      axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "tick_size": 0.04}) \
                .move_to(P(0.3, -1.25))
            xl = VGroup(*[note(f"{v} s", 12, INK).next_to(ax.c2p(v, 0), DOWN, buff=0.08) for v in (0, 100, 200, 300, 400)])
            yl = VGroup(*[note(f"{v}", 12, INK).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 50, 100)])
            leg = VGroup(note("sway at mid-span, mm", 13, RED_INK), note("walkers in step, %", 13, BLUE_INK)) \
                .arrange(RIGHT, buff=0.5).next_to(ax, UP, buff=0.12)
            ttl = serif(label, 26, INK).move_to(P(0, 2.75))
            mn = note("our version of the 2005 model · 40 walkers drawn · time compressed, sways slowed and "
                      "exaggerated for viewing", 12).move_to(P(0, 1.1))

            def curves():
                s = pb.s.get_value()
                sub = run[(run[:, 0] <= s)][::20]
                g = VGroup()
                if len(sub) >= 2:
                    g.add(VMobject(stroke_color=RED_INK, stroke_width=2.5).set_points_as_corners(
                        [ax.c2p(r[0], min(100, r[3] * 1000)) for r in sub]))
                    g.add(VMobject(stroke_color=BLUE_INK, stroke_width=2.5).set_points_as_corners(
                        [ax.c2p(r[0], r[4] * 100) for r in sub]))
                return g
            return pb, VGroup(ax, xl, yl, leg, ttl, mn), always_redraw(curves)

        pb1, fr1, cv1 = sim_panel(CALM, "120 walkers")
        dk1 = pb1.deck()
        line("We built our own version of their model. Here are a hundred and twenty walkers. Their pushes are out of "
             "step, and the deck barely moves.", FadeIn(fr1), FadeIn(dk1), run_time=0.8)
        self.add(cv1)
        pb1.play(self, 400, max(3.0, rest()))
        for m in (dk1, cv1):
            m.clear_updaters()
        self.play(FadeOut(VGroup(fr1, dk1, cv1)), run_time=0.5)

        pb2, fr2, cv2 = sim_panel(WOBBLE, "220 walkers")
        dk2 = pb2.deck()
        line("Now two hundred and twenty. At first, nothing. Then the deck starts to move, the walkers drift into "
             "step, and each makes the other stronger.", FadeIn(fr2), FadeIn(dk2), run_time=0.8)
        self.add(cv2)
        d_all = max(6.0, rest())
        pb2.play(self, 120, d_all * 0.35)
        pb2.play(self, 400, d_all * 0.65)
        for m in (dk2, cv2):
            m.clear_updaters()
        self.play(clear(), FadeOut(VGroup(fr2, dk2, cv2)), run_time=0.6)

        # ================= the threshold =================
        head = spaced("Every crowd size", 18, SEPIA).move_to(P(0, 3.05))
        ax = Axes(x_range=[0, 260, 50], y_range=[0, 100, 25], x_length=9.5, y_length=4.2, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(-0.4, 0.2))
        xl = VGroup(*[note(f"{v}", 13, INK).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in range(0, 251, 50)])
        xn = note("walkers on the deck", 15, INK).next_to(ax, DOWN, buff=0.45)
        yl = VGroup(*[note(f"{v}", 13, INK).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 50, 100)])
        leg = VGroup(note("steady sway, mm", 15, RED_INK), note("walkers in step, %", 15, BLUE_INK)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(P(-3.2, 2.0))
        mn = note("our version of the 2005 model · illustrative, not measurements · from 40 walkers up", 13).next_to(ax, RIGHT, buff=0.1) \
            .rotate(PI / 2).shift(LEFT * 0.0)
        prog = ValueTracker(0.0)

        def sweep_curves():
            n = prog.get_value()
            sub = SWEEP[(SWEEP[:, 0] <= n + 1e-6) & (SWEEP[:, 0] >= 40)]
            g = VGroup()
            if len(sub) >= 2:
                g.add(VMobject(stroke_color=RED_INK, stroke_width=3).set_points_as_corners(
                    [ax.c2p(r[0], min(100, r[1] * 1000)) for r in sub]))
                g.add(VMobject(stroke_color=BLUE_INK, stroke_width=3).set_points_as_corners(
                    [ax.c2p(r[0], r[2] * 100) for r in sub]))
                g.add(*[Dot(ax.c2p(r[0], min(100, r[1] * 1000)), radius=0.035, color=RED_INK) for r in sub])
                g.add(*[Dot(ax.c2p(r[0], r[2] * 100), radius=0.035, color=BLUE_INK) for r in sub])
            return g

        sc = always_redraw(sweep_curves)
        line("Run the model for every crowd size, and measure how far the deck sways, and how in step the walkers are.", FadeIn(head), FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(yl), FadeIn(leg), FadeIn(mn),
             run_time=0.8)
        self.add(sc)
        self.play(prog.animate.set_value(140), run_time=rest(), rate_func=linear)
        line("Both stay low. Then, between a hundred and fifty and a hundred and sixty walkers, they turn upwards "
             "together.", prog.animate.set_value(150), run_time=1.5, rate_func=linear)
        self.play(prog.animate.set_value(260), run_time=max(1.5, rest() - 1.2), rate_func=linear)
        band = Rectangle(width=ax.c2p(160, 0)[0] - ax.c2p(150, 0)[0], height=4.2, stroke_width=0, fill_color=RED_INK,
                         fill_opacity=0.15).move_to(ax.c2p(155, 50))
        band_l = serif("150–160", 24, RED_INK).next_to(band, UP, buff=0.05)
        self.play(FadeIn(band), FadeIn(band_l), run_time=0.8)
        self.vo_wait()
        sc.clear_updaters()
        self.play(clear(), FadeOut(VGroup(head, ax, xl, xn, yl, leg, mn, sc, band, band_l)), run_time=0.6)

        # ================= not the whole story =================
        head = spaced("Not the whole story", 18, SEPIA).move_to(P(0, 3.05))
        c1 = ink_card(VGroup(note("John Macdonald, University of Bristol", 15, INK),
                             note("Proc. R. Soc. A (2009)", 13),
                             serif("walkers keeping their balance", 22, INK),
                             serif("can feed the sway without", 22, INK),
                             serif("matching its timing", 22, RED_INK)).arrange(DOWN, buff=0.08), pad=0.22) \
            .move_to(P(-3.3, 0.6))
        c2 = ink_card(VGroup(note("site measurements; Belykh, Jeter & Belykh,", 15, INK),
                             note("Science Advances (2017)", 13),
                             serif("the wobble can start", 22, INK),
                             serif("before the crowd", 22, INK),
                             serif("falls into step", 22, RED_INK)).arrange(DOWN, buff=0.08), pad=0.22) \
            .move_to(P(3.3, 0.6))
        deb = serif("How much does synchrony start it?  Still debated.", 26, INK, italic=True).move_to(P(0, -1.75))
        line("Is that the whole story? Not quite. In 2009, John Macdonald at Bristol showed that walkers keeping their "
             "balance can feed a moving deck without matching its timing.", FadeIn(head), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        line("Some measurements found the wobble starting before the crowd fell into step. How much synchrony starts "
             "the wobble is still debated.", FadeIn(c2, shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(deb), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(head, c1, c2, deb)), run_time=0.6)

        # ================= the fix =================
        head = spaced("The fix", 18, SEPIA).move_to(P(0, 3.05))
        deck_f = plan_deck(y0=1.3)
        dampers = VGroup()
        xs = np.linspace(-5.3, 5.3, 37)
        for k, x in enumerate(xs):
            yy = 1.3 + (-0.42 if k % 2 else 0.42)
            dampers.add(VGroup(Line(P(x, 1.3 + np.sign(yy - 1.3) * 0.17), P(x, yy), color=INK, stroke_width=1.5),
                               Rectangle(width=0.09, height=0.2, stroke_color=RED_INK, stroke_width=1.5,
                                         fill_color=RED_INK, fill_opacity=0.8).move_to(P(x, yy))))
        d_l = VGroup(serif("37", 40, RED_INK), note("fluid viscous dampers", 16, INK)).arrange(RIGHT, buff=0.2) \
            .move_to(P(-3.0, -0.4))
        t_l = VGroup(serif("52", 40, RED_INK), note("tuned mass dampers", 16, INK)).arrange(RIGHT, buff=0.2) \
            .move_to(P(3.0, -0.4))
        cost = VGroup(serif("about £5 million", 26, INK)).move_to(P(0, -1.35))
        pos_n = note("damper positions schematic", 13).move_to(P(5.0, 2.4))
        line("Arup did not wait for the answer. They added thirty-seven fluid dampers and fifty-two tuned mass "
             "dampers, at a cost of about five million pounds.", FadeIn(head),
             FadeIn(deck_f), FadeIn(pos_n), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(d) for d in dampers], lag_ratio=0.05), FadeIn(d_l), run_time=2.0)
        self.play(FadeIn(t_l), run_time=0.8)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(cost), run_time=0.8)
        self.vo_wait()
        reopen = stamp(r"\text{reopened 22 February 2002}", color=INK, size=34).move_to(P(0, -2.25))
        crossing = VGroup(*[Dot(P(x, 1.3 + y), radius=0.035, color=INK) for x, y in
                            zip(np.linspace(-5.3, 5.3, 70), np.random.default_rng(5).uniform(-0.12, 0.12, 70))])
        line("The bridge reopened on the twenty-second of February, two thousand and two.", FadeIn(reopen, scale=1.2),
             LaggedStart(*[FadeIn(d) for d in crossing], lag_ratio=0.02), run_time=1.5)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(head, deck_f, dampers, d_l, t_l, cost, pos_n, reopen, crossing)),
                  run_time=0.6)

        # ================= why it matters =================
        why = VGroup(serif("When many people react to the same shared motion,", 28, INK),
                     serif("a crowd can act as one,", 28, INK),
                     serif("and nobody has to plan it.", 28, RED_INK)).arrange(DOWN, buff=0.16).move_to(P(0, 0.6))
        line("Why does it matter now? When many people react to the same shared motion, a crowd can act as one, and "
             "nobody has to plan it.", FadeIn(why[0]), run_time=1.0)
        self.play(FadeIn(why[1]), run_time=0.8)
        self.play(FadeIn(why[2]), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(why), run_time=0.6)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code_lines = [
            "# each step of time dt, for every walker i:",
            "A, psi = sway_size_and_timing(x, v)",
            "theta += dt * (Omega + C*A*sin(psi - theta + alpha))",
            "push = G * sum(sin(theta))",
            "v += dt * (push - B*v - K*x) / M",
            "x += dt * v",
        ]
        code = VGroup(*[Text(c, font="DejaVu Sans Mono", font_size=20, color=FADED if c.startswith("#") else INK)
                        for c in code_lines]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        code_c = ink_card(code, pad=0.3).move_to(P(0, 0.9))
        line("Try it yourself. Code the model: a few hundred walkers, each with its own pace, and one swaying deck.",
             FadeIn(tiy), FadeIn(code_c), run_time=1.0)
        self.vo_wait()
        chal = VGroup(serif("1. Add walkers one at a time: where is your critical crowd?", 22, INK),
                      serif("2. Double the damping B: how far does it move?", 22, RED_INK)) \
            .arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(P(0, -1.65))
        line("Add walkers one at a time, and find your own critical crowd. Then add damping, and see how far the "
             "threshold moves.", FadeIn(chal[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(chal[1]), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, code_c, chal)), run_time=0.6)

        # ================= close =================
        el2 = elevation(0.9).scale(0.86, about_point=P(0, 0.9))
        crowd2 = VGroup(*[Dot(P(0.86 * x, 0.9 + 0.1), radius=0.035, color=INK if k % 7 else RED_INK)
                          for k, x in enumerate(np.random.default_rng(12).uniform(-5.4, 5.4, 160))])
        last = VGroup(serif("A blade of steel, a crowd of strangers,", 28, INK),
                      serif("and a rhythm that nobody planned.", 28, INK)).arrange(DOWN, buff=0.12).move_to(P(0, -1.95))
        line("A blade of steel, a crowd of strangers, and a rhythm that nobody planned.", FadeIn(el2), FadeIn(crowd2),
             FadeIn(last), run_time=1.2)
        self.vo_wait()
        self.wait(0.5)
        self.play(clear(), FadeOut(VGroup(el2, crowd2, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after S. Strogatz, Sync (2003) · sources in the episode notes", 17),
                     note("facts checked against Arup's account in Ingenia, Strogatz et al., Nature (2005), "
                          "Macdonald, Proc. R. Soc. A (2009), Belykh et al., Sci. Adv. (2017), and others", 16),
                     note("silhouettes stylised · bridge drawings schematic · simulations from our version of the "
                          "2005 model, not data · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class WobblyThumb(Scene):
    """Still: manim -qh -s episodes/I053_wobbly_bridge.py WobblyThumb"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # ---- left: before -> after, from the model: 120 walkers out of step, 220 in step and swaying ----
        def deck_state(run, s, y0, vis):
            r = row(run, s)
            amp = GAIN * r[3] * np.sin(vis)
            g = VGroup(plan_deck(lambda x: amp * float(mode_shape(np.array([x]))[0]), y0=y0, width=0.4))
            for i in range(40):
                own = 0.08 * np.sin(r[6 + i] - r[5] + vis)
                yy = y0 + WALK_Y[i] + amp * float(mode_shape(np.array([WALK_X[i]]))[0]) + own
                g.add(Dot(P(WALK_X[i], yy), radius=0.06, color=RED_INK if i % 5 == 0 else INK))
            return g
        before = deck_state(CALM, 300, 1.7, PI / 2).scale(0.54).move_to(P(-3.6, 1.7))
        after = deck_state(WOBBLE, 380, -1.0, PI / 2).scale(0.54).move_to(P(-3.6, -1.0))
        b_l = serif("120 walkers: out of step, still", 22, INK, italic=True).next_to(before, UP, buff=0.12)
        arrow = Arrow(P(-3.6, 1.2), P(-3.6, 0.0), buff=0, color=RED_INK, stroke_width=7,
                      max_tip_length_to_length_ratio=0.35)
        a_l = serif("220 walkers: in step, swaying", 22, RED_INK, italic=True).next_to(after, DOWN, buff=0.15)
        # ---- right: title ----
        t1 = serif("The Wobbly", 74, INK, bold=True)
        t2 = serif("Bridge", 74, INK, bold=True)
        hook = MathTex(r"150 \rightarrow 160", font_size=88, color=RED_INK)
        s1 = serif("in our model, ten more walkers and it sways", 24, INK, italic=True)
        s2 = serif("a crowd that fell into step", 24, SEPIA, italic=True)
        s3 = serif("London, June 2000", 22, FADED, italic=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.3, aligned_edge=LEFT)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.28,
                                                                                     aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 5.2))
        block.move_to([4.0, 0.15, 0]).align_to(np.array([0.9, 0, 0]), LEFT)
        self.add(before, b_l, arrow, after, a_l, block)


class WobblyShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I053_wobbly_bridge.py WobblyShort"""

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

        top = VGroup(serif("10 June 2000", 28, RED_INK, bold=True), note("the Millennium Bridge, London", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        sway = ValueTracker(0.0)
        amp_t = ValueTracker(0.0)

        def plan_v():
            d = plan_deck(lambda x: amp_t.get_value() * np.sin(sway.get_value()) * float(mode_shape(np.array([x]))[0]),
                          y0=0.0)
            dots = VGroup(*[Dot(P(x, y + amp_t.get_value() * np.sin(sway.get_value())
                                  * float(mode_shape(np.array([x]))[0])), radius=0.05, color=INK)
                            for x, y in zip(np.linspace(-5.3, 5.3, 60), np.random.default_rng(3).uniform(-0.12, 0.12, 60))])
            return VGroup(d, dots).rotate(PI / 2, about_point=ORIGIN).scale(0.28, about_point=ORIGIN) \
                .shift(UP * 0.8)

        pv = always_redraw(plan_v)
        sch = note("seen from above · sway exaggerated", 12).move_to(P(0, -1.05))
        line("On the tenth of June, two thousand, London's new Millennium Bridge began to sway sideways under its "
             "opening crowd.", FadeIn(top), FadeIn(pv), FadeIn(sch), run_time=1.0)
        self.play(amp_t.animate.set_value(1.3), sway.animate.increment_value(TAU * rest() / 1.4), run_time=rest(),
                  rate_func=linear)
        pv.clear_updaters()

        # the walker's zigzag
        steps = VGroup()
        for k in range(4):
            sx = 0.35 if k % 2 == 0 else -0.35
            steps.add(Ellipse(width=0.22, height=0.42, stroke_color=INK, stroke_width=2, fill_color=PAPER_DARK,
                              fill_opacity=1).move_to(P(sx, -0.3 + 0.95 * k)))
        path = ParametricFunction(lambda t: P(0.22 * np.cos(PI * t), -0.3 + 0.95 * t), t_range=[0, 3], color=RED_INK,
                                  stroke_width=3)
        body = Dot(P(0.22, -0.3), radius=0.1, color=RED_INK)
        two = note("two steps, one sideways sway", 14, RED_INK).move_to(P(0, 2.95))
        line("Every walker sways a little to the side with each pair of steps. Alone, those pushes cancel.",
             FadeOut(VGroup(top, pv, sch)), FadeIn(steps), FadeIn(two), run_time=0.8)
        self.play(Create(path), MoveAlongPath(body, path), run_time=max(1.5, rest()), rate_func=linear)

        # the loop
        loop = VGroup(*[serif(t, 20, c) for t, c in (("deck sways", INK), ("↓", SEPIA),
                                                       ("walkers time steps", INK), ("with the sway", INK),
                                                       ("↓", SEPIA), ("the sway grows", RED_INK))]) \
            .arrange(DOWN, buff=0.1).move_to(P(0, 1.0))
        line("But on a swaying deck, people time their steps with the sway, and that pushes it further.",
             FadeOut(VGroup(steps, path, body, two)), FadeIn(loop, lag_ratio=0.2), run_time=1.5)
        self.vo_wait()

        # the model: 120 vs 220 walkers
        def mini(run, y0, label):
            pb = Playback(run, y0=0.0, vis_hz=0.7)

            def draw():
                r = row(run, pb.s.get_value())
                amp = GAIN * r[3] * np.sin(pb.vis.get_value())
                g = VGroup(plan_deck(lambda x: amp * float(mode_shape(np.array([x]))[0]), y0=0.0))
                for i in range(40):
                    own = 0.07 * np.sin(r[6 + i] - r[5] + pb.vis.get_value())
                    yy = WALK_Y[i] + amp * float(mode_shape(np.array([WALK_X[i]]))[0]) + own
                    g.add(Dot(P(WALK_X[i], yy), radius=0.05, color=RED_INK if i % 5 == 0 else INK))
                g.scale(0.34, about_point=ORIGIN).shift(UP * y0)
                g.add(serif(label, 16, INK).move_to(P(0, y0 + 0.42)))
                return g
            return pb, always_redraw(draw)

        pa, ma = mini(CALM, 2.25, "120 walkers")
        pbb, mb = mini(WOBBLE, 0.55, "220 walkers")
        mod_n = note("a model, not measurements · sped up", 12).move_to(P(0, -0.65))
        line("In a model, a hundred and twenty walkers leave the deck nearly still. Two hundred and twenty fall into "
             "step, and it sways.", FadeOut(loop), FadeIn(ma), FadeIn(mb), FadeIn(mod_n), run_time=0.8)
        d = max(4.0, rest())
        self.play(pa.s.animate.set_value(400), pa.vis.animate.increment_value(TAU * 0.7 * d),
                  pbb.s.animate.set_value(400), pbb.vis.animate.increment_value(TAU * 0.7 * d),
                  run_time=d, rate_func=linear)
        self.play(pa.vis.animate.increment_value(TAU * 0.7 * 1.5), pbb.vis.animate.increment_value(TAU * 0.7 * 1.5),
                  run_time=1.5, rate_func=linear)
        ma.clear_updaters()
        mb.clear_updaters()

        q = VGroup(serif("Crowd first,", 26, INK), serif("or bridge first?", 26, RED_INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 2.6))
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA), serif("The Wobbly Bridge", 22, INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, 0.9))
        line("So which comes first, the crowd falling into step, or the bridge starting to move? The full story is on "
             "the channel.", FadeOut(VGroup(ma, mb, mod_n)), FadeIn(q), run_time=1.0)
        self.play(FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
