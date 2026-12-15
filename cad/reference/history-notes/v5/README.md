# Porta John v5 — structural review

Apply to the v3 project after the v4 patch. All six v4 native smaller parts passed strict mode on the user's machine. This patch does not replace any reference or v4 native geometry. It adds an independent structural build runner and an experimental center exterior blank.

```bash
bash porta-v5-review/apply.sh porta-john-v3
cd porta-john-v3
./review-structural.sh reference
./review-structural.sh experimental
```

The reference run checks left, center and right individually, even if one fails. `out/structural-status.tsv` and `out/structural-logs/` record all results and the engine version. `./review-structural.sh all` also checks the six v4 native parts. Local STL imports require native Sculta; the blank is mesh-free and can use npm/WASM.

## Experimental center blank

A single ruled loft with seven matched 192-vertex rings based on measured center-body sections. Independently constructed OpenCascade solid is valid. Sculta execution is unverified. The bottom ring is copied from the midplane, the top uses the last sampled ring, and the ring sampling approximates the original perimeter. **This is not a replacement center bridge and should not be printed for assembly:** original underside joints, recesses, bores, power/reset/battery features, and wire traces are not present. The original center reference remains untouched. No 0.4 mm wall certification is claimed.

## Reference re-tessellation

Several alternate deflections were tested. None eliminated all local candidate triangle intersections at the reported failure location. See `retessellation-report.json`. Do not switch to permissive mode or treat near-equal volume as proof of fit. The original STEP remains authoritative for feature geometry; the local check is not global self-intersection validation. No new repaired mesh is shipped.

The next native milestone is to cut the recovered original joint, pocket, mounting and wiring geometry from a validated exterior, rather than joining hundreds of nearly coplanar layers.
