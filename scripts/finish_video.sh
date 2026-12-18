#!/usr/bin/env bash
# Finish a rendered Manim video: optional looped music bed under the narration, then YouTube loudness (-16 LUFS).
# The picture is always stream-copied (-c:v copy), so swapping the track or its volume remuxes in seconds and never
# needs a Manim re-render.
#
# Usage: scripts/finish_video.sh [--music <name|path|none>] [--music-db <dB>] RENDERED.mp4 FINAL.mp4
#   --music     a track in assets/music/ by name, without .mp3 (default: "default"), a path to an audio file,
#               or "none" for narration only. A track that doesn't exist is skipped with a warning.
#   --music-db  gain applied to the bed before mixing (default: -26). The bed is looped to the video's length,
#               fades in over 2 s and out over the last 3 s, and sits under the narration; then the whole mix is
#               normalised to -16 LUFS.
# Examples:
#   scripts/finish_video.sh raw.mp4 out/I074.mp4                                   # default track at -26 dB
#   scripts/finish_video.sh --music porches_and_universes --music-db -30 raw.mp4 out/I074.mp4
#   scripts/finish_video.sh --music none raw.mp4 out/I074.mp4                      # no music
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MUSIC="default"
MUSIC_DB="-26"
POS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --music) MUSIC="${2:?--music needs a value}"; shift 2 ;;
    --music=*) MUSIC="${1#*=}"; shift ;;
    --music-db) MUSIC_DB="${2:?--music-db needs a value}"; shift 2 ;;
    --music-db=*) MUSIC_DB="${1#*=}"; shift ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) POS+=("$1"); shift ;;
  esac
done
if [[ ${#POS[@]} -ne 2 ]]; then
  echo "usage: $0 [--music <name|path|none>] [--music-db <dB>] RENDERED.mp4 FINAL.mp4" >&2
  exit 2
fi
IN="${POS[0]}"
OUT="${POS[1]}"
if ! [[ "$MUSIC_DB" =~ ^-?[0-9]+([.][0-9]+)?$ ]]; then
  echo "--music-db must be a number of dB, e.g. -26 (got '$MUSIC_DB')" >&2
  exit 2
fi
LOUD="loudnorm=I=-16:TP=-1.5:LRA=11"

BED=""
MUSIC_LC="$(printf '%s' "$MUSIC" | tr '[:upper:]' '[:lower:]')"
if [[ -n "$MUSIC" && "$MUSIC_LC" != "none" ]]; then
  if [[ -f "$MUSIC" ]]; then
    BED="$MUSIC"
  elif [[ -f "$ROOT/assets/music/$MUSIC.mp3" ]]; then
    BED="$ROOT/assets/music/$MUSIC.mp3"
  elif [[ -f "$ROOT/assets/music/$MUSIC" ]]; then
    BED="$ROOT/assets/music/$MUSIC"
  else
    echo "music: '$MUSIC' not found in assets/music/; finishing without a bed" >&2
  fi
fi

if [[ -n "$BED" ]]; then
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
  FADE_OUT=$(awk -v d="$DUR" 'BEGIN { s = d - 3; if (s < 0) s = 0; printf "%.3f", s }')
  echo "music: $(basename "$BED") at ${MUSIC_DB} dB, looped, fade in 2 s, fade out from ${FADE_OUT} s" >&2
  ffmpeg -v error -y -i "$IN" -stream_loop -1 -i "$BED" \
    -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=${MUSIC_DB}dB,atrim=0:${DUR},asetpts=N/SR/TB,afade=t=in:st=0:d=2,afade=t=out:st=${FADE_OUT}:d=3[bed];[0:a]aresample=48000,aformat=channel_layouts=stereo[vo];[vo][bed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,${LOUD}[a]" \
    -map 0:v -map "[a]" -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  echo "music: none" >&2
  ffmpeg -v error -y -i "$IN" -map 0:v -map 0:a -c:v copy -af "$LOUD" -ar 48000 -c:a aac -b:a 192k \
    -movflags +faststart "$OUT"
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
