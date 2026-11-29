"""I048 Lorenz's Coffee Break, a Science Stories episode.

After J. Gleick, Chaos: Making a New Science (1987).
Script and sources: episodes/I048_script.md

Render:  manim -qh --frame_rate 30 episodes/I048_lorenz_coffee.py LorenzCoffeeBreak
Then:    scripts/finish_video.sh media/videos/I048_lorenz_coffee/1080p30/LorenzCoffeeBreak.mp4 out/I048_lorenz_coffee.mp4
Thumb:   manim -qh -s episodes/I048_lorenz_coffee.py Thumbnail
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

# ---------- the 1963 system, exact (Lorenz 1963, sigma = 10, r = 28, b = 8/3) ----------
SIG, R_, B_ = 10.0, 28.0, 8.0 / 3.0
DT = 0.005


def lorenz_f(s):
    x, y, z = s[..., 0], s[..., 1], s[..., 2]
    return np.stack([SIG * (y - x), x * (R_ - z) - y, x * y - B_ * z], -1)


def integrate(s, n, dt=DT):
    s = np.array(s, dtype=float)
    out = [s]
    for _ in range(n):
        k1 = lorenz_f(s)
        k2 = lorenz_f(s + dt / 2 * k1)
        k3 = lorenz_f(s + dt / 2 * k2)
        k4 = lorenz_f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(s)
    return np.array(out)


S0 = integrate([1.0, 1.0, 1.0], 4000)[-1]          # a state on the attractor (transient removed)
ORIG = integrate(S0, 5600)                         # "the first run", t = 0..28
I_RESTART = 1600                                   # restart at t = 8 from the rounded state
RERUN = integrate(np.round(ORIG[I_RESTART], 3), 5600 - I_RESTART)
GAP_RUN = np.linalg.norm(ORIG[I_RESTART:] - RERUN, axis=1)
T_SPLIT = (I_RESTART + np.argmax(GAP_RUN > 2.0)) * DT
assert 14 < T_SPLIT < 26, T_SPLIT                  # departs well after the restart, inside the chart

# two states 0.000127 apart in x, as in the rounding
PA = integrate(S0, 3200)
PB = integrate(S0 + np.array([0.000127, 0, 0]), 3200)
GAP = np.linalg.norm(PA - PB, axis=1)
TT = np.arange(len(GAP)) * DT
_m = (TT > 1) & (GAP < 1)
LYAP = np.polyfit(TT[_m], np.log(GAP[_m]), 1)[0]
assert 0.6 < LYAP < 1.1, LYAP                      # exponential growth, doubling every ~0.6-1.2 units
assert GAP[-1] > 5                                 # on different wings by the end
assert 3900 < 0.506127 / 0.000127 < 4100           # "about one part in four thousand"
ENS = integrate(S0[None, :] + np.random.default_rng(1992).normal(0, 0.05, (51, 3)), 2400)   # 51 copies


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


# projection of (x, z) onto the frame: the classic butterfly view
def proj(s, cx=0.0, cy=0.35, k=0.15, kz=0.105):
    s = np.atleast_2d(s)
    return np.stack([cx + k * s[:, 0], cy + kz * (s[:, 2] - 25.0), np.zeros(len(s))], -1)


def path_mob(pts, color=INK, width=2.0, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    if len(pts) >= 2:
        m.set_points_as_corners(pts)
    else:
        m.set_points_as_corners([pts[0], pts[0] + 1e-4 * RIGHT])
    return m


def cup(scale=1.0):
    body = Polygon(P(-0.45, 0.4), P(0.45, 0.4), P(0.35, -0.4), P(-0.35, -0.4), stroke_color=INK, stroke_width=3,
                   fill_color=PAPER_DARK, fill_opacity=1)
    handle = Arc(radius=0.2, start_angle=-PI / 2, angle=PI, color=INK, stroke_width=3).move_to(P(0.5, 0.05))
    saucer = Line(P(-0.65, -0.45), P(0.65, -0.45), color=INK, stroke_width=4)
    steam = VGroup(*[VMobject(stroke_color=FADED, stroke_width=2).set_points_smoothly(
        [P(dx, 0.5), P(dx + 0.08, 0.7), P(dx - 0.05, 0.9), P(dx + 0.05, 1.1)]) for dx in (-0.18, 0.05, 0.25)])
    return VGroup(body, handle, saucer, steam).scale(scale)


def butterfly(scale=1.0, color=INK):
    w = VGroup()
    for sx in (-1, 1):
        w.add(Ellipse(width=0.9, height=0.65, fill_color=color, fill_opacity=0.85, stroke_width=0)
              .rotate(sx * 25 * DEGREES).move_to(P(sx * 0.42, 0.22)))
        w.add(Ellipse(width=0.6, height=0.45, fill_color=color, fill_opacity=0.65, stroke_width=0)
              .rotate(-sx * 30 * DEGREES).move_to(P(sx * 0.3, -0.25)))
    body = Ellipse(width=0.12, height=0.85, fill_color=INK, fill_opacity=1, stroke_width=0)
    ant = VGroup(Line(P(0, 0.4), P(-0.15, 0.7), color=INK, stroke_width=2),
                 Line(P(0, 0.4), P(0.15, 0.7), color=INK, stroke_width=2))
    return VGroup(w, body, ant).scale(scale)


def no_moustache_cameo(scale):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)      # stylised, clean-shaven
    return c


class LorenzCoffeeBreak(NarratedScene):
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

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Lorenz's Coffee Break", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how a rounded number broke the dream of perfect forecasts", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after J. Gleick, Chaos: Making a New Science (1987)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Lorenz's coffee break.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Lorenz at MIT =================
        place = spaced("M.I.T. · winter 1961", 18, SEPIA).move_to(P(0, 3.05))
        lz = no_moustache_cameo(0.85).move_to(P(-4.0, 0.7))
        lz_l = VGroup(serif("Edward Lorenz", 24, INK), note("meteorologist, 1917–2008", 15)) \
            .arrange(DOWN, buff=0.05).next_to(lz, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(lz_l, DOWN, buff=0.08)
        line("Winter, 1961. Edward Lorenz, a meteorologist at M.I.T., is running a weather model on a computer.",
             FadeIn(place), FadeIn(lz), FadeIn(lz_l), FadeIn(sil_n), run_time=1.2)
        self.vo_wait()

        # the computer and its printout
        cab = RoundedRectangle(corner_radius=0.08, width=2.6, height=1.9, stroke_color=INK, stroke_width=2.5,
                               fill_color=PAPER_DARK, fill_opacity=1).move_to(P(0.3, 1.0))
        dial = VGroup(*[Circle(0.1, color=INK, stroke_width=2).move_to(cab.get_center() + P(-0.8 + 0.4 * i, 0.45))
                        for i in range(5)])
        slot = Rectangle(width=1.8, height=0.08, color=INK, fill_color=INK, fill_opacity=1) \
            .move_to(cab.get_bottom() + UP * 0.3)
        cab_l = VGroup(serif("Royal McBee LGP-30", 18, INK), note("slow by today's standards", 14)) \
            .arrange(DOWN, buff=0.04).next_to(cab, UP, buff=0.12)
        twelve = ink_card(VGroup(serif("12 numbers", 22, INK), note("the whole weather of the model,", 14),
                                 note("stepped forward by equations", 14)).arrange(DOWN, buff=0.05), pad=0.16) \
            .move_to(P(4.2, 1.1))
        line("The machine is a Royal McBee, slow by today's standards. His weather is just twelve numbers, stepped "
             "forward by a set of equations.", FadeIn(cab), FadeIn(dial), FadeIn(slot), FadeIn(cab_l), run_time=1.0)
        self.play(FadeIn(twelve, shift=LEFT * 0.1), run_time=0.8)
        self.vo_wait()

        rng = np.random.default_rng(61)
        paper_strip = Rectangle(width=4.2, height=1.9, stroke_color=INK, stroke_width=1.5, fill_color=PAPER,
                                fill_opacity=1).move_to(P(1.6, -1.45))
        rows = VGroup()
        for i in range(6):
            vals = "  ".join(f"{v:+.3f}" for v in rng.normal(0, 0.4, 4))
            rows.add(serif(vals, 15, INK))
        rows.arrange(DOWN, buff=0.1).move_to(paper_strip)
        strip_n = note("printout (numbers illustrative)", 12).next_to(paper_strip, RIGHT, buff=0.15) \
            .align_to(paper_strip, DOWN)
        line("Line after line, the computer prints the numbers out, and the weather rises and falls.",
             FadeIn(paper_strip), FadeIn(strip_n), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rows], lag_ratio=0.4), run_time=3.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(place, lz, lz_l, sil_n, cab, dial, slot, cab_l, twelve, paper_strip, rows,
                                          strip_n)), run_time=0.7)

        # ================= the rerun =================
        ax = Axes(x_range=[0, 28, 4], y_range=[-20, 20, 10], x_length=11.0, y_length=4.2, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(0.2, 0.55))
        ax_x = note("time in the model →", 15, INK).next_to(ax, DOWN, buff=0.1).align_to(ax, RIGHT)
        ax_y = note("one weather number", 15, INK).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12)
        ill = note("illustration: one variable of Lorenz's later three-variable system, not his 1961 model", 13) \
            .next_to(ax, UP, buff=0.12)
        tgrid = np.arange(len(ORIG)) * DT

        def run_pts(arr, i0):
            return [ax.c2p(tgrid[i0 + j], arr[j, 0]) for j in range(0, len(arr), 4)]

        orig_all = run_pts(ORIG, 0)
        first = path_mob(orig_all, INK, 2.5)
        first_l = note("first run", 15, INK).next_to(ax.c2p(1.0, 18), RIGHT, buff=0.05)
        line("One day he wants to see a run again, for longer. To save time, he starts it from the middle, typing "
             "in numbers from the printout.", FadeIn(ax), FadeIn(ax_x), FadeIn(ax_y), FadeIn(ill), run_time=0.8)
        self.play(Create(first), FadeIn(first_l), run_time=2.4)
        mark = DashedLine(ax.c2p(8, -20), ax.c2p(8, 20), color=RED_INK, stroke_width=2)
        mark_l = note("restart here", 15, RED_INK).next_to(ax.c2p(8, -20), UP, buff=0.05).shift(RIGHT * 0.75)
        self.play(Create(mark), FadeIn(mark_l), run_time=0.8)
        self.vo_wait()

        cp = cup(0.9).move_to(P(4.6, 2.1))
        cp_bg = BackgroundRectangle(cp, color=PAPER, fill_opacity=0.9, buff=0.15)
        line("Then he walks down the hall for a cup of coffee.", FadeIn(cp_bg), FadeIn(cp, shift=UP * 0.1),
             run_time=0.8)
        self.vo_wait()
        hour = note("about an hour later", 18, RED_INK).next_to(cp, DOWN, buff=0.1)
        hour_bg = BackgroundRectangle(hour, color=PAPER, fill_opacity=0.9, buff=0.05)
        line("About an hour later he comes back, and finds a different forecast.", FadeIn(hour_bg), FadeIn(hour),
             run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(cp, cp_bg, hour, hour_bg)), first.animate.set_stroke(opacity=0.55), run_time=0.5)

        second = path_mob(run_pts(RERUN, I_RESTART), RED_INK, 3.0)
        second_l = note("rerun from the printout", 15, RED_INK).next_to(ax.c2p(16, 18), RIGHT, buff=0.05)
        line("The new run starts on top of the old one. Then it drifts. Within a few simulated months, all "
             "resemblance is gone.", FadeIn(second_l), run_time=0.6)
        self.play(Create(second), run_time=5.0, rate_func=linear)
        split = Arrow(ax.c2p(T_SPLIT, -19), ax.c2p(T_SPLIT, -12), buff=0, color=RED_INK, stroke_width=3,
                      max_tip_length_to_length_ratio=0.25)
        split_l = note("the runs part", 14, RED_INK).next_to(split, RIGHT, buff=0.08)
        split_bg = BackgroundRectangle(split_l, color=PAPER, fill_opacity=0.92, buff=0.05)
        self.play(GrowArrow(split), FadeIn(split_bg), FadeIn(split_l), run_time=0.6)
        self.vo_wait()

        # ================= the obvious answer =================
        tube = VGroup(RoundedRectangle(corner_radius=0.3, width=0.7, height=1.3, color=INK, stroke_width=3,
                                       fill_color=PAPER, fill_opacity=1),
                      Line(P(-0.15, -0.3), P(-0.15, 0.3), color=SEPIA), Line(P(0.15, -0.3), P(0.15, 0.3), color=SEPIA),
                      Rectangle(width=0.8, height=0.3, color=INK, fill_color=INK, fill_opacity=1)
                      .move_to(P(0, -0.8))).move_to(P(-4.2, 1.6))
        tube_bg = BackgroundRectangle(tube, color=PAPER, fill_opacity=0.95, buff=0.35)
        tube_l = note("a bad vacuum tube?", 18, INK).next_to(tube, RIGHT, buff=0.2)
        tube_lbg = BackgroundRectangle(tube_l, color=PAPER, fill_opacity=0.95, buff=0.05)
        line("The obvious answer: the machine is faulty. Lorenz at first suspected a bad vacuum tube.",
             FadeIn(tube_bg), FadeIn(tube), FadeIn(tube_lbg), FadeIn(tube_l), run_time=0.8)
        self.vo_wait()
        cross = VGroup(Line(P(-0.5, -0.7), P(0.5, 0.7)), Line(P(-0.5, 0.7), P(0.5, -0.7))) \
            .set_stroke(RED_INK, 6).move_to(tube)
        line("But nothing had failed. The difference was in the numbers he typed.", Create(cross), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(ax, ax_x, ax_y, ill, first, first_l, mark, mark_l, second, second_l, split,
                                          split_l, split_bg, tube_bg, tube, tube_lbg, tube_l, cross)), run_time=0.7)

        # ================= six decimals and three =================
        mem_h = spaced("in memory", 16, SEPIA)
        mem = serif("0.506127", 64, INK)
        prt_h = spaced("on the printout", 16, SEPIA)
        prt = serif("0.506", 64, RED_INK)
        memg = VGroup(mem_h, mem).arrange(DOWN, buff=0.2).move_to(P(-3.0, 1.2))
        prtg = VGroup(prt_h, prt).arrange(DOWN, buff=0.2).move_to(P(3.0, 1.2))
        prt.align_to(mem, DOWN)
        lost = serif("127", 64, FADED).next_to(prt, RIGHT, buff=0.04).align_to(prt, DOWN)
        line("The memory kept six decimal places: zero point five oh six one two seven. The printout showed three: "
             "zero point five oh six.", FadeIn(memg), run_time=0.8)
        self.play(FadeIn(prtg), FadeIn(lost), run_time=0.8)
        self.play(lost.animate.set_opacity(0.15).shift(DOWN * 0.4), run_time=1.2)
        self.vo_wait()
        diff = ink_card(VGroup(MathTex(r"0.000127 \;\approx\; \tfrac{1}{4000}\ \text{of the value}", color=INK,
                                       font_size=40)), pad=0.2).move_to(P(0, -0.9))
        grow = note("small enough to ignore, he would have thought — but it grew", 17, RED_INK) \
            .next_to(diff, DOWN, buff=0.25)
        line("He had changed one number by about one part in four thousand. And that tiny change had grown until "
             "it was as big as the weather itself.", FadeIn(diff, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(memg, prtg, lost, diff)), run_time=0.6)
        _ = grow  # (kept out of the picture: not sourced as his thought)

        # ================= the 1963 system =================
        paper_card = VGroup(serif("Deterministic Nonperiodic Flow", 24, INK),
                            note("E. N. Lorenz, Journal of the Atmospheric Sciences, vol. 20, 1963", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.85))
        eqs = MathTex(r"\dot X &= \sigma\,(Y - X)\\ \dot Y &= rX - Y - XZ\\ \dot Z &= XY - bZ", color=INK,
                      font_size=42)
        pars = MathTex(r"\sigma = 10,\quad r = 28,\quad b = \tfrac{8}{3}", color=RED_INK, font_size=34)
        eqc = ink_card(VGroup(eqs, pars).arrange(DOWN, buff=0.25), pad=0.25).move_to(P(-3.6, 0.2))
        src = note("simplified from B. Saltzman's 1962 convection model", 14).next_to(eqc, DOWN, buff=0.15)
        # convection rolls picture
        box = Rectangle(width=4.4, height=2.2, color=INK, stroke_width=2.5).move_to(P(3.3, 0.6))
        hot = Rectangle(width=4.4, height=0.18, stroke_width=0, fill_color=RED_INK, fill_opacity=0.8) \
            .next_to(box, DOWN, buff=0)
        cold = Rectangle(width=4.4, height=0.18, stroke_width=0, fill_color=BLUE_INK, fill_opacity=0.8) \
            .next_to(box, UP, buff=0)
        rolls = VGroup(*[ArcBetweenPoints(box.get_center() + P(-1.1 + 2.2 * i, 0) + P(0.6 * sgn, -0.6),
                                          box.get_center() + P(-1.1 + 2.2 * i, 0) + P(0.6 * sgn, 0.6),
                                          angle=-sgn * 1.4 * PI / 1.2, color=SEPIA, stroke_width=4)
                         .add_tip(tip_length=0.18)
                         for i, sgn in ((0, 1), (1, -1))])
        hot_l = note("heated from below", 14, RED_INK).next_to(hot, DOWN, buff=0.06)
        line("In 1963 he published a smaller system, just three numbers, simplified from Barry Saltzman's model of a "
             "fluid heated from below.", FadeIn(paper_card), FadeIn(eqc), FadeIn(src), run_time=1.0)
        self.play(FadeIn(box), FadeIn(hot), FadeIn(cold), FadeIn(hot_l), Create(rolls), run_time=1.4)
        self.vo_wait()
        key = VGroup(MathTex(r"X", color=RED_INK, font_size=34), note("how fast the fluid rolls", 16, INK),
                     MathTex(r"Y,\ Z", color=RED_INK, font_size=34), note("how its temperature is spread", 16, INK)) \
            .arrange_in_grid(2, 2, buff=(0.25, 0.12), col_alignments="rl").next_to(box, DOWN, buff=0.55)
        line("X measures how fast the fluid rolls. Y and Z measure how its temperature is spread out.",
             FadeIn(key), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(paper_card, eqc, src, box, hot, cold, rolls, hot_l, key)), run_time=0.7)

        # ================= the attractor =================
        axes_n = VGroup(note("X →", 15, INK).move_to(P(3.6, -2.75)), note("Z ↑", 15, INK).move_to(P(-3.6, 2.9)))
        plane_n = note("one state = one point; plotted X across, Z up", 14).move_to(P(0, 3.25))
        k1 = ValueTracker(1)
        one_pts = proj(ORIG[:4800])
        trail = always_redraw(lambda: path_mob(one_pts[:max(2, int(k1.get_value()))], INK, 1.6))
        head = always_redraw(lambda: Dot(one_pts[max(1, int(k1.get_value())) - 1], radius=0.07, color=RED_INK))
        line("Follow one state, and it loops around two wings, never settling and never repeating exactly.",
             FadeIn(axes_n), FadeIn(plane_n), FadeIn(trail), FadeIn(head), run_time=0.6)
        self.play(k1.animate.set_value(len(one_pts)), run_time=7.0, rate_func=linear)
        self.vo_wait()
        trail.clear_updaters()
        head.clear_updaters()
        self.play(trail.animate.set_stroke(opacity=0.25), FadeOut(head), run_time=0.6)

        # two states
        k2 = ValueTracker(1)
        pa, pb = proj(PA), proj(PB)
        tail_n = 220

        def seg(pts, color):
            return always_redraw(lambda: path_mob(pts[max(0, int(k2.get_value()) - tail_n):max(2, int(k2.get_value()))],
                                                  color, 3.0))

        ta, tb = seg(pa, INK), seg(pb, RED_INK)
        da = always_redraw(lambda: Dot(pa[int(k2.get_value()) - 1], radius=0.08, color=INK))
        db = always_redraw(lambda: Dot(pb[int(k2.get_value()) - 1], radius=0.08, color=RED_INK))
        lab = VGroup(VGroup(Dot(radius=0.07, color=INK), note("X = 13.794281", 14, INK)).arrange(RIGHT, buff=0.1),
                     VGroup(Dot(radius=0.07, color=RED_INK), note("X = 13.794408", 14, RED_INK)).arrange(RIGHT,
                                                                                                          buff=0.1)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(P(-4.9, 2.6))
        lab_n = note("same Y and Z", 13).next_to(lab, DOWN, buff=0.06)
        line("Now start two states that differ only in the fourth decimal place, just like Lorenz's rounding.",
             FadeIn(lab), FadeIn(lab_n), FadeIn(ta), FadeIn(tb), FadeIn(da), FadeIn(db), run_time=0.8)
        self.vo_wait()

        # gap chart, log scale
        gax = Axes(x_range=[0, 16, 4], y_range=[0, 6, 2], x_length=3.2, y_length=1.9, tips=False,
                   axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": False}).move_to(P(4.75, -1.05))
        gbg = BackgroundRectangle(gax, color=PAPER, fill_opacity=0.92, buff=0.3)
        g_t = note("gap between them (log scale)", 13, INK).next_to(gax, UP, buff=0.08)
        g_ticks = VGroup(*[note(t, 11).next_to(gax.c2p(0, v), LEFT, buff=0.06)
                           for t, v in (("0.0001", 0), ("0.01", 2), ("1", 4), ("100", 6))])
        gcurve = always_redraw(lambda: path_mob(
            [gax.c2p(TT[i], 4 + np.log10(max(GAP[i], 1e-4))) for i in range(0, max(2, int(k2.get_value())), 8)],
            RED_INK, 2.5))
        line("For a while they travel together. Then the gap grows, roughly doubling again and again, until they "
             "are on different wings.", FadeIn(gbg), FadeIn(gax), FadeIn(g_t), FadeIn(g_ticks), FadeIn(gcurve),
             run_time=0.6)
        self.play(k2.animate.set_value(len(PA)), run_time=10.0, rate_func=linear)
        self.vo_wait()
        for m in (ta, tb, da, db, gcurve):
            m.clear_updaters()
        rule = ink_card(VGroup(serif("exact rules, no randomness", 22, INK),
                               note("yet a tiny error grows exponentially", 16, RED_INK)).arrange(DOWN, buff=0.06),
                        pad=0.18).move_to(P(-4.4, -1.9))
        line("Each step follows exact rules. There is no randomness at all. Yet tiny errors grow, so the far future "
             "cannot be forecast.", FadeIn(rule, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        name = serif("sensitive dependence on initial conditions", 30, RED_INK).move_to(P(0, 3.25))
        name_bg = BackgroundRectangle(name, color=PAPER, fill_opacity=0.95, buff=0.1)
        line("This is sensitive dependence on initial conditions.", FadeOut(plane_n), FadeIn(name_bg), Write(name),
             run_time=1.2)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(axes_n, trail, ta, tb, da, db, lab, lab_n, gbg, gax, g_t, g_ticks, gcurve,
                                          rule, name, name_bg)), run_time=0.7)

        # ================= the paper, the butterfly =================
        q = ink_card(VGroup(note("Lorenz, 1963:", 16, SEPIA),
                            serif("“… precise very-long-range forecasting", 26, INK),
                            serif("would seem to be nonexistent.”", 26, INK),
                            note("(because weather observations are never complete or exact)", 15))
                     .arrange(DOWN, buff=0.08), pad=0.3).move_to(P(0, 1.3))
        line("In his 1963 paper, Lorenz concluded that, because observations are never perfect, precise very "
             "long-range forecasting would seem to be nonexistent.", FadeIn(q, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        bars = VGroup(*[Rectangle(width=0.5, height=0.35, stroke_width=0, fill_color=SEPIA, fill_opacity=0.9)
                        for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(P(-1.2, -1.5))
        cites = VGroup(serif("3", 48, RED_INK), note("citations outside meteorology", 16, INK),
                       note("in the paper's first ten years", 16, INK)).arrange(DOWN, buff=0.04) \
            .next_to(bars, RIGHT, buff=0.6)
        line("The paper was ignored at first. In its first ten years, it was cited only three times outside "
             "meteorology.", LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), FadeIn(cites),
             run_time=1.2)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(q, bars, cites)), run_time=0.6)

        talk = ink_card(VGroup(note("AAAS meeting, Washington, 29 December 1972", 15, SEPIA),
                               serif("Predictability: Does the Flap of a Butterfly's Wings", 24, INK),
                               serif("in Brazil Set Off a Tornado in Texas?", 24, INK),
                               note("title suggested by meteorologist Philip Merilees", 15))
                        .arrange(DOWN, buff=0.08), pad=0.28).move_to(P(0, 1.9))
        bf = butterfly(1.1, SEPIA).move_to(P(0, -0.7))
        line("In 1972, a talk he gave carried a title suggested by Philip Merilees: does the flap of a butterfly's "
             "wings in Brazil set off a tornado in Texas?", FadeIn(talk, shift=UP * 0.1), run_time=1.0)
        self.play(FadeIn(bf, scale=0.6), run_time=1.0)
        self.play(bf.animate.stretch(0.4, 0), run_time=0.35, rate_func=there_and_back)
        self.play(bf.animate.stretch(0.4, 0), run_time=0.35, rate_func=there_and_back)
        self.vo_wait()
        gull = VMobject(stroke_color=INK, stroke_width=5).set_points_smoothly(
            [P(-0.8, 0.1), P(-0.4, 0.35), P(0, 0.0), P(0.4, 0.35), P(0.8, 0.1)]).move_to(P(-3.4, -0.7))
        gull_l = note("earlier: a seagull", 15).next_to(gull, DOWN, buff=0.15)
        line("Earlier, Lorenz had used a seagull. The butterfly stuck.", FadeIn(gull), FadeIn(gull_l), run_time=0.8)
        self.play(Indicate(bf, color=RED_INK, scale_factor=1.15), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(talk, bf, gull, gull_l)), run_time=0.6)

        # ================= forecasts today =================
        days = NumberLine(x_range=[0, 28, 7], length=10.0, color=INK, include_numbers=False).move_to(P(0, 0.6))
        dl = VGroup(*[note(f"{d} days", 14, INK).next_to(days.n2p(d), DOWN, buff=0.12) for d in (0, 7, 14, 21, 28)])
        band = Rectangle(width=days.n2p(21)[0] - days.n2p(14)[0], height=0.3, stroke_width=0, fill_color=RED_INK,
                         fill_opacity=0.3).move_to((days.n2p(14) + days.n2p(21)) / 2 + UP * 0.17)
        band_l = note("Lorenz's estimated limit: about two weeks, perhaps three", 16, RED_INK) \
            .next_to(band, UP, buff=0.12)
        line("Lorenz went on to estimate a limit for detailed weather forecasts: around two weeks, perhaps three.",
             Create(days), FadeIn(dl), run_time=0.8)
        self.play(FadeIn(band), FadeIn(band_l), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(days, dl, band, band_l)), run_time=0.5)

        k3 = ValueTracker(1)
        ens_p = [proj(ENS[:, j, :], cy=-0.15, k=0.12, kz=0.085) for j in range(51)]
        ghost = path_mob(proj(ORIG[:4800], cy=-0.15, k=0.12, kz=0.085), FADED, 1.0, 0.3)
        dots = always_redraw(lambda: VGroup(*[Dot(ens_p[j][int(k3.get_value()) - 1], radius=0.045,
                                                  color=RED_INK if j else INK, fill_opacity=0.85)
                                              for j in range(51)]))
        ens_t = VGroup(serif("ensemble forecasting", 26, INK),
                       note("ECMWF since 1992 · 51 forecasts in 2017, 50 of them slightly perturbed", 15)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        ens_n = note("illustration: 51 copies of the three-variable system", 13).move_to(P(4.6, -2.65))
        line("So forecasters changed their question. Since 1992, the European weather centre has run ensembles: "
             "many forecasts, each started slightly differently. In 2017 it ran fifty-one.", FadeIn(ens_t),
             FadeIn(ghost), FadeIn(dots), FadeIn(ens_n), run_time=0.8)
        self.play(k3.animate.set_value(700), run_time=4.0, rate_func=linear)
        self.vo_wait()
        agree = note("together: confident", 16, INK).move_to(P(-4.9, 1.6))
        spread = note("spread: uncertain", 16, RED_INK).move_to(P(4.9, 1.6))
        line("When the forecasts agree, confidence is high. When they spread apart, the future is uncertain.",
             FadeIn(agree), run_time=0.6)
        self.play(k3.animate.set_value(2400), FadeIn(spread), run_time=5.0, rate_func=linear)
        self.vo_wait()
        dots.clear_updaters()
        self.play(clear(), FadeOut(VGroup(ghost, dots, ens_t, ens_n, agree, spread)), run_time=0.7)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code_lines = [
            "s, r, b = 10, 28, 8/3",
            "x, y, z = 1.0, 1.0, 1.0",
            "dt = 0.001",
            "for step in range(40000):",
            "    dx = s * (y - x)",
            "    dy = x * (r - z) - y",
            "    dz = x * y - b * z",
            "    x, y, z = x + dx*dt, y + dy*dt, z + dz*dt",
            "    # save x and z, then plot them",
        ]
        code = VGroup(*[Text(c.strip(), font="DejaVu Sans Mono", font_size=17,
                             color=INK if not c.strip().startswith("#") else FADED) for c in code_lines]) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        cw = Text("x" * 20, font="DejaVu Sans Mono", font_size=17).width / 20
        for c, m in zip(code_lines, code):          # Pango drops leading spaces, so indent by hand
            m.shift(RIGHT * cw * (len(c) - len(c.lstrip(" "))))
        code_c = ink_card(code, pad=0.25).move_to(P(-3.0, 0.2))
        code_n = note("Python · simple Euler steps", 13).next_to(code_c, DOWN, buff=0.1)
        line("Try it yourself. Write the three equations in Python, with sigma ten, r twenty-eight and b "
             "eight-thirds.", FadeIn(tiy), FadeIn(code_c, shift=UP * 0.1), FadeIn(code_n), run_time=1.0)
        self.vo_wait()
        k4 = ValueTracker(2)
        bf_pts = proj(ORIG[:4800], cx=3.5, cy=0.3, k=0.085, kz=0.075)
        draw = always_redraw(lambda: path_mob(bf_pts[:int(k4.get_value())], INK, 1.4))
        line("Step them forward in tiny time steps, and plot x against z. The butterfly will draw itself.",
             FadeIn(draw), run_time=0.4)
        self.play(k4.animate.set_value(len(bf_pts)), run_time=4.5, rate_func=linear)
        self.vo_wait()
        draw.clear_updaters()
        tw = ink_card(VGroup(serif("run 2:  x = 1.000001", 20, RED_INK),
                             note("plot the distance between the runs", 15, INK),
                             note("when does it reach the size of the butterfly?", 15, INK)).arrange(DOWN, buff=0.06),
                      pad=0.18).move_to(P(3.5, -2.0))
        line("Then run it again with x changed by one part in a million, and plot the distance between the two "
             "runs. When do they part?", FadeIn(tw, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, code_c, code_n, draw, tw)), run_time=0.7)

        # ================= close =================
        cp2 = cup(0.8).move_to(P(-1.2, 1.3))
        r2 = serif("0.506", 44, RED_INK).next_to(cp2, RIGHT, buff=0.6)
        last = serif("A rounded number, a cup of coffee, and the discovery", 28, INK)
        last2 = serif("that exact rules do not mean a predictable future.", 28, INK)
        lastg = VGroup(last, last2).arrange(DOWN, buff=0.12).move_to(P(0, -0.6))
        line("A rounded number, a cup of coffee, and the discovery that exact rules do not mean a predictable "
             "future.", FadeIn(cp2), FadeIn(r2), FadeIn(lastg), run_time=1.2)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(cp2, r2, lastg)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after J. Gleick, Chaos: Making a New Science (1987) · sources in the episode notes",
                          17),
                     note("facts checked against APS News, MIT Technology Review, Science News, Britannica, "
                          "Lorenz (1963) and ECMWF", 17),
                     note("silhouette stylised · trajectories computed from Lorenz's 1963 equations · "
                          "printout and ensemble are illustrations · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class Thumbnail(Scene):
    """Still for the thumbnail: manim -qh -s episodes/I048_lorenz_coffee.py Thumbnail"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        pa = proj(PA, cx=-3.3, cy=0.0, k=0.15, kz=0.11)
        pb = proj(PB, cx=-3.3, cy=0.0, k=0.15, kz=0.11)
        ghost = path_mob(proj(ORIG[:4800], cx=-3.3, cy=0.0, k=0.15, kz=0.11), FADED, 1.2, 0.45)
        a = path_mob(pa[1800:], INK, 4)
        b = path_mob(pb[1800:], RED_INK, 4)
        t1 = serif("Lorenz's", 80, INK, bold=True)
        t2 = serif("Coffee", 80, INK, bold=True)
        t3 = serif("Break", 80, RED_INK, bold=True)
        t4 = VGroup(serif("0.506127", 34, INK), serif("→ 0.506", 34, RED_INK)).arrange(RIGHT, buff=0.25)
        t5 = serif("M.I.T., 1961", 28, INK, italic=True)
        txt = VGroup(t1, t2, t3, t4, t5).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        if txt.width > 6.0:
            txt.scale_to_fit_width(6.0)
        txt.move_to(P(3.5, -0.1))
        self.add(ghost, a, b, txt)
