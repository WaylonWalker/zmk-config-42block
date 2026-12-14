#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
REPO_ROOT="$(cd "$(pwd)/../../.." && pwd)"
size=${SCULTA_RENDER_SIZE:-2048}; view=${SCULTA_RENDER_VIEW:-quad}
if [[ -n ${SCULTA_BIN:-} ]]; then runner=("$SCULTA_BIN"); else runner=(sculta); fi
mkdir -p out
run(){ local name=$1 source=$2; "${runner[@]}" eval --strict --scene --unit mm --size "$size" --view "$view" --out "out/$name.glb" --render "out/$name.png" "$source" 2>&1 | tee "out/$name.log" >&2; }
run_check(){ local name=$1 source=$2; mkdir -p out/thumb-first; "${runner[@]}" eval --strict --unit mm "$source" 2>&1 | tee "out/thumb-first/$name.log" >&2; }
source=native/porta-right-seats.sculta
usage(){
 cat <<'EOF'
Usage: ./build.sh [mode]

Build or audit the experimental right housing. With no mode, render the bridged
housing at the configured render size.

Modes:
  all        Render the bridged housing (same as the default mode).
  blank      Render the right housing blank without switch seats.
  layout     Audit the 42-key firmware, terminal, cap, and net data.
  first-two  Strictly evaluate the first two thumb seat cuts.
  stages     Strictly evaluate all 21 seat cuts and audit their stage logs.
  mesh       Export the bridged STL and audit watertightness and connectivity.
  deck       Render the unverified 10 mm lower-deck fallback.
  help       Show this help.

Environment:
  SCULTA_BIN          Use this Sculta executable.
  SCULTA_RENDER_SIZE  Render size in pixels (default: 2048).
  SCULTA_RENDER_VIEW  Sculta view (default: quad).
EOF
}
case "${1:-all}" in
 -h|--help|help) usage ;;
 layout) python3 "$REPO_ROOT/cad/scripts/audit-layout-integrity.py" ;;
 blank|all|deck|first-two|stages|mesh)
  "$REPO_ROOT/cad/scripts/check-sculta.sh" >/dev/null
  case "${1:-all}" in
   blank) run right-blank native/porta-right-blank.sculta ;;
   all) run right-seats-bridged "$source" ;;
   deck) run right-deck native/porta-right-deck.sculta ;;
   mesh)
    "${runner[@]}" eval --strict --scene --unit mm --out generated/right-seats-bridged.stl "$source" 2>&1 | tee out/right-seats-bridged-mesh.log >&2
    if ! python3 -c 'import trimesh' >/dev/null 2>&1; then
     printf 'error: install CAD audit dependencies with python -m pip install -r cad/keyboards/right/requirements-geometry.txt\n' >&2
     exit 127
    fi
    python3 tools/audit-right-mesh.py generated/right-seats-bridged.stl generated/right-seat-mesh-audit-bridged.json ;;
   stages|first-two)
    mkdir -p out/thumb-first
    i=0
    while IFS=: read -r ln _; do
     i=$((i+1)); name="right-seat-stage-$i"; stage_source="out/thumb-first/$name.sculta"; head -n "$ln" "$source" > "$stage_source"; run_check "$name" "$stage_source"
     if [[ ${1:-stages} == first-two && $i == 2 ]]; then break; fi
    done < <(grep -n '^right_body = right_body | cut(_seat_' "$source")
    if [[ ${1:-stages} == stages ]]; then
     "${runner[@]}" eval --strict --unit mm native/porta-right-blank.sculta 2>&1 | tee out/thumb-first/right-blank.log >&2
     python3 tools/audit-right-seats.py
    fi ;;
  esac
  ;;
 *) usage >&2; exit 2;;
esac
