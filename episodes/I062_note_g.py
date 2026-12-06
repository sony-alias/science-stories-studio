"""I062 Ada Lovelace's Note G, a Science Stories episode.

After James Gleick, The Information: A History, a Theory, a Flood (2011), chapter 4.
Script and sources: episodes/I062_script.md
The engine drawings are schematic (the Analytical Engine was never built). The values in the columns come from
running Note G's 25 operations below, with Fractions, for B7 (Lovelace's numbering; B8 today), with operation 4
put the right way round. Everything said on screen about the run is checked with asserts.

Render:  manim -qh --frame_rate 30 episodes/I062_note_g.py NoteG
Then:    scripts/finish_video.sh media/videos/I062_note_g/1080p30/NoteG.mp4 out/I062_note_g.mp4
Thumb:   manim -qh -s episodes/I062_note_g.py NoteGThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I062_note_g.py NoteGShort
"""
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

PRONOUNCE.update({
    "Luigi Menabrea": "luːˈiːdʒi mˌɛnɐbɹˈeɪə",
    "Menabrea": "mˌɛnɐbɹˈeɪə",
    "Jacquard": "dʒəkˈɑːɹd",
    "and n equal to four": "ænd ˈɛn ˈiːkwəl tə fˈɔːɹ",
})


# ---------------- Note G, run exactly (n = 4 computes B7 in Lovelace's numbering) ----------------
def run_note_g(n=4, fix_op4=True, trace=None):
    """The 25 operations of Note G (variable numbers as in her table). B1, B3, B5 are given on V21-V23.
    Operations 13-23 are her cycle; for B7 (n = 4) it runs twice. Returns the value she transfers to V24 (op 24)."""
    V = {i: Fr(0) for i in range(1, 25)}
    V[1], V[2], V[3] = Fr(1), Fr(2), Fr(n)
    V[21], V[22], V[23] = Fr(1, 6), Fr(-1, 30), Fr(1, 42)
    count = [0]

    def op(k, val, *dest):
        for d in dest:
            V[d] = val
        count[0] += 1
        if trace is not None:
            trace.append((k, dest, val))

    op(1, V[2] * V[3], 4, 5, 6)                              # 2n
    op(2, V[4] - V[1], 4)                                    # 2n - 1
    op(3, V[5] + V[1], 5)                                    # 2n + 1
    op(4, (V[4] / V[5]) if fix_op4 else (V[5] / V[4]), 11)   # printed table: the wrong way round
    op(5, V[11] / V[2], 11)
    op(6, V[13] - V[11], 13)                                 # A0 = -1/2 (2n-1)/(2n+1)
    op(7, V[3] - V[1], 10)                                   # counter n - 1
    op(8, V[2] + V[7], 7)                                    # 2
    op(9, V[6] / V[7], 11)                                   # A1 = 2n/2
    op(10, V[21] * V[11], 12)                                # B1 A1
    op(11, V[12] + V[13], 13)
    op(12, V[10] - V[1], 10)
    for B in (V[22], V[23])[: n - 2]:                        # the cycle, operations 13 to 23
        op(13, V[6] - V[1], 6)
        op(14, V[1] + V[7], 7)
        op(15, V[6] / V[7], 8)
        op(16, V[8] * V[11], 11)
        op(17, V[6] - V[1], 6)
        op(18, V[1] + V[7], 7)
        op(19, V[6] / V[7], 9)
        op(20, V[9] * V[11], 11)
        op(21, B * V[11], 12)
        op(22, V[12] + V[13], 13)
        op(23, V[10] - V[1], 10)
    op(24, -V[13], 24)            # B7 makes the whole sum zero; her diagram leaves the signs aside
    op(25, V[1] + V[3], 3)        # n + 1, ready for the next number
    return V, count[0]


TRACE = []
V_END, N_OPS = run_note_g(4, trace=TRACE)
B7 = V_END[24]
assert B7 == Fr(-1, 30)                          # modern B8 = -1/30
assert N_OPS == 36                               # (1..7), (8..12), 2 x (13..23), (24, 25)
VALS = {k: v for k, d, v in TRACE[:6]}
assert [VALS[i] for i in range(1, 7)] == [8, 7, 9, Fr(7, 9), Fr(7, 18), Fr(-7, 18)]
assert run_note_g(4, fix_op4=False)[0][24] != Fr(-1, 30)     # the printed op 4 gives a wrong answer
# the four terms of the sum (A0, B1 A1, B3 A3, B5 A5) as the run builds them on V13
TERMS = [Fr(-7, 18), Fr(1, 6) * 4, Fr(-1, 30) * 14, Fr(1, 42) * Fr(28, 3)]
assert TERMS == [Fr(-7, 18), Fr(2, 3), Fr(-7, 15), Fr(2, 9)] and sum(TERMS) == Fr(1, 30)
SUMS = [v for k, d, v in TRACE if k in (6, 11, 22)]
assert SUMS == [sum(TERMS[:i]) for i in range(1, 5)]
# written out with no cycle, each further Bernoulli number needs 11 more operations
assert [run_note_g(m)[1] for m in (2, 3, 4)] == [14, 25, 36]
# the next one, for the try-it: B9 (her numbering) = 5/66, which needs B7 on a fourth column
def next_b9():
    from fractions import Fraction as F
    Bs = [F(1, 6), F(-1, 30), F(1, 42), F(-1, 30)]
    n = 5
    tot = F(-1, 2) * F(2 * n - 1, 2 * n + 1)
    A = F(2 * n, 2)
    tot += Bs[0] * A
    for j, B in enumerate(Bs[1:]):
        k = 2 * j + 1                     # multiply in (2n-k)/(k+2) and (2n-k-1)/(k+3)
        A *= F(2 * n - k, k + 2) * F(2 * n - k - 1, k + 3)
        tot += B * A
    return -tot


assert next_b9() == Fr(5, 66)


