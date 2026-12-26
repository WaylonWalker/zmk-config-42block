# Independent CAD provenance review
Scores describe designer editability, not visual fidelity or manufacturing acceptance.
 
| Component | Editability | Source evidence |
|---|---:|---|
| Fit coupons | 9/10 | current/tools/cap_fit_coupon.py: dimensioned cross span, arm-width and variant regeneration. |
| v22 standard cap | 8/10 | standard_shell_v22.py: native smooth loft, spherical cut, offset shell, real blends, boss and cross; no imported geometry. Outer stations and feature selectors still hardcoded. |
| Layout / flat plate proofs | 8/10 | history/v18/tools/layout.py: generated outlines/cuts using configuration pitch, thumb offsets, rows/columns. Not faithful finished case. |
| Holder and traction | 6–7/10 | history/v17/build-holder.py: native loft/extrude/revolve/cuts, dimensions and some inferred/skipped geometry. |
| Older caps and proxies | 6/10 | history/v17/source/caps/{standard,saddle}.py: measured loft rows, approximate cavity, missing/incomplete blends. |
| Center | 4/10 | current/tools/rebuild_center.py: measured polygon loft, true native sweeps, imported battery/plate insert/reset/power negative tools. |
| Sides | 2–3/10 | v18 checkpoint from faceted sectional loft and repeated original MX tool. v19 export_stage.py/apply_pocket.py use original M4 negative and original right controller pocket. current/tools/shared_seam.py uses measured polygon envelope; finish_access_covers.py imports original keyboard and cuts exact cover bodies. Native B-rep booleans, not an independently editable designer feature stack. |
| Original door, plates, covers, sled, hardware | 0–2/10 | compare_and_door.py copies original door; v18 recovered reference-catalog.json labels v7-plate-right, v7-plate-left, v7-sled, v7-part-4..8 as original STEP tessellations. assemble_v21.py loads prior GLB, swaps only three case meshes, adds original door. |
| Physical wiring | 1/10 | wiring_plan_v21.py: 16 nets, 84 provisional assignments, 68 projected segments, 35 conflicts, 0/68 guard pass, zero verified routes. |

Overall approximately 4/10. The archive honestly labels the hybrid/reference components, but the assembly is not a clean independent parametric design. No reliance on original reference solids as operative features in future native baseline; original STEP only as comparison. Imported negative tools are not copying the finished case, but still prevent editing those tool features. Explicit reference hardware is fine for context, not fabrication claims.
