# TickleMyKeys — native part identification and label print standard

**Status:** proposed manufacturing standard, pending A1 physical label qualification. This is not a blanket printability claim. Dimensions below are engineering starting targets to calibrate with actual printer, filament, build plate, font geometry and print profile.

## Identity and fit labeling

- Each independently printable body gets a stable catalog part number and revision, including both coupon halves, plates, doors, retainers, shims, caps, stands and separately printed sacrificial support bodies. Default literal mark: **TMK-#### R##**. A compact two-line mark is preferred over small illegible text.
- Native parametric CAD extrudes/fuses or engraves/cuts actual font outlines into the part. The printed identity must survive STL export and normal slicing/printing. No render-only overlay, AI image, texture, detached shared label or slicer-only modifier. Stable identity/revision and native font path/version/hash belong in the catalog/manifest. Use an independently unique ID/revision for genuinely different printable fit cases per catalog policy.
- **Tight, standard and loose:** each distinct printable variant must have its own native part ID/revision and actual individually rendered mesh, including every relevant coupon half, not a shared schematic or a combined gallery alone. Add the explicit numeric fit parameter on the physical coupon (e.g. `GAP 0.15 MM`, `OFFSET +0.10 MM`, as appropriate to actual native design). Do not substitute arbitrary numbers; use the source parameter and label whether a value is total clearance, per-side clearance, axial gap, radial offset, etc. Include the same value, units, reference faces/sign and actual CAD witness in the manifest and rendered proof. Mark placement must not change the measurement geometry. A common half identical across variants may retain its shared native identity if the variant sides remain physically unambiguous; never mislabel it as a dimension it does not control.
- Very small parts: first use two lines, approved tiny land or qualified 0.2 mm nozzle. Shortening to `#### R##` only if the catalog numbers remain globally unique/unambiguous and the owner explicitly accepts the shortened family prefix. Do not omit a part mark just because it is awkward. If no safe readable native marking location exists, flag a design blocker.

## Typography and geometry

Use a bold simple sans/monospace face. Start with Jost Bold (owner preference) if actual contours meet the following; compare DejaVu Sans Mono Bold or Liberation Mono Bold when Jost's digits/strokes/counters are unclear. Avoid decorative serifs/hairlines and ambiguous digits. Measure actual uppercase cap height and narrowest printable stroke and open counter/gap from native glyph contours, not font point size or CSS. Pin the exact font file and checksum.

| Profile | Cap height (actual native geometry) | Minimum stroke, open counter, inter-character gap | Relief height/depth |
|---|---|---|---|
| A1 0.4 nozzle, 0.2 mm layers baseline | Trial 3.5 mm; prefer **4–5 mm**, larger on roomy lands | Trial 0.65 mm; prefer **0.8–0.9 mm** | **0.4–0.6 mm** (2–3 layers); shallow 0.2 mm only as separate calibration exception |
| A1 0.2 nozzle, 0.08–0.10 mm layers optional tiny parts | 2.0–2.5 mm trial | 0.35–0.45 mm preferred trial | 0.24–0.40 mm trial |

The 0.4 nozzle is the normal production baseline. Do not rely on variable-width perimeters alone to save sub-nozzle strokes. Check every glyph in the actual sliced toolpath for the selected material and profile. Tiny-nozzle assignments require actual filament compatibility and coupon qualification; don't force all structural parts onto the slower 0.2 nozzle.

## Mark placement, support-free design and protected interfaces

