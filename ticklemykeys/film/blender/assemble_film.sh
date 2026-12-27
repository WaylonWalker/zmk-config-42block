#!/usr/bin/env bash
set -euo pipefail

ROOT=/home/waylon/ticklemykeys/film
FONT="$ROOT/assets/fonts/Jost-Regular.ttf"
OUT="$ROOT/renders/cuts"
mkdir -p "$OUT" "$ROOT/renders/16x9/end" "$ROOT/renders/9x16/end"

# Hold the locked hero still for 4 seconds.
ffmpeg -y -loop 1 -i "$ROOT/renders/16x9/end-hero.png" -t 4 -r 24 -pix_fmt rgb24 \
  "$ROOT/renders/16x9/end/end_%04d.png"
ffmpeg -y -loop 1 -i "$ROOT/renders/9x16/end-hero.png" -t 4 -r 24 -pix_fmt rgb24 \
  "$ROOT/renders/9x16/end/end_%04d.png"

assemble() {
  local aspect="$1" w="$2" h="$3"
  local list="$ROOT/renders/${aspect}/concat.txt"
  local silent="$OUT/porta-john-42-${aspect}-silent.mp4"
  local final="$OUT/porta-john-42-${aspect}.mp4"

  : > "$list"
  if [[ "$aspect" == "16x9" ]]; then
    for f in "$ROOT/renders/proof/frames"/proof_*.png; do
      printf "file '%s'\n" "$f" >> "$list"
    done
  else
    for f in "$ROOT/renders/9x16/proof"/proof_*.png; do
      printf "file '%s'\n" "$f" >> "$list"
    done
  fi
  for f in "$ROOT/renders/${aspect}/arc"/arc_*.png; do
    printf "file '%s'\n" "$f" >> "$list"
  done
  for f in "$ROOT/renders/${aspect}/explode"/explode_*.png; do
    printf "file '%s'\n" "$f" >> "$list"
  done
  for f in "$ROOT/renders/${aspect}/end"/end_*.png; do
    printf "file '%s'\n" "$f" >> "$list"
  done

  ffmpeg -y -r 24 -f concat -safe 0 -i "$list" -c:v libx264 -pix_fmt yuv420p -crf 16 \
    -movflags +faststart "$silent"

  # Titles only on the last 4 seconds. Exact Jost overlay.
  local y1 y2 y3 size1 size2 size3
  if [[ "$aspect" == "16x9" ]]; then
    y1=42; y2=98; y3=146; size1=52; size2=38; size3=28
  else
    y1=88; y2=156; y3=214; size1=56; size2=40; size3=30
  fi

  ffmpeg -y -i "$silent" -vf "\
drawtext=fontfile=${FONT}:text='Tickle My Keys':fontsize=${size1}:fontcolor=0xE8E0D2:x=(w-text_w)/2:y=${y1}:enable='gte(t,11)',\
drawtext=fontfile=${FONT}:text='Porta John':fontsize=${size2}:fontcolor=0xD4A017:x=(w-text_w)/2:y=${y2}:enable='gte(t,11)',\
drawtext=fontfile=${FONT}:text='In development':fontsize=${size3}:fontcolor=0xC8C0B4:x=(w-text_w)/2:y=${y3}:enable='gte(t,11)'" \
    -c:v libx264 -pix_fmt yuv420p -crf 16 -an -movflags +faststart "$final"

  ffprobe -v error -show_entries format=duration -show_entries stream=width,height,nb_frames \
    -of default=nw=1 "$final"
}

assemble 16x9 1280 720
assemble 9x16 720 1280
echo "CUTS_DONE"
