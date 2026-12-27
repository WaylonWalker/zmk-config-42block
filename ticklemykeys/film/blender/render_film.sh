#!/usr/bin/env bash
set -euo pipefail

ROOT=/home/waylon/ticklemykeys/film
SRC="$ROOT/source/artifact"
SCRIPT="$ROOT/blender/build_scene.py"
BLEND="$ROOT/blender"
REND="$ROOT/renders"

render_anim() {
  local shot="$1" aspect="$2" outdir="$3" prefix="$4" blend="$5"
  mkdir -p "$outdir"
  blender -b -P "$SCRIPT" -- \
    --source "$SRC" --out "$blend" --shot "$shot" --aspect "$aspect" \
    --res 1280 --samples 48 --anim "$outdir/$prefix"
}

render_still() {
  local shot="$1" aspect="$2" still="$3" blend="$4"
  mkdir -p "$(dirname "$still")"
  blender -b -P "$SCRIPT" -- \
    --source "$SRC" --out "$blend" --shot "$shot" --aspect "$aspect" \
    --res 1280 --samples 96 --still "$still"
}

echo "=== 16:9 arc ==="
render_anim arc 16:9 "$REND/16x9/arc" arc_ "$BLEND/porta-john-42-arc-16x9.blend"

echo "=== 16:9 explode ==="
render_anim explode 16:9 "$REND/16x9/explode" explode_ "$BLEND/porta-john-42-explode-16x9.blend"

echo "=== 16:9 end ==="
render_still end 16:9 "$REND/16x9/end-hero.png" "$BLEND/porta-john-42-end-16x9.blend"

echo "=== 9:16 proof ==="
render_anim proof 9:16 "$REND/9x16/proof" proof_ "$BLEND/porta-john-42-proof-9x16.blend"

echo "=== 9:16 arc ==="
render_anim arc 9:16 "$REND/9x16/arc" arc_ "$BLEND/porta-john-42-arc-9x16.blend"

echo "=== 9:16 explode ==="
render_anim explode 9:16 "$REND/9x16/explode" explode_ "$BLEND/porta-john-42-explode-9x16.blend"

echo "=== 9:16 end ==="
render_still end 9:16 "$REND/9x16/end-hero.png" "$BLEND/porta-john-42-end-9x16.blend"

echo "ALL_RENDERS_DONE"
