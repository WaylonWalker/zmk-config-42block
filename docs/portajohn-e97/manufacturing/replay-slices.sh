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
mkdir -p "$WORK/models" "$WORK/profiles"

gh run download 52038115222 -R WaylonWalker/zmk-config-42block -n gallery-joined42 -D "$WORK/models"
(
  cd "$WORK/models"
  sha256sum -c "$ROOT/model-sha256.txt"
)

PROFILE_ROOT="${BAMBU_PROFILE_ROOT:-/opt/bambustudio-bin/resources/profiles/BBL}"
python3 "$ROOT/resolve_profiles.py" "$PROFILE_ROOT" "$WORK/profiles" \
  "$ROOT/profiles/a1-04-nozzle.json" \
  "$ROOT/profiles/a1-020-standard.json" \
  "$ROOT/profiles/pla-basic-a1-installed.json"
cmp "$WORK/profiles/a1-04-nozzle.json" "$ROOT/profiles/a1-04-nozzle-resolved.json"
cmp "$WORK/profiles/a1-020-standard.json" "$ROOT/profiles/a1-020-standard-resolved.json"
cmp "$WORK/profiles/pla-basic-a1-installed.json" "$ROOT/profiles/pla-basic-a1-resolved.json"

BAMBU_DATADIR="${BAMBU_DATADIR:-$HOME/.config/BambuStudio}"
SETTINGS="$WORK/profiles/a1-04-nozzle.json;$WORK/profiles/a1-020-standard.json"
FILAMENT="$WORK/profiles/pla-basic-a1-installed.json"
cd "$WORK"
for pair in \
  "right:right-full-lower.stl" \
  "left:left-full-lower.stl" \
  "center:center-full-lower.stl" \
  "power-holder:power-holder-installed.stl" \
  "power-grip:power-grip-installed.stl"; do
  name="${pair%%:*}"
  model="${pair#*:}"
  bambu-studio --datadir "$BAMBU_DATADIR" --load-settings "$SETTINGS" \
    --load-filaments "$FILAMENT" --slice 0 \
    --export-settings "$OUT/$name-effective-settings.json" \
    --export-3mf "$OUT/$name.3mf" "$WORK/models/$model" \
    >"$OUT/$name-cli.log" 2>&1
  unzip -t "$OUT/$name.3mf" >"$OUT/$name-unzip-check.log"
done
python3 "$ROOT/validate_slices.py" "$OUT"
