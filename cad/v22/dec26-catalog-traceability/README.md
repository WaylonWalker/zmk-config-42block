# Manufacturing traceability inventory
Independent consumer-side audit of the exact signed catalog. This does not modify the production CI, render, rebuild CAD, certify physical fit, or release parts. Reuses the existing catalog validator, native renderer label/fit gates, signed fit gate, and raw mesh checker. A true manifest boolean alone cannot qualify a part.

## Run
From the root of this source patch, with the original Git checkout available separately (including the pinned source commits):
```sh
python -B cad/v22/dec26-catalog-traceability/traceability_report.py \
  --repo /path/to/checkout --expected-checkout b44a27d34227383ad9ff87d846f06778a17ae561 \
  --successor /path/to/checkout/cad/v22/dec26-catalog-calibration-successor/catalog.json \
  --report report.json --worklist label-worklist.csv --require-complete
TMK_REPO=/path/to/checkout python -B cad/v22/dec26-catalog-traceability/test_traceability.py
```
Optionally supply `--history-root` holding the exact pinned gallery manifest/PNG relative paths; those Git objects must also exist in the checkout. Optionally supply `--manifest /path/to/build/catalog-native-assets.json --artifact-root /path/to/build` from the existing native catalog renderer. No manifest means explicitly missing current evidence, not success. Exit 0 inventory only or complete; 1 incomplete with --require-complete; 2 invalid submitted evidence/header/fit/release or stale source. Invalid catalog input aborts. Report is deterministic for the same files. Raw rerun uses existing numpy dependency where actual STL evidence supplied. Historical link means matching metadata, manifest and PNG Git objects only; it is not an independent reconstruction or current native mark. Current verified evidence still means provisional engineering unless explicit matching lifecycle release and physical qualification are recorded; this consumer never promotes a release.

## Observed recovery checkpoint
See evidence/actual-run.log (exit 1 expected). The detailed report and worklist are generated on demand by the command above, not committed with this source checkpoint. At b44a27d, 155 records, 149 active, all exact pinned sources; 0/149 current native label proofs, 0/10 current fit assembly proofs, 0 released, 21 historical image+manifest links checked. The proposed compact TMK-9005 R02 and TMK-9006 R04 audit/source are tracked and hashes match, but proposal source commit fields and admission are unresolved, native part files were not provided to the current manifest, and these are not catalog-current. Retired and reserved parts remain excluded. Existing renderer requires full TMK ID and current fit text gates; compact actual marks need explicit separately reviewed policy support, not silently bypassed. The included report/CSV are inventory, not print instructions or a release list. No current successful positive manifest was available to test; seven negative and actual missing-evidence regressions are recorded. Existing gate and raw rerun are used when actual evidence becomes available; no synthetic positive evidence is generated.
