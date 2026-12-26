# Porta John v22 — three-key source-informed underside trace proof

**Experimental native CAD, not an original exact route or full keyboard.**
Three real top-right key poses (keys 4, 3, 1) from the source-native
19 mm pitch, 14 cm shoulder gap, source stagger and 6° cluster yaw.
The original solid architecture is retained; no conventional hollow-case box.
The V6 native switch/socket negative includes the exact Ø0.05 mm management
connector, intentionally too small to be a relied-upon printed bridge.

## What is original vs new

- Original FeatureScript `trace_diameter` and `circular_trace_diameter` are
  both 2 mm. Sketch 43 / Sketch 44 / Sweep 16 use source pitch, column stagger
  and local line relationships. The original source is not geometry input.
- Original analytic cylinder axis audit establishes local row trace at
  y = key center + 14 mm, z = 0.9 mm; branch x = key center + 6.9 mm,
  z = 0.8 mm; local row step at x = 97.2 mm between columns 1 and 2.
  The 8.2 mm transition offset from column 1 is an audited design dimension,
  not yet resolved to every original constraint.
- Native true circle sweeps follow those axes. New, explicitly proposed
  details are the R2.5 mm path bends and branch endpoint/overlap lengths;
  these have not been demonstrated identical to original.
- The row trace and 3 branches constitute one shared geometric channel;
  they are not electrical nets or proven row/column assignment. Actual
  84 contact reliefs for 42 keys, 4 rows and 12 columns are known;
  A/B electrical roles and pin-to-controller mapping remain provisional.
- Each actual key is cut from a bounded solid test stock with the native V6
  cutter; no original STEP, STL, mesh or recovered solid is imported.
  Later V7 cutter has improved feature chronology but was not used in this
  particular coupon; this is explicitly a V6 routing proof, not the final case.

## Actual geometry validation

- Three key cuts and all trace cuts resulted in one valid native solid,
  39,526.545 mm³. New channel cuts remove 275.397 mm³.
- Each branch physically joins its corresponding socket (1.571 mm³ common),
  and joins the trunk (3.640–4.433 mm³).
  Zero foreign socket intersection; nearest foreign socket distance 1.600 mm.
- The trunk is at least 0.884 mm away from actual socket cutouts. A preferred
  0.8 mm wall guard (trunk radius1 + wall .8) is completely within the
  pre-route material after clipping intended bottom opening and 2 mm ends.
  Both .4 mm and .8 mm guard tests have zero volume outside.
- Raw STL: 127,668 triangles, no zero-area triangles, no boundary or nonmanifold
  edges, no winding conflicts, one connected exact-coordinate component,
  positive oriented volume. This is not exhaustive self-intersection or slicer
  certification.
- Bottom-first original Z orientation, 0.2 mm layer geometric support screen
  at 0.05 mm XY samples: maximum horizontal growth 3.108 mm on existing
  socket roof; trace closure around z1.9 risk area 66.275 mm² across three keys,
  maximum growth 0.7 mm. A circular groove at z0.9 leaves a 0.872 mm open
  underside mouth for assumed Ø1 mm wire; z0.8 branch mouth 1.2 mm.
  Push-in/threading, retention, bridge sag and actual wire dimensions need
  physical checks in intended material with supports disabled.
- **Rear M4 keepout conflict:** the proposed rear bridge stations at
  (108,70.6), (104,70.6), (113,70.6) each intersect the native trace and branch;
  the nearest example overlaps 60.741 mm³ trunk plus 14.697 mm³ branch.
  Rear station must be moved/redesigned or have a deliberate accessible route.
  Front station (56.5,-41) does not overlap this particular rear trace;
  no front wiring proof is claimed.

## Rebuild and check

    python -m pip install -r requirements.txt
    python trace_coupon.py
    python raw_mesh_audit.py out/three-key-trace.stl out/raw-mesh-audit.json
    python layer_support_audit.py out/three-key-trace.stl out/geometry-support-audit.json

A different pitch or yaw is represented in Layout; trace dimensions are
named in Trace. These parts have not been printed or sliced. No 16-net
continuity, electronics/diodes/controller placement, complete M4 keepout,
center routing or access-cover integration is asserted.

Proof includes CAD + STL for visual inspection and a potential bounded test
after you review in your slicer. It does not replace your final case.
