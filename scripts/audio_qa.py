#!/usr/bin/env python3
"""Pre-render narration gate (NIGHTLY.md step 4b, SCRIPT_STYLE.md section 3). Run before any Manim render.

Usage:  python3 scripts/audio_qa.py episodes/<file>.py [SceneName] [--lint-only]

1. Script lint (static, from the episode's source). For every narration call -- line("..."), say("...") and
   self.vo("...") with a literal string -- it FAILS (exit 1) when the call:
     - has fewer than 4 words (a shard: group it into a 2-3 sentence beat and keep the pause in self.wait()),
     - ends on ',', ':' or ';', or on a dangling 'and', 'but', 'or' or 'so',
     - contains an acronym, proper noun or raw math/unit that TTS_PRONUNCIATION_MAP (== PRONOUNCE) doesn't cover,
     - is not followed by a visual state change before the next narration call (self.play / self.fill / self.add /
       self.remove / self.hold / self.move_camera ..., a helper defined in the same method, or animations passed in
       the same call, as in line("...", FadeIn(x))),
   and WARNS (no failure) on a heteronym (read, live, lead, wind, tear, close, present) with no map entry giving it
   context, on a call over 45 words, and on any beat or self.cue() that gets a per-line speed (LINE_SPEED) away from
   the scene's VOICE_SPEED (SCRIPT_STYLE.md: one speed per episode; use self.wait() for breathing room).
   Overrides go in the episode:  PRONOUNCE.update({"Bellman": "Bellman", "RAND": "Rand", "Bellman's": "bˈɛlmənz"})
   -- IPA, or a plain respelling; mapping a name to itself records that it was listened to and is said right.
   Proper nouns are capitalised words inside a sentence, plus sentence-initial words that are rare as ordinary
   English words (wordfreq Zipf < 3.0; that part is skipped if wordfreq isn't installed).
2. Audio (skipped with --lint-only). Synthesises every clip with the kit's Kokoro voice (cached, so the render reuses
   it), measures the speaking rate over the voiced part of the clip and flags any clip over 215 WPM; if faster-whisper
   (or openai-whisper) is available, transcribes each clip and flags words the transcript doesn't contain.
   It prints the speaking rate and a paced estimate (clips plus the standard 0.35 s gap). The paced rate target is
   135-145 WPM over the whole narration, pauses included; scripts/check_narration.py measures the real one.
Exits 1 if any lint check failed or any clip was flagged.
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
MIN_WORDS = 4
MAX_WORDS = 45
NARRATION = ("line", "say", "vo")
DANGLING = ("and", "but", "or", "so")
HETERONYMS = {"read", "reads", "live", "lives", "lead", "leads", "wind", "winds", "tear", "tears", "close",
              "closes", "present", "presents"}
# calls that are timing, not a picture change
WAITISH = {"vo_wait", "wait", "beat", "section_pause", "rest", "say", "vo", "line", "done", "cue", "wait_until"}
# self.<method>(...) calls that change what's on screen
SCENE_CHANGES = {"play", "fill", "add", "remove", "hold", "bring_to_front", "bring_to_back", "add_foreground_mobject",
                 "add_foreground_mobjects", "move_camera", "set_camera_orientation", "clear", "add_fixed_in_frame_mobjects"}
UNIT_WORDS = {"km", "kg", "cm", "mm", "ms", "mph", "kph", "hz", "khz", "mhz", "ghz", "kw", "mw", "kwh", "psi", "rpm",
              "nm", "lb", "lbs", "ft", "mi", "db", "°c", "°f"}
MATH_CHARS = set("=+*/^%°×÷√≤≥<>±∑∫∂∞πθλμσΔ²³")
COMMON_CAPS = {"I", "I'm", "I'd", "I've", "I'll", "OK"}


# ---------------------------------------------------------------- source parsing
def _calls_in(node, skip_nested=True):
    """Call nodes under node, not descending into nested function/lambda bodies."""
    stack = [node]
    while stack:
        n = stack.pop()
        if isinstance(n, ast.Call):
            yield n
        for c in ast.iter_child_nodes(n):
            if skip_nested and isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                continue
            stack.append(c)


def _name(call):
    f = call.func
    return getattr(f, "attr", None) or getattr(f, "id", None)


def _is_narration(call):
    return (_name(call) in NARRATION and call.args and isinstance(call.args[0], ast.Constant)
            and isinstance(call.args[0].value, str))


def cue_texts(path, scene=None):
    """[(lineno, text)] for self.cue("...") calls with a literal string (the cue is timed at the beat's speed)."""
    tree = ast.parse(open(path, encoding="utf-8").read())
    if scene:
        tree = next((c for c in ast.walk(tree) if isinstance(c, ast.ClassDef) and c.name == scene), tree)
    return sorted((n.lineno, n.args[0].value) for n in ast.walk(tree)
                  if isinstance(n, ast.Call) and _name(n) == "cue" and n.args and isinstance(n.args[0], ast.Constant)
                  and isinstance(n.args[0].value, str))


def narration_calls(path, scene=None):
    """[(lineno, text, has_cue)] in source order, one entry per call (duplicates kept for the lint)."""
    tree = ast.parse(open(path, encoding="utf-8").read())
    if scene:
        tree = next((c for c in ast.walk(tree) if isinstance(c, ast.ClassDef) and c.name == scene), None)
        if tree is None:
            sys.exit(f"no class {scene} in {path}")
    out = []
    funcs = [f for f in ast.walk(tree) if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for fn in funcs:
        nested = {n.name for n in ast.walk(fn) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n is not fn}
        nested -= WAITISH
        calls = list(_calls_in(fn))
        narr = sorted((c for c in calls if _is_narration(c)), key=lambda c: (c.lineno, c.col_offset))
        cues = []
        for c in calls:
            nm = _name(c)
            if isinstance(c.func, ast.Attribute) and isinstance(c.func.value, ast.Name) and c.func.value.id == "self" \
                    and nm in SCENE_CHANGES:
                cues.append(c.lineno)
            elif isinstance(c.func, ast.Name) and nm in nested:
                cues.append(c.lineno)
        fn_end = getattr(fn, "end_lineno", 10 ** 9)
        for i, c in enumerate(narr):
            start = getattr(c, "end_lineno", c.lineno)
            stop = narr[i + 1].lineno if i + 1 < len(narr) else fn_end + 1
            has = len(c.args) > 1 or any(start < ln < stop for ln in cues)
            out.append((c.lineno, c.args[0].value, has))
    return sorted(out)


# ---------------------------------------------------------------- text checks
def covered_spans(text, mapping):
    """Character spans of text covered by map keys (longest first, non-overlapping, as the kit applies them)."""
    spans, taken = [], np.zeros(len(text) + 1, bool)
    for k in sorted(mapping, key=len, reverse=True):
        for m in re.finditer(re.escape(k), text):
            a, b = m.span()
            if not taken[a:b].any():
                taken[a:b] = True
                spans.append((a, b))
    return taken


def _zipf():
    try:
        from wordfreq import zipf_frequency
        return lambda w: zipf_frequency(w, "en")
    except Exception:
        return None


def lint(text, mapping, zipf):
    """(failures, warnings) for one narration string."""
    fails, warns = [], []
    clean = re.sub(r"\s*\[pause\]\s*", " ", text).strip()
    nwords = len(re.findall(r"[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*", clean))
    if nwords < MIN_WORDS:
        fails.append(f"shard: {nwords} word(s) < {MIN_WORDS}")
    if nwords > MAX_WORDS:
        warns.append(f"long block: {nwords} words > {MAX_WORDS}")
    tail = clean.rstrip(" \"'”’)")
    if tail and tail[-1] in ",:;":
        fails.append(f"ends on '{tail[-1]}'")
    last = re.findall(r"[A-Za-z]+", tail)
    if last and last[-1].lower() in DANGLING and tail[-1] not in ".?!":
        fails.append(f"ends on a dangling '{last[-1]}'")
    elif tail and tail[-1] not in ".?!,:;":
        fails.append("doesn't end on '.' or '?'")

    taken = covered_spans(clean, mapping)
    unmapped = {"acronym": [], "proper noun": [], "math/unit": []}
    sent_start = True
    for m in re.finditer(r"[A-Za-zÀ-ÿ0-9]+(?:['’\-][A-Za-zÀ-ÿ0-9]+)*|[^\sA-Za-zÀ-ÿ0-9]", clean):
        tok, (a, b) = m.group(0), m.span()
        was_start, sent_start = sent_start, False
        if tok in ".?!":
            sent_start = True
            continue
        if tok in "—–\"“”'‘’(),;:-…":
            if tok in "“\"(":
                sent_start = was_start
            continue
        mapped = taken[a:b].all()
        base = re.sub(r"['’]s$", "", tok)
        if tok in MATH_CHARS or any(ch in MATH_CHARS for ch in tok):
            if not mapped:
                unmapped["math/unit"].append(tok)
            continue
        if re.fullmatch(r"\d+[.,]\d+", tok) or re.fullmatch(r"\d+[A-Za-z]+", tok) or tok.lower() in UNIT_WORDS:
            if not mapped:
                unmapped["math/unit"].append(tok)
            continue
        if tok.lower() in HETERONYMS and not mapped:
            warns.append(f"heteronym '{tok}' without context in TTS_PRONUNCIATION_MAP")
        if not base[:1].isalpha() or base in COMMON_CAPS:
            continue
        if sum(ch.isupper() for ch in base) >= 2:
            if not mapped:
                unmapped["acronym"].append(tok)
        elif base[0].isupper():
            proper = (not was_start) or (zipf is not None and zipf(base.lower()) < 3.0)
            if proper and not mapped:
                unmapped["proper noun"].append(tok)
    for kind, toks in unmapped.items():
        if toks:
            fails.append(f"unmapped {kind}: " + ", ".join(dict.fromkeys(toks)))
    return fails, warns


# ---------------------------------------------------------------- audio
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


def main(ep, scene=None, lint_only=False):
    spec = importlib.util.spec_from_file_location("episode", ep)     # runs the file: its PRONOUNCE and speed apply
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
    import worlds_of_flow as wof
    from worlds_of_flow import speak, strip_pauses
    calls = narration_calls(ep, scene)
    zipf = _zipf()
    print(f"== script lint: {len(calls)} narration calls"
          + ("" if zipf else " (wordfreq not installed: sentence-initial names not checked)"))
    n_fail = n_warn = 0
    for ln, text, has_cue in calls:
        fails, warns = lint(text, wof.TTS_PRONUNCIATION_MAP, zipf)
        sp = wof.LINE_SPEED.get(text)
        if sp is not None and abs(sp - wof.VOICE_SPEED) > 1e-9:
            warns.append(f"per-line speed {sp} overrides the scene's VOICE_SPEED {wof.VOICE_SPEED} (keep one speed; "
                         "use self.wait() for room)")
        if not has_cue:
            fails.append("no visual state change after this beat")
        n_fail += bool(fails)
        n_warn += bool(warns)
        if fails or warns:
            tag = "FAIL" if fails else "warn"
            print(f"{tag} line {ln}: {text[:78]}")
            for f in fails:
                print(f"      x {f}")
            for w in warns:
                print(f"      ! {w}")
    for ln, text in cue_texts(ep, scene):
        sp = wof.LINE_SPEED.get(text)
        if sp is not None and abs(sp - wof.VOICE_SPEED) > 1e-9:
            n_warn += 1
            print(f"warn line {ln}: cue {text[:72]}\n      ! per-line speed {sp} overrides VOICE_SPEED {wof.VOICE_SPEED}")
    print(f"lint: {n_fail} failing call(s), {n_warn} with warnings, {len(calls) - n_fail} passing")
    if lint_only:
        return 1 if n_fail else 0

    seen, lines = set(), []
    for ln, t, _ in calls:
        if t not in seen:
            seen.add(t)
            lines.append((ln, t))
    print(f"\n== audio: {len(lines)} clips · voice {wof.VOICE} · speed {wof.VOICE_SPEED}")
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
            print(f"FLAG {wpm:5.0f} wpm  line {ln}: {text[:70]}\n      " + " · ".join(notes))
    speaking = 60 * tot_w / tot_s if tot_s else 0
    paced = 60 * tot_w / (tot_s + len(lines) * wof.NarratedScene.VO_GAP) if tot_s else 0
    lo, hi = TARGET
    print(f"speaking rate {speaking:.0f} WPM · paced estimate with only the standard 0.35 s gaps {paced:.0f} WPM")
    print(f"target paced rate {lo}-{hi} WPM: reach it with the 0.75 s and 1.2 s pauses of NIGHTLY.md 4b, then confirm it "
          f"with scripts/check_narration.py on the finished video")
    print(f"{flagged} clip(s) flagged" if flagged else "all clips pass")
    print(f"\nGATE: {'FAIL' if (n_fail or flagged) else 'PASS'} ({n_fail} lint failure(s), {flagged} audio flag(s))")
    return 1 if (n_fail or flagged) else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    sys.exit(main(args[0], args[1] if len(args) > 1 else None, lint_only="--lint-only" in sys.argv))
