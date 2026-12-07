"""I057 Why the Shower Is Too Hot, Then Too Cold, a Science Stories episode.

After Donella H. Meadows, Thinking in Systems: A Primer (drafted 1993; ed. Diana Wright, 2008).
Script and sources: episodes/I057_script.md

The car-dealer curves are our rerun of the business-inventory model in the book's appendix (pp. 199-200):
200 cars to start, demand 20 cars a day stepping to 22 after day 25, desired stock = 10 days of perceived sales,
perceived sales = average over the perception delay, orders = perceived sales + gap / response delay,
deliveries = orders placed 5 days earlier. The asserts below check that it behaves as the book says.
The shower is our own simple model (a pipe that delays the water by 3 s, a bather who turns the tap in
proportion to how wrong the water feels), labelled on screen as an illustration.

Render:  manim -qh --frame_rate 30 episodes/I057_shower_delay.py ShowerDelay
Then:    scripts/finish_video.sh media/videos/I057_shower_delay/1080p30/ShowerDelay.mp4 out/I057_shower_delay.mp4
Thumb:   manim -qh -s episodes/I057_shower_delay.py ShowerDelayThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I057_shower_delay.py ShowerDelayShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

PRONOUNCE.update({
    "Donella": "dənˈɛlə",
    "Meadows'": "mˈɛdoʊz",
})


# ---------------- the car dealer (Meadows, Thinking in Systems, appendix pp. 199-200) ----------------
def dealer(perception=5, response=3, delivery=5, days=100):
    inv, orders, sales_hist, out = 200.0, [], [], [200.0]
    for t in range(days):
        demand = 20 if t <= 25 else 22
        deliveries = orders[t - delivery] if t - delivery >= 0 else 20.0
        sales = min(inv, demand)
        sales_hist.append(sales)
        hist = ([20.0] * perception + sales_hist)[-perception:]
        perceived = sum(hist) / perception
        gap = perceived * 10 - inv
        orders.append(max(perceived + gap / response, 0.0))
        inv += deliveries - sales
        out.append(inv)
    return np.array(out)


BASE = dealer(5, 3)
FAST_SEE = dealer(2, 3)
FAST = dealer(5, 2)
SLOW = dealer(5, 6)


def swing(x):
    return x[30:].max() - x[30:].min()


# the book: base oscillates; shorter perception delay changes little; response 2 "very much worse"; 6 "greatly damped"
assert swing(BASE) > 150 and abs(swing(FAST_SEE) - swing(BASE)) < 15
assert swing(FAST) > 1.6 * swing(BASE) and swing(SLOW) < 0.3 * swing(BASE)
assert abs(SLOW[-1] - 220) < 1      # settles at ten days of the new sales


# ---------------- the shower (our illustration) ----------------
SH_DT, SH_D, SH_T = 0.02, 3.0, 60.0
TARGET = 38.0


def shower(k, start=15.0):
    n = int(SH_T / SH_DT) + 1
    lag = int(round(SH_D / SH_DT))
    th = np.full(n, start)
    for i in range(1, n):
        felt = th[i - 1 - lag] if i - 1 - lag >= 0 else start
        th[i] = np.clip(th[i - 1] + k * (TARGET - felt) * SH_DT, 10, 60)
    return th


IMPATIENT = shower(0.45)
PATIENT = shower(0.15)


def mixer_at(th, t):
    """Water temperature leaving the mixer at time t (before t = 0 the pipe holds cold water)."""
    if t < 0:
        return th[0]
    return th[min(int(round(t / SH_DT)), len(th) - 1)]


def head_at(th, t):
    return mixer_at(th, t - SH_D)


_hi = np.array([head_at(IMPATIENT, t) for t in np.arange(0, 60, 0.1)])
assert _hi.max() > 55 and _hi[(np.arange(0, 60, 0.1) > 10)].min() < 25          # too hot, then too cold
_hp = np.array([head_at(PATIENT, t) for t in np.arange(0, 60, 0.1)])
assert _hp.max() < 38.6 and _hp[-50:].min() > 37.5                                # no swing, gets there


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def temp_color(T):
    """10 C blue -> 38 C sepia -> 60 C red."""
    if T <= TARGET:
        a = (T - 10) / (TARGET - 10)
        return interpolate_color(ManimColor(BLUE_INK), ManimColor(SEPIA), float(np.clip(a, 0, 1)))
    a = (T - TARGET) / (60 - TARGET)
    return interpolate_color(ManimColor(SEPIA), ManimColor(RED_INK), float(np.clip(a, 0, 1)))


def woman_cameo(scale=0.85):
    """Stylised silhouette (not a likeness): the kit's profile with shoulder-length hair, no moustache."""
    oval_out = Ellipse(width=2.5, height=3.2, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=SEPIA,
                       stroke_width=4)
    oval_in = Ellipse(width=2.3, height=3.0, stroke_color=SEPIA, stroke_width=1.2)
    pts = [np.array([x, y, 0]) for x, y in PROFILE]
    head = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly(pts + [pts[0]])
    hair = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly([
        np.array(p) for p in [(-0.1, 1.02, 0), (0.35, 0.95, 0), (0.55, 0.62, 0), (0.3, 0.55, 0), (-0.1, 0.4, 0),
                              (-0.35, 0.0, 0), (-0.45, -0.55, 0), (-0.78, -0.75, 0), (-0.85, -0.2, 0),
                              (-0.75, 0.5, 0), (-0.45, 0.9, 0), (-0.1, 1.02, 0)]])
    collar = Polygon([0.18, -1.05, 0], [0.5, -1.15, 0], [0.32, -1.32, 0], fill_color=PAPER_DARK, fill_opacity=1,
                     stroke_width=0)
    sil = VGroup(head, hair, collar).scale(0.95).move_to(oval_out.get_center() + DOWN * 0.08)
    return VGroup(oval_out, oval_in, sil).scale(scale)


# ---------------- the shower apparatus ----------------
PIPE_PTS = [P(-5.6, -2.0), P(-5.6, -0.4), P(-3.2, -0.4), P(-3.2, 1.0), P(-5.6, 1.0), P(-5.6, 2.3), P(-2.1, 2.3)]


