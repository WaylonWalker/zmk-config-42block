"""Update an isolated integration gallery with verified artifacts from one run."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--incoming", type=Path, required=True)
    parser.add_argument("--gallery", type=Path, required=True)
    args = parser.parse_args()
    revision = os.environ["GITHUB_SHA"]
    run_url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    index = json.loads((args.incoming / "incoming.json").read_text())
    if index["source_revision"] != revision or index["run_url"] != run_url:
        raise ValueError("Gallery input came from a different source or run")
    dest = args.gallery
    current = dest / "index.json"
    entries = json.loads(current.read_text())["products"] if current.exists() else {}
    for product, row in index["products"].items():
        if not re.fullmatch(r"[a-z0-9-]+", product):
            raise ValueError(f"Invalid product key: {product}")
        source = args.incoming / product
        if not (source / "manifest.json").exists():
            continue
        entry = json.loads((source / "manifest.json").read_text())
        if any(entry.get(k) != v for k, v in row.items()) or (
            entry["source_revision"] != revision or entry["run_url"] != run_url
            or entry["validation"] != "native engineering proof"
            or not entry["artifact_url"].startswith(run_url + "/artifacts/")
        ):
            raise ValueError(f"Unverified gallery record: {product}")
        hashes = {p.relative_to(source).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in source.rglob("*.png")}
        if hashes != entry["render_hashes"] or "isometric.png" not in hashes:
            raise ValueError(f"Invalid gallery image digests: {product}")
        if product in entries and entries[product]["scope"] != entry["scope"]:
            # Store different scopes as separately labeled previews.
            key = product + "-" + hashlib.sha256(entry["scope"].encode()).hexdigest()[:8]
        else:
            key = product
        if (dest / key).exists():
            shutil.rmtree(dest / key)
        shutil.copytree(source, dest / key)
        entries[key] = entry

    rows = ["# TickleMyKeys integration review gallery", "",
            "Native engineering previews with per-product source, review status and downloadable evidence.",
            "", "[Canonical Porta John gallery](../../tree/cad-gallery)", ""]
    for key, entry in sorted(entries.items()):
        expired = datetime.fromisoformat(entry["expires_at"].replace("Z", "+00:00")) <= datetime.now(timezone.utc)
        download = ("The recorded artifact has expired." if expired else
                    f"[Engineering artifact]({entry['artifact_url']})")
        rows += [f"## {key}", "", f"{entry['scope']}.",
                 f"Source `{entry['source_revision']}`. Physical validation {entry['physical']}.",
                 f"Open gates include {entry['blockers']}", "",
                 f"![{key} actual CAD isometric view]({key}/isometric.png)", "",
                 f"[CI run]({entry['run_url']}) · {download} · [Manifest]({key}/manifest.json)", ""]
    (dest / "README.md").write_text("\n".join(rows))
    current.write_text(json.dumps({"products": entries}, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
