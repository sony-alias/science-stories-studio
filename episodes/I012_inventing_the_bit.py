"""I012 Inventing the Bit, a Science Stories episode.

Story after Jimmy Soni and Rob Goodman, A Mind at Play (Simon & Schuster, 2017), told in our own words.
Facts checked against Shannon's own papers, "A Mathematical Theory of Communication" (Bell System Technical
Journal, July and October 1948) and "Prediction and Entropy of Printed English" (BSTJ, January 1951), MacTutor,
John Horgan's IEEE Spectrum profile, Scientific American, RFC 1951, Schneider and Stephens (1990), John D. Cook on
Voyager's codes, Costello and Forney (2006) and Scheibner, Smith and Bialek (2025).
Script and sources: episodes/I012_script.md

Every number on screen is computed below and asserted at render time: the halvings of the card game, the surprise of
each outcome (log2 of one over its chance), the bent coin's entropy, the binary entropy curve, the compressed length
of a thousand flips and log2 27. The guess counts under the example sentence are an illustration (labelled), not
Shannon's data; his own figure (79 of 102 right on the first guess) is quoted from the 1951 paper.

Render:  manim -qh --frame_rate 30 --disable_caching episodes/I012_inventing_the_bit.py InventingTheBit
Then:    scripts/finish_video.sh media/videos/I012_inventing_the_bit/1080p30/InventingTheBit.mp4 out/I012_inventing_the_bit.mp4
Thumb:   manim -qh -s episodes/I012_inventing_the_bit.py InventingTheBitThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 --disable_caching episodes/I012_inventing_the_bit.py InventingTheBitShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

wof.VOICE_SPEED = 0.9          # owner's reviews: slower, clearer narration

PRONOUNCE.update({
    "Shannon's": "ʃˈænənz",
    "coin's": "kˈɔɪnz",
    "today's": "tədˈeɪz",
    "John Tukey": "dʒˈɑːn tˈuːki",
    "John von Neumann": "dʒˈɑːn vɑːn nˈɔɪmən",
    "the letter Q": "ðə lˈɛɾɚ kjˈuː",
    "the letter U": "ðə lˈɛɾɚ jˈuː",
    "gzip": "dʒˈiːzˌɪp",
})

# ---------------- the numbers behind the pictures ----------------
P_TAILS = 0.1                                   # the bent coin: tails one time in ten


def surprise(p):
    """Shannon's surprise of an outcome with chance p, in bits."""
    return float(np.log2(1.0 / p))


def H2(p):
    """Entropy of a two-outcome source, in bits."""
    if p <= 0 or p >= 1:
        return 0.0
    return float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))


S_HEADS, S_TAILS, H_COIN = surprise(1 - P_TAILS), surprise(P_TAILS), H2(P_TAILS)
assert abs(np.log2(8) - 3) < 1e-12 and abs(np.log2(16) - 4) < 1e-12          # 8 cards: 3 questions; 16: 4
assert surprise(0.5) == 1 and surprise(0.25) == 2 and surprise(0.125) == 3   # one in two, four, eight
assert 3.3 < S_TAILS < 3.35                                                   # 'about three and a third bits'
assert 0.14 < S_HEADS < 0.16                                                  # 'a small fraction of a bit'
assert 0.46 < H_COIN < 0.48                                                   # 'just under half a bit'
assert H2(0.5) == 1.0 and H2(0.0) == 0.0                                      # fair coin 1 bit; certain coin 0
assert 465 < 1000 * H_COIN < 475                                              # 'about four hundred and seventy'
assert 4.75 < np.log2(27) < 4.76                                              # 27 symbols: 'almost five bits'

# fifty flips with exactly five tails, so the running average lands on the coin's entropy
FLIPS = ["H"] * 50
for _i in (6, 15, 27, 36, 44):
    FLIPS[_i] = "T"
assert FLIPS.count("T") == 5
assert abs(np.mean([S_TAILS if f == "T" else S_HEADS for f in FLIPS]) - H_COIN) < 1e-12

# illustration of the guessing game (not Shannon's data): guesses needed for each symbol
GUESS_TEXT = "SNOW IN THE DESERT"
GUESS_N = [4, 3, 1, 2, 1, 5, 1, 1, 2, 1, 1, 1, 6, 2, 1, 1, 1, 1]
assert len(GUESS_TEXT) == len(GUESS_N)


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def subtitle_group(text):
    shown = strip_pauses(text).replace("'", "’")
    lines = wrap_two(shown) if NARRATE else [shown]
    new = VGroup(*[serif(l, 22, FADED, italic=True) for l in lines]).arrange(DOWN, buff=0.06)
    if new.width > 12.6:
        new.scale_to_fit_width(12.6)
    new.move_to([0, -3.33 if len(lines) == 1 else -3.2, 0])
    return new


def card(*rows, pad=0.24, rot=0.0):
    return ink_card(VGroup(*rows).arrange(DOWN, buff=0.08), pad=pad, rot=rot)


def person(name, years, scale=0.6):
    c = cameo("modern", scale)
    c[2][1][0].set_fill(opacity=0)          # clean-shaven
    lab = serif(name, 22, INK).next_to(c, DOWN, buff=0.12)
    sub = note(years, 15).next_to(lab, DOWN, buff=0.04)
    return VGroup(c, lab, sub)


# ---------------- drawings ----------------
def unicycle_rider(scale=1.0):
    """A stylised rider on a unicycle (silhouette, not a likeness)."""
    wheel = Circle(radius=0.38, stroke_color=INK, stroke_width=3)
    spokes = VGroup(*[Line(ORIGIN, P(0.36 * np.cos(a), 0.36 * np.sin(a)), stroke_color=INK, stroke_width=1.2)
                      for a in np.linspace(0, TAU, 8, endpoint=False)])
    post = Line(P(0, 0), P(0, 0.85), stroke_color=INK, stroke_width=4)
    seat = RoundedRectangle(corner_radius=0.05, width=0.34, height=0.08, fill_color=INK, fill_opacity=1,
                            stroke_width=0).move_to(P(0, 0.88))
    body = VMobject(fill_color=INK, fill_opacity=1, stroke_width=0).set_points_smoothly(
        [P(-0.14, 0.9), P(-0.16, 1.4), P(-0.06, 1.75), P(0.12, 1.72), P(0.17, 1.4), P(0.14, 0.9), P(-0.14, 0.9)])
    head = Circle(radius=0.15, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(0.02, 1.95))
    arms = VGroup(Line(P(-0.08, 1.6), P(-0.42, 1.85), stroke_color=INK, stroke_width=4),
                  Line(P(0.1, 1.6), P(0.44, 1.85), stroke_color=INK, stroke_width=4))
    legs = VGroup(Line(P(-0.06, 0.92), P(-0.12, 0.1), stroke_color=INK, stroke_width=4),
                  Line(P(0.08, 0.92), P(0.14, -0.1), stroke_color=INK, stroke_width=4))
    return VGroup(VGroup(wheel, spokes), post, seat, legs, body, head, arms).scale(scale)


def pole(h=2.2):
    return VGroup(Line(P(0, 0), P(0, h), stroke_color=INK, stroke_width=4),
                  Line(P(-0.35, h - 0.15), P(0.35, h - 0.15), stroke_color=INK, stroke_width=3))


def balance_scale():
    base = Polygon(P(-0.5, -1.2), P(0.5, -1.2), P(0.2, -1.0), P(-0.2, -1.0), fill_color="#bfa979",
                   fill_opacity=1, stroke_color=INK, stroke_width=2)
    col = Line(P(0, -1.0), P(0, 0.6), stroke_color=INK, stroke_width=4)
    beam = Line(P(-1.6, 0.6), P(1.6, 0.6), stroke_color=INK, stroke_width=4)
    pans = VGroup()
    for sx in (-1, 1):
        x = 1.5 * sx
        pans.add(VGroup(Line(P(x, 0.6), P(x - 0.45, -0.2), stroke_color=SEPIA, stroke_width=1.5),
                        Line(P(x, 0.6), P(x + 0.45, -0.2), stroke_color=SEPIA, stroke_width=1.5),
                        ArcBetweenPoints(P(x - 0.55, -0.2), P(x + 0.55, -0.2), angle=PI * 0.7,
                                         stroke_color=INK, stroke_width=3)))
    return VGroup(base, col, beam, pans)


def parcel(w=0.9, h=0.6):
    box = Rectangle(width=w, height=h, fill_color="#c9ad7c", fill_opacity=1, stroke_color=INK, stroke_width=2)
    tie = VGroup(Line(box.get_top(), box.get_bottom(), stroke_color=RED_INK, stroke_width=2),
                 Line(box.get_left(), box.get_right(), stroke_color=RED_INK, stroke_width=2))
    return VGroup(box, tie)


def envelope(w=0.9, h=0.58):
    r = Rectangle(width=w, height=h, fill_color="#f4ead4", fill_opacity=1, stroke_color=INK, stroke_width=2)
    flap = VGroup(Line(P(-w / 2, h / 2), P(0, 0), stroke_color=INK, stroke_width=1.4),
                  Line(P(w / 2, h / 2), P(0, 0), stroke_color=INK, stroke_width=1.4))
    return VGroup(r, flap)


def dunes(width=6.0):
    g = VGroup()
    for i, (amp, y, col) in enumerate([(0.25, -0.2, "#d8bf8a"), (0.35, -0.55, "#c9ad7c")]):
        xs = np.linspace(-width / 2, width / 2, 60)
        pts = [P(x, y + amp * np.sin(1.3 * x + i * 1.7) ** 2) for x in xs]
        pts += [P(width / 2, -0.9), P(-width / 2, -0.9)]
        g.add(VMobject(fill_color=col, fill_opacity=1, stroke_color=SEPIA, stroke_width=1.5)
              .set_points_as_corners(pts + [pts[0]]))
    return g


