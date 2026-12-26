# Porta John native center – exact transverse spherical roof/latch export

This checkpoint resolves the native battery spherical parameter-pole STL degeneracy **without changing physical CAD material, without filtering, repairing, welding or editing mesh triangles, and without importing original reference faces**.

The source-native R4 battery roof previously used automatic OCCT solid fillet primitives. Exact spherical pole triangles collapsed at 5 battery roof positions; native R.5 latch end fillets had 8 more. Changing raw mesh tolerance, Watson/Delabella native triangulation settings or invalid NURBS conversion did not resolve this.

## Native same-material reconstruction

- R4 roof: exact source inner offset core, native quarter-cylinder edge sweeps, five true spherical convex corner sectors with transverse parameter axes outside trimmed angular region, one native revolved toroidal concave sector. True CAD spherical radius and center unchanged. Lower pocket and extension unchanged. Prior generated native cavity vs new: volume 16564.391618921880 vs 16564.391618291174 mm³, both valid Boolean differences zero. New direct raw cavity STL 6,020 triangles, topology clean.
- R.5 latch: authored theoretical 45° corner points and R*tan(22.5°) give four source circle centers on each end. Each native sphere wedge is replaced with an equivalent native true sphere of exactly same center/radius and transverse parameter axis, clipped to exact source angular wedge. Eight replacement volume deltas ~1e-8 mm³. Whole prior native latch vs new valid Boolean zero missing/extra, volume 587.647200688899 vs 587.647200719576. New direct raw latch STL 13,220 triangles, topology clean.
- Whole battery tool (roof, rim, latch, original insert benchmark): valid exact Boolean zero missing/extra compared with previous native generated tool; adaptive volumes 27256.005190504413 vs 27256.005188315143 mm³. Direct raw STL 25,272 triangles, all topology gates clean. This proves same previously audited candidate material, not exact original battery; original benchmark comparison from prior report remains 20.037mm³ missing and8.974mm³ extra (0.1064% unsigned).
- Full latest native center regenerated from unchanged source-generated center stock, battery tool as above, existing native reset-unblended, original front insert benchmark, and native power v2. Each cut one valid solid. Adaptive center volume delta vs prior valid generated center +0.0001823841012082994 mm³ (no meaningful material change).
- Actual full center direct native raw STL first attempt: 77,332 triangles, one exact connected component, **zero zero-area/degenerate, duplicate, boundary, nonmanifold or winding-fault edges**. No mesh filtering. Independent directed noncoplanar edge/triangle crossing screen returns zero in all nine buckets (groups0–7 original KD AABB algorithm; large group8 equivalent vectorized exact AABB; excludes coplanar/shared-vertex overlaps). Geometric support screen at original upright orientation using raw clean mesh: 115 layers, max 37.05 mm two-sided bridge, zero unbounded sampled overhang patches. Same 37.05 mm rim bridge appears in original owner's center reference at z1.1 mm. Material, printer, slicer and support-free physical print still not certified.
- Full integrated center still partial: lower reset R6 lobe join, tiny battery junction residual, original benchmark insert hardware rather than final direct M4, separate new M4 door, wire routing, vents and seam/cover integration remain. Native raw topology gate passed; not a manufacturing release.

## Reproduce

Use Python with CadQuery 2.7.0, NumPy, SciPy and VTK.
    python roof_native.py
    python latch_transverse.py
    python rebuild_center_transverse.py
    python check_stl.py out/center-transverse-RAW-CLEAN-REVIEW.stl out/center-crossing-full.json
    # Large triangles also independently checked by large_triangle_audit.py

Included rebuild inputs from prior source-native packages: native-center-stock.step, prior-native-center.step and power-tool-positioned.step. These are all generated native outputs, never original CAD. Original files are not included. See independent audit JSON in out/ and logs for proof. No GitHub push.
