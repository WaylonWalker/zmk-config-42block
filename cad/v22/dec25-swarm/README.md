# Porta John native CAD milestones — December 25, 2026

Source-only continuation of v22 native recovery. Prior baseline left intact.
**Component proofs, not a print-certified full keyboard.** All generation uses
native CadQuery/OpenCascade features. Original private CAD, STEP/STL, images,
generated geometry, raw reference copies and caches deliberately excluded.

## Environment and reproducibility

Python 3.11/3.12, CadQuery 2.7.0, NumPy 2.3.5, SciPy 1.17.0, VTK 9.3.1;
Matplotlib/Pillow for diagnostics; Blender 4.3+ optional studio renderer.
Node optional UI syntax/unit tests. Work within each component directory:
duplicated small native helper modules are isolated dependencies. Original
comparison scripts require owner's authorized reference files separately.
For whole-case section comparison, set the PORTA_REFERENCE_ARCHIVE environment
variable to the authorized original audit archive; never use it as a
generation operand.

## Milestones and current limits

| Directory | Native progress | Remaining limitation |
|---|---|---|
| switch-negative-v9a | Exact-marker native negative, named editable rail controls; direct raw coupon passes 38,760 triangles, lower sampled material discrepancy 0.171155%, max .182/.184mm | Rail/chamfer approximation, physical fit; modified variants not mesh-certified |
| case-full-42 | All 42 full native cuts on true seam + rounded upper sides; raw right733,060/left749,192 triangles, zero duplicate/degenerate/boundary/nonmanifold/winding, 1 component each. Cap guards zero, all markers retained | Full global crossing/physical slicing not yet certified; wiring, hardware, MCU, center and cover integration outstanding |
| saddle-v23 | True native 2mm shell, toroidal/spherical dish, native R6 lip + R1 blend and stem; canonical raw55,172 clean, sampled max .066/.065mm | Proprietary loft approximation, stem fit. Source tilt has unbounded regions, upright alternative 14mm bridge needs slicer and physical print |
| center-battery-door | Native battery/latch/reset/insert center stage, separate universal M4 door v2 | Archived center mesh fails 13 pole defects; newer raw-clean candidate pending in separate source revision. Reset R6/battery details/physical fit still unverified |
| center-power | Native eight rounded power groups, .03006% sampled mismatch; integrated center review BRep, 38,776 raw-clean local front coupon | Archived center raw blocked by inherited pole records. Newer raw-clean candidate source pending; right palm MCU separate. |
| solid-macro-v2 | One-piece genuine 1×3 solid, raw closed one component; peaked underside experimental groove | Older V2 negative, not latest V9a. Physical fit and support-free print pending |
| wiring-three-key | Three actual oriented keys, native V6 .05 sockets, source Ø2mm trace, 0.8mm guard pass, raw clean | Bounded route only, not 16-net electrical continuity; new bend/end details and rear joint collisions documented |
| m4-direct-registration | New two-integral-part M4×8 SHCS scarf, integral support-oriented registering shoulders + primary locator/secondary floating locator; generic tight/nominal/loose coupons raw clean | Deliberate redesign, not original seam; actual full case/wiring/strength/warpage placement still unresolved |
| configurator-studio-v4 | Viewport-first UI, true WebGL depth buffer + stable yaw camera, honest offline layout, native loopback backend. Independent 30 orbit poses each 6/21/42 caps visible at pitch≥.8, render-order invariant software raster; real HTTP CAD smoke valid | Actual GPU browser screenshot unavailable; all CAD modes still scoped, full integrated case UI not ready |

## Key decisions / interfaces

- Original solid 23mm stock, flat Z-up on bed; no conventional hollow case.
- Original nominal vertical seam .1mm. Any larger gap labeled experimental.
- Original Ø.05mm retainer connector topology-only for one STL. **Never
  enlarge.** It is not printed load-bearing material; deliberate multipart
  export is distinct, not disguised geometry change.
- M4×8 socket-head cap screw common candidate; actual hardware supplier
  dimensions and fit test required, no separate countersunk standard.
- Native layout pitch19mm, shoulder140mm, source staggers, nominal right yaw6°,
  mirrored left key positions/opposite yaw with same cutter handedness.
- Electrical roles provisional: 42 keys/84 terminals, four row and twelve
  column nets. Complete continuity/access/keepout work outstanding.

## Rebuild

1. Switch-negative: run python direct_test_v9.py 0.05 in its directory.
2. Case: regenerate seam, both upper sides, rounded stages, then both full
   lower integrations with --regenerate-tool per component README. That
   flag uses native source rather than omitted generated native STEP cache.
3. Center-power consumes only regenerated source-native center battery/latch
   intermediate. Generate center-battery-door via center_stage.py first,
   pass produced center-stage.step to power_integrate.py as its center-native
   argument. Never substitute original reference geometry.
4. Other component README documents native commands and limits. UI server
   binds loopback only, not public; offline HTML is a layout preview, not CAD.
5. Run python check_sources.py for Python/JS syntax and JSON parse; it does
   not regenerate CAD, verify all geometry, slice, or certify physical fit.

Further source checkpoints should preserve the existing source and indicate
changed stages. No generated binaries belong in this tree.
