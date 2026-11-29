#!/usr/bin/env bash
# Gera ícones e logos a partir dos SVG (precisa de rsvg-convert e ImageMagick)
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; O="${1:-brand-out}"
mkdir -p "$O/res" "$O/flutter/assets" "$O/flutter/windows/runner/resources"
cd "$B"
rsvg-convert -w 512 -h 512 icon.svg -o icon.png
rsvg-convert -w 600 -h 120 logo.svg -o logo.png
rsvg-convert -w 600 -h 120 logo_dark.svg -o logo_dark.png
convert icon.png -define icon:auto-resize=256,128,64,48,32,16 icon.ico
cd - >/dev/null
for f in res/icon.ico res/tray-icon.ico flutter/windows/runner/resources/app_icon.ico; do cp "$B/icon.ico" "$O/$f"; done
cp "$B/icon.png" "$O/res/icon.png"
for s in 32 64 128; do convert "$B/icon.png" -resize ${s}x${s} "$O/res/${s}x${s}.png"; done
convert "$B/icon.png" -resize 256x256 "$O/flutter/assets/icon.png"
cp "$B/icon.svg" "$O/flutter/assets/icon.svg"; cp "$B/icon.svg" "$O/res/scalable.svg"
cp "$B/logo.png" "$O/flutter/assets/logo.png"; cp "$B/logo.png" "$O/flutter/assets/logo_light.png"
cp "$B/logo_dark.png" "$O/flutter/assets/logo_dark.png"
find "$O" -type f
