#!/usr/bin/env python3
"""Pre-render narration QA (NIGHTLY.md step 4b). Generates every narration clip first, before any Manim render.

Usage:  python3 scripts/audio_qa.py episodes/<file>.py [SceneName]

For each line(...), say(...) and self.vo(...) text in the episode (or just in SceneName) it:
  - synthesises the clip with the kit's Kokoro voice (cached, so the render reuses it),
  - measures the speaking rate in words per minute over the voiced part of the clip, and flags any clip over 215 WPM
    (speed 0.93 normally speaks about 200-205; a clip above 215 is rushed),
  - if faster-whisper (or openai-whisper) is installed, transcribes the clip and lists words the transcript
    does not contain (proper nouns and technical terms are the ones to listen for), and flags those lines.
It prints the speaking rate and a paced estimate (clips plus the standard 0.35 s gap after each line). The paced
rate is measured over the whole narration, pauses included: target 135-145 WPM, reached with the silence padding of
step 4b; the finished video's real paced rate is printed by scripts/check_narration.py. Exits 1 if any clip was
flagged.
"""
import ast
import importlib.util
import os
import re
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "kit"))

MAX_WPM = 215          # speaking rate, per clip (speed 0.93 runs at about 200-205)
TARGET = (135, 145)    # paced rate over the whole narration, pauses included


def episode_lines(path, scene=None):
    spec = importlib.util.spec_from_file_location("episode", path)     # runs the file: its PRONOUNCE and speed apply
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
    tree = ast.parse(open(path).read())
    if scene:
        tree = next((c for c in ast.walk(tree) if isinstance(c, ast.ClassDef) and c.name == scene), None)
        if tree is None:
            sys.exit(f"no class {scene} in {path}")
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) \
                and isinstance(n.args[0].value, str):
            name = getattr(n.func, "attr", None) or getattr(n.func, "id", None)
            if name in ("line", "say", "vo"):
                out.append((n.lineno, n.args[0].value))
    seen, uniq = set(), []
    for ln, t in sorted(out):
        if t not in seen:
            seen.add(t)
            uniq.append((ln, t))
    return uniq


def voiced_seconds(path, thresh=0.01):
    a, sr = sf.read(path)
    if a.ndim > 1:
        a = a.mean(axis=1)
    nz = np.nonzero(np.abs(a) > thresh)[0]
    return (nz[-1] - nz[0]) / sr if len(nz) else 0.0


def load_asr():
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("base.en", device="cpu", compute_type="int8")
        return lambda p: " ".join(s.text for s in m.transcribe(p, language="en")[0])
    except Exception:
        pass
    try:
        import whisper
        m = whisper.load_model("base.en")
        return lambda p: m.transcribe(p, language="en")["text"]
    except Exception:
        return None


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower().replace("’", "'").replace("'", ""))


def main(ep, scene=None):
    import worlds_of_flow as wof
    from worlds_of_flow import speak, strip_pauses
    lines = episode_lines(ep, scene)
    print(f"{len(lines)} lines · voice speed {wof.VOICE_SPEED}")
    asr = load_asr()
    print("transcription: " + ("on" if asr else "off (faster-whisper / whisper not installed or model not reachable)"))
    flagged, tot_w, tot_s = 0, 0, 0.0
    for ln, text in lines:
        path, _ = speak(text)
        n = len(strip_pauses(text).split())
        secs = voiced_seconds(path)
        wpm = 60 * n / secs if secs else 0
        tot_w, tot_s = tot_w + n, tot_s + secs
        notes = []
        if wpm > MAX_WPM:
            notes.append(f"{wpm:.0f} WPM > {MAX_WPM}")
        if asr:
            heard = set(words(asr(path)))
            missing = [w for w in words(strip_pauses(text)) if w not in heard and not w.isdigit()]
            if missing:
                notes.append("not heard: " + ", ".join(dict.fromkeys(missing)))
        if notes:
            flagged += 1
        print(f"{'FLAG' if notes else 'ok  '} {wpm:5.0f} wpm  line {ln}: {text[:70]}" +
              ("" if not notes else "\n      " + " · ".join(notes)))
    speaking = 60 * tot_w / tot_s if tot_s else 0
    paced = 60 * tot_w / (tot_s + len(lines) * wof.NarratedScene.VO_GAP) if tot_s else 0
    lo, hi = TARGET
    print(f"\nspeaking rate {speaking:.0f} WPM · paced estimate with only the standard 0.35 s gaps {paced:.0f} WPM")
    print(f"target paced rate {lo}-{hi} WPM: reach it with the 0.75 s and 1.2 s pauses of NIGHTLY.md 4b, then confirm it "
          f"with scripts/check_narration.py on the finished video")
    print(f"{flagged} clip(s) flagged" if flagged else "all clips pass")
    return 1 if flagged else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
