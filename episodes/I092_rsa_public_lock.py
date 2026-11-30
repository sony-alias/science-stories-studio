"""I092 The Lock With a Public Key, a Science Stories episode.

After S. Singh, The Code Book (1999).
Script and sources: episodes/I092_script.md

Render:  manim -qh --frame_rate 30 episodes/I092_rsa_public_lock.py PublicLock
Then:    scripts/finish_video.sh media/videos/I092_rsa_public_lock/1080p30/PublicLock.mp4 out/I092_rsa_public_lock.mp4
Thumb:   manim -qh -s episodes/I092_rsa_public_lock.py Thumbnail
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

# ---------- the toy key, checked ----------
PP, QQ = 61, 53
N = PP * QQ
PHI = (PP - 1) * (QQ - 1)
E, D = 17, 2753
MSG = 65
CIPH = pow(MSG, E, N)
assert N == 3233 and PHI == 3120
assert (E * D) % PHI == 1 and E * D == 15 * PHI + 1
assert MSG ** E == 6599743590836592050933837890625
assert CIPH == 2790 and pow(CIPH, D, N) == MSG
assert len(str(2 ** 2047)) == 617 and len(str(2 ** 2048 - 1)) == 617   # 2048-bit numbers have 617 digits
assert all(N % k for k in range(2, 53))                                  # 53 is the smallest factor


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
        sh.shift(UP * 0.28 + RIGHT * 0.0).rotate(-25 * DEGREES, about_point=P(-0.4, 0.75))
    return VGroup(sh, b, hole).scale(scale)


def key_icon(scale=1.0, color=RED_INK):
    bow = Circle(0.25, color=color, stroke_width=7)
    shaft = Line(P(0.25, 0), P(1.1, 0), color=color, stroke_width=7)
    teeth = VGroup(Line(P(0.85, 0), P(0.85, -0.2), color=color, stroke_width=7),
                   Line(P(1.05, 0), P(1.05, -0.25), color=color, stroke_width=7))
    return VGroup(bow, shaft, teeth).scale(scale)


def figure(name, sub, scale=0.6):
    c = cameo("plain", scale)
    c[2][1][0].set_opacity(0)     # stylised, clean-shaven
    lab = VGroup(serif(name, 20, INK), note(sub, 13)).arrange(DOWN, buff=0.03).next_to(c, DOWN, buff=0.12)
    return VGroup(c, lab)


def mono(text, size=20, color=INK):
    return Text(text, font="DejaVu Sans Mono", font_size=size, color=color)


class PublicLock(NarratedScene):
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
        title = serif("The Lock With a Public Key", 56).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how RSA was born, and why its keys keep growing", 26, FADED, italic=True) \
            .next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after S. Singh, The Code Book (1999)", 16).move_to([0, -2.6, 0])
        self.vo("Science Stories. The lock with a public key.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.1)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= three at MIT =================
        place = spaced("M.I.T. · 1977", 18, SEPIA).move_to(P(0, 3.05))
        trio = VGroup(figure("Ron Rivest", "computer scientist"), figure("Adi Shamir", "computer scientist"),
                      figure("Leonard Adleman", "mathematician")).arrange(RIGHT, buff=1.4).move_to(P(0, 0.5))
        sil_n = note("silhouettes stylised, not likenesses", 12).next_to(trio, DOWN, buff=0.15)
        line("M.I.T., 1977. Ron Rivest, Adi Shamir and Leonard Adleman are chasing an idea that sounds impossible.",
             FadeIn(place), LaggedStart(*[FadeIn(f, shift=UP * 0.1) for f in trio], lag_ratio=0.3), FadeIn(sil_n),
             run_time=1.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(place, trio, sil_n)), run_time=0.6)

        # ================= Diffie and Hellman's idea =================
        dh = VGroup(serif("New Directions in Cryptography", 24, INK),
                    note("W. Diffie and M. Hellman, IEEE Transactions on Information Theory, November 1976", 14)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.85))
        lock_open = padlock(False, 1.1).move_to(P(-3.2, 0.4))
        lock_shut = padlock(True, 1.1).move_to(P(-3.2, 0.4))
        anyone = note("anyone can snap it shut", 18, INK).next_to(lock_open, DOWN, buff=0.35)
        k = key_icon(1.2).move_to(P(3.0, 0.5))
        only = note("only one person holds the key", 18, RED_INK).next_to(k, DOWN, buff=0.5)
        line("In 1976, Whitfield Diffie and Martin Hellman had described public-key cryptography: a lock anyone can snap shut, but only one person can open.", FadeIn(dh), FadeIn(lock_open), run_time=1.0)
        self.play(FadeIn(anyone), Transform(lock_open, lock_shut), run_time=1.0)
        self.play(FadeIn(k, shift=LEFT * 0.2), FadeIn(only), run_time=0.8)
        self.vo_wait()
        self.play(FadeOut(VGroup(lock_open, anyone, k, only)), run_time=0.5)

        easy = Arrow(P(-2.6, 0.9), P(2.6, 0.9), buff=0, color=INK, stroke_width=5)
        hard = Arrow(P(2.6, -0.4), P(-2.6, -0.4), buff=0, color=RED_INK, stroke_width=5)
        xin = serif("input", 24, INK).next_to(easy, LEFT, buff=0.25)
        yout = serif("output", 24, INK).next_to(easy, RIGHT, buff=0.25)
        e_l = note("easy to compute", 17, INK).next_to(easy, UP, buff=0.12)
        h_l = note("hard to undo — unless you hold a secret", 17, RED_INK).next_to(hard, DOWN, buff=0.12)
        missing = note("no published scheme could yet encrypt with such a function", 15) \
            .move_to(P(0, -2.1))
        line("It needed a one-way function, easy to compute but hard to undo without a secret. No published scheme could yet encrypt with one.", FadeIn(xin), FadeIn(yout), GrowArrow(easy),
             FadeIn(e_l), run_time=1.0)
        self.play(GrowArrow(hard), FadeIn(h_l), run_time=1.0)
        self.play(FadeIn(missing), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(dh, easy, hard, xin, yout, e_l, h_l, missing)), run_time=0.6)

        # ================= forty candidates =================
        cards = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.75, height=0.5, stroke_color=INK,
                                          stroke_width=1.5, fill_color=PAPER_DARK, fill_opacity=1)
                         for _ in range(42)]).arrange_in_grid(6, 7, buff=0.14).move_to(P(-1.6, 0.4))
        crosses = VGroup(*[VGroup(Line(c.get_corner(DL), c.get_corner(UR)), Line(c.get_corner(UL), c.get_corner(DR)))
                           .set_stroke(RED_INK, 3) for c in cards])
        who = VGroup(note("Rivest and Shamir propose", 17, INK), note("Adleman breaks", 17, RED_INK),
                     serif("more than 40 fell", 24, INK)).arrange(DOWN, buff=0.15).move_to(P(4.3, 0.4))
        line("Rivest and Shamir proposed schemes, and Adleman, the mathematician, kept breaking them. More than forty fell.", FadeIn(who[0]), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.04), run_time=1.2)
        self.play(FadeIn(who[1]), LaggedStart(*[Create(x) for x in crosses], lag_ratio=0.04), run_time=1.6)
        self.play(FadeIn(who[2]), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cards, crosses, who)), run_time=0.6)

        # ================= the sleepless night =================
        night = spaced("April 1977", 18, SEPIA).move_to(P(0, 3.05))
        win = VGroup(Rectangle(width=3.2, height=2.6, stroke_color=INK, stroke_width=4, fill_color=BLUE_INK,
                               fill_opacity=0.35),
                     Line(P(0, -1.3), P(0, 1.3), color=INK, stroke_width=3),
                     Line(P(-1.6, 0), P(1.6, 0), color=INK, stroke_width=3)).move_to(P(-3.0, 0.5))
        moon = Circle(0.32, fill_color=PAPER, fill_opacity=1, stroke_width=0).move_to(win[0].get_center() + P(-0.8, 0.7))
        stars = VGroup(*[Dot(win[0].get_center() + P(x, y), radius=0.025, color=PAPER)
                         for x, y in ((0.5, 0.9), (1.1, 0.4), (-1.2, -0.3), (0.7, -0.8), (-0.3, -0.6), (1.2, -1.0))])
        story = VGroup(note("a Passover dinner at a student's house", 18, INK),
                       note("Rivest goes home and cannot sleep", 18, INK),
                       note("by morning: the core of the idea", 18, RED_INK)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.25).move_to(P(2.6, 0.5))
        line("Then, in April 1977, after a Passover dinner at a student's house, Rivest went home and could not "
             "sleep. By morning he had the core of the idea.", FadeIn(night), FadeIn(win), FadeIn(moon), FadeIn(stars),
             run_time=1.0)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.1) for s in story], lag_ratio=0.6), run_time=2.2)
        self.play(win[0].animate.set_fill(color="#e8c87a", opacity=0.45), FadeOut(moon), FadeOut(stars), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(night, win, story)), run_time=0.6)

        # ================= easy one way, hard the other =================
        mul = MathTex(r"61 \times 53", r"=", r"3233", color=INK, font_size=64).move_to(P(0, 1.6))
        mul_l = note("multiply: easy", 18, INK).next_to(mul, UP, buff=0.2)
        fac = MathTex(r"3233", r"=", r"\,?\, \times \,?\,", color=INK, font_size=64).move_to(P(0, -0.4))
        fac[2].set_color(RED_INK)
        fac_l = note("split into primes: hard", 18, RED_INK).next_to(fac, DOWN, buff=0.2)
        line("The trick: multiplying two large primes is easy. Splitting the product back into them is hard.", Write(mul), FadeIn(mul_l), run_time=1.0)
        self.play(Write(fac), FadeIn(fac_l), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(mul, mul_l, fac, fac_l)), run_time=0.5)

        # ================= a tiny lock =================
        head = spaced("a tiny lock", 18, SEPIA).move_to(P(0, 3.05))
        rows = VGroup(
            MathTex(r"p = 61,\quad q = 53", color=INK, font_size=40),
            MathTex(r"n = p \times q = 3233", color=INK, font_size=40),
            MathTex(r"(p-1)(q-1) = 60 \times 52 = 3120", color=RED_INK, font_size=40),
            MathTex(r"e = 17", color=INK, font_size=40),
            MathTex(r"d = 2753", color=RED_INK, font_size=40),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(P(-3.3, 0.35))
        pub = VGroup(padlock(True, 0.55, INK), serif("public", 18, INK)).arrange(RIGHT, buff=0.2)
        prv = VGroup(key_icon(0.6), serif("private", 18, RED_INK)).arrange(RIGHT, buff=0.2)
        pub.next_to(rows[1], RIGHT, buff=0.5)
        line("A tiny lock. Take the primes sixty-one and fifty-three. Their product, n, is 3233, and it is public.", FadeIn(head), Write(rows[0]), run_time=1.0)
        self.play(Write(rows[1]), FadeIn(pub), run_time=1.0)
        self.vo_wait()
        line("From the primes, only you can work out sixty times fifty-two: 3120.",
             Write(rows[2]), run_time=1.2)
        self.vo_wait()
        pub2 = pub.copy().next_to(rows[3], RIGHT, buff=0.5)
        prv.next_to(rows[4], RIGHT, buff=0.5)
        check = MathTex(r"17 \times 2753 = 46801 = 15 \times 3120 + 1", color=INK, font_size=34)
        check_c = ink_card(check, pad=0.18).move_to(P(3.3, -1.7))
        line("Choose a public exponent, e equals seventeen. The private key, d, is 2753, because seventeen times 2753 is one more than a multiple of 3120.", Write(rows[3]), FadeIn(pub2), run_time=1.0)
        self.play(Write(rows[4]), FadeIn(prv), run_time=1.0)
        self.play(FadeIn(check_c, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(check_c), VGroup(rows, pub, pub2, prv).animate.scale(0.75).to_corner(UL, buff=0.6)
                  .shift(DOWN * 0.3), run_time=0.8)

        # lock and unlock
        m = serif("65", 56, INK).move_to(P(-1.7, 1.0))
        m_l = note("message", 15).next_to(m, UP, buff=0.1)
        lk = MathTex(r"65^{17} \bmod 3233", color=INK, font_size=40).move_to(P(2.2, 1.7))
        big = MathTex(r"65^{17} = 6\,599\,743\,590\,836\,592\,050\,933\,837\,890\,625", color=FADED, font_size=30) \
            .move_to(P(2.9, 0.95))
        big_n = note("divide by 3233, keep the remainder", 15).next_to(big, DOWN, buff=0.1)
        c = serif("2790", 56, RED_INK).move_to(P(2.2, -0.6))
        c_l = note("locked", 15, RED_INK).next_to(c, DOWN, buff=0.1)
        lock_ic = padlock(True, 0.45).next_to(c, LEFT, buff=0.3)
        line("To lock the message sixty-five, anyone raises it to the seventeenth power, divides by 3233, and keeps the remainder: 2790.", FadeIn(m), FadeIn(m_l), run_time=0.6)
        self.play(Write(lk), run_time=0.8)
        self.play(FadeIn(big), FadeIn(big_n), run_time=1.0)
        self.play(TransformFromCopy(m, c), FadeIn(c_l), FadeIn(lock_ic), run_time=1.2)
        self.vo_wait()
        unl = MathTex(r"2790^{2753} \bmod 3233 = 65", color=RED_INK, font_size=40).move_to(P(1.8, -2.1))
        line("To unlock, raise 2790 to the power 2753, keep the remainder, and sixty-five comes back.",
             FadeOut(big), FadeOut(big_n), Write(unl), run_time=1.2)
        self.play(Indicate(m, color=RED_INK), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(m, m_l, lk, c, c_l, lock_ic, unl)), run_time=0.5)

        chain = VGroup(MathTex(r"d", color=RED_INK, font_size=48), MathTex(r"\leftarrow", color=INK, font_size=48),
                       MathTex(r"3120", color=RED_INK, font_size=48), MathTex(r"\leftarrow", color=INK, font_size=48),
                       MathTex(r"61 \times 53", color=RED_INK, font_size=48),
                       MathTex(r"\leftarrow", color=INK, font_size=48), MathTex(r"3233", color=INK, font_size=48)) \
            .arrange(RIGHT, buff=0.35).move_to(P(1.2, 0.6))
        seen = note("everyone sees e = 17 and n = 3233", 17, INK).next_to(chain, UP, buff=0.5)
        need = note("but the path to d runs through the factors", 17, RED_INK).next_to(chain, DOWN, buff=0.4)
        line("Finding d needs 3120, and that needs the primes inside 3233.", FadeIn(seen), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(x) for x in reversed(chain)], lag_ratio=0.25), FadeIn(need), run_time=2.0)
        self.vo_wait()
        tries = note("trial division finds 53 after a few dozen tries", 16, INK).next_to(need, DOWN, buff=0.3)
        hundreds = note("a 600-digit n: no known fast method on ordinary computers", 16, RED_INK) \
            .next_to(tries, DOWN, buff=0.15)
        line("For 3233, that takes a moment. For a number hundreds of digits long, nobody knows a fast way.",
             FadeIn(tries), run_time=0.6)
        self.play(FadeIn(hundreds), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(head, rows, pub, pub2, prv, chain, seen, need, tries, hundreds)),
                  run_time=0.6)

        # ================= Gardner's challenge =================
        sa = ink_card(VGroup(note("Scientific American · Mathematical Games · August 1977", 15, SEPIA),
                             serif("A new kind of cipher that would take", 26, INK),
                             serif("millions of years to break", 26, INK),
                             note("column by Martin Gardner, from the MIT memo of April 1977", 14))
                      .arrange(DOWN, buff=0.08), pad=0.28).move_to(P(0, 1.9))
        chal = VGroup(serif("challenge: a message locked with a 129-digit n", 20, INK),
                      serif("prize: $100", 20, RED_INK)).arrange(DOWN, buff=0.1).move_to(P(0, 0.0))
        line("In August 1977, Martin Gardner published the scheme in Scientific American, with a 129-digit challenge and a hundred-dollar prize.", FadeIn(sa, shift=UP * 0.1), run_time=1.0)
        self.play(FadeIn(chal), run_time=0.8)
        self.vo_wait()
        tl = NumberLine(x_range=[1977, 1995, 1], length=9.0, color=INK, include_ticks=True, tick_size=0.04) \
            .move_to(P(0, -1.5))
        t0 = VGroup(Dot(tl.n2p(1977), color=INK), note("1977: challenge set", 15, INK).next_to(tl.n2p(1977), DOWN,
                                                                                              buff=0.15))
        t1 = VGroup(Dot(tl.n2p(1994.3), color=RED_INK),
                    note("April 1994: decoded", 15, RED_INK).next_to(tl.n2p(1994.3), DOWN, buff=0.15))
        grow = serif("keys must grow", 26, RED_INK).next_to(tl, UP, buff=0.25)
        line("His headline said such a cipher would take millions of years to break. The message was decoded in April 1994. Keys had to grow.", Create(tl), FadeIn(t0), run_time=1.0)
        self.play(FadeIn(t1), run_time=0.8)
        self.play(FadeIn(grow), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(sa, chal, tl, t0, t1, grow)), run_time=0.6)

        # ================= the secret twist =================
        cocks = figure("Clifford Cocks", "GCHQ mathematician", 0.75).move_to(P(-3.6, 0.5))
        sec = ink_card(VGroup(spaced("classified", 16, RED_INK),
                              serif("1973: essentially the same system", 22, INK),
                              note("at GCHQ, Britain's codebreaking agency", 15),
                              note("released 1 December 1997", 15, RED_INK)).arrange(DOWN, buff=0.08),
                       pad=0.25).move_to(P(2.4, 0.6))
        line("The twist: in 1973, Clifford Cocks, at Britain's codebreaking agency GCHQ, had described essentially the same system. It stayed secret until 1997.", FadeIn(cocks), run_time=0.8)
        later = note("Rivest, Shamir and Adleman: Communications of the ACM, February 1978 · Turing Award, 2002", 14,
                     INK).move_to(P(0, -2.3))
        self.play(FadeIn(sec, shift=LEFT * 0.1), run_time=0.8)
        self.play(FadeIn(later), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cocks, sec, later)), run_time=0.6)

        # ================= key sizes =================
        bx = Axes(x_range=[0, 650, 100], y_range=[0, 3, 1], x_length=7.5, y_length=3.2, tips=False,
                  axis_config={"color": INK, "stroke_width": 2, "include_ticks": False}).move_to(P(1.6, 0.6))
        x_l = note("decimal digits in n", 15, INK).next_to(bx, DOWN, buff=0.12).align_to(bx, RIGHT)
        data = [("1977 challenge, broken 1994", 129, FADED), ("factored 2020 (829 bits)", 250, SEPIA),
                ("RSA-2048 key", 617, RED_INK)]
        bars, labs = VGroup(), VGroup()
        for i, (lab, dig, col) in enumerate(data):
            y = 2.5 - i
            r = Rectangle(width=bx.c2p(dig, 0)[0] - bx.c2p(0, 0)[0], height=0.5, stroke_width=0, fill_color=col,
                          fill_opacity=0.85)
            r.move_to(bx.c2p(0, y), aligned_edge=LEFT)
            bars.add(r)
            labs.add(VGroup(note(lab, 15, INK).next_to(bx.c2p(0, y), LEFT, buff=0.15),
                            serif(str(dig), 20, col).next_to(r, RIGHT, buff=0.12)))
        for l in labs:
            if l[0].get_left()[0] < -6.5:
                l[0].shift(RIGHT * (-6.5 - l[0].get_left()[0]))
        line("Today a common key is 2048 bits: a number about six hundred and seventeen digits long.",
             FadeIn(bx), FadeIn(x_l), FadeIn(bars[0]), FadeIn(labs[0]), run_time=0.8)
        self.play(GrowFromEdge(bars[2], LEFT), FadeIn(labs[2]), run_time=1.5)
        self.vo_wait()
        cpu = note("about 2,700 core-years of computing · Boudot, Gaudry, Guillevic, Heninger, Thomé, Zimmermann", 13) \
            .move_to(P(0, -1.6))
        line("In 2020, a team factored a 250-digit challenge number, using about 2700 years of computer core time.", GrowFromEdge(bars[1], LEFT), FadeIn(labs[1]), run_time=1.2)
        self.play(FadeIn(cpu), run_time=0.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(bx, x_l, bars, labs, cpu)), run_time=0.6)

        # ================= quantum and NIST =================
        qc = ink_card(VGroup(note("C. Gidney (Google), May 2025 — an estimate", 15, SEPIA),
                             serif("2048-bit RSA in under a week", 24, INK),
                             serif("with under a million noisy qubits", 24, INK),
                             note("no machine that large exists yet", 15, RED_INK)).arrange(DOWN, buff=0.08),
                      pad=0.25).move_to(P(0, 1.7))
        qubits = VGroup(*[Circle(0.09, color=BLUE_INK, stroke_width=2) for _ in range(40)]) \
            .arrange_in_grid(4, 10, buff=0.18).move_to(P(0, -0.6))
        line("In 2025, Craig Gidney of Google estimated that a machine with under a million noisy qubits could break a 2048-bit key in under a week. None that large exists yet.", FadeIn(qc, shift=UP * 0.1), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(q) for q in qubits], lag_ratio=0.03), run_time=1.6)
        self.vo_wait()
        self.play(FadeOut(qubits), qc.animate.scale(0.8).move_to(P(0, 2.4)), run_time=0.6)
        nl = NumberLine(x_range=[2026, 2036, 1], length=10.0, color=INK, tick_size=0.05).move_to(P(0, 0.0))
        yrs = VGroup(*[note(str(y), 14, INK).next_to(nl.n2p(y), DOWN, buff=0.12) for y in (2026, 2030, 2035)])
        dep = Rectangle(width=nl.n2p(2035)[0] - nl.n2p(2030)[0], height=0.28, stroke_width=0, fill_color=SEPIA,
                        fill_opacity=0.5).move_to((nl.n2p(2030) + nl.n2p(2035)) / 2 + UP * 0.2)
        dis = Rectangle(width=nl.n2p(2036)[0] - nl.n2p(2035)[0], height=0.28, stroke_width=0, fill_color=RED_INK,
                        fill_opacity=0.7).move_to((nl.n2p(2035) + nl.n2p(2036)) / 2 + UP * 0.2)
        dep_l = note("deprecated after 2030", 15, SEPIA).next_to(dep, UP, buff=0.1)
        dis_l = note("disallowed after 2035", 15, RED_INK).next_to(dis, UP, buff=0.1).shift(LEFT * 0.4)
        nist_n = note("NIST IR 8547 (final), for quantum-vulnerable public-key methods such as RSA", 14) \
            .move_to(P(0, -1.3))
        line("So NIST's plan says keys like these should be deprecated after 2030 and disallowed after 2035, replaced by post-quantum methods.", Create(nl), FadeIn(yrs), run_time=0.8)
        self.play(FadeIn(dep), FadeIn(dep_l), run_time=0.8)
        self.play(FadeIn(dis), FadeIn(dis_l), FadeIn(nist_n), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(qc, nl, yrs, dep, dis, dep_l, dis_l, nist_n)), run_time=0.6)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.05))
        code1 = VGroup(mono(">>> pow(65, 17, 3233)"), mono("2790", color=RED_INK),
                       mono(">>> pow(2790, 2753, 3233)"), mono("65", color=RED_INK)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        card1 = ink_card(code1, pad=0.3).move_to(P(-3.0, 0.9))
        c1n = note("Python: pow(base, exponent, modulus)", 13).next_to(card1, DOWN, buff=0.1)
        line("Try it yourself. In Python, pow of sixty-five, seventeen, 3233 gives 2790. Pow of 2790, 2753, 3233 gives sixty-five back.", FadeIn(tiy), FadeIn(card1, shift=UP * 0.1), FadeIn(c1n), run_time=1.0)
        self.vo_wait()
        steps = VGroup(note("1. pick two primes p and q", 17, INK), note("2. n = p × q,  e = 17 (or 65537)", 17, INK),
                       note("3. d = pow(e, -1, (p-1)*(q-1))", 17, INK),
                       note("4. time how long it takes to split n", 17, RED_INK),
                       note("   as the primes get bigger", 17, RED_INK)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        card2 = ink_card(steps, pad=0.25).move_to(P(3.2, 0.2))
        warn = note("e must share no factor with (p-1)(q-1) · Python 3.8+", 13).next_to(card2, DOWN, buff=0.1)
        line("Then build keys from your own primes, and time how long splitting n takes as they grow.", FadeIn(card2, shift=UP * 0.1), FadeIn(warn), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, card1, c1n, card2, warn)), run_time=0.6)

        # ================= close =================
        lk2 = padlock(True, 1.0).move_to(P(-0.9, 1.3))
        k2 = key_icon(0.9).next_to(lk2, RIGHT, buff=0.5)
        last = VGroup(serif("A sleepless night after a Passover dinner,", 28, INK),
                      serif("and a lock that still guards secrets today.", 28, INK)).arrange(DOWN, buff=0.12) \
            .move_to(P(0, -0.6))
        line("A sleepless night after a Passover dinner, and a lock that still guards secrets today.", FadeIn(lk2),
             FadeIn(k2), FadeIn(last), run_time=1.2)
        self.vo_wait()
        self.wait(0.4)
        self.play(clear(), FadeOut(VGroup(lk2, k2, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after S. Singh, The Code Book (1999) · sources in the episode notes", 17),
                     note("facts checked against Gardner (1977), HLF SciLogs, Schneier, GCHQ, UC San Diego, "
                          "arXiv (Gidney 2025) and Quantum Computing Report on NIST IR 8547", 17),
                     note("silhouettes stylised · toy key and arithmetic computed exactly · Manim · synthetic narration",
                          15)).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for mm in end:
            if mm.width > 12.8:
                mm.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(1.3)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


class Thumbnail(Scene):
    """Still for the thumbnail: manim -qh -s episodes/I092_rsa_public_lock.py Thumbnail"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        lk = padlock(True, 2.6).move_to(P(-3.6, 0.4))
        k = key_icon(1.6).move_to(P(-3.3, -2.3))
        t1 = serif("The Lock", 80, INK, bold=True)
        t2 = serif("With a", 80, INK, bold=True)
        t3 = serif("Public Key", 80, RED_INK, bold=True)
        t4 = MathTex(r"3233 = 61 \times 53", color=INK).scale(1.3)
        t5 = serif("RSA · M.I.T., 1977", 28, INK, italic=True)
        txt = VGroup(t1, t2, t3, t4, t5).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        if txt.width > 6.4:
            txt.scale_to_fit_width(6.4)
        txt.move_to(P(3.2, -0.1))
        self.add(lk, k, txt)
