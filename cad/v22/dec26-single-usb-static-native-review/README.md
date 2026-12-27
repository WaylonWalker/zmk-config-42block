# Report-aware single USB static clearance wrapper, source only
This additive wrapper imports the pinned original selector and adapter from recovery e97e348 and uses their exact input validation, source mount function and 21-position layout. No production file edits. It retains the exact holder clip (400×300×23 at −200,−150,0), stock containment, 42 full original V9a transformed cutters, battery/reset/power cutter operands, strict AABB-disjoint shortcut, and original 1e−6 mm³ acceptance comparisons (stock absolute residual <, key hit >, center overlap <). No change of geometry, no tolerance relaxation or clean/heal. Mount is physical rotation, no PCB mirror. All actual native outputs remain pending.

OCP 7.8.1.1 binding's BOPAlgo_BOP direct Perform + GetReport/HasErrors/HasWarnings is used for all actual common operations including clip. It has no IsDone; verify IsDone if present, otherwise completion is successful Perform return plus native error/warning report, zero warning/alarm/failure alerts, unchanged fuzzy, and non-null valid result. No synthetic IsDone success. This uses the same direct native report pattern as the independently reviewed material_v2 code. No fallback to weaker BRepAlgoAPI or CQ intersect. Explicit bbox disjoint rows identified as analytical, not native executed. Each real common reports actual native status and measured volume; exceptions reject and write a new JSON result, never overwrite prior report. No fake pass on missing report. Test fixture doubles validate status branches only, NOT kernel behavior. Actual native one-solid validity after clipping and original STEP imports required. Actual kernel/API execution remains unverified in this wrapper.

Input package prepared separately contains exact archive-provenance roles and two configurations. Right default first; left candidate only after right reviewed. Explicit root authorization and slot required before running either. Original historical source cutter/uncut seam stock benchmark, reset lower R6 missing, no proof of current case/fit/print/route/USB plug/assembly/harness or electronics. No production modification. No dual live ports.

Plan:
```
python report_preflight.py --adapter-dir path/to/selector --config ready/right-config.json
python test_report.py
```
When independently reviewed and expressly approved, one native diagnostic only:
```
python report_preflight.py --adapter-dir path/to/selector --config ready/right-config.json --repo path/to/source-checkout --artifact-root ready --input-manifest ready/right-inputs.json --report right-native-report.json --execute
```
Do not auto-run left on failure or before right review. Output code 0 clear (bounded only), 1 clearance rejected, 2 fail closed (kernel or input exception); CLI setup errors are nonzero.
