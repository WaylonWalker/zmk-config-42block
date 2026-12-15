# Porta John v6 — feature-based center bridge and left reference diagnostic

This additive patch is for the existing extracted `porta-john-v3` folder (v4/v5 patches may already be present). Original CAD, STL and native models are unchanged. No Sculta 0.4.6 execution was available during generation; strict mode stays on.

## Install and run

```bash
unzip porta-v6.zip
bash porta-v6/apply.sh porta-john-v3
cd porta-john-v3
./review-v6.sh
```

If center fails, run `./review-v6.sh stages` to build successive prefixes of the Sculta script, stopping at the first failure. Individual tests: `./review-v6.sh center` and `./review-v6.sh left`. Reports have separate filenames to avoid overwriting earlier runs.

## New center feature model

A single exterior loft (same measured profile method as v5, with coordinates rounded to six decimals), plus ten subtractive stages: stepped annular underside recess and main pocket, two insert pockets, two holes in the retained central island, reset recess and auxiliary button relief, tapered front connector opening, and the large cross-body harness cavity (2–11 mm Z, intentional side exits). The small branch connections, narrow traces, rear joint grooves and final edge details are not yet modeled. Hardware fit is not certified; no full 0.4 mm wall audit. The original battery sketch anchor is preserved in the original project, but the modeled underside recess has not been physically verified as a battery fit. The original STEP remains the reference. This is not a print-ready replacement.

The independent OpenCascade reconstruction uses the same loft points and equivalent revolved profiles (analytic circles rather than Sculta facets). All ten cuts passed CAD validity, result is one solid; STL is watertight with consistent winding. Reference-preview contains the independently generated STEP and STL. These are not Sculta exports. Volume agreement is roughly 98.25%, not a surface-accuracy measurement.

## Left body

The new STEP-derived tessellation has 140,466 triangles, within the 200,000 input-face limit, and is one watertight consistently wound component. No global intersection audit has been performed; original STEP fails OCC validity. It may reveal further geometry errors once imported. It is diagnostic only and is not a repair or a substitute for a native feature model.

## Reproduction

Tools require Python, numpy, shapely, trimesh and cadquery. The generation scripts operate on the existing original project. To regenerate the two diagnostic models:

```bash
python porta-v6/tools/generate-center.py porta-john-v3 porta-v6
python porta-v6/tools/retessellate-left.py porta-john-v3 porta-v6
```
