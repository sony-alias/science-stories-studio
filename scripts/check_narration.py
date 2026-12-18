#!/usr/bin/env python3
"""Check that every narration line of an episode is really in the finished video's audio, in order.

Usage:  python3 scripts/check_narration.py episodes/<file>.py out/<video>.mp4 [SceneName]

Give SceneName when the file holds more than one narrated scene (for example the episode and its Short).

It collects the text of every line(...), say(...) and self.vo(...) call in the episode file, finds each line's
cached Kokoro audio, and locates it in the video's soundtrack by cross-correlation. It fails (exit 1) when a line
is missing or out of order, or when the soundtrack is much shorter than the picture. It also lists every silence
longer than 3 seconds so they can be looked at, and the paced rate in words per minute over the whole narration,
pauses included (NIGHTLY.md step 4b: 135-145 WPM).
"""
import ast
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from scipy.signal import fftconvolve, resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "kit"))
SR = 8000


def episode_lines(path, scene=None):
    import importlib.util
    spec = importlib.util.spec_from_file_location("episode", path)   # runs the file, so its PRONOUNCE entries apply
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import narration_ast
    return narration_ast.texts(path, scene)     # literals, and strings built from fixed pieces (first + " ...")


def main(ep, video, scene=None):
    from worlds_of_flow import speak
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", str(SR), tmp], check=True)
    raw, _ = sf.read(tmp)
    os.remove(tmp)
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=duration", "-of", "csv=p=0", video], capture_output=True, text=True)
                 .stdout.strip())
    bad, last = [], -1.0
    from worlds_of_flow import strip_pauses
    first_t, end_t, n_words = None, 0.0, 0
    for ln, text in episode_lines(ep, scene):
        path, dur = speak(text)
        a, sr = sf.read(path)
        a = resample_poly(a.mean(1) if a.ndim > 1 else a, SR, sr)
        if len(a) > len(raw):
            bad.append((ln, text, "longer than the soundtrack"))
            continue
        c = fftconvolve(raw, a[::-1], "valid")
        e = np.sqrt(np.maximum(fftconvolve(raw ** 2, np.ones(len(a)), "valid"), 1e-12))
        nc = c / (e * np.sqrt(np.sum(a ** 2)))
        i = int(np.argmax(nc))
        t0, score = i / SR, float(nc[i])
        ok = score > 0.8 and t0 > last
        print(f"{'ok  ' if ok else 'FAIL'} {t0:7.2f}s-{t0 + dur:7.2f}s match {score:.2f}  line {ln}: {text[:60]}")
        if not ok:
            bad.append((ln, text, f"match {score:.2f} at {t0:.1f}s"))
        else:
            last = t0
            first_t = t0 if first_t is None else first_t
            end_t = t0 + dur
            n_words += len(strip_pauses(text).split())
    # silences longer than 3 s
    fr = SR // 10
    rms = np.array([np.sqrt(np.mean(raw[i:i + fr] ** 2)) for i in range(0, len(raw) - fr, fr)])
    quiet = rms < 10 ** (-45 / 20)
    run = 0
    for k, q in enumerate(list(quiet) + [False]):
        if q:
            run += 1
        else:
            if run * 0.1 > 3.0:
                print(f"note: {run * 0.1:.1f}s of silence from {(k - run) * 0.1:.1f}s")
            run = 0
    adur = len(raw) / SR
    if first_t is not None and end_t > first_t:
        wpm = 60 * n_words / (end_t - first_t)
        print(f"paced rate {wpm:.0f} WPM over the narration, pauses included (NIGHTLY.md 4b target 135-145)"
              + ("" if 135 <= wpm <= 145 else "  <- outside target"))
    print(f"soundtrack {adur:.1f}s, picture {vdur:.1f}s")
    if adur < vdur - 15:
        bad.append((0, "", f"soundtrack ends {vdur - adur:.1f}s before the picture"))
    if bad:
        print(f"\n{len(bad)} problem(s):")
        for ln, text, why in bad:
            print(f"  line {ln}: {why}: {text[:70]}")
        sys.exit(1)
    print("all narration lines present, in order")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