class Shower:
    """Mixer with tap, a long pipe and a showerhead. Water in the pipe is coloured by when it left the mixer."""

    def __init__(self, th, scale=1.0, shift=ORIGIN):
        self.th = th
        self.t = ValueTracker(0)
        self.scale, self.shift = scale, shift
        pts = [p * scale + shift for p in PIPE_PTS]
        self.path = VMobject().set_points_as_corners(pts)
        self.pipe_out = self.path.copy().set_stroke(INK, 16 * scale)
        self.pipe_in = self.path.copy().set_stroke(PAPER, 10 * scale)
        mx = pts[0]
        self.mixer = VGroup(RoundedRectangle(corner_radius=0.08, width=1.1, height=0.7, fill_color=PAPER_DARK,
                                             fill_opacity=1, stroke_color=INK, stroke_width=2),
                            note("mixer", 15, INK).shift(DOWN * 0.55)).scale(scale).move_to(mx + DOWN * 0.15 * scale)
        self.knob_c = self.mixer[0].get_center()
        hd = pts[-1]
        self.head = VGroup(Polygon(P(-0.05, 0.12), P(0.55, 0.12), P(0.75, -0.25), P(-0.25, -0.25),
                                   fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=2)) \
            .scale(scale).move_to(hd + RIGHT * 0.2 * scale + DOWN * 0.1 * scale)
        self.head_c = self.head.get_bottom()
        self.n = 46
        self.long = note(f"a long pipe: water takes {SH_D:.0f} s to arrive", 15, SEPIA) \
            .scale(scale).next_to(VGroup(*[Dot(p) for p in pts[1:5]]), RIGHT, buff=0.15)

    def mixer_now(self):
        return mixer_at(self.th, self.t.get_value())

    def head_now(self):
        return head_at(self.th, self.t.get_value())

    def mobs(self):
        def water():
            t = self.t.get_value()
            g = VGroup()
            for i in range(self.n):
                s = (i + 0.5) / self.n
                T = mixer_at(self.th, t - s * SH_D)
                g.add(Dot(self.path.point_from_proportion(s), radius=0.055 * self.scale, color=temp_color(T)))
            return g

        def knob():
            T = self.mixer_now()
            ang = np.interp(T, [10, 60], [110, -110]) * DEGREES
            d = np.array([np.sin(-ang), np.cos(ang), 0]) * 0.0
            c = self.knob_c
            disc = Circle(radius=0.24 * self.scale, fill_color=PAPER, fill_opacity=1, stroke_color=INK,
                          stroke_width=2).move_to(c)
            hand = Line(c, c + rotate_vector(UP * 0.22 * self.scale, ang), color=temp_color(T),
                        stroke_width=5 * self.scale)
            return VGroup(disc, hand)

        def spray():
            T = self.head_now()
            c = self.head_c
            col = temp_color(T)
            g = VGroup(*[Line(c + RIGHT * dx * self.scale, c + (RIGHT * dx * 2.2 + DOWN * 0.75) * self.scale,
                              color=col, stroke_width=3 * self.scale) for dx in (-0.3, -0.12, 0.06, 0.24, 0.42)])
            lab = serif(f"{T:.0f} °C", 26 * self.scale, col, bold=True).next_to(g, DOWN, buff=0.08 * self.scale)
            return VGroup(g, lab)

        def mixlab():
            T = self.mixer_now()
            return VGroup(note("leaving the mixer", 15, INK), serif(f"{T:.0f} °C", 24, temp_color(T), bold=True)) \
                .arrange(DOWN, buff=0.04).scale(self.scale).next_to(self.mixer[0], RIGHT, buff=0.3 * self.scale)

        self.w = always_redraw(water)
        self.k = always_redraw(knob)
        self.s = always_redraw(spray)
        self.ml = always_redraw(mixlab)
        return VGroup(self.pipe_out, self.pipe_in, self.w, self.mixer, self.k, self.ml, self.head, self.s)

    def freeze(self):
        for m in (self.w, self.k, self.s, self.ml):
            m.clear_updaters()


