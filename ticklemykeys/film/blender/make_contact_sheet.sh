#!/usr/bin/env bash
set -euo pipefail

ROOT=/home/waylon/ticklemykeys/film
FONT="$ROOT/assets/fonts/Jost-Regular.ttf"
QA="$ROOT/renders/qa"
OUT="$QA/contact-sheet.png"
TMP="$QA/sheet-tmp"
mkdir -p "$TMP"

label() {
  local src="$1" text="$2" dest="$3" h="$4"
  magick "$src" -resize "x${h}" \
    -background '#1A1917' -gravity south -splice 0x36 \
    -font "$FONT" -fill '#E8E0D2' -pointsize 16 -annotate +0+8 "$text" \
    "$dest"
}

# Source stills from the live gallery recheck.
label "$ROOT/source/live-gallery/iso.png" "Source iso" "$TMP/src-iso.png" 320
label "$ROOT/source/live-gallery/top.png" "Source top" "$TMP/src-top.png" 320
label "$ROOT/source/live-gallery/bottom.png" "Source underside" "$TMP/src-bot.png" 320

# 16:9 film frames.
label "$ROOT/renders/qa/cut16-00.png" "16:9  0.5s  edge" "$TMP/c16-00.png" 240
label "$ROOT/renders/16x9/arc/arc_0001.png" "16:9  arc start" "$TMP/c16-arc0.png" 240
label "$ROOT/renders/16x9/arc/arc_0096.png" "16:9  arc end" "$TMP/c16-arc1.png" 240
label "$ROOT/renders/qa/cut16-08.png" "16:9  8.5s  explode" "$TMP/c16-08.png" 240
label "$ROOT/renders/qa/cut16-13.png" "16:9  13s  hero" "$TMP/c16-13.png" 240

# 9:16 film frames.
label "$ROOT/renders/qa/cut9-00.png" "9:16  0.5s  edge" "$TMP/c9-00.png" 360
label "$ROOT/renders/9x16/arc/arc_0001.png" "9:16  arc start" "$TMP/c9-arc0.png" 360
label "$ROOT/renders/9x16/arc/arc_0096.png" "9:16  arc end" "$TMP/c9-arc1.png" 360
label "$ROOT/renders/qa/cut9-08.png" "9:16  8.5s  explode" "$TMP/c9-08.png" 360
label "$ROOT/renders/qa/cut9-13.png" "9:16  13s  hero" "$TMP/c9-13.png" 360

# Underside lookdev, not used in the cut.
label "$ROOT/renders/lookdev/underside-still-3.png" "Underside lookdev" "$TMP/under.png" 280

row() {
  magick "$@" +append -background '#1A1917' -gravity center "$1.row.png"
}

magick "$TMP/src-iso.png" "$TMP/src-top.png" "$TMP/src-bot.png" +append -background '#1A1917' "$TMP/row-src.png"
magick "$TMP/c16-00.png" "$TMP/c16-arc0.png" "$TMP/c16-arc1.png" "$TMP/c16-08.png" "$TMP/c16-13.png" +append -background '#1A1917' "$TMP/row-16.png"
magick "$TMP/c9-00.png" "$TMP/c9-arc0.png" "$TMP/c9-arc1.png" "$TMP/c9-08.png" "$TMP/c9-13.png" +append -background '#1A1917' "$TMP/row-9.png"
magick "$TMP/src-bot.png" "$TMP/under.png" +append -background '#1A1917' "$TMP/row-under.png"

header() {
  local text="$1" dest="$2" w="$3"
  magick -size "${w}x48" xc:'#1A1917' -font "$FONT" -fill '#D4A017' -pointsize 22 \
    -gravity west -annotate +16+0 "$text" "$dest"
}

W=$(magick identify -format '%w' "$TMP/row-16.png")
header "Porta John 42  ·  QA contact sheet  ·  CAD stills vs film frames" "$TMP/title.png" "$W"
header "Source of truth  ·  live gallery stills" "$TMP/h-src.png" "$W"
header "16:9 cut" "$TMP/h-16.png" "$W"
header "9:16 cut" "$TMP/h-9.png" "$W"
header "Underside check  ·  lookdev only, not in the cut" "$TMP/h-under.png" "$W"

magick "$TMP/title.png" \
  "$TMP/h-src.png" "$TMP/row-src.png" \
  "$TMP/h-16.png" "$TMP/row-16.png" \
  "$TMP/h-9.png" "$TMP/row-9.png" \
  "$TMP/h-under.png" "$TMP/row-under.png" \
  -background '#1A1917' -gravity west -append \
  -bordercolor '#1A1917' -border 24 \
  "$OUT"

cp "$OUT" "$ROOT/handoff/contact-sheet.png"
identify "$OUT"
echo "CONTACT_SHEET_DONE $OUT"
