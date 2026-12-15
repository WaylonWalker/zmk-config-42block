# Measured-cap experiment

The current native baseline remains unchanged and REVIEW_REQUIRED. The original supplied STEP files were independently inspected with OpenCascade: their standard underside is rounded, but the saddle base is flat (18 mm outer, 14 mm inner). The MX cross roof is the R32 sphere centered at Z=34.8 mm, not a flat Z=3.6 mm ceiling. The stem cylinder has a 0.2 mm lower blend and 1 mm upper blend. See the source hashes, measured section widths/perimeters (expressed as equivalent rounded-square radii), and analytic face dimensions in [cap-reference-features.json](../reports/cap-reference-features.json).

Run from repository root:

```sh
python cad/keycaps/tools/build-measured-caps.py
python cad/keycaps/tools/build-measured-caps.py --evaluate
```

The experiment uses separate measured skirt profiles, a filleted loft for the MX boss, and a spherical roof on the cross cut. It is intentionally not a replacement for the accepted source. The lower standard rim has a 0.02 mm numerical approximation at the tangent plane, the upper rim and cavity taper remain approximate, and the original 0.2 mm cross entry fillet is not yet reproduced. Strict pass, if achieved, is only a geometry result. Original STEP comparisons and physical switch fit are still required. No tolerance has been relaxed.

CI publishes the separate candidate artifact with strict logs; rejected candidates never emit STL/PNG deliverables or enter the normal artifact index. The previous review artifacts remain available unchanged.