class ShowerDelay(NarratedScene):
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
        title = serif("Too Hot, Then Too Cold", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("why acting faster can make things swing", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Donella H. Meadows, Thinking in Systems: A Primer (ed. Diana Wright, 2008)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. Too hot, then too cold.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Donella Meadows =================
        dm = woman_cameo(0.9).move_to(P(-4.3, 0.75))
        dm_l = VGroup(serif("Donella Meadows", 26, INK), note("Dartmouth College", 15)) \
            .arrange(DOWN, buff=0.05).next_to(dm, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(dm_l, DOWN, buff=0.08)
        draft = ink_card(VGroup(spaced("draft, 1993", 16, SEPIA), serif("a short book on", 26, INK),
                                serif("how systems behave", 26, INK)).arrange(DOWN, buff=0.1), pad=0.3) \
            .move_to(P(1.6, 1.3))
        line("In 1993, Donella Meadows finished the draft of a short book about how systems behave.",
             FadeIn(dm), FadeIn(dm_l), FadeIn(sil_n), run_time=1.0)
        self.play(FadeIn(draft, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        ltg = VGroup(serif("The Limits to Growth", 26, INK, italic=True),
                     note("1972 · a computer model of the world's future · she was its lead author", 15, SEPIA)) \
            .arrange(DOWN, buff=0.08).move_to(P(1.6, -0.6))
        line("About twenty years before, she had been the main author of The Limits to Growth, a computer model of the "
             "world's future.", FadeIn(ltg, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        ex = VGroup(ink_card(VGroup(note("example", 14), serif("a car dealer", 24, INK)).arrange(DOWN, buff=0.05)),
                    ink_card(VGroup(note("example", 14), serif("a shower", 24, RED_INK)).arrange(DOWN, buff=0.05))) \
            .arrange(RIGHT, buff=0.6).move_to(P(1.6, -1.95))
        line("To explain one stubborn kind of misbehaviour, she used a car dealer. And a shower.",
             FadeIn(ex[0], shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 1.2))
        self.play(FadeIn(ex[1], shift=UP * 0.1), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(dm, dm_l, sil_n, draft, ltg, ex)), run_time=0.7)

        # ================= the shower puzzle =================
        sh = Shower(IMPATIENT)
        rig = sh.mobs()
        sh_note = note("our simple model · illustration", 14).move_to(P(-4.0, 3.1))
        line("Picture a shower with a very long pipe between the mixer and the showerhead.",
             FadeIn(rig), FadeIn(sh_note),
             run_time=1.0)
        self.play(FadeIn(sh.long), run_time=0.6)
        self.vo_wait()
        want = VGroup(note("you want", 17, INK), serif("38 °C", 40, SEPIA, bold=True)).arrange(DOWN, buff=0.05) \
            .move_to(P(2.6, 1.6))
        line("The water is cold. You want it warm, so you turn the tap towards hot.", FadeIn(want), run_time=0.8)
        self.play(sh.t.animate.set_value(1.5), run_time=max(0.5, rest()), rate_func=linear)
        line("Nothing happens. So you turn it further.", sh.t.animate.set_value(2.6), run_time=1.0, rate_func=linear)
        self.play(sh.t.animate.set_value(4.5), run_time=max(0.5, rest()), rate_func=linear)
        line("Then the hot water arrives, far too hot. You swing the tap back.",
             sh.t.animate.set_value(6.5), run_time=1.0, rate_func=linear)
        self.play(sh.t.animate.set_value(11.0), run_time=max(0.5, rest()), rate_func=linear)
        line("And a few seconds later, you're freezing.", sh.t.animate.set_value(14.5), run_time=max(1.0, rest() + 0.3),
             rate_func=linear)
        self.vo_wait()
        hc = ink_card(VGroup(serif("hot, then cold, then hot again", 28, INK, italic=True),
                             serif("Why is it so hard to get right?", 28, RED_INK)).arrange(DOWN, buff=0.1),
                      pad=0.25).move_to(P(2.8, -0.6))
        line("Hot, then cold, then hot again. Why is it so hard to get right?",
             sh.t.animate.set_value(20.5), FadeIn(hc, scale=1.05), run_time=max(1.0, rest() + 1.5), rate_func=linear)
        self.vo_wait()
        sh.freeze()
        self.play(clear(), FadeOut(VGroup(rig, sh.long, sh_note, want, hc)), run_time=0.7)

        # ================= the obvious answer =================
        obv = VGroup(serif("The obvious fix:", 34, INK), serif("react faster.", 44, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.2).move_to(P(0, 1.0))
        line("The obvious answer is that you're too slow. Watch more closely, and react faster.", FadeIn(obv[0]),
             run_time=0.8)
        self.play(FadeIn(obv[1], scale=1.1), run_time=0.7)
        self.vo_wait()
        tested = note("Meadows tested it on her car dealer", 22, SEPIA).move_to(P(0, -0.8))
        line("Meadows tested that idea on her car dealer, and found the opposite.", FadeIn(tested), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(obv, tested)), run_time=0.6)

        # ================= the loop =================
        R = 1.9
        cen = P(-1.2, 0.35)
        names = [("the water you feel", INK), ("the gap from 38 °C", INK), ("you turn the tap", INK),
                 ("water leaves the mixer", INK)]
        angs = [90, 0, -90, -180, -270]          # clockwise round the loop
        margin = {90: 30, 0: 14, -90: 30, -180: 14, -270: 30}
        RX = 1.6
        nodes = VGroup()
        for (nm, col), a in zip(names, angs):
            nodes.add(ink_card(serif(nm, 22, col), pad=0.16).move_to(cen + R * np.array(
                [RX * np.cos(a * DEGREES), np.sin(a * DEGREES), 0])))
        nodes.set_z_index(2)
        arcs = VGroup()
        for i in range(4):
            a0, a1 = angs[i] - margin[angs[i]], angs[i + 1] + margin[angs[i + 1]]
            arc = ParametricFunction(lambda u, a0=a0, a1=a1: cen + R * np.array(
                [RX * np.cos((a0 + (a1 - a0) * u) * DEGREES), np.sin((a0 + (a1 - a0) * u) * DEGREES), 0]),
                t_range=[0, 1], color=SEPIA if i < 3 else RED_INK, stroke_width=4 if i < 3 else 6)
            tip = Triangle(fill_color=arc.get_color(), fill_opacity=1, stroke_width=0).scale(0.1)
            d = arc.point_from_proportion(1) - arc.point_from_proportion(0.97)
            tip.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(arc.point_from_proportion(1))
            arcs.add(VGroup(arc, tip))
        bal = VGroup(serif("B", 44, SEPIA, bold=True), note("balancing loop", 16, SEPIA)).arrange(DOWN, buff=0.04) \
            .move_to(cen)
        pipe_lab = VGroup(serif("the pipe", 22, RED_INK, bold=True), note("3 seconds late", 17, RED_INK)) \
            .arrange(DOWN, buff=0.04).move_to(cen + P(-3.7, 1.95))
        line("Start with the loop. You feel the water, compare it with what you want, and turn the tap.",
             LaggedStart(*[FadeIn(n) for n in nodes[:3]], lag_ratio=0.5), run_time=2.0)
        self.play(Create(arcs[0]), Create(arcs[1]), FadeIn(nodes[3]), Create(arcs[2]), run_time=max(0.6, rest()))
        line("It's a balancing loop. Every turn pushes the water towards the goal.", FadeIn(bal), run_time=0.8)
        self.vo_wait()
        old = ink_card(VGroup(serif("You are acting", 28, INK), serif("on old news.", 28, RED_INK, bold=True))
                       .arrange(DOWN, buff=0.08), pad=0.25).move_to(P(4.95, -1.15))
        line("But the water you feel left the mixer three seconds ago. You're acting on old news.",
             Create(arcs[3]), FadeIn(pipe_lab), run_time=1.2)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(old, scale=1.05), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(nodes, arcs, bal, pipe_lab, old)), run_time=0.6)

        # ================= the shower, with a graph =================
        sh2 = Shower(IMPATIENT, scale=0.72, shift=P(-0.9, 0.35))
        rig2 = sh2.mobs()
        ax = Axes(x_range=[0, 40, 10], y_range=[10, 60, 10], x_length=6.4, y_length=4.2, tips=False,
                  axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(2.75, 0.25))
        xl = VGroup(*[note(f"{v}", 14, INK).next_to(ax.c2p(v, 10), DOWN, buff=0.1) for v in (0, 10, 20, 30, 40)])
        yl = VGroup(*[note(f"{v}", 14, INK).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (20, 40, 60)])
        xt = note("seconds", 15, INK).next_to(ax.x_axis, DOWN, buff=0.38).align_to(ax.x_axis, RIGHT)
        yt = note("°C at the showerhead", 15, INK).next_to(ax.y_axis, UP, buff=0.1).align_to(ax.y_axis, LEFT)
        goal = DashedLine(ax.c2p(0, TARGET), ax.c2p(40, TARGET), color=SEPIA, stroke_width=1.8)
        goal_l = note("38 °C", 14, SEPIA).next_to(ax.c2p(40, TARGET), RIGHT, buff=0.06)
        lab = note("our simple model: pipe delay 3 s · illustration", 14).next_to(ax, UP, buff=0.35)
        grp_ax = VGroup(ax, xl, yl, xt, yt, goal, goal_l, lab)

        def trace(th, tr, color, w=4):
            def f():
                t1 = max(0.05, tr.get_value())
                ts = np.linspace(0, t1, max(2, int(t1 * 8)))
                return VMobject().set_points_as_corners([ax.c2p(t, head_at(th, t)) for t in ts]) \
                    .set_stroke(color, w)
            return always_redraw(f)

        tr1 = trace(IMPATIENT, sh2.t, RED_INK)
        imp_l = note("impatient: turns the tap hard", 16, RED_INK).move_to(ax.c2p(27, 57))
        line("Here is a simple model. The pipe takes three seconds, and our bather turns the tap hard whenever the "
             "water feels wrong.", FadeIn(rig2), FadeIn(grp_ax), run_time=1.0)
        self.add(tr1)
        self.play(FadeIn(imp_l), sh2.t.animate.set_value(9.0), run_time=max(0.6, rest()), rate_func=linear)
        line("By the time the hot water arrives, the tap has already gone much too far. Each correction overshoots, "
             "and so does the next.", sh2.t.animate.set_value(15), run_time=1.5, rate_func=linear)
        self.play(sh2.t.animate.set_value(40), run_time=max(0.6, rest()), rate_func=linear)
        self.vo_wait()
        tr1.clear_updaters()
        sh2.freeze()

        sh3 = Shower(PATIENT, scale=0.72, shift=P(-0.9, 0.35))
        rig3 = sh3.mobs()
        tr2 = trace(PATIENT, sh3.t, BLUE_INK, 5)
        pat_l = note("patient: turns it gently", 16, BLUE_INK).move_to(ax.c2p(27, 24))
        line("Now a patient bather, with the same pipe, turning the tap gently. A little slower to get warm, but no "
             "swings.", FadeOut(rig2), FadeIn(rig3), tr1.animate.set_stroke(opacity=0.45), run_time=0.8)
        self.add(tr2)
        self.play(FadeIn(pat_l), sh3.t.animate.set_value(40), run_time=max(0.8, rest()), rate_func=linear)
        self.vo_wait()
        tr2.clear_updaters()
        sh3.freeze()
        quote = ink_card(VGroup(serif("“A delay in a balancing feedback loop", 26, INK, italic=True),
                                serif("makes a system likely to oscillate.”", 26, RED_INK, italic=True),
                                note("Meadows, Thinking in Systems, p. 54", 14, INK)).arrange(DOWN, buff=0.08),
                         pad=0.28).move_to(P(0, 0.3))
        line("Meadows put the rule plainly. A delay in a balancing feedback loop makes a system likely to oscillate.",
             FadeOut(VGroup(rig3, grp_ax, tr1, tr2, imp_l, pat_l)), run_time=0.8)
        self.play(FadeIn(quote, scale=1.04), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(quote), run_time=0.6)

        # ================= the car dealer =================
        cx = Axes(x_range=[0, 100, 25], y_range=[0, 500, 100], x_length=7.6, y_length=4.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(-2.1, 0.15))
        cxl = VGroup(*[note(f"{v}", 14, INK).next_to(cx.c2p(v, 0), DOWN, buff=0.1) for v in (0, 25, 50, 75, 100)])
        cyl = VGroup(*[note(f"{v}", 14, INK).next_to(cx.c2p(0, v), LEFT, buff=0.1) for v in (100, 200, 300, 400,
                                                                                              500)])
        cxt = note("days", 15, INK).next_to(cx.x_axis, DOWN, buff=0.38).align_to(cx.x_axis, RIGHT)
        cyt = note("cars on the lot", 15, INK).next_to(cx.y_axis, UP, buff=0.1).align_to(cx.y_axis, LEFT)
        csrc = note("our rerun of the model in Meadows' appendix", 14).next_to(cx, UP, buff=0.35) \
            .align_to(cx, RIGHT)
        step_m = DashedLine(cx.c2p(25, 0), cx.c2p(25, 480), color=FADED, stroke_width=1.4)
        step_l = note("sales +10%", 14, INK).next_to(cx.c2p(25, 480), RIGHT, buff=0.06)
        chart = VGroup(cx, cxl, cyl, cxt, cyt, csrc)

        def curve(arr, color, w=4):
            return VMobject().set_points_as_corners([cx.c2p(i, v) for i, v in enumerate(arr)]).set_stroke(color, w)

        def rule_card(lines, color=INK):
            return VGroup(*[serif(t, 20, color) for t in lines]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)

        rules = rule_card(["keeps 10 days of sales on the lot", "judges sales: 5-day average",
                           "orders: a third of the gap each day", "the factory delivers: 5 days later"])
        rules_c = ink_card(rules, pad=0.22).move_to(P(4.35, 1.5))
        def legend(color, text, y, w=4):
            return VGroup(Line(ORIGIN, RIGHT * 0.45, color=color, stroke_width=w), note(text, 16, color)) \
                .arrange(RIGHT, buff=0.12).move_to(P(0, y)).align_to(P(2.85, 0), LEFT)

        c_base0 = curve(BASE[:27], SEPIA)
        line("Her car dealer keeps ten days' worth of cars on the lot. Then, on day twenty-five, sales rise by ten "
             "percent, for good.", FadeIn(chart), FadeIn(rules_c), run_time=1.0)
        self.play(Create(c_base0), run_time=1.2, rate_func=linear)
        self.play(Create(step_m), FadeIn(step_l), run_time=0.8)
        self.vo_wait()
        hl = SurroundingRectangle(rules_c[2][1:4], color=RED_INK, buff=0.06, stroke_width=2)
        line("She doesn't panic. She averages sales over five days, orders a third of any gap at a time, and the "
             "factory takes five days to deliver.", Create(hl), run_time=1.0)
        self.vo_wait()
        c_base = VGroup(c_base0, curve(BASE[26:], SEPIA).shift(cx.c2p(26, 0) - cx.c2p(0, 0)))
        base_l = legend(SEPIA, "a third of the gap: her plan", 0.35)
        line("Sensible. And yet the lot swings, from too few cars to too many, again and again.",
             FadeOut(hl), run_time=0.6)
        self.play(Create(c_base[1]), run_time=max(1.5, rest() - 0.6), rate_func=linear)
        self.play(FadeIn(base_l), run_time=0.5)
        self.vo_wait()

        c_fast = curve(FAST, RED_INK)
        fast_l = legend(RED_INK, "half the gap: faster", -0.05)
        line("So she reacts faster, ordering half of the gap each day instead of a third.",
             c_base.animate.set_stroke(opacity=0.5), run_time=0.6)
        self.vo_wait()
        line("The swings get much worse.", Create(c_fast), run_time=2.0, rate_func=linear)
        self.play(FadeIn(fast_l), run_time=0.5)
        self.vo_wait()
        q_fast = ink_card(VGroup(serif("“Acting faster makes", 26, INK, italic=True),
                                 serif("the oscillations worse!”", 26, RED_INK, italic=True),
                                 note("Meadows, Thinking in Systems, Figure 35", 13, INK)).arrange(DOWN, buff=0.06),
                          pad=0.2).move_to(P(4.35, -1.6))
        line("In Meadows' own words, acting faster makes the oscillations worse.", FadeIn(q_fast, scale=1.05),
             run_time=0.8)
        self.vo_wait()

        c_slow = curve(SLOW, BLUE_INK, 5)
        slow_l = legend(BLUE_INK, "a sixth of the gap: slower", -0.45, 5)
        line("Then she slows down, ordering just a sixth of the gap each day. The swings nearly vanish.",
             FadeOut(q_fast), c_fast.animate.set_stroke(opacity=0.35), fast_l.animate.set_opacity(0.4),
             run_time=0.6)
        self.play(Create(c_slow), run_time=max(1.5, rest() - 0.6), rate_func=linear)
        self.play(FadeIn(slow_l), run_time=0.5)
        self.vo_wait()
        q_slow = ink_card(VGroup(note("the dealer had been reacting", 18, INK),
                                 serif("not too slowly, but too quickly", 24, BLUE_INK, italic=True),
                                 note("Meadows, p. 57", 13, INK)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(4.35, -1.6))
        line("The dealer, Meadows wrote, had been reacting not too slowly, but too quickly.",
             FadeIn(q_slow, scale=1.05), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(chart, step_m, step_l, rules_c, c_base, c_fast, c_slow, base_l, fast_l,
                                          slow_l, q_slow)), run_time=0.7)

        # ================= the payoff =================
        pay = VGroup(serif("Slow is not always better.", 32, INK),
                     serif("Match the push to the delay.", 36, RED_INK, bold=True)).arrange(DOWN, buff=0.25) \
            .move_to(P(0, 1.3))
        pay_n = note("too gentle and you wait forever · too hard and you overshoot", 18, SEPIA).move_to(P(0, -0.2))
        line("The lesson isn't that slow is always better. Too gentle, and you wait forever. The point is to match "
             "how hard you push to how late your news is.", FadeIn(pay[0]), run_time=0.8)
        self.play(FadeIn(pay_n), run_time=0.7)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(pay[1], scale=1.05), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(pay, pay_n)), run_time=0.6)

        # ================= why it matters now =================
        where = VGroup(*[ink_card(VGroup(serif(a, 24, INK), note(b, 15)).arrange(DOWN, buff=0.06), pad=0.18)
                         for a, b in (("a thermostat", "the room warms later"),
                                      ("a warehouse", "orders arrive later"),
                                      ("a policy", "the effect shows later"))]).arrange(RIGHT, buff=0.5) \
            .move_to(P(0, 1.3))
        q_perv = VGroup(serif("“Delays are pervasive in systems,", 26, INK, italic=True),
                        serif("and they are strong determinants of behavior.”", 26, RED_INK, italic=True),
                        note("Meadows, p. 57", 14, INK)).arrange(DOWN, buff=0.08).move_to(P(0, -1.05))
        line("Delays are everywhere. A room warms long after the thermostat clicks. Orders arrive long after they "
             "are placed.", LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in where[:2]], lag_ratio=0.6),
             run_time=1.6)
        self.play(FadeIn(where[2], shift=UP * 0.1), run_time=0.6)
        self.vo_wait()
        line("As Meadows wrote, delays are pervasive in systems, and they are strong determinants of behavior.",
             FadeIn(q_perv), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(where, q_perv)), run_time=0.6)

        # ================= Donella Meadows: her death, quietly =================
        self.wait(0.8)
        dm2 = woman_cameo(0.9).move_to(P(0, 1.35))
        dates = note("1941 – 2001", 20, INK).next_to(dm2, DOWN, buff=0.2)
        line("Donella Meadows died unexpectedly in 2001, of meningitis. She was fifty-nine.",
             FadeIn(dm2), FadeIn(dates), run_time=1.6)
        self.vo_wait()
        self.wait(1.4)
        book = ink_card(VGroup(serif("Thinking in Systems: A Primer", 26, INK, italic=True),
                               note("drafted 1993 · edited by Diana Wright · published 2008", 15, SEPIA))
                        .arrange(DOWN, buff=0.08), pad=0.24).move_to(P(0, -1.75))
        line("She had not finished her book. Her editor, Diana Wright, brought it out in 2008, as Thinking in "
             "Systems.", FadeIn(book, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(clear(), FadeOut(VGroup(dm2, dates, book)), run_time=0.8)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code_lines = [
            "k, dt = 0.45, 0.1        # how hard you turn the tap; time step (s)",
            "pipe = [15.0] * 30       # 30 steps of 0.1 s: water takes 3 s to arrive",
            "for step in range(400):",
            "    felt = pipe[-30]     # what reaches you left the mixer 3 s ago",
            "    pipe.append(pipe[-1] + k * (38 - felt) * dt)",
            "    if step % 10 == 0: print(step // 10, 's', round(felt), 'C')",
        ]
        code = VGroup(*[Text(c.strip(), font="DejaVu Sans Mono", font_size=18, color=INK) for c in code_lines]) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        ch_w = Text("x" * 20, font="DejaVu Sans Mono", font_size=18).width / 20
        for t, c in zip(code, code_lines):      # Pango drops leading spaces, so indent by hand
            t.shift(RIGHT * ch_w * (len(c) - len(c.lstrip(" "))))
        code_c = ink_card(code, pad=0.3).move_to(P(0, 1.1))
        line("Try it yourself. Play the shower game in a few lines of Python. The pipe holds three seconds of water; "
             "you choose how hard to turn the tap.", FadeIn(tiy), FadeIn(code_c), run_time=1.0)
        self.vo_wait()
        chal = VGroup(serif("1. Find the k that gets you to 38 °C fastest without a swing.", 22, INK),
                      serif("2. Make the pipe twice as long. How gentle must you be now?", 22, RED_INK)) \
            .arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(P(0, -1.6))
        line("Find the setting that warms you fastest without a swing. Then make the pipe twice as long, and see "
             "how much gentler you must be.", FadeIn(chal[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(chal[1]), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, code_c, chal)), run_time=0.6)

        # ================= close =================
        ax2 = Axes(x_range=[0, 40, 10], y_range=[10, 60, 10], x_length=7.0, y_length=3.4, tips=False,
                   axis_config={"color": INK, "stroke_width": 1.4, "include_ticks": False}).move_to(P(0, 0.9))
        ts = np.linspace(0, 40, 320)
        c1 = VMobject().set_points_as_corners([ax2.c2p(t, head_at(IMPATIENT, t)) for t in ts]) \
            .set_stroke(RED_INK, 4)
        c2 = VMobject().set_points_as_corners([ax2.c2p(t, head_at(PATIENT, t)) for t in ts]) \
            .set_stroke(BLUE_INK, 5)
        c1_l = note("turning hard", 16, RED_INK).next_to(ax2.c2p(6.5, 57), LEFT, buff=0.15)
        c2_l = note("turning gently", 16, BLUE_INK).next_to(ax2.c2p(40, TARGET), RIGHT, buff=0.1)
        last = VGroup(serif("It isn't that you are too slow.", 28, INK),
                      serif("It's that the news is old.", 28, RED_INK)).arrange(DOWN, buff=0.12).move_to(P(0, -1.95))
        line("Hot, then cold, then hot again. It isn't that you're too slow. It's that the news is old.",
             FadeIn(ax2), Create(c1), run_time=2.0, rate_func=linear)
        self.play(Create(c2), FadeIn(c1_l), FadeIn(c2_l), FadeIn(last[0]), run_time=1.2)
        self.wait(max(0.3, rest() - 1.0))
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.6)
        self.play(clear(), FadeOut(VGroup(ax2, c1, c2, c1_l, c2_l, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Donella H. Meadows, Thinking in Systems: A Primer (drafted 1993; ed. Diana "
                          "Wright, 2008) · sources in the episode notes", 17),
                     note("facts checked against Thinking in Systems (pp. xi, 51-57, 199-200); Wikipedia; "
                          "the Donella Meadows Project; Carleton College", 16),
                     note("silhouettes stylised · shower is our simple model · dealer curves are our rerun of the "
                          "book's equations · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class ShowerDelayThumb(Scene):
    """Still: manim -qh -s episodes/I057_shower_delay.py ShowerDelayThumb
    Left: the shower's long pipe feeding the real swing of the impatient bather (our model), coloured by temperature,
    against the gentle bather's smooth curve. Right: title, the question as the red hook, three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # the temperature swing, drawn from IMPATIENT / PATIENT (the episode's model)
        def tcol(T):
            if T <= TARGET:
                return interpolate_color(ManimColor(BLUE_INK), ManimColor(SEPIA), float(np.clip((T - 22) / 16, 0, 1)))
            return interpolate_color(ManimColor(SEPIA), ManimColor(RED_INK), float(np.clip((T - 38) / 16, 0, 1)))

        ax = Axes(x_range=[2, 36, 6], y_range=[12, 64, 10], x_length=5.9, y_length=4.6, tips=False,
                  axis_config={"color": INK, "stroke_width": 0}).move_to(P(-3.3, -0.75))
        ts = np.linspace(2, 36, 340)
        hot = VGroup()
        for a, b in zip(ts[:-1], ts[1:]):
            seg = Line(ax.c2p(a, head_at(IMPATIENT, a)), ax.c2p(b, head_at(IMPATIENT, b)),
                       color=tcol(head_at(IMPATIENT, (a + b) / 2)), stroke_width=12)
            seg.set_cap_style(CapStyleType.ROUND)
            hot.add(seg)
        gentle = VMobject().set_points_as_corners([ax.c2p(t, head_at(PATIENT, t)) for t in ts]) \
            .set_stroke(INK, 4, opacity=0.85)
        goal = DashedLine(ax.c2p(2, TARGET), ax.c2p(36, TARGET), color=SEPIA, stroke_width=2, dash_length=0.12)
        hot_l = serif("too hot", 38, RED_INK, italic=True, bold=True).next_to(ax.c2p(8.2, 57.7), RIGHT, buff=0.3) \
            .shift(UP * 0.35)
        cold_l = serif("too cold", 38, BLUE_INK, italic=True, bold=True).next_to(ax.c2p(14.5, 22.2), DOWN,
                                                                               buff=0.25)
        gen_l = serif("turned gently", 26, INK, italic=True).move_to(ax.c2p(29, 16)).align_to(ax.c2p(36, 0), RIGHT)
        gen_l = VGroup(gen_l, Line(gen_l.get_top() + UP * 0.08 + RIGHT * 0.5, ax.c2p(34.5, TARGET) + DOWN * 0.08,
                                   color=INK, stroke_width=1.5))
        # the long pipe feeding the shower, top left
        pipe_pts = [P(-4.6, 3.25), P(-6.3, 3.25), P(-6.3, 2.8), P(-5.0, 2.8), P(-5.0, 2.35), P(-6.05, 2.35)]
        pipe = VGroup(VMobject().set_points_as_corners(pipe_pts).set_stroke(INK, 13),
                      VMobject().set_points_as_corners(pipe_pts).set_stroke(PAPER, 7))
        path = VMobject().set_points_as_corners(pipe_pts)
        drops = VGroup(*[Dot(path.point_from_proportion((i + 0.5) / 16), radius=0.05,
                             color=tcol(np.interp(i, [0, 15], [22, 58]))) for i in range(16)])
        hd = pipe_pts[-1]
        head = Polygon(hd + P(-0.05, 0.12), hd + P(0.45, 0.12), hd + P(0.62, -0.2), hd + P(-0.22, -0.2),
                       fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=2.5).shift(DOWN * 0.1)
        spray = VGroup(*[Line(hd + P(dx, -0.36), hd + P(dx * 1.5 - 0.05, -0.85), color=RED_INK, stroke_width=3)
                         for dx in (-0.1, 0.1, 0.3, 0.5)])
        pipe_l = serif("the pipe: 3 seconds late", 24, SEPIA, italic=True).next_to(pipe, RIGHT, buff=0.35) \
            .shift(DOWN * 0.05)
        self.add(goal, gentle, hot, hot_l, cold_l, gen_l, pipe, drops, head, spray, pipe_l)

        # right: title block
        t1 = serif("Too Hot,", 80, RED_INK, bold=True)
        t2 = VGroup(serif("Then Too", 80, INK, bold=True), serif("Cold", 80, BLUE_INK, bold=True)) \
            .arrange(RIGHT, buff=0.32, aligned_edge=DOWN)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hook = VGroup(serif("react faster", 50, INK, bold=True),
                      MathTex(r"\rightarrow", font_size=78, color=RED_INK),
                      serif("worse?", 50, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        hook[1].align_to(hook[0], DOWN).shift(UP * 0.05)
        s1 = serif("why delays make things swing", 28, INK, italic=True)
        s2 = serif("her shower and her car dealer", 28, SEPIA, italic=True)
        s3 = serif("Thinking in Systems, 1993", 26, FADED, italic=True)
        hook.next_to(title, DOWN, buff=0.38, aligned_edge=LEFT)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.32,
                                                                                     aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 6.1))
        block.move_to([3.5, -0.55, 0]).align_to(np.array([0.3, 0, 0]), LEFT)
        # Donella Meadows: the episode's stylised silhouette (not a likeness), with her name
        dm = woman_cameo(0.62).move_to([1.15, 2.3, 0])
        name = VGroup(serif("Donella", 50, INK, bold=True), serif("Meadows", 50, INK, bold=True),
                      serif("environmental scientist · 1941–2001", 26, SEPIA, italic=True)).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)
        name.next_to(dm, RIGHT, buff=0.3)
        if name.get_right()[0] > 6.4:
            name.scale_to_fit_width(6.4 - name.get_left()[0]).next_to(dm, RIGHT, buff=0.3)
        self.add(block, dm, name)

def thumb_tcol(T):
    if T <= TARGET:
        return interpolate_color(ManimColor(BLUE_INK), ManimColor(SEPIA), float(np.clip((T - 22) / 16, 0, 1)))
    return interpolate_color(ManimColor(SEPIA), ManimColor(RED_INK), float(np.clip((T - 38) / 16, 0, 1)))


def thumb_title(lines, hook, subs, left=0.55, width=5.7, y=0.0):
    """Right-hand block in the channel style: big bold title lines, a hook, short italic lines."""
    title = VGroup(*lines).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    hook.next_to(title, DOWN, buff=0.32, aligned_edge=LEFT)
    sub = VGroup(*subs).arrange(DOWN, buff=0.09, aligned_edge=LEFT).next_to(hook, DOWN, buff=0.3, aligned_edge=LEFT)
    block = VGroup(title, hook, sub)
    block.scale_to_fit_width(min(block.width, width))
    block.move_to([3.5, y, 0]).align_to(np.array([left, 0, 0]), LEFT)
    return block


class ShowerDelayThumbA(Scene):
    """Concept A, 'Meadows' Shower': an engraved shower with a long pipe and a tap swinging between C and H;
    hot and cold bands travel down the water. Hook from the episode's shower model (58 C then 22 C).
    Still: manim -qh -s episodes/I057_shower_delay.py ShowerDelayThumbA"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        # temperature along the water: the impatient swing, as if frozen in the falling water
        def band(u):          # u = 0 at the showerhead .. 1 at the floor; water lower down left earlier
            return head_at(IMPATIENT, 21.0 - 13.0 * u)

        # showerhead, upper left, angled down-left
        hc = P(-4.2, 2.55)
        head = VGroup(
            Polygon(hc + P(-0.95, -0.05), hc + P(0.95, -0.05), hc + P(0.62, 0.42), hc + P(-0.62, 0.42),
                    fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=4),
            Line(hc + P(-0.95, -0.05), hc + P(0.95, -0.05), color=INK, stroke_width=7))
        for i in range(7):
            head.add(Dot(hc + P(-0.72 + i * 0.24, -0.13), radius=0.035, color=INK))
        arm = VGroup(Line(hc + P(0, 0.42), hc + P(0, 0.85), color=INK, stroke_width=14),
                     Line(hc + P(0, 0.85), P(-2.3, 3.4), color=INK, stroke_width=14))
        arm_in = VGroup(Line(hc + P(0, 0.42), hc + P(0, 0.85), color=PAPER, stroke_width=8),
                        Line(hc + P(0, 0.85), P(-2.3, 3.4), color=PAPER, stroke_width=8))
        # streams: short dashes coloured by the temperature they carry
        streams = VGroup()
        for i in range(7):
            x0 = hc[0] - 0.72 + i * 0.24
            top = P(x0, hc[1] - 0.2)
            bot = P(x0 + (i - 3) * 0.42 - 0.2, -3.05)
            n = 26
            for k in range(n):
                if k % 3 == 2:
                    continue
                u0, u1 = k / n, (k + 1) / n
                streams.add(Line(top + (bot - top) * u0, top + (bot - top) * u1,
                                 color=thumb_tcol(band((u0 + u1) / 2)), stroke_width=6))
        hot_t = serif("58 °C", 34, RED_INK, bold=True, italic=True).move_to(P(-2.15, 1.75))
        cold_t = serif("22 °C", 34, BLUE_INK, bold=True, italic=True).move_to(P(-2.2, -0.05))
        # the long pipe from the arm down to the tap, winding
        pts = [P(-2.3, 3.4), P(-1.2, 3.4), P(-1.2, 2.5), P(-0.55, 2.5), P(-0.55, 1.6), P(-1.2, 1.6), P(-1.2, 0.7),
               P(-0.55, 0.7), P(-0.55, -0.4), P(-0.9, -0.4), P(-0.9, -1.15)]
        pipe = VGroup(VMobject().set_points_as_corners(pts).set_stroke(INK, 14),
                      VMobject().set_points_as_corners(pts).set_stroke(PAPER, 8))
        path = VMobject().set_points_as_corners(pts)
        water = VGroup(*[Dot(path.point_from_proportion((k + 0.5) / 30), radius=0.045,
                             color=thumb_tcol(head_at(IMPATIENT, 21.0 + 3.0 * (1 - (k + 0.5) / 30))))
                         for k in range(30)])
        pipe_l = serif("3 seconds of water in the pipe", 20, SEPIA, italic=True).rotate(PI / 2) \
            .move_to(P(0.05, 1.5))
        # the tap: C and H beside the dial, faint earlier positions of the hand, a swing arrow on the face
        kc, kr = P(-0.9, -2.05), 0.85
        dial = VGroup(Circle(radius=kr + 0.1, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK, stroke_width=4),
                      Circle(radius=kr - 0.08, stroke_color=INK, stroke_width=1.2)).move_to(kc)
        c_l = serif("C", 46, BLUE_INK, bold=True).next_to(dial, LEFT, buff=0.18)
        h_l = serif("H", 46, RED_INK, bold=True).next_to(dial, RIGHT, buff=0.18)
        ghosts = VGroup()
        for a, op in ((-62, 0.22), (40, 0.28), (-35, 0.36)):
            ghosts.add(Line(kc, kc + rotate_vector(UP * 0.6, -a * DEGREES), color=INK, stroke_width=6,
                            stroke_opacity=op))
        hand = Line(kc, kc + rotate_vector(UP * 0.66, -70 * DEGREES), color=RED_INK, stroke_width=10)
        hub = Dot(kc, radius=0.1, color=INK)
        arc = CurvedDoubleArrow(kc + 0.5 * np.array([np.cos(25 * DEGREES), np.sin(25 * DEGREES), 0]),
                                kc + 0.5 * np.array([np.cos(155 * DEGREES), np.sin(155 * DEGREES), 0]),
                                angle=130 * DEGREES, color=RED_INK, stroke_width=5, tip_length=0.16)
        tips = VGroup()
        tap_l = serif("turned hard", 24, INK, italic=True).next_to(h_l, DOWN, buff=0.12).align_to(h_l, LEFT)
        self.add(streams, arm, arm_in, head, pipe, water, dial, ghosts, arc, tips, hand, hub, c_l, h_l,
                 hot_t, cold_t, pipe_l, tap_l)

        hook = VGroup(serif("58 °C", 60, RED_INK, bold=True), MathTex(r"\rightarrow", font_size=80, color=INK),
                      serif("22 °C", 60, BLUE_INK, bold=True)).arrange(RIGHT, buff=0.22)
        block = thumb_title(
            [serif("Meadows'", 92, INK, bold=True), serif("Shower", 92, RED_INK, bold=True)], hook,
            [serif("turn it faster, and it swings worse", 30, INK, italic=True),
             serif("the water you feel is three seconds old", 30, SEPIA, italic=True),
             serif("Donella Meadows, Thinking in Systems, 1993", 26, FADED, italic=True)],
            left=1.0, width=5.4, y=0.1)
        self.add(block)


class ShowerDelayShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I057_shower_delay.py ShowerDelayShort"""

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

        top = VGroup(serif("The Car Dealer", 26, RED_INK, bold=True), note("Donella Meadows, 1993", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        cx = Axes(x_range=[0, 100, 25], y_range=[0, 450, 100], x_length=3.6, y_length=2.2, tips=False,
                  axis_config={"color": INK, "stroke_width": 1.4, "include_ticks": False}).move_to(P(0.1, 0.3))
        yl = note("cars on the lot", 13, INK).next_to(cx, UP, buff=0.08).align_to(cx, LEFT)
        xl = note("100 days", 13, INK).next_to(cx, DOWN, buff=0.06).align_to(cx, RIGHT)
        src = note("our rerun of her model", 12).next_to(xl, LEFT, buff=0.3)

        def curve(arr, color, w=4):
            return VMobject().set_points_as_corners([cx.c2p(i, v) for i, v in enumerate(arr)]).set_stroke(color, w)

        c_b0 = curve(BASE[:27], SEPIA)
        line("In 1993, Donella Meadows described a car dealer who does everything sensibly, and still gets it "
             "wrong.", FadeIn(top), FadeIn(cx), FadeIn(yl), FadeIn(xl), FadeIn(src), run_time=1.0)
        self.play(Create(c_b0), run_time=max(1.0, rest()), rate_func=linear)
        self.vo_wait()
        rules = VGroup(note("10 days of cars on the lot", 15, INK), note("then sales rise 10%", 15, INK),
                       note("she orders a third of the gap", 15, INK), note("cars arrive 5 days later", 15, INK)) \
            .arrange(DOWN, buff=0.04).move_to(P(0, 2.18))
        line("She keeps ten days of cars on the lot. Then sales go up ten percent, for good. She orders a third of "
             "the gap each day, and the cars arrive five days later.", FadeIn(rules), run_time=1.0)
        self.vo_wait()
        c_base = VGroup(c_b0, curve(BASE[26:], SEPIA).shift(cx.c2p(26, 0) - cx.c2p(0, 0)))
        line("Her lot swings. Too few cars. Then too many.", Create(c_base[1]), run_time=max(2.4, rest()),
             rate_func=linear)
        self.vo_wait()
        c_fast = curve(FAST, RED_INK)
        ff = note("half the gap: faster", 17, RED_INK).move_to(P(0, 2.2))
        line("So she reacts faster, and orders half the gap.", c_base.animate.set_stroke(opacity=0.45),
             FadeOut(rules), run_time=0.6)
        self.vo_wait()
        line("It gets worse. Much worse.", Create(c_fast), FadeIn(ff), run_time=2.0, rate_func=linear)
        self.vo_wait()
        q = VGroup(serif("Why would acting faster", 22, INK), serif("make it worse?", 22, RED_INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.2))
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA), serif("Too Hot, Then Too Cold", 20, INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, 0.35))
        line("Why would acting faster make it worse? And what does it have to do with your shower? The full story "
             "is on the channel.", FadeOut(top[1]), FadeIn(q), FadeOut(ff), run_time=0.8)
        self.wait(max(0.3, rest() - 2.0))
        self.play(FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), FadeOut(full), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
