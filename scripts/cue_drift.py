#!/usr/bin/env python3
"""Measure cue drift in a finished episode: how far the sentence boundaries that DarkScene.cue() and
scripts/make_captions.py predict land from the real pauses in the soundtrack.

Usage:  python3 scripts/cue_drift.py episodes/<file>.py out/<video>.mp4 <Scene> [--limit-ms 150]

For every narration call with more than one sentence, it finds the call in the finished soundtrack (as
scripts/check_narration.py does), predicts each sentence's end from the same words synthesised on their own (the
cue() method), and compares it with the start of the nearest real pause (>= 120 ms of near-silence) within 600 ms.
It prints each boundary's drift, then the median and the worst. Visual cues that land on a sentence and caption
changes are as accurate as these numbers. Exit 1 if the median drift is over --limit-ms (default 150 ms); the
worst is reported too (a single large value is usually a comma pause taken for the sentence end).
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from scipy.signal import fftconvolve, resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "kit"))
from check_narration import episode_lines  # noqa: E402
from make_captions import sentences, voiced_len  # noqa: E402

SR = 8000


def pauses(seg, sr=SR, min_len=0.12, thresh_db=-40):
    """Start times (s) of pauses at least min_len long inside an audio segment."""
    fr = int(0.01 * sr)
    rms = np.array([np.sqrt(np.mean(seg[i:i + fr] ** 2)) for i in range(0, len(seg) - fr, fr)])
    ref = np.percentile(rms, 95) if len(rms) else 1.0
    quiet = rms < ref * 10 ** (thresh_db / 20)
    out, run = [], 0
    for k, q in enumerate(list(quiet) + [False]):
        if q:
            run += 1
        else:
            if run * 0.01 >= min_len:
                out.append((k - run) * 0.01)
            run = 0
    return out


def main(ep, video, scene, limit_ms=150.0):
    from worlds_of_flow import speak, strip_pauses
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", str(SR), tmp], check=True)
    raw, _ = sf.read(tmp)
    os.remove(tmp)
    drifts = []
    for ln, text in episode_lines(ep, scene):
        sents = sentences(strip_pauses(text))
        if len(sents) < 2:
            continue
        path, _ = speak(text)
        a, sr = sf.read(path)
        a = resample_poly(a.mean(1) if a.ndim > 1 else a, SR, sr)
        c = fftconvolve(raw, a[::-1], "valid")
        e = np.sqrt(np.maximum(fftconvolve(raw ** 2, np.ones(len(a)), "valid"), 1e-12))
        i = int(np.argmax(c / (e * np.sqrt(np.sum(a ** 2)))))
        t0 = i / SR
        seg = raw[i:i + len(a)]
        real = pauses(seg)
        acc = []
        for s in sents[:-1]:
            acc.append(s)
            pred = voiced_len(speak(" ".join(acc))[0])
            near = [p for p in real if abs(p - pred) <= 0.6]
            if not near:
                print(f"line {ln}: no pause found near {t0 + pred:.2f}s after '{s[-30:]}'")
                continue
            p = min(near, key=lambda q: abs(q - pred))
            d = (pred - p) * 1000
            drifts.append(abs(d))
            print(f"line {ln}: {t0 + pred:7.2f}s  drift {d:+5.0f} ms  after '{s[-30:]}'")
    if not drifts:
        print("no multi-sentence calls")
        return
    med, worst = float(np.median(drifts)), float(np.max(drifts))
    print(f"\ncue drift over {len(drifts)} sentence boundaries: median {med:.0f} ms, worst {worst:.0f} ms "
          f"(median limit {limit_ms:.0f} ms)")
    if med > limit_ms:
        sys.exit(1)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lim = 150.0
    if "--limit-ms" in sys.argv:
        lim = float(sys.argv[sys.argv.index("--limit-ms") + 1])
        args = [a for a in args if a != str(sys.argv[sys.argv.index("--limit-ms") + 1])]
    if len(args) != 3:
        sys.exit(__doc__)
    main(*args, limit_ms=lim)
