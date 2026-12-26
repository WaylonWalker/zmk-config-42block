# Compact label policy: exact historical R02/R04 only

The compact engraved calibration pair is a separate native engineering proposal, not catalog-current. This source-only checkpoint neither changes the authoritative signed catalog, its separate calibration successor, the normal label/fit gates, nor the geometry. All current release and per-build admission requirements remain intact.

**Narrow interpretation.** TMK-9005 R02 actually says `9005 / R02 / N25`: numeric suffix resolves uniquely to the pinned TMK part identity; N25 means nominal receiving clearance **0.25 mm**, signed delta 0 from 0.25 nominal, NOT insert pilot or arbitrary units. It omits the literal TMK/NOM/mm, so this is an explicit two-record historical exception, never a generic alternative for signed fits. TMK-9006 R04 actually says `9006 / R04`, not COMMON or a numeric fit label. Shared side semantics are bound by exact signed catalog context only; only the exact R02/R04 nominal pair is scoped here, do not qualify a tuning pair. A new tight/loose compact scheme must explicitly encode signed delta, absolute value, units and profile, remain unambiguous on-part, and gain independently reviewed policy and new native proof; no such successor admitted here.

## Provenance and reproducible command
Inspection snapshot WaylonWalker/zmk-config-42block 88043f6b2a4048cebbdfbab2e7b7a0cf70fe7db2. Connector compare from b44a27d proves the canonical/successor and producer gates are unchanged; exact published traceability validator blob 2cf99d2a2655b7c222935bfbe2cb3bd50254b2f4 matches local file and is SHA256-gated. All pinned inputs validated against exact content. Original archive SHA256 d19458d94628a40b77865fde3fde39495d38c1a93f1fbfaf4675ebaeecbe5248; generated artifact/source proof separately tracked under cad/v22/dec26-tmk9005-r02-9006-r04-tagless. The source repository pin is inspection evidence, NOT a known producer commit. Actual producer commit remains null. No retrospective current manifest/source rebind.

Use the original unmodified compact-label archive (unpack separately), a checkout of pinned content, CadQuery 2.7.0, NumPy, SciPy and jsonschema:
```sh
python -B cad/v22/dec26-compact-label-policy/compact_policy.py \
  --repo <checkout> --bundle <compact-label-r04/bundle> \
  --archive <original proof ZIP> --report historical-report.json
python -B cad/v22/dec26-compact-label-policy/test_compact_policy.py \
  --repo <checkout> --bundle <compact-label-r04/bundle> --report historical-report.json
```
If examining an exact older checkout with the unchanged base contents, provide the separately fetched published validator with `--validator <path>`, still exact-hashed. The validator reuses its actual fit_contract for both catalogs and the existing independent raw audit, and records the unchanged general label_gate and signed_fit_gate responses instead of weakening them. Output schema forbids current assets/releases/producer claims. This new historical gate uses exact native source, original artifact SHA/byte count, historical audit metadata, independent raw recheck, and four exact native planar section witnesses from source stroke outlines, with no CAD regeneration or mesh repair. It is not a current artifact manifest.

## Actual evidence
- Native R02 10 glyphs, R04 7, 4.4 mm height, .86 stroke, .9 spacing, .5 nominal engraving.
- Exact native STEP section Z22.45 below engraving: no void; 22.55,22.75,22.95: R02 91.95681668545 mm², R04 63.84577953142 mm², both zero missing/extra relative to exact source monoline layout. Section-area × .5 agrees with source reported removed volume. This is independent local planar evidence, not full differential, full depth metrology, or STEP roundtrip certification.
- Original historical source ten guard overlap fields all zero, actual .4/.8 projected glyph screen passed, source side/center audited volumes, independently rerun exact raw binary STL (zero duplicate, degenerate, boundary, nonmanifold and winding errors, one shell each). Historical combined image/artifact bytes are bound, not relabeled current renders.
- Existing general label gate rejects both historical audits; signed gate rejects R02 numeric text because source-format fields/units absent. Signed gate returns normally for R04 shared geometry, which is **not** admission; general gate still rejects.
- 13 tests passed (positive exact context and actual report, stale hash/label/revision, signed mutation, wrong units, shared numeric assertion, release, fabricated producer, current assets, guards, glyph counters, schema promotion rejection).
- New same-build label source provenance, full native guard/differential and roundtrip proof, iso/label/underside renders and exact fit placements, plus explicitly accepted compact policy/physical confirmation remain required for current catalog admission. No claim of physical release.
