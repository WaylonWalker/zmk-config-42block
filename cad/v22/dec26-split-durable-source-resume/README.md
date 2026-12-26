# Durable source-only full split native proof restart/recovery wrapper

This checkpoint does not promote a new split36 actual model. Earlier full native left split36 run observed 18/18 native lower cuts and native rim plus strict raw legacy topology 486884 facets all zero; exact closed 4mm inner-wall guard passed. Right was 4/18 when cloud executor restarted and all active local geometry disappeared. `interrupted-run-observation.json` records tool-observed numeric state only, **not retained source CAD/mesh proof**. Existing reviewed standalone 36/42/54 source intact in sibling `dec26-split-full-source-ci`. Physically separate halves have no built-in finger yaw and preserve relative thumb offsets; no wide/narrow split products.

`split_durable.py` permits bounded serial restart/pause on **actual source-generated** geometry, not previous owner/reference STEP/STL. Requires the original committed source-only preparation as sibling `out/prepare`, verified by exact source digest/commit and every generated STEP hash with existing source `verify()`. Each three-key native checkpoint gets a manifest, proof rows, checkpoint STEP digest/size, source prep digest, and native volume; `--pause-after` exits without a final model claim and can write a private ZIP of the exact native preparation and checkpoint, with SHA external record. Upload that ZIP to durable private storage before continuing, one half at a time. Resume with the explicit external manifest hash recorded at original checkpoint, never untrusted arbitrary geometry. Actual reopened native checkpoint retained markers rechecked; final all source markers, exact inside-wall preservation, raw source topology and then independent T3 raw+STEP still required. STEP roundtrip between paused stages can alter kernel tessellation, so never claim identical raw meshes or uninterrupted cold replay. No repair or discarded solid permitted.

Example with actual committed source root and new empty private workspace:

```
export GITHUB_SHA=$(git rev-parse HEAD)
SRC=$PWD/cad/v22/dec26-split-full-source-ci
OUT=/new/private/split36-proof
python "$SRC/split_full_ci.py" prepare split36 --output "$OUT"
python split_durable.py --source-root "$SRC" --output "$OUT" --preset split36 --part left --pause-after 6 --bundle /new/private/left-06.zip
# Upload ZIP privately, record manifest SHA printed DURABLE, preserve actual payload.
python split_durable.py --source-root "$SRC" --output "$OUT" --preset split36 --part left --pause-after 12 --resume-manifest "$OUT/left/checkpoint-06/manifest.json" --resume-sha256 <recorded-sha> --bundle /new/private/left-12.zip
python split_durable.py --source-root "$SRC" --output "$OUT" --preset split36 --part left --resume-manifest "$OUT/left/checkpoint-12/manifest.json" --resume-sha256 <recorded-sha>
python cad/v22/swarm-validation/validate.py stl "$OUT/left/final/left.stl" --expected-components 1
python cad/v22/swarm-validation/validate.py step "$OUT/left/final/left.step" --expected-solids 1
```

Begin right only once left independently passed, archive final actual source outputs separately. If cloud reset, extract durably authorized checkpoint ZIP into new proof directory, verify archive and recorded manifest SHA and check prep source commit/digest against actual checked out code before using resume mode. If no checkpoint package exists, restart cold rather than assuming last run artifacts. This wrapper checked source imports, argument help, and layout count/yaw only during current recovery; actual resumed native run remains unexecuted. No original/reference geometry, generated CAD, binaries, private archive or absolute private paths in this stage. Plate/electronics/source wiring and physical FDM not included.
