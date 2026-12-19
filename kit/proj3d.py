"""Three-quarter 3D for hardware in the v2 dark-mode engine, without ThreeDScene (NIGHTLY.md step 5).

A tiny perspective camera (yaw, pitch, distance, all ValueTrackers so the view can drift slowly) projects real 3D
geometry onto the ordinary 2D frame, so a machine can be shown in a restrained three-quarter view inside a
DarkScene / MovingCameraScene episode, next to the chapter tracker, cue() and the pacing helpers, with labels that
stay crisp and level ("fixed in frame") because they are plain 2D text placed at a projected anchor.

    from proj3d import *                       # after `from dark_mode import *`

    cam = Cam3D(yaw=62, pitch=10, scale=0.16, center=(0, 0.4, 0))   # cam.zoom, cam.center_tracker animate too
    model = Model3D()
    model.quad("wing", [(-16, -2.5, 0), (16, -2.5, 0), (16, 2.5, 0), (-16, 2.5, 0)])
    model.line("frame", (0, 0, 0), (0, 0, 4.8))
    view = always_redraw(lambda: model.render(cam, colors={"wing": EMERALD}, solid=solid.get_value()))
    self.play(cam.yaw.animate.set_value(-30), run_time=6)      # subtle camera motion
    lab = cam.label("lift", (0, 0, 6), color=EMERALD)          # a level 2D label at a 3D point

World axes: x to the right (span), y away from the viewer (fore-aft), z up. Units are arbitrary (feet work well).
Faces are drawn back to front (painter's order) every frame; parts are grouped by a name so a breakdown can colour,
dim or hide each group. `solid` (0 to 1) fades a group from wireframe to a filled slate silhouette.
"""
import numpy as np
from manim import *

from dark_mode import STRUCT_ACTIVE, STRUCT_DIM, FG, DARK_SERIF

SLATE_FILL = "#3B4252"


class Cam3D:
    """Perspective camera: yaw about the vertical axis, pitch (looking down), distance; screen scale and centre."""

    def __init__(self, yaw=-35.0, pitch=22.0, dist=70.0, scale=0.16, center=(0.0, 0.0, 0.0)):
        self.yaw = ValueTracker(yaw)
        self.pitch = ValueTracker(pitch)
        self.dist = dist
        self.scale = scale
        self.center = np.array(center, dtype=float)
        self.center_tracker = ValueTracker(self.center[0])    # animate to slide the view sideways
        self.zoom = ValueTracker(1.0)                          # animate to push in or pull back

    def view(self, p):
        """(screen x, screen y, depth) of a world point, before perspective."""
        x, y, z = p
        ps, th = np.radians(self.yaw.get_value()), np.radians(self.pitch.get_value())
        X = x * np.cos(ps) - y * np.sin(ps)
        Y = x * np.sin(ps) + y * np.cos(ps)
        sy = z * np.cos(th) + Y * np.sin(th)
        D = Y * np.cos(th) - z * np.sin(th)
        return X, sy, D

    def project(self, p):
        X, sy, D = self.view(p)
        s = self.dist / (self.dist + D)
        c = np.array([self.center_tracker.get_value(), self.center[1], 0.0])
        return c + np.array([X * s, sy * s, 0.0]) * self.scale * self.zoom.get_value()

    def depth(self, p):
        return self.view(p)[2]

    def label(self, text, anchor, color=FG, size=14, offset=(0.0, 0.25, 0.0)):
        """A level, crisp 2D label placed at the projection of a 3D anchor (call inside always_redraw to follow)."""
        t = Text(text.upper(), font=DARK_SERIF, font_size=size, color=color)
        return t.move_to(self.project(anchor) + np.array(offset, dtype=float))


class Model3D:
    """A list of named parts (quads, polylines) rendered through a Cam3D with depth sorting."""

    def __init__(self):
        self.parts = []          # (group, kind, points, width)

    def quad(self, group, pts, width=1.6):
        self.parts.append((group, "quad", [np.array(p, dtype=float) for p in pts], width))
        return self

    def line(self, group, a, b, width=1.4):
        self.parts.append((group, "line", [np.array(a, dtype=float), np.array(b, dtype=float)], width))
        return self

    def polyline(self, group, pts, width=1.4, closed=False):
        pts = [np.array(p, dtype=float) for p in pts]
        if closed:
            pts = pts + [pts[0]]
        self.parts.append((group, "poly", pts, width))
        return self

    def circle(self, group, center, radius, normal="y", n=28, width=1.4):
        """A circle in the plane perpendicular to `normal` ('x', 'y' or 'z')."""
        c = np.array(center, dtype=float)
        t = np.linspace(0, TAU, n + 1)
        if normal == "x":
            pts = [c + radius * np.array([0, np.cos(a), np.sin(a)]) for a in t]
        elif normal == "y":
            pts = [c + radius * np.array([np.cos(a), 0, np.sin(a)]) for a in t]
        else:
            pts = [c + radius * np.array([np.cos(a), np.sin(a), 0]) for a in t]
        self.parts.append((group, "poly", pts, width))
        return self

    def render(self, cam, colors=None, hidden=(), solid=0.0, solid_groups=None, dim=None, opacity=None,
               fill=SLATE_FILL):
        """VGroup of the projected parts, back to front.
        colors: {group: colour} (default STRUCT_ACTIVE); dim: groups drawn in STRUCT_DIM; hidden: groups left out;
        solid: 0 = wireframe, 1 = filled silhouette (applies to quads in solid_groups, default all);
        opacity: {group: stroke/fill opacity multiplier}."""
        colors = colors or {}
        dim = set(dim or ())
        opacity = opacity or {}
        items = []
        for group, kind, pts, width in self.parts:
            if group in hidden:
                continue
            col = STRUCT_DIM if group in dim else colors.get(group, STRUCT_ACTIVE)
            op = opacity.get(group, 1.0)
            if op <= 0.01:
                continue
            scr = [cam.project(p) for p in pts]
            d = float(np.mean([cam.depth(p) for p in pts]))
            if kind == "quad":
                fs = solid if (solid_groups is None or group in solid_groups) else 0.0
                m = Polygon(*scr, stroke_color=col, stroke_width=width, stroke_opacity=op,
                            fill_color=fill, fill_opacity=0.92 * fs * op)
            else:
                m = VMobject(stroke_color=col, stroke_width=width, stroke_opacity=op).set_points_as_corners(scr)
            items.append((d, m))
        items.sort(key=lambda t: -t[0])          # far first
        return VGroup(*[m for _, m in items])


__all__ = ["Cam3D", "Model3D", "SLATE_FILL"]