def sun(r=0.35):
    rays = VGroup(*[Line(P(0, r + 0.08), P(0, r + 0.28), stroke_color=SEPIA, stroke_width=2)
                    .rotate(a, about_point=ORIGIN) for a in np.linspace(0, TAU, 12, endpoint=False)])
    return VGroup(Circle(radius=r, fill_color="#e2c27a", fill_opacity=1, stroke_color=SEPIA, stroke_width=2), rays)


def snowflake(r=0.32, color=BLUE_INK):
    g = VGroup()
    for a in np.linspace(0, TAU, 6, endpoint=False):
        arm = VGroup(Line(ORIGIN, P(0, r), stroke_color=color, stroke_width=2.5),
                     Line(P(0, r * 0.6), P(-0.09, r * 0.78), stroke_color=color, stroke_width=2),
                     Line(P(0, r * 0.6), P(0.09, r * 0.78), stroke_color=color, stroke_width=2))
        g.add(arm.rotate(a, about_point=ORIGIN))
    return g


def playing_card(face_up=False, w=0.72, h=1.02):
    back = RoundedRectangle(corner_radius=0.07, width=w, height=h, fill_color="#c9ad7c" if not face_up else "#f7efdc",
                            fill_opacity=1, stroke_color=INK, stroke_width=2)
    g = VGroup(back)
    if face_up:
        d = Square(0.28, fill_color=RED_INK, fill_opacity=1, stroke_width=0).rotate(PI / 4)
        g.add(d)
    else:
        inner = RoundedRectangle(corner_radius=0.05, width=w - 0.14, height=h - 0.14, stroke_color=SEPIA,
                                 stroke_width=1.2)
        hatch = VGroup(*[Line(P(-w / 2 + 0.1, -h / 2 + 0.1 + 0.11 * i), P(w / 2 - 0.1, -h / 2 + 0.1 + 0.11 * i + 0.25),
                              stroke_color=SEPIA, stroke_width=0.8, stroke_opacity=0.6) for i in range(7)])
        g.add(inner, hatch)
    return g


def coin(letter="H", r=0.42, bent=False, color=INK):
    c = Circle(radius=r, fill_color="#d8bf8a", fill_opacity=1, stroke_color=color, stroke_width=3)
    ring = Circle(radius=r - 0.07, stroke_color=SEPIA, stroke_width=1.2)
    t = serif(letter, int(60 * r), color, bold=True).move_to(c)
    g = VGroup(c, ring, t)
    if bent:
        g.stretch(0.86, 0).rotate(-0.15)
    return g


def relay_switch(on=False):
    a = Dot(P(-0.5, 0), radius=0.07, color=INK)
    b = Dot(P(0.5, 0), radius=0.07, color=INK)
    lever = Line(P(-0.5, 0), P(0.5, 0) if on else P(0.35, 0.45), stroke_color=INK, stroke_width=4)
    return VGroup(a, b, lever)


def lamp(on=False):
    bulb = Circle(radius=0.26, fill_color="#f2d27a" if on else PAPER_DARK, fill_opacity=1, stroke_color=INK,
                  stroke_width=2)
    g = VGroup(bulb)
    if on:
        g.add(*[Line(P(0, 0.34), P(0, 0.48), stroke_color=SEPIA, stroke_width=2).rotate(a, about_point=ORIGIN)
                for a in np.linspace(-1.0, 1.0, 5)])
    return g


def letter_tile(ch, size=0.5, color=INK, fill="#f4ead4"):
    sq = RoundedRectangle(corner_radius=0.05, width=size, height=size, fill_color=fill, fill_opacity=1,
                          stroke_color=INK, stroke_width=1.4)
    t = serif("·" if ch == " " else ch, int(size * 56), color, bold=True).move_to(sq)
    return VGroup(sq, t)


def hatched_rect(w, h, color=SEPIA, step=0.12, fill="#e8dcbf"):
    r = Rectangle(width=w, height=h, fill_color=fill, fill_opacity=1, stroke_color=INK, stroke_width=1.6)
    lines = VGroup()
    x = -w / 2 - h
    while x < w / 2:
        x0, x1 = max(x, -w / 2), min(x + h, w / 2)
        if x1 > x0:
            lines.add(Line(P(x0, -h / 2 + (x0 - x)), P(x1, -h / 2 + (x1 - x)), stroke_color=color, stroke_width=0.8,
                           stroke_opacity=0.7))
        x += step
    return VGroup(r, lines)


def voyager(scale=1.0):
    dish = ArcBetweenPoints(P(-0.6, 0.2), P(0.6, 0.2), angle=-PI * 0.55, fill_color="#e8dcbf", fill_opacity=1,
                            stroke_color=INK, stroke_width=2.5)
    rim = Line(P(-0.6, 0.2), P(0.6, 0.2), stroke_color=INK, stroke_width=2)
    feed = Line(P(0, 0.2), P(0, 0.62), stroke_color=INK, stroke_width=1.5)
    bus = Polygon(P(-0.3, -0.28), P(0.3, -0.28), P(0.38, -0.08), P(-0.38, -0.08), fill_color="#bfa979",
                  fill_opacity=1, stroke_color=INK, stroke_width=2)
    boom = Line(P(0.3, -0.2), P(1.25, -0.55), stroke_color=INK, stroke_width=1.5)
    rtg = Line(P(-0.3, -0.2), P(-0.95, -0.6), stroke_color=INK, stroke_width=3)
    return VGroup(boom, rtg, bus, dish, rim, feed).scale(scale)


def phone(w=1.7, h=3.1):
    body = RoundedRectangle(corner_radius=0.22, width=w, height=h, fill_color="#3b2a1a", fill_opacity=1,
                            stroke_color=INK, stroke_width=2)
    screen = RoundedRectangle(corner_radius=0.12, width=w - 0.2, height=h - 0.4, fill_color="#f4ead4",
                              fill_opacity=1, stroke_width=0)
    return VGroup(body, screen)


