#!/usr/bin/env python3
"""Package and check an episode's launch kit (NIGHTLY.md step 9): video, thumbnails, vertical Short, captions,
titles, YouTube details and the optional toy.

Usage:
  python3 scripts/package_episode.py <IdeaID> --video out/<file>.mp4 --thumb out/<IdeaID>_thumb.png \\
      [--thumb-b out/<IdeaID>_thumb_b.png] --short out/<IdeaID>_short.mp4 [--short-cover out/<IdeaID>_short_cover.png] \\
      [--captions out/<IdeaID>_captions.srt] [--short-captions out/<IdeaID>_short_captions.srt] \\
      [--toy docs/toys/<IdeaID>_<name>/index.html] [--titles episodes/<IdeaID>_titles.md] \\
      [--youtube episodes/<IdeaID>_youtube.md] [--short-range 15,60] [--out out/<IdeaID>_release]

It checks every asset against the release rules, copies the files into one folder with a manifest.json (sizes,
durations, loudness, results) and prints the scripts/store_video.sh command. Exit status 1 if any check fails;
warnings don't fail the package. Read-only for everything outside the output folder.

Checks
  video      1920x1080, 30 fps, loudness -16 LUFS (+-1), a quiet end-screen tail of at least 12 s after the last
             speech (detected from the soundtrack), length reported
  thumbnails 1280x720 or 1920x1080, under 2 MB (YouTube's limit), at least 35 % near-black negative space
  short      1080x1920, 30 fps, length inside --short-range (default 15-60 s), -16 LUFS (+-1)
  cover      (optional) the Short's cover / custom thumbnail: 1080x1920, under 2 MB, >= 35 % negative space
  captions   parse as .srt, cues in order, last cue inside the video
  titles     3-4 numbered options, exactly one marked Recommended, each under 100 characters, a "Thumbnail hook"
             and a "Why they pair" section
  youtube    the sections of templates/youtube_TEMPLATE.md; description under 5,000 characters with a "Credits:"
             line and the channel line; chapters from 0:00, at least three, at least 10 s apart, inside the video;
             tags under 500 characters
  toy        one self-contained file: no external scripts, stylesheets, fonts, images or imports
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

CHANNEL_LINE = ("Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, "
                "engineering and art.")


class Report:
    def __init__(self):
        self.fails, self.warns, self.oks = [], [], []

    def ok(self, m):
        self.oks.append(m)
        print("ok    " + m)

    def warn(self, m):
        self.warns.append(m)
        print("warn  " + m)

    def fail(self, m):
        self.fails.append(m)
        print("FAIL  " + m)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = any(s["codec_type"] == "audio" for s in j["streams"])
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    return {"width": v.get("width"), "height": v.get("height"), "fps": round(float(num) / float(den or 1), 2),
            "duration": round(float(j["format"]["duration"]), 2), "audio": a}


def loudness(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else None


def speech_end(path, thresh=-32.0):
    """Seconds at which the last speech ends: the last moment the momentary loudness (400 ms) is above `thresh`
    LUFS. Narration is mixed at -16 LUFS and the music bed about 30 LU under it, so the bed alone stays far below."""
    err = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    pts = re.findall(r"t:\s*([\d.]+)\s+TARGET:.*?M:\s*(-?[\d.]+|-inf)", err)
    loud = [float(t) for t, m in pts if m != "-inf" and float(m) > thresh]
    return loud[-1] if loud else None


def check_video(r, path, man):
    p = probe(path)
    man["video"] = p
    (r.ok if (p["width"], p["height"]) == (1920, 1080) else r.fail)(f"video {p['width']}x{p['height']}")
    (r.ok if abs(p["fps"] - 30) < 0.01 else r.fail)(f"video {p['fps']} fps")
    lu = loudness(path)
    man["video"]["lufs"] = lu
    (r.ok if lu is not None and abs(lu + 16) <= 1 else r.fail)(f"video loudness {lu} LUFS (target -16)")
    se = speech_end(path)
    if se is None:
        r.warn("video: could not find a quiet tail after the last speech")
    else:
        tail = round(p["duration"] - se, 1)
        man["video"]["end_screen_tail"] = tail
        (r.ok if tail >= 12 else r.fail)(f"video end-screen tail {tail} s after the last speech (need 12-15 s)")
    r.ok(f"video length {int(p['duration'] // 60)}:{int(p['duration'] % 60):02d}")
    return p


def check_thumb(r, path, man, key):
    try:
        from PIL import Image
    except ImportError:
        r.warn("Pillow missing: thumbnail checks skipped")
        return
    im = Image.open(path).convert("RGB")
    w, h = im.size
    size = os.path.getsize(path)
    import numpy as np
    small = np.asarray(im.resize((w // 4, h // 4)))
    neg = float((small.max(axis=2) < 48).mean())
    man[key] = {"width": w, "height": h, "bytes": size, "negative_space": round(neg, 3)}
    (r.ok if (w, h) in ((1280, 720), (1920, 1080)) else r.fail)(f"{key} {w}x{h}")
    (r.ok if size < 2_000_000 else r.fail)(f"{key} {size / 1e6:.2f} MB (YouTube limit 2 MB)")
    (r.ok if neg >= 0.35 else r.fail)(f"{key} negative space {neg:.0%} (need >= 35%)")


def check_cover(r, path, man):
    from PIL import Image
    import numpy as np
    im = Image.open(path).convert("RGB")
    w, h = im.size
    size = os.path.getsize(path)
    small = np.asarray(im.resize((w // 4, h // 4)))
    neg = float((small.max(axis=2) < 48).mean())
    man["short_cover"] = {"width": w, "height": h, "bytes": size, "negative_space": round(neg, 3)}
    (r.ok if (w, h) == (1080, 1920) else r.fail)(f"short cover {w}x{h}")
    (r.ok if size < 2_000_000 else r.fail)(f"short cover {size / 1e6:.2f} MB (limit 2 MB)")
    (r.ok if neg >= 0.35 else r.fail)(f"short cover negative space {neg:.0%} (need >= 35%)")


def check_short(r, path, man, lo, hi):
    p = probe(path)
    man["short"] = p
    (r.ok if (p["width"], p["height"]) == (1080, 1920) else r.fail)(f"short {p['width']}x{p['height']}")
    (r.ok if abs(p["fps"] - 30) < 0.01 else r.fail)(f"short {p['fps']} fps")
    (r.ok if lo <= p["duration"] <= hi else r.fail)(f"short length {p['duration']} s (range {lo}-{hi} s)")
    lu = loudness(path)
    man["short"]["lufs"] = lu
    (r.ok if lu is not None and abs(lu + 16) <= 1 else r.fail)(f"short loudness {lu} LUFS (target -16)")


def srt_times(path):
    t = open(path, encoding="utf-8").read()
    ts = re.findall(r"(\d\d):(\d\d):(\d\d),(\d{3}) --> (\d\d):(\d\d):(\d\d),(\d{3})", t)
    conv = lambda h, m, s, ms: int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    return [(conv(*x[:4]), conv(*x[4:])) for x in ts]


def check_srt(r, path, man, key, duration):
    cues = srt_times(path)
    man[key] = {"cues": len(cues), "last_end": cues[-1][1] if cues else None}
    if not cues:
        r.fail(f"{key}: no cues")
        return
    ordered = all(a <= b and (i == 0 or cues[i - 1][0] <= a) for i, (a, b) in enumerate(cues))
    (r.ok if ordered else r.fail)(f"{key}: {len(cues)} cues in order")
    (r.ok if duration is None or cues[-1][1] <= duration + 0.5 else r.fail)(
        f"{key}: last cue ends {cues[-1][1]:.1f} s (video {duration} s)")


def check_titles(r, path, man):
    t = open(path, encoding="utf-8").read()
    t_clean = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    opts = re.findall(r"^\s*(\d)\.\s+(.+)$", t_clean.split("## Thumbnail hook")[0], flags=re.M)
    man["titles"] = [o[1] for o in opts]
    (r.ok if 3 <= len(opts) <= 4 else r.fail)(f"titles: {len(opts)} options (need 3-4)")
    rec = [o for o in opts if "recommended" in o[1].lower()]
    (r.ok if len(rec) == 1 else r.fail)(f"titles: {len(rec)} marked Recommended (need exactly 1)")
    for _, o in opts:
        title = re.sub(r"\*\*\(Recommended\)\*\*|\(Recommended\)", "", o).strip(" *")
        (r.ok if len(title) < 100 else r.fail)(f"title {len(title)} chars: {title}")
    for h in ("## Thumbnail hook", "## Why they pair"):
        (r.ok if h in t_clean else r.fail)(f"titles: section '{h[3:]}'")


def check_youtube(r, path, man, duration):
    t = open(path, encoding="utf-8").read()
    for h in ("## Description", "## Chapters", "## Tags", "## Settings", "## Pinned comment", "## Short"):
        (r.ok if re.search("^" + re.escape(h), t, flags=re.M) else r.fail)(f"youtube: section '{h[3:]}'")
    m = re.search(r"^## Description.*?\n---\n(.*?)\n---", t, flags=re.S | re.M)
    if not m:
        r.fail("youtube: no description block between --- lines")
    else:
        d = m.group(1)
        man["description_chars"] = len(d)
        (r.ok if len(d) < 5000 else r.fail)(f"youtube: description {len(d)} characters (< 5,000)")
        (r.ok if re.search(r"^Credits:", d, flags=re.M) else r.fail)("youtube: description has a Credits: line")
        (r.ok if CHANNEL_LINE in d else r.fail)("youtube: description has the channel line")
    ch = re.search(r"^## Chapters.*?\n(.*?)(?=^## )", t, flags=re.S | re.M)
    times = []
    if ch:
        for mm, ss in re.findall(r"^(\d+):(\d\d)\s+\S", ch.group(1), flags=re.M):
            times.append(int(mm) * 60 + int(ss))
    man["chapters"] = times
    good = (len(times) >= 3 and times[0] == 0 and all(b - a >= 10 for a, b in zip(times, times[1:]))
            and (duration is None or times[-1] < duration))
    (r.ok if good else r.fail)(f"youtube: {len(times)} chapters from 0:00, >= 10 s apart, inside the video")
    tg = re.search(r"^## Tags.*?\n\s*\n?(.+?)\n", t, flags=re.S | re.M)
    if tg:
        n = len(tg.group(1).strip())
        (r.ok if n < 500 else r.fail)(f"youtube: tags {n} characters (< 500)")
    else:
        r.fail("youtube: no tags line")


def check_toy(r, path, man):
    t = open(path, encoding="utf-8").read()
    ext = re.findall(r"<script[^>]+src=|<link[^>]+href=[\"']https?:|@import|url\([\"']?https?:|<img[^>]+src=[\"']https?:",
                     t, flags=re.I)
    man["toy"] = {"path": path, "bytes": len(t.encode())}
    (r.ok if not ext else r.fail)(f"toy: self-contained ({len(ext)} external resources)")
    (r.ok if "<meta name=\"viewport\"" in t else r.warn)("toy: has a mobile viewport")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("idea")
    ap.add_argument("--video", required=True)
    ap.add_argument("--thumb", required=True)
    ap.add_argument("--thumb-b")
    ap.add_argument("--short", required=True)
    ap.add_argument("--short-cover")
    ap.add_argument("--captions")
    ap.add_argument("--short-captions")
    ap.add_argument("--toy")
    ap.add_argument("--titles")
    ap.add_argument("--youtube")
    ap.add_argument("--short-range", default="15,60")
    ap.add_argument("--out")
    a = ap.parse_args()
    idea = a.idea
    titles = a.titles or f"episodes/{idea}_titles.md"
    youtube = a.youtube or f"episodes/{idea}_youtube.md"
    out = a.out or f"out/{idea}_release"
    lo, hi = (float(x) for x in a.short_range.split(","))
    r, man = Report(), {"idea": idea}

    vid = check_video(r, a.video, man)
    check_thumb(r, a.thumb, man, "thumb")
    if a.thumb_b:
        check_thumb(r, a.thumb_b, man, "thumb_b")
    check_short(r, a.short, man, lo, hi)
    if a.short_cover:
        check_cover(r, a.short_cover, man)
    if a.captions:
        check_srt(r, a.captions, man, "captions", vid["duration"])
    else:
        r.warn("no captions given (scripts/make_captions.py)")
    if a.short_captions:
        check_srt(r, a.short_captions, man, "short_captions", man["short"]["duration"])
    for path, fn in ((titles, check_titles), (youtube, check_youtube)):
        if os.path.exists(path):
            fn(r, path, man) if fn is check_titles else fn(r, path, man, vid["duration"])
        else:
            r.fail(f"missing {path} (template in templates/)")
    if a.toy:
        check_toy(r, a.toy, man)

    os.makedirs(out, exist_ok=True)
    files = [f for f in (a.video, a.thumb, a.thumb_b, a.short, a.short_cover, a.captions, a.short_captions, titles, youtube, a.toy)
             if f and os.path.exists(f)]
    copied = []
    for f in files:
        dst = os.path.join(out, os.path.basename(f) if not f.endswith("index.html") else f"{idea}_toy.html")
        shutil.copy2(f, dst)
        copied.append(dst)
    man["files"] = copied
    man["result"] = {"fails": r.fails, "warnings": r.warns, "passed": len(r.oks)}
    with open(os.path.join(out, "manifest.json"), "w") as fh:
        json.dump(man, fh, indent=2)
    media = [f for f in (a.video, a.thumb, a.thumb_b, a.short, a.short_cover, a.captions, a.short_captions) if f]
    print(f"\npackaged {len(copied)} files in {out}/ (manifest.json)")
    print("store:  scripts/store_video.sh " + f"{idea}-<YYYYMMDD> " + " ".join(media))
    print(f"result: {len(r.oks)} ok, {len(r.warns)} warning(s), {len(r.fails)} failure(s)")
    sys.exit(1 if r.fails else 0)


if __name__ == "__main__":
    main()
