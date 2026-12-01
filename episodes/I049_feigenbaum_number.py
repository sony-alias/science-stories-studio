"""I049 Feigenbaum's Number, a Science Stories episode.

After J. Gleick, Chaos: Making a New Science (1987).
Script and sources: episodes/I049_script.md

Render:  manim -qh --frame_rate 30 episodes/I049_feigenbaum_number.py FeigenbaumNumber
Then:    scripts/finish_video.sh media/videos/I049_feigenbaum_number/1080p30/FeigenbaumNumber.mp4 out/I049_feigenbaum_number.mp4
Thumb:   manim -qh -s episodes/I049_feigenbaum_number.py Thumbnail
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I049_feigenbaum_number.py FeigenbaumShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers
from scipy.optimize import fsolve  # noqa: E402

PRONOUNCE.update({
    "Feigenbaum's": "fˈaɪɡənbˌaʊmz",
    "Feigenbaum": "fˈaɪɡənbˌaʊm",
    "Libchaber": "lˌiːbʃɑːbˈɛɹ",
})


# ---------- exact computations (asserted, so the video cannot disagree with the maths) ----------
def logistic(x, r):
    return r * x * (1 - x)


def d_logistic(x, r):
    return r * (1 - 2 * x)


def sine_map(x, r):
    return r * np.sin(np.pi * x)


def d_sine_map(x, r):
    return r * np.pi * np.cos(np.pi * x)


def _cond(v, p, f, df):
    x, r = v
    y, d = x, 1.0
    for _ in range(p):
        d *= df(y, r)
        y = f(y, r)
    return [y - x, d + 1.0]          # a period-p point whose multiplier is -1: the doubling


def _settle(f, r, x=0.3, n=20000):
    for _ in range(n):
        x = f(x, r)
    return x


def doublings(f, df, guesses):
    out = []
    for n, rg in enumerate(guesses):
        sol = fsolve(_cond, [_settle(f, rg - 1e-5), rg], args=(2 ** n, f, df), xtol=1e-13)
        out.append(sol[1])
    return np.array(out)


RL = doublings(logistic, d_logistic, [3.0, 3.449490, 3.544090, 3.564407, 3.568759, 3.569692])
RS = doublings(sine_map, d_sine_map, [0.7199, 0.8332, 0.8586, 0.8640, 0.8652, 0.86545])
GL = np.diff(RL)
GS = np.diff(RS)
QL = GL[:-1] / GL[1:]
QS = GS[:-1] / GS[1:]
assert np.allclose(RL, [3.0, 3.449490, 3.544090, 3.564407, 3.568759, 3.569692], atol=2e-6), RL
assert np.allclose(QL[:4], [4.751, 4.656, 4.668, 4.669], atol=1e-3), QL
assert abs(QS[-1] - 4.669) < 0.005 and abs(QS[0] - 4.47) < 0.01, QS
assert np.all(np.diff(RS) > 0) and np.all(np.diff(QS) > 0)
DELTA = 4.669201609
R_PRED = RL[2] + GL[1] / DELTA                      # predict the next doubling from the two before
assert abs(R_PRED - RL[3]) < 0.0005, (R_PRED, RL[3])


def sheet(r, n=200):
    x, xs = 0.5, [0.5]
    for _ in range(n - 1):
        x = r * x * (1 - x)
        xs.append(x)
    return xs


SHEET = {r: sheet(r) for r in (2.8, 3.2, 3.5, 3.56, 3.9)}
for r, k in ((2.8, 1), (3.2, 2), (3.5, 4), (3.56, 8)):
    assert len(set(round(v, 4) for v in SHEET[r][-32:])) == k, r
assert len(set(round(v, 4) for v in SHEET[3.9][-32:])) == 32


def bif_array(f, r0, r1, x0, x1, W=1100, H=520, n_keep=260, n_skip=700, color=INK, flip=False):
    """Bifurcation diagram as an RGBA image (ink on transparent)."""
    rs = np.linspace(r0, r1, W)
    x = np.full(W, 0.5) + 1e-3
    for _ in range(n_skip):
        x = f(x, rs)
    img = np.zeros((H, W), dtype=float)
    cols = np.arange(W)
    for _ in range(n_keep):
        x = f(x, rs)
        row = ((x - x0) / (x1 - x0) * (H - 1)).round().astype(int)
        ok = (row >= 0) & (row < H)
        img[row[ok], cols[ok]] += 1
    a = np.clip(img / 3.0, 0, 1) ** 0.6
    if not flip:
        a = a[::-1]
    c = np.array(ManimColor(color).to_rgb()) * 255
    out = np.zeros((H, W, 4), dtype=np.uint8)
    out[..., :3] = c
    out[..., 3] = (a * 235).astype(np.uint8)
    return out, rs


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def calculator(scale=1.0):
    body = RoundedRectangle(corner_radius=0.18, width=1.7, height=3.0, stroke_color=INK, stroke_width=3,
                            fill_color=PAPER_DARK, fill_opacity=1)
    screen = Rectangle(width=1.36, height=0.5, stroke_color=INK, stroke_width=2, fill_color=INK, fill_opacity=0.92) \
        .move_to(body.get_top() + DOWN * 0.45)
    keys = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.26, height=0.18, stroke_color=INK, stroke_width=1.5,
                                     fill_color=PAPER, fill_opacity=1)
                    .move_to(body.get_center() + P(-0.48 + 0.32 * (i % 4), 0.45 - 0.3 * (i // 4)))
                    for i in range(20)])
    card = Rectangle(width=1.2, height=0.06, color=INK, fill_color=INK, fill_opacity=1) \
        .move_to(body.get_top() + DOWN * 0.85)
    return VGroup(body, screen, keys, card).scale(scale)


def screen_text(calc, txt):
    return Text(txt, font="DejaVu Sans Mono", font_size=int(18 * calc.height / 3.0), color="#e2603f") \
        .move_to(calc[1]).align_to(calc[1], RIGHT).shift(LEFT * 0.08 * calc.height / 3.0)


def no_moustache_cameo(scale):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)      # stylised, clean-shaven
    return c


class FeigenbaumNumber(NarratedScene):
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
        title = serif("Feigenbaum's Number", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("a slow calculator and the timetable of chaos", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after J. Gleick, Chaos: Making a New Science (1987)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Feigenbaum's number.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Los Alamos, 1975 =================
        place = spaced("Los Alamos · August 1975", 18, SEPIA).move_to(P(0, 3.05))
        fg = no_moustache_cameo(0.85).move_to(P(-4.0, 0.75))
        fg_l = VGroup(serif("Mitchell Feigenbaum", 24, INK), note("physicist, 1944–2019", 15)) \
            .arrange(DOWN, buff=0.05).next_to(fg, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(fg_l, DOWN, buff=0.08)
        calc = calculator(1.0).move_to(P(3.9, 0.55))
        calc_l = VGroup(serif("HP-65", 20, INK), note("programmable pocket calculator", 14)) \
            .arrange(DOWN, buff=0.04).next_to(calc, DOWN, buff=0.15)
        div = note("Theoretical Division, from 1974", 15, INK).next_to(place, DOWN, buff=0.12)
        line("Los Alamos, August 1975. Mitchell Feigenbaum, a young physicist in the theory division, has a new toy: "
             "an HP-65 programmable calculator.", FadeIn(place), FadeIn(div), FadeIn(fg), FadeIn(fg_l),
             FadeIn(sil_n), run_time=1.2)
        self.play(FadeIn(calc, shift=UP * 0.15), FadeIn(calc_l), run_time=0.9)
        self.vo_wait()

        # the rule, iterated on the calculator
        rule = MathTex(r"x_{\text{next}} = r\,x\,(1-x)", color=INK, font_size=46).move_to(P(0.0, 1.75))
        rule_c = ink_card(rule, pad=0.22).move_to(P(0.0, 1.75))
        vals = sheet(2.8, 7)
        disp = screen_text(calc, f"{vals[0]:.6f}")
        seq = VGroup(*[serif(f"{v:.4f}", 18, INK) for v in vals]).arrange(DOWN, buff=0.08).move_to(P(0.3, -0.75))
        seq_l = note("r = 2.8, starting at 0.5", 14).next_to(seq, UP, buff=0.12)
        line("He is playing with one of the simplest rules in mathematics. Take a number between zero and one. "
             "Multiply it by r, and by one minus itself. Then do it again, and again.", FadeIn(rule_c), FadeIn(disp),
             run_time=1.0)
        self.play(FadeIn(seq_l), run_time=0.4)
        for i, v in enumerate(vals):
            nd = screen_text(calc, f"{v:.6f}")
            self.play(FadeIn(seq[i], shift=DOWN * 0.08), Transform(disp, nd), run_time=0.55)
        self.vo_wait()
        pop = ink_card(VGroup(serif("the logistic map", 24, INK),
                              note("x = population, as a fraction of the most the land can feed", 14),
                              note("grows when small · crashes when crowded", 14)).arrange(DOWN, buff=0.06),
                       pad=0.18).move_to(P(0.15, -0.3))
        line("This is the logistic map. Ecologists had used it as a toy model of a population that grows, then runs "
             "short of food.", FadeOut(seq), FadeOut(seq_l), FadeIn(pop, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(place, div, fg, fg_l, sil_n, pop, disp, calc_l)),
                  calc.animate.scale(0.6).move_to(P(-5.6, 2.2)), rule_c.animate.scale(0.75).move_to(P(0, 3.1)),
                  run_time=0.8)

        # ================= turning the knob: the cascade =================
        R0, R1 = 2.8, 4.0
        ax = Axes(x_range=[R0, R1, 0.2], y_range=[0, 1, 0.5], x_length=8.2, y_length=4.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05}) \
            .move_to(P(1.55, 0.15))
        xl = VGroup(*[note(f"{v:.1f}", 13, INK).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (3.0, 3.5, 4.0)])
        ax_x = note("the knob r →", 15, INK).next_to(ax.c2p(R1, 0), DOWN, buff=0.1).shift(LEFT * 1.4)
        ax_y = note("where x ends up", 15, INK).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.12)
        BIF, BRS = bif_array(logistic, R0, R1, 0, 1)
        knob = ValueTracker(R0 + 0.001)

        img = ImageMobject(BIF)
        img.stretch_to_fit_width(ax.x_length).stretch_to_fit_height(ax.y_length)
        img.move_to(ax.c2p((R0 + R1) / 2, 0.5))

        def reveal(m):
            a = BIF.copy()
            a[:, BRS > knob.get_value(), 3] = 0
            m.pixel_array = a

        img.add_updater(reveal)
        cursor = always_redraw(lambda: DashedLine(ax.c2p(knob.get_value(), 0), ax.c2p(knob.get_value(), 1),
                                                  color=RED_INK, stroke_width=2))
        rlab = always_redraw(lambda: serif(f"r = {knob.get_value():.3f}", 18, RED_INK)
                             .next_to(ax.c2p(knob.get_value(), 1), UP, buff=0.08))

        # left panel: the last values at the current r
        pax = Axes(x_range=[0, 24, 8], y_range=[0, 1, 0.5], x_length=2.8, y_length=2.2, tips=False,
                   axis_config={"color": INK, "stroke_width": 1.5, "include_ticks": False}).move_to(P(-5.0, -0.35))
        pax_t = note("the last 24 steps", 13, INK).next_to(pax, UP, buff=0.08)

        def last_pts():
            r = knob.get_value()
            x = 0.5
            for _ in range(1500):
                x = r * x * (1 - x)
            pts = VGroup()
            for i in range(24):
                x = r * x * (1 - x)
                pts.add(Dot(pax.c2p(i, x), radius=0.04, color=INK))
            return pts

        lp = always_redraw(last_pts)

        def count_text():
            r = knob.get_value()
            k = len(set(round(v, 3) for v in sheet(r, 3000)[-64:]))
            t = {1: "settles on 1 value", 2: "flips between 2", 4: "cycles through 4", 8: "cycles through 8",
                 16: "cycles through 16"}.get(k, "never settles")
            return serif(t, 17, RED_INK).next_to(pax, DOWN, buff=0.15)

        cnt = always_redraw(count_text)
        line("Turn the knob r up slowly, and watch where the numbers end up.", FadeIn(ax), FadeIn(xl), FadeIn(ax_x),
             FadeIn(ax_y), FadeIn(img), FadeIn(cursor), FadeIn(rlab), FadeIn(pax), FadeIn(pax_t), FadeIn(lp),
             FadeIn(cnt), run_time=0.9)
        self.play(knob.animate.set_value(2.95), run_time=1.5, rate_func=linear)
        self.vo_wait()
        line("Below three, they settle on a single value.", run_time=0.5)
        self.play(knob.animate.set_value(2.99), run_time=1.2, rate_func=linear)
        self.vo_wait()
        line("Above three, they cannot settle. They flip between two values. The cycle has doubled.", run_time=0.5)
        self.play(knob.animate.set_value(3.3), run_time=3.0, rate_func=linear)
        self.vo_wait()
        line("Turn r a little more, and two becomes four. Then eight, then sixteen. Past about three point five seven, "
             "the pattern can stop repeating altogether. This is chaos.", run_time=0.5)
        self.play(knob.animate.set_value(3.5), run_time=2.0, rate_func=linear)
        self.play(knob.animate.set_value(3.56), run_time=1.4, rate_func=linear)
        self.play(knob.animate.set_value(3.567), run_time=1.0, rate_func=linear)
        self.play(knob.animate.set_value(3.9), run_time=2.6, rate_func=linear)
        chaos_l = note("chaos (with a few quiet windows)", 15, RED_INK).next_to(ax.c2p(3.78, 1), UP, buff=0.42)
        self.play(FadeIn(chaos_l), run_time=0.5)
        self.vo_wait()
        for m in (img, cursor, rlab, lp, cnt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(cursor, rlab, pax, pax_t, lp, cnt, chaos_l)), run_time=0.5)

        # ================= waiting, and seeing =================
        wait_l = VGroup(note("each new value slower,", 13, INK), note("up to about half a minute", 13, INK)) \
            .arrange(DOWN, buff=0.03).next_to(calc, DOWN, buff=0.12)
        line("Feigenbaum wanted to know exactly where each doubling happens. But the calculator was slow. Each new "
             "value took longer, until it took about half a minute.", FadeIn(wait_l),
             run_time=0.8)
        ticks = VGroup()
        tick_l = VGroup()
        for i, r in enumerate(RL[:5]):
            t = Line(ax.c2p(r, -0.04), ax.c2p(r, 1.0), color=RED_INK, stroke_width=2, stroke_opacity=0.7)
            ticks.add(t)
        for i, r in enumerate(RL[:2]):
            tick_l.add(serif(f"{r:.3f}", 14, RED_INK).next_to(ax.c2p(r, 1.0), UP, buff=0.06))
        self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.5), FadeIn(tick_l), run_time=3.0)
        self.vo_wait()

        # the table
        rows_txt = [("1 → 2", RL[0], None, None), ("2 → 4", RL[1], GL[0], None), ("4 → 8", RL[2], GL[1], QL[0]),
                    ("8 → 16", RL[3], GL[2], QL[1]), ("16 → 32", RL[4], GL[3], QL[2])]
        head = VGroup(note("doubling", 14, SEPIA), note("at r =", 14, SEPIA), note("gap", 14, SEPIA),
                      note("gap before ÷ gap", 14, SEPIA))
        cells = [head]
        for name, r, g, q in rows_txt:
            cells.append(VGroup(serif(name, 16, INK), serif(f"{r:.6f}", 16, INK),
                                serif("" if g is None else f"{g:.6f}", 16, INK),
                                serif("" if q is None else f"{q:.3f}", 18, RED_INK)))
        tab = VGroup(*[m for row in cells for m in row]).arrange_in_grid(len(cells), 4, buff=(0.35, 0.13))
        tab_c = ink_card(tab, pad=0.2).move_to(P(-3.0, -0.35))
        line("So, while he waited, he stared at the values he already had. And he noticed a pattern.",
             FadeIn(tab_c[0]), FadeIn(tab_c[1]), FadeIn(VGroup(*tab_c[2][:4])), run_time=0.8)
        for k in range(1, len(cells)):
            self.play(FadeIn(VGroup(*tab_c[2][4 * k:4 * k + 2])), run_time=0.45)
        self.vo_wait()
        # gap brackets on the diagram axis
        br = VGroup()
        for i in range(3):
            a, b = ax.c2p(RL[i], -0.1), ax.c2p(RL[i + 1], -0.1)
            br.add(Line(a + RIGHT * 0.03, b + LEFT * 0.03, color=[SEPIA, RED_INK][i % 2], stroke_width=5))
        line("The doublings come closer and closer together. Each gap is smaller than the one before by almost the "
             "same factor.", LaggedStart(*[Create(b) for b in br], lag_ratio=0.4),
             FadeIn(VGroup(*[tab_c[2][4 * k + 2] for k in range(1, len(cells))])), run_time=1.6)
        self.vo_wait()
        line("Four point seven five. Four point six six. Four point six six eight. The factor was settling on a "
             "number: about four point six six nine.", run_time=0.5)
        for k in range(3, len(cells)):
            self.play(FadeIn(tab_c[2][4 * k + 3], scale=1.3), run_time=0.7)
        arrow = serif("→ 4.669 …", 26, RED_INK).next_to(tab_c, DOWN, buff=0.12).align_to(tab_c, RIGHT)
        self.play(Write(arrow), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(Group(ax, xl, ax_x, ax_y, img, ticks, tick_l, br, tab_c, arrow, wait_l, calc,
                                         rule_c)), run_time=0.7)

        # ================= a different rule =================
        hump_ax = [Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5], x_length=2.0, y_length=1.5, tips=False,
                        axis_config={"color": INK, "stroke_width": 1.5, "include_ticks": False}) for _ in range(2)]
        hump_ax[0].move_to(P(-4.6, 1.7))
        hump_ax[1].move_to(P(2.0, 1.7))
        h1 = hump_ax[0].plot(lambda x: 4 * x * (1 - x), x_range=[0, 1], color=INK, stroke_width=3)
        h2 = hump_ax[1].plot(lambda x: np.sin(np.pi * x), x_range=[0, 1], color=SEPIA, stroke_width=3)
        e1 = MathTex(r"r\,x\,(1-x)", color=INK, font_size=34).next_to(hump_ax[0], RIGHT, buff=0.3)
        e2 = MathTex(r"r\,\sin(\pi x)", color=SEPIA, font_size=34).next_to(hump_ax[1], RIGHT, buff=0.3)
        obvious = note("a quirk of the parabola?", 18, RED_INK).next_to(VGroup(hump_ax[0], e1), DOWN, buff=0.2)
        line("The obvious answer: this is a quirk of one particular parabola. A different rule should give a "
             "different number.", FadeIn(hump_ax[0]), Create(h1), FadeIn(e1), run_time=1.0)
        self.play(FadeIn(obvious), run_time=0.5)
        self.vo_wait()
        oct_l = note("October 1975 · a rule built from the sine (our version shown)", 14, SEPIA) \
            .next_to(VGroup(hump_ax[1], e2), DOWN, buff=0.2)
        line("So, in October, he tried a different rule, built from the sine function instead.", FadeIn(hump_ax[1]),
             Create(h2), FadeIn(e2), FadeIn(oct_l), run_time=1.0)
        self.vo_wait()

        def mini_bif(f, r0, r1, rr, gaps_q, color, center, label):
            arr, _ = bif_array(f, r0, r1, 0, 1, W=700, H=340, color=color)
            im = ImageMobject(arr)
            im.stretch_to_fit_width(4.6).stretch_to_fit_height(2.0).move_to(center)
            box = Rectangle(width=4.6, height=2.0, stroke_color=INK, stroke_width=1.2).move_to(center)
            mk = VGroup(*[Line(box.get_bottom() + RIGHT * (4.6 * ((r - r0) / (r1 - r0)) - 2.3),
                               box.get_bottom() + RIGHT * (4.6 * ((r - r0) / (r1 - r0)) - 2.3) + DOWN * 0.15,
                               color=RED_INK, stroke_width=3) for r in rr])
            qs = VGroup(*[serif(f"{q:.3f}", 17, RED_INK) for q in gaps_q]).arrange(RIGHT, buff=0.3) \
                .next_to(box, DOWN, buff=0.3)
            ql = note(label, 13, INK).next_to(qs, DOWN, buff=0.06)
            return im, box, mk, qs, ql

        L = mini_bif(logistic, 2.8, 4.0, RL[:5], QL[:4], INK, P(-3.45, -0.75), "gap ratios, parabola")
        S = mini_bif(sine_map, 0.65, 1.0, RS[:5], QS[:4], SEPIA, P(3.15, -0.75), "gap ratios, sine rule")
        line("The doublings landed in different places. But the gaps shrank by the same factor: four point six six "
             "nine.", FadeOut(obvious), FadeOut(oct_l), FadeIn(L[0]), FadeIn(L[1]), FadeIn(S[0]), FadeIn(S[1]),
             run_time=0.9)
        self.play(Create(L[2]), Create(S[2]), run_time=0.8)
        self.play(FadeIn(L[3]), FadeIn(L[4]), FadeIn(S[3]), FadeIn(S[4]), run_time=0.8)
        same = VGroup(serif("both", 20, RED_INK), serif("→ 4.669 …", 22, RED_INK)).arrange(DOWN, buff=0.06) \
            .move_to(P(-0.15, -0.75))
        self.play(Write(same), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(Group(*hump_ax, h1, h2, e1, e2, *L, *S, same)), run_time=0.7)

        # ================= the phone call, the digits =================
        call = ink_card(VGroup(note("Feigenbaum, recalling it in 1995:", 15, SEPIA),
                               serif("he called his parents that evening —", 26, INK),
                               serif("“something truly remarkable”", 30, RED_INK)).arrange(DOWN, buff=0.1),
                        pad=0.3).move_to(P(0, 1.2))
        line("Feigenbaum later wrote that he called his parents that evening, to tell them he had discovered "
             "something truly remarkable.", FadeIn(call, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        digits = MathTex(r"\delta = 4.669\,201\,6\ldots", color=INK, font_size=72).move_to(P(0, -0.9))
        dl = note("computed to more digits on a large computer at Los Alamos", 15).next_to(digits, DOWN, buff=0.2)
        line("On a bigger computer at Los Alamos, he pinned the number down: four point six six nine two zero one "
             "six, and on.", call.animate.set_opacity(0.35), Write(digits), FadeIn(dl), run_time=2.0)
        self.vo_wait()
        name = serif("Feigenbaum's constant", 34, RED_INK).move_to(P(0, 1.9))
        univ = note("the same for almost every smooth one-humped rule that doubles its way into chaos", 16, INK) \
            .move_to(P(0, 1.25))
        line("It is now called Feigenbaum's constant, delta. Almost any rule with a single smooth hump, doubling its "
             "way into chaos, shares it.", FadeOut(call), Write(name), FadeIn(univ), run_time=1.2)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(name, univ, dl)), digits.animate.scale(0.5).move_to(P(4.9, 3.05)),
                  run_time=0.7)

        # ================= why: zoom into the cascade =================
        # windows that close in on the accumulation point, each about delta times narrower
        r_inf = 3.5699456718
        panels = Group()
        frames_ = VGroup()
        labels = VGroup()
        W0 = r_inf - 2.95
        for k in range(3):
            w = W0 / DELTA ** k
            r0, r1 = r_inf - w, r_inf + 0.3 * w
            # the branch that passes through x = 0.5 (the hump's top), shrinking by about 2.5 each time
            h = 0.62 / 2.5029 ** k
            xc = 0.5 + (0.0 if k == 0 else 0.0)
            arr, _ = bif_array(logistic, r0, r1, xc - h, xc + h, W=600, H=420, n_keep=500, n_skip=3000,
                               color=[INK, SEPIA, RED_INK][k], flip=(k % 2 == 1))
            im = ImageMobject(arr)
            im.stretch_to_fit_width(3.6).stretch_to_fit_height(2.6).move_to(P(-4.3 + 4.3 * k, 0.45))
            panels.add(im)
            frames_.add(Rectangle(width=3.6, height=2.6, stroke_color=INK, stroke_width=1.2).move_to(im))
            labels.add(note(["whole cascade", "zoomed about 4.7×", "zoomed about 22×"][k], 15, INK)
                       .next_to(frames_[k], DOWN, buff=0.12))
        flip_n = note("zoomed views flipped and stretched to match: each stage is a smaller copy of the last", 14) \
            .move_to(P(0, -1.75))
        line("Why? Zoom into the cascade, and each stage looks like a shrunken copy of the stage before. The details "
             "of the rule are forgotten. Only the hump matters.", FadeIn(panels[0]), FadeIn(frames_[0]),
             FadeIn(labels[0]), run_time=0.9)
        self.play(FadeIn(panels[1], scale=0.6), FadeIn(frames_[1]), FadeIn(labels[1]), run_time=1.0)
        self.play(FadeIn(panels[2], scale=0.6), FadeIn(frames_[2]), FadeIn(labels[2]), FadeIn(flip_n), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(panels), FadeOut(VGroup(frames_, labels, flip_n)), run_time=0.7)

        # ================= rejected, then published =================
        ms = VGroup(Rectangle(width=2.4, height=3.1, stroke_color=INK, stroke_width=2, fill_color=PAPER,
                              fill_opacity=1),
                    *[Line(P(-0.9, 1.1 - 0.25 * i), P(0.9 - 0.4 * (i % 3 == 2), 1.1 - 0.25 * i), color=FADED,
                           stroke_width=2) for i in range(9)]).move_to(P(-3.6, 0.5))
        ms_l = note("first paper, written 1976", 15, INK).next_to(ms, DOWN, buff=0.12)
        six = note("six months with the referees …", 17, INK).next_to(ms, RIGHT, buff=0.4).shift(UP * 0.8)
        rej = stamp(r"\text{REJECTED}", size=36).move_to(ms.get_center() + DOWN * 0.3)
        line("The journals were not convinced. His first paper was held by referees for six months, then rejected. "
             "It finally appeared in 1978, in the Journal of Statistical Physics.", FadeIn(ms), FadeIn(ms_l),
             FadeIn(six), run_time=0.9)
        self.play(FadeIn(rej, scale=1.4), run_time=0.5)
        pub = ink_card(VGroup(note("Journal of Statistical Physics, vol. 19, 1978", 15, SEPIA),
                              serif("Quantitative Universality for a", 22, INK),
                              serif("Class of Nonlinear Transformations", 22, INK),
                              note("M. J. Feigenbaum", 15)).arrange(DOWN, buff=0.07), pad=0.25).move_to(P(2.6, -0.4))
        self.play(FadeIn(pub, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(ms, ms_l, six, rej, pub)), run_time=0.6)

        # ================= the helium experiment =================
        box = Rectangle(width=3.6, height=1.8, color=INK, stroke_width=2.5).move_to(P(-3.6, 0.9))
        hot = Rectangle(width=3.6, height=0.16, stroke_width=0, fill_color=RED_INK, fill_opacity=0.8) \
            .next_to(box, DOWN, buff=0)
        cold = Rectangle(width=3.6, height=0.16, stroke_width=0, fill_color=BLUE_INK, fill_opacity=0.8) \
            .next_to(box, UP, buff=0)
        rolls = VGroup(*[ArcBetweenPoints(box.get_center() + P(-0.9 + 1.8 * i, 0) + P(0.5 * sgn, -0.5),
                                          box.get_center() + P(-0.9 + 1.8 * i, 0) + P(0.5 * sgn, 0.5),
                                          angle=-sgn * 1.4 * PI / 1.2, color=SEPIA, stroke_width=4)
                         .add_tip(tip_length=0.16) for i, sgn in ((0, 1), (1, -1))])
        heat_l = note("liquid helium, heated from below", 14, RED_INK).next_to(hot, DOWN, buff=0.08)
        lib = VGroup(serif("Albert Libchaber", 24, INK), note("with Jean Maurer · 1979", 15)) \
            .arrange(DOWN, buff=0.04).next_to(cold, UP, buff=0.2)
        sk = note("sketch, not Libchaber's data", 12).next_to(heat_l, DOWN, buff=0.06)
        line("Then came the real test. In 1979, Albert Libchaber heated liquid helium from below, in a tiny cell, "
             "and watched its convection rolls wobble.", FadeIn(box), FadeIn(hot), FadeIn(cold), FadeIn(heat_l),
             FadeIn(lib), FadeIn(sk), Create(rolls), run_time=1.4)
        self.play(Rotate(rolls[0], 0.12, rate_func=there_and_back), Rotate(rolls[1], -0.12, rate_func=there_and_back),
                  run_time=1.0)
        self.vo_wait()

        # the wobble signal: period 1, 2, 4 (schematic)
        sig_ax = [Axes(x_range=[0, 8, 1], y_range=[-1.3, 1.3, 1], x_length=5.6, y_length=1.0, tips=False,
                       axis_config={"color": INK, "stroke_width": 1.2, "include_ticks": False})
                  .move_to(P(2.9, 1.7 - 1.35 * i)) for i in range(3)]

        def wobble(t, k):
            base = np.sin(2 * np.pi * t)
            if k >= 1:
                base += 0.45 * np.sin(np.pi * t)
            if k >= 2:
                base += 0.22 * np.sin(np.pi * t / 2)
            return base / (1 + 0.45 * (k >= 1) + 0.22 * (k >= 2))

        sigs = [sig_ax[k].plot(lambda t, k=k: wobble(t, k), x_range=[0, 8, 0.02], color=[INK, SEPIA, RED_INK][k],
                               stroke_width=2.5) for k in range(3)]
        sig_l = [note(t, 14, INK).next_to(sig_ax[k], LEFT, buff=0.15) for k, t in
                 enumerate(["period 1", "period 2", "period 4"])]
        sig_t = note("more heat ↓   (schematic)", 13).next_to(sig_ax[0], UP, buff=0.08)
        line("As the heating rose, the period of the wobble doubled, and doubled again, just as Feigenbaum's theory "
             "predicted.", FadeIn(sig_t), run_time=0.5)
        for k in range(3):
            self.play(FadeIn(sig_ax[k]), Create(sigs[k]), FadeIn(sig_l[k]), run_time=1.1)
        self.vo_wait()
        prize = ink_card(VGroup(spaced("Wolf Prize in Physics · 1986", 16, SEPIA),
                                serif("Mitchell Feigenbaum  &  Albert Libchaber", 24, INK)).arrange(DOWN, buff=0.1),
                         pad=0.25).move_to(P(0, 0.3))
        line("In 1986, the two men shared the Wolf Prize in Physics.",
             FadeOut(VGroup(box, hot, cold, rolls, heat_l, lib, sk, sig_t, *sig_ax, *sigs, *sig_l)),
             FadeIn(prize, scale=0.9), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(prize), run_time=0.6)

        # ================= why it matters: a timetable =================
        nl = NumberLine(x_range=[3.40, 3.58, 0.02], length=11.0, color=INK, include_numbers=False,
                        include_ticks=False).move_to(P(0, 0.4))
        pts = VGroup(*[Dot(nl.n2p(r), radius=0.08, color=INK) for r in RL[1:3]])
        pl = VGroup(*[serif(f"{r:.4f}", 16, INK).next_to(nl.n2p(r), UP, buff=0.2) for r in RL[1:3]])
        meas = note("measure two doublings", 16, INK).next_to(pts, DOWN, buff=0.5).shift(LEFT * 1.2)
        line("Why does it matter? Because it shows that very different systems can follow the same timetable on the "
             "way to chaos. Measure two doublings, and you can estimate where the next ones will land.",
             Create(nl), FadeIn(pts), FadeIn(pl), FadeIn(meas), run_time=1.2)
        gap1 = BraceBetweenPoints(nl.n2p(RL[1]), nl.n2p(RL[2]), DOWN, color=SEPIA)
        calc_t = MathTex(r"\text{next} \approx %.4f + \frac{%.4f}{4.669} = %.4f" % (RL[2], GL[1], R_PRED),
                         color=RED_INK, font_size=34).move_to(P(0, 2.4))
        pred = Triangle(color=RED_INK, fill_color=RED_INK, fill_opacity=1).scale(0.1).rotate(PI) \
            .move_to(nl.n2p(R_PRED) + UP * 0.25)
        act = Dot(nl.n2p(RL[3]), radius=0.08, color=INK)
        act_l = note(f"actual {RL[3]:.4f}", 15, INK).next_to(act, DOWN, buff=0.55).shift(RIGHT * 0.2)
        pred_l = note("predicted", 15, RED_INK).next_to(pred, UP, buff=0.1)
        self.play(GrowFromCenter(gap1), Write(calc_t), run_time=1.2)
        self.play(FadeIn(pred, shift=DOWN * 0.2), FadeIn(pred_l), run_time=0.7)
        self.play(FadeIn(act), FadeIn(act_l), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(nl, pts, pl, meas, gap1, calc_t, pred, pred_l, act, act_l, digits)),
                  run_time=0.7)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        mono = "DejaVu Sans Mono"

        def cell(txt, w=1.5, color=INK, size=15, fill=PAPER):
            b = Rectangle(width=w, height=0.36, stroke_color=FADED, stroke_width=1, fill_color=fill, fill_opacity=1)
            return VGroup(b, Text(txt, font=mono, font_size=size, color=color).move_to(b))

        hdr = VGroup(cell("", 0.5, fill=PAPER_DARK), cell("A", fill=PAPER_DARK), cell("B", 1.9, fill=PAPER_DARK)) \
            .arrange(RIGHT, buff=0)
        rws = [VGroup(cell("1", 0.5, fill=PAPER_DARK), cell("0.5"), cell("3.2", 1.9, RED_INK)),
               VGroup(cell("2", 0.5, fill=PAPER_DARK), cell("=$B$1*A1*(1-A1)", 1.5, INK, 11), cell("", 1.9)),
               VGroup(cell("3", 0.5, fill=PAPER_DARK), cell("=$B$1*A2*(1-A2)", 1.5, INK, 11), cell("", 1.9)),
               VGroup(cell("⋮", 0.5, fill=PAPER_DARK), cell("⋮"), cell("", 1.9)),
               VGroup(cell("200", 0.5, fill=PAPER_DARK), cell("…"), cell("", 1.9))]
        grid = VGroup(hdr, *[r.arrange(RIGHT, buff=0) for r in rws]).arrange(DOWN, buff=0).move_to(P(-3.6, 0.6))
        gl = VGroup(note("B1 holds r · fill column A down to cell 200", 14)).next_to(grid, DOWN, buff=0.12)
        line("Try it yourself. In a spreadsheet, put zero point five in the first cell. In the cell below, multiply r "
             "by the cell above, and by one minus it. Fill it down two hundred cells.", FadeIn(tiy),
             FadeIn(grid[:2]), run_time=1.0)
        self.play(FadeIn(grid[2]), run_time=0.6)
        self.play(FadeIn(grid[3:]), FadeIn(gl), run_time=0.8)
        self.vo_wait()

        res = VGroup()
        for r, k in ((2.8, "1"), (3.2, "2"), (3.5, "4"), (3.56, "8")):
            last = SHEET[r][-6:]
            res.add(VGroup(serif(f"r = {r}", 17, RED_INK),
                           Text("  ".join(f"{v:.3f}" for v in last), font=mono, font_size=13, color=INK),
                           serif(f"→ {k}", 18, RED_INK)).arrange(RIGHT, buff=0.25))
        res_h = note("the last six cells", 14, SEPIA)
        resg = VGroup(res_h, *res).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        resg.next_to(grid, RIGHT, buff=0.45).align_to(grid, UP)
        line("Try r of two point eight, three point two, three point five, and three point five six. Count the "
             "values the column settles into: one, two, four, eight.", FadeIn(res_h), run_time=0.6)
        for m in res:
            self.play(FadeIn(m, shift=LEFT * 0.1), run_time=0.8)
        self.vo_wait()
        last9 = SHEET[3.9][-6:]
        r9 = VGroup(serif("r = 3.9", 17, RED_INK),
                    Text("  ".join(f"{v:.3f}" for v in last9), font=mono, font_size=13, color=INK),
                    serif("→ no repeat", 18, RED_INK)).arrange(RIGHT, buff=0.25)
        r9.next_to(resg, DOWN, buff=0.18, aligned_edge=LEFT)
        line("Then try three point nine, and watch the pattern vanish.", FadeIn(r9, shift=LEFT * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, grid, gl, resg, r9)), run_time=0.7)

        # ================= close =================
        c2 = calculator(0.8).move_to(P(-3.6, 1.0))
        c2d = screen_text(c2, "4.669201")
        d2 = MathTex(r"\delta \approx 4.669", color=RED_INK, font_size=60).move_to(P(1.8, 1.0))
        last = serif("A slow calculator, a patient physicist, and a number", 28, INK)
        last2 = serif("shared by almost every one-humped road to chaos.", 28, INK)
        lastg = VGroup(last, last2).arrange(DOWN, buff=0.12).move_to(P(0, -1.4))
        line("A slow calculator, a patient physicist, and a number shared by almost every one-humped road to chaos.",
             FadeIn(c2), FadeIn(c2d), Write(d2), FadeIn(lastg), run_time=1.4)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(c2, c2d, d2, lastg)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after J. Gleick, Chaos: Making a New Science (1987) · sources in the episode notes",
                          17),
                     note("facts checked against Physics Today, MacTutor (St Andrews), Stephen Wolfram's 2019 memoir, "
                          "Inference and INSPIRE", 17),
                     note("silhouette stylised · diagrams and ratios computed from the maps · helium sketch "
                          "schematic · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class Thumbnail(Scene):
    """Still for the thumbnail: manim -qh -s episodes/I049_feigenbaum_number.py Thumbnail"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        arr, _ = bif_array(logistic, 2.9, 4.0, 0, 1, W=1100, H=900, n_keep=500)
        im = ImageMobject(arr)
        im.stretch_to_fit_width(6.0).stretch_to_fit_height(6.2).move_to(P(-3.5, 0.0))
        t1 = serif("Feigenbaum's", 70, INK, bold=True)
        t2 = serif("Number", 70, INK, bold=True)
        t3 = serif("4.669…", 96, RED_INK, bold=True)
        t4 = serif("one number, many roads to chaos", 26, INK, italic=True)
        t5 = serif("Los Alamos, 1975", 26, FADED, italic=True)
        txt = VGroup(t1, t2, t3, t4, t5).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        if txt.width > 5.6:
            txt.scale_to_fit_width(5.6)
        txt.move_to(P(3.55, 0.0))
        self.add(im, txt)


