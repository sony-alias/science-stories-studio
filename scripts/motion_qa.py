#!/usr/bin/env python3
"""Motion QA for a finished video (NIGHTLY.md step 7.3): finds animation glitches that still frames can't show.

    python3 scripts/motion_qa.py out/<IdeaID>_<short_name>.mp4

The picture is cut into a 12 x 9 grid of tiles (on a 240 x 135 grey copy) and each tile's change is measured
frame by frame. Two kinds of glitch are reported, both from the owner's I015 reviews (2026-12-22):

  STALL  Parts of the picture that were moving every frame (a noise trace, particles, an orbit) all stop dead
         at once and then move again. Typical cause: Manim repeats one frame during self.wait() when nothing on
         screen has a time-based (dt) updater. Calibrated on I015 v2, whose traces froze in every pause (0:24).
         FAIL from 1.0 s, WARN from 0.4 s.
  JUMP   A part of the picture that is moving smoothly leaps in a single frame (6x or more the change in the
         frames around it). Typical cause: a fade pauses an always_redraw object's own updates while what it
         tracks keeps moving, so it snaps into place when the fade ends (I015 v3, 7:10). FAIL.

Deliberately still pictures, things appearing or leaving, and cuts are not reported: a stall needs motion right
before and right after, and a jump needs smooth motion on both sides. Look at each reported time in the video.
Exit 1 on any FAIL. Fix a FAIL in a finished video with the surgical patch (NIGHTLY.md step 7.3b).
"""
import argparse
import subprocess
import sys

import numpy as np

W, H, TW, TH = 240, 135, 20, 15
MOV, STILL = 0.25, 0.03          # mean grey change per tile: moving / exactly still (encoder noise sits between)


def tile_diffs(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    n, prev, out = W * H, None, []
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        f = np.frombuffer(b, np.uint8).astype(np.int16).reshape(H, W)
        if prev is not None:
            out.append(np.abs(f - prev).reshape(H // TH, TH, W // TW, TW).mean(axis=(1, 3)).ravel())
        prev = f
    p.wait()
    return np.array(out, dtype=np.float32)


def find_stalls(d, fps, pre=15, minstall=12, frac=0.6):
    T, out, t = len(d), [], pre
    while t < T - 1:
        act = np.nonzero((d[t - pre:t] > MOV).mean(axis=0) > 0.8)[0]     # tiles moving steadily just before
        if len(act) >= 2 and t + minstall <= T:
            st = (d[t:t + minstall, act] < STILL).all(axis=0)
            if st.mean() >= frac:                                         # most of them stop at once
                sel, j = act[st], t + minstall
                while j < T and (d[j, sel] < STILL).mean() >= 0.8:
                    j += 1
                after = d[j:j + pre, sel]
                if len(after) == pre and (after > MOV).mean() > 0.6:      # ... and move again afterwards
                    out.append(((t + 1) / fps, (j + 1) / fps, len(sel)))
                t = j
                continue
        t += 1
    return out


def find_jumps(d, fps, ratio=6.0, floor=2.0, side=6):
    hits = []
    for t in range(side, len(d) - side):
        for k in np.nonzero(d[t] >= floor)[0]:
            b, a = d[t - side:t, k], d[t + 1:t + 1 + side, k]
            med = np.median(np.concatenate([b, a]))
            if med > MOV and d[t, k] >= ratio * med and (b > MOV).mean() > 0.8 and (a > MOV).mean() > 0.8:
                hits.append(((t + 1) / fps, d[t, k] / med))
    merged = []
    for tt, r in hits:                                                   # one line per moment
        if merged and tt - merged[-1][0] < 0.2:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r), merged[-1][2] + 1)
        else:
            merged.append((tt, r, 1))
    return merged


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=30.0)
    a = ap.parse_args()
    d = tile_diffs(a.video)
    fails = warns = 0
    for t0, t1, n in find_stalls(d, a.fps):
        bad = t1 - t0 >= 1.0
        fails += bad
        warns += not bad
        print(f"{'FAIL' if bad else 'WARN'}  STALL {mmss(t0)}-{mmss(t1)} ({t1 - t0:.1f} s): {n} moving tile(s) "
              f"stop dead, then move again")
    for t, r, n in find_jumps(d, a.fps):
        fails += 1
        print(f"FAIL  JUMP  {mmss(t)}: {n} moving tile(s) leap {r:.0f}x in one frame")
    print(f"motion QA: {len(d) + 1} frames, {(len(d) + 1) / a.fps:.1f} s; {fails} failure(s), {warns} warning(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
