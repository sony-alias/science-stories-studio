"""I058 The Seven Bridges of Königsberg, a Science Stories episode.

After Albert-László Barabási, Linked: The New Science of Networks (2002), chapter 1.
Script and sources: episodes/I058_script.md
The map is a schematic of the four land areas and seven bridges (not to scale). The walk count and the
letter count are computed below by trying every walk, and checked with asserts.

Render:  manim -qh --frame_rate 30 episodes/I058_konigsberg_bridges.py SevenBridges
Then:    scripts/finish_video.sh media/videos/I058_konigsberg_bridges/1080p30/SevenBridges.mp4 out/I058_konigsberg_bridges.mp4
Thumb:   manim -qh -s episodes/I058_konigsberg_bridges.py SevenBridgesThumb
Short:   manim -qh -r 1080,1920 --frame_rate 30 episodes/I058_konigsberg_bridges.py SevenBridgesShort
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from worlds_of_flow import *  # noqa: E402,F401,F403  palette, NarratedScene, helpers

PRONOUNCE.update({
    "Königsberg": "kˈɜːnɪɡzbɜːɹɡ",
    "Pregel": "pɹˈeɪɡəl",
    "Leonhard": "lˈeɪɔnhɑːɹt",
    "Ehler": "ˈeɪlɚ",
    "Danzig": "dˈæntsɪɡ",
    "Heinrich Kühn": "hˈaɪnɹɪk kˈuːn",
    "Hierholzer": "hˈiːɹhoʊltsɚ",
    "W. W. Rouse Ball": "dˈʌbəljuː dˈʌbəljuː ɹˈaʊs bˈɔːl",
    "banal": "bənˈɑːl",
    "Euler's": "ˈɔɪlɚz",          # owner, 2026-12-10: the kit's "Euler" entry left "'s" to be read as "ess"
    # single letters used as names (Style Notes: the voice reads a lone 'A' as 'uh')
    "A, B, C and D": "ˈeɪ, bˈiː, sˈiː ænd dˈiː",
    "B, C and D": "bˈiː, sˈiː ænd dˈiː",
    "land A": "lˈænd ˈeɪ",
    "So A must": "sˌoʊ ˈeɪ mˈʌst",
})

# ---------------- the bridges, and every possible walk ----------------
BRIDGES = {"a": "AB", "b": "AB", "c": "AC", "d": "AC", "e": "AD", "f": "BD", "g": "CD"}
DEG = {L: sum(L in v for v in BRIDGES.values()) for L in "ABCD"}
assert DEG == {"A": 5, "B": 3, "C": 3, "D": 3}


def all_walks():
    """Every walk that starts on some land and keeps crossing unused bridges until it is stuck."""
    stuck = []

    def go(node, used):
        moved = False
        for k, (u, v) in BRIDGES.items():
            if k not in used and node in (u, v):
                moved = True
                go(v if node == u else u, used + [k])
        if not moved:
            stuck.append(used)

    for s in "ABCD":
        go(s, [])
    return stuck


WALKS = all_walks()
N_WALKS = len(WALKS)
LONGEST = max(len(w) for w in WALKS)
assert N_WALKS == 372 and LONGEST == 6          # said in the narration
assert sum((DEG[L] + 1) // 2 for L in "ABCD") == 9 and len(BRIDGES) + 1 == 8

# the walk shown on screen: B -a-> A -c-> C -g-> D -e-> A -b-> B -f-> D, then stuck (d is left)
ROUTE = [("a", "A"), ("c", "C"), ("g", "D"), ("e", "A"), ("b", "B"), ("f", "D")]
assert ["a", "c", "g", "e", "b", "f"] in WALKS


def P(x, y):
    return np.array([x, y, 0.0])


def note(text, size=17, color=FADED):
    return serif(text, size, color, italic=True)


WATER = "#b9cbc6"
# raw map coordinates (before scaling): river band |y| < 1.6, island A and east land D inside it
A_BOX = (-3.0, 1.6, -0.9, 0.9)
D_BOX = (2.4, 6.5, -0.9, 0.9)
BRIDGE_POS = {"a": (-2.0, 1.25, "v"), "b": (-0.4, 1.25, "v"), "c": (-2.0, -1.25, "v"), "d": (-0.4, -1.25, "v"),
              "e": (2.0, 0.0, "h"), "f": (4.6, 1.25, "v"), "g": (4.6, -1.25, "v")}
LAND_LABEL = {"A": (-1.3, 0.05), "B": (1.0, 2.25), "C": (1.0, -2.25), "D": (4.5, 0.05)}
LAND_NODE = {"A": (-0.7, 0.0), "B": (1.0, 2.25), "C": (1.0, -2.25), "D": (4.5, 0.0)}


def bridge_ends(k):
    """(end on the first land of BRIDGES[k], end on the second land), raw coordinates."""
    x, y, o = BRIDGE_POS[k]
    if o == "h":
        return P(x - 0.55, y), P(x + 0.55, y)          # A on the left, D on the right
    if y > 0:
        return P(x, y - 0.5), P(x, y + 0.5)            # island side first, north bank second
    return P(x, y + 0.5), P(x, y - 0.5)                # island/east land first, south bank second


def end_on(k, land):
    """The end of bridge k that stands on `land` (banks B and C hold the outer ends of the vertical bridges)."""
    x, y, o = BRIDGE_POS[k]
    if o == "h":
        return P(x - 0.55, y) if land == "A" else P(x + 0.55, y)
    outer = P(x, y + 0.5 * np.sign(y))
    inner = P(x, y - 0.5 * np.sign(y))
    return outer if land in "BC" else inner


class CityMap:
    """Schematic Königsberg: four lands, the river, seven bridges. All coordinates go through self.m()."""

    def __init__(self, scale=0.8, shift=P(0.2, 0.25)):
        self.s, self.o = scale, shift
        s = scale
        self.water = Rectangle(width=12.5 * s, height=3.2 * s, fill_color=WATER, fill_opacity=0.75,
                               stroke_width=0).move_to(self.m(P(0.25, 0)))
        rng = np.random.default_rng(1736)
        waves = VGroup()
        for _ in range(34):
            x, y = rng.uniform(-5.9, 6.3), rng.uniform(-1.45, 1.45)
            if (A_BOX[0] - 0.15 < x < A_BOX[1] + 0.1 or x > D_BOX[0] - 0.4) and abs(y) < 1.05:
                continue
            if abs(abs(y) - 1.25) < 0.2 and any(abs(x - bx) < 0.45 for bx, by, o in BRIDGE_POS.values()):
                continue
            w = FunctionGraph(lambda t: 0.04 * np.sin(t * 14), x_range=[0, 0.42], color=BLUE_INK,
                              stroke_width=1.1, stroke_opacity=0.5)
            waves.add(w.move_to(self.m(P(x, y))))
        self.waves = waves

        def land(box):
            x0, x1, y0, y1 = box
            return RoundedRectangle(corner_radius=0.25 * s, width=(x1 - x0) * s, height=(y1 - y0) * s,
                                    fill_color=PAPER, fill_opacity=1, stroke_color=INK, stroke_width=2) \
                .move_to(self.m(P((x0 + x1) / 2, (y0 + y1) / 2)))
        self.A = land(A_BOX)
        self.D = Rectangle(width=(D_BOX[1] - D_BOX[0] + 0.2) * s, height=1.8 * s, fill_color=PAPER, fill_opacity=1,
                           stroke_width=0).move_to(self.m(P((D_BOX[0] + D_BOX[1] + 0.2) / 2, 0)))
        d_edge = VMobject(stroke_color=INK, stroke_width=2).set_points_as_corners(
            [self.m(P(6.6, 0.9)), self.m(P(2.65, 0.9)), self.m(P(2.4, 0.65)), self.m(P(2.4, -0.65)),
             self.m(P(2.65, -0.9)), self.m(P(6.6, -0.9))])
        self.D = VGroup(self.D, d_edge)
        self.banks = VGroup(Line(self.m(P(-6.0, 1.6)), self.m(P(6.5, 1.6)), color=INK, stroke_width=2),
                            Line(self.m(P(-6.0, -1.6)), self.m(P(6.5, -1.6)), color=INK, stroke_width=2))
        self.bridges = {}
        for k, (x, y, o) in BRIDGE_POS.items():
            w, h = (1.25, 0.34) if o == "h" else (0.34, 1.05)
            deck = Rectangle(width=w * s, height=h * s, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=SEPIA,
                             stroke_width=2.2)
            planks = VGroup(*[Line(deck.get_left() + RIGHT * deck.width * f, deck.get_left() + RIGHT * deck.width * f
                                   + UP * deck.height * 0, color=SEPIA, stroke_width=0) for f in (0.5,)])
            rails = VGroup()
            for f in (0.2, 0.8):
                if o == "h":
                    rails.add(Line(deck.get_corner(DL) + UP * deck.height * f, deck.get_corner(DR) + UP * deck.height * f,
                                   color=SEPIA, stroke_width=1))
                else:
                    rails.add(Line(deck.get_corner(DL) + RIGHT * deck.width * f,
                                   deck.get_corner(UL) + RIGHT * deck.width * f, color=SEPIA, stroke_width=1))
            br = VGroup(deck, rails, planks).move_to(self.m(P(x, y)))
            self.bridges[k] = br
        self.bridge_group = VGroup(*self.bridges.values())
        self.letters = VGroup(*[serif(L, 40, INK, bold=True).move_to(self.m(P(*LAND_LABEL[L]))) for L in "ABCD"])
        self.bletters = VGroup(*[serif(k, 20, SEPIA, italic=True).next_to(
            self.bridges[k], RIGHT if BRIDGE_POS[k][2] == "v" else UP, buff=0.06) for k in BRIDGE_POS])
        self.names = VGroup(note("north bank", 16, INK).move_to(self.m(P(-4.6, 2.15))),
                            note("the island", 16, INK).move_to(self.m(P(-1.3, -0.5))),
                            note("south bank", 16, INK).move_to(self.m(P(-4.6, -2.15))),
                            note("east side", 16, INK).move_to(self.m(P(4.5, -0.5))))
        self.river = note("river Pregel", 15, BLUE_INK).move_to(self.m(P(-4.6, 0.0)))
        self.base = VGroup(self.water, self.waves, self.banks, self.A, self.D)

    def m(self, p):
        return p * self.s + self.o

    def all(self):
        return VGroup(self.base, self.bridge_group, self.river)

    def walk_path(self, start="B"):
        """Polyline through the bridges of ROUTE, from a point on the start land."""
        pts = [self.m(end_on("a", "B") + P(-0.6, 0.35))]
        land = start
        for k, nxt in ROUTE:
            pts.append(self.m(end_on(k, land)))
            pts.append(self.m(end_on(k, nxt)))
            land = nxt
        return pts


def euler_cameo(scale=0.8):
    return cameo("wig", scale)


def letter_boxes(n=8, w=0.62, color=INK):
    return VGroup(*[Square(w, stroke_color=color, stroke_width=2, fill_color=PAPER, fill_opacity=1)
                    for _ in range(n)]).arrange(RIGHT, buff=0.1)


def mini_land(k, label_n):
    """A land with k bridges, and how many times a walk must name it."""
    isl = Ellipse(width=1.1, height=0.75, fill_color=PAPER, fill_opacity=1, stroke_color=INK, stroke_width=2)
    stubs = VGroup()
    for i in range(k):
        a = PI / 2 + TAU * i / k
        d = np.array([np.cos(a), np.sin(a), 0])
        st = Rectangle(width=0.16, height=0.5, fill_color=PAPER_DARK, fill_opacity=1, stroke_color=SEPIA,
                       stroke_width=1.6).rotate(a - PI / 2).move_to(isl.get_center() + d * np.array([0.78, 0.6, 0]))
        stubs.add(st)
    water = Ellipse(width=2.3, height=1.9, fill_color=WATER, fill_opacity=0.7, stroke_width=0)
    lab = VGroup(serif(f"{k} bridge" + ("s" if k > 1 else ""), 22, INK),
                 serif(f"named {label_n} time" + ("s" if label_n > 1 else ""), 22, RED_INK, bold=True)) \
        .arrange(DOWN, buff=0.06)
    g = VGroup(water, stubs, isl, serif("A", 26, INK, bold=True).move_to(isl))
    lab.next_to(water, DOWN, buff=0.2)
    return VGroup(g, lab)


class SevenBridges(NarratedScene):
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper)
        self.play(FadeIn(frame), run_time=0.8)

        caption = [None]

        def say(text):
            self.vo(text)
            shown = strip_pauses(text).replace("'", "’")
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
        title = serif("The Seven Bridges of Königsberg", 54).next_to(orn1, DOWN, buff=0.35)
        sub = serif("how Euler turned a city walk into a count", 26, FADED, italic=True).next_to(title, DOWN, buff=0.3)
        orn2 = ornament(2.2).next_to(sub, DOWN, buff=0.35)
        credit = note("story after Albert-László Barabási, Linked: The New Science of Networks (2002)", 16) \
            .move_to([0, -2.6, 0])
        self.vo("Science Stories. The seven bridges of Königsberg.")
        self.play(FadeIn(series, shift=DOWN * 0.1), GrowFromCenter(orn1), run_time=0.9)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub, shift=UP * 0.1), GrowFromCenter(orn2), FadeIn(credit), run_time=1.0)
        self.vo_wait()
        self.wait(0.4)
        self.play(FadeOut(VGroup(series, orn1, title, sub, orn2, credit)), run_time=0.8)

        # ================= Euler, 1735 =================
        eu = euler_cameo(0.9).move_to(P(-4.3, 0.8))
        eu_l = VGroup(serif("Leonhard Euler", 26, INK), note("aged 28 · Academy of Sciences, Saint Petersburg", 15)) \
            .arrange(DOWN, buff=0.05).next_to(eu, DOWN, buff=0.22)
        sil_n = note("silhouette stylised, not a likeness", 12).next_to(eu_l, DOWN, buff=0.08)
        date = ink_card(VGroup(spaced("26 August 1735", 16, SEPIA), serif("a solution, presented", 26, INK),
                               serif("to the Academy", 26, INK)).arrange(DOWN, buff=0.1), pad=0.3).move_to(P(1.8, 1.4))
        line("In August 1735, at the Academy of Sciences in Saint Petersburg, a twenty-eight-year-old Leonhard Euler "
             "presented the solution to a puzzle.", FadeIn(eu), FadeIn(eu_l), FadeIn(sil_n), run_time=1.0)
        self.play(FadeIn(date, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        city = VGroup(serif("Königsberg", 34, RED_INK, bold=True),
                      note("on the river Pregel · now Kaliningrad, Russia", 16, SEPIA)).arrange(DOWN, buff=0.08) \
            .move_to(P(1.8, -0.75))
        line("It came from Königsberg, a city on the river Pregel, far to the west.", FadeIn(city, shift=UP * 0.1),
             run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(eu, eu_l, sil_n, date, city)), run_time=0.7)

        # ================= the map and the puzzle =================
        cm = CityMap()
        sch = note("schematic, not to scale", 14).move_to(P(4.9, 3.05))
        line("The river split around an island, and seven bridges joined four pieces of land.",
             FadeIn(cm.base), FadeIn(cm.river), FadeIn(cm.names), FadeIn(sch), run_time=1.2)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in cm.bridges.values()], lag_ratio=0.25),
                  run_time=max(1.2, rest()))
        self.vo_wait()
        puzzle = ink_card(VGroup(serif("Can you walk across every bridge", 26, INK),
                                 serif("exactly once?", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.08), pad=0.22) \
            .move_to(P(0, 3.0))
        line("The puzzle: can you take a walk that crosses every bridge exactly once?", FadeOut(sch),
             FadeIn(puzzle, shift=DOWN * 0.1), run_time=0.9)
        self.vo_wait()
        line("Euler had been told that no one had shown it could be done, or that it couldn't.", run_time=0.6)
        self.vo_wait()
        q = ink_card(VGroup(note("“neither geometry, nor algebra,", 22, INK),
                            note("nor even the art of counting was sufficient”", 22, RED_INK),
                            note("Euler to Giovanni Marinoni, 13 March 1736 (tr. Hopkins & Wilson)", 13, INK))
                     .arrange(DOWN, buff=0.06), pad=0.22).move_to(P(0, 3.0))
        line("He called the question banal. But it caught his attention, because neither geometry, nor algebra, "
             "nor even the art of counting seemed enough to solve it.", FadeOut(puzzle), run_time=0.7)
        self.wait(max(0.3, rest() - 4.0))
        self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(q), run_time=0.5)

        # ================= the obvious approach: try =================
        pts = cm.walk_path()
        walker = Dot(pts[0], radius=0.11, color=RED_INK).set_z_index(5)
        trail = VMobject(stroke_color=RED_INK, stroke_width=4).set_points_as_corners([pts[0], pts[0]]).set_z_index(4)
        line("The obvious approach is to try. Start on one bank, cross a bridge, and keep going, never using a "
             "bridge twice.", FadeIn(walker, scale=1.5), run_time=0.8)
        self.add(trail)
        used_marks = VGroup()
        legs = []
        i = 1
        for k, nxt in ROUTE:
            legs.append((k, pts[i], pts[i + 1]))
            i += 2
        per_leg = max(0.7, (rest() + 1.0) / len(legs))
        for k, p_in, p_out in legs:
            path = VMobject().set_points_as_corners([walker.get_center(), p_in, p_out])
            new_trail = trail.copy()
            new_trail.add_points_as_corners([p_in, p_out])
            self.play(MoveAlongPath(walker, path), Transform(trail, new_trail),
                      cm.bridges[k][0].animate.set_fill(RED_INK, opacity=0.35), run_time=per_leg, rate_func=smooth)
        self.vo_wait()
        left = cm.bridges["d"]
        ring = Circle(radius=0.45, color=RED_INK, stroke_width=3).move_to(left)
        stuck = note("stuck on the east side: all three of its bridges used", 18, RED_INK).move_to(P(1.0, -2.45))
        line("Six bridges in, you're stuck. The last bridge is across the river, and every way there is used up.",
             Create(ring), Indicate(walker, color=RED_INK), run_time=1.0)
        self.play(FadeIn(stuck), run_time=0.6)
        self.vo_wait()
        tally = ink_card(VGroup(serif(f"{N_WALKS} walks", 30, INK, bold=True),
                                note("every way to set off and go on until stuck", 16, INK),
                                serif(f"longest: {LONGEST} bridges", 26, RED_INK)).arrange(DOWN, buff=0.08),
                         pad=0.22).move_to(P(0, 3.0))
        tally_n = note("computed here by trying them all; each direction counted", 12).next_to(tally, DOWN, buff=0.06)
        line("Today a computer can try every walk. There are three hundred and seventy-two ways to set off and keep "
             "going until you're stuck. Not one gets past six bridges. But that shows only that it fails, not why.", FadeIn(tally, shift=DOWN * 0.1),
             FadeIn(tally_n), run_time=0.9)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(walker, trail, ring, stuck, tally, tally_n, cm.names)),
                  *[cm.bridges[k][0].animate.set_fill(PAPER_DARK, opacity=1) for k in BRIDGE_POS], run_time=0.7)
        map_all = VGroup(cm.all())
        self.play(map_all.animate.set_opacity(0.0), run_time=0.6)
        self.remove(map_all)

        # ================= the letters, 1736 =================
        l1 = ink_card(VGroup(spaced("Danzig, 9 March 1736", 15, SEPIA),
                             serif("Carl Ehler to Euler:", 24, INK),
                             note("please send the solution, with a proof,", 19, INK),
                             note("for me and our friend Kühn", 19, INK)).arrange(DOWN, buff=0.08), pad=0.28,
                      rot=2 * DEGREES).move_to(P(-3.65, 0.85))
        l2 = ink_card(VGroup(spaced("Saint Petersburg, 3 April 1736", 15, SEPIA),
                             serif("Euler's reply:", 24, INK),
                             note("“the solution is based on reason alone,", 19, INK),
                             note("and its discovery does not depend", 19, RED_INK),
                             note("on any mathematical principle.”", 19, RED_INK)).arrange(DOWN, buff=0.08), pad=0.28,
                      rot=-2 * DEGREES).move_to(P(2.95, 0.05))
        l_src = note("letters as translated by Hopkins & Wilson (2004); first letter paraphrased", 13) \
            .move_to(P(0, -2.45))
        line("The following March, Carl Ehler wrote from Danzig, asking for the solution and its proof, for himself "
             "and his friend Heinrich Kühn.", FadeIn(l1, shift=UP * 0.1), FadeIn(l_src), run_time=1.0)
        self.vo_wait()
        line("Euler replied that the solution was based on reason alone, and did not depend on any mathematical "
             "principle.", FadeIn(l2, shift=UP * 0.1), run_time=1.0)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(l1, l2, l_src)), run_time=0.6)

        # ================= Euler's reasoning =================
        cm2 = CityMap(scale=0.62, shift=P(-0.2, 1.0))
        line("Here is his reasoning. Forget distances and shapes. All that matters is which land each bridge "
             "touches.", FadeIn(cm2.base), FadeIn(cm2.bridge_group), run_time=1.0)
        self.vo_wait()
        line("Euler gave the four lands the letters A, B, C and D.",
             LaggedStart(*[FadeIn(L, scale=1.4) for L in cm2.letters], lag_ratio=0.3), run_time=1.6)
        self.vo_wait()
        word = VGroup(*[serif(c, 34, INK, bold=True) for c in "BACDABD"]).arrange(RIGHT, buff=0.32) \
            .move_to(P(0, -1.55))
        word_l = note("our walk, written as letters: 6 bridges, 7 letters", 16, SEPIA).next_to(word, DOWN, buff=0.15)
        line("Write a walk as the lands you step on. Each bridge you cross adds one more letter.",
             FadeIn(word[0]), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in word[1:]], lag_ratio=0.35),
                  run_time=max(1.2, rest() - 0.5))
        self.play(FadeIn(word_l), run_time=0.5)
        self.vo_wait()
        boxes = letter_boxes().move_to(P(0, -1.5))
        boxes_l = note("7 bridges → 8 letters", 20, RED_INK).next_to(boxes, DOWN, buff=0.15)
        line("So a walk over all seven bridges is a word of exactly eight letters.",
             FadeOut(word), FadeOut(word_l), FadeIn(boxes), run_time=0.8)
        self.play(FadeIn(boxes_l), run_time=0.5)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cm2.base, cm2.bridge_group, cm2.letters)),
                  VGroup(boxes, boxes_l).animate.move_to(P(0, -2.15)), run_time=0.7)

        # how many times must land A be named?
        panels = VGroup(mini_land(1, 1), mini_land(3, 2), mini_land(5, 3)).arrange(RIGHT, buff=1.0).move_to(P(0, 1.05))
        line("Now count. If land A had one bridge, the walk would name it once.", FadeIn(panels[0]), run_time=0.8)
        self.vo_wait()
        inout = note("in, out, in  ·  or  out, in, out", 16, SEPIA).next_to(panels[1], UP, buff=0.12)
        line("With three bridges, twice: in, out, and in again.", FadeIn(panels[1]), FadeIn(inout), run_time=0.8)
        self.vo_wait()
        line("With five bridges, three times, wherever you start.", FadeIn(panels[2]),
             run_time=0.8)
        self.vo_wait()
        rule = MathTex(r"\text{times named} = \frac{\text{bridges} + 1}{2}", font_size=40, color=INK) \
            .move_to(P(0, -0.85))
        line("For an odd number of bridges, add one and halve it.", Write(rule), run_time=1.0)
        self.vo_wait()
        self.play(FadeOut(VGroup(panels, inout)), rule.animate.scale(0.8).move_to(P(4.3, 2.9)), run_time=0.6)

        # the count for Königsberg
        cm3 = CityMap(scale=0.5, shift=P(-3.3, 0.7))
        need = VGroup()
        for L, n in (("A", 3), ("B", 2), ("C", 2), ("D", 2)):
            need.add(VGroup(serif(f"{L}:", 28, INK, bold=True), serif(f"{DEG[L]} bridges", 24, INK),
                            serif(f"→ {n} times", 26, RED_INK, bold=True)).arrange(RIGHT, buff=0.22))
        need.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P(3.1, 0.55))
        hl = SurroundingRectangle(cm3.A, color=RED_INK, buff=0.08, stroke_width=3)
        line("In Königsberg, the island, land A, has five bridges. So A must appear three times.",
             FadeIn(cm3.base), FadeIn(cm3.bridge_group), FadeIn(cm3.letters), run_time=0.9)
        self.play(Create(hl), FadeIn(need[0]), run_time=max(0.6, rest() - 1.0))
        self.vo_wait()
        line("B, C and D each touch three bridges, so each must appear twice.", FadeOut(hl),
             LaggedStart(*[FadeIn(n) for n in need[1:]], lag_ratio=0.4), run_time=1.4)
        self.vo_wait()
        letters9 = VGroup(*[serif(c, 34, INK, bold=True) for c in "AAABBCCDD"])
        for j, c in enumerate(letters9[:8]):
            c.move_to(boxes[j])
        letters9[8].next_to(boxes, RIGHT, buff=0.35)
        sum_t = MathTex("3 + 2 + 2 + 2 = 9", font_size=44, color=INK).move_to(P(3.1, -0.95))
        line("Three, plus two, plus two, plus two. That's nine letters. [pause] But the walk has only eight.",
             Write(sum_t), boxes_l.animate.set_opacity(0), LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in letters9[:8]], lag_ratio=0.2),
             run_time=2.2)
        self.play(FadeIn(letters9[8], shift=DOWN * 0.3), letters9[8].animate.set_color(RED_INK),
                  run_time=max(0.6, rest() - 0.4))
        self.vo_wait()
        st = stamp(r"9 > 8", size=44).move_to(P(3.1, -0.95)).set_z_index(5)
        line("So the walk isn't just hard to find. [pause] It's impossible.", FadeOut(sum_t), FadeIn(st, scale=1.6),
             run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(cm3.base, cm3.bridge_group, cm3.letters, need, st, boxes, boxes_l,
                                          letters9, rule)), run_time=0.7)

        # ================= the general rule =================
        gtitle = serif("Count the bridges at each piece of land.", 30, INK).move_to(P(0, 2.6))
        line("Nothing here is special to Königsberg. Count the bridges at each piece of land, and look at the odd "
             "counts.", FadeIn(gtitle), run_time=0.8)
        self.vo_wait()
        rows = VGroup(
            VGroup(serif("more than two odd", 28, RED_INK, bold=True), serif("no such walk", 28, INK)),
            VGroup(serif("exactly two odd", 28, SEPIA, bold=True), serif("start at one, end at the other", 28, INK)),
            VGroup(serif("none odd", 28, BLUE_INK, bold=True), serif("start anywhere", 28, INK)))
        for r in rows:
            r.arrange(RIGHT, buff=0.5)
            r[0].shift(LEFT * 0)
        rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to(P(0, 0.75))
        line("If more than two lands have an odd count, no such walk exists. If exactly two do, it must start at "
             "one and end at the other. If none do, start anywhere.", FadeIn(rows[0]), run_time=0.8)
        self.wait(max(0.3, (rest() - 1.2) * 0.35))
        self.play(FadeIn(rows[1]), run_time=0.6)
        self.wait(max(0.3, (rest() - 0.6) * 0.6))
        self.play(FadeIn(rows[2]), run_time=0.6)
        self.vo_wait()
        proof = VGroup(ink_card(VGroup(note("Euler, 1735", 15, SEPIA), serif("proved: no walk otherwise", 22, INK))
                                .arrange(DOWN, buff=0.05), pad=0.18),
                       ink_card(VGroup(note("Carl Hierholzer, published 1873", 15, SEPIA),
                                       serif("proved: the walk then always exists", 22, INK))
                                .arrange(DOWN, buff=0.05), pad=0.18)).arrange(RIGHT, buff=0.6).move_to(P(0, -1.6))
        line("Euler proved the first part, and stated the rest. The proof that the walk then always exists came "
             "from Carl Hierholzer, and was published after his death, in 1873.", FadeIn(proof[0]), run_time=0.8)
        self.wait(max(0.3, rest() - 5.5))
        self.play(FadeIn(proof[1]), run_time=0.7)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(gtitle, rows, proof)), run_time=0.6)

        # ================= the graph picture =================
        cm4 = CityMap(scale=0.62, shift=P(-0.1, 0.55))
        self.play(FadeIn(cm4.base), FadeIn(cm4.bridge_group), FadeIn(cm4.letters), run_time=0.7)
        nodes = {L: Dot(cm4.m(P(*LAND_NODE[L])), radius=0.14, color=INK).set_z_index(3) for L in "ABCD"}
        edges = VGroup()
        bend = {"a": 0.5, "b": -0.5, "c": -0.5, "d": 0.5, "e": 0, "f": -0.35, "g": 0.35}
        for k, (u, v) in BRIDGES.items():
            p, q2 = nodes[u].get_center(), nodes[v].get_center()
            e = ArcBetweenPoints(p, q2, angle=bend[k]) if bend[k] else Line(p, q2)
            edges.add(e.set_stroke(SEPIA, 4))
        ndir = {"A": LEFT, "B": UP, "C": DOWN, "D": RIGHT}
        ldir = {"A": DOWN, "B": RIGHT, "C": RIGHT, "D": DOWN}
        deg_l = VGroup(*[serif(str(DEG[L]), 26, RED_INK, bold=True).next_to(nodes[L], ndir[L], buff=0.18)
                         for L in "ABCD"])
        rb = note("first drawn this way by W. W. Rouse Ball, Mathematical Recreations, 1892", 15, SEPIA) \
            .move_to(P(0, -2.45))
        line("The picture we draw today, with dots for land and lines for bridges, is not in Euler's paper. It first "
             "appeared in a book of mathematical recreations by W. W. Rouse Ball, in 1892.",
             FadeOut(cm4.base), FadeOut(cm4.bridge_group), FadeOut(cm4.letters),
             *[GrowFromCenter(d) for d in nodes.values()], run_time=1.2)
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.2), run_time=1.6)
        self.play(FadeIn(rb), FadeIn(deg_l), run_time=0.7)
        self.vo_wait()
        gl = VGroup(*[serif(L, 26, INK, bold=True).next_to(nodes[L], ldir[L], buff=0.22) for L in "ABCD"])
        graph_word = ink_card(VGroup(serif("keep only what connects to what", 24, INK),
                                     serif("a graph", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(3.9, 2.55))
        line("But the idea was Euler's. Keep only what connects to what. Today we call that a graph, and Euler's "
             "bridges are often called the first result of graph theory.", FadeIn(gl), FadeIn(graph_word),
             run_time=1.0)
        self.vo_wait()
        g_all = VGroup(*nodes.values(), edges, deg_l, gl)
        self.play(clear(), FadeOut(VGroup(rb, graph_word, g_all)), run_time=0.6)

        # ================= why it matters now =================
        grid = VGroup()
        for i in range(4):
            grid.add(Line(P(-5.6 + i * 0.9, 1.9), P(-5.6 + i * 0.9, -0.8), color=INK, stroke_width=3))
            grid.add(Line(P(-5.6, 1.9 - i * 0.9), P(-2.9, 1.9 - i * 0.9), color=INK, stroke_width=3))
        plough = VGroup(grid, note("a snowplough: every street, no repeats?", 17, INK).next_to(grid, DOWN, buff=0.2))
        rng = np.random.default_rng(58)
        frags = VGroup()
        seq = "ATGGCGTGCAATG"
        for j in range(5):
            frag = serif(seq[2 * j:2 * j + 4], 22, INK if j % 2 else SEPIA)
            frags.add(ink_card(frag, pad=0.1))
        frags.arrange(RIGHT, buff=0.18)
        for j, f in enumerate(frags):
            f.shift(UP * 0.28 * ((j % 2) * 2 - 1))
        dna = VGroup(frags, note("rebuilding DNA from short overlapping pieces", 17, INK)
                     .next_to(frags, DOWN, buff=0.35)).move_to(P(2.6, 0.7))
        ill = note("illustrations", 13).move_to(P(5.3, 3.05))
        line("The same question comes back whenever something must cover every link exactly once. A snowplough "
             "that wants to clear every street without driving any of them twice.", FadeIn(plough), FadeIn(ill),
             run_time=0.9)
        gx = [-5.6 + i * 0.9 for i in range(4)]
        gy = [1.9 - i * 0.9 for i in range(4)]
        oddj = VGroup(*[Dot(P(x, y), radius=0.1, color=RED_INK) for i, x in enumerate(gx) for j, y in enumerate(gy)
                        if ((i in (0, 3)) + (j in (0, 3))) == 1])
        assert len(oddj) == 8                  # each edge junction (not a corner) meets three streets
        odd_n = note("8 junctions with 3 streets: some street must be driven twice", 15, RED_INK) \
            .next_to(plough, DOWN, buff=0.12).align_to(plough, LEFT)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in oddj], lag_ratio=0.1), FadeIn(odd_n),
                  run_time=max(1.0, rest() - 0.3))
        route = VGroup(oddj, odd_n)
        self.vo_wait()
        line("And some programs that piece DNA together from short fragments hunt for exactly this kind of walk.", LaggedStart(*[FadeIn(f, shift=DOWN * 0.15) for f in frags], lag_ratio=0.25),
             FadeIn(dna[1]), run_time=1.6)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(plough, route, dna, ill)), run_time=0.6)

        # ================= try it yourself =================
        tiy = spaced("Try it yourself", 22, RED_INK).move_to(P(0, 3.0))
        hood_pts = {"1": P(-4.8, 1.9), "2": P(-2.6, 2.1), "3": P(-0.9, 1.3), "4": P(-5.1, 0.0), "5": P(-2.9, 0.2),
                    "6": P(-1.2, -0.6)}
        streets = [("2", "3"), ("1", "4"), ("1", "5"), ("2", "5"), ("3", "5"), ("4", "5"), ("5", "6"),
                   ("3", "6")]
        hdeg = {k: sum(k in s for s in streets) for k in hood_pts}
        odd = [k for k, v in hdeg.items() if v % 2]
        assert len(odd) == 2                   # exactly two odd junctions: start at one, end at the other
        sl = VGroup(*[Line(hood_pts[u], hood_pts[v], color=SEPIA, stroke_width=4) for u, v in streets])
        jd = VGroup(*[Dot(p, radius=0.12, color=RED_INK if k in odd else INK).set_z_index(2)
                      for k, p in hood_pts.items()])
        jl = VGroup(*[serif(str(hdeg[k]), 22, RED_INK if k in odd else INK, bold=True)
                      .next_to(p, DOWN if k in "456" else UP, buff=0.16).set_z_index(3) for k, p in hood_pts.items()])
        hood_n = note("a made-up neighbourhood", 14).next_to(VGroup(sl, jd), DOWN, buff=0.25)
        steps = VGroup(serif("1. Draw your streets: a dot for each junction,", 22, INK),
                       serif("    a line for each street.", 22, INK),
                       serif("2. Count the lines at every dot.", 22, INK),
                       serif("3. Predict: can you walk every street once?", 22, INK),
                       serif("4. Then try it with a pencil.", 22, RED_INK)) \
            .arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(P(2.9, 0.75))
        line("Try it yourself. Draw your own neighbourhood as a graph: a dot for each junction, a line for each "
             "street.", FadeIn(tiy), Create(sl), FadeIn(jd), FadeIn(steps[:2]), run_time=1.2)
        self.vo_wait()
        line("Count the lines at each dot, and predict whether you can walk every street exactly once. Then try it "
             "with a pencil.", FadeIn(jl), FadeIn(hood_n), FadeIn(steps[2]), run_time=0.8)
        self.wait(max(0.3, rest() - 3.0))
        self.play(FadeIn(steps[3:]), run_time=0.7)
        self.vo_wait()
        chal = ink_card(VGroup(note("a puzzle for you", 15, SEPIA),
                               serif("Which one new bridge would make", 24, INK),
                               serif("the Königsberg walk possible?", 24, RED_INK)).arrange(DOWN, buff=0.06), pad=0.2) \
            .move_to(P(2.9, -1.75))
        line("And a puzzle for you: which one new bridge would make the walk possible in Königsberg?",
             FadeIn(chal, shift=UP * 0.1), run_time=0.8)
        self.vo_wait()
        self.play(clear(), FadeOut(VGroup(tiy, sl, jd, jl, hood_n, steps, chal)), run_time=0.6)

        # ================= close =================
        cm5 = CityMap(scale=0.6, shift=P(0.0, 1.0))
        last = VGroup(serif("He never needed to walk the bridges.", 28, INK),
                      serif("He only needed to count.", 30, RED_INK, bold=True)).arrange(DOWN, buff=0.12) \
            .move_to(P(0, -1.9))
        line("Euler never needed to walk the bridges. He only needed to count.", FadeIn(cm5.base),
             FadeIn(cm5.bridge_group), FadeIn(cm5.letters), FadeIn(last[0]), run_time=1.0)
        self.wait(max(0.3, rest() - 1.6))
        self.play(FadeIn(last[1]), run_time=0.8)
        self.vo_wait()
        self.wait(0.8)
        self.play(clear(), FadeOut(VGroup(cm5.base, cm5.bridge_group, cm5.letters, last)), run_time=0.8)

        end = VGroup(serif("Science Stories", 40, INK),
                     ornament(2.6),
                     note("story after Albert-László Barabási, Linked: The New Science of Networks (2002) · sources "
                          "in the episode notes", 17),
                     note("facts checked against Hopkins & Wilson, The Truth about Königsberg (2004); Paoletti, MAA "
                          "Convergence (2006); Wikipedia", 16),
                     note("silhouette stylised · map schematic, not to scale · walk count computed by trying every "
                          "walk · Manim · synthetic narration", 15)
                     ).arrange(DOWN, buff=0.22).move_to([0, 0.3, 0])
        for m in end:
            if m.width > 12.8:
                m.scale_to_fit_width(12.8)
        self.play(FadeIn(end, lag_ratio=0.15), run_time=1.4)
        self.wait(2.6)
        self.play(FadeOut(end), FadeOut(frame), run_time=1.0)


def walk_points(cm, walk, rng, jit=0.0):
    """Polyline for any walk (list of bridge names), lands reconstructed from the bridges."""
    k0 = walk[0]
    u, v = BRIDGES[k0]
    # start on the land that lets the walk continue
    def lands(start):
        seq, land = [start], start
        for k in walk:
            a, b = BRIDGES[k]
            if land not in (a, b):
                return None
            land = b if land == a else a
            seq.append(land)
        return seq
    seq = lands(u) or lands(v)
    pts = []
    off = np.array([rng.uniform(-jit, jit), rng.uniform(-jit, jit), 0]) if jit else np.zeros(3)
    for k, (l0, l1) in zip(walk, zip(seq[:-1], seq[1:])):
        pts.append(cm.m(end_on(k, l0)) + off)
        pts.append(cm.m(end_on(k, l1)) + off)
    return pts


class SevenBridgesThumb(Scene):
    """Still: manim -qh -s episodes/I058_konigsberg_bridges.py SevenBridgesThumb
    v4 (owner, 2026-12-10, with the I011/I048/I049 thumbnails as the model), in the channel style: left, the tangle of all 372 real walks on the engraved map -> red arrow ->
    the neat graph with its bridge counts and Euler's count in red; right, big serif title, red hook, two italic lines."""
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        cm = CityMap(scale=0.44, shift=P(-3.55, 1.35))
        cm.water.set_fill(opacity=0.35)
        cm.waves.set_opacity(0)
        self.add(cm.base, cm.bridge_group)
        rng = np.random.default_rng(1736)
        tangle = VGroup()
        longw = [w for w in WALKS if len(w) >= 4]
        for i, w in enumerate(longw[::2]):            # every other long walk: a tangle you can still see through
            pts = [p + np.array([rng.normal(0, 0.09), rng.normal(0, 0.07), 0]) for p in walk_points(cm, w, rng, 0)]
            tangle.add(VMobject(stroke_color=INK if i % 3 else SEPIA, stroke_width=0.8, stroke_opacity=0.24)
                       .set_points_smoothly(pts))
        self.add(tangle)
        one = cm.walk_path()[1:]                     # one of them, the walk from the video, in red
        red = VMobject(stroke_color=RED_INK, stroke_width=3.2).set_points_as_corners(one)
        self.add(red, Dot(one[0], radius=0.06, color=RED_INK), Dot(one[-1], radius=0.08, color=RED_INK),
                 Circle(radius=0.26, color=RED_INK, stroke_width=2.4).move_to(cm.bridges["d"]))
        cap1 = serif(f"{N_WALKS} walks · every one gets stuck", 18, FADED, italic=True) \
            .next_to(cm.water, DOWN, buff=0.62)
        arrow = Arrow(P(-3.4, -0.4), P(-3.4, -1.0), color=RED_INK, stroke_width=6, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        cx, cy = -4.4, -2.05
        g = {"A": P(cx - 1.0, cy), "B": P(cx, cy + 0.62), "C": P(cx, cy - 0.62), "D": P(cx + 1.0, cy)}
        bend = {"a": 0.55, "b": -0.55, "c": -0.55, "d": 0.55, "e": 0, "f": -0.3, "g": 0.3}
        edges = VGroup(*[(ArcBetweenPoints(g[u], g[v], angle=bend[k]) if bend[k] else Line(g[u], g[v]))
                         .set_stroke(INK, 2.2) for k, (u, v) in BRIDGES.items()])
        dots = VGroup(*[Dot(p, radius=0.075, color=INK) for p in g.values()])
        degs = VGroup(*[serif(str(DEG[L]), 24, RED_INK).next_to(g[L], {"A": LEFT, "B": UP, "C": DOWN, "D": RIGHT}[L],
                                                                 buff=0.08) for L in "ABCD"])
        eq = MathTex(r"3+2+2+2 = 9 > 8", font_size=40, color=RED_INK).next_to(g["D"], RIGHT, buff=0.8)
        self.add(cap1, arrow, edges, dots, degs, eq)
        title = VGroup(serif("Euler’s", 84, INK, bold=True), serif("Impossible", 84, INK, bold=True),
                       serif("Walk", 84, RED_INK, bold=True)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        hook = MathTex(r"7 \text{ bridges} \rightarrow 0 \text{ walks}", font_size=54, color=RED_INK)
        s1 = serif("the puzzle that started graph theory", 24, INK, italic=True)
        s2 = serif("Königsberg, 1735", 24, FADED, italic=True)
        subs = VGroup(s1, s2).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        blk = VGroup(title, hook, subs).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        blk.scale_to_fit_width(min(blk.width, 5.2)).move_to([3.7, 0.1, 0]).align_to(P(1.2, 0), LEFT)
        self.add(blk)


class SevenBridgesThumbStamp(Scene):
    """Alternative (manim -qh -s ... SevenBridgesThumbStamp).
    v3 (owner, 2026-12-10: 'a better interesting thumbnail'): a big map with the real stuck walk in red, the one
    leftover bridge ringed with a red '?', an IMPOSSIBLE stamp, '7 Bridges. 1 Walk?' and Euler's cameo."""
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        cm = CityMap(scale=0.66, shift=P(-1.75, -0.25))
        pts = cm.walk_path()[1:]
        for k in "acgebf":
            cm.bridges[k][0].set_fill(RED_INK, opacity=0.45)
        tr = VMobject(stroke_color=RED_INK, stroke_width=12).set_points_as_corners(pts)
        tr.set_cap_style(CapStyleType.ROUND)
        ring = Circle(radius=0.62, color=RED_INK, stroke_width=9).move_to(cm.bridges["d"])
        qm = serif("?", 110, RED_INK, bold=True).next_to(ring, DOWN, buff=0.02)
        self.add(cm.base, cm.bridge_group, tr, Dot(pts[0], radius=0.16, color=RED_INK),
                 Dot(pts[-1], radius=0.22, color=RED_INK), ring, qm)
        word = serif("IMPOSSIBLE", 84, RED_INK, bold=True)
        st = VGroup(RoundedRectangle(corner_radius=0.1, width=word.width + 0.6, height=word.height + 0.45,
                                     color=RED_INK, stroke_width=9, fill_color=PAPER, fill_opacity=0.82),
                    RoundedRectangle(corner_radius=0.08, width=word.width + 0.38, height=word.height + 0.25,
                                     color=RED_INK, stroke_width=3), word).rotate(-8 * DEGREES)
        st.scale_to_fit_width(6.4).move_to(P(2.85, -2.55))
        t = VGroup(serif("7 Bridges.", 90, INK, bold=True), serif("1 Walk?", 90, RED_INK, bold=True)) \
            .arrange(RIGHT, buff=0.4)
        t.scale_to_fit_width(min(t.width, 9.6)).move_to(P(-1.55, 2.85))
        eu = euler_cameo(0.62).move_to(P(5.35, 2.25))
        nm = VGroup(serif("Euler", 42, INK, bold=True), serif("proved it, 1735", 26, SEPIA, italic=True)) \
            .arrange(DOWN, buff=0.04).next_to(eu, DOWN, buff=0.12)
        self.add(t, eu, nm, st)


class SevenBridgesThumbChallenge(Scene):
    """Alternative thumbnail (manim -qh -s ... SevenBridgesThumbChallenge): a challenge. Big clean map, a pencil walk started, 'Try it.' and the honest catch."""
    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background()
        self.add(paper, frame)
        cm = CityMap(scale=0.78, shift=P(0.05, -0.55))
        self.add(cm.base, cm.bridge_group)
        rng = np.random.default_rng(1)
        pts = cm.walk_path()[1:6]
        tr = VMobject(stroke_color=RED_INK, stroke_width=10).set_points_as_corners(pts)
        tr.set_cap_style(CapStyleType.ROUND)
        pencil = VGroup(Polygon(P(0, 0), P(0.22, 0.75), P(-0.22, 0.75), fill_color=PAPER_DARK, fill_opacity=1,
                                stroke_color=INK, stroke_width=3),
                        Polygon(P(0, 0), P(0.07, 0.23), P(-0.07, 0.23), fill_color=INK, fill_opacity=1, stroke_width=0),
                        Rectangle(width=0.44, height=1.7, fill_color=RED_INK, fill_opacity=1, stroke_color=INK,
                                  stroke_width=3).move_to(P(0, 1.6))).rotate(-28 * DEGREES, about_point=ORIGIN) \
            .shift(pts[-1])
        self.add(tr, Dot(pts[0], radius=0.14, color=RED_INK), pencil)
        top = VGroup(serif("Cross every bridge", 74, INK, bold=True), serif("exactly once.", 74, RED_INK, bold=True)) \
            .arrange(RIGHT, buff=0.35).move_to(P(0, 3.0))
        top.scale_to_fit_width(min(top.width, 12.6))
        go = serif("Go.", 110, RED_INK, bold=True).move_to(P(5.3, -2.75))
        catch = serif("(Euler, 1735: you can't.)", 34, INK, italic=True).move_to(P(-3.6, -3.05))
        self.add(top, go, catch)


class SevenBridgesShort(ShortScene):
    """Vertical Short. Render: manim -qh -r 1080,1920 --frame_rate 30 episodes/I058_konigsberg_bridges.py SevenBridgesShort"""

    def construct(self):
        self.camera.background_color = PAPER
        paper, frame = paper_background_vertical()
        self.add(paper, frame)
        caption = [None]

        def say(text):
            self.vo(text)
            new = VGroup(*[serif(l, 19, INK, italic=True) for l in wrap_lines(text.replace("'", "’"), 25)]).arrange(DOWN, buff=0.07)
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

        top = VGroup(serif("Seven Bridges", 26, RED_INK, bold=True), note("Königsberg · Euler, 1735", 15, INK)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, 2.95))
        cm = CityMap(scale=0.28, shift=P(-0.12, 0.55))
        sch = note("schematic map", 12).next_to(cm.water, DOWN, buff=0.5)
        line("In 1735, Leonhard Euler took on a puzzle from Königsberg. Seven bridges joined four pieces of land.",
             FadeIn(top), FadeIn(cm.base), FadeIn(sch), run_time=1.0)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in cm.bridges.values()], lag_ratio=0.25),
                  run_time=max(1.0, rest()))
        self.vo_wait()
        q = VGroup(serif("Every bridge,", 22, INK), serif("exactly once?", 22, RED_INK, bold=True)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.05))
        line("Can you take a walk that crosses every bridge exactly once?", FadeIn(q), run_time=0.8)
        self.vo_wait()
        pts = cm.walk_path()
        walker = Dot(pts[0], radius=0.07, color=RED_INK).set_z_index(5)
        trail = VMobject(stroke_color=RED_INK, stroke_width=3).set_points_as_corners([pts[0], pts[0]]).set_z_index(4)
        line("Try it. Cross, and keep crossing.", FadeIn(walker), run_time=0.5)
        self.add(trail)
        i = 1
        for k, nxt in ROUTE:
            path = VMobject().set_points_as_corners([walker.get_center(), pts[i], pts[i + 1]])
            nt = trail.copy()
            nt.add_points_as_corners([pts[i], pts[i + 1]])
            self.play(MoveAlongPath(walker, path), Transform(trail, nt),
                      cm.bridges[k][0].animate.set_fill(RED_INK, opacity=0.35), run_time=0.55)
            i += 2
        self.vo_wait()
        ring = Circle(radius=0.22, color=RED_INK, stroke_width=3).move_to(cm.bridges["d"])
        line("Six bridges in, you're stuck.", Create(ring), run_time=0.8)
        self.vo_wait()
        tally = VGroup(serif(f"{N_WALKS} walks", 24, INK, bold=True), note("none gets past six bridges", 15, RED_INK)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.05))
        line("A computer can try all three hundred and seventy-two walks. Not one gets past six bridges.",
             FadeOut(q), FadeIn(tally), run_time=0.8)
        self.vo_wait()
        hint = VGroup(serif("Euler had no computer.", 20, INK), serif("He proved it by counting.", 20, RED_INK)) \
            .arrange(DOWN, buff=0.05).move_to(P(0, 2.05))
        line("Euler had no computer. He proved it could never work just by counting. But counting what?",
             FadeOut(tally), FadeIn(hint), run_time=0.8)
        self.vo_wait()
        full = ink_card(VGroup(note("full story on the channel", 14, SEPIA),
                               serif("The Seven Bridges of Königsberg", 17, INK)).arrange(DOWN, buff=0.06), pad=0.16) \
            .move_to(P(0, -0.6)).set_z_index(6)
        line("The full story is on the channel.", FadeOut(sch), FadeIn(full, shift=UP * 0.1), run_time=0.7)
        self.vo_wait()
        chan = VGroup(serif("Ideas, Figured Out", 26, INK), note("the people behind the ideas", 14)) \
            .arrange(DOWN, buff=0.06).move_to(P(0, -1.85))
        self.play(FadeOut(caption[0]), run_time=0.4)
        self.play(FadeIn(chan), run_time=0.6)
        self.wait(2.4)
