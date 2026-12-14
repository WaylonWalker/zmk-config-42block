# Porta John v9 — original center return paths (experimental)

The four v8 straight grooves passed Sculta strict mode. This separate candidate rebuilds the v6 host and replaces those four straight cuts with four continuous mitered tubes, following 18 matching cylindrical face intervals of the original plate-bearing STEP. **Do not append these cuts to the v8 model**: that would duplicate the straight runs. All prior packages remain unchanged.

Run `./build.sh stages` for four incremental builds, or `./build.sh` for the complete part. Default 2048 px; `SCULTA_RENDER_SIZE=4096 SCULTA_RENDER_VIEW=iso ./build.sh` overrides it. All models remain experimental and not print-certified. The v9 cuts have not been run in Sculta here.

Independent OpenCascade reference STEP/STL are in `reference-preview/`. The report records the volume removal of each stage, plus the clipped 1.4 mm-radius mitered guard volume, its intersection with the pre-cut host, and outside volume. The open underside is deliberately exempt and 2 mm at both ends of each original path is excluded. This is not a certificate for the final Sculta mesh or all lip/joint walls. The cutter endpoints extend 0.5 mm beyond the original measured endpoints to avoid a coincident seam (unextended G2 produced a silent no-op in OpenCascade). The nominal channel diameter stays 2 mm. G1–G4 correspond to candidate R0–R3 based on physical row order, not verified electrical continuity. There are no confirmed switch-to-channel connections or controller pad assignments yet.

To regenerate with CadQuery, NumPy and trimesh installed, run `python tools/generate.py /path/to/porta-v6/reference-preview/center-features.step`. The native baseline source and original face evidence are included. The baseline STEP is in v6, not duplicated here. The firmware geometry snapshot preserves all 42 keys and six saddle thumbs; this is a center-body patch, not a new capped assembly.

Next: connect groove ends to the measured side-body paths, verify terminal assignments, recover column wiring and controller fan-out, certify final assembly clearance including plates, and rebuild both main bodies natively.
