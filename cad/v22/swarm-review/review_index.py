"""Verify exact-run product artifacts and generate a small review package and gallery."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil


def sha(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()


def load(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def verify(folder, revision, run_id):
    manifest = load(folder / "manifest.json")
    product = manifest["product"]
    if (manifest["source_revision"] != revision or manifest["run_id"] != run_id
            or not re.fullmatch(r"[a-z0-9-]+", product)
            or folder.name != f"{product}-native-review-{revision[:12]}"
            or manifest["status"] != "native engineering proof"):
        raise ValueError(f"Source, scope or artifact identity mismatch: {folder.name}")
    actual = {p.relative_to(folder).as_posix(): sha(p) for p in folder.rglob("*") if p.is_file()}
    digest_list = actual.pop("SHA256SUMS")
    manifest_sha = actual.pop("manifest.json")
    if actual != manifest["sha256"]:
        raise ValueError(f"Artifact payload mismatch: {folder.name}")
    expected = actual | {"manifest.json": manifest_sha}
    rows = "".join(f"{digest}  {name}\n" for name, digest in sorted(expected.items()))
    if (folder / "SHA256SUMS").read_text() != rows:
        raise ValueError(f"Checksum manifest mismatch: {folder.name}")
    return manifest, digest_list


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--incoming", type=Path, required=True)
    parser.add_argument("--review", type=Path, required=True)
    parser.add_argument("--gallery", type=Path, required=True)
    parser.add_argument("--artifact-api", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True)
    parser.add_argument("--results", required=True)
    args = parser.parse_args()
    revision, run_id, repo = (os.environ[key] for key in ("GITHUB_SHA", "GITHUB_RUN_ID", "GITHUB_REPOSITORY"))
    args.review.mkdir(parents=True)
    args.gallery.mkdir(parents=True)
    run_url = f"https://github.com/{repo}/actions/runs/{run_id}"
    remote = {r["name"]: r for r in load(args.artifact_api)["artifacts"] if not r["expired"]}
    results = {}
    for folder in sorted(args.incoming.glob(f"*-native-review-{revision[:12]}")):
        manifest, checksums = verify(folder, revision, run_id)
        product = manifest["product"]
        row = remote.get(folder.name)
        if row is None:
            raise ValueError(f"API has no uploaded record for {folder.name}")
        run = row.get("workflow_run")
        if run and (str(run["id"]) != run_id or run["head_sha"] != revision):
            raise ValueError(f"Artifact API source mismatch: {folder.name}")
        results[product] = {
            "source_revision": revision, "scope": manifest["scope"], "validation": manifest["status"],
            "physical": manifest["physical_validation"], "blockers": manifest["blockers"],
            "artifact_url": f"{run_url}/artifacts/{row['id']}", "run_url": run_url,
            "artifact_name": folder.name, "expires_at": row["expires_at"], "sha256sums": checksums,
        }
        review_product = args.review / "products" / product
        review_product.mkdir(parents=True)
        for name in ("manifest.json", "parameters.json", "SHA256SUMS"):
            shutil.copyfile(folder / name, review_product / name)
        for name in ("validation", "logs", "renders"):
            if (folder / name).is_dir():
                shutil.copytree(folder / name, review_product / name)
        if (folder / "renders/isometric.png").is_file():
            gallery_product = args.gallery / product
            shutil.copytree(folder / "renders", gallery_product)
            write(gallery_product / "manifest.json", results[product] | {
                "render_hashes": {n.removeprefix("renders/"): d
                                  for n, d in manifest["sha256"].items() if n.startswith("renders/")},
            })

    for source in sorted(args.docs.glob("*.md")):
        shutil.copyfile(source, args.review / source.name)
    index = {"source_revision": revision, "run_url": run_url, "products": results}
    write(args.review / "ARTIFACT-INDEX.json", index)
    write(args.review / "VALIDATION-SUMMARY.json", {
        **index, "product_job_result": args.results, "artifact_count": len(results),
        "reference_comparison": "private reference files unavailable to CI",
    })
    write(args.gallery / "incoming.json", index)
    (args.review / "source-revision.txt").write_text(revision + "\n")
    (args.review / "SHA256SUMS").write_text("".join(
        f"{sha(p)}  {p.relative_to(args.review).as_posix()}\n"
        for p in sorted(args.review.rglob("*")) if p.is_file()
    ))


if __name__ == "__main__":
    main()
