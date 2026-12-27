# Porta John 42 detachable row/column harness — e97 CAD workstream

Base: `e97e3485e274074e3a7dd338a504ae193193461f` (`origin/feat/portajohn-v22-native`). This folder is intentionally isolated under `cad/v22/coord-e97-harness/`.

## What is established

- The e97 tree contains the original source-native V9a negative and marker evidence. The source hashes are pinned in `evidence/source-pins.json`; this workstream does not edit those files.
- The source-native left and right row routes and the threaded-column coupon are also pinned. The row-route reports describe Ø2 mm source paths and native endpoint controls, but explicitly leave physical terminals, wire insulation, bend/install clearance, and electrical isolation unverified.
- `dec26-connector-service-provisional` contains a checked *generic* service coupon audit. It screens a conservative JST GH outline reference in a widened two-key coupon, not the actual 42-key case, an owner-selected connector, latch geometry, or a final strain relief. The provisional audit reports zero intersections for its own tools/guards and source markers retained; those results must not be carried over as this workstream's assembly proof.
- The separately documented 45° draw-in and tapered coupons are pinned as prior evidence. Their geometry and printed-status claims remain in their original source documents; they are not modified or substituted as a harness coupon. The draw-in coupon README calls it a new prototype and says an earlier tapered coupon was printed successfully, but the exact trusted print/revision is not identified or present as a physical artifact in this checkout. This workstream makes no identity claim about that print.

The prospective plan introduced at `bf9752d` is a useful interface cross-reference only. It proposes two signal-only seam interfaces with 10 common pass-through nets, provisional 12-way left and 14-way right housings, and up to three conditional right-column crossovers. The actual center cuts at keys 1/3/4/21 establish a geometric crossover condition; they do **not** establish which case piece owns each switch/socket/diode electrically. Confirmed crossover and physical ownership remain separate questions. The prospective plan is not merged into this e97 branch.

## Current result and exact limit

No generated native full-42 STEP/BREP for e97, actual connector body/latch/plug, row/column terminal geometry, or actual harness assembly is present in this checkout. CadQuery and OCP are unavailable in the current Python runtime. Therefore this commit contains source-identity and input-readiness evidence only. It does not claim an actual connector housing, strain relief, plug or driver clearance, harness interference result, or service-motion proof.

The existing service coupon source uses a 1 mm pigtail guard, R0.8 bends, a 5 mm proposed withdrawal, and a rectangular connector envelope derived from a manufacturer reference. Those values are not measured owner hardware and are not applied to Porta John 42. That source's own board keeper, actual latch features, actual strain relief, and actual circuit terminations are still listed as pending.

Exact blockers for the full requested proof:

1. Source-generated native full-42 case/assembly BREP for the e97 base, including the actual 42 negative seats and all relevant center/side stock.
2. Owner-confirmed socket/diode ownership for each of the eight source-center crossover cuts, especially right columns C6/C7/C8.
3. Selected connector part/drawing or measured body, latch, mating plug, conductor exits, and strain-relief dimensions; plus actual terminal/pad coordinates and driver envelope.
4. A CadQuery 2.7/OCP runtime to run native solids against those inputs.

## Recheck source identity

From the repository root:

```sh
python cad/v22/coord-e97-harness/check_sources.py
```

This check validates hashes and reports runtime/input availability. A passing source check is not a CAD interference or service-motion pass. It writes `evidence/readiness.json` and never modifies the pinned source artifacts.
