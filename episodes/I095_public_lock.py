"""I095 The Lock With a Public Key, Science Stories series S01, Part 3 of 5.

Script and sources: episodes/I095_script.md · series bible: episodes/S01_public_key_series.md

Render:  manim -qh --frame_rate 30 episodes/I095_public_lock.py PublicLockPart3
Then:    scripts/finish_video.sh media/videos/I095_public_lock/1080p30/PublicLockPart3.mp4 out/I095_public_lock.mp4
Thumb:   manim -qh -s episodes/I095_public_lock.py PublicLockThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I095_public_lock.py PublicLockShort
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, ShortScene, helpers

# ---------- every number on screen, checked ----------
PP, QQ = 61, 53
N = PP * QQ
PHI = (PP - 1) * (QQ - 1)
E, D, MSG = 17, 2753, 65
assert N == 3233 and PHI == 3120
assert E * D == 46801 == 15 * PHI + 1
assert pow(MSG, E, N) == 2790 and pow(2790, D, N) == MSG
assert all(pow(x, E * D, N) == x for x in range(N))        # every number comes home after 15 laps + 1
assert all(pow(x, PHI + 1, N) == x for x in range(N))      # "everything repeats every 3120 steps"
assert [pow(2, k, 15) for k in range(1, 5)] == [2, 4, 8, 1]
assert [pow(7, k, 15) for k in range(1, 5)] == [7, 4, 13, 1] and 49 % 15 == 4 and 28 % 15 == 13 and 91 % 15 == 1
assert all(pow(x, 9, 15) == x for x in range(15)) and (3 - 1) * (5 - 1) == 8
assert chr(MSG) == "A"
assert len(str(2 ** 2047)) == 617 and len(str(2 ** 2048 - 1)) == 617
assert all(N % p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)) and N % 53 == 0
HOPS = [pow(MSG, k, N) for k in range(1, E + 1)]            # 65, 65^2, ..., 65^17 on the 3233-clock
assert HOPS[-1] == 2790
RNG617 = np.random.default_rng(2048)
DIG617 = "".join(str(d) for d in RNG617.integers(0, 10, 617))
DIG617 = "7" + DIG617[1:]                                     # an illustrative 617-digit number (not a real key)
assert len(DIG617) == 617


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


def P(x, y):
    return np.array([x, y, 0.0])


def padlock(closed=True, scale=1.0, color=INK, body=PAPER_DARK):
    b = RoundedRectangle(corner_radius=0.12, width=1.2, height=0.95, stroke_color=color, stroke_width=4,
                         fill_color=body, fill_opacity=1)
    hole = VGroup(Circle(0.09, fill_color=color, fill_opacity=1, stroke_width=0).move_to(P(0, 0.06)),
                  Rectangle(width=0.07, height=0.22, fill_color=color, fill_opacity=1, stroke_width=0)
                  .move_to(P(0, -0.1)))
    shackle = Arc(radius=0.4, start_angle=0, angle=PI, color=color, stroke_width=9).move_to(P(0, 0.72))
    legs = VGroup(Line(P(-0.4, 0.72), P(-0.4, 0.47), color=color, stroke_width=9),
                  Line(P(0.4, 0.72), P(0.4, 0.47), color=color, stroke_width=9))
    sh = VGroup(shackle, legs)
    if not closed:
        sh.shift(UP * 0.28).rotate(-25 * DEGREES, about_point=P(-0.4, 0.75))
    return VGroup(sh, b, hole).scale(scale)


def key_icon(scale=1.0, color=RED_INK):
    bow = Circle(0.25, color=color, stroke_width=7)
    shaft = Line(P(0.25, 0), P(1.1, 0), color=color, stroke_width=7)
    teeth = VGroup(Line(P(0.85, 0), P(0.85, -0.2), color=color, stroke_width=7),
                   Line(P(1.05, 0), P(1.05, -0.25), color=color, stroke_width=7))
    return VGroup(bow, shaft, teeth).scale(scale)


def barrel(scale=1.0):
    body = RoundedRectangle(corner_radius=0.25, width=1.0, height=1.3, stroke_color=INK, stroke_width=3,
                            fill_color=SEPIA, fill_opacity=0.45)
    hoops = VGroup(*[Line(P(-0.5, y), P(0.5, y), color=INK, stroke_width=3) for y in (-0.4, 0.4)])
    return VGroup(body, hoops).scale(scale)


def key_sheet(scale=1.0):
    sheet = Rectangle(width=1.1, height=1.4, stroke_color=INK, stroke_width=2, fill_color=PAPER, fill_opacity=1)
    rows = VGroup(*[Line(P(-0.42, 0.5 - 0.17 * i), P(0.42, 0.5 - 0.17 * i), color=FADED, stroke_width=1.5)
                    for i in range(7)])
    return VGroup(sheet, rows).scale(scale)


def person(name, sub, kind="plain", scale=0.65):
    c = cameo(kind, scale)
    if kind == "plain":
        c[2][1][0].set_opacity(0)
    lab = VGroup(serif(name, 19, INK), note(sub, 13)).arrange(DOWN, buff=0.03).next_to(c, DOWN, buff=0.1)
    return VGroup(c, lab)


def card(*lines, pad=0.22, buff=0.07):
    return ink_card(VGroup(*lines).arrange(DOWN, buff=buff), pad=pad)


class Clock(VGroup):
    """A remainder clock with n positions, 0 at the top, counting clockwise."""

    def __init__(self, n, radius=1.8, center=ORIGIN, labels=True, label_size=20, ticks=None, **kw):
        super().__init__(**kw)
        self.n, self.r, self.c = n, radius, np.array(center, dtype=float)
        self.face = Circle(radius, color=INK, stroke_width=3).move_to(self.c)
        self.add(self.face)
        self.labels = VGroup()
        tick_list = range(n) if ticks is None else ticks
        for v in tick_list:
            d = self.dir(v)
            self.add(Line(self.c + d * (radius - 0.1), self.c + d * radius, color=INK, stroke_width=2))
            if labels:
                lab = serif(str(v), label_size, INK).move_to(self.c + d * (radius + 0.3))
                self.labels.add(lab)
        self.add(self.labels)

    def dir(self, v):
        a = TAU * v / self.n
        return np.array([math.sin(a), math.cos(a), 0.0])

    def pos(self, v, inset=0.0):
        return self.c + self.dir(v) * (self.r - inset)


def scene_header(text):
    return spaced(text, 18, SEPIA).move_to(P(0, 3.05))


class PublicLockPart3(NarratedScene):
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def wipe(*mobs, run_time=0.6):
            self.play(clear(), *[FadeOut(m) for m in mobs], run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        # ================= title =================
        series = spaced("Science Stories", 20).move_to(P(0, 2.2))
        orn1 = ornament(3.4).next_to(series, DOWN, buff=0.3)
        part = note("The Lock With a Public Key · Part 3 of 5", 22, SEPIA).next_to(orn1, DOWN, buff=0.25)
        title = serif("The Way Back, Through a Clock", 54).next_to(part, DOWN, buff=0.25)
        orn2 = ornament(2.2).next_to(title, DOWN, buff=0.35)
        credit = note("series after S. Singh, The Code Book (1999) and the sources in the episode notes", 15) \
            .move_to(P(0, -2.5))
        self.vo("Science Stories. The lock with a public key. Part three.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), FadeIn(part), run_time=1.0)
        self.play(Write(title), run_time=1.3)
        self.play(GrowFromCenter(orn2), FadeIn(credit), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(series, orn1, part, title, orn2, credit)), run_time=0.7)

        # ================= so far =================
        hdr = scene_header("so far")
        br = barrel(1.0).move_to(P(-3.0, 0.9))
        br_l = note("1586: Mary's courier was a double agent", 15).next_to(br, DOWN, buff=0.2)
        ks = key_sheet(0.95).move_to(P(3.0, 0.9))
        ks_l = note("1941: Enigma key material captured at sea", 15).next_to(ks, DOWN, buff=0.2)
        line("So far: every secret used to need a key carried by a courier. Mary's courier betrayed her. Enigma's key "
             "sheets were captured at sea.", FadeIn(hdr), FadeIn(br), FadeIn(br_l), run_time=0.8)
        self.play(FadeIn(ks), FadeIn(ks_l), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(br, br_l, ks, ks_l)), run_time=0.4)
        fwd = VGroup(MathTex(r"61 \times 53", color=INK, font_size=56), Arrow(P(0, 0), P(2.4, 0), buff=0, color=INK,
                                                                               stroke_width=6),
                     MathTex(r"3233", color=INK, font_size=56)).arrange(RIGHT, buff=0.35).move_to(P(0, 1.1))
        e_l = note("easy", 18, INK).next_to(fwd[1], UP, buff=0.1)
        back = DashedLine(fwd[2].get_bottom() + DOWN * 0.5, fwd[0].get_bottom() + DOWN * 0.5, color=RED_INK,
                          stroke_width=4, dash_length=0.12)
        cross = Cross(scale_factor=0.18, stroke_color=RED_INK, stroke_width=5).move_to(back.get_center())
        h_l = note("extraordinarily hard", 18, RED_INK).next_to(back, DOWN, buff=0.35)
        line("And we found a one-way street. Multiplying two big primes is easy. [pause] Splitting the answer apart is "
             "extraordinarily hard.", FadeIn(fwd), FadeIn(e_l), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(Create(back), FadeIn(cross), FadeIn(h_l), run_time=0.9)
        self.vo_wait()
        way = note("the way back?", 22, SEPIA).move_to(P(0, -1.3))
        line("Now we need the way back. And the people who found it.", FadeIn(way), run_time=0.6)
        self.vo_wait()
        wipe(hdr, fwd, e_l, back, cross, h_l, way)

        # ================= Diffie and Hellman =================
        dif = person("Whitfield Diffie", "cryptographer", "plain", 0.7).move_to(P(-4.6, 0.8))
        sil = note("silhouettes stylised, not likenesses", 12).move_to(P(-4.6, -1.3))
        pts = [P(-2.6, 1.6), P(-1.2, 0.4), P(0.2, 1.8), P(1.3, 0.2), P(2.6, 1.5), P(3.6, -0.2), P(5.0, 1.0)]
        route = VMobject(stroke_color=SEPIA, stroke_width=3).set_points_smoothly(pts)
        route = DashedVMobject(route, num_dashes=40)
        stops = VGroup(*[Dot(p, radius=0.07, color=INK) for p in pts])
        r_l = note("1973 and 1974: travelling to meet anyone who knew about cryptography", 15, INK) \
            .move_to(P(1.2, -0.8))
        line("In 1973 and 1974, a young researcher named Whitfield Diffie travelled around the United States, talking "
             "to anyone who could tell him about cryptography.", FadeIn(dif), FadeIn(sil), run_time=0.8)
        self.play(Create(route), LaggedStart(*[FadeIn(s) for s in stops], lag_ratio=0.2), FadeIn(r_l), run_time=2.5)
        self.vo_wait()
        q = card(serif("How can strangers on a network", 21, INK), serif("share a secret?", 21, RED_INK)) \
            .move_to(P(1.2, -1.8))
        line("He was obsessed with the courier problem. How could strangers on a computer network share a secret?",
             FadeIn(q, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(route, stops, r_l, q)), run_time=0.4)
        hel = person("Martin Hellman", "professor, Stanford", "plain", 0.7).move_to(P(-1.6, 0.8))
        meet = card(note("Stanford · autumn 1974", 15, SEPIA), serif("a meeting planned for half an hour", 20, INK)) \
            .move_to(P(2.8, 0.9))
        line("In the autumn of 1974, at Stanford, he met a professor named Martin Hellman. The meeting was planned for "
             "half an hour.", FadeIn(hel), FadeIn(meet, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        paper_c = card(serif("New Directions in Cryptography", 24, INK),
                       note("W. Diffie and M. Hellman · IEEE Transactions on Information Theory · November 1976", 13)) \
            .move_to(P(2.8, -1.1))
        line("They began working together. In November 1976 they published a paper called \"New Directions in "
             "Cryptography\".", FadeIn(paper_c, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(dif, sil, hel, meet, paper_c)

        # ================= two keys =================
        hdr = scene_header("a new kind of lock")
        line("It described a new kind of lock. Not one key, but two.", FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        master = padlock(False, 1.0).move_to(P(-3.6, 0.9))
        copies = VGroup(*[padlock(False, 0.5).move_to(P(-1.2 + 0.95 * i, 1.6 - 0.75 * (i % 2))) for i in range(6)])
        pub_l = note("public key: handed to everyone · it can only lock", 17, INK).move_to(P(0.2, 0.0))
        pk = key_icon(1.0).move_to(P(3.4, -1.2))
        prv_l = note("private key: kept · it unlocks", 17, RED_INK).next_to(pk, DOWN, buff=0.2)
        line("A public key, which you hand out to everyone, and which can only lock. [pause] And a private key, which "
             "you keep, and which unlocks.", FadeIn(master), run_time=0.6)
        self.play(LaggedStart(*[TransformFromCopy(master, c) for c in copies], lag_ratio=0.15), FadeIn(pub_l),
                  run_time=1.6)
        self.wait(max(0.2, rest() - 2.2))
        self.play(FadeIn(pk, shift=LEFT * 0.2), FadeIn(prv_l), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(master, copies, pub_l, pk, prv_l)), run_time=0.4)
        mb = barrel(0.9).move_to(P(-4.2, 0.6))
        mb_l = note("Mary's open padlock, sent to Babington", 14).next_to(mb, DOWN, buff=0.15)
        gcopies = VGroup(*[padlock(False, 0.42).move_to(P(-1.6 + 0.62 * (i % 6), 1.4 - 0.62 * (i // 6)))
                           for i in range(12)])
        g_l = note("Gifford copies it… and can only lock things", 16, INK).move_to(P(0.0, -0.3))
        never = note("never open them", 18, RED_INK).next_to(g_l, DOWN, buff=0.12)
        line("If Mary had had one, she could have sent Babington her open padlock. Gifford could have copied it a "
             "thousand times. It would only have let him lock things, never open them.", FadeIn(mb), FadeIn(mb_l),
             run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in gcopies], lag_ratio=0.08), FadeIn(g_l), run_time=2.0)
        self.play(FadeIn(never), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(mb, mb_l, gcopies, g_l, never)), run_time=0.4)
        idea = card(serif("the idea: there", 24, INK), serif("the mechanism: missing", 24, RED_INK)).move_to(P(0, 0.6))
        qm = serif("?", 70, RED_INK).next_to(idea, RIGHT, buff=0.5)
        line("But Diffie and Hellman had not yet found a lock that worked this way for any message. The idea was there. "
             "The mechanism was missing.", FadeIn(idea, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(qm), run_time=0.5)
        self.vo_wait()
        wipe(hdr, idea, qm)

        # ================= M.I.T. =================
        trio = VGroup(person("Ron Rivest", "computer scientist"), person("Adi Shamir", "computer scientist"),
                      person("Leonard Adleman", "mathematician")).arrange(RIGHT, buff=1.3).move_to(P(0, 0.35))
        place = scene_header("M.I.T. · 1977")
        sil = note("silhouettes stylised, not likenesses", 12).next_to(trio, DOWN, buff=0.12)
        line("At M.I.T., three researchers took up the challenge: Ron Rivest, Adi Shamir and Leonard Adleman.",
             FadeIn(place), LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in trio], lag_ratio=0.3), FadeIn(sil),
             run_time=1.6)
        self.vo_wait()
        arrows = VGroup(CurvedArrow(trio[0][0].get_bottom() + DOWN * 0.95, trio[2][0].get_bottom() + DOWN * 0.95,
                                    angle=0.45, color=INK, stroke_width=3),
                        CurvedArrow(trio[2][0].get_top() + UP * 0.1, trio[0][0].get_top() + UP * 0.1,
                                    angle=0.45, color=RED_INK, stroke_width=3))
        a_l = VGroup(note("a scheme", 15, INK).next_to(arrows[0], DOWN, buff=0.05),
                     note("the hole in it", 15, RED_INK).next_to(arrows[1], UP, buff=0.02))
        line("Rivest and Shamir would come up with a scheme. Adleman, the mathematician, would find the hole in it.",
             FadeOut(sil), Create(arrows[0]), FadeIn(a_l[0]), run_time=1.0)
        self.play(Create(arrows[1]), FadeIn(a_l[1]), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(trio, arrows, a_l)), run_time=0.4)
        cards = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.75, height=0.5, stroke_color=INK,
                                          stroke_width=1.5, fill_color=PAPER_DARK, fill_opacity=1)
                         for _ in range(42)]).arrange_in_grid(6, 7, buff=0.14).move_to(P(-1.4, 0.4))
        crosses = VGroup(*[VGroup(Line(c.get_corner(DL), c.get_corner(UR)), Line(c.get_corner(UL), c.get_corner(DR)))
                           .set_stroke(RED_INK, 3) for c in cards])
        forty = VGroup(serif("more than 40", 30, INK), note("schemes proposed and broken", 16)) \
            .arrange(DOWN, buff=0.08).move_to(P(4.3, 0.4))
        line("Again and again. More than forty times.", LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.03),
             run_time=1.0)
        self.play(LaggedStart(*[Create(x) for x in crosses], lag_ratio=0.03), FadeIn(forty), run_time=1.4)
        self.vo_wait()
        self.play(FadeOut(VGroup(cards, crosses, forty)), run_time=0.4)
        win = VGroup(Rectangle(width=3.0, height=2.5, stroke_color=INK, stroke_width=4, fill_color=BLUE_INK,
                               fill_opacity=0.35),
                     Line(P(0, -1.25), P(0, 1.25), color=INK, stroke_width=3),
                     Line(P(-1.5, 0), P(1.5, 0), color=INK, stroke_width=3)).move_to(P(-3.0, 0.5))
        moon = Circle(0.3, fill_color=PAPER, fill_opacity=1, stroke_width=0).move_to(win[0].get_center() + P(-0.75, 0.65))
        stars = VGroup(*[Dot(win[0].get_center() + P(x, y), radius=0.025, color=PAPER)
                         for x, y in ((0.5, 0.9), (1.1, 0.4), (-1.1, -0.3), (0.7, -0.8), (-0.3, -0.6))])
        story = VGroup(note("April 1977 · Passover evening at a student's house", 18, INK),
                       note("Rivest goes home and cannot sleep", 18, INK)).arrange(DOWN, aligned_edge=LEFT, buff=0.25) \
            .move_to(P(2.6, 0.9))
        line("Then, in April 1977, the three of them spent Passover evening at a student's house. Afterwards Rivest went "
             "home, and could not sleep.", FadeIn(win), FadeIn(moon), FadeIn(stars), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.1) for s in story], lag_ratio=0.6), run_time=1.8)
        self.vo_wait()
        morning = note("by morning: the core of the idea", 18, RED_INK).next_to(story, DOWN, buff=0.25) \
            .align_to(story, LEFT)
        hint = VGroup(note("the one-way street", 16, INK), note("+ a clock", 16, RED_INK)).arrange(DOWN, buff=0.08) \
            .next_to(morning, DOWN, buff=0.3).align_to(story, LEFT)
        line("By morning, he had the core of the idea. It used the one-way street from the last episode, and a clock.",
             win[0].animate.set_fill(color="#e8c87a", opacity=0.45), FadeOut(moon), FadeOut(stars), FadeIn(morning),
             run_time=1.0)
        self.play(FadeIn(hint), run_time=0.6)
        self.vo_wait()
        wipe(place, win, story, morning, hint)

        # ================= clock arithmetic =================
        hdr = scene_header("clock arithmetic")
        c12 = Clock(12, 1.8, P(-2.6, 0.5), labels=True, label_size=22)
        c12.labels[0].become(serif("12", 22, INK).move_to(c12.labels[0]))
        line("Here is the clock.", FadeIn(hdr), Create(c12.face), FadeIn(VGroup(*c12[1:])), run_time=0.8)
        self.vo_wait()
        hand = Line(c12.c, c12.pos(10, 0.45), color=RED_INK, stroke_width=6)
        calc = VGroup(MathTex(r"10 + 5 = 15", color=INK, font_size=44),
                      MathTex(r"15 \;\to\; 3", color=RED_INK, font_size=44),
                      note("go round, keep what's left over", 17, INK)).arrange(DOWN, buff=0.3).move_to(P(2.8, 0.6))
        tracker = ValueTracker(10)
        hand.add_updater(lambda m: m.put_start_and_end_on(c12.c, c12.pos(tracker.get_value(), 0.45)))
        line("On an ordinary clock, if it's ten o'clock and you add five hours, you don't get fifteen. You get three. You "
             "go round, and keep only what's left over.", FadeIn(hand), FadeIn(calc[0]), run_time=0.8)
        self.play(tracker.animate.set_value(15), run_time=2.0)
        self.play(FadeIn(calc[1]), FadeIn(calc[2]), run_time=0.8)
        self.vo_wait()
        hand.clear_updaters()
        self.play(FadeOut(VGroup(c12, hand, calc)), run_time=0.4)

        c15 = Clock(15, 1.9, P(-2.6, 0.4), labels=True, label_size=22)
        line("Mathematicians do the same with any size of clock. We'll use a small one first, with fifteen positions, "
             "nought to fourteen.", Create(c15.face), FadeIn(VGroup(*c15[1:])), run_time=1.0)
        self.vo_wait()
        dot = Dot(c15.pos(2, 0.35), radius=0.13, color=RED_INK)
        work = VGroup().move_to(P(2.8, 1.6))
        line("Now, instead of adding, multiply. Start at two, and keep doubling.", FadeIn(dot), run_time=0.6)
        self.vo_wait()

        def hop(v_from, v_to, txt, color=RED_INK, rt=0.9):
            a, b = c15.pos(v_from, 0.35), c15.pos(v_to, 0.35)
            arc = ArcBetweenPoints(a, b, angle=-0.9, color=color, stroke_width=3, stroke_opacity=0.7)
            t = MathTex(txt, color=INK, font_size=36)
            return arc, t

        steps2 = [(2, 4, r"2 \times 2 = 4"), (4, 8, r"4 \times 2 = 8"), (8, 1, r"8 \times 2 = 16 \;\to\; 1")]
        trail = VGroup()
        lines_tex = VGroup()
        line("Double two, and you get four. Double again: eight. Again: sixteen. But sixteen is past fifteen, so it "
             "wraps round to one.", run_time=0.3)
        per = max(0.6, (rest() - 0.6) / 3)
        for i, (a_, b_, txt) in enumerate(steps2):
            arc, t = hop(a_, b_, txt)
            t.move_to(P(2.8, 1.8 - 0.6 * i))
            trail.add(arc)
            lines_tex.add(t)
            self.play(Create(arc), dot.animate.move_to(c15.pos(b_, 0.35)), FadeIn(t), run_time=per)
        self.vo_wait()
        arc, t = hop(1, 2, r"1 \times 2 = 2")
        cyc = note("2 → 4 → 8 → 1 → 2 → …   a cycle of four steps", 17, RED_INK).move_to(P(2.8, -0.2))
        line("And from one, the same four steps begin again. Round and round, for ever.", Create(arc),
             dot.animate.move_to(c15.pos(2, 0.35)), FadeIn(cyc), run_time=1.0)
        trail.add(arc)
        self.vo_wait()
        self.play(FadeOut(VGroup(trail, lines_tex, cyc)), dot.animate.move_to(c15.pos(7, 0.35)).set_color(BLUE_INK),
                  run_time=0.6)
        steps7 = [(7, 4, r"7 \times 7 = 49 \;\to\; 4"), (4, 13, r"4 \times 7 = 28 \;\to\; 13"),
                  (13, 1, r"13 \times 7 = 91 \;\to\; 1")]
        trail7 = VGroup()
        tex7 = VGroup()
        line("Try seven. Seven times seven is forty-nine, which wraps round to four. Four times seven is twenty-eight, "
             "which wraps to thirteen. And thirteen times seven lands on one.", run_time=0.3)
        per = max(0.6, (rest() - 0.6) / 3)
        for i, (a_, b_, txt) in enumerate(steps7):
            arc, t = hop(a_, b_, txt, BLUE_INK)
            t.move_to(P(2.8, 1.8 - 0.6 * i))
            trail7.add(arc)
            tex7.add(t)
            self.play(Create(arc), dot.animate.move_to(c15.pos(b_, 0.35)), FadeIn(t), run_time=per)
        self.vo_wait()
        every = note("every number's powers run in a cycle, back to where they started", 17, INK).move_to(P(2.8, -0.2))
        line("On this clock, the powers of every number run in a cycle and come back to where they started.",
             FadeIn(every), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(trail7, tex7, every, dot)), run_time=0.4)
        rem = VGroup(MathTex(r"15 = 3 \times 5", color=INK, font_size=44),
                     MathTex(r"(3-1)\times(5-1) = 2 \times 4 = 8", color=RED_INK, font_size=40)) \
            .arrange(DOWN, buff=0.3).move_to(P(2.8, 1.3))
        line("And here is the remarkable part. Fifteen is three times five. Take one off each: two and four. Multiply "
             "them: eight.", FadeIn(rem[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.5))
        self.play(FadeIn(rem[1]), run_time=0.8)
        self.vo_wait()
        homes = VGroup()
        for v in range(1, 15):
            p0 = c15.pos(v, 0.12)
            homes.add(Arc(radius=0.22, start_angle=0, angle=TAU * 0.85, color=SEPIA, stroke_width=2)
                      .move_to(p0).add_tip(tip_length=0.08))
        x9 = VGroup(MathTex(r"x^{9} = x", color=RED_INK, font_size=56),
                    note("on the 15-clock, for every x from 0 to 14", 16, INK)).arrange(DOWN, buff=0.15) \
            .move_to(P(2.8, -0.6))
        line("On the fifteen-clock, every cycle fits exactly into eight steps. So if you take any number and raise it to "
             "the power nine, eight plus one, you land right back on that number.",
             LaggedStart(*[Create(h) for h in homes], lag_ratio=0.08), run_time=2.2)
        self.play(FadeIn(x9, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(homes, rem)), x9.animate.move_to(P(2.8, 1.6)), run_time=0.6)
        fe = VGroup(card(note("1640", 15, SEPIA), serif("Pierre de Fermat", 20, INK), note("in a letter to a friend", 14)),
                    card(note("1736 · later", 15, SEPIA), serif("Leonhard Euler", 20, INK),
                         note("proves it, then carries it to clocks", 14), note("whose size is not prime", 14))) \
            .arrange(RIGHT, buff=0.3).move_to(P(3.3, -0.4))
        line("Pierre de Fermat noticed the seed of this in 1640, in a letter to a friend. Leonhard Euler proved it in "
             "1736, and later carried the idea over to clocks whose size is not a prime, like this one.",
             FadeIn(fe[0], shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 5.0))
        self.play(FadeIn(fe[1], shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        job = note("two hundred years later: a job for it", 18, RED_INK).move_to(P(2.8, -2.0))
        line("It had sat in number theory for two hundred years. [pause] Rivest found a job for it.", run_time=0.5)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(job), run_time=0.6)
        self.vo_wait()
        wipe(hdr, c15, x9, fe, job)

        # ================= Rivest's lock =================
        hdr = scene_header("Rivest's lock")
        big = Clock(N, 2.15, P(-3.2, 0.35), labels=False, ticks=[0, 500, 1000, 1500, 2000, 2500, 3000])
        blabs = VGroup(*[note(str(v), 12, FADED).move_to(big.c + big.dir(v) * (big.r + 0.3))
                         for v in (0, 1000, 2000, 3000)])
        size = VGroup(MathTex(r"61 \times 53 = 3233", color=INK, font_size=42),
                      note("the size of the clock", 16, INK)).arrange(DOWN, buff=0.1).move_to(P(2.6, 2.1))
        line("Now the real lock. Take two primes, sixty-one and fifty-three. Multiply them: 3233. That's the size of the "
             "clock.", FadeIn(hdr), FadeIn(size), run_time=0.8)
        self.play(Create(big.face), FadeIn(VGroup(*big[1:])), FadeIn(blabs), run_time=1.2)
        self.vo_wait()
        phi = MathTex(r"(61-1)\times(53-1) = 60 \times 52 = 3120", color=RED_INK, font_size=36).move_to(P(2.6, 1.15))
        line("Take one off each prime, and multiply: sixty times fifty-two is 3120.", Write(phi), run_time=1.2)
        self.vo_wait()
        fits = note("every cycle fits into 3120 steps · 3120 + 1 brings any number home", 15, INK).move_to(P(2.6, 0.5))
        line("On the 3233-clock, every cycle fits into 3120 steps. Go round by 3120, plus one more, and any number comes "
             "back to itself.", FadeIn(fits), run_time=0.8)
        self.vo_wait()
        line("So pick two numbers that multiply to one more than a multiple of 3120.", run_time=0.5)
        self.vo_wait()
        ed = MathTex(r"17 \times 2753 = 46\,801 = 15 \times 3120 ", r"+\,1", color=INK, font_size=38) \
            .move_to(P(2.6, -0.2))
        ed[1].set_color(RED_INK)
        line("Seventeen and 2753 will do. Seventeen times 2753 is 46,801. That's fifteen times 3120, plus one.",
             Write(ed), run_time=1.6)
        self.play(Indicate(ed[1], color=RED_INK, scale_factor=1.4), run_time=0.8)
        self.vo_wait()
        pub = VGroup(padlock(True, 0.45), serif("public:  e = 17,  clock 3233", 22, INK)).arrange(RIGHT, buff=0.25) \
            .move_to(P(2.6, -1.0))
        prv = VGroup(key_icon(0.55), serif("private:  d = 2753", 22, RED_INK)).arrange(RIGHT, buff=0.25) \
            .next_to(pub, DOWN, buff=0.25).align_to(pub, LEFT)
        line("Seventeen is the public key. Anyone can see it, along with the clock size, 3233.", FadeIn(pub), run_time=0.8)
        self.vo_wait()
        line("2753 is the private key. Only the owner knows it.", FadeIn(prv), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(size, phi, fits, ed)), VGroup(pub, prv).animate.move_to(P(2.6, 2.0)), run_time=0.7)
        letter = VGroup(serif("A", 60, INK, bold=True), MathTex(r"\to", color=INK, font_size=50),
                        serif("65", 56, INK)).arrange(RIGHT, buff=0.3).move_to(P(2.6, 0.6))
        l_l = note("how computers store the letter A", 15).next_to(letter, DOWN, buff=0.12)
        line("Now the message. Computers store the letter A as the number sixty-five. So let's send \"A\".",
             FadeIn(letter), FadeIn(l_l), run_time=0.8)
        self.vo_wait()
        mdot = Dot(big.pos(MSG, 0.2), radius=0.11, color=RED_INK)
        m_lab = note("65", 15, RED_INK).next_to(mdot, RIGHT, buff=0.05)
        lockeq = MathTex(r"65^{17} \text{ on the 3233-clock}", color=INK, font_size=34).move_to(P(2.6, -0.5))
        line("To lock it, raise sixty-five to the power seventeen, on the 3233-clock. [pause] It lands on 2790.",
             FadeIn(mdot), FadeIn(m_lab), FadeIn(lockeq), run_time=0.6)
        hops = VGroup()
        prev = MSG
        per = 0.22
        for v in HOPS[1:]:
            seg = Line(big.pos(prev, 0.2), big.pos(v, 0.2), color=RED_INK, stroke_width=1.6, stroke_opacity=0.55)
            hops.add(seg)
            self.play(Create(seg), mdot.animate.move_to(big.pos(v, 0.2)), run_time=per)
            prev = v
        c_lab = VGroup(padlock(True, 0.35), serif("2790", 34, RED_INK)).arrange(RIGHT, buff=0.15) \
            .next_to(lockeq, DOWN, buff=0.3)
        self.play(FadeIn(c_lab), run_time=0.5)
        self.vo_wait()
        nothing = note("without the private key, 2790 tells you nothing", 16, INK).next_to(c_lab, DOWN, buff=0.2)
        line("To anyone without the private key, 2790 says nothing.", FadeIn(nothing), FadeOut(m_lab), run_time=0.6)
        self.vo_wait()
        unl = MathTex(r"2790^{2753} \text{ on the 3233-clock}", color=RED_INK, font_size=34).move_to(P(2.6, -0.5))
        line("To unlock, the owner raises 2790 to the power 2753.", FadeOut(hops), FadeOut(nothing),
             FadeOut(lockeq), FadeOut(c_lab), FadeIn(unl), run_time=0.8)
        self.vo_wait()
        laps = ValueTracker(0)
        lap_l = always_redraw(lambda: note(f"lap {min(15, int(laps.get_value()))} of 15", 18, INK)
                              .move_to(big.c + DOWN * 0.1))
        spin = Line(big.c, big.pos(2790, 0.45), color=RED_INK, stroke_width=5)
        tot = MathTex(r"65^{17 \times 2753} = 65^{15 \times 3120 + 1}", color=INK, font_size=32).move_to(P(2.6, -1.3))
        line("Together, that's raising sixty-five to the power seventeen times 2753: fifteen full laps of the clock, and "
             "one step more. [pause] Sixty-five comes home.", FadeIn(spin), FadeIn(lap_l), FadeIn(tot), run_time=0.6)
        self.play(Rotate(spin, -15 * TAU, about_point=big.c), laps.animate.set_value(15.99), run_time=3.0,
                  rate_func=smooth)
        self.play(spin.animate.put_start_and_end_on(big.c, big.pos(MSG, 0.45)), mdot.animate.move_to(big.pos(MSG, 0.2)),
                  run_time=0.6)
        home = VGroup(serif("65", 34, RED_INK), MathTex(r"\to", color=INK, font_size=40),
                      serif("A", 40, RED_INK, bold=True)).arrange(RIGHT, buff=0.2).next_to(tot, DOWN, buff=0.3)
        self.play(FadeIn(home, scale=0.8), run_time=0.6)
        self.vo_wait()
        lap_l.clear_updaters()
        wipe(hdr, big, blabs, pub, prv, letter, l_l, mdot, unl, spin, lap_l, tot, home)

        # ================= why it stays locked =================
        hdr = scene_header("why it stays locked")
        line("So why can't anyone else work out 2753?", FadeIn(hdr), run_time=0.6)
        self.vo_wait()
        chain = VGroup(MathTex(r"2753", color=RED_INK, font_size=50), MathTex(r"\leftarrow", color=INK, font_size=50),
                       MathTex(r"3120", color=RED_INK, font_size=50), MathTex(r"\leftarrow", color=INK, font_size=50),
                       MathTex(r"61,\ 53", color=RED_INK, font_size=50), MathTex(r"\leftarrow", color=INK, font_size=50),
                       MathTex(r"3233", color=INK, font_size=50)).arrange(RIGHT, buff=0.35).move_to(P(0, 1.2))
        line("To find it, you need 3120. To get 3120, you need sixty-one and fifty-three.",
             LaggedStart(*[FadeIn(x) for x in chain[:5]], lag_ratio=0.35), run_time=2.0)
        self.vo_wait()
        steep = note("the hard direction of the one-way street", 18, RED_INK).next_to(chain[5:], DOWN, buff=0.35)
        line("And to get those from 3233, you have to split it. [pause] That's the hard direction of the one-way "
             "street.", FadeIn(chain[5:]), run_time=0.8)
        self.wait(max(0.3, rest() - 2.6))
        self.play(FadeIn(steep), Indicate(chain[5], color=RED_INK, scale_factor=1.5), run_time=0.9)
        self.vo_wait()
        small = note("3233: found on the 16th try (Part 2)", 17, INK).move_to(P(0, -0.6))
        large = note("hundreds of digits: no fast way known", 17, RED_INK).next_to(small, DOWN, buff=0.15)
        line("With 3233, trial division gets there on the sixteenth try. With a number hundreds of digits long, nobody "
             "knows a fast way.", FadeIn(small), run_time=0.6)
        self.wait(max(0.3, rest() - 2.8))
        self.play(FadeIn(large), run_time=0.6)
        self.vo_wait()
        wipe(chain, steep, small, large)
        rsa = VGroup(*[serif(ch, 90, RED_INK if i == 0 else INK, bold=True) for i, ch in enumerate("RSA")]) \
            .arrange(RIGHT, buff=0.6).move_to(P(0, 0.9))
        names = VGroup(note("Rivest", 18, INK), note("Shamir", 18, INK), note("Adleman", 18, INK))
        for n_, l_ in zip(names, rsa):
            n_.next_to(l_, DOWN, buff=0.2)
        for l_ in rsa:
            l_.set_color(INK)
        memo = note("MIT memo, April 1977", 16, SEPIA).move_to(P(0, -1.0))
        line("Rivest, Shamir and Adleman wrote it up in April 1977. Their initials gave the method its name: RSA.",
             FadeIn(names), FadeIn(memo), run_time=0.8)
        self.wait(max(0.3, rest() - 1.6))
        self.play(LaggedStart(*[FadeIn(l_, shift=UP * 0.1) for l_ in rsa], lag_ratio=0.2), run_time=0.9)
        self.vo_wait()
        wipe(hdr, rsa, names, memo)

        # ================= Gardner's challenge =================
        hdr = scene_header("forty quadrillion years")
        col = card(note("Scientific American · Mathematical Games · August 1977", 14, SEPIA),
                   serif("A new kind of cipher that would take", 24, INK),
                   serif("millions of years to break", 24, INK), note("Martin Gardner's column", 14)).move_to(P(0, 1.8))
        line("That summer, the writer Martin Gardner described RSA in his Mathematical Games column in Scientific "
             "American.", FadeIn(hdr), FadeIn(col, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        chal = VGroup(serif("challenge: a message locked with a 129-digit clock", 21, INK),
                      serif("prize: $100", 21, RED_INK)).arrange(DOWN, buff=0.1).move_to(P(0, 0.25))
        line("He printed a challenge: a short message, locked with a clock 129 digits long, and a hundred-dollar prize.",
             FadeIn(chal), run_time=0.8)
        self.vo_wait()
        est = card(note("Rivest's estimate, 1977, for a 125-digit number", 14, SEPIA),
                   serif("40 quadrillion years", 30, RED_INK)).move_to(P(0, -1.2))
        line("Rivest estimated that splitting a 125-digit number like this would take forty quadrillion years with the "
             "methods of the day.", FadeIn(est, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(col, chal, est)
        tl = NumberLine(x_range=[1977, 1995, 1], length=9.0, color=INK, tick_size=0.04).move_to(P(0, 1.9))
        t0 = VGroup(Dot(tl.n2p(1977), color=INK), note("1977", 14, INK).next_to(tl.n2p(1977), UP, buff=0.12))
        t1 = VGroup(Dot(tl.n2p(1994.3), color=RED_INK), note("April 1994", 14, RED_INK).next_to(tl.n2p(1994.3), UP,
                                                                                                buff=0.12))
        line("Seventeen years later, in April 1994, the message was opened.", Create(tl), FadeIn(t0), run_time=0.8)
        self.play(FadeIn(t1), run_time=0.5)
        self.vo_wait()
        rng = np.random.default_rng(129)
        dots = VGroup(*[Dot(P(rng.uniform(-6.0, 6.0), rng.uniform(-1.6, 1.1)), radius=0.03, color=SEPIA,
                            fill_opacity=0.9) for _ in range(1600)])
        d_l = note("about 1,600 computers · more than 600 volunteers (each dot a computer; positions illustrative)", 13,
                   INK).move_to(P(0, -1.95))
        who = note("coordinated by Derek Atkins, Michael Graff, Arjen Lenstra and Paul Leyland", 15, INK) \
            .move_to(P(0, 1.35))
        line("More than six hundred volunteers had lent spare time on about sixteen hundred computers, coordinated by "
             "Derek Atkins, Michael Graff, Arjen Lenstra and Paul Leyland.",
             LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.002), FadeIn(d_l), run_time=3.0)
        self.play(FadeIn(who), run_time=0.6)
        self.vo_wait()
        qs = card(note("Carl Pomerance, 1981 · from Part 2", 14, SEPIA), serif("the quadratic sieve", 24, INK)) \
            .move_to(P(0, -0.3))
        line("Their weapon was Carl Pomerance's quadratic sieve, from the last episode.",
             dots.animate.set_opacity(0.25), FadeIn(qs, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        msg_text = "THE MAGIC WORDS ARE SQUEAMISH OSSIFRAGE"
        typed = serif(msg_text, 30, RED_INK).move_to(P(0, -0.3))
        line("The message said: The magic words are squeamish ossifrage.", FadeOut(qs), FadeOut(dots), FadeOut(d_l),
             run_time=0.4)
        self.play(AddTextLetterByLetter(typed), run_time=2.4)
        self.vo_wait()
        grew = VGroup(note("RSA itself was fine", 18, INK), note("faster computers + cleverer factoring", 18, INK),
                      serif("so the clocks grew", 24, RED_INK)).arrange(DOWN, buff=0.12).move_to(P(0, -1.6))
        line("RSA itself was fine. What had changed was faster computers and cleverer factoring. [pause] So the clocks "
             "grew.", FadeIn(grew[0]), run_time=0.6)
        self.play(FadeIn(grew[1]), run_time=0.6)
        self.wait(max(0.3, rest() - 1.4))
        self.play(FadeIn(grew[2]), run_time=0.6)
        self.vo_wait()
        wipe(hdr, tl, t0, t1, who, typed, grew)

        # ================= the secret twist =================
        hdr = scene_header("the secret twist")
        ell = person("James Ellis", "GCHQ", "plain", 0.65).move_to(P(-4.5, 0.8))
        e_c = card(note("around 1970", 14, SEPIA), serif("such a lock should be possible", 20, INK)).move_to(P(-1.3, 1.3))
        line("There is a twist. In Britain, at the codebreaking agency GCHQ, James Ellis had shown around 1970 that such "
             "a lock should be possible.", FadeIn(hdr), FadeIn(ell), FadeIn(e_c, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        coc = person("Clifford Cocks", "GCHQ mathematician", "plain", 0.65).move_to(P(1.8, 0.8))
        c_c = card(note("1973", 14, SEPIA), serif("essentially RSA", 22, INK)).move_to(P(4.6, 1.3))
        stamp_c = stamp(r"\text{CLASSIFIED}", RED_INK, -8 * DEGREES, 34).move_to(P(4.6, 0.2))
        line("And in 1973, a young mathematician there, Clifford Cocks, described what was essentially RSA.",
             FadeIn(coc), FadeIn(c_c, shift=UP * 0.1), run_time=0.9)
        self.play(FadeIn(stamp_c, scale=1.3), run_time=0.5)
        self.vo_wait()
        rel = note("kept secret until GCHQ released it: 1 December 1997", 17, RED_INK).move_to(P(0, -1.2))
        line("It stayed secret until December 1997. Cocks could tell no one.", FadeIn(rel), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(ell, e_c, coc, c_c, stamp_c, rel)), run_time=0.4)
        aw = VGroup(card(note("ACM A. M. Turing Award · 2002", 14, SEPIA), serif("Rivest, Shamir, Adleman", 22, INK)),
                    card(note("ACM A. M. Turing Award · 2015", 14, SEPIA), serif("Diffie, Hellman", 22, INK))) \
            .arrange(RIGHT, buff=0.6).move_to(P(0, 0.6))
        line("Rivest, Shamir and Adleman later received the Turing Award, in 2002. Diffie and Hellman received it in "
             "2015.", FadeIn(aw[0], shift=UP * 0.1), run_time=0.8)
        self.wait(max(0.3, rest() - 2.6))
        self.play(FadeIn(aw[1], shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(hdr, aw)

        # ================= how big is the clock today =================
        hdr = scene_header("how big is the clock today?")
        rows = VGroup(*[serif(DIG617[i:i + 62], 15, INK) for i in range(0, 617, 62)]).arrange(DOWN, buff=0.06) \
            .move_to(P(0, 0.7))
        r_n = note("617 digits · an illustrative number, not a real key", 13).next_to(rows, DOWN, buff=0.15)
        line("Today a common RSA clock is 2048 binary digits long. Written in ordinary digits, that's a number six "
             "hundred and seventeen digits long.", FadeIn(hdr), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.15),
             FadeIn(r_n), run_time=2.4)
        self.vo_wait()
        self.play(FadeOut(VGroup(rows, r_n)), run_time=0.4)
        ax = Axes(x_range=[0, 650, 100], y_range=[0, 4, 1], x_length=8.0, y_length=3.4, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(1.4, 0.4))
        x_l = note("digits in the number split", 15, INK).next_to(ax, DOWN, buff=0.12).align_to(ax, RIGHT)
        data = [("1977 challenge · opened 1994", 129, FADED), ("2020", 250, SEPIA), ("September 2026", 270, SEPIA),
                ("a 2048-bit key (not split)", 617, RED_INK)]
        bars, labs = VGroup(), VGroup()
        for i, (lab, dig, colr) in enumerate(data):
            y = 3.5 - i
            r = Rectangle(width=ax.c2p(dig, 0)[0] - ax.c2p(0, 0)[0], height=0.45, stroke_width=0, fill_color=colr,
                          fill_opacity=0.85)
            r.move_to(ax.c2p(0, y), aligned_edge=LEFT)
            if i == 3:
                r.set_fill(opacity=0.0).set_stroke(RED_INK, 2.5)
                r = DashedVMobject(r, num_dashes=60)
            bars.add(r)
            labs.add(VGroup(note(lab, 14, INK).next_to(ax.c2p(0, y), LEFT, buff=0.15),
                            serif(str(dig), 20, colr).next_to(ax.c2p(dig, y), RIGHT, buff=0.12)))
        line("Every few years, someone splits a bigger number than ever before.", FadeIn(ax), FadeIn(x_l),
             FadeIn(bars[0]), FadeIn(labs[0]), run_time=0.8)
        self.vo_wait()
        cpu = note("about 2,700 core-years of computing", 14).next_to(bars[1], RIGHT, buff=0.9)
        line("In 2020, a team split a 250-digit RSA number, using about 2700 years of computer core time.",
             GrowFromEdge(bars[1], LEFT), FadeIn(labs[1]), run_time=1.0)
        self.play(FadeIn(cpu), run_time=0.5)
        self.vo_wait()
        line("And in September 2026, a 270-digit one.", GrowFromEdge(bars[2], LEFT), FadeIn(labs[2]), run_time=1.0)
        self.vo_wait()
        gap = note("each extra digit costs more than the one before", 15, RED_INK).move_to(P(1.4, -1.75))
        line("That still leaves 2048-bit keys far out of reach. The gap between 270 digits and 617 is much bigger than "
             "it looks, because every extra digit costs more than the one before.", Create(bars[3]), FadeIn(labs[3]),
             run_time=1.4)
        self.play(FadeIn(gap), run_time=0.6)
        self.vo_wait()
        wipe(hdr, ax, x_l, bars, labs, cpu, gap)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code = VGroup(Text(">>> pow(65, 17, 3233)", font="DejaVu Sans Mono", font_size=24, color=INK),
                      Text("2790", font="DejaVu Sans Mono", font_size=24, color=RED_INK),
                      Text(">>> pow(2790, 2753, 3233)", font="DejaVu Sans Mono", font_size=24, color=INK),
                      Text("65", font="DejaVu Sans Mono", font_size=24, color=RED_INK)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        code_c = ink_card(code, pad=0.3).move_to(P(-2.6, 0.7))
        code_n = note("pow(number, power, clock size)", 16, INK).next_to(code_c, DOWN, buff=0.18)
        line("Try it yourself, before we go on. Python has a command that does exactly this: it raises a number to a "
             "power on a clock.", FadeIn(tiy), FadeIn(code_c[0]), FadeIn(code_c[1]), FadeIn(code_n), run_time=0.8)
        self.vo_wait()
        line("Ask it for sixty-five to the power seventeen, on a clock of 3233. You'll get 2790.",
             FadeIn(code_c[2][0]), run_time=0.6)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(code_c[2][1]), run_time=0.5)
        self.vo_wait()
        line("Then ask for 2790 to the power 2753, on the same clock, and watch sixty-five come back.",
             FadeIn(code_c[2][2]), run_time=0.6)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(code_c[2][3]), run_time=0.5)
        self.vo_wait()
        own = card(note("your own keys", 15, SEPIA), serif("two primes p, q  →  n = p × q", 20, INK),
                   serif("(p − 1)(q − 1),  e,  d", 20, INK), note("how big before your friends can't split n?", 15,
                                                                   RED_INK)).move_to(P(3.3, 0.6))
        line("Then make keys from two primes of your own, and see how big the primes must be before your friends can't "
             "split the clock.", FadeIn(own, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        wipe(tiy, code_c, code_n, own)

        # ================= next: the machine that hears the rhythm =================
        hdr = scene_header("next: the machine that hears the rhythm")
        c2 = Clock(N, 1.8, P(-2.8, 0.4), labels=False, ticks=[0, 1000, 2000, 3000])
        line("But notice something about how this lock works.", FadeIn(hdr), Create(c2.face), FadeIn(VGroup(*c2[1:])),
             run_time=0.9)
        self.vo_wait()
        loop = VGroup(*[Line(c2.pos(a, 0.2), c2.pos(b, 0.2), color=SEPIA, stroke_width=1.4, stroke_opacity=0.6)
                        for a, b in zip(HOPS[:-1], HOPS[1:])])
        rhythm = note("everything repeats every 3120 steps", 18, INK).move_to(P(2.6, 1.3))
        line("The owner's way back is the rhythm of the clock. Everything repeats every 3120 steps.",
             LaggedStart(*[Create(s) for s in loop], lag_ratio=0.1), FadeIn(rhythm), run_time=2.0)
        self.vo_wait()
        thief = note("find the rhythm without the primes → open the lock", 18, RED_INK).move_to(P(2.6, 0.5))
        line("If someone could find that rhythm without knowing the two primes, they could open the lock too.",
             FadeIn(thief), run_time=0.8)
        self.vo_wait()
        hardn = note("for ordinary computers: as hard as splitting the number", 16, INK).move_to(P(2.6, -0.3))
        line("For an ordinary computer, finding the rhythm of a 617-digit clock is, as far as anyone knows, just as "
             "hard as splitting the number.", FadeIn(hardn), run_time=0.8)
        self.vo_wait()
        bl = card(note("Bell Labs · 1994", 15, SEPIA), serif("a very different kind of computer", 21, INK),
                  note("Part 4", 15, RED_INK)).move_to(P(2.6, -1.4))
        line("In 1994, a mathematician at Bell Labs worked out that a very different kind of computer could hear that "
             "rhythm almost at once.", FadeIn(bl, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        line("That's the next part.", Indicate(bl, color=RED_INK, scale_factor=1.05), run_time=1.0)
        self.vo_wait()
        wipe(hdr, c2, loop, rhythm, thief, hardn, bl)

        end = VGroup(serif("Science Stories", 40, INK), ornament(2.6),
                     note("The Lock With a Public Key · Part 3 of 5 · next, Part 4: the machine that hears the rhythm",
                          17),
                     note("facts checked against the ACM Turing Award pages, Gardner (1977), Pomerance (1996), "
                          "GCHQ, Schneier, Pengelley on Fermat, Euler (1763) and the 1994 and 2020 factoring reports",
                          14),
                     note("silhouettes stylised · every number computed and checked · the 617-digit number and the "
                          "volunteers' map are illustrations · Manim · synthetic narration", 14)) \
            .arrange(DOWN, buff=0.22).move_to(P(0, 0.3))
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.0)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class PublicLockThumb(Scene):
    """Still: manim -qh -s episodes/I095_public_lock.py PublicLockThumb
    Left: the 3233-clock with 65's seventeen hops to 2790 (red) and the way home (ink), padlock and key.
    Right: title, red hook 65 -> 2790 -> 65, three italic lines."""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        ck = Clock(N, 2.3, P(-3.6, 0.1), labels=False, ticks=[0, 1000, 2000, 3000])
        hop = VGroup(*[Line(ck.pos(a, 0.2), ck.pos(b, 0.2), color=RED_INK, stroke_width=2.4, stroke_opacity=0.8)
                       for a, b in zip(HOPS[:-1], HOPS[1:])])
        d1 = Dot(ck.pos(MSG, 0.2), radius=0.12, color=INK)
        d2 = Dot(ck.pos(2790, 0.2), radius=0.12, color=RED_INK)
        l1 = serif("A = 65", 26, INK, bold=True).next_to(d1, UP, buff=0.12)
        l2 = serif("2790", 26, RED_INK, bold=True).next_to(d2, LEFT, buff=0.12)
        lk = padlock(True, 0.55).move_to(P(-5.6, -2.3))
        ky = key_icon(0.7).move_to(P(-1.6, -2.4))
        self.add(ck, hop, d1, d2, l1, l2, lk, ky)
        t = VGroup(serif("The Lock", 70, INK, bold=True), serif("With a", 70, INK, bold=True),
                   serif("Public Key", 70, RED_INK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        hook = serif("65 → 2790 → 65", 44, RED_INK, bold=True)
        subs = VGroup(serif("RSA, explained with a clock", 28, INK, italic=True),
                      serif("Rivest's sleepless night", 28, SEPIA, italic=True),
                      serif("M.I.T., 1977 · Part 3 of 5", 26, FADED, italic=True)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
        block = VGroup(t, hook, subs).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        block.scale_to_fit_width(min(block.width, 6.0))
        block.move_to(P(3.4, 0)).align_to(P(0.5, 0, ), LEFT)
        self.add(block)


class PublicLockShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I095_public_lock.py PublicLockShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(shown, 25)]).arrange(DOWN, buff=0.07)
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

        def line(text, *anims, run_time=0.8):
            self.play(say(text), *anims, run_time=run_time)

        def rest():
            return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

        top = VGroup(serif("A lock with a", 26, INK, bold=True), serif("public key", 26, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.04).move_to(P(0, 3.0))
        lk = padlock(False, 0.7).move_to(P(-0.9, 1.4))
        lk2 = padlock(True, 0.7).move_to(P(-0.9, 1.4))
        ky = key_icon(0.8).move_to(P(1.0, 1.3))
        line("In 1976, two researchers described a lock that anyone can snap shut, but only one person can open.",
             FadeIn(top), FadeIn(lk), run_time=0.8)
        self.play(Transform(lk, lk2), run_time=0.6)
        self.play(FadeIn(ky, shift=LEFT * 0.1), run_time=0.6)
        self.vo_wait()
        nob = note("the idea: there · the mechanism: missing", 13, RED_INK).move_to(P(0, 0.4))
        line("Nobody had published a way to build it.", FadeIn(nob), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(lk, ky, nob)), run_time=0.4)
        ck = Clock(N, 1.35, P(0, 0.95), labels=False, ticks=[0, 1000, 2000, 3000])
        d = Dot(ck.pos(MSG, 0.15), radius=0.09, color=RED_INK)
        cap = VGroup(serif("A = 65", 20, INK, bold=True), MathTex(r"\to", font_size=30, color=INK),
                     serif("2790", 20, RED_INK, bold=True)).arrange(RIGHT, buff=0.12).move_to(P(0, -0.75))
        ex = note("a small example clock: 3233 positions", 12, FADED).next_to(ck, DOWN, buff=0.08)
        line("In April 1977, after a Passover dinner, Ron Rivest couldn't sleep. By morning he had the idea, and it "
             "worked like a clock.", Create(ck.face), FadeIn(VGroup(*ck[1:])), FadeIn(d), FadeIn(ex), run_time=1.0)
        self.vo_wait()
        line("Lock the letter A, stored as sixty-five, and it hops round the clock seventeen times. It lands on 2790.",
             run_time=0.3)
        prev = MSG
        segs = VGroup()
        per = max(0.15, (rest() - 0.8) / 16)
        for v in HOPS[1:]:
            seg = Line(ck.pos(prev, 0.15), ck.pos(v, 0.15), color=RED_INK, stroke_width=1.4, stroke_opacity=0.6)
            segs.add(seg)
            self.play(Create(seg), d.animate.move_to(ck.pos(v, 0.15)), run_time=per)
            prev = v
        self.play(FadeIn(cap), FadeOut(ex), run_time=0.5)
        self.vo_wait()
        qm = serif("?", 54, RED_INK, bold=True).move_to(P(0, 0.95))
        line("Anyone can lock a letter this way. So how does the owner, and only the owner, get it back?",
             FadeIn(qm, scale=0.7), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("The Lock With a Public Key", 17, INK), note("Part 3", 13, RED_INK))
                        .arrange(DOWN, buff=0.06), pad=0.16).move_to(P(0, 0.6)).set_z_index(6)
        self.wait(0.4)
        line("The full story is on the channel.", FadeOut(VGroup(ck, segs, d, qm, cap)), FadeIn(full, shift=UP * 0.1),
             run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(3.0)
