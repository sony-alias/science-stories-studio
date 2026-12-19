#!/usr/bin/env python3
"""Write YouTube closed captions (.srt) for a finished episode, timed from its own soundtrack.

Usage:  python3 scripts/make_captions.py episodes/<file>.py out/<video>.mp4 <Scene> out/<name>.srt

v2 episodes have no burnt-in subtitles, so the captions are uploaded to YouTube instead. This finds each narration
call in the finished soundtrack exactly as scripts/check_narration.py does (cross-correlation with the line's cached
Kokoro clip), then times each sentence inside the call from the same words synthesised on their own (the method
DarkScene.cue() uses), and splits long sentences at a comma or a word break so every cue is at most two lines of
about 42 characters. The caption text is the script's spelling (TTS_PRONUNCIATION_MAP changes only the voice).
"""
import os
import re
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

SR = 8000
MAX_CUE = 84


def voiced_len(path):
    a, sr = sf.read(path)
    a = a.mean(axis=1) if a.ndim > 1 else a
    nz = np.nonzero(np.abs(a) > 1e-3)[0]
    return (nz[-1] / sr) if len(nz) else len(a) / sr


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s.strip()]


def split_long(s):
    """Split a sentence into pieces of at most MAX_CUE characters, preferring commas near the middle."""
    if len(s) <= MAX_CUE:
        return [s]
    best = None
    for m in re.finditer(r", ", s):
        k = m.end()
        score = abs(k - len(s) / 2)
        if best is None or score < best[0]:
            best = (score, k)
    if best is None or best[0] > len(s) * 0.3:
        words = s.split()
        cut = len(" ".join(words[:len(words) // 2])) + 1
    else:
        cut = best[1]
    return split_long(s[:cut].strip()) + split_long(s[cut:].strip())


def wrap(s, width=42):
    if len(s) <= width:
        return s
    words, best = s.split(), None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        if best is None or max(len(a), len(b)) < best[0]:
            best = (max(len(a), len(b)), a, b)
    return best[1] + "\n" + best[2]


def stamp(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main(ep, video, scene, out):
    from worlds_of_flow import speak, strip_pauses
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", str(SR), tmp], check=True)
    raw, _ = sf.read(tmp)
    os.remove(tmp)
    cues, last = [], -1.0
    for _, text in episode_lines(ep, scene):
        path, dur = speak(text)
        a, sr = sf.read(path)
        a = resample_poly(a.mean(1) if a.ndim > 1 else a, SR, sr)
        c = fftconvolve(raw, a[::-1], "valid")
        e = np.sqrt(np.maximum(fftconvolve(raw ** 2, np.ones(len(a)), "valid"), 1e-12))
        nc = c / (e * np.sqrt(np.sum(a ** 2)))
        i = int(np.argmax(nc))
        t0 = i / SR
        if nc[i] < 0.8 or t0 <= last:
            sys.exit(f"line not found cleanly in the soundtrack: {text[:60]}")
        last = t0
        sents = sentences(strip_pauses(text))
        total = voiced_len(path)
        ends, acc = [], []
        for k, s in enumerate(sents):
            acc.append(s)
            ends.append(total if k == len(sents) - 1 else voiced_len(speak(" ".join(acc))[0]))
        start = t0
        for s, end in zip(sents, ends):
            pieces = split_long(s)
            n = sum(len(p) for p in pieces)
            t = start
            for p in pieces:
                d = (t0 + end - start) * len(p) / n
                cues.append((t, t + d, p))
                t += d
            start = t0 + end
    with open(out, "w") as f:
        for k, (a, b, s) in enumerate(cues, 1):
            b = max(b, a + 0.8)
            if k < len(cues):
                b = min(b, cues[k][0] - 0.02) if cues[k][0] - a > 0.8 else b
            f.write(f"{k}\n{stamp(a)} --> {stamp(b)}\n{wrap(s.replace(chr(39), '’'))}\n\n")
    print(f"{len(cues)} captions written to {out}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