- Hidden but findable: choose a flat, nonfunctional **up-facing in print** land (e.g. interior cover, underside-facing-in-use but upward-in-print safe recess, coupon non-datum face, sacrificial support extraction handle). Place so the human can read it naturally in intended inspection pose without mirroring. Record world-to-print pose and label normal/orientation. Never rotate an already qualified structural part just to fit a label.
- **Up-facing:** embossed 0.4–0.6 mm is the preferred low-risk method when free assembly/handling clearance exists above it. Recessed letters are acceptable only where plate/skin/ligament has demonstrable excess thickness and toolpaths remain complete.
- **Down-facing, bed-facing:** do not add protrusions that alter validated footprint, datum or first-layer contact. Relocate to an upward/side noncontact relief land first. Where unavoidable, use shallow bed-side recess only on a nonfunctional region, with native support-aware roof/chamfer, actual bridge/elephant-foot and first-layer checks. No sharp unsupported overhanging letter lips or hidden sacrificial islands.
- **Vertical:** prefer shallow engraving or bevelled/chamfered relief with confirmed supported layer growth. Arbitrary square-bottom raised glyphs can introduce unsupported horizontal overhangs; do not approve on visual render alone. Review overhang and bridge paths at actual print orientation.
- Initial edge land: at least 1.0 mm unmodified around mark from free edge/fillet transitions, prefer 1.5 mm on larger lands. Expand guards by qualified print/assembly tolerances and preserve original intended ligament/clearance, not only zero nominal intersections.
- Never mark 3-2-1 datum/contact or measurement faces, M4 insert boss or screw/head/driver/tip relief, anti-overtravel 1.6 mm minimum shell guards, alignment rails/pins, key-seat/stem/switch/diode/hotswap cutter, wiring trunks, side walls with functional fit, battery/controller holders, withdrawal corridors, latch, hinge, support separation/extraction gap, designed marker or sacrificial wall. Do not change original support or first-layer footprint merely to fit text.
- **Thin plates/caps:** the existing ~2 mm plate permits a 0.4 mm recess only where a verified 1.6 mm residual land is sufficient for that specific nonfunctional region. Preserve any stricter original drawing/loaded region minimum; never weaken the independently approved 1.6 mm M4 guard itself. Prefer emboss on a safe cap underside flange or native spare pad only if no interference with MX stems, travel or clips. If no adequate pad, use a different safe face, qualified smaller process or flag blocked.
- **Supports/tiny pieces:** mark a noncritical extraction handle or approved integral nonfunctional label pad without changing sacrificial-contact geometry or obstructing removal. Detached labels alone do not identify the actual printed body. Design native rounded/chamfered pad transitions and verify the pad itself does not worsen print support, fit or bed footprint.

## Native CAD, slicer and physical acceptance gates

Before release:
1. Every printable body has its native part number/rev and applicable variant-specific numeric fit label; identifiers match stable catalog, render, download name, native source/manifest. Tight, standard and loose each have individual actual-mesh render(s), visible identifier, numeric parameter and explicit units/reference semantics.
2. Compare marked and unmarked native solids: positive/negative geometry restricted to specifically declared safe land. Zero interference with all protected feature guards, retain old load-bearing wall/seat and operational clearances, no topology damage or unsupported new islands, raw watertight independent expected shell count. Validate exactly the print-coordinate mesh/pose rendered and downloaded.
3. Inspect actual Bambu Studio slice layer paths: each intended stroke exists; no merged/filled counters or missing letters; relief at least required resolved layers; no unintended disconnected path, bridge or support requirement; no first-layer scarring or interference. Verify human read orientation for each face (no mirrored underside text).
4. Print actual profile/filament/pose and inspect after normal support removal. Two people independently read the complete ID/rev and numeric fit label unaided at normal hand-held distance under typical lighting; no guess, missing digit, merged counter or detached text. Macro photos may document morphology but do not replace readability. Repeat fit/measurement and removal test to ensure label did not compromise function. Record material and lot/dryness, exact printer/profile/nozzle/layer, mark actual height/depth/stroke/gaps, native font/version/hash, source rev, mesh hash, print pose, photos, failed variants and accepted smallest coupon. Until passed, CAD/slicer review alone is not manufacturing qualification.

## Physical label coupon plan (proposed screening matrix)