class FeigenbaumShort(ShortScene):
    """Vertical Short (about 45 s).
    Render:  manim -qh -r 1080,1920 --frame_rate 30 episodes/I049_feigenbaum_number.py FeigenbaumShort
    """

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text, 25)]).arrange(DOWN, buff=0.07)
            if new.width > 3.6:
                new.scale_to_fit_width(3.6)
            new.move_to([0, -1.85, 0])
            bg = BackgroundRectangle(new, color=PAPER, fill_opacity=0.85, buff=0.08)
            new = VGroup(bg, new)
            anim = FadeIn(new, shift=UP * 0.08) if caption[0] is None else \
                AnimationGroup(FadeOut(caption[0], run_time=0.25), FadeIn(new, shift=UP * 0.08), lag_ratio=0.5)
            caption[0] = new
            return anim

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        # ---- hook ----
        big = serif("4.669…", 72, RED_INK, bold=True).move_to(P(0, 2.2))
        name = serif("Feigenbaum's number", 26, INK).next_to(big, DOWN, buff=0.15)
        fg = no_moustache_cameo(0.42).move_to(P(-1.05, 0.0))
        calc = calculator(0.55).move_to(P(1.05, 0.0))
        disp = screen_text(calc, "4.669201")
        tag = note("Los Alamos, 1975 · silhouette stylised", 11).move_to(P(0, -0.95))
        line("In 1975, Mitchell Feigenbaum found a number hiding inside chaos, with a slow pocket calculator.",
             FadeIn(big, scale=1.3), FadeIn(name), run_time=1.0)
        self.play(FadeIn(fg), FadeIn(calc), FadeIn(disp), FadeIn(tag), run_time=0.8)
        self.vo_wait()

        # ---- the rule ----
        rule = ink_card(MathTex(r"x_{\text{next}} = r\,x\,(1-x)", color=INK, font_size=40), pad=0.16) \
            .move_to(P(0, 2.95))
        line("Take x, multiply by r, and by one minus x. Then repeat.",
             FadeOut(VGroup(big, name, fg, calc, disp, tag)), FadeIn(rule, shift=DOWN * 0.1), run_time=0.9)
        self.vo_wait()

        # ---- the cascade ----
        R0, R1 = 2.8, 4.0
        ax = Axes(x_range=[R0, R1, 0.2], y_range=[0, 1, 0.5], x_length=3.7, y_length=3.0, tips=False,
                  axis_config={"color": INK, "stroke_width": 1.6, "include_ticks": False}).move_to(P(0.1, 0.65))
        xl = VGroup(*[note(f"{v:.1f}", 11, INK).next_to(ax.c2p(v, 0), DOWN, buff=0.06) for v in (3.0, 3.5, 4.0)])
        xn = note("the knob r →", 11, INK).next_to(ax.c2p(3.25, 0), DOWN, buff=0.06)
        arr, rs = bif_array(logistic, R0, R1, 0, 1, W=700, H=600)
        img = ImageMobject(arr)
        img.stretch_to_fit_width(ax.x_length).stretch_to_fit_height(ax.y_length).move_to(ax.c2p((R0 + R1) / 2, 0.5))
        knob = ValueTracker(R0 + 0.001)

        def reveal(m):
            a = arr.copy()
            a[:, rs > knob.get_value(), 3] = 0
            m.pixel_array = a

        img.add_updater(reveal)
        cur = always_redraw(lambda: DashedLine(ax.c2p(knob.get_value(), 0), ax.c2p(knob.get_value(), 1),
                                               color=RED_INK, stroke_width=2))

        def count():
            r = knob.get_value()
            k = len(set(round(v, 3) for v in sheet(r, 3000)[-64:]))
            t = {1: "1 value", 2: "2 values", 4: "4 values", 8: "8 values", 16: "16 values"}.get(k, "chaos")
            return serif(t, 22, RED_INK).move_to(P(0, 2.35))

        cnt = always_redraw(count)
        line("Turn r up, and the numbers settle on one value. Then flip between two. Then four, eight, sixteen, "
             "then chaos.", FadeIn(ax), FadeIn(xl), FadeIn(xn), FadeIn(img), FadeIn(cur), FadeIn(cnt), run_time=0.6)
        self.play(knob.animate.set_value(2.98), run_time=1.6, rate_func=linear)
        self.play(knob.animate.set_value(3.4), run_time=1.6, rate_func=linear)
        self.play(knob.animate.set_value(3.5), run_time=1.0, rate_func=linear)
        self.play(knob.animate.set_value(3.56), run_time=1.0, rate_func=linear)
        self.play(knob.animate.set_value(3.566), run_time=0.8, rate_func=linear)
        self.play(knob.animate.set_value(3.95), run_time=1.6, rate_func=linear)
        self.vo_wait()
        for m in (img, cur, cnt):
            m.clear_updaters()
        self.play(FadeOut(VGroup(cur, cnt)), run_time=0.3)

        # ---- the doublings and the ratio ----
        ticks = VGroup(*[Line(ax.c2p(r, -0.03), ax.c2p(r, 1.0), color=RED_INK, stroke_width=1.6, stroke_opacity=0.8)
                         for r in RL[:5]])
        line("His calculator was so slow that he stared at where each doubling happened.",
             LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.4), run_time=2.0)
        self.vo_wait()
        ratios = VGroup(*[serif(f"{q:.3f}", 22, RED_INK) for q in QL[:3]], serif("→ 4.669…", 26, RED_INK, bold=True)) \
            .arrange(RIGHT, buff=0.18).move_to(P(0, 2.35))
        if ratios.width > 4.0:
            ratios.scale_to_fit_width(4.0)
        rl = note("each gap ÷ the next gap", 12, INK).move_to(P(0, -1.12))
        line("The gaps between them shrink by the same factor every time: about four point six six nine.",
             FadeOut(xn), FadeIn(rl), run_time=0.5)
        for m in ratios:
            self.play(FadeIn(m, scale=1.3), run_time=0.55)
        self.vo_wait()

        # ---- a different rule ----
        sarr, _ = bif_array(sine_map, 0.65, 1.0, 0, 1, W=700, H=600, color=SEPIA)
        simg = ImageMobject(sarr)
        simg.stretch_to_fit_width(3.7).stretch_to_fit_height(3.0).move_to(ax.c2p((R0 + R1) / 2, 0.5))
        sbox = Rectangle(width=3.7, height=3.0, stroke_color=SEPIA, stroke_width=1.2).move_to(simg)
        se = MathTex(r"r\,\sin(\pi x)", color=SEPIA, font_size=40)
        se_c = ink_card(se, pad=0.16).move_to(P(0, 2.95))
        sticks = VGroup(*[Line(sbox.get_bottom() + RIGHT * (3.7 * (r - 0.65) / 0.35 - 1.85),
                               sbox.get_bottom() + RIGHT * (3.7 * (r - 0.65) / 0.35 - 1.85) + UP * 3.0,
                               color=RED_INK, stroke_width=1.6, stroke_opacity=0.8) for r in RS[:5]])
        sr = VGroup(*[serif(f"{q:.3f}", 22, RED_INK) for q in QS[:3]], serif("→ 4.669…", 26, RED_INK, bold=True)) \
            .arrange(RIGHT, buff=0.18).move_to(P(0, 2.35))
        if sr.width > 4.0:
            sr.scale_to_fit_width(4.0)
        sn = note("a different rule (our version of his sine test)", 11, SEPIA).next_to(sbox, DOWN, buff=0.08)
        line("Then he tried a completely different rule. The same number came back.",
             FadeOut(Group(ax, xl, img, ticks, ratios, rl, rule)), FadeIn(simg), FadeIn(sbox), FadeIn(se_c),
             FadeIn(sn), run_time=0.9)
        self.play(LaggedStart(*[Create(t) for t in sticks], lag_ratio=0.3), run_time=1.0)
        for m in sr:
            self.play(FadeIn(m, scale=1.3), run_time=0.45)
        self.vo_wait()

        # ---- the question ----
        q1 = serif("Why would two different rules", 26, INK)
        q2 = serif("share one number?", 26, INK)
        qg = VGroup(q1, q2).arrange(DOWN, buff=0.1).move_to(P(0, 1.9))
        qg.scale_to_fit_width(min(qg.width, 3.8))
        d = MathTex(r"\delta = 4.669\,201\ldots", color=RED_INK, font_size=56).move_to(P(0, 0.75))
        d.scale_to_fit_width(min(d.width, 3.6))
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA), serif("Feigenbaum's Number", 24, INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, -0.55))
        line("Why would two different rules share one number? The full story is on the channel.",
             FadeOut(Group(simg, sbox, se_c, sticks, sr, sn)), FadeIn(qg), Write(d), run_time=1.2)
        self.play(FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(1.6)
