#!/usr/bin/env bash
# Export the branding kit for YouTube Studio / Canva: PNG and PDF, with the safe-zone guides stripped from banners.
# Usage: bash kit/branding/export_branding.sh [palette]     palette: obsidian_amber (default) | slate_cyan |
#        paper_vermilion | video_black | black_vermilion | all.   Output: kit/branding/export/<palette>/  (git-ignored; re-run any time)
# Needs rsvg-convert (librsvg: apt install librsvg2-bin / brew install librsvg) and python3.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
pal="${1:-obsidian_amber}"
[ "$pal" = all ] && set -- obsidian_amber slate_cyan paper_vermilion video_black black_vermilion || set -- "$pal"
for p in "$@"; do
  src="$here/palettes/$p"; out="$here/export/$p"
  [ -d "$src" ] || { echo "no palette $p"; exit 1; }
  mkdir -p "$out"
  for f in "$src"/*.svg; do
    n="$(basename "$f" .svg)"
    # strip the guides layer (<g id="safe-zones"> ... </g>) into a clean copy
    python3 - "$f" "$out/$n.clean.svg" <<'PY'
import re, sys
s = open(sys.argv[1], encoding="utf-8").read()
s = re.sub(r'\s*<!-- GUIDES ONLY.*?-->', '', s, flags=re.S)
s = re.sub(r'\s*<g id="safe-zones".*?\n  </g>', '', s, flags=re.S)
open(sys.argv[2], "w", encoding="utf-8").write(s)
PY
    case "$n" in
      icon_*)
        rsvg-convert -w 800 -h 800 "$out/$n.clean.svg" -o "$out/${n}_800.png"      # YouTube profile picture
        rsvg-convert -w 1024 -h 1024 "$out/$n.clean.svg" -o "$out/${n}_1024.png"   # Canva / social
        rsvg-convert -f pdf "$out/$n.clean.svg" -o "$out/$n.pdf" ;;
      banner_*)
        rsvg-convert -w 2560 -h 1440 "$out/$n.clean.svg" -o "$out/${n}_2560x1440.png"   # YouTube banner
        rsvg-convert -f pdf "$out/$n.clean.svg" -o "$out/$n.pdf" ;;
    esac
    echo "exported $p/$n"
  done
done
