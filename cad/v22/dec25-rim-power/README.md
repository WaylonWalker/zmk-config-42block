# Native source milestones: original top rim and physical power holder

- `cap_rim_chamfer.py` restores original 1 mm equal-offset inner keywell rim
  after the R4/R80 profile. Genuine native 45-degree ruled offset loft, lower
  material guard below z21.9 adds/removes zero on either side. Both full native
  sides regenerate and raw topology tests pass. Source-derived straight section
  matches original profile within numerical error. Complete global crossing
  check for this newly chamfered revision is pending. To rebuild place this
  script in a fresh generated copy of dec25-swarm/case-full-42, generate the
  full native lower halves, then run `python cap_rim_chamfer.py right` and left.
- power-holder: positive source-native holder and grip (distinct from cavity
  cutter), real installed fit check. Purchased switch body is an illustrative
  envelope only. See its README; physical fit/retention/electrical and
  complete assembly remain unverified.
- CI source under native-proof-ci provides a repeatable standard 42 proof,
  but neither this folder nor that workflow certifies manufacturing.