Use real native CAD glyph solids/cuts with unambiguous catalog identifiers and a legend explaining each segment. Include all digits 0–9 and `TMK-#### R##`, plus `GAP 0.15 MM`/signed offset or equivalent actual test parameter. Avoid mixing identification with a functional gauge surface. Each native coupon piece itself has ID/rev.

| Trial family | Actual native matrix | Purpose |
|---|---|---|
| 0.4 XY legibility ladder | Jost Bold and bold mono; cap heights 2.5, 3, 3.5, 4, 5 mm; stroke/counter targets 0.45, 0.65, 0.8, 0.9 mm; choose representative feasible cross-pairs rather than force font distortions | Find reliable default, expose missing strokes/counters and numeral ambiguity |
| Up-facing relief | Emboss and deboss 0.2/0.4/0.6 mm; same font and size ladders as space permits | Compare crispness and clearance, 0.2 deliberately below default |
| Bed/vertical orientation | Separate shallow underside recess and vertical bevel/chamfer witnesses on thick noncontact pads | Reject elephant-foot/bridging/unsupported-lip cases not qualified in an up-facing sample |
| Thin-part witnesses | 2.0 mm cover stock; 0.4 mm engrave only at qualified noncontact region, plus safe emboss comparison; tiny part/support handle witness | See thinning, scarring and interference; test smaller native pad/label only if feasible |
| Optional 0.2 nozzle ladder | 2.0, 2.25, 2.5 mm actual caps, clear stroke/counter 0.35, 0.4, 0.45 mm targets, 0.24/0.32/0.4 mm relief at compatible 0.08/0.10 layer quantization | Qualify tiny parts only; use actual compatible filament/profile |
| Tight/standard/loose identification proof | Three native fit variants at catalog/source numeric values, individually rendered and physically printed/labeled for comparability | Confirm each part can be identified without packaging or visual ambiguity; preserve exact measured fit features |

Print at least two copies of each intended production-relevant trial using the actual production filament/color and profile; use at least one typical dark and one light filament where relevant. Invalid font geometry or weak/thin strokes remain failures even if one lucky print succeeds. Do not claim the minimum from point size or a render; prefer the larger robust default where available.

## Primary manufacturer evidence

- [Stratasys Direct FDM Design Guide, §3.9 Text, p. 7](https://www.stratasys.com/siteassets/sdm/content---website-storage/design-guides/dg_sdm_fdm_0725a.pdf?v=490918#page=7): bold monospaced 24+ pt as a conservative industrial baseline. Typography point size is not identical to CAD outline/cap height; not this specific A1 guarantee. 
- [Prusa, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): 0.4 mm nozzle example uses ~0.45 mm extrusion width; small wall/feature resolution and underside chamfer vs fillet control. 
- [Prusa, Arachne perimeter generator](https://help.prusa3d.com/article/arachne-perimeter-generator_352769): thin lines/text benefit from variable extrusion widths but minimum feature threshold and geometry still govern line generation.
- [Prusa, Elephant foot compensation](https://help.prusa3d.com/article/elephant-foot-compensation_114487): first-layer widening affects bed-facing detail; compensation is profile dependent.
- [Bambu A1 specification](https://store.bblcdn.com/s7/default/be1cfa84d0bd42dfb72d44cd16c1c907/A1_Spec_EN_1214.pdf#page=1) / [Bambu A1 hotend](https://bambu-lab-global.myshopify.com/products/hotend-with-nozzle-a1-series): 0.4 mm standard; 0.2 mm optional higher XY detail with thin extrusions; verify material compatibility.
- [Prusa Text Tool](https://help.prusa3d.com/article/text-tool_399460): texts have size, depth and surface-normal/orientation parameters. We use native CAD outlines, not the slicer-only workflow.

These sources support the qualitative manufacturing choices. The label dimensions and screening matrix above are explicitly our calibrated project targets, not directly transferable manufacturer's limits or physical proof.
