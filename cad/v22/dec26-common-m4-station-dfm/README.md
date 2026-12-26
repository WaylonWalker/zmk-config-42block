# Common M4 plate station isolated DFM review, source-only

No generated STEP/STL/PNG in this checkpoint, no private reference geometry, no full case/branch changes. Existing V2/V3 alignment coupons and current wide36/plate sources untouched. The representative 18mm station is native editable code. The actual source-local guard uses only authorized source-generated case/plate BReps from a separate source build; these are not shipped or operative original reference geometry.

## Reproduction
- `python station.py` creates out/ with independent native old/rooted-extended representative geometry, source and maximum head bearing, insert/roof/driver guards, direct raw proof.
- `python layer_screen.py` reproduces geometry-only 0.2mm layer screens on the representative four Z-up meshes. No slicer toolpath available.
- `python head_offset.py` checks unchanged Ø7.5 bore actual max head positioning margin.
- `python source_inventory.py <repository-cad/v22> <wide36-plate-source>` scans all relevant source variants and hash groups, read only.
- `python actual_macro_local.py <source-generated-Macro15-proof-directory>` expects the independently generated case.step, bottom-cover.step and battery-door.step from the actual complete direct-board source-native checkpoint. Produces only local station proof and actual local section shape artifacts, not full-body changes.
- `python actual_wide36_preflight.py <wide36-native-proof-root>` expects the current independently generated 2mm plate and prep stock/key source checkpoint (proof/prepare, plate-proof, source). Checks exact old socket equivalence, +.2mm proposed extension, all key guards and actual max head/driver/flat bearing; not post-routing integration.
- Optional `python station_diagram.py` draws actual local native source sections after actual_macro_local.py. The local raw/layer audits in this stage were direct tessellation of those native local STEP proofs, no mesh repair: for each actual-source-old/new-local case/plate STEP, translate by negative bounding-box zmin and exportStl at .015/.08 absolute, audit with raw_audit.raw then use layer_screen.py on the resulting Z-up meshes.

All exact observed reports and logs are included. Full source case/route integration, actual hardware caliper dimensions, physical print and torque remain separate. See SOURCE-AUDIT.md for findings.