class InventingTheBit(NarratedScene):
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

        def rest(minimum=0.3):
            return max(minimum, self._vo_end - self.renderer.time - 0.05)

        def done():
            self.vo_wait()

        # ================= title =================
        series = spaced("Science Stories", 22).move_to([0, 1.8, 0])
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        title = serif("Inventing the Bit", 58).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how Claude Shannon learned to weigh a message", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Jimmy Soni and Rob Goodman, A Mind at Play (2017)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. Inventing the bit.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= hook: Bell Labs, 1948 =================
        place = card(spaced("1948", 16, SEPIA), serif("Bell Labs, New Jersey", 26, INK)).move_to(P(-4.4, 2.6))
        line("New Jersey, 1948.", FadeIn(place, shift=DOWN * 0.1), run_time=1.0)
        done()
        sh = person("Claude Shannon", "1916 to 2001", 0.7).move_to(P(-4.4, -0.3))
        sil = note("silhouette stylised", 14).next_to(sh, DOWN, buff=0.1)
        line("Claude Shannon is a thirty-two-year-old mathematician at Bell Labs, the research laboratory of the "
             "American telephone company.", FadeIn(sh, shift=UP * 0.1), FadeIn(sil), run_time=1.2)
        done()
        rider = unicycle_rider(1.0).move_to(P(1.2, -0.3))
        ux = ValueTracker(0.0)
        rider_base = rider.get_center()
        balls = VGroup(*[Dot(radius=0.07, color=RED_INK) for _ in range(3)])
        jt = ValueTracker(0.0)

        def place_balls(m):
            c = rider.get_center() + P(0.0, 1.0)
            for i, b in enumerate(m):
                ph = (jt.get_value() + i / 3) % 1.0
                x = 0.45 * np.cos(PI * ph) if ph < 1 else 0
                b.move_to(c + P(-0.45 + 0.9 * ph, 0.55 * np.sin(PI * ph)))
        balls.add_updater(place_balls)

        def ride(m):
            m.move_to(rider_base + P(ux.get_value(), 0.0))
            m[0].rotate(-0.12, about_point=m[0].get_center())
        rider.add_updater(ride)
        hall = Line(P(-1.2, -1.32), P(5.8, -1.32), stroke_color=SEPIA, stroke_width=2)
        r_lab = note("a unicycle in the halls (stylised)", 15).move_to(P(3.2, -1.65))
        line("Colleagues remembered him riding a unicycle through the halls, sometimes juggling as he went.",
             FadeIn(rider), FadeIn(balls), Create(hall), FadeIn(r_lab), ux.animate.set_value(0.6),
             jt.animate.set_value(0.6), run_time=1.0, rate_func=linear)
        self.play(ux.animate.set_value(3.2), jt.animate.set_value(4.0), run_time=rest(2.0), rate_func=linear)
        done()
        rider.clear_updaters()
        balls.clear_updaters()
        self.play(FadeOut(VGroup(rider, balls, hall, r_lab)), run_time=0.6)

        # telephone lines carrying pulses
        poles = VGroup(*[pole().move_to(P(x, 0.2)) for x in (-0.6, 2.4, 5.4)])
        wires = VGroup(*[ArcBetweenPoints(P(xa, 1.15), P(xb, 1.15), angle=0.25, stroke_color=INK, stroke_width=1.6)
                         for xa, xb in ((-0.6, 2.4), (2.4, 5.4))])
        pt = ValueTracker(0.0)
        pulses = VGroup(*[Dot(radius=0.06, color=RED_INK) for _ in range(6)])

        def move_pulses(m):
            for i, d in enumerate(m):
                s = (pt.get_value() + i / 6) % 1.0
                w = wires[0] if s < 0.5 else wires[1]
                d.move_to(w.point_from_proportion((s % 0.5) * 2))
        pulses.add_updater(move_pulses)
        line("His company moved messages for a living, along wires and through the air.", FadeIn(poles),
             Create(wires), FadeIn(pulses), pt.animate.set_value(0.3), run_time=1.2, rate_func=linear)
        self.play(pt.animate.set_value(1.5), run_time=rest(0.6), rate_func=linear)
        done()
        line("Everyone talked about information.", pt.animate.set_value(2.0), run_time=rest(1.0), rate_func=linear)
        done()
        q = serif("how much?", 34, RED_INK, italic=True).move_to(P(2.4, 2.6))
        line("But nobody could say how much of it a message really held.", FadeIn(q, scale=1.2),
             pt.animate.set_value(2.6), run_time=rest(1.0), rate_func=linear)
        done()
        pulses.clear_updaters()
        self.play(clear(), FadeOut(VGroup(poles, wires, pulses, q, place, sh, sil)), run_time=0.8)

        # ================= the scale =================
        sc = balance_scale().move_to(P(-2.2, 0.2))
        pc = parcel().next_to(sc[3][0][2], UP, buff=-0.02)
        weight = card(serif("1.2 kg", 24, INK), note("so it costs this much to send", 14)).move_to(P(2.6, 1.2))
        line("Think of a parcel at the post office.", FadeIn(sc), FadeIn(pc, shift=DOWN * 0.3), run_time=1.0)
        done()
        line("You put it on a scale, and the weight tells you what it will cost to send.",
             FadeIn(weight, shift=LEFT * 0.2), run_time=1.0)
        done()
        env = envelope().move_to(pc)
        weight2 = card(serif("? bits", 24, RED_INK), note("how much information?", 14)).move_to(weight)
        line("Shannon wanted a scale like that for messages.", ReplacementTransform(pc, env),
             ReplacementTransform(weight, weight2), run_time=1.2)
        done()
        line("So what would you weigh?", run_time=0.8)
        done()
        self.wait(0.7)
        count = VGroup(*[letter_tile(c, 0.42) for c in "HELLO"]).arrange(RIGHT, buff=0.06).move_to(P(2.6, -0.8))
        count_l = note("count the letters?", 16).next_to(count, DOWN, buff=0.15)
        line("The obvious answer is to count the letters.", FadeIn(count, lag_ratio=0.2), FadeIn(count_l),
             run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(sc, env, weight2, count, count_l)), run_time=0.7)

        # ================= the desert forecast =================
        ds = dunes(12.6).move_to(P(0, -1.55))
        s1 = sun().move_to(P(-3.4, 1.5))
        line("But picture a town in the middle of a desert, where a friend sends you the forecast each morning.",
             FadeIn(ds, shift=UP * 0.2), FadeIn(s1), run_time=1.4)
        done()
        m1 = card(note("this morning:", 14), serif("SUNNY", 34, INK, bold=True)).move_to(P(-3.4, -0.1))
        line("One morning it says sunny.", FadeIn(m1, shift=DOWN * 0.1), Rotate(s1[1], PI / 6), run_time=1.0)
        done()
        line("You learn almost nothing. You knew that already.", m1.animate.set_opacity(0.55), run_time=0.8)
        done()
        flakes = VGroup(*[snowflake(0.16).move_to(P(1.6 + 0.8 * (i % 5), 2.4 - 0.5 * (i // 5))) for i in range(10)])
        m2 = card(note("this morning:", 14), serif("SNOW", 34, BLUE_INK, bold=True)).move_to(P(3.4, -0.1))
        line("Another morning it says snow.", FadeIn(m2, shift=DOWN * 0.1),
             LaggedStart(*[FadeIn(f, shift=DOWN * 0.4) for f in flakes], lag_ratio=0.1), run_time=1.4)
        done()
        line("That is real news.", flakes.animate.shift(DOWN * 0.5), run_time=rest(0.8))
        done()
        n1 = note("5 letters", 18, INK).next_to(m1, DOWN, buff=0.15)
        n2 = note("4 letters", 18, INK).next_to(m2, DOWN, buff=0.15)
        b1 = Rectangle(width=0.4, height=0.2, fill_color=SEPIA, fill_opacity=0.8, stroke_width=0)
        b2 = Rectangle(width=0.4, height=1.6, fill_color=RED_INK, fill_opacity=0.8, stroke_width=0)
        b1.next_to(m1, RIGHT, buff=0.35).align_to(m1, DOWN)
        b2.next_to(m2, LEFT, buff=0.35).align_to(m2, DOWN)
        bl = note("news, qualitative", 13).move_to(P(0, -0.95))
        line("Five letters against four, yet the shorter word tells you far more.", FadeIn(n1), FadeIn(n2),
             m1.animate.set_opacity(1), GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(bl), run_time=1.2)
        done()
        xx = Cross(VGroup(n1, n2), stroke_color=RED_INK, stroke_width=4).scale(0.3)
        line("So counting letters is not the answer.", Create(xx), run_time=0.8)
        done()
        self.play(clear(), FadeOut(VGroup(ds, s1, m1, m2, flakes, n1, n2, b1, b2, bl, xx)), run_time=0.8)

        # ================= meaning set aside =================
        mean_w = serif("meaning", 44, INK, italic=True).move_to(P(0, 0.4))
        strike = Line(mean_w.get_left() + LEFT * 0.15, mean_w.get_right() + RIGHT * 0.15, stroke_color=RED_INK,
                      stroke_width=5)
        line("Shannon made a bold choice. He set meaning aside.", FadeIn(mean_w), run_time=0.8)
        self.play(Create(strike), run_time=0.6)
        self.play(VGroup(mean_w, strike).animate.set_opacity(0.0).shift(DOWN * 0.3), run_time=rest(0.5))
        done()
        self.remove(mean_w, strike)
        quote = card(note("“These semantic aspects of communication", 24, INK),
                     note("are irrelevant to the engineering problem.”", 24, INK),
                     note("C. E. Shannon, A Mathematical Theory of Communication, 1948", 15)).move_to(P(0, 1.6))
        line("In his paper, he wrote that the meaning of a message is irrelevant to the engineering problem.",
             FadeIn(quote, shift=UP * 0.1), run_time=1.0)
        done()
        msgs = VGroup(*[card(serif(w, 20, INK)) for w in ("SUNNY", "CLOUDY", "WINDY", "RAIN", "SNOW")]) \
            .arrange(RIGHT, buff=0.3).move_to(P(0, -0.8))
        sel = SurroundingRectangle(msgs[4], color=RED_INK, stroke_width=3, buff=0.06)
        sel_l = note("chosen from a set of possible messages", 16, RED_INK).next_to(msgs, DOWN, buff=0.25)
        line("What matters is that the message was chosen from a set of possible messages.",
             LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in msgs], lag_ratio=0.15), run_time=rest(1.5))
        self.play(Create(sel), FadeIn(sel_l), run_time=0.6)
        done()
        line("Information is about how many possibilities the message rules out.",
             *[msgs[i].animate.set_opacity(0.25) for i in range(4)], run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(quote, msgs, sel, sel_l)), run_time=0.7)

        # ================= the card game =================
        cards = VGroup(*[playing_card() for _ in range(8)]).arrange(RIGHT, buff=0.25).move_to(P(0, 0.9))
        SECRET = 5
        line("To see what that means, play a game.",
             LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cards], lag_ratio=0.1), run_time=rest(1.2))
        done()
        line("I pick one of eight cards, and you may ask only yes-or-no questions.",
             Indicate(cards[SECRET], color=SEPIA, scale_factor=1.08), run_time=rest(1.2))
        done()
        qcount = VGroup(note("questions asked:", 20, INK), Integer(0, color=RED_INK, font_size=40)) \
            .arrange(RIGHT, buff=0.2).move_to(P(0, -1.3))
        line("How many questions do you need?", FadeIn(qcount), run_time=0.8)
        done()
        self.wait(0.7)
        half = Brace(cards[:4], UP, color=SEPIA)
        half_l = note("in the left half?  no", 18, INK).next_to(half, UP, buff=0.08)
        line("Ask whether it is in the left half. Whatever I answer, four cards are gone.", GrowFromCenter(half),
             FadeIn(half_l), run_time=1.0)
        self.play(*[cards[i].animate.set_opacity(0.18) for i in range(4)], qcount[1].animate.set_value(1),
                  run_time=rest(0.8))
        done()
        half2 = Brace(cards[4:6], UP, color=SEPIA)
        half2_l = note("in these two?  yes", 18, INK).next_to(half2, UP, buff=0.08)
        line("Ask again, and only two remain.", FadeOut(half), FadeOut(half_l), GrowFromCenter(half2),
             FadeIn(half2_l), run_time=0.8)
        self.play(*[cards[i].animate.set_opacity(0.18) for i in (6, 7)], qcount[1].animate.set_value(2),
                  run_time=rest(0.5))
        done()
        face = playing_card(face_up=True).move_to(cards[SECRET])
        line("One more question, and you have it.", FadeOut(half2), FadeOut(half2_l),
             cards[4].animate.set_opacity(0.18), qcount[1].animate.set_value(3), run_time=0.8)
        self.play(Transform(cards[SECRET], face), run_time=rest(0.5))
        done()
        three = MathTex(r"8 \;\to\; 4 \;\to\; 2 \;\to\; 1", font_size=44, color=INK).move_to(P(0, -2.25))
        line("Three questions for eight cards.", Write(three), run_time=1.0)
        done()
        self.play(FadeOut(VGroup(cards, three)), qcount[1].animate.set_value(0), run_time=0.6)
        cards16 = VGroup(*[playing_card(w=0.5, h=0.72) for _ in range(16)]).arrange(RIGHT, buff=0.12) \
            .move_to(P(0, 0.9))
        line("With sixteen cards, you would need four. Each answer cuts the choices in half.",
             FadeIn(cards16, lag_ratio=0.05), run_time=1.0)
        for k, (a, b) in enumerate([(0, 8), (8, 12), (12, 14), (14, 15)]):
            self.play(*[cards16[i].animate.set_opacity(0.18) for i in range(a, b)],
                      qcount[1].animate.set_value(k + 1), run_time=0.55)
        done()
        self.play(clear(), FadeOut(VGroup(cards16, qcount)), run_time=0.6)

        # ================= the bit =================
        one = card(serif("one yes-or-no answer", 28, INK), note("between two equally likely choices", 18))
        one.move_to(P(0, 1.9))
        line("Shannon made that single answer his unit of information.", FadeIn(one, shift=DOWN * 0.1),
             run_time=1.0)
        done()
        yes_no = VGroup(card(serif("yes", 26, INK)), card(serif("no", 26, INK))).arrange(RIGHT, buff=1.6) \
            .move_to(P(0, 0.4))
        line("One yes-or-no choice, between two equally likely options.", FadeIn(yes_no, lag_ratio=0.3),
             run_time=1.0)
        done()
        bd = serif("binary digit", 48, INK).move_to(P(0, -0.9))
        line("He called it a binary digit.", FadeOut(yes_no), Write(bd), run_time=1.2)
        done()
        bit = serif("bit", 72, RED_INK, bold=True).move_to(P(0, -0.9))
        line("Or, more briefly, a bit.", ReplacementTransform(bd, bit), run_time=1.0)
        done()
        tk = note("“a word suggested by J. W. Tukey”   Shannon, 1948", 18, INK).next_to(bit, DOWN, buff=0.25)
        line("The short word was suggested by his colleague, John Tukey.", FadeIn(tk, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(FadeOut(VGroup(one, tk)), bit.animate.scale(0.6).move_to(P(0, 2.4)), run_time=0.7)
        sw_off = relay_switch(False).move_to(P(-1.6, 0.4))
        lp_off = lamp(False).move_to(P(1.4, 0.4))
        wire = VGroup(Line(P(-2.6, 0.4), sw_off[0].get_center(), stroke_color=INK, stroke_width=2),
                      Line(sw_off[1].get_center(), lp_off.get_left(), stroke_color=INK, stroke_width=2))
        digit = Integer(0, font_size=64, color=RED_INK).move_to(P(3.3, 0.4))
        line("And a switch that is either on or off can store exactly one bit.", FadeIn(sw_off), FadeIn(lp_off),
             Create(wire), FadeIn(digit), run_time=1.0)
        for k in range(2):
            self.play(Transform(sw_off, relay_switch(True).move_to(P(-1.6, 0.4))),
                      Transform(lp_off, lamp(True).move_to(P(1.4, 0.4))), digit.animate.set_value(1), run_time=0.45)
            self.wait(0.3)
            self.play(Transform(sw_off, relay_switch(False).move_to(P(-1.6, 0.4))),
                      Transform(lp_off, lamp(False).move_to(P(1.4, 0.4))), digit.animate.set_value(0), run_time=0.45)
            self.wait(0.2)
        done()
        self.play(FadeOut(VGroup(sw_off, lp_off, wire, digit)), run_time=0.5)
        rows = VGroup()
        for n in (2, 4, 8, 16):
            halv = r"\to".join(str(n >> k) for k in range(int(np.log2(n)) + 1))
            rows.add(VGroup(MathTex(rf"{n}\ \text{{choices}}", font_size=34, color=INK),
                            MathTex(halv, font_size=30, color=SEPIA),
                            MathTex(rf"{int(np.log2(n))}\ \text{{bit{'s' if n > 2 else ''}}}", font_size=34,
                                    color=RED_INK)))
        for r_ in rows:
            r_[0].move_to(P(-3.4, 0)); r_[1].move_to(P(0.2, 0)); r_[2].move_to(P(3.6, 0))
        rows.arrange(DOWN, buff=0.28).move_to(P(0, 0.4))
        for r_ in rows:
            r_[0].set_x(-3.4); r_[1].set_x(0.2); r_[2].set_x(3.6)
        line("To count the bits, count how many times you can halve the choices.",
             LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.2) for r_ in rows], lag_ratio=0.35), run_time=rest(2.0))
        done()
        lg = MathTex(r"\text{bits} = \log_2(\text{number of equal choices})", font_size=40, color=INK) \
            .move_to(P(0, -1.75))
        line("Mathematicians call that the logarithm, base two.", Write(lg), run_time=1.4)
        done()
        self.play(clear(), FadeOut(VGroup(bit, rows, lg)), run_time=0.7)

        # ================= surprise: the bent coin =================
        s2 = sun(0.28).move_to(P(-3.6, 1.9))
        fl2 = snowflake(0.28).move_to(P(3.6, 1.9))
        line("But in the desert, the choices were not equal.", FadeIn(s2), FadeIn(fl2), run_time=0.8)
        done()
        line("Sunny was almost certain. Snow was rare.", s2.animate.scale(1.6), fl2.animate.scale(0.6),
             run_time=1.0)
        done()
        line("Shannon's answer was to measure surprise.", run_time=0.8)
        done()
        self.play(FadeOut(VGroup(s2, fl2)), run_time=0.4)
        bc = coin("H", 0.6, bent=True).move_to(P(-4.6, 1.5))
        bc_l = note("a bent coin: heads 9 times in 10", 17, INK).next_to(bc, DOWN, buff=0.2)
        line("Picture a bent coin that lands heads nine times out of ten.", FadeIn(bc, shift=DOWN * 0.2),
             FadeIn(bc_l), run_time=1.0)
        self.play(Rotate(bc, TAU, about_point=bc.get_center()), run_time=rest(0.8))
        done()
        hc = coin("H", 0.42).move_to(P(-1.0, 1.5))
        hlab = note("shrug", 18, SEPIA).next_to(hc, DOWN, buff=0.15)
        line("When it lands heads, you shrug.", FadeIn(hc, shift=DOWN * 0.3), FadeIn(hlab), run_time=0.8)
        done()
        tc = coin("T", 0.42, color=RED_INK).move_to(P(2.2, 1.5))
        tlab = note("sit up!", 18, RED_INK).next_to(tc, DOWN, buff=0.15)
        line("When it lands tails, you sit up.", FadeIn(tc, shift=DOWN * 0.3), FadeIn(tlab),
             Indicate(tc, color=RED_INK), run_time=0.9)
        done()
        self.play(FadeOut(VGroup(hc, hlab, tc, tlab)), run_time=0.4)
        ladder = VGroup()
        for den, b in ((2, 1), (4, 2), (8, 3)):
            ladder.add(VGroup(MathTex(rf"\text{{chance }} \tfrac{{1}}{{{den}}}", font_size=34, color=INK),
                              MathTex(r"\to", font_size=34, color=SEPIA),
                              MathTex(rf"{b}\ \text{{bit{'s' if b > 1 else ''}}}", font_size=34, color=RED_INK))
                       .arrange(RIGHT, buff=0.3))
        ladder.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(1.4, 0.9))
        line("Shannon measured surprise in the same halvings.", run_time=0.8)
        done()
        line("An outcome with a one in two chance is worth one bit.", FadeIn(ladder[0], shift=RIGHT * 0.2),
             run_time=0.8)
        done()
        line("One in four is worth two bits. One in eight is worth three.", FadeIn(ladder[1], shift=RIGHT * 0.2),
             run_time=0.8)
        self.play(FadeIn(ladder[2], shift=RIGHT * 0.2), run_time=rest(0.6))
        done()
        sform = MathTex(r"\text{surprise} = \log_2 \frac{1}{\text{chance}}", font_size=38, color=INK) \
            .move_to(P(1.4, -0.85))
        self.play(Write(sform), run_time=1.0)
        # the two bars for the bent coin
        self.play(FadeOut(ladder), sform.animate.move_to(P(1.6, 2.5)), run_time=0.6)
        base_y = -1.9
        unit = 0.95
        bar_t = Rectangle(width=0.9, height=S_TAILS * unit, fill_color=RED_INK, fill_opacity=0.85, stroke_width=0)
        bar_t.move_to(P(3.2, base_y + S_TAILS * unit / 2))
        bar_h = Rectangle(width=0.9, height=S_HEADS * unit, fill_color=SEPIA, fill_opacity=0.85, stroke_width=0)
        bar_h.move_to(P(0.2, base_y + S_HEADS * unit / 2))
        ground = Line(P(-0.8, base_y), P(4.4, base_y), stroke_color=INK, stroke_width=2)
        lt = note(f"tails, 1 in 10: {S_TAILS:.2f} bits", 17, RED_INK).next_to(bar_t, LEFT, buff=0.25) \
            .align_to(bar_t, UP)
        lh = note(f"heads, 9 in 10: {S_HEADS:.2f} bits", 17, INK).next_to(bar_h, UP, buff=0.15)
        line("So the rare tails, at one in ten, is worth about three and a third bits.", Create(ground),
             GrowFromEdge(bar_t, DOWN), FadeIn(lt), run_time=1.2)
        done()
        line("And the common heads is worth only a small fraction of a bit.", GrowFromEdge(bar_h, DOWN),
             FadeIn(lh), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(bar_t, bar_h, ground, lt, lh, sform, bc, bc_l)), run_time=0.6)

        # ================= the running average =================
        strip = VGroup(*[letter_tile(f, 0.22, RED_INK if f == "T" else INK,
                                     fill="#f0d6cc" if f == "T" else "#f4ead4") for f in FLIPS])
        strip.arrange_in_grid(2, 25, buff=0.04).move_to(P(0.9, 2.0))
        ax = Axes(x_range=[0, 50, 10], y_range=[0, 1.2, 0.5], x_length=8.6, y_length=2.6,
                  axis_config={"color": INK, "stroke_width": 2, "include_tip": False},
                  y_axis_config={"numbers_to_include": [0, 0.5, 1], "font_size": 22,
                                 "decimal_number_config": {"num_decimal_places": 1, "color": INK}},
                  x_axis_config={"numbers_to_include": [10, 20, 30, 40, 50], "font_size": 22,
                                 "decimal_number_config": {"num_decimal_places": 0, "color": INK}}) \
            .move_to(P(0.9, -0.55))
        ax_x = note("flips", 16).next_to(ax.x_axis, DOWN, buff=0.35).align_to(ax.x_axis, RIGHT)
        ax_y = note("average surprise, bits", 16).next_to(ax.y_axis, UP, buff=0.12).shift(RIGHT * 0.9)
        surpr = [S_TAILS if f == "T" else S_HEADS for f in FLIPS]
        avg = np.cumsum(surpr) / np.arange(1, 51)
        nflip = ValueTracker(1.0)

        def avg_curve():
            n = max(1, int(nflip.get_value()))
            pts = [ax.c2p(i + 1, min(avg[i], 1.2)) for i in range(n)]
            m = VMobject(stroke_color=RED_INK, stroke_width=3)
            if len(pts) > 1:
                m.set_points_as_corners(pts)
            else:
                m.set_points_as_corners([pts[0], pts[0]])
            return m
        curve = always_redraw(avg_curve)
        cursor = always_redraw(lambda: SurroundingRectangle(strip[max(0, int(nflip.get_value()) - 1)],
                                                            color=RED_INK, buff=0.02, stroke_width=2))
        hline = DashedLine(ax.c2p(0, H_COIN), ax.c2p(50, H_COIN), stroke_color=SEPIA, stroke_width=2)
        hlab2 = note(f"{H_COIN:.2f} bits", 17, SEPIA).next_to(hline, RIGHT, buff=0.1)
        line("Now flip the coin again and again, and average the surprise.", FadeIn(strip[0]), Create(ax),
             FadeIn(ax_x), FadeIn(ax_y), FadeIn(curve), FadeIn(cursor), run_time=1.0)
        self.add(strip)
        self.play(nflip.animate.set_value(20), run_time=rest(1.0), rate_func=linear)
        done()
        line("Mostly small surprises, and now and then a big one.", nflip.animate.set_value(37), run_time=rest(1.5),
             rate_func=linear)
        done()
        line("The average settles just under half a bit per flip.", nflip.animate.set_value(50), Create(hline),
             FadeIn(hlab2), run_time=rest(1.5), rate_func=linear)
        done()
        hform = MathTex(r"H = -\sum_i p_i \log_2 p_i", font_size=44, color=RED_INK)
        hcard = ink_card(hform, pad=0.25).move_to(P(-4.3, 2.4))
        line("That average is what Shannon called entropy.", FadeOut(cursor), FadeIn(hcard, shift=DOWN * 0.1),
             run_time=1.0)
        done()
        self.play(FadeOut(VGroup(strip, ax, ax_x, ax_y, curve, hline, hlab2)), run_time=0.6)
        self.remove(curve, cursor)
        phys = card(note("“The form of H will be recognized as that of entropy", 20, INK),
                    note("as defined in certain formulations of statistical mechanics”", 20, INK),
                    note("Shannon, 1948", 14)).move_to(P(1.6, 0.6))
        line("The name comes from physics, where a formula of the same shape appears in the study of heat and gases.",
             FadeIn(phys, shift=UP * 0.1), run_time=1.0)
        done()
        story = card(spaced("a story told later", 14, SEPIA),
                     note("John von Neumann is said to have urged the word “entropy”", 18, INK),
                     note("as reported in J. Horgan, IEEE Spectrum, 1992", 13)).move_to(P(1.6, -1.6))
        line("A story told years later says the mathematician John von Neumann urged him to use it, because it "
             "would give him an edge in any debate.", FadeIn(story, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(phys, story)), hcard.animate.scale(0.8).move_to(P(4.6, 2.75)),
                  run_time=0.7)

        # ================= the entropy arch =================
        ax2 = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.1, 0.5], x_length=7.0, y_length=3.6,
                   axis_config={"color": INK, "stroke_width": 2, "include_tip": False},
                   x_axis_config={"numbers_to_include": [0, 0.5, 1], "font_size": 22,
                                  "decimal_number_config": {"num_decimal_places": 1, "color": INK}},
                   y_axis_config={"numbers_to_include": [0.5, 1], "font_size": 22,
                                  "decimal_number_config": {"num_decimal_places": 1, "color": INK}}) \
            .move_to(P(0.6, -0.15))
        ax2_x = note("chance of tails", 16).next_to(ax2.x_axis, DOWN, buff=0.4)
        ax2_y = note("entropy, bits per flip", 16).next_to(ax2.y_axis, UP, buff=0.12).shift(RIGHT * 0.9)
        pt2 = ValueTracker(0.0)
        arch = always_redraw(lambda: ax2.plot(H2, x_range=[1e-4, max(2e-4, pt2.get_value()), 0.004],
                                               color=RED_INK, stroke_width=4) if pt2.get_value() > 2e-4
                             else VMobject())
        dot = always_redraw(lambda: Dot(ax2.c2p(pt2.get_value(), H2(pt2.get_value())), radius=0.09,
                                        color=RED_INK))
        readout = always_redraw(lambda: VGroup(
            note(f"tails: {pt2.get_value():.2f}", 18, INK),
            note(f"entropy: {H2(pt2.get_value()):.2f} bits", 18, RED_INK)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.06)
            .move_to(P(-4.7, 0.9)))
        line("Now let the coin's bias change slowly, and watch the entropy.", Create(ax2), FadeIn(ax2_x),
             FadeIn(ax2_y), FadeIn(dot), FadeIn(readout), run_time=1.2)
        done()
        zero = note("always heads: 0 bits", 17, INK).next_to(ax2.c2p(0, 0), UR, buff=0.15)
        line("A coin that always lands heads tells you nothing at all. Zero bits.", FadeIn(zero), run_time=1.0)
        done()
        self.add(arch)
        line("As the coin gets fairer, the surprise grows.", pt2.animate.set_value(0.1), run_time=rest(1.0))
        ours = VGroup(Dot(ax2.c2p(0.1, H_COIN), radius=0.07, color=SEPIA),
                      note("our bent coin", 15, SEPIA).next_to(ax2.c2p(0.1, H_COIN), RIGHT, buff=0.18).shift(DOWN * 0.15))
        self.add(ours)
        self.play(pt2.animate.set_value(0.3), run_time=rest(0.5), rate_func=linear)
        done()
        peak = note("fair coin: 1 bit", 17, RED_INK).next_to(ax2.c2p(0.5, 1.0), UP, buff=0.12)
        line("A fair coin is the most uncertain coin there is. One full bit.", pt2.animate.set_value(0.5),
             run_time=1.2)
        self.play(FadeIn(peak), run_time=0.4)
        done()
        line("Every other coin lies somewhere on this arch.", pt2.animate.set_value(1.0), run_time=rest(1.5),
             rate_func=linear)
        done()
        arch.clear_updaters()
        dot.clear_updaters()
        readout.clear_updaters()
        self.play(clear(), FadeOut(VGroup(ax2, ax2_x, ax2_y, dot, readout, zero, ours, peak, arch)), run_time=0.7)

        # ================= the payoff: compression =================
        line("Here is why this matters.", run_time=0.8)
        done()
        line("Entropy is the true weight of a message.", Indicate(hcard, color=RED_INK, scale_factor=1.1),
             run_time=1.0)
        done()
        lim = VGroup(MathTex(r"\text{average bits per symbol} \;\ge\; H", font_size=42, color=INK)).move_to(P(0, 1.6))
        lim_l = note("no code can do better", 17, INK).next_to(lim, DOWN, buff=0.15)
        line("Shannon proved that no code can send a source in fewer bits than its entropy, on average.",
             Write(lim), FadeIn(lim_l), run_time=1.4)
        done()
        lim_l2 = note("and good codes come as close as you like", 17, RED_INK).next_to(lim_l, DOWN, buff=0.08)
        line("He also showed that codes can come as close to that limit as you like.", FadeIn(lim_l2), run_time=1.0)
        done()
        self.play(FadeOut(VGroup(lim, lim_l, lim_l2)), run_time=0.5)
        full = hatched_rect(10.0, 0.6).move_to(P(0, 0.9))
        full_l = note("1,000 flips, written plainly: 1,000 bits", 18, INK).next_to(full, UP, buff=0.15)
        line("A thousand flips of our bent coin do not need a thousand bits.", FadeIn(full), FadeIn(full_l),
             run_time=1.0)
        done()
        small = Rectangle(width=10.0 * H_COIN, height=0.6, fill_color=RED_INK, fill_opacity=0.8,
                          stroke_color=INK, stroke_width=1.6).align_to(full, LEFT).move_to(P(0, -0.6), coor_mask=[0, 1, 0])
        small_l = note(f"coded near the entropy: about {round(1000 * H_COIN, -1):.0f} bits", 18, RED_INK) \
            .next_to(small, DOWN, buff=0.15).align_to(small, LEFT)
        line("About four hundred and seventy will do.", TransformFromCopy(full[0], small), FadeIn(small_l),
             run_time=1.4)
        done()
        sq = VGroup(Arrow(P(5.6, -0.6), P(-0.4, -0.6), buff=0, color=SEPIA, stroke_width=3, tip_length=0.2)) \
            .next_to(small, RIGHT, buff=0.2)
        line("The predictable part can be squeezed out.", GrowArrow(sq[0]), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(full, full_l, small, small_l, sq, hcard)), run_time=0.7)

        # ================= English =================
        abc = VGroup(*[letter_tile(c, 0.5) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ "]).arrange_in_grid(3, 9, buff=0.08) \
            .move_to(P(-2.6, 0.9))
        abc_l = MathTex(r"\log_2 27 \approx " + f"{np.log2(27):.2f}" + r"\ \text{bits}", font_size=38,
                        color=RED_INK).next_to(abc, DOWN, buff=0.3)
        line("Then Shannon put English itself on the scale.", FadeIn(abc, lag_ratio=0.03), run_time=1.2)
        done()
        line("With twenty-six letters and a space, a truly random letter would carry almost five bits.",
             Write(abc_l), run_time=1.2)
        done()
        qu = VGroup(letter_tile("Q", 0.8, RED_INK), Arrow(LEFT, RIGHT, color=SEPIA, stroke_width=3),
                    letter_tile("U", 0.8, INK)).arrange(RIGHT, buff=0.2).move_to(P(3.6, 0.9))
        line("But English is not random. After the letter Q, you can almost bet on the letter U.",
             abc[16].animate.set_fill("#f0d6cc"), FadeIn(qu, shift=LEFT * 0.2), run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(abc, abc_l, qu)), run_time=0.6)

        # the guessing game
        line("To measure how predictable it is, Shannon invented a game.", run_time=0.8)
        done()
        book = VGroup(Rectangle(width=1.4, height=1.0, fill_color="#c9ad7c", fill_opacity=1, stroke_color=INK,
                                stroke_width=2),
                      Line(P(0, -0.5), P(0, 0.5), stroke_color=INK, stroke_width=2)).move_to(P(-5.3, 1.9))
        tiles = VGroup(*[letter_tile(c, 0.55) for c in GUESS_TEXT]).arrange(RIGHT, buff=0.06).move_to(P(0.6, 1.0))
        covers = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.55, height=0.55, fill_color="#8b6a44",
                                           fill_opacity=1, stroke_color=INK, stroke_width=1.4).move_to(t)
                          for t in tiles])
        line("Take a sentence from a book, and hide it from a friend.", FadeIn(book), FadeIn(covers, lag_ratio=0.04),
             run_time=1.2)
        done()
        nums = VGroup(*[Integer(n, font_size=30, color=SEPIA if n == 1 else RED_INK).next_to(tiles[i], DOWN,
                                                                                           buff=0.18)
                        for i, n in enumerate(GUESS_N)])
        ill = note("illustration, not Shannon’s data", 15).next_to(tiles, UP, buff=0.25).align_to(tiles, RIGHT)
        line("They guess it one letter at a time. When they are wrong, they guess again.", FadeIn(ill),
             run_time=0.8)
        for i in range(4):
            self.add(tiles[i])
            self.play(FadeOut(covers[i]), FadeIn(nums[i], shift=UP * 0.1), run_time=0.45)
        done()
        line("You write down how many guesses each letter took.", run_time=0.6)
        for i in range(4, 10):
            self.add(tiles[i])
            self.play(FadeOut(covers[i]), FadeIn(nums[i], shift=UP * 0.1), run_time=0.3)
        done()
        line("Most letters fall on the first guess.", run_time=0.6)
        for i in range(10, len(GUESS_TEXT)):
            self.add(tiles[i])
            self.play(FadeOut(covers[i]), FadeIn(nums[i], shift=UP * 0.1), run_time=0.22)
        self.play(*[Indicate(nums[i], color=SEPIA) for i, n in enumerate(GUESS_N) if n == 1], run_time=rest(0.6))
        done()
        stat = card(serif("79 of 102", 34, RED_INK, bold=True), note("right on the first guess, in one of his runs", 17, INK),
                    note("Shannon, Prediction and Entropy of Printed English, 1951", 13)).move_to(P(-3.0, -1.4))
        line("In one of his runs, the right letter came on the first try seventy-nine times out of a hundred and two.",
             FadeIn(stat, shift=UP * 0.1), run_time=1.0)
        done()
        betty = card(note("“… Mrs. Mary E. Shannon and to Dr. B. M. Oliver", 17, INK),
                     note("for help with the experimental work”", 17, INK),
                     note("Shannon, 1951, acknowledgment", 13)) \
            .move_to(P(3.4, -1.4))
        line("His wife, Betty, helped with the experiments.", FadeIn(betty, shift=UP * 0.1), run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(book, tiles, nums, ill, stat, betty)), run_time=0.7)

        # result: about one bit per letter
        bw = 1.9
        b_rand = Rectangle(width=bw * np.log2(27), height=0.55, fill_color=SEPIA, fill_opacity=0.7,
                           stroke_color=INK, stroke_width=1.5)
        b_eng = Rectangle(width=bw * 1.0, height=0.55, fill_color=RED_INK, fill_opacity=0.85, stroke_color=INK,
                          stroke_width=1.5)
        b_rand.move_to(P(0, 1.6)).align_to(P(-4.5, 0), LEFT)
        b_eng.move_to(P(0, 0.4)).align_to(P(-4.5, 0), LEFT)
        l_rand = note("random letters: 4.75 bits each", 18, INK).next_to(b_rand, UP, buff=0.1).align_to(b_rand, LEFT)
        l_eng = note("English, long stretches: about 1 bit per letter (Shannon’s estimate)", 18, RED_INK) \
            .next_to(b_eng, UP, buff=0.1).align_to(b_eng, LEFT)
        self.add(b_rand, l_rand)
        line("When the guesser could see a long stretch of text, Shannon's estimate came to roughly one bit per "
             "letter.", FadeIn(b_rand), FadeIn(l_rand), TransformFromCopy(b_rand, b_eng), FadeIn(l_eng),
             run_time=1.6)
        done()
        quarters = VGroup(Rectangle(width=1.2, height=0.7, fill_color=RED_INK, fill_opacity=0.85, stroke_color=INK,
                                    stroke_width=1.5),
                          *[hatched_rect(1.2, 0.7) for _ in range(3)]).arrange(RIGHT, buff=0).move_to(P(-2.1, -0.75))
        q_l = VGroup(note("news", 16, RED_INK).next_to(quarters[0], DOWN, buff=0.1),
                     note("predictable: about three quarters", 16, INK).next_to(quarters[2], DOWN, buff=0.1))
        line("By his estimate, about three quarters of written English is redundant.", FadeIn(quarters, lag_ratio=0.2),
             FadeIn(q_l), run_time=1.2)
        done()
        line("Is that waste?", run_time=0.6)
        done()
        self.wait(0.7)
        line("Not at all.", run_time=0.5)
        done()
        gap = VGroup(*[letter_tile(c, 0.42, INK if c != "_" else RED_INK) for c in "SN_W IN TH_ D_S_RT"]) \
            .arrange(RIGHT, buff=0.04).move_to(P(0, -2.25))
        for t, c in zip(gap, "SN_W IN TH_ D_S_RT"):
            if c == "_":
                t[1].become(serif("?", 24, RED_INK, bold=True).move_to(t[0]))
        line("Redundancy is what lets you understand a message with letters missing.", FadeIn(gap, lag_ratio=0.05),
             run_time=1.2)
        done()
        self.play(clear(), FadeOut(VGroup(b_rand, b_eng, l_rand, l_eng, quarters, q_l, gap)), run_time=0.7)

        # ================= noise and capacity =================
        tx = card(serif("sender", 22, INK)).move_to(P(-5.0, 1.4))
        rx = card(serif("receiver", 22, INK)).move_to(P(5.0, 1.4))
        chan = Line(tx.get_right(), rx.get_left(), stroke_color=INK, stroke_width=2)
        line("And that leads to the second big idea in his paper.", FadeIn(tx), FadeIn(rx), Create(chan),
             run_time=1.0)
        done()
        bits_seq = "1011001110100101"
        ntr = ValueTracker(0.0)
        flipped = {3, 10}
        streamers = VGroup(*[Integer(int(b), font_size=30, color=INK) for b in bits_seq])
        x0, x1 = tx.get_right()[0] + 0.2, rx.get_left()[0] - 0.2

        def stream(m):
            for i, d in enumerate(m):
                s = (ntr.get_value() - i * 0.09)
                if s < 0 or s > 1:
                    d.set_opacity(0)
                    continue
                d.set_opacity(1)
                x = x0 + (x1 - x0) * s
                d.move_to(P(x, 1.75))
                if i in flipped and s > 0.5:
                    d.set_value(1 - int(bits_seq[i]))
                    d.set_color(RED_INK)
        streamers.add_updater(stream)
        noise = VGroup(*[VMobject(stroke_color=SEPIA, stroke_width=1.5).set_points_smoothly(
            [P(x + 0.1 * k, 1.4 + 0.12 * np.sin(5 * k + x)) for k in range(6)]) for x in np.linspace(-2.5, 2.0, 5)])
        line("Every real line is noisy. Wires crackle, and signals fade.", FadeIn(streamers), FadeIn(noise),
             ntr.animate.set_value(1.0), run_time=rest(2.5), rate_func=linear)
        done()
        self.play(ntr.animate.set_value(2.6), run_time=1.6, rate_func=linear)
        streamers.clear_updaters()
        self.play(FadeOut(streamers), run_time=0.3)
        rate = NumberLine(x_range=[0, 2, 1], length=9.0, color=INK, include_tip=False, stroke_width=2) \
            .move_to(P(0, -0.6))
        cmark = VGroup(Line(rate.n2p(1) + P(0, -0.25), rate.n2p(1) + P(0, 0.9), stroke_color=RED_INK, stroke_width=4),
                       MathTex("C", font_size=40, color=RED_INK).next_to(rate.n2p(1) + P(0, 0.9), UP, buff=0.05))
        r_l = note("rate of sending, bits per second  →", 16).move_to(P(2.6, -1.95))
        cap_l = note("capacity", 17, RED_INK).next_to(cmark[1], RIGHT, buff=0.12)
        line("Shannon proved that every noisy channel has a speed limit. He called it the capacity.", Create(rate),
             FadeIn(r_l), FadeIn(cmark), FadeIn(cap_l), run_time=1.2)
        done()
        left_zone = Rectangle(width=4.5, height=0.8, fill_color="#b9cbc6", fill_opacity=0.55, stroke_width=0) \
            .move_to(rate.n2p(0.5) + P(0, 0.4))
        left_l = note("errors as rare as you like", 17, INK).move_to(left_zone)
        ptr = ValueTracker(0.2)
        arrow = always_redraw(lambda: Arrow(rate.n2p(ptr.get_value()) + P(0, -1.05), rate.n2p(ptr.get_value())
                                            + P(0, -0.15), buff=0, color=INK, stroke_width=4, tip_length=0.18))
        line("Below that limit, clever codes can add redundancy back, so that errors become as rare as you like.",
             FadeIn(left_zone), FadeIn(left_l), FadeIn(arrow), ptr.animate.set_value(0.9), run_time=rest(2.0))
        done()
        right_zone = Rectangle(width=4.5, height=0.8, fill_color="#e8c8bd", fill_opacity=0.6, stroke_width=0) \
            .move_to(rate.n2p(1.5) + P(0, 0.4))
        right_l = note("no code can do it", 17, RED_INK).move_to(right_zone)
        line("Above it, no code can do that.", FadeIn(right_zone), FadeIn(right_l), ptr.animate.set_value(1.6),
             run_time=1.2)
        done()
        line("He proved such codes exist, but he did not say how to build them.", ptr.animate.set_value(0.8),
             run_time=rest(1.0))
        done()
        years = VGroup(note("1948", 18, INK), note("…", 18, INK), note("the 1990s: codes near the limit", 18, RED_INK)) \
            .arrange(RIGHT, buff=0.4).move_to(P(0, -2.45))
        line("Engineers spent the next half century chasing his limit, and today's best codes come close to it.",
             FadeIn(years, lag_ratio=0.3), ptr.animate.set_value(0.97), run_time=rest(2.0))
        done()
        arrow.clear_updaters()
        self.play(clear(), FadeOut(VGroup(tx, rx, chan, noise, rate, cmark, r_l, cap_l, left_zone, left_l,
                                          right_zone, right_l, arrow, years)), run_time=0.8)

        # ================= today =================
        line("Today his measure is at work far beyond the telephone.", run_time=0.8)
        done()
        cells = [P(-3.4, 1.55), P(3.4, 1.55), P(-3.4, -1.15), P(3.4, -1.15)]
        # computing: a file squeezed
        f_big = VGroup(Rectangle(width=1.0, height=1.3, fill_color="#f4ead4", fill_opacity=1, stroke_color=INK,
                                 stroke_width=2),
                       *[Line(P(-0.35, 0.4 - 0.18 * k), P(0.35, 0.4 - 0.18 * k), stroke_color=SEPIA, stroke_width=1.2)
                         for k in range(5)]).move_to(cells[0] + P(-1.3, 0.1))
        f_small = VGroup(Rectangle(width=0.6, height=1.3, fill_color="#f0d6cc", fill_opacity=1, stroke_color=RED_INK,
                                   stroke_width=2),
                         serif("gz", 18, RED_INK, bold=True)).move_to(cells[0] + P(1.1, 0.1))
        f_ar = Arrow(f_big.get_right(), f_small.get_left(), buff=0.15, color=SEPIA, stroke_width=3, tip_length=0.15)
        f_l = note("computing: gzip squeezes out patterns", 16, INK).move_to(cells[0] + P(0, -0.95))
        line("In computing, the gzip format shrinks files by squeezing out their predictable patterns.",
             FadeIn(f_big), FadeIn(f_l), run_time=0.8)
        self.play(GrowArrow(f_ar), TransformFromCopy(f_big, f_small), run_time=rest(0.8))
        done()
        vg = voyager(1.0).move_to(cells[1] + P(-1.2, 0.2))
        earth = Circle(radius=0.3, fill_color=BLUE_INK, fill_opacity=0.7, stroke_color=INK, stroke_width=2) \
            .move_to(cells[1] + P(1.9, -0.2))
        sig = DashedLine(vg[3].get_center(), earth.get_center(), stroke_color=RED_INK, stroke_width=2,
                         dash_length=0.08)
        v_l = note("space: Voyager’s pictures, coded against errors", 16, INK).move_to(cells[1] + P(0, -0.95))
        v_s = note("probe drawn schematically", 12).move_to(cells[1] + P(-1.2, 0.95))
        line("In space, the Voyager probes sent home their pictures of Jupiter and Saturn wrapped in "
             "error-correcting codes.", FadeIn(vg), FadeIn(earth), FadeIn(v_l), FadeIn(v_s), run_time=0.8)
        self.play(Create(sig), run_time=rest(0.8))
        done()
        stacks = VGroup()
        heights = [0.3, 1.0, 0.95, 0.25, 0.7, 0.15]
        letters_ = ["A", "T", "G", "C", "A", "T"]
        for k, (h, ch) in enumerate(zip(heights, letters_)):
            t = serif(ch, 40, RED_INK if h > 0.6 else INK, bold=True)
            t.stretch_to_fit_height(max(0.12, h)).stretch_to_fit_width(0.36)
            t.move_to(cells[2] + P(-1.5 + 0.5 * k, -0.45 + max(0.12, h) / 2))
            stacks.add(t)
        dna_base = Line(cells[2] + P(-1.8, -0.47), cells[2] + P(1.3, -0.47), stroke_color=INK, stroke_width=1.5)
        two = note("2 bits max", 13, SEPIA).move_to(cells[2] + P(2.05, 0.55))
        two_line = DashedLine(cells[2] + P(-1.8, 0.55), cells[2] + P(1.4, 0.55), stroke_color=SEPIA, stroke_width=1.2)
        d_l = note("biology: DNA sites measured in bits (schematic)", 16, INK).move_to(cells[2] + P(0, -0.95))
        line("In biology, geneticists draw sequence logos that measure each position of DNA in bits.",
             FadeIn(dna_base), FadeIn(d_l), LaggedStart(*[GrowFromEdge(s, DOWN) for s in stacks], lag_ratio=0.15),
             run_time=rest(1.5))
        done()
        line("With four letters to choose from, a position can hold at most two bits.", Create(two_line),
             FadeIn(two), run_time=1.0)
        done()
        bub = VGroup(RoundedRectangle(corner_radius=0.2, width=3.2, height=0.8, fill_color="#f4ead4", fill_opacity=1,
                                      stroke_color=INK, stroke_width=2),
                     note("the cat sat on the …", 20, INK)).move_to(cells[3] + P(0, 0.35))
        guess = VGroup(*[card(note(w, 15, c)) for w, c in (("mat", RED_INK), ("sofa", INK), ("floor", INK))]) \
            .arrange(RIGHT, buff=0.15).next_to(bub, DOWN, buff=0.15)
        a_l = note("AI: language models play the guessing game", 16, INK).move_to(cells[3] + P(0, -0.95))
        line("And in artificial intelligence, Shannon's guessing game is essentially what large language models are "
             "trained to play.", FadeIn(bub), FadeIn(a_l), run_time=0.8)
        self.play(FadeIn(guess, lag_ratio=0.3), run_time=rest(1.0))
        done()
        self.play(clear(), FadeOut(VGroup(f_big, f_small, f_ar, f_l, vg, earth, sig, v_l, v_s, stacks, dna_base, two,
                                          two_line, d_l, bub, guess, a_l)), run_time=0.8)

        # ================= try it yourself =================
        head = serif("Try it yourself", 40, RED_INK).move_to(P(0, 2.6))
        steps = VGroup(
            note("1.  Copy one sentence from any book.", 22, INK),
            note("2.  Your friend guesses it, letter by letter (spaces count).", 22, INK),
            note("3.  Tally the letters they get on the first try.", 22, INK),
            note("4.  Repeat with a string of random letters, and compare.", 22, INK),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(P(0, 0.6))
        line("Try it yourself.", FadeIn(head, shift=DOWN * 0.1), run_time=0.8)
        done()
        line("Pick a sentence from any book, and let a friend guess it letter by letter.", FadeIn(steps[0]),
             FadeIn(steps[1]), run_time=1.0)
        done()
        tally = VGroup(*[Line(P(0, 0), P(0, 0.4), stroke_color=RED_INK, stroke_width=3).shift(RIGHT * 0.15 * k)
                         for k in range(4)]).move_to(P(-1.0, -1.4))
        tally.add(Line(P(-1.35, -1.55), P(-0.4, -1.25), stroke_color=RED_INK, stroke_width=3))
        line("Count how often they are right on the first try.", FadeIn(steps[2]), Create(tally, lag_ratio=0.3),
             run_time=1.2)
        done()
        rnd = VGroup(*[letter_tile(c, 0.4) for c in "QXZJ KVWP"]).arrange(RIGHT, buff=0.04).move_to(P(2.2, -1.4))
        line("Then do the same with a string of random letters, and compare.", FadeIn(steps[3]), FadeIn(rnd),
             run_time=1.0)
        done()
        line("The difference you find is the redundancy Shannon measured.", Indicate(tally, color=RED_INK),
             run_time=1.0)
        done()
        self.play(clear(), FadeOut(VGroup(head, steps, tally, rnd)), run_time=0.7)

        # ================= ending =================
        ph = phone(2.4, 4.2).move_to(P(-2.6, 0.3))
        typed = note("see you in the des", 20, INK)
        typed.scale_to_fit_width(min(typed.width, ph[1].width - 0.3)).move_to(ph[1].get_center() + P(0, 0.9))
        sugg = VGroup(*[card(note(w, 14, RED_INK if i == 0 else INK)) for i, w in enumerate(("desert", "design",
                                                                                              "desk"))]) \
            .arrange(RIGHT, buff=0.06).scale_to_fit_width(ph[1].width - 0.2).move_to(ph[1].get_center() + P(0, 0.2))
        line("Next time your phone suggests the next word as you type, notice what it is doing.", FadeIn(ph),
             AddTextLetterByLetter(typed), run_time=rest(1.5))
        self.play(FadeIn(sugg, lag_ratio=0.3), run_time=0.6)
        done()
        game = serif("Shannon’s game", 40, RED_INK, italic=True).move_to(P(2.6, 0.9))
        line("It is playing Shannon's game.", Write(game), Indicate(sugg[0], color=RED_INK), run_time=1.2)
        done()
        endt = VGroup(serif("1 bit", 56, INK, bold=True), note("one yes-or-no answer · Shannon, 1948", 18)) \
            .arrange(DOWN, buff=0.15).move_to(P(2.6, -0.8))
        line("And every message it sends is weighed, in bits, on the scale he built in 1948.", FadeIn(endt, shift=UP * 0.1),
             run_time=1.2)
        done()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(ph, typed, sugg, game, endt)), run_time=0.8)
        fin = VGroup(serif("Inventing the Bit", 48, INK), ornament(2.6),
                     note("Ideas, Figured Out: the people behind the ideas", 20)).arrange(DOWN, buff=0.3)
        self.play(FadeIn(fin, shift=UP * 0.1), run_time=1.0)
        self.wait(3.0)


