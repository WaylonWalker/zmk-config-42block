#!/usr/bin/env bash
set -euo pipefail

CAD_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
EXPECTED_VERSION="$(<"$CAD_ROOT/SCULTA_VERSION")"

if [[ -n "${SCULTA_BIN:-}" ]]; then
  runner="$SCULTA_BIN"
elif command -v sculta >/dev/null 2>&1; then
  runner="$(command -v sculta)"
else
  printf 'error: Sculta %s is required. See cad/README.md for the pinned install command.\n' "$EXPECTED_VERSION" >&2
  exit 127
fi

if ! version_output="$("$runner" --version 2>&1)"; then
  printf 'error: cannot run Sculta at %s\n' "$runner" >&2
  exit 127
fi

case "$version_output" in
  "sculta $EXPECTED_VERSION"|"sculta $EXPECTED_VERSION "*) printf '%s\n' "$version_output" ;;
  *)
    printf 'error: expected Sculta %s, found: %s\n' "$EXPECTED_VERSION" "$version_output" >&2
    exit 2
    ;;
esac
