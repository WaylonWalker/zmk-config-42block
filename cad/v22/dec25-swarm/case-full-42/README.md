# Porta John v22 | 42 full native key negatives integrated

This is the actual left and right native curved-seam, rounded-cap-well side-case checkpoint with all 42 V9a lower hot-swap socket/rail/retainer negative cuts applied. All source operands are genuine generated CadQuery/OpenCascade CAD; original private reference solids are not included or used as generation operands. It is NOT a complete printable keyboard enclosure release.

## Evidence

- Both sides: all 21 raw serial native cuts valid, positive removed volume, single BRep solid after every operation, final STEP reload one valid solid. Original left tool mirror flags are false, so mirrored key positions and reversed yaw use the same cutter handedness, not a reflected pin/socket tool.
- V9a full source-native cutter is clipped below Z10.1 (Z10.0) to preserve cap stage and retain actual lower rail reaching Z6. Independent cap guard Z≥10.15: exactly 0 added/removed mm³ on both sides.
- Original user-specified Ø0.05mm marker is retained (topology-only; not printable load-bearing material). Independent final compound Boolean checks all 42 marker midsections **after neighboring cuts**: 21 solid guards per hand, each retained fraction within 1e-6 relative of exact Ø0.05×0.25mm expected cylinder volume. No marker enlargement or CAD healing.
- Exact raw STL topology: right 733,060 triangles, left 749,192; both one connected component, zero degenerate, duplicate, boundary or nonmanifold faces/edges and zero winding conflicts. No mesh welding, clipping or repair. Right first-key whole-case directed noncoplanar crossing audit passed, but full-side crossing audit is a separate longer task not yet included in this checkpoint. Crossing audit excludes shared-vertex/coplanar pairs; not comprehensive Sculta certificate.
- Preserve original flat Z=0 print orientation. The original lower negative intentionally has bridges/roof areas; not a zero-overhang design. Full native measured horizontal roof area right1442.4 / left1445.4 mm². Representative local 0.10mm XY / 0.2mm layer parity screen at source principal bridge Z2.70013 on actual all-cut right:
  - Key1 native130.67 vs original131.28 mm² risk, both entirely bounded XY, max growth4.1485mm / span18.7mm equal.
  - Key8 native134.06 vs original134.69, max growth4.1485mm/span18.7mm equal.
  - Thumb key19 native64.9 vs original64.4, max growth3.3mm/span8.4mm equal.
  These are geometry screens, not actual slicer or physical support-free certification; original additional routing/control cuts not fully modeled.
- V9a lower native cutter independent reference fidelity previously verified lower material discrepancy0.17115%, lower sampled max errors .182/.184mm. The native lower approximation remains experimental. Named rail parameters enable source edits. No claim exact original nor physical socket fit.

## Reproduce

Use CadQuery 2.7.0 / NumPy 2.3.5 / SciPy 1.17.0. Run:
1. python seam_native.py
2. python seam_upper_integration.py right and left
3. python cap_rounded_integration.py right and left
4. python lower_integration_v9.py right --regenerate-tool and left --regenerate-tool (uses native generator, .05 marker fixed). Without flag reads bundled own-generated V9a intermediate.
5. python final_marker_guard.py right / left.
6. python lower-v9a/audit_raw_stl.py lower-v9a-proof/right-lower-21.stl (or left). Full crossing checker check_stl.py, geometric normal screen print_geometry.py. The section audit scripts require private original archive separately, never part of generation.

Actual generated artifacts are included alongside scripts in this package; intermediate directories are created on rerun. Layout exact constraints recovered from source. Source seam and anti-spike sketch evaluated controls not fully constraint-solved automatically across arbitrary pitch changes.

**Incomplete:** M4 joint/alignment redesign, routing/trace paths, right controller, access covers, center hardware, screws, fit and physical print remain separate integration steps. Do not assume the output is a ready-to-print keyboard.
