#!/usr/bin/env bash
# Finish a rendered Manim video: optional looped music bed under the narration, then YouTube loudness (-16 LUFS).
# The picture is always stream-copied (-c:v copy), so swapping the track or its level remuxes in seconds and never
# needs a Manim re-render.
#
# Usage: scripts/finish_video.sh [--music <name|path|none>] [--music-lufs <LUFS>] RENDERED.mp4 FINAL.mp4
#   --music       a track in assets/music/ by name, without .mp3 (default: "default"), a path to an audio file,
#                 or "none" for narration only. A track that doesn't exist is skipped with a warning.
#   --music-lufs  the bed's loudness in the FINISHED video (default: -46, i.e. 30 LU under the -16 LUFS narration).
#                 Lower is quieter (-50), higher is louder (-42). Every track is measured and normalised, so the
#                 same number sounds the same whichever track is used.
# The bed is looped to the video's length, levelled, faded in over 2 s and out over the last 3 s, and mixed under the
# narration; then the whole mix is normalised to -16 LUFS.
# Examples:
#   scripts/finish_video.sh raw.mp4 out/I074.mp4                                     # default track at -46 LUFS
#   scripts/finish_video.sh --music porches_and_universes --music-lufs -50 raw.mp4 out/I074.mp4
#   scripts/finish_video.sh --music none raw.mp4 out/I074.mp4                        # no music
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET=-16                     # final programme loudness (YouTube)
MUSIC="default"
MUSIC_LUFS="-46"
POS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --music) MUSIC="${2:?--music needs a value}"; shift 2 ;;
    --music=*) MUSIC="${1#*=}"; shift ;;
    --music-lufs) MUSIC_LUFS="${2:?--music-lufs needs a value}"; shift 2 ;;
    --music-lufs=*) MUSIC_LUFS="${1#*=}"; shift ;;
    --music-db|--music-db=*)
      echo "--music-db was replaced by --music-lufs (the bed's loudness in the finished video, default -46)" >&2
      exit 2 ;;
    -h|--help) sed -n '2,18p' "$0"; exit 0 ;;
    *) POS+=("$1"); shift ;;
  esac
done
if [[ ${#POS[@]} -ne 2 ]]; then
  echo "usage: $0 [--music <name|path|none>] [--music-lufs <LUFS>] RENDERED.mp4 FINAL.mp4" >&2
  exit 2
fi
IN="${POS[0]}"
OUT="${POS[1]}"
if ! [[ "$MUSIC_LUFS" =~ ^-[0-9]+([.][0-9]+)?$ ]]; then
  echo "--music-lufs must be a negative loudness, e.g. -46 (got '$MUSIC_LUFS')" >&2
  exit 2
fi
LOUD="loudnorm=I=${TARGET}:TP=-1.5:LRA=11"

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

# Integrated loudness (LUFS) of an input's audio, measured with EBU R128.
lufs() {
  ffmpeg -hide_banner -nostats -i "$1" -map 0:a:0 -af ebur128 -f null - 2>&1 \
    | awk '/Integrated loudness:/ { f = 1 } f && /I:/ { print $2; exit }'
}

if [[ -n "$BED" ]]; then
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
  FADE_OUT=$(awk -v d="$DUR" 'BEGIN { s = d - 3; if (s < 0) s = 0; printf "%.3f", s }')
  VO_L=$(lufs "$IN")
  BED_L=$(lufs "$BED")
  # The final pass lifts or lowers the whole mix so the narration lands at TARGET. Put the bed (MUSIC_LUFS - TARGET)
  # LU under the raw narration now, so it ends up at MUSIC_LUFS in the finished video.
  GAIN=$(awk -v vo="$VO_L" -v bed="$BED_L" -v m="$MUSIC_LUFS" -v t="$TARGET" \
    'BEGIN { printf "%.2f", (vo + (m - t)) - bed }')
  echo "music: $(basename "$BED") (${BED_L} LUFS) -> ${MUSIC_LUFS} LUFS in the finished video" \
       "(narration ${VO_L} LUFS raw; bed gain ${GAIN} dB), looped, fade in 2 s, fade out from ${FADE_OUT} s" >&2
  ffmpeg -v error -y -i "$IN" -stream_loop -1 -i "$BED" \
    -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=${GAIN}dB,atrim=0:${DUR},asetpts=N/SR/TB,afade=t=in:st=0:d=2,afade=t=out:st=${FADE_OUT}:d=3[bed];[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=${DUR}[vo];[vo][bed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,${LOUD}[a]" \
    -map 0:v -map "[a]" -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  echo "music: none" >&2
  ffmpeg -v error -y -i "$IN" -map 0:v -map 0:a -c:v copy -af "$LOUD" -ar 48000 -c:a aac -b:a 192k \
    -movflags +faststart "$OUT"
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
