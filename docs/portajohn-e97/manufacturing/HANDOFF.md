# Porta John e97 manufacturing handoff

## Payload and branch

- Payload commit: `374a37fef0f7a9960d00583336c16034e4c6d40a` (`Complete Porta John A1 manufacturing evidence`).
- Branch: `coord/portajohn-e97-manufacturing-a1`, based on manufacturing commit `d6ffce0d694422d849c3f8ea2d05492d882cbef2`, itself based on pinned source `e97e3485e274074e3a7dd338a504ae193193461f`.
- Source evidence: workflow run `52038115222`, artifact `gallery-joined42`, artifact ID `17946968790`.

## Completed evidence

All five artifact STLs were SHA-256 checked and sliced with Bambu Studio 02.09.02.65. Resolved effective settings are the Bambu Lab A1 0.4 mm machine, 256 × 256 × 256 mm volume, 0.20 mm Standard process with 15% infill, support disabled, auto brim, and installed stock Bambu PLA Basic with 1.26 g/cm³ density. Complete flattened machine, process and filament inputs, all five machine G-code include templates, and Bambu's `--export-settings` JSON are preserved under `profiles/`.

| Part | Filament | Model time | Bridge tags | Part warning |
|---|---:|---:|---:|---|
| Right shell | 119.70 g | 3 h 37 m 48 s | 303 | Floating regions |
| Left shell | 120.77 g | 3 h 40 m 31 s | 298 | None |
| Center shell | 106.24 g | 2 h 4 m 5 s | 32 | Floating cantilever |
| Power holder | 0.88 g | 6 m 7 s | 7 | Floating cantilever |
| Power grip | 0.21 g | 1 m 45 s | 1 | None |

Totals: 347.80 g, 9 h 30 m 16 s model time, 9 h 31 m 51 s total estimated print time. Assumed $20/kg filament cost is $6.96. Bridge tags are feature-section labels, not strength evidence. Bambu also logs no filament colors for the STL inputs and the organic tree support preset default; effective support generation is off.

## Remaining tasks and blockers

- Physical printing and inspection remain unperformed. No actual weight, fit, strength, bridge quality, adhesion, assembly time or electrical function has been measured.
- The gallery remains engineering-preview scope. Controller and harness routing, covers/service doors, approved fasteners/inserts and final electrical integration are incomplete or not validated in this manufacturing package.
- Before a supervised prototype print, review the 3MF poses and decide whether to reorient or enable supports for the right shell, center and power holder floating-region warnings. Current slices have supports disabled.
- Before assembly, use approved mechanical hardware and routing definitions; then perform and record dry fit, continuity/short, power, firmware/key-scan and service-access checks.
- No CLI slice remains blocked: the exact unchanged center STL now exports a valid 3MF under the resolved full A1 256 mm profile.

The numbered handling and conditional fastener/harness/electrical time ranges are in `estimates.json`; they are planning allowances, not observed times.

## Verification commands

The full replay command downloads the pinned GitHub artifact, verifies every STL hash, resolves and compares the full profiles, exports all five 3MFs and effective settings, and runs the replay validator:

```sh
./docs/portajohn-e97/manufacturing/replay-slices.sh /tmp/portajohn-e97-replay-final
```

Evidence and profile snapshot checks:

```sh
python docs/portajohn-e97/manufacturing/validate_evidence.py
python docs/portajohn-e97/manufacturing/validate_slices.py /tmp/portajohn-e97-replay-final
git diff --check
```

Required tools are `gh`, `bambu-studio` 02.09.02.65, Python 3, `unzip`, and the matching installed Bambu profile tree. `BAMBU_PROFILE_ROOT` and `BAMBU_DATADIR` may select non-default locations. The 3MF archives are checked with `unzip -t`; validators compare source hashes, exported effective settings, 3MF metadata, G-code weights/times and Bridge tags. Bambu's time estimate can vary by seconds, weights by 0.01 g and Bridge tag counts by one segment between replay runs; the validator allows those small replay variations.
