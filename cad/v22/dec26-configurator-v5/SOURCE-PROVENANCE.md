# Source provenance / isolation

- Recovery source checkout: `2c35eeb5c47842dab5f00dcbb6f8943e937c7801`.
- Latest recovery checked read-only: `0989d33044b78c8971b11deb6ee480182a7f092d`.
- T3 reviewed read-only: `e8297ce1485d27114a0ea70bbb0aa1aef9f64658`.
- No diff in existing configurator directories between original recovery and
  T3. Latest recovery merge does not alter V5's referenced existing sources.
- V5 is a new isolated source-only directory; prior source, T3 ref and
  recovery branches untouched. Do not treat this checkpoint as a merge or push.
- `viewer.js` is the prior genuine GPU-depth renderer with obsolete proxy mesh
  implementation removed and actual shared native instance GPU buffers and
  yaw transformations added.
- `studio_native.py` preserves the existing source-hash/mesh-hash gates and
  actual native Blender render code; V5 modifies only camera, lighting/material
  parameters and Cycles sampling. No mesh edits.
- `native_assets.py` reads/generates actual source CAD in this repository;
  all generated asset and source evidence hashes are checked at runtime.
