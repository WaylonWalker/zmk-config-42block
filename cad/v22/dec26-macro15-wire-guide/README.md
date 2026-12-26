# Macro15 wire guide renderer

Source-only documentation generator for the verified stationary matrix
margin V2 plus the corrected removable-controller power/reset native
geometry. No original Onshape exports, user photos, or generated review
STEP/STL/PNG/PDF are included in this source stage.

The 16-page PDF and offline HTML are produced from actual source-native
curve centerlines (each native path length is verified against its stored
native audit), actual cold raw case mesh section, and direct native
female metal, keepout and pouch/case BRep sections. The diode is a separate
reference DO-35 native part section plus an explicitly electrical diagram.
It does not depict an inferred installed socket fit.

The genuine nice!nano manufacturer prohibits headers/sockets at B±. The
power rows of the guide deliberately label the mechanically verified
stationary battery paths as engineering candidates and require actual
board identification plus a manufacturer-approved dedicated battery
connection before power. This electrical release blocker is not resolved
by native mechanical collision checks.

Use CadQuery 2.7, NumPy and Matplotlib. To reproduce from the pinned source
checkout and prior native review outputs, set absolute directories:

    export SOURCE_CHECKOUT=/path/to/source-checkout
    export MATRIX_OUTPUT=/path/to/margin-v2/actual
    export WITHDRAWAL_OUTPUT=/path/to/withdrawal/native
    export COLD_OUTPUT=/path/to/macro15-cold-native-output
    export GUIDE_OUTPUT=/path/to/private/guide-output
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python render_guide.py
    cp GUIDE.md "$GUIDE_OUTPUT/"
    python make_html.py "$GUIDE_OUTPUT"

The input-sha256.json manifest records exact source/native-review bytes used
for this rendition; compare that manifest to the verified private source
artifacts before publishing. Geometry rebuilt from source may differ in STEP
storage metadata; do not silently substitute a different model or route.

GUIDE.md is the compact text-accessible version of the same wire sequence,
actual centerline lengths, uncertainty notes, calibration firmware links and
manufacturer caveats. Source paths are logical repo references, no private
owner photo or live credential.
