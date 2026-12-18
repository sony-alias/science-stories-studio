"""I011 DRY RUN (branch dry-run/I011): a shadow of episodes/I011_shannon_switches.py re-authored to SCRIPT_STYLE.md.

The original episode file is untouched; this file imports its circuit parts and keeps its picture geometry, and only
re-authors the narration: the five-part arc (cold open on the relay tangle, the naive fix and its bottleneck, the
one-switch toy model, the turning point with its trade-offs, a callback to the room-sized machine), contractions,
grouped 2-3 sentence beats timed with self.cue(), one uniform VOICE_SPEED (0.93), self.wait() breathing room, and no
burnt-in subtitles (v2). The "Science Stories" title label and spoken channel name are gone.

Render:  manim -qh --disable_caching --frame_rate 30 episodes/I011_shannon_switches_dryrun.py ShannonSwitchesV2
Then:    scripts/finish_video.sh --music default --music-lufs -46 \
             media/videos/I011_shannon_switches_dryrun/1080p30/ShannonSwitchesV2.mp4 out/dryrun_I011/I011_v2.mp4
Thumbs:  manim -qh -s episodes/I011_shannon_switches_dryrun.py I011Thumb   (and I011ThumbB)
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "kit"))
import worlds_of_flow as wof  # noqa: E402
from worlds_of_flow import *  # noqa: E402,F401,F403
import dark_mode as dm  # noqa: E402

# the original episode, imported for its circuit parts (it is not modified)
_spec = importlib.util.spec_from_file_location("I011_original", os.path.join(HERE, "I011_shannon_switches.py"))
orig = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(orig)
Switch, Lamp, battery_v, wire = orig.Switch, orig.Lamp, orig.battery_v, orig.wire
series_circuit, parallel_circuit, truth_table, row_box = (orig.series_circuit, orig.parallel_circuit,
                                                          orig.truth_table, orig.row_box)
gear, integrator, relay, two_terminal, led, resistor = (orig.gear, orig.integrator, orig.relay, orig.two_terminal,
                                                        orig.led, orig.resistor)
GLOW = orig.GLOW

wof.VOICE_SPEED = float(os.environ.get("WOF_SPEED", "0.93"))   # SCRIPT_STYLE.md: one speed for the whole episode
BREATH = 0.6          # SCRIPT_STYLE.md: 0.5-0.75 s of silence between normal-speed beats
TURN = 1.2            # at a section turn

PRONOUNCE.update({
    # switch names said as letters (the voice reads a lone "A" as "uh"); the original's entries stay in force too
    "A is closed and B is closed": "ˈeɪ ɪz klˈoʊzd ænd bˈiː ɪz klˈoʊzd",
    "A is closed or B is closed": "ˈeɪ ɪz klˈoʊzd ɔːɹ bˈiː ɪz klˈoʊzd",
    "A, and B or C": "ˈeɪ, ænd bˈiː ɔːɹ sˈiː",
    # audio_qa.py gate: names whose phonemes were checked and are right as the voice says them (no audio change)
    "Claude Shannon": "Claude Shannon", "Shannon's": "Shannon's", "Shannon": "Shannon",
    "Vannevar Bush's": "Vannevar Bush's", "University of Michigan": "University of Michigan",
    "George Boole": "George Boole",
})


class Beats:
    """SCRIPT_STYLE.md beats: say() starts a grouped call after at least BREATH s of silence; cue() lands a picture
    change on a later sentence of the same call; turn() is a section pause."""

    def say(self, text, gap=BREATH):
        self.vo_wait()
        end = getattr(self, "_clip_end", None)
        if end is not None:
            short = gap - (self.renderer.time - end)
            if short > 0.03:
                self.wait(short)
        self._line_start = self.renderer.time
        self.vo(text)
        self._clip_end = self._vo_end - self.VO_GAP

    def turn(self):
        self.vo_wait()
        self.wait(max(0.0, TURN - self.VO_GAP))

    def rest(self):
        return max(0.3, getattr(self, "_vo_end", 0) - self.renderer.time)

    def cue(self, upto):
        import soundfile as sf
        path, _ = speak(upto)
        a, sr = sf.read(path)
        a = a.mean(axis=1) if a.ndim > 1 else a
        nz = np.nonzero(np.abs(a) > 1e-3)[0]
        t = self._line_start + ((nz[-1] / sr) if len(nz) else len(a) / sr) + 0.05
        log = os.environ.get("CUE_LOG")
        if log:
            with open(log, "a") as f:
                f.write(f"{t:.3f}\t{upto}\n")
        if t - self.renderer.time > 0.03:
            self.wait(t - self.renderer.time)


class ShannonSwitchesV2(Beats, NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.6)

        def set_all(pairs, lamp, on, rt=0.5):
            anims = [s.set(v) for s, v in pairs]
            anims = [a for a in anims if a is not None]
            la = lamp.set(on) if lamp is not None else None
            if la is not None:
                anims.append(la)
            if anims:
                self.play(*anims, run_time=rt)

        # ================= 1. COLD OPEN: the machine, the relays, the tangle =================
        place = serif("Cambridge, Massachusetts · 1937", 22, SEPIA, italic=True).move_to([0, 3.15, 0])
        shannon = cameo("modern", 0.75)
        shannon[2][1][0].set_fill(opacity=0)
        s_name = serif("Claude Shannon", 24, INK).next_to(shannon, DOWN, buff=0.15)
        s_dates = serif("1916 – 2001 · aged 21 in 1937", 16, FADED, italic=True).next_to(s_name, DOWN, buff=0.06)
        who = VGroup(shannon, s_name, s_dates).move_to([-4.6, 0.3, 0])
        table = Rectangle(width=7.4, height=0.18, color=INK, stroke_width=2, fill_color=PAPER_DARK, fill_opacity=1)
        table.move_to([1.6, -1.35, 0])
        legs = VGroup(*[Line([x, -1.44, 0], [x, -2.4, 0], color=INK, stroke_width=3) for x in (-1.9, 5.1)])
        shaft = Line([-2.1, 1.75, 0], [5.3, 1.75, 0], color=INK, stroke_width=4)
        ints = VGroup(*[integrator(x, -0.45) for x in (-0.9, 1.6, 4.1)])
        gears = VGroup(*[gear((x, 1.75), r=0.3) for x in (-0.55, 1.95, 4.45)])
        rods = VGroup(*[Line([x + 0.35, 0.6, 0], [x + 0.35, 1.45, 0], color=RED_INK, stroke_width=2)
                        for x in (-0.9, 1.6, 4.1)])
        dan = VGroup(table, legs, ints, rods, shaft, gears)
        dlab = serif("differential analyzer (schematic)", 18, FADED, italic=True).move_to([1.6, 2.45, 0])
        self.say("It's 1937, and a twenty-one-year-old graduate student at M.I.T. named Claude Shannon is "
                 "babysitting a machine the size of a room.")
        self.play(FadeIn(place), FadeIn(who, shift=UP * 0.15), run_time=1.2)
        self.play(FadeIn(dan, lag_ratio=0.1), FadeIn(dlab), run_time=1.4)
        for g in gears:
            g.add_updater(lambda m, dt: m.rotate(-1.4 * dt))
        self.say("It's Vannevar Bush's differential analyzer. Shafts, gears and spinning discs solve equations just "
                 "by turning.")
        self.play(Indicate(shaft, color=RED_INK, scale_factor=1.0), run_time=1.0)
        self.cue("It's Vannevar Bush's differential analyzer.")
        self.play(*[Indicate(it[2], color=RED_INK, scale_factor=1.08) for it in ints], run_time=1.2)

        rel = relay(1.0, 0.0).scale(1.4, about_point=[1.8, 0.4, 0])
        rlabs = VGroup(serif("coil", 20, FADED, italic=True).next_to(rel.core, LEFT, buff=0.55),
                       serif("contact", 20, FADED, italic=True).move_to([3.1, 2.0, 0]),
                       serif("a relay", 26, SEPIA, italic=True).move_to([1.8, 2.45, 0]))
        state = serif("current flows", 22, RED_INK, italic=True).move_to([4.2, 0.0, 0])
        self.say("Running it takes a control circuit packed with relays. A relay's just a switch, flipped by an "
                 "electromagnet.")
        self.play(FadeOut(VGroup(ints, rods, table, legs, dlab)), run_time=0.8)
        for g in gears:
            g.clear_updaters()
        self.play(FadeOut(VGroup(shaft, gears)), FadeIn(rel), FadeIn(rlabs), run_time=1.0)
        self.cue("Running it takes a control circuit packed with relays.")
        self.play(rel.core.animate.set_fill(RED_INK, opacity=0.55),
                  Rotate(rel.arm, angle=-13 * DEGREES, about_point=rel.pivot.get_center()), FadeIn(state),
                  run_time=0.8)
        self.say("Current flows, or it doesn't. That's everything a relay can say.")
        self.play(rel.core.animate.set_fill(PAPER_DARK, opacity=1),
                  Rotate(rel.arm, angle=13 * DEGREES, about_point=rel.pivot.get_center()),
                  Transform(state, serif("no current", 22, FADED, italic=True).move_to([4.2, 0.0, 0])), run_time=0.8)

        rng = np.random.default_rng(1937)
        few = VGroup(*[Switch(-0.5 + 1.5 * i, 0.2 + 1.5 * i, 0.6, closed=bool(i % 2)) for i in range(3)])
        few_w = VGroup(*[wire((0.2 + 1.5 * i, 0.6), (1.0 + 1.5 * i, 0.6)) for i in range(2)])
        many = VGroup()
        for i in range(8):
            for j in range(6):
                x, y = -1.6 + 0.85 * i, 2.3 - 0.75 * j
                many.add(Switch(x, x + 0.45, y, closed=bool(rng.integers(0, 2)), color=INK).scale(0.8))
        tangle = VGroup()
        pts = [m.get_center() for m in many]
        for k in range(70):
            a, b = rng.choice(len(pts), 2, replace=False)
            tangle.add(ArcBetweenPoints(pts[a], pts[b], angle=rng.uniform(-1.6, 1.6), color=SEPIA,
                                        stroke_width=1.3, stroke_opacity=0.6))
        self.say("Wire three of them together and you can say exactly what'll happen. Wire a hundred, and nobody "
                 "can.")
        self.play(FadeOut(VGroup(rel, rlabs, state)), FadeIn(VGroup(few, few_w).scale(1.5).move_to([1.6, 0.6, 0])),
                  run_time=0.9)
        self.cue("Wire three of them together and you can say exactly what'll happen.")
        self.play(FadeOut(VGroup(few, few_w)), FadeIn(many, lag_ratio=0.02), run_time=1.0)
        self.play(Create(tangle, lag_ratio=0.03), run_time=1.6)
        self.turn()

        # title card after the cold open (no spoken channel name)
        orn1 = ornament(3.4).move_to([0, 1.55, 0])
        title = serif("The Most Important Master's Thesis", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("Claude Shannon · M.I.T. · 1937", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = serif("after Jimmy Soni and Rob Goodman, A Mind at Play (Simon & Schuster, 2017)", 16, FADED,
                       italic=True).move_to([0, -3.2, 0])
        self.say("This is the story of how he untangled it, in what's been called the most important master's "
                 "thesis of the century.")
        self.play(FadeOut(VGroup(many, tangle, who, place)), run_time=0.7)
        self.play(GrowFromCenter(orn1), Write(title), run_time=1.5)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.turn()
        self.play(FadeOut(VGroup(orn1, title, sub, orn2, credit)), run_time=0.7)

        # ================= 2. THE NAIVE FIX, AND WHY IT BREAKS =================
        many.set_opacity(1)
        tangle.set_stroke(opacity=0.6)
        self.say("So how did engineers cope? They traced every path by hand, flipped switches, and watched the "
                 "lamps.")
        self.play(FadeIn(many), FadeIn(tangle), run_time=0.8)
        self.play(LaggedStart(*[Indicate(many[i], color=RED_INK, scale_factor=1.2) for i in (3, 17, 29, 40)],
                              lag_ratio=0.4), run_time=1.8)
        combos = MathTex(r"2^{100} \approx 10^{30}", font_size=60, color=RED_INK)
        combos_c = ink_card(combos, pad=0.25).move_to([1.6, 0.4, 0])
        self.say("That's fine for three relays. But a hundred switches have more on-off combinations than you "
                 "could test in the lifetime of the universe.")
        self.play(many.animate.set_opacity(0.3), tangle.animate.set_stroke(opacity=0.2), run_time=0.9)
        self.cue("That's fine for three relays.")
        self.play(FadeIn(combos_c, scale=0.9), run_time=0.8)
        q = serif("Could you calculate with switches?", 34, RED_INK, italic=True)
        qc = ink_card(q).move_to([1.6, 0.4, 0])
        self.say("Shannon wanted a way to calculate with switches, the way you and I calculate with numbers.")
        self.play(ReplacementTransform(combos_c, qc), run_time=0.9)
        self.turn()
        self.play(FadeOut(VGroup(many, tangle, qc)), run_time=0.8)

        # ================= Michigan and Boole =================
        place2 = serif("University of Michigan · Philosophy 33: Introduction to Logic", 22, SEPIA,
                       italic=True).move_to([0, 3.15, 0])
        self.say("The answer came from an unlikely place, a philosophy class he'd taken back at the University of "
                 "Michigan.")
        self.play(FadeIn(place2), run_time=0.8)
        boole = cameo("beard", 0.75)
        b_name = serif("George Boole", 24, INK).next_to(boole, DOWN, buff=0.15)
        b_dates = serif("1815 – 1864 · logic as algebra, 1847 and 1854", 16, FADED, italic=True).next_to(
            b_name, DOWN, buff=0.06)
        bw = VGroup(boole, b_name, b_dates).move_to([-4.3, 0.3, 0])
        st = VGroup(serif("“It is raining.”", 30, INK, italic=True),
                    serif("true  or  false", 26, SEPIA, italic=True)).arrange(DOWN, buff=0.25).move_to([1.6, 1.4, 0])
        boole_s1 = "There he'd met the algebra of George Boole, from the eighteen-forties and fifties."
        self.say(boole_s1 + " It's an algebra not of numbers, but of statements that are either true or false.")
        self.play(FadeIn(bw, shift=UP * 0.15), run_time=1.0)
        self.cue(boole_s1)
        self.play(FadeIn(st, shift=UP * 0.1), run_time=0.9)
        words = VGroup(*[serif(w, 44, RED_INK, bold=True) for w in ("AND", "OR", "NOT")]).arrange(RIGHT, buff=1.1)
        words.move_to([1.6, -0.6, 0])
        self.say("It joins those statements with just three words. They're and, or, and not.")
        self.cue("It joins those statements with just three words.")
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in words], lag_ratio=0.5), run_time=1.6)
        self.turn()
        self.play(FadeOut(VGroup(st, bw, place2)), words.animate.scale(0.6).move_to([0, 3.15, 0]), run_time=0.8)

        # ================= 3. TOY MODEL: one switch, then two =================
        big = Switch(-1.0, 1.0, 0.4, closed=False)
        big.scale(1.4)
        lab_open = serif("open  =  false  =  0", 30, INK).move_to([0, -1.1, 0])
        lab_closed = serif("closed  =  true  =  1", 30, RED_INK).move_to([0, -1.1, 0])
        self.say("Here's Shannon's insight, on the smallest circuit there is. A single switch is a statement.")
        self.play(FadeIn(big), run_time=0.8)
        self.say("Closed means true. Open means false.")
        self.play(big.set(True), FadeIn(lab_closed), run_time=0.7)
        self.cue("Closed means true.")
        self.play(big.set(False), FadeOut(lab_closed), FadeIn(lab_open), run_time=0.7)
        self.vo_wait()
        self.play(FadeOut(VGroup(big, lab_open)), run_time=0.6)

        sc, sa, sb, slamp = series_circuit()
        sc.scale(0.95).move_to([-2.6, 0.5, 0])
        ttab = truth_table(["A", "B", "lamp"], [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)]).move_to([3.6, 0.6, 0])
        stitle = serif("in a row (series)", 24, SEPIA, italic=True).move_to([-2.6, 2.25, 0])
        self.say("Now put two switches in a row, one after the other. The lamp lights only if A is closed and B is closed.")
        self.play(FadeIn(sc), FadeIn(stitle), run_time=0.9)
        self.cue("Now put two switches in a row, one after the other.")
        self.play(FadeIn(ttab.head), FadeIn(ttab[1]), FadeIn(ttab[2]), run_time=0.6)
        box = None
        for i, (va, vb) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
            set_all([(sa, bool(va)), (sb, bool(vb))], slamp, bool(va and vb), rt=0.45)
            nb = row_box(ttab, i)
            self.play(FadeIn(ttab.body[i]), (Transform(box, nb) if box else Create(nb)), run_time=0.45)
            if box is None:
                box = nb
            self.wait(0.25)
        eq_and = MathTex(r"\text{lamp} = A \;\text{and}\; B", font_size=40, color=RED_INK).move_to([3.6, -1.55, 0])
        self.say("So a series circuit behaves exactly like the logical word and.")
        self.play(FadeIn(eq_and), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(sc, ttab, box, eq_and, stitle)), run_time=0.7)

        pc, pa, pb, plamp = parallel_circuit()
        pc.scale(0.95).move_to([-2.6, 0.45, 0])
        otab = truth_table(["A", "B", "lamp"], [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]).move_to([3.6, 0.6, 0])
        ptitle = serif("side by side (parallel)", 24, SEPIA, italic=True).move_to([-2.6, 2.25, 0])
        self.say("Now put the two switches side by side instead. The lamp lights if A is closed or B is closed.")
        self.play(FadeIn(pc), FadeIn(ptitle), run_time=0.9)
        self.cue("Now put the two switches side by side instead.")
        self.play(FadeIn(otab.head), FadeIn(otab[1]), FadeIn(otab[2]), run_time=0.6)
        box = None
        for i, (va, vb) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
            set_all([(pa, bool(va)), (pb, bool(vb))], plamp, bool(va or vb), rt=0.45)
            nb = row_box(otab, i)
            self.play(FadeIn(otab.body[i]), (Transform(box, nb) if box else Create(nb)), run_time=0.45)
            if box is None:
                box = nb
            self.wait(0.25)
        eq_or = MathTex(r"\text{lamp} = A \;\text{or}\; B", font_size=40, color=RED_INK).move_to([3.6, -1.55, 0])
        self.say("Side by side, the same two switches spell or.")
        self.play(FadeIn(eq_or), run_time=0.6)
        self.vo_wait()
        self.play(FadeOut(VGroup(pc, otab, box, eq_or, ptitle)), run_time=0.7)

        L, R, T, B = -2.4, 2.4, 0.6, -1.2
        ns = Switch(-0.45, 0.45, T, closed=True)
        nl = Lamp([R, -0.3])
        nwires = VGroup(wire((L, -0.22), (L, T), (-0.45, T)), wire((0.45, T), (R, T), (R, 0.0)),
                        wire((R, -0.6), (R, B), (L, B), (L, -0.38)))
        coil = Rectangle(width=0.9, height=0.45, color=INK, stroke_width=2, fill_color=PAPER_DARK,
                         fill_opacity=1).move_to([0, 1.75, 0])
        coil_lab = serif("coil A", 20, RED_INK, italic=True).next_to(coil, LEFT, buff=0.2)
        link = DashedLine([0, 1.52, 0], [0, 0.95, 0], color=FADED, stroke_width=1.5)
        nc_lab = serif("contact springs open when the coil pulls", 16, FADED, italic=True).move_to([0, B - 0.35, 0])
        ng = VGroup(nwires, battery_v(L, -0.3), ns, nl, coil, coil_lab, link, nc_lab).move_to([-2.4, 0.5, 0])
        nl.set(True)
        nl.glow.set_fill(opacity=0.55)
        nl.bulb.set_fill(GLOW, opacity=1)
        nl.rays.set_stroke(opacity=1)
        ntab = truth_table(["A", "lamp"], [(0, 1), (1, 0)]).move_to([3.6, 0.9, 0])
        self.say("And a relay whose contact springs open when its coil is energised gives you not.")
        self.play(FadeIn(ng), FadeIn(ntab.head), FadeIn(ntab[1]), FadeIn(ntab[2]), run_time=1.0)
        self.play(FadeIn(ntab.body[0]), run_time=0.4)
        self.play(coil.animate.set_fill(RED_INK, opacity=0.55), ns.set(False), nl.set(False), run_time=0.6)
        self.play(FadeIn(ntab.body[1]), run_time=0.4)
        eq_not = MathTex(r"\text{lamp} = \text{not}\; A", font_size=40, color=RED_INK).move_to([3.6, -0.7, 0])
        self.play(FadeIn(eq_not), run_time=0.5)
        self.vo_wait()
        self.play(FadeOut(VGroup(ng, ntab, eq_not)), run_time=0.7)

        then = VGroup(serif("Shannon, 1937: “hindrance”", 26, SEPIA, italic=True),
                      MathTex(r"\text{closed} = 0,\quad \text{open} = 1", font_size=36, color=INK),
                      MathTex(r"\text{series} \to +,\quad \text{parallel} \to \times", font_size=36, color=INK)
                      ).arrange(DOWN, buff=0.3)
        now = VGroup(serif("in this video, as today", 26, SEPIA, italic=True),
                     MathTex(r"\text{closed} = 1,\quad \text{open} = 0", font_size=36, color=RED_INK),
                     MathTex(r"\text{series} \to \text{and},\quad \text{parallel} \to \text{or}", font_size=36,
                             color=RED_INK)).arrange(DOWN, buff=0.3)
        then_c = ink_card(then, pad=0.3).move_to([-3.3, 0.6, 0])
        now_c = ink_card(now, pad=0.3).move_to([3.3, 0.6, 0])
        mirror = serif("same algebra, mirrored", 24, FADED, italic=True).move_to([0, -1.6, 0])
        foot = ("One honest footnote. Shannon's thesis actually counted the other way round, with zero for a "
                "closed circuit.")
        self.say(foot)
        self.play(FadeIn(then_c, shift=UP * 0.1), run_time=0.9)
        self.say("It's the same algebra, mirrored, and today we use the version you see here.")
        self.play(FadeIn(now_c, shift=UP * 0.1), FadeIn(mirror), run_time=0.9)
        self.turn()
        self.play(FadeOut(VGroup(then_c, now_c, mirror, words)), run_time=0.7)

        # ================= 4. TURNING POINT: a circuit is an equation =================
        big_net = two_terminal([(0.55, ["A", "B"]), (-0.55, ["A", "C"])]).scale(1.05).move_to([-3.4, 0.8, 0])
        small_net = two_terminal("factored").scale(1.05).move_to([3.4, 0.8, 0])
        eq1 = MathTex(r"(A \text{ and } B)\ \text{or}\ (A \text{ and } C)", font_size=34, color=INK)
        eq1.next_to(big_net, DOWN, buff=0.45)
        eq2 = MathTex(r"A \text{ and } (B \text{ or } C)", font_size=34, color=RED_INK).next_to(small_net, DOWN, buff=0.45)
        eq2.set_y(eq1.get_y())
        eqs = MathTex("=", font_size=48, color=INK).move_to([0, eq1.get_y(), 0])
        n4 = serif("4 contacts", 22, FADED, italic=True).next_to(eq1, DOWN, buff=0.25)
        n3 = serif("3 contacts", 22, RED_INK, italic=True).next_to(eq2, DOWN, buff=0.25)
        head = serif("A circuit is an equation", 30, SEPIA, italic=True).move_to([0, 3.0, 0])
        self.say("Now here's the payoff. A circuit becomes an equation, and you can simplify equations.")
        self.play(FadeIn(head), FadeIn(big_net), run_time=0.9)
        self.say("This circuit uses four contacts: A and B, or A and C.")
        self.play(Write(eq1), FadeIn(n4), run_time=1.2)
        alg = "But the algebra says that's the same as A, and B or C."
        self.say(alg + " Same behaviour, one fewer switch.")
        self.play(Write(eqs), TransformFromCopy(eq1, eq2), run_time=1.2)
        self.play(FadeIn(small_net), run_time=0.8)
        self.cue(alg)
        self.play(FadeIn(n3), Indicate(small_net.switches[0], color=RED_INK), run_time=0.8)
        self.say("On real circuits, Shannon's thesis cut the parts count dramatically. The catch is that you still "
                 "have to find the simpler form, and on big circuits that's hard work in itself.")
        self.play(Circumscribe(eq2, color=RED_INK), run_time=1.2)
        self.cue("On real circuits, Shannon's thesis cut the parts count dramatically.")
        self.play(Indicate(big_net, color=SEPIA, scale_factor=1.03), run_time=1.0)
        self.turn()
        self.play(FadeOut(VGroup(big_net, small_net, eq1, eq2, eqs, n4, n3, head)), run_time=0.7)

        want = serif("the logic you want", 28, INK, italic=True)
        arrow = MathTex(r"\longrightarrow", font_size=56, color=RED_INK)
        algebra = serif("algebra", 28, RED_INK, italic=True)
        arrow2 = MathTex(r"\longrightarrow", font_size=56, color=RED_INK)
        circ = serif("the circuit", 28, INK, italic=True)
        flow = VGroup(want, arrow, algebra, arrow2, circ).arrange(RIGHT, buff=0.35).move_to([0, 2.2, 0])
        self.say("It works the other way, too. Write down the logic you want, and the algebra hands you the circuit.")
        self.play(FadeIn(want), run_time=0.6)
        self.cue("It works the other way, too.")
        self.play(LaggedStart(FadeIn(arrow), FadeIn(algebra), FadeIn(arrow2), FadeIn(circ), lag_ratio=0.4),
                  run_time=1.6)
        ex = VGroup(serif("from the thesis's examples", 20, FADED, italic=True),
                    serif("An Electric Combination Lock", 28, INK),
                    serif("An Adder to the Base Two", 28, INK)).arrange(DOWN, buff=0.22)
        ex_c = ink_card(ex, pad=0.3).move_to([0, 0.2, 0])
        self.say("His thesis designed an electric combination lock, and a circuit that adds numbers in binary.")
        self.play(FadeIn(ex_c, shift=UP * 0.1), run_time=0.9)
        self.vo_wait()
        self.play(FadeOut(VGroup(ex_c, flow)), run_time=0.6)

        atab = truth_table(["A", "B", "carry", "sum"], [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 0, 1), (1, 1, 1, 0)],
                           col_w=1.1).move_to([-3.4, 0.7, 0])
        sum_eq = MathTex(r"\text{sum} = (A \text{ or } B) \text{ and not } (A \text{ and } B)", font_size=32,
                         color=INK).move_to([2.6, 1.3, 0])
        car_eq = MathTex(r"\text{carry} = A \text{ and } B", font_size=32, color=RED_INK).move_to([2.6, 0.2, 0])
        add_ex = MathTex(r"1 + 1 = 10_{\,\text{two}}", font_size=40, color=SEPIA).move_to([2.6, -1.0, 0])
        mod = serif("a modern half-adder, written in logic", 18, FADED, italic=True).move_to([0, 2.9, 0])
        hl_sum = VGroup(*[SurroundingRectangle(atab.body[i][3], color=INK, buff=0.07, stroke_width=1.6)
                          for i in (1, 2)])
        add1 = "Adding two binary digits needs nothing but logic."
        self.say(add1 + " The sum digit's one when exactly one input is one.")
        self.play(FadeIn(atab.head), FadeIn(atab[1]), FadeIn(atab[2]), FadeIn(mod), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(r) for r in atab.body], lag_ratio=0.4), FadeIn(add_ex), run_time=1.6)
        self.cue(add1)
        self.play(Create(hl_sum), Write(sum_eq), run_time=1.3)
        hl_car = SurroundingRectangle(atab.body[3][2], color=RED_INK, buff=0.07, stroke_width=2)
        self.say("The carry digit is even simpler. It's just A and B.")
        self.play(Create(hl_car), Write(car_eq), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(atab, sum_eq, car_eq, add_ex, mod, hl_sum, hl_car)), run_time=0.7)

        quote = VGroup(serif("“It just happened that no one else was familiar", 30, INK, italic=True),
                       serif("with both those fields at the same time.”", 30, INK, italic=True),
                       serif("Shannon, interviewed by John Horgan, IEEE Spectrum, 1992", 18, FADED, italic=True)
                       ).arrange(DOWN, buff=0.2)
        quote[2].shift(DOWN * 0.15)
        qcard = ink_card(quote, pad=0.4).move_to([1.3, 0.5, 0])
        sh2 = cameo("modern", 0.6)
        sh2[2][1][0].set_fill(opacity=0)
        sh2.move_to([-5.0, 0.5, 0])
        self.say("Years later, Shannon said it just happened that no one else was familiar with both those fields at "
                 "the same time.")
        self.play(FadeIn(sh2), FadeIn(qcard, shift=UP * 0.1), run_time=1.0)
        self.turn()
        self.play(FadeOut(VGroup(qcard, sh2)), run_time=0.7)

        # ================= 5. CALLBACK: from a room of relays to a chip =================
        chip = Square(3.2, color=INK, stroke_width=3, fill_color=PAPER_DARK, fill_opacity=1).move_to([-2.6, 0.6, 0])
        pins = VGroup()
        for k in range(8):
            off = -1.4 + 0.4 * k
            for d in (UP, DOWN, LEFT, RIGHT):
                if np.allclose(d, UP) or np.allclose(d, DOWN):
                    p = chip.get_center() + d * 1.6 + RIGHT * off
                else:
                    p = chip.get_center() + d * 1.6 + UP * off
                pins.add(Line(p, p + d * 0.25, color=INK, stroke_width=3))
        grid = VGroup(*[Square(0.11, stroke_width=0, fill_color=SEPIA, fill_opacity=0.5).move_to(
            chip.get_center() + np.array([-1.35 + 0.15 * i, -1.35 + 0.15 * j, 0])) for i in range(19) for j in range(19)])
        zoom = Circle(radius=0.25, color=RED_INK, stroke_width=3).move_to(chip.get_center() + [0.6, 0.45, 0])
        tiny = Switch(2.6, 4.6, 0.6, closed=False)
        tiny.move_to([3.6, 0.6, 0])
        zl = DashedLine(zoom.get_right(), tiny.get_left() + LEFT * 0.2, color=RED_INK, stroke_width=1.5)
        tl = serif("each one a switch", 24, RED_INK, italic=True).next_to(tiny, DOWN, buff=0.5)
        bl = serif("a phone chip: billions of transistors", 20, FADED, italic=True).next_to(chip, DOWN, buff=0.45)
        room = "That room-sized machine needed a whole wall of relays."
        self.say(room + " The chip in your phone holds billions of switches, each one far too small to see.")
        self.play(FadeIn(VGroup(chip, pins)), run_time=0.8)
        self.cue(room)
        self.play(FadeIn(grid, lag_ratio=0.002), FadeIn(bl), run_time=1.2)
        self.play(Create(zoom), Create(zl), FadeIn(tiny), FadeIn(tl), run_time=1.0)
        eqs3 = VGroup(MathTex(r"A \text{ and } B", font_size=34, color=INK),
                      MathTex(r"A \text{ or } B", font_size=34, color=INK),
                      MathTex(r"\text{not } A", font_size=34, color=INK)).arrange(RIGHT, buff=0.6).move_to([3.6, 2.4, 0])
        self.say("And they're still designed with the algebra Shannon joined to circuits in 1937.")
        self.play(FadeIn(eqs3, lag_ratio=0.3), run_time=1.2)
        self.turn()
        self.play(FadeOut(VGroup(chip, pins, grid, zoom, zl, tiny, tl, bl, eqs3)), run_time=0.7)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 24, RED_INK).move_to([0, 3.05, 0])

        def kit_circuit(kind, cx):
            Lx, Rx, T, B = cx - 2.4, cx + 2.4, 1.6, -0.6
            g = VGroup()
            pack = Rectangle(width=0.55, height=1.0, color=INK, stroke_width=2.5, fill_color=PAPER_DARK,
                             fill_opacity=1).move_to([Lx, (T + B) / 2, 0])
            pk = VGroup(serif("3 V", 16, INK).move_to(pack),
                        serif("+", 18, INK).next_to(pack, LEFT, buff=0.08).align_to(pack, UP))
            g.add(wire((Lx, pack.get_top()[1]), (Lx, T), (cx - 1.5, T)))
            g.add(wire((Lx, pack.get_bottom()[1]), (Lx, B), (cx + 0.6, B)))
            g.add(resistor(cx + 0.6, cx + 1.5, B), wire((cx + 1.5, B), (Rx, B), (Rx, 0.15)))
            d = led(Rx, 0.35).rotate(-PI / 2, about_point=[Rx, 0.35, 0])
            g.add(d, wire((Rx, 0.55), (Rx, T), (cx + 1.5, T)))
            if kind == "and":
                s1 = Switch(cx - 1.5, cx - 0.65, T, "A", size=22)
                s2 = Switch(cx + 0.65, cx + 1.5, T, "B", size=22)
                g.add(s1, s2, wire((cx - 0.65, T), (cx + 0.65, T)))
            else:
                s1 = Switch(cx - 0.45, cx + 0.45, T, "A", size=22)
                s2 = Switch(cx - 0.45, cx + 0.45, T - 0.85, "B", size=22)
                s2.label.next_to(s2, DOWN, buff=0.05)
                g.add(s1, s2, wire((cx - 1.5, T), (cx - 0.45, T)), wire((cx + 0.45, T), (cx + 1.5, T)),
                      wire((cx - 1.0, T), (cx - 1.0, T - 0.85), (cx - 0.45, T - 0.85)),
                      wire((cx + 0.45, T - 0.85), (cx + 1.0, T - 0.85), (cx + 1.0, T)))
            g.add(pack, pk)
            rl = serif("resistor", 15, FADED, italic=True).next_to(resistor(cx + 0.6, cx + 1.5, B), DOWN, buff=0.12)
            ll = serif("LED", 15, FADED, italic=True).next_to(d, RIGHT, buff=0.12)
            g.add(rl, ll)
            return g, s1, s2, d

        ga, a1, a2, d1 = kit_circuit("and", -3.3)
        go, o1, o2, d2 = kit_circuit("or", 3.3)
        cap_a = serif("in a row: AND", 24, SEPIA, italic=True).move_to([-3.3, -1.25, 0])
        cap_o = serif("side by side: OR", 24, SEPIA, italic=True).move_to([3.3, -1.25, 0])
        self.say("Try it yourself. Take a battery pack, an L.E.D. with a resistor, and two switches.")
        self.play(FadeIn(tiy), FadeIn(ga), run_time=1.0)

        def led_on(d, on):
            return AnimationGroup(d[0].animate.set_fill(GLOW if on else PAPER, opacity=1),
                                  d[2].animate.set_opacity(1 if on else 0.15))

        self.add(d1, d2)
        d1[2].set_opacity(0.15)
        d2[2].set_opacity(0.15)
        row = "Wire them in a row, and you've built an and gate."
        self.say(row + " Wire them side by side, and you've built an or gate.")
        self.play(FadeIn(cap_a), a1.set(True), run_time=0.6)
        self.play(a2.set(True), led_on(d1, True), run_time=0.5)
        self.cue(row)
        self.play(FadeIn(go), FadeIn(cap_o), run_time=0.8)
        self.play(o2.set(True), led_on(d2, True), run_time=0.5)
        lock = VGroup(serif("a lock: lamp = A and (not B) and C", 24, INK),
                      serif("two-way switches let a path need a switch to be off", 18, FADED, italic=True),
                      ).arrange(DOWN, buff=0.12)
        lock_c = ink_card(lock, pad=0.2).move_to([0, -2.15, 0])
        safe = serif("a small battery pack and always a resistor with the LED", 18, FADED, italic=True)
        safe.next_to(tiy, DOWN, buff=0.15)
        lk = "Then, with two-way switches, build a lock that lights only for your secret combination."
        self.say(lk + " Write its equation first, then test it.")
        self.play(FadeIn(lock_c, shift=UP * 0.1), run_time=0.9)
        self.cue(lk)
        self.play(FadeIn(safe), run_time=0.6)
        self.vo_wait()
        self.wait(0.8)
        self.play(FadeOut(VGroup(ga, go, cap_a, cap_o, lock_c, tiy, safe)), run_time=0.8)

        end = VGroup(serif("Ideas, Figured Out", 40, INK),
                     ornament(2.6),
                     serif("Claude Shannon, A Symbolic Analysis of Relay and Switching Circuits (M.I.T. thesis, 1937)",
                           17, FADED, italic=True),
                     serif("story after J. Soni and R. Goodman, A Mind at Play (2017) · sources in the episode notes",
                           17, FADED, italic=True),
                     serif("silhouettes are stylised, not likenesses · animated with Manim · synthetic narration",
                           15, FADED, italic=True)).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.5)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


# ================= Step C: dark-mode A/B thumbnails (skill: dark-mode-math-thumbnail) =================
def _recolor(net, wire_col, lever_col):
    for m in net.family_members_with_points():
        if isinstance(m, Dot):
            m.set_color(wire_col)
        else:
            m.set_stroke(wire_col)
            if m.get_fill_opacity() > 0:
                m.set_fill(dm.DARK_BG)
    for sw in net.switches:
        sw.label.set_color(dm.FG)
        sw.lever.set_stroke(lever_col, width=6)
    return net


def _split():
    """Template A, Split Comparison: left the naive four-contact circuit (coral), right Shannon's factored
    three-contact circuit (emerald), each with its equation and contact count; a thin divider between them."""
    big = _recolor(two_terminal([(0.55, ["A", "B"]), (-0.55, ["A", "C"])]), dm.STRUCT_DIM, dm.CORAL)
    big.scale(0.95).move_to([-3.45, 0.2, 0])
    small = _recolor(two_terminal("factored"), dm.STRUCT_ACTIVE, dm.EMERALD)
    small.scale(0.95).move_to([3.45, 0.2, 0])
    small_g = dm.glow(VGroup(*[sw.lever for sw in small.switches]), dm.EMERALD)
    eq_big = MathTex(r"(A \land B) \lor (A \land C)", font_size=40, color=dm.STRUCT_DIM).move_to([-3.45, -1.6, 0])
    eq_small = MathTex(r"A \land (B \lor C)", font_size=46, color=dm.STRUCT_ACTIVE).move_to([3.45, -1.6, 0])
    divider = Line([0, 1.75, 0], [0, -3.4, 0], color=dm.STRUCT_DIM, stroke_width=1.2)

    def count(n, col):
        return VGroup(MathTex(str(n), font_size=110, color=col), dm.caps("contacts", 16, col, spacing=0)) \
            .arrange(RIGHT, buff=0.22, aligned_edge=DOWN)
    bad = count(4, dm.CORAL).move_to([-3.45, -2.8, 0])
    good = count(3, dm.EMERALD).move_to([3.45, -2.8, 0])
    return VGroup(big, eq_big, bad), divider, VGroup(small, small_g, eq_small, good)


def _hook(text, accent_word):
    """One line across the top in the editorial serif, bold, with a single gold underline under the accent word."""
    line = Text(text, font=dm.DARK_SERIF, font_size=80, color=dm.FG, weight=BOLD)
    start = len(text[:text.index(accent_word)].replace(" ", ""))
    k = line[start:start + len(accent_word)]
    accent = Line([k.get_left()[0], line.get_bottom()[1], 0], [k.get_right()[0], line.get_bottom()[1], 0],
                  color=dm.GOLD, stroke_width=7).shift(DOWN * 0.14)
    g = VGroup(line, accent)
    g.scale_to_fit_width(min(g.width, 12.6)).move_to([0, 2.75, 0])
    return g


class I011Thumb(Scene):
    """A: template A (Split Comparison). Hook 'Switches Are Statements' (the mechanism). Variable under test: the hook
    text only; layout, picture and colours are identical in B."""
    HOOK, ACCENT = "Switches Are Statements", "Statements"

    def construct(self):
        self.camera.background_color = dm.DARK_BG
        self.add(dm.dot_grid())
        left, divider, right = _split()
        self.add(left, divider, right, _hook(self.HOOK, self.ACCENT))


class I011ThumbB(I011Thumb):
    """B: identical composition; only the hook changes, to the stake: 'Four Switches, Now Three'."""
    HOOK, ACCENT = "Four Switches, Now Three", "Three"
