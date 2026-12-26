"""Verify exact-run product artifacts, including missing/failed/partial targets.

Only independently verified geometry can supply a gallery update. Partial native
engineering evidence remains downloadable and explicitly unverified; no absent
target is silently counted as a pass.
"""
import argparse
from collections import defaultdict
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys

from review_contract import (TARGETS, FACET_LIMIT, VERIFIED_STATUS, PARTIAL_STATUS,
                             expected_geometry, parse_targets, review_code_identity)
from validation_policy import CAP_ERROR, stl_header, supplemental_pass, summary as independent_summary
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "swarm-validation"))
import closure_check


def sha(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def load(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def verify_independent(folder, manifest, product):
    expected = expected_geometry(product)
    if manifest.get("geometry_inventory") != {k: asdict(v) for k, v in expected.items()}:
        raise ValueError("Manifest geometry inventory differs from intended product contract")
    actual_geometry = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
                       if p.is_file() and p.suffix.lower() in (".stl", ".step")}
    if actual_geometry != set(expected):
        raise ValueError("Delivered geometry differs from intended product contract")
    checks = load(folder / "validation/independent-checks.json")
    recorded = load(folder / "validation/independent-summary.json")
    legacy_rows = load(folder / "validation/raw-mesh-audit.json")
    if set(checks) != set(expected):
        raise ValueError("Independent check inventory incomplete or unexpected")
    for rel, model in expected.items():
        row = checks[rel]
        digest = manifest["sha256"].get(rel)
        if (row.get("file") != rel or row.get("kind") != model.kind
                or row.get("expected_count") != model.count or row.get("input_sha256") != digest):
            raise ValueError(f"Independent report payload/count binding mismatch: {rel}")
        if model.kind == "stl" and not supplemental_pass(legacy_rows.get(rel, {}).get("raw", {}), model.count, digest):
            raise ValueError(f"Supplemental raw screen lacks matching input hash/count: {rel}")
        report = row.get("report", {})
        state = row.get("state")
        if state == "verified":
            if (row.get("validator_exit") != 0 or report.get("passed") is not True
                    or report.get("sha256") != digest):
                raise ValueError(f"False independent pass: {rel}")
            if model.kind == "step":
                if not (report.get("original", {}).get("solid_count") == model.count
                        and report.get("roundtrip", {}).get("solid_count") == model.count
                        and report.get("original", {}).get("passed") is True
                        and report.get("roundtrip", {}).get("passed") is True
                        and report.get("comparison", {}).get("passed") is True):
                    raise ValueError(f"Independent STEP roundtrip/count proof incomplete: {rel}")
            elif not (report.get("expected_components") == model.count
                      and report.get("edge_face_components") == model.count
                      and report.get("component_count_matches") is True):
                raise ValueError(f"Independent raw count proof incomplete: {rel}")
        elif state == "unverified-facet-limit":
            if (model.kind != "stl" or row.get("validator_exit") != 2
                    or report.get("passed") is not False or report.get("error") != CAP_ERROR
                    or row.get("facet_limit") != FACET_LIMIT or row.get("facets", 0) <= FACET_LIMIT
                    or stl_header(folder / rel) != row["facets"]
                    or not supplemental_pass(legacy_rows.get(rel, {}).get("raw", {}), model.count, digest)):
                raise ValueError(f"False facet-limit exemption: {rel}")
        else:
            raise ValueError(f"Failed or incomplete independent check in review artifact: {rel}")
    calculated = independent_summary(checks, len(expected))
    state = calculated["state"]
    status = VERIFIED_STATUS if state == "verified" else PARTIAL_STATUS
    if (state not in ("verified", "partial") or recorded != calculated
            or manifest.get("independent_validation") != calculated
            or manifest.get("validation_state") != state or manifest.get("status") != status):
        raise ValueError("Independent validation summary/status mismatch")
    return calculated


def render_inputs(folder, manifest):
    proof = folder / "validation/producer/native-render-manifest.json"
    paths = manifest.get("render_inputs", [])
    hashes = {name: manifest["sha256"].get(name) for name in paths}
    if not paths and not proof.is_file():
        return hashes
    if len(paths) != len(hashes) or any(digest is None for digest in hashes.values()):
        raise ValueError("Rendered geometry does not match the product checksum manifest")
    by_name = {Path(name).name: digest for name, digest in hashes.items()}
    report = load(proof)
    parts = {part["file"]: part["sha256"] for part in report["input_parts"]}
    if (report["source_revision"] != manifest["source_revision"]
            or report["input_hashes_verified"] is not True
            or len(by_name) != len(paths) or len(parts) != len(report["input_parts"])
            or parts != by_name):
        raise ValueError("Render provenance does not match the exact world STL inputs")
    for name, digest in report["images"].items():
        export_name = "isometric.png" if name == "iso.png" else name
        if manifest["sha256"].get("renders/" + export_name) != digest:
            raise ValueError(f"Render pixels differ from recorded native view: {name}")
    return hashes


def verify(folder, revision, run_id, expected_product):
    # Independently check every regular-file payload, including unexpected or
    # missing files and manifest. No symlinks or duplicate inventory records.
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Review artifact must be a regular directory")
    inventory = folder / "SHA256SUMS"
    package = closure_check.audit(folder, inventory, None)
    if not package["passed"]:
        raise ValueError(f"Independent package closure failed: {package}")
    manifest = load(folder / "manifest.json")
    product = manifest["product"]
    if (product != expected_product or manifest["source_revision"] != revision
            or manifest["run_id"] != run_id or product not in TARGETS
            or folder.name != f"{product}-native-review-{revision[:12]}"):
        raise ValueError(f"Source, scope or artifact identity mismatch: {folder.name}")
    if manifest.get("review_code_sha256") != review_code_identity():
        raise ValueError("Artifact independent review code identity differs from this checkout")
    if manifest.get("source_tracked_dirty") is not False and run_id != "0":
        raise ValueError("Dirty tracked source is not valid for an actual CI-run artifact")
    actual = {p.relative_to(folder).as_posix(): sha(p) for p in folder.rglob("*") if p.is_file()}
    digest_list = actual.pop("SHA256SUMS")
    manifest_sha = actual.pop("manifest.json")
    if actual != manifest["sha256"]:
        raise ValueError(f"Manifest payload mismatch: {folder.name}")
    expected = actual | {"manifest.json": manifest_sha}
    rows = "".join(f"{digest}  {name}\n" for name, digest in sorted(expected.items()))
    if inventory.read_text() != rows:
        raise ValueError(f"Checksum inventory mismatch: {folder.name}")
    independent = verify_independent(folder, manifest, product)
    return manifest, digest_list, package, independent


def api_record(remote, name, revision, run_id):
    candidates = remote.get(name, [])
    if len(candidates) != 1:
        raise ValueError(f"Expected one current run artifact record for {name}; found {len(candidates)}")
    row = candidates[0]
    if row.get("expired") is not False or not isinstance(row.get("id"), int) or row["id"] <= 0:
        raise ValueError(f"Invalid or expired artifact record: {name}")
    run = row.get("workflow_run")
    # API request itself is scoped to exact run ID. If optional workflow_run
    # fields are returned, require exact source and run, never ignore mismatch.
    if run and (str(run["id"]) != run_id or run["head_sha"] != revision):
        raise ValueError(f"Artifact API source mismatch: {name}")
    expires = datetime.fromisoformat(row["expires_at"].replace("Z", "+00:00"))
    if expires <= datetime.now(timezone.utc):
        raise ValueError(f"Artifact expiry already elapsed: {name}")
    return row


def process(incoming, review, gallery, remote_artifacts, docs, expected, revision,
            run_id, repo, product_result, validation_tests_result="unknown", diagnostics=None):
    expected = parse_targets(list(expected))
    review.mkdir(parents=True)
    gallery.mkdir(parents=True)
    run_url = f"https://github.com/{repo}/actions/runs/{run_id}"
    suffix = revision[:12]
    remote = defaultdict(list)
    for record in remote_artifacts:
        remote[record["name"]].append(record)
    results, gallery_rows = {}, {}
    expected_names = {f"{p}-native-review-{suffix}" for p in expected}
    downloaded = {p.name: p for p in incoming.glob(f"*-native-review-{suffix}") if p.is_dir()}
    unexpected = sorted((set(downloaded) | {n for n in remote if n.endswith(f"-native-review-{suffix}")}) - expected_names)
    for product in expected:
        name = f"{product}-native-review-{suffix}"
        diag_name = f"{product}-native-diagnostic-{suffix}"
        folder = downloaded.get(name)
        row = {"source_revision": revision, "run_url": run_url, "requested": True}
        if folder is None:
            if diag_name in remote:
                try:
                    diagnostic = api_record(remote, diag_name, revision, run_id)
                    row.update(state="failed", validation="failed; diagnostic only", physical="pending",
                               reason="No verified product artifact; current-run diagnostic uploaded.",
                               diagnostic_url=f"{run_url}/artifacts/{diagnostic['id']}",
                               diagnostic_expires_at=diagnostic["expires_at"])
                    if diagnostics is not None:
                        source = diagnostics / diag_name
                        if source.is_dir() and not source.is_symlink() and not any(p.is_symlink() for p in source.rglob("*")):
                            shutil.copytree(source, review / "products" / product / "diagnostics")
                except (ValueError, KeyError, OSError) as error:
                    row.update(state="invalid", validation="invalid diagnostic identity", reason=str(error))
            else:
                row.update(state="missing", validation="missing; no pass claim", physical="pending",
                           reason="Requested artifact was not downloaded; no verified geometry result.")
            results[product] = row
            continue
        try:
            manifest, checksums, package, independent = verify(folder, revision, run_id, product)
            record = api_record(remote, name, revision, run_id)
            native_render_inputs = render_inputs(folder, manifest)
        except (ValueError, KeyError, TypeError, OSError) as error:
            row.update(state="invalid", validation="invalid or incomplete artifact; no pass claim",
                       physical="pending", reason=str(error))
            results[product] = row
            continue
        state = independent["state"]
        row.update(state=state, scope=manifest["scope"], validation=manifest["status"],
                   physical=manifest["physical_validation"], blockers=manifest["blockers"],
                   artifact_url=f"{run_url}/artifacts/{record['id']}", artifact_name=name,
                   expires_at=record["expires_at"], sha256sums=checksums,
                   independent_validation=independent, package_closure_passed=True,
                   render_input_sha256=native_render_inputs)
        results[product] = row
        review_product = review / "products" / product
        review_product.mkdir(parents=True)
        for item in ("manifest.json", "parameters.json", "SHA256SUMS"):
            shutil.copyfile(folder / item, review_product / item)
        for item in ("validation", "logs", "renders"):
            if (folder / item).is_dir():
                shutil.copytree(folder / item, review_product / item)
        write(review_product / "package-closure.json", package)
        if state == "verified" and (folder / "renders/isometric.png").is_file():
            gallery_product = gallery / product
            shutil.copytree(folder / "renders", gallery_product)
            gallery_row = row | {"render_hashes": {n.removeprefix("renders/"): d
                            for n, d in manifest["sha256"].items() if n.startswith("renders/")}}
            write(gallery_product / "manifest.json", gallery_row)
            gallery_rows[product] = row

    for source in sorted(docs.glob("*.md")):
        shutil.copyfile(source, review / source.name)
    counts = {state: sum(r["state"] == state for r in results.values())
              for state in ("verified", "partial", "failed", "missing", "invalid")}
    complete = (len(results) == len(expected) and counts["verified"] == len(expected)
                and not unexpected and validation_tests_result == "success"
                and (product_result == "success" or (not expected and product_result == "skipped")))
    index = {"source_revision": revision, "run_url": run_url,
             "expected_targets": list(expected), "expected_count": len(expected),
             "products": results, "unexpected_artifacts": unexpected, "complete": complete}
    write(review / "ARTIFACT-INDEX.json", index)
    report = {**index, "product_job_result": product_result,
              "validation_tests_result": validation_tests_result,
              "artifact_count": counts["verified"] + counts["partial"],
              **{f"{k}_count": v for k, v in counts.items()},
              "gallery_count": len(gallery_rows),
              "reference_comparison": "private reference files unavailable to CI"}
    write(review / "VALIDATION-SUMMARY.json", report)
    write(gallery / "incoming.json", {"source_revision": revision, "run_url": run_url,
                                       "products": gallery_rows})
    (review / "source-revision.txt").write_text(revision + "\n")
    (review / "SHA256SUMS").write_text("".join(
        f"{sha(p)}  {p.relative_to(review).as_posix()}\n"
        for p in sorted(review.rglob("*")) if p.is_file()))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--incoming", type=Path, required=True)
    parser.add_argument("--diagnostics", type=Path)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--gallery", type=Path, required=True)
    parser.add_argument("--artifact-api", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True)
    parser.add_argument("--expected", required=True, help="JSON array from smoke job")
    parser.add_argument("--results", required=True)
    parser.add_argument("--validation-tests-result", required=True)
    parser.add_argument("--github-output", type=Path)
    args = parser.parse_args()
    revision, run_id, repo = (os.environ[key] for key in ("GITHUB_SHA", "GITHUB_RUN_ID", "GITHUB_REPOSITORY"))
    report = process(args.incoming, args.review, args.gallery, load(args.artifact_api)["artifacts"],
                     args.docs, json.loads(args.expected), revision, run_id, repo, args.results,
                     args.validation_tests_result, args.diagnostics)
    if args.github_output:
        with args.github_output.open("a") as out:
            for name in ("complete", "expected_count", "verified_count", "gallery_count"):
                value = report[name]
                print(f"{name}={str(value).lower() if isinstance(value, bool) else value}", file=out)
    print(json.dumps({k: v for k, v in report.items() if k != "products"}, indent=2))
    # The separate CI review-gate consumes complete after summary artifacts upload.
    # Do not discard diagnostic/partial review index by failing here.


if __name__ == "__main__":
    main()
