#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: $0 OUTPUT_DIR" >&2
  exit 2
fi
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "$1"
OUT="$(cd "$1" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/models"
gh run download 52038115222 -R WaylonWalker/zmk-config-42block -n gallery-joined42 -D "$WORK/models"
(
  cd "$WORK/models"
  sha256sum -c "$ROOT/model-sha256.txt"
)
cd "$WORK"
BAMBU_DATADIR="${BAMBU_DATADIR:-$HOME/.config/BambuStudio}"
SETTINGS="$ROOT/profiles/a1-04-nozzle.json;$ROOT/profiles/a1-020-standard.json"
FILAMENT="$ROOT/profiles/pla-basic-a1-density-override.json"
for pair in \
  "right:right-full-lower.stl" \
  "left:left-full-lower.stl" \
  "power-holder:power-holder-installed.stl" \
  "power-grip:power-grip-installed.stl"; do
  name="${pair%%:*}"
  model="${pair#*:}"
  bambu-studio --datadir "$BAMBU_DATADIR" --load-settings "$SETTINGS" \
    --load-filaments "$FILAMENT" --slice 0 --export-3mf "$OUT/$name.3mf" \
    "$WORK/models/$model" >"$OUT/$name-cli.log" 2>&1
  unzip -t "$OUT/$name.3mf" >"$OUT/$name-unzip-check.log"
done
if bambu-studio --datadir "$BAMBU_DATADIR" --load-settings "$SETTINGS" \
    --load-filaments "$FILAMENT" --slice 0 --export-3mf "$OUT/center.3mf" \
    "$WORK/models/center-full-lower.stl" >"$OUT/center-cli.log" 2>&1; then
  echo "center slice succeeded; review its placement and slice metadata" >&2
else
  echo "center slice remains blocked; see $OUT/center-cli.log" >&2
fi
