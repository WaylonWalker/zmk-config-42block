# Rejected lower-web experiments

These files preserve the lower-web trials described in `../generated/p0-investigation.json`. The production cutter remains `../references/mx-sculta/mx-native-fixed.sculta`, with the web starting at z=2.05 mm.

- `mx-native-web-lower.sculta` starts the web at z=1.95 mm. Its strict build fails on key 40.
- `mx-native-web-at-2.sculta` starts the web at z=2.0 mm. This improves one sampled section area, but the full strict build fails on key 18 after trying thumb order 39, 41, 40.
- `porta-right-web-2mm-order-39-41-40.sculta` is the generated full model for that order. From the `v10/` directory, re-run its saved strict failure with `sculta eval --strict experiments/porta-right-web-2mm-order-39-41-40.sculta`.
- The two `*.log` files preserve the failure output.

Do not use these candidates for a build. Neither passes all 21 strict seat cuts.
