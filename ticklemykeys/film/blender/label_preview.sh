#!/usr/bin/env bash
# 2D engineering-preview label. Geometry stays in the Blender stills.
set -euo pipefail

ROOT=/home/waylon/ticklemykeys/film
FONT="$ROOT/assets/fonts/Jost-Regular.ttf"
SRC_DIR="${1:?source dir}"
OUT_DIR="${2:?output dir}"
mkdir -p "$OUT_DIR"

shopt -s nullglob
for src in "$SRC_DIR"/*.png; do
  name=$(basename "$src")
  w=$(magick identify -format '%w' "$src")
  size=22
  if (( w >= 1800 )); then
    size=28
  elif (( w <= 1280 )); then
    size=20
  fi
  magick "$src" \
    -font "$FONT" -fill '#E8E0D2' -pointsize "$size" \
    -gravity southwest -annotate +28+22 'Engineering preview' \
    "$OUT_DIR/$name"
done

echo "LABELED $OUT_DIR"