def fr(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def victorian_cameo(scale=0.85):
    """Stylised silhouette (not a likeness): the kit's profile with hair drawn back to a low knot and side
    ringlets, as in 1830s-40s fashion; no moustache."""
    oval_out = Ellipse(width=2.5, height=3.2, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=SEPIA,
                       stroke_width=4)
    oval_in = Ellipse(width=2.3, height=3.0, stroke_color=SEPIA, stroke_width=1.2)
    pts = [np.array([x, y, 0]) for x, y in PROFILE]
    head = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly(pts + [pts[0]])
    hair = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly([
        np.array(p) for p in [(-0.05, 1.03, 0), (0.33, 0.96, 0), (0.5, 0.7, 0), (0.25, 0.68, 0), (-0.05, 0.55, 0),
                              (-0.3, 0.3, 0), (-0.55, 0.25, 0), (-0.7, 0.55, 0), (-0.45, 0.92, 0), (-0.05, 1.03, 0)]])
    knot = Circle(radius=0.25, fill_color=INK, fill_opacity=1, stroke_width=0).move_to([-0.72, 0.42, 0])
    ringlets = VGroup(*[Ellipse(width=0.15, height=0.34, fill_color=INK, fill_opacity=1, stroke_width=0)
                        .move_to([x, y, 0]) for x, y in ((-0.12, 0.2), (-0.02, 0.05), (-0.16, -0.08))])
    neckline = Polygon([-0.92, -1.42, 0], [0.92, -1.62, 0], [0.92, -1.75, 0], [-1.0, -1.75, 0],
                       fill_color=SEPIA, fill_opacity=1, stroke_width=0)
    sil = VGroup(head, hair, knot, ringlets, neckline).scale(0.95).move_to(oval_out.get_center() + DOWN * 0.08)
    return VGroup(oval_out, oval_in, sil).scale(scale)


# ---------------- the engine (schematic) ----------------
COLS = [1, 2, 3, 4, 5, 6, 7, 10, 11, 13]


class Column(VGroup):
    """A store column: a stack of number wheels, a value plaque on top, its name V_k below."""

    def __init__(self, k, value="0", w=0.84, n_wheels=5, **kw):
        super().__init__(**kw)
        self.k = k
        shaft = Line(P(0, -0.05), P(0, 1.55), color=INK, stroke_width=2.5)
        wheels = VGroup()
        for i in range(n_wheels):
            y = 0.12 + i * 0.3
            body = Rectangle(width=w, height=0.2, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK,
                             stroke_width=1.4).move_to(P(0, y))
            top = Ellipse(width=w, height=0.14, fill_color=PAPER, fill_opacity=1, stroke_color=INK,
                          stroke_width=1.2).move_to(P(0, y + 0.1))
            ticks = VGroup(*[Line(P(-w / 2 + w * f, y - 0.1), P(-w / 2 + w * f, y + 0.08), color=SEPIA,
                                  stroke_width=0.9) for f in (0.2, 0.4, 0.6, 0.8)])
            wheels.add(VGroup(body, ticks, top))
        self.wheels = wheels
        self.plaque = RoundedRectangle(corner_radius=0.05, width=w + 0.18, height=0.46, fill_color=PAPER,
                                       fill_opacity=1, stroke_color=INK, stroke_width=1.4).move_to(P(0, 1.85))
        self.label = MathTex(f"V_{{{k}}}", font_size=30, color=INK).move_to(P(0, -0.32))
        self.val = self.value_mob(value)
        self.add(shaft, wheels, self.plaque, self.label, self.val)

    def value_mob(self, value, color=INK):
        t = serif(value, 22, color, bold=True)
        if t.width > self.plaque.width - 0.12:
            t.scale_to_fit_width(self.plaque.width - 0.12)
        return t.move_to(self.plaque)


class Engine:
    def __init__(self, y0=0.75, dx=1.2):
        self.cols = {}
        xs = [(-(len(COLS) - 1) / 2 + i) * dx for i in range(len(COLS))]
        init = {1: "1", 2: "2", 3: "4"}
        for x, k in zip(xs, COLS):
            self.cols[k] = Column(k, init.get(k, "0")).shift(P(x, y0))
        self.store = VGroup(*self.cols.values())
        self.store_l = spaced("the store", 15, SEPIA).next_to(self.store, UP, buff=0.18)
        # the mill: a housing with two meshing gears
        box = RoundedRectangle(corner_radius=0.1, width=2.6, height=1.5, fill_color=PAPER_DARK, fill_opacity=0.6,
                               stroke_color=INK, stroke_width=2)
        g1 = self.gear(0.42, 12).move_to(box.get_center() + P(-0.45, 0.0))
        g2 = self.gear(0.3, 9).move_to(box.get_center() + P(0.3, 0.05))
        self.gears = (g1, g2)
        self.mill_l = spaced("the mill", 15, SEPIA).next_to(box, DOWN, buff=0.1)
        self.mill = VGroup(box, g1, g2).move_to(P(-4.6, -1.55))
        self.mill_l.next_to(self.mill, DOWN, buff=0.1)
        self.slot = self.mill[0].get_center() + RIGHT * 0.85

    @staticmethod
    def gear(r, teeth):
        pts = []
        for i in range(teeth * 2):
            a = TAU * i / (teeth * 2)
            rr = r if i % 2 == 0 else r * 0.78
            pts.append(P(rr * np.cos(a), rr * np.sin(a)))
        g = Polygon(*pts, fill_color=PAPER, fill_opacity=1, stroke_color=INK, stroke_width=1.6)
        return VGroup(g, Circle(radius=r * 0.22, color=INK, stroke_width=1.6))

    def all(self):
        return VGroup(self.store, self.store_l, self.mill, self.mill_l)


def op_card(num, sym, text, w=4.6):
    """A punched operation card: its number, the operation and what it does."""
    rng = np.random.default_rng(num)
    body = RoundedRectangle(corner_radius=0.06, width=w, height=1.2, fill_color="#e6d3ad", fill_opacity=1,
                            stroke_color=SEPIA, stroke_width=2)
    holes = VGroup()
    for r in range(2):
        for c in range(14):
            if rng.random() < 0.45:
                holes.add(Circle(radius=0.045, fill_color=INK, fill_opacity=0.8, stroke_width=0)
                          .move_to(body.get_corner(UL) + P(0.25 + c * (w - 0.5) / 13, -0.16 - r * 0.15)))
    head = VGroup(serif(f"Step {num}", 20, SEPIA, bold=True), serif(sym, 30, RED_INK, bold=True)) \
        .arrange(RIGHT, buff=0.3)
    body_t = MathTex(text, font_size=34, color=INK)
    content = VGroup(head, body_t).arrange(RIGHT, buff=0.4).move_to(body.get_center() + DOWN * 0.15)
    if content.width > w - 0.3:
        content.scale_to_fit_width(w - 0.3)
    return VGroup(body, holes, content)


def mini_card(num, w=0.62, h=0.36, color="#e6d3ad"):
    c = RoundedRectangle(corner_radius=0.03, width=w, height=h, fill_color=color, fill_opacity=1,
                         stroke_color=SEPIA, stroke_width=1.4)
    return VGroup(c, serif(str(num), 15, INK, bold=True).move_to(c))


def card_pile(n, x, base_y, color="#e6d3ad", step=0.05, w=0.8):
    return VGroup(*[RoundedRectangle(corner_radius=0.02, width=w, height=0.06, fill_color=color, fill_opacity=1,
                                     stroke_color=SEPIA, stroke_width=0.8).move_to(P(x, base_y + i * step))
                    for i in range(n)])


def loop_arc(centre, r, width, tip):
    """A clockwise arrow almost all the way round a circle. (add_tip rescales a near-closed arc, so the tip is drawn
    separately here.)"""
    start, ang = PI / 2, -TAU * 0.9
    arc = Arc(radius=r, start_angle=start, angle=ang, arc_center=centre, color=RED_INK, stroke_width=width)
    end_a = start + ang
    end = centre + r * np.array([np.cos(end_a), np.sin(end_a), 0])
    tangent = np.array([np.sin(end_a), -np.cos(end_a), 0])       # clockwise direction of travel
    normal = np.array([np.cos(end_a), np.sin(end_a), 0])
    head = Polygon(end + tangent * tip, end - normal * tip * 0.5, end + normal * tip * 0.5,
                   fill_color=RED_INK, fill_opacity=1, stroke_width=0)
    return VGroup(arc, head)


class NoteG(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)

        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text)
            lines = wrap_two(shown) if NARRATE else [shown]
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
        title = serif("Ada Lovelace's Note G", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("twenty-five steps for a machine that was never built", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after James Gleick, The Information: A History, a Theory, a Flood (2011)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. Ada Lovelace's Note G.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Lovelace, 1843 =================
        al = victorian_cameo(0.9).move_to(P(-4.3, 0.8))
        al_l = VGroup(serif("Ada Lovelace", 26, INK), note("aged 27 · London, 1843", 15)) \
            .arrange(DOWN, buff=0.05).next_to(al, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(al_l, DOWN, buff=0.08)
        notes = VGroup(*[ink_card(serif(f"Note {c}", 22, INK if c != "G" else RED_INK, bold=(c == "G")), pad=0.14)
                         for c in "ABCDEFG"]).arrange(RIGHT, buff=0.12).move_to(P(1.8, 1.7))
        line("In the summer of 1843, a twenty-seven-year-old mathematician, Ada Lovelace, finished the last of a "
             "set of notes.", FadeIn(al), FadeIn(al_l), FadeIn(sil_n), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(nc, shift=UP * 0.1) for nc in notes], lag_ratio=0.2),
                  run_time=max(1.0, rest() - 0.3))
        self.vo_wait()
        # a sketch of the table: 25 numbered rows
        rows = VGroup()
        for i in range(25):
            r = VGroup(serif(str(i + 1), 11, SEPIA), Line(P(0, 0), P(2.6, 0), color=FADED, stroke_width=0.8))
            r.arrange(RIGHT, buff=0.12)
            rows.add(r)
        rows.arrange_in_grid(rows=13, cols=2, buff=(0.4, 0.075), flow_order="dr")
        table = ink_card(rows, pad=0.18).move_to(P(1.8, -0.55))
        tab_n = note("the table's 25 numbered steps (sketch)", 13).next_to(table, DOWN, buff=0.06)
        line("It included a table: twenty-five numbered steps, for a machine that did not exist.",
             notes[-1].animate.scale(1.25).set_stroke(RED_INK, 2), FadeIn(table, shift=UP * 0.1), FadeIn(tab_n),
             run_time=1.0)
        self.vo_wait()
        bern = ink_card(VGroup(spaced("the Bernoulli numbers", 14, SEPIA),
                               MathTex(r"\tfrac{1}{6},\ -\tfrac{1}{30},\ \tfrac{1}{42},\ -\tfrac{1}{30},\ \dots",
                                       font_size=40, color=INK)).arrange(DOWN, buff=0.1), pad=0.2) \
            .move_to(P(1.8, -0.55))
        line("The steps told it how to work out a famously awkward set of numbers, the Bernoulli numbers.",
             FadeOut(table), FadeOut(tab_n), FadeIn(bern, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        q = ink_card(VGroup(serif("How do you tell a machine to do something hard,", 24, INK),
                            serif("when all it can do is + − × ÷ ?", 26, RED_INK, bold=True)).arrange(DOWN, buff=0.08),
                     pad=0.22).move_to(P(1.8, -0.55))
        line("Her puzzle: how do you tell a machine to do something hard, when all it can do is add, subtract, "
             "multiply and divide?", FadeOut(bern), FadeIn(q, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(al, al_l, sil_n, notes, q)), run_time=0.7)

        # ================= Babbage and the Analytical Engine =================
        bb = cameo("beard", 0.7).move_to(P(-4.6, 1.3))
        bb_l = VGroup(serif("Charles Babbage", 22, INK), note("met Ada Byron, 5 June 1833; she was 17", 14)) \
            .arrange(DOWN, buff=0.05).next_to(bb, DOWN, buff=0.15)
        line("Ten years earlier, at seventeen, she had met the inventor Charles Babbage.",
             FadeIn(bb), FadeIn(bb_l), run_time=0.9)
        self.vo_wait()
        eng = Engine(y0=0.55, dx=0.95)
        for c in eng.cols.values():
            c.scale(0.82)
        eng.store.arrange(RIGHT, buff=0.14).move_to(P(1.3, 1.35))
        eng.store_l.next_to(eng.store, UP, buff=0.15)
        eng.mill.move_to(P(-0.6, -1.45))
        eng.mill_l.next_to(eng.mill, DOWN, buff=0.08)
        line("Babbage then designed something far bolder, the Analytical Engine.", FadeIn(eng.store_l), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in eng.store], lag_ratio=0.08),
                  run_time=max(0.8, rest() - 0.2))
        self.vo_wait()
        line("It had a store, columns of number wheels that held values, and a mill that did the arithmetic.",
             Indicate(eng.store, color=SEPIA, scale_factor=1.03), run_time=1.2)
        self.play(FadeIn(eng.mill), FadeIn(eng.mill_l), run_time=0.6)
        self.play(Rotate(eng.gears[0], PI / 3), Rotate(eng.gears[1], -PI / 2), run_time=max(0.6, rest() - 0.2))
        self.vo_wait()
        deck = VGroup(*[op_card(i, "", r"\cdots", w=2.6).scale(0.6) for i in (3, 2, 1)])
        for j, c in enumerate(deck):
            c.move_to(P(3.6 + 0.12 * j, -1.25 - 0.1 * j))
        loom = note("cards, as on the Jacquard loom", 15, SEPIA).next_to(deck, DOWN, buff=0.18)
        line("It would be told what to do by punched cards, borrowed from the Jacquard loom that wove patterns into "
             "cloth.", LaggedStart(*[FadeIn(c, shift=LEFT * 0.3) for c in deck], lag_ratio=0.3), FadeIn(loom),
             run_time=1.4)
        nb = stamp(r"\text{never built}", size=34).move_to(P(3.9, 2.95)).set_z_index(6)
        self.play(FadeIn(nb, scale=1.5), run_time=max(0.6, rest() - 0.2))
        self.vo_wait()
        self.wait(0.3)
        self.play(clear(), FadeOut(VGroup(bb, bb_l, eng.all(), deck, loom, nb)), run_time=0.7)

        # ================= Menabrea and the notes =================
        paper1 = ink_card(VGroup(spaced("Geneva, October 1842", 13, SEPIA), serif("L. F. Menabrea", 22, INK),
                                 note("on Babbage's engine, in French", 16, INK)).arrange(DOWN, buff=0.06), pad=0.22) \
            .move_to(P(-0.2, 2.35))
        orig = Rectangle(width=1.1, height=1.4, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=INK,
                         stroke_width=1.5).move_to(P(-5.2, -1.4))
        notesbar = Rectangle(width=1.1, height=1.4 * 3, fill_color="#e6d3ad", fill_opacity=1, stroke_color=RED_INK,
                             stroke_width=2).move_to(P(-3.6, 0.4)).align_to(orig, DOWN)
        o_l = note("his paper", 15, INK).next_to(orig, DOWN, buff=0.1)
        n_l = note("her notes, A to G", 15, RED_INK).next_to(notesbar, DOWN, buff=0.1)
        len_n = note("“about three times the length of the original memoir” (Babbage, 1864)", 13) \
            .move_to(P(-3.0, -2.6))
        pub = ink_card(VGroup(spaced("London, 1843", 13, SEPIA), serif("translated, with notes,", 22, INK),
                              note("signed A.A.L.", 16, RED_INK)).arrange(DOWN, buff=0.06), pad=0.22) \
            .move_to(P(3.9, 2.35))
        line("In 1842, the Italian engineer Luigi Menabrea described the engine in French. Lovelace translated his "
             "paper, and added notes about three times as long.",
             FadeIn(paper1, shift=UP * 0.1), run_time=0.9)
        self.play(FadeIn(orig), FadeIn(o_l), run_time=0.6)
        self.wait(max(0.3, rest() - 3.5))
        self.play(GrowFromEdge(notesbar, DOWN), FadeIn(n_l), FadeIn(pub, shift=DOWN * 0.1), FadeIn(len_n),
                  run_time=1.4)
        self.vo_wait()
        quote = ink_card(VGroup(note("“the Analytical Engine weaves algebraical patterns", 24, INK),
                                note("just as the Jacquard-loom weaves flowers and leaves.”", 24, RED_INK),
                                note("A.A.L., Note A, 1843", 14, SEPIA)).arrange(DOWN, buff=0.08), pad=0.25) \
            .move_to(P(2.4, -0.1))
        line("The engine, she wrote, weaves algebraical patterns, just as the Jacquard loom weaves flowers and "
             "leaves.", FadeIn(quote, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(paper1, orig, notesbar, o_l, n_l, len_n, pub, quote)), run_time=0.7)

        # ================= the obvious answer: a growing pile =================
        seq = VGroup(*[MathTex(t, font_size=46, color=c) for t, c in
                       ((r"B_1=\tfrac{1}{6}", INK), (r"B_3=-\tfrac{1}{30}", INK), (r"B_5=\tfrac{1}{42}", INK),
                        (r"B_7=\ ?", RED_INK))]).arrange(RIGHT, buff=0.8).move_to(P(0, 2.4))
        seq_n = note("her numbering (today B₂, B₄, B₆, B₈)", 14).next_to(seq, UP, buff=0.12)
        line("Note G picks one hard job, the next Bernoulli number. Each one is built from all the ones before it.",
             LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in seq], lag_ratio=0.3), FadeIn(seq_n), run_time=1.6)
        brace = Brace(seq[:3], DOWN, color=SEPIA)
        arrows = VGroup(brace, Arrow(brace.get_bottom() + DOWN * 0.05, seq[3].get_bottom() + DOWN * 0.75 + LEFT * 0.1,
                                     color=SEPIA, stroke_width=3, buff=0.05),
                        note("all of them are needed for the next", 16, SEPIA).next_to(brace, DOWN, buff=0.12))
        arrows[1].put_start_and_end_on(brace.get_bottom() + DOWN * 0.05 + RIGHT * 1.6, seq[3].get_bottom() + DOWN * 0.1)
        self.play(GrowFromCenter(brace), FadeIn(arrows[2]), run_time=0.8)
        self.play(GrowArrow(arrows[1]), run_time=max(0.6, rest() - 0.2))
        self.vo_wait()
        piles = VGroup()
        labels = VGroup()
        counts = [run_note_g(m)[1] for m in (2, 3, 4)] + [47, 58]
        assert counts[3] - counts[2] == 11 and counts[4] - counts[3] == 11
        names = ["B₃", "B₅", "B₇", "B₉", "B₁₁"]
        for i, (cnt, nm) in enumerate(zip(counts, names)):
            x = -4.4 + i * 1.4
            p = card_pile(cnt, x, -2.3, step=0.055)
            piles.add(p)
            labels.add(VGroup(serif(nm, 20, INK, bold=True), serif(f"{cnt} cards", 16, SEPIA))
                       .arrange(DOWN, buff=0.03).next_to(p, UP, buff=0.1))
        pile_n = note("one card per operation, written out in full (from the structure of her table)", 13) \
            .move_to(P(-1.6, -2.62))
        line("The obvious way is to write out every operation, one card each. But each new number needs eleven more "
             "operations, so the pile keeps growing.", FadeOut(arrows), FadeIn(pile_n),
             run_time=0.8)
        for p, l in zip(piles, labels):
            self.play(FadeIn(p, lag_ratio=0.02), FadeIn(l), run_time=max(0.5, (rest() - 0.4) / 5))
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(seq, seq_n, piles, labels, pile_n)), run_time=0.7)

        # ================= the engine runs Note G =================
        eng = Engine(y0=0.6, dx=1.2)
        eng.store.move_to(P(0, 1.55))
        eng.store_l.next_to(eng.store, UP, buff=0.12)
        eng.mill.move_to(P(-4.6, -1.45))
        eng.mill_l.next_to(eng.mill, DOWN, buff=0.08)
        hdr = note("schematic · values from our run of her table", 13).move_to(P(4.9, 3.25))
        line("Here is the start of her table, for B seven. The store begins with one, two, and n equal to four.", FadeIn(eng.store), FadeIn(eng.store_l), FadeIn(eng.mill),
             FadeIn(eng.mill_l), FadeIn(hdr), run_time=1.2)
        self.play(*[Indicate(eng.cols[k].val, color=RED_INK, scale_factor=1.4) for k in (1, 2, 3)],
                  run_time=max(0.8, rest() - 0.3))
        self.vo_wait()

        card = [None]
        card_pos = P(1.3, -1.45)

        def step(num, sym, tex, srcs, dests, value, run_time=1.6, extra=()):
            new_card = op_card(num, sym, tex).move_to(card_pos)
            anims = []
            if card[0] is None:
                anims.append(FadeIn(new_card, shift=LEFT * 0.6))
            else:
                anims += [FadeOut(card[0], shift=LEFT * 0.6), FadeIn(new_card, shift=LEFT * 0.6)]
            card[0] = new_card
            self.play(*anims, *extra, run_time=0.45 * run_time / 1.6)
            flies = [eng.cols[s].val.copy() for s in srcs]
            self.play(*[f.animate.move_to(eng.mill.get_center() + UP * 0.1).scale(0.6).set_opacity(0.2)
                        for f in flies], Rotate(eng.gears[0], PI / 2), Rotate(eng.gears[1], -2 * PI / 3),
                      run_time=0.55 * run_time / 1.6)
            for f in flies:
                f.set_opacity(0)
            self.remove(*flies)
            res = serif(fr(value), 22, RED_INK, bold=True).move_to(eng.mill.get_center())
            outs = []
            for d in dests:
                col = eng.cols[d]
                newv = col.value_mob(fr(value), RED_INK)
                outs.append(Transform(col.val, newv))
            self.play(FadeIn(res, scale=0.6), run_time=0.15 * run_time / 1.6)
            self.play(*outs, res.animate.move_to(eng.cols[dests[0]].plaque).set_opacity(0),
                      run_time=0.45 * run_time / 1.6)
            self.remove(res)

        def settle(keys):
            return [eng.cols[k].val.animate.set_color(INK) for k in keys]

        line("Step one multiplies two by n. Steps two and three make seven and nine.", run_time=0.4)
        per = max(1.0, (rest() - 0.4) / 3)
        step(1, "×", r"V_2 \times V_3 \to V_4, V_5, V_6", [2, 3], [4, 5, 6], VALS[1], run_time=per)
        step(2, "−", r"V_4 - V_1 \to V_4", [4, 1], [4], VALS[2], run_time=per, extra=settle([5, 6]))
        step(3, "+", r"V_5 + V_1 \to V_5", [5, 1], [5], VALS[3], run_time=per, extra=settle([4]))
        self.vo_wait()
        line("Step four divides them: seven ninths. In the printed table, this division is written upside down, a "
             "slip that modern readers have spotted.", run_time=0.4)
        step(4, "÷", r"V_4 \div V_5 \to V_{11}", [4, 5], [11], VALS[4], run_time=1.6, extra=settle([5]))
        slip = ink_card(VGroup(note("printed in 1843:", 15, SEPIA), MathTex(r"V_5 \div V_4", font_size=34,
                                                                             color=RED_INK)).arrange(RIGHT, buff=0.2),
                        pad=0.14, rot=3 * DEGREES).next_to(card[0], RIGHT, buff=0.25).shift(UP * 0.1)
        self.play(FadeIn(slip, shift=LEFT * 0.1), run_time=max(0.5, min(1.0, rest() - 0.5)))
        self.vo_wait()
        line("Steps five and six halve it and make it negative: the first term of a sum.", FadeOut(slip),
             run_time=0.4)
        per = max(1.0, (rest() - 0.3) / 2)
        step(5, "÷", r"V_{11} \div V_2 \to V_{11}", [11, 2], [11], VALS[5], run_time=per)
        step(6, "−", r"V_{13} - V_{11} \to V_{13}", [13, 11], [13], VALS[6], run_time=per, extra=settle([11]))
        self.vo_wait()

        # ================= the cycle =================
        store_dim = VGroup(eng.store, eng.store_l, eng.mill, eng.mill_l)
        self.play(clear(), FadeOut(card[0]), store_dim.animate.set_opacity(0.0), FadeOut(hdr), run_time=0.7)
        self.remove(store_dim)
        centre = P(-3.3, 0.5)
        ring = VGroup()
        for j, num in enumerate(range(13, 24)):
            a = PI / 2 - TAU * j / 11
            ring.add(mini_card(num).move_to(centre + 1.75 * np.array([np.cos(a), np.sin(a), 0])))
        lead = VGroup(*[mini_card(i) for i in range(1, 13)]).arrange_in_grid(rows=2, buff=0.06).scale(0.8) \
            .move_to(P(-3.2, 3.0))
        lead_l = note("steps 1 to 12, once", 14).next_to(lead, RIGHT, buff=0.15)
        loop_arrow = loop_arc(centre, 0.95, 4, 0.2)
        cyc = serif("cycle", 28, RED_INK, bold=True).move_to(centre)
        line("Then comes her key idea. Steps thirteen to twenty-three build the next term of the sum, and then the "
             "very same steps build the term after that.", FadeIn(lead), FadeIn(lead_l), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in ring], lag_ratio=0.12), run_time=1.8)
        self.play(Create(loop_arrow), run_time=max(0.8, rest() - 0.3))
        self.vo_wait()
        quote_c = ink_card(VGroup(note("“every unit added to n …", 17, INK),
                                  note("entails an additional repetition", 17, INK),
                                  note("of operations (13 … 23)”", 17, RED_INK),
                                  note("A.A.L., Note G", 13, SEPIA)).arrange(DOWN, buff=0.05), pad=0.18) \
            .move_to(P(-3.3, -2.05))
        line("She called a repeating group of operations a cycle. For B seven, it runs twice. For each Bernoulli "
             "number after that, one more time.", FadeIn(cyc), run_time=0.8)
        self.play(FadeIn(quote_c, shift=UP * 0.1), Rotate(loop_arrow, -TAU, about_point=centre), run_time=2.2)
        self.vo_wait()

        # the sum building up on V13
        t_rows = VGroup(
            MathTex(r"-\tfrac{1}{2}\cdot\tfrac{7}{9}", r"=-\tfrac{7}{18}", font_size=36, color=INK),
            MathTex(r"+\,B_1 A_1 = \tfrac{1}{6}\cdot 4", r"=\tfrac{2}{3}", font_size=36, color=INK),
            MathTex(r"+\,B_3 A_3 = -\tfrac{1}{30}\cdot 14", r"=-\tfrac{7}{15}", font_size=36, color=INK),
            MathTex(r"+\,B_5 A_5 = \tfrac{1}{42}\cdot\tfrac{28}{3}", r"=\tfrac{2}{9}", font_size=36, color=INK),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(2.9, 1.25))
        tags = VGroup(note("steps 1–6", 14, SEPIA), note("steps 7–12", 14, SEPIA), note("cycle, 1st pass", 14, RED_INK),
                      note("cycle, 2nd pass", 14, RED_INK))
        for tg, r in zip(tags, t_rows):
            tg.next_to(r, LEFT, buff=0.25)
        tag_shift = VGroup(t_rows, tags)
        tag_shift.move_to(P(2.6, 1.15))
        sum_l = spaced("the sum on V13", 13, SEPIA).next_to(t_rows, UP, buff=0.2)
        rule_l = Line(t_rows.get_corner(DL) + DOWN * 0.15, t_rows.get_corner(DR) + DOWN * 0.15, color=INK,
                      stroke_width=1.5)
        total = MathTex(r"\text{sum} = \tfrac{1}{30}", font_size=38, color=INK).next_to(rule_l, DOWN, buff=0.2) \
            .align_to(t_rows, LEFT)
        res = MathTex(r"B_7 = -\tfrac{1}{30}", font_size=56, color=RED_INK).next_to(total, DOWN, buff=0.3) \
            .align_to(t_rows, LEFT)
        res_n = VGroup(note("B₇ makes the whole sum zero; her table leaves the signs aside", 13),
                       note("today this number is called B₈", 13)).arrange(DOWN, buff=0.04, aligned_edge=LEFT) \
            .next_to(res, DOWN, buff=0.12).align_to(t_rows, LEFT)
        hl = SurroundingRectangle(ring, color=RED_INK, buff=0.15, stroke_width=2)
        line("Today we call that a loop: the same cards, used again. The pile stops growing.",
             FadeIn(sum_l), FadeIn(t_rows[0]), FadeIn(tags[0]), FadeIn(t_rows[1]), FadeIn(tags[1]), run_time=1.0)
        self.play(Create(hl), FadeIn(t_rows[2]), FadeIn(tags[2]), Rotate(loop_arrow, -TAU, about_point=centre),
                  run_time=1.3)
        self.play(FadeIn(t_rows[3]), FadeIn(tags[3]), Rotate(loop_arrow, -TAU, about_point=centre),
                  run_time=max(0.8, rest() - 0.2))
        self.vo_wait()
        line("We ran her steps, with that one division put right. Out comes minus one thirtieth, exactly the right "
             "answer.", Create(rule_l), FadeIn(total), FadeOut(hl), run_time=1.0)
        self.play(FadeIn(res, scale=1.3), FadeIn(res_n), run_time=max(0.8, rest() - 0.3))
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(ring, lead, lead_l, loop_arrow, cyc, quote_c, t_rows, tags, sum_l, rule_l,
                                          total, res, res_n)), run_time=0.7)

        # ================= whose work? =================
        bq = ink_card(VGroup(note("“… that relating to the numbers of Bernouilli, which I had offered", 18, INK),
                             note("to do to save Lady Lovelace the trouble. This she sent back to me", 18, INK),
                             note("for an amendment, having detected a grave mistake …”", 18, RED_INK),
                             note("Charles Babbage, Passages from the Life of a Philosopher (1864)", 13, SEPIA))
                      .arrange(DOWN, buff=0.07), pad=0.25).move_to(P(0, 1.7))
        line("How much of this was hers? Babbage wrote that he offered to work out the Bernoulli numbers himself, and "
             "that she sent his working back, having found a grave mistake.", FadeIn(bq, shift=UP * 0.1),
             run_time=1.0)
        self.vo_wait()
        debate = VGroup(
            ink_card(VGroup(note("one view", 14, SEPIA), serif("Babbage's mathematics,", 20, INK),
                            serif("her words", 20, INK)).arrange(DOWN, buff=0.05), pad=0.18),
            ink_card(VGroup(note("recent studies of her letters", 14, SEPIA), serif("a capable mathematician;", 20, INK),
                            serif("a close collaboration", 20, RED_INK)).arrange(DOWN, buff=0.05), pad=0.18)) \
            .arrange(RIGHT, buff=0.8).move_to(P(0, -1.2))
        line("Historians still argue over who did what. Recent studies of her letters find a capable mathematician, "
             "and the notes a close collaboration.", FadeIn(debate[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 5.0))
        self.play(FadeIn(debate[1]), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(bq, debate)), run_time=0.5)
        firsts = VGroup(
            ink_card(VGroup(note("Babbage, 1837–1840", 15, SEPIA), serif("simpler programs,", 22, INK),
                            serif("never published", 22, INK)).arrange(DOWN, buff=0.05), pad=0.2),
            ink_card(VGroup(note("Lovelace, 1843", 15, SEPIA), serif("Note G, published:", 22, INK),
                            serif("often called the first program", 22, RED_INK)).arrange(DOWN, buff=0.05), pad=0.2)) \
            .arrange(RIGHT, buff=0.9).move_to(P(0, 0.6))
        line("Babbage had written simpler programs years before, but never published them. Hers was the first to be "
             "published, and it's often called the first computer program.", FadeIn(firsts[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 4.0))
        self.play(FadeIn(firsts[1]), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(firsts), run_time=0.6)

        # ================= the vision, and the warning =================
        al2 = victorian_cameo(0.75).move_to(P(-4.6, 0.9))
        al2_n = note("silhouette stylised", 12).next_to(al2, DOWN, buff=0.1)
        music = VGroup()
        staff = VGroup(*[Line(P(-1.6, 0.12 * i), P(1.6, 0.12 * i), color=INK, stroke_width=1) for i in range(5)])
        heads = VGroup(*[Ellipse(width=0.16, height=0.11, fill_color=INK, fill_opacity=1, stroke_width=0)
                         .move_to(P(-1.2 + 0.4 * i, 0.06 * ((i * 3) % 7))) for i in range(7)])
        stems = VGroup(*[Line(h.get_right(), h.get_right() + UP * 0.4, color=INK, stroke_width=1.2) for h in heads])
        music.add(staff, heads, stems)
        music.move_to(P(1.2, 2.3))
        mq = ink_card(VGroup(note("“the engine might compose elaborate and scientific", 19, INK),
                             note("pieces of music of any degree of complexity or extent.”", 19, RED_INK),
                             note("A.A.L., Note A", 13, SEPIA)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(1.2, 0.95))
        line("But her boldest idea wasn't the table. The engine's numbers could stand for other things, she wrote, "
             "and it might even compose music.", FadeIn(al2), FadeIn(al2_n), run_time=0.9)
        self.wait(max(0.3, rest() - 3.0))
        self.play(Create(staff), LaggedStart(*[FadeIn(VGroup(h, s)) for h, s in zip(heads, stems)], lag_ratio=0.15),
                  FadeIn(mq, shift=UP * 0.1), run_time=1.6)
        self.vo_wait()
        wq = ink_card(VGroup(note("“The Analytical Engine has no pretensions whatever to originate anything.", 19, INK),
                             note("It can do whatever we know how to order it to perform.”", 19, RED_INK),
                             note("A.A.L., Note G", 13, SEPIA)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(1.2, -1.05))
        line("She also warned that the engine has no pretensions to originate anything. It can do whatever we know "
             "how to order it to perform.", FadeIn(wq, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        tu = ink_card(VGroup(note("Alan Turing, 1950", 15, SEPIA), serif("can machines think?", 22, INK))
                      .arrange(DOWN, buff=0.05), pad=0.18).move_to(P(4.6, -2.3))
        line("In 1950, Alan Turing took up that warning and argued with it, in a famous paper on whether machines can "
             "think. The argument is still going.", FadeIn(tu, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        # her death: its own line and a quiet moment
        self.play(clear(), FadeOut(VGroup(music, mq, wq, tu)), run_time=0.8)
        self.play(al2.animate.move_to(P(0, 0.7)), al2_n.animate.next_to(P(0, 0.7) + DOWN * 1.45, DOWN, buff=0.05),
                  run_time=0.8)
        self.wait(0.6)
        dates = serif("10 December 1815 – 27 November 1852", 22, FADED, italic=True).move_to(P(0, -1.6))
        line("[pause] Ada Lovelace died in November 1852. She was only thirty-six.", FadeIn(dates), run_time=1.2)
        self.vo_wait()
        self.wait(1.2)
        self.play(clear(), FadeOut(VGroup(al2, al2_n, dates)), run_time=0.8)

        # ================= why it matters =================
        ring2 = VGroup()
        c2 = P(-4.0, 0.4)
        for j, num in enumerate(range(13, 24)):
            a = PI / 2 - TAU * j / 11
            ring2.add(mini_card(num).move_to(c2 + 1.6 * np.array([np.cos(a), np.sin(a), 0])))
        arr2 = loop_arc(c2, 0.8, 4, 0.18)
        code = VGroup(*[Text(t, font="DejaVu Sans Mono", font_size=24, color=c) for t, c in (
            ("for item in items:", INK), ("    # the same steps", FADED), ("while not done:", INK),
            ("    # again and again", FADED))]) \
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(P(2.9, 0.4))
        code_card = ink_card(code, pad=0.3).move_to(P(2.9, 0.4))
        eq_arrow = MathTex(r"\longrightarrow", font_size=60, color=RED_INK).move_to(P(-1.05, 0.4))
        line("The engine she wrote for was never built. But every loop in every program works the way her table did: "
             "the same steps, again, until the job is done.", FadeIn(ring2), Create(arr2), run_time=1.2)
        self.play(FadeIn(eq_arrow), FadeIn(code_card, shift=LEFT * 0.2), Rotate(arr2, -TAU, about_point=c2),
                  run_time=max(1.0, rest() - 0.3))
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(ring2, arr2, code_card, eq_arrow)), run_time=0.6)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        py = [
            ("from fractions import Fraction as F", INK),
            ("V = [F(0)] * 25            # the store", INK),
            ("V[1], V[2], V[3] = F(1), F(2), F(4)  # n = 4", INK),
            ("V[21], V[22], V[23] = F(1,6), F(-1,30), F(1,42)", INK),
            ("V[4] = V[5] = V[6] = V[2] * V[3]  # step 1", SEPIA),
            ("# ... steps 2 to 12, one line each", FADED),
            ("for B in (V[22], V[23]):     # steps 13 to 23", RED_INK),
            ("    # ... the eleven steps of the cycle", FADED),
            ("print(-V[13])                # step 24: -1/30", INK),
        ]
        code2 = VGroup(*[Text(t, font="DejaVu Sans Mono", font_size=19, color=c) for t, c in py]) \
            .arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        code2_card = ink_card(code2, pad=0.25).move_to(P(-1.6, 0.25))
        steps_t = VGroup(serif("1. One variable per column.", 21, INK),
                         serif("2. One line per step.", 21, INK),
                         serif("3. Loop steps 13 to 23.", 21, INK),
                         serif("4. Fix step 4.", 21, INK),
                         serif("5. Get −1/30, then go on.", 21, RED_INK)) \
            .arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(P(4.5, 0.4))
        line("Try it yourself. Write Note G in Python: one variable for each column of the store, and one line for "
             "each of her steps.", FadeIn(tiy), FadeIn(code2_card, shift=UP * 0.1), FadeIn(steps_t[:2]), run_time=1.2)
        self.vo_wait()
        line("Put steps thirteen to twenty-three in a loop, fix step four, and check that you get minus one "
             "thirtieth. Then ask it for the next one.", FadeIn(steps_t[2]), run_time=0.8)
        self.wait(max(0.3, (rest() - 1.4) * 0.45))
        self.play(FadeIn(steps_t[3]), run_time=0.6)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(steps_t[4]), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, code2_card, steps_t)), run_time=0.6)

        # ================= close =================
        al3 = victorian_cameo(0.7).move_to(P(0, 1.3))
        last = VGroup(serif("A machine that was never built,", 30, INK),
                      serif("and a program that still runs.", 32, RED_INK, bold=True)).arrange(DOWN, buff=0.12) \
            .move_to(P(0, -1.3))
        line("A machine that was never built, and a program that still runs.", FadeIn(al3), FadeIn(last[0]),
             run_time=1.0)
        self.wait(max(0.3, rest() - 1.4))
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(al3, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after James Gleick, The Information: A History, a Theory, a Flood (2011) · sources "
                          "in the episode notes", 17),
                     note("facts checked against Lovelace's Notes (1843); Babbage, Passages (1864); MacTutor; "
                          "AMS Notices (2024); Wikipedia, Note G", 16),
                     note("silhouettes stylised · engine schematic · values from our run of her 25 steps · Manim · "
                          "synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class NoteGThumb(Scene):
    """Still: manim -qh -s episodes/I062_note_g.py NoteGThumb
    Left: a tall pile of cards (written out in full) -> red arrow -> the cycle of cards 13-23, with B7 = -1/30 in
    red beneath. Right: her cameo and name, title, red hook, three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        pile = card_pile(36, -5.6, -1.9, step=0.1, w=1.0)
        pile_l = serif("36 cards", 26, INK, bold=True).next_to(pile, UP, buff=0.12)
        arrow = Arrow(P(-4.85, 0.0), P(-3.85, 0.0), color=RED_INK, stroke_width=8, buff=0,
                      max_tip_length_to_length_ratio=0.4)
        c = P(-2.2, 0.0)
        ring = VGroup()
        for j, num in enumerate(range(13, 24)):
            a = PI / 2 - TAU * j / 11
            ring.add(mini_card(num, w=0.56, h=0.34).move_to(c + 1.25 * np.array([np.cos(a), np.sin(a), 0])))
        arc = loop_arc(c, 0.8, 6, 0.22)
        loop_t = serif("loop", 30, RED_INK, bold=True).move_to(c)
        eq = MathTex(r"B_7 = -\tfrac{1}{30}", font_size=72, color=RED_INK).move_to(P(-3.6, -2.75))
        self.add(pile, pile_l, arrow, ring, arc, loop_t, eq)

        al = victorian_cameo(0.6).move_to([1.0, 2.35, 0])
        name = VGroup(serif("Ada", 46, INK, bold=True), serif("Lovelace", 46, INK, bold=True),
                      serif("mathematician · aged 27", 26, SEPIA, italic=True)).arrange(DOWN, buff=0.06,
                                                                                    aligned_edge=LEFT)
        name.next_to(al, RIGHT, buff=0.3)
        t1 = serif("Note G:", 76, INK, bold=True)
        t2 = serif("the Loop", 76, RED_INK, bold=True)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hook = VGroup(serif("25 steps", 48, INK, bold=True), MathTex(r"\rightarrow", font_size=74, color=RED_INK),
                      serif("−1/30", 48, RED_INK, bold=True)).arrange(RIGHT, buff=0.2)
        subs = VGroup(serif("a program for a machine never built", 28, INK, italic=True),
                      serif("the cycle that kept the cards from growing", 28, SEPIA, italic=True),
                      serif("London, 1843", 26, FADED, italic=True)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hook.next_to(title, DOWN, buff=0.34, aligned_edge=LEFT)
        subs.next_to(hook, DOWN, buff=0.3, aligned_edge=LEFT)
        block = VGroup(title, hook, subs)
        block.scale_to_fit_width(min(block.width, 6.0))
        block.move_to([3.4, -0.75, 0]).align_to(np.array([0.35, 0, 0]), LEFT)
        self.add(block, al, name)


class NoteGShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I062_note_g.py NoteGShort"""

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

        top = VGroup(serif("Note G", 28, RED_INK, bold=True), note("Ada Lovelace · London, 1843", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        al = victorian_cameo(0.5).move_to(P(0, 1.45))
        sil = note("silhouette stylised", 11).next_to(al, DOWN, buff=0.05)
        line("In 1843, Ada Lovelace wrote twenty-five steps for a machine that did not exist. It was never built.",
             FadeIn(top), FadeIn(al), FadeIn(sil), run_time=1.0)
        self.vo_wait()
        ops = serif("+   −   ×   ÷", 34, INK, bold=True).move_to(P(0, 1.45))
        job = VGroup(spaced("the job", 12, SEPIA),
                     MathTex(r"\tfrac{1}{6},\ -\tfrac{1}{30},\ \tfrac{1}{42},\ ?", font_size=34, color=INK)) \
            .arrange(DOWN, buff=0.08).move_to(P(0, 0.35))
        line("The machine could only add, subtract, multiply and divide. The job: the Bernoulli numbers, each one "
             "built from all the ones before.", FadeOut(al), FadeOut(sil), FadeIn(ops), run_time=0.8)
        self.wait(max(0.3, rest() - 4.0))
        self.play(FadeIn(job, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        piles = VGroup()
        labs = VGroup()
        for i, cnt in enumerate((14, 25, 36, 47)):
            x = -1.35 + i * 0.9
            p = card_pile(cnt, x, -0.95, step=0.045, w=0.62)
            piles.add(p)
            labs.add(serif(str(cnt), 15, SEPIA, bold=True).next_to(p, UP, buff=0.06))
        cards_l = note("cards, written out in full", 12).move_to(P(0, -1.15))
        line("Write out every step on its own card, and the pile grows with every new number.",
             FadeOut(ops), job.animate.move_to(P(0, 1.75)), FadeIn(cards_l), run_time=0.8)
        for p, l in zip(piles, labs):
            self.play(FadeIn(p, lag_ratio=0.02), FadeIn(l), run_time=max(0.4, (rest() - 0.3) / 4))
        self.vo_wait()
        qm = serif("?", 60, RED_INK, bold=True).move_to(P(1.45, 0.5))
        line("Lovelace found a way to make it stop growing.", Indicate(piles[-1], color=RED_INK), FadeIn(qm),
             run_time=1.0)
        self.vo_wait()
        al_b = victorian_cameo(0.5).move_to(P(0, 1.45))
        qm2 = serif("?", 54, RED_INK, bold=True).next_to(al_b, RIGHT, buff=0.2)
        line("What was it? And why do historians still argue about who did the mathematics?",
             FadeOut(VGroup(piles, labs, cards_l, qm, job)), FadeIn(al_b), FadeIn(qm2), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Ada Lovelace's Note G", 18, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 0.6)).set_z_index(6)
        self.wait(0.6)
        line("The full story is on the channel.", FadeOut(al_b), FadeOut(qm2), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.2)
