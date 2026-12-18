#!/usr/bin/env bash
# Normalise a rendered Manim video's narration to YouTube loudness (-16 LUFS) without re-encoding the picture.
# Optional ambient bed: if assets/ambient_bed.mp3 exists in the repo, it is looped under the narration at -26 dB
# (AMBIENT_DB overrides), fading in over 2 s and out over the last 3 s, BEFORE the loudness pass. Without the file
# (or with NO_AMBIENT=1) the video is finished exactly as before.
# Usage: scripts/finish_video.sh RENDERED.mp4 FINAL.mp4
set -euo pipefail
IN="$1"
OUT="$2"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BED="$ROOT/assets/ambient_bed.mp3"
BED_DB="${AMBIENT_DB:--26}"
LOUD="loudnorm=I=-16:TP=-1.5:LRA=11"

if [[ -f "$BED" && "${NO_AMBIENT:-0}" != "1" ]]; then
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
  FADE_OUT=$(awk -v d="$DUR" 'BEGIN { s = d - 3; if (s < 0) s = 0; printf "%.3f", s }')
  echo "ambient bed: $BED at ${BED_DB} dB, fade in 2 s, fade out from ${FADE_OUT} s" >&2
  ffmpeg -v error -y -i "$IN" -stream_loop -1 -i "$BED" \
    -filter_complex "[1:a]aresample=48000,volume=${BED_DB}dB,atrim=0:${DUR},afade=t=in:st=0:d=2,afade=t=out:st=${FADE_OUT}:d=3[bed];[0:a]aresample=48000[vo];[vo][bed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,${LOUD}[a]" \
    -map 0:v -map "[a]" -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -i "$IN" -c:v copy -af "$LOUD" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
