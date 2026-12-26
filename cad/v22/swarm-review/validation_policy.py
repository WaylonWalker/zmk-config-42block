"""Standalone independent CAD gates, explicit facet-cap handling, and closure.

The only allowed incomplete raw result is the documented independent validator
facet cap on well-formed binary STL for which the existing vector raw screen has
already passed. It is UNVERIFIED, never an independent pass. Other errors and
completed geometric mismatches fail the product.
"""
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys

from review_contract import FACET_LIMIT, expected_geometry, validate_geometry_inventory, Model

VALIDATOR = Path(__file__).resolve().parents[1] / "swarm-validation" / "validate.py"
CAP_ERROR = f"binary STL exceeds the {FACET_LIMIT:,}-facet limit"


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def invoke(*args, timeout=600):
    """Run the independent validator CLI itself, with strict report/exit contract."""
    cmd = [sys.executable, "-B", str(VALIDATOR), *map(str, args)]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return 2, {"passed": False, "error": f"Independent validator timed out after {timeout}s"}
    try:
        report = json.loads(p.stdout)
    except (TypeError, ValueError):
        return 2, {"passed": False, "error": "Independent validator did not emit JSON",
                   "stdout_tail": p.stdout[-1000:], "stderr_tail": p.stderr[-1000:]}
    if p.returncode not in (0, 1, 2) or report.get("passed") is not (p.returncode == 0):
        return 2, {"passed": False, "error": "Independent validator exit/report mismatch",
                   "returncode": p.returncode, "report": report}
    return p.returncode, report


def stl_header(path):
    with path.open("rb") as f:
        raw = f.read(84)
    if len(raw) != 84:
        raise ValueError("Incomplete binary STL header")
    n = struct.unpack_from("<I", raw, 80)[0]
    if n == 0 or path.stat().st_size != 84 + n * 50:
        raise ValueError("Invalid declared binary STL facet count/size")
    return n


def supplemental_pass(report, count, expected_hash=None):
    return ((expected_hash is None or report.get("input_sha256") == expected_hash)
            and report.get("components") == count
            and report.get("signed_volume_mm3", 0) > 0
            and all(report.get(k) == 0 for k in
                    ("duplicate", "degenerate", "boundary", "nonmanifold", "winding_conflicts")))


def audit_model(root, relative, model, supplemental_raw=None, invoke_cli=invoke):
    p = root / relative
    base = {"file": relative, "kind": model.kind, "expected_count": model.count}
    if p.is_symlink() or not p.is_file():
        return base | {"state": "failed", "error": "Expected regular model file missing"}
    before = digest(p)
    base["input_sha256"] = before
    if model.kind == "stl":
        try:
            facets = stl_header(p)
        except ValueError as error:
            return base | {"state": "failed", "error": str(error)}
        base.update(facets=facets, facet_limit=FACET_LIMIT)
        flag = "--expected-components"
    else:
        flag = "--expected-solids"
    rc, report = invoke_cli(model.kind, p, flag, model.count, "--sha256", before)
    report["input"] = relative
    row = base | {"validator_exit": rc, "report": report, "state": "failed"}
    if digest(p) != before:
        row["error"] = "Model changed during independent check"
        return row
    if rc == 0 and report.get("passed") is True and report.get("sha256") == before:
        if model.kind == "step":
            valid = (report.get("original", {}).get("solid_count") == model.count
                     and report.get("roundtrip", {}).get("solid_count") == model.count
                     and report.get("comparison", {}).get("passed") is True)
        else:
            valid = (report.get("expected_components") == model.count
                     and report.get("edge_face_components") == model.count
                     and report.get("component_count_matches") is True)
        if valid:
            row["state"] = "verified"
        else:
            row["error"] = "Independent pass report lacks expected count/roundtrip evidence"
    elif (model.kind == "stl" and rc == 2 and report.get("error") == CAP_ERROR
          and base["facets"] > FACET_LIMIT and supplemental_raw is not None
          and supplemental_pass(supplemental_raw, model.count, before)):
        row.update(state="unverified-facet-limit",
                   limitation="Independent raw topology/vertex-link check exceeded its published facet limit; supplemental vector raw screen passed only.")
    return row


def summary(rows, expected_count=None):
    verified = sorted(k for k, r in rows.items() if r["state"] == "verified")
    unverified = sorted(k for k, r in rows.items() if r["state"] == "unverified-facet-limit")
    failed = sorted(k for k, r in rows.items() if r["state"] not in ("verified", "unverified-facet-limit"))
    expected_count = len(rows) if expected_count is None else expected_count
    incomplete = len(rows) != expected_count or not rows
    return {"schema": 1, "state": "failed" if failed else "incomplete" if incomplete else "partial" if unverified else "verified",
            "passed": not incomplete and not failed and not unverified,
            "expected_checks": expected_count, "completed_checks": len(rows), "verified_checks": len(verified),
            "unverified_checks": len(unverified), "failed_checks": len(failed),
            "verified": verified, "unverified": unverified, "failed": failed,
            "facet_limit": FACET_LIMIT,
            "scope": "Independent STEP roundtrip (count/bounds/volume) and untouched raw binary STL (including vertex links); no global triangle-intersection, exact material/STEP-STL equivalence, physical or print certification."}


def closure(root, inventory):
    rc, report = invoke("closure", root, inventory)
    # Closure intentionally emitted outside the closed package.
    report["input"] = "."
    if rc != 0 or report.get("passed") is not True:
        raise ValueError(f"Independent package closure failed: {report}")
    return report
