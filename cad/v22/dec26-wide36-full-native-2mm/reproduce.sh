#!/bin/sh
set -eu
HERE=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
OUT=$(realpath -m "${1:?new output path required}")
[ ! -e "$OUT" ] || { echo 'output must not exist' >&2; exit 1; }
mkdir -p "$OUT"
export GITHUB_SHA=${GITHUB_SHA:-e8297ce1485d27114a0ea70bbb0aa1aef9f64658}
V=${VALIDATOR:-$HERE/../swarm-validation/validate.py}
PYS=${PYTHON:-python}
"$PYS" "$HERE/family-source/joined_full_ci.py" prepare wide36 --output "$OUT/base"
"$PYS" "$HERE/plate-source/wide36_two_mm_plate.py" --out "$OUT/plates"
"$PYS" "$HERE/plate-source/plate_preflight.py" --fresh-prep "$OUT/base/prepare" --native-plate "$OUT/plates" --family-source "$HERE/family-source" --out "$OUT/plates/actual-stock-key-preflight.json"
for h in left right center; do
  "$PYS" "$HERE/family-source/joined_full_ci.py" "$h" wide36 --output "$OUT/base"
  "$PYS" "$V" stl "$OUT/base/$h/$h.stl" --expected-components 1 > "$OUT/base/$h/independent-raw.json"
  "$PYS" "$V" step "$OUT/base/$h/$h.step" --expected-solids 1 > "$OUT/base/$h/independent-step.json"
  "$PYS" "$HERE/plate-source/integrate_wide36_plate_sockets.py" --part "$h" --case-proof "$OUT/base" --plate-proof "$OUT/plates" --family-source "$HERE/family-source" --out "$OUT/receiving/$h"
  "$PYS" "$V" stl "$OUT/receiving/$h/$h-plate-sockets.stl" --expected-components 1 > "$OUT/receiving/$h/independent-raw.json"
  "$PYS" "$HERE/plate-source/actual_socket_roof_guard.py" --part "$h" --native-case "$OUT/receiving/$h/$h-plate-sockets.step" --out "$OUT/receiving/$h/actual-positive-wall-roof.json"
  "$PYS" "$HERE/plate-source/socket_conservation.py" --part "$h" --base "$OUT/base/$h/$h.step" --modified "$OUT/receiving/$h/$h-plate-sockets.step" --out "$OUT/receiving/$h/socket-conservation-exact.json"
  "$PYS" "$HERE/fdm_layer_screen.py" "$OUT/receiving/$h/$h-plate-sockets.stl" --out "$OUT/receiving/$h/fdm-layer-screen.json"
  "$PYS" "$HERE/native_fdm_feature_audit.py" "$OUT/base/$h/$h.step" --out "$OUT/base/$h/native-fdm-features.json"
done
