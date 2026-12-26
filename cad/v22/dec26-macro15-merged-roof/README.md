# Macro15 paired-roof correction, independent local replay

**Not integrated or released.** The exact cold source producer at 7943b6c (run 51899193672, artifact 17892973509) left a narrow, unsupported *material* ridge where two individually printable negative tools overlap. The historical service roof (Y −75.5, width 3.2 mm, peak Z2.2) and the power/reset bypass roof (Y −73.5, width 2.5, peak Z2.0) touch at Z1.1; above that they separate, leaving a new central material strip. This is not a V9a support defect. At Z1.3 the separate roof inner edges are approximately Y−74.6 and −74.2.

The isolated source candidate adds a native ruled 45-degree common roof cutter across the local affected span, tapered across six independently parameterized stations. The peak rises to Z3.1 and the floor is bounded at Z0.8 (no loss below the floor). Cutter joins the original voids; it removes ~33.76 mm³ of material. No STL modification, no extra supports, no imported substitute geometry and no changes to historical pinned source. The prior native local stock and source tools regenerate the cropped cold STEP exactly to native boolean tolerance, with both difference volumes zero. The post-cut source and authentic cropped BReps are each one valid solid.

The section-screen result is independent of the native BRep edits. At 0.2 mm layer centers and 0.05/0.025 mm XY samples the principal unsupported interior strip measures 4.0425/4.035625 mm² before and zero interior islands after. The remaining 0.32 mm² edge-touching focus island is present before and after, bounded by the artificial crop edge and not a verified manufacturing defect. Broader local screen also flags an unrelated boundary sampling event and a thin-core diagnostic. This is geometric screening, not slicer proof or permission to release the full keyboard. The actual V9a supports are not modified.

## Replay

Use the exact source tree (digest verified), original authorized cold artifact with proof.json, and independently replayed pending removable-sled route audit/native geometry. No private archive, binary STEP/STL, generated image, local credentials or absolute path included here.

```sh
python -B cad/v22/dec26-macro15-merged-roof/replay.py \
  --checkout . --cold-output /path/to/cold-output \
  --pending-route-audit /path/to/route/final-audit.json \
  --pending-native-dir /path/to/route/native --output /path/to/new-proof
```

Source-only replay can take several minutes; OpenCASCADE Booleans may take longer. Verify the raw mesh independent checks, exact before/after native difference, all protected hardware and route guards before integrating. Existing complete local reconstruction checkpoints may be reused with optional `--local-checkpoint`; that process independently checks the checkpoint against the authenticated original STEP crop and does not substitute it for production CAD.

Use existing `dec26-dfm-qa/layer_support_qa.py` and `focus_island_replay.py` to repeat layer checks on generated source-before/after STLs with Z0..3.6 focus bounds X−16.2..8.8 Y−82..−69, at .2 mm layer and .05/.025 mm XY. The diagram script samples actual raw tessellation, not illustrative CAD:

```sh
python -B cad/v22/dec26-macro15-merged-roof/render_section.py \
  /path/to/proof/actual-before.stl /path/to/proof/actual-after.stl \
  --output /path/to/native-section.png
```

Keep the candidate local pending proof of full-body stock, wire clearances, battery/board/cover hardware, all original supports and actual slicer/profile. Physical validation remains required.

### Independent refinement: one-sided ramp

The first paired candidate creates a new **connected** overhang at Z2.1 (1.18 mm² robust area; max local growth 3.11 mm), near Y−73.5, because the actual battery cavity opens there and the old ridge was on the other side. Paired guard proof succeeded, including all wire and hardware positives; nevertheless we do **not** recommend the paired form for production.

The second source-native trial moves the peak towards the existing battery void (Y−73.4/Z4.3 at the central stations), growing from connected left wall toward the cavity, not closing from both sides. This eliminates the major connected Z2.1 lip and both fine scans show zero interior islands (focus to Z5). It removes 65.93 mm³ and still has small connected taper edge growth 0.30–0.35 mm at Z3.1/3.3/3.9/4.1. Full local coarse robust-risk layer count rises to 28, compared with 23 prior; the largest remaining risks are unchanged neighboring/crop geometry. First sampled layer unchanged. It is a better localized option, not a verified print. The expanded ramp guard replay is a separate prerequisite, particularly reset receiving pocket seat/ligament after removing additional material. Use `--variant ramp` on the replay and renderer. Do not claim a support-free result from zero interior islands alone.

Independent native reset-pocket radial-material probe: the one-sided ramp leaves bottom flange-band Z0–0.7 and waist above Z4.3 unchanged; it removes 0.5364 mm³ of the 0.5 mm radial reference shell in Z1.2–2.2 (~10% of *local cropped* prior shell) and 2.4362 mm³ in the 1 mm radial shell (~18.9%). At Z2.2–3.1 the corresponding loss is ~6.2% and 13.4%. The probe uses reference annuli matching local reset datums, clipped to the same source local block (not actual complete circumferential retained ligament, contact-pressure or strength simulation). This is useful warning evidence for retention testing, not a pass. Replay `reset_ligament_probe.py source-before.step source-after.step --output probe.json` on the isolated ramp.

**Completed expanded ramp guard replay:** exact source/authentic local before and after mutual difference volumes both 0; after numerical volume difference 6.51e−8 mm³. 65.931779 mm³ removed, zero added/below-floor material, four independently clean single raw shells. All 5 mount guards, 15 key-marker/5 column guards, exact receiving void overlap changes and all 10 historical/pending 0.8 mm wire guards clear; all 15 positive-part material guards clear, including continuous pending sled withdrawal. Actual measured distances from removed material: reset holder 0.125 mm, battery pack 2.54 mm, battery clearance envelope 2.14 mm, door 0.8 mm, rim void 0.8 mm, latch 4.409 mm. Both desired existing wire voids remain connected; existing battery cavity participates in the one-sided closure. These are native geometric distances, not usable wall-thickness or safety factor claims. Ramp preferred for isolated continuation, **no integration recommendation** until actual DFM slicer replay and native full-body retained seat/rim ligaments are reviewed.