class InventingTheBitThumb(Scene):
    """Still: manim -qh -s episodes/I012_inventing_the_bit.py InventingTheBitThumb
    Channel style, artsy and curvy: a nest of engraved entropy arches (one for each kind of coin family), the true
    two-outcome arch in red with a fair coin at its peak; H = -sum p log2 p beneath. Right: short title, red hook,
    short italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.1, 0.5], x_length=6.0, y_length=4.2,
                  axis_config={"color": INK, "stroke_width": 0, "include_tip": False}).move_to(P(-3.3, 0.1))
        g = VGroup()
        ks = np.linspace(0.12, 1.0, 16)
        for i, k in enumerate(ks):
            red = (i == len(ks) - 1)
            g.add(ax.plot(lambda p, k=k: k * H2(p), x_range=[1e-4, 1 - 1e-4, 0.004],
                          color=RED_INK if red else SEPIA, stroke_width=5 if red else 1.0 + 1.4 * i / len(ks),
                          stroke_opacity=1.0 if red else 0.35 + 0.5 * i / len(ks)))
        self.add(g)
        base = Line(ax.c2p(0, 0) + P(-0.2, 0), ax.c2p(1, 0) + P(0.2, 0), stroke_color=INK, stroke_width=2)
        self.add(base)
        c = coin("H", 0.42).move_to(ax.c2p(0.5, 1.0) + P(0, 0.55))
        self.add(c)
        self.add(note("fair coin: 1 bit", 20, RED_INK).next_to(c, LEFT, buff=0.2))
        self.add(MathTex(r"H = -\sum p \log_2 p", font_size=40, color=INK).next_to(base, DOWN, buff=0.5))
        title = VGroup(serif("Inventing", 84, INK, bold=True), serif("the Bit", 84, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        hook = serif("1 fair coin flip = 1 bit", 40, RED_INK, bold=True)
        s1 = serif("how much does a message weigh?", 26, INK, italic=True)
        s2 = serif("Claude Shannon’s answer", 26, INK, italic=True)
        s3 = serif("Bell Labs, 1948", 26, FADED, italic=True)
        subs = VGroup(s1, s2, s3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.6)).move_to([3.6, 0.0, 0]).align_to(P(0.75, 0), LEFT)
        self.add(blk)


class InventingTheBitShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I012_inventing_the_bit.py InventingTheBitShort"""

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

        def rest(minimum=0.3):
            return max(minimum, self._vo_end - self.renderer.time - 0.05)

        done = self.vo_wait
        top = VGroup(serif("Claude Shannon", 22, RED_INK, bold=True),
                     note("Bell Labs · 1948", 14, INK)).arrange(DOWN, buff=0.06).move_to(P(0, 3.0))
        env = envelope(1.2, 0.78).move_to(P(0, 1.1))
        qm = serif("? bits", 30, RED_INK, bold=True).next_to(env, DOWN, buff=0.25)
        line("In 1948, a mathematician named Claude Shannon published a way to weigh a message.", FadeIn(top),
             FadeIn(env, shift=DOWN * 0.2), run_time=1.0)
        self.play(FadeIn(qm), run_time=rest(0.5))
        done()
        line("Not its paper, and not its meaning. The information inside it.", Wiggle(env), run_time=rest(1.0))
        done()
        self.play(FadeOut(VGroup(env, qm)), run_time=0.4)
        yes_no = VGroup(card(serif("yes", 22, INK)), card(serif("no", 22, INK))).arrange(RIGHT, buff=0.6) \
            .move_to(P(0, 1.6))
        bit = serif("1 bit", 40, RED_INK, bold=True).move_to(P(0, 0.4))
        line("His unit was the answer to a single yes-or-no question.", FadeIn(yes_no, lag_ratio=0.3), run_time=1.0)
        done()
        line("He called it a bit.", Write(bit), run_time=1.0)
        done()
        self.play(FadeOut(VGroup(yes_no, bit)), run_time=0.4)
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1.1, 0.5], x_length=3.6, y_length=2.4,
                  axis_config={"color": INK, "stroke_width": 2, "include_tip": False}).move_to(P(0, 1.0))
        ax_l = note("chance of tails", 13).next_to(ax.x_axis, DOWN, buff=0.1)
        pt = ValueTracker(0.0)
        arch = always_redraw(lambda: ax.plot(H2, x_range=[1e-4, max(2e-4, pt.get_value()), 0.004], color=RED_INK,
                                             stroke_width=4) if pt.get_value() > 2e-4 else VMobject())
        dot = always_redraw(lambda: Dot(ax.c2p(pt.get_value(), H2(pt.get_value())), radius=0.07, color=RED_INK))
        rd = always_redraw(lambda: note(f"{H2(pt.get_value()):.2f} bits", 16, RED_INK).move_to(P(0.9, 2.35)))
        line("A coin that always lands heads tells you nothing at all.", Create(ax), FadeIn(ax_l), FadeIn(dot),
             FadeIn(rd), run_time=1.0)
        self.add(arch)
        done()
        line("Make it fairer, and the surprise grows, until a fair coin is worth one full bit.",
             pt.animate.set_value(0.5), run_time=rest(2.0))
        done()
        line("Every other coin lies somewhere on this arch.", pt.animate.set_value(1.0), run_time=rest(1.5),
             rate_func=linear)
        done()
        arch.clear_updaters(); dot.clear_updaters(); rd.clear_updaters()
        self.play(FadeOut(VGroup(ax, ax_l, arch, dot, rd)), run_time=0.4)
        tiles = VGroup(*[letter_tile(c, 0.42) for c in "SNOW IN"]).arrange(RIGHT, buff=0.04).move_to(P(0, 1.4))
        covers = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.42, height=0.42, fill_color="#8b6a44",
                                           fill_opacity=1, stroke_color=INK, stroke_width=1.2).move_to(t)
                          for t in tiles[3:]])
        line("Then he turned his scale on English, with a game of guessing the next letter.", FadeIn(tiles[:3]),
             FadeIn(tiles[3:]), FadeIn(covers), run_time=1.0)
        self.play(FadeOut(covers[0]), run_time=rest(0.5))
        done()
        q = serif("bits per letter?", 26, RED_INK, italic=True).move_to(P(0, 0.4))
        line("So how many bits does each letter of English really carry?", FadeIn(q), run_time=1.0)
        done()
        self.wait(0.7)
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("Inventing the Bit", 16, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, 1.0)).set_z_index(6)
        line("The full story is on the channel.", FadeIn(full, shift=UP * 0.1), FadeOut(VGroup(tiles, covers, q)),
             run_time=0.7)
        done()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)
