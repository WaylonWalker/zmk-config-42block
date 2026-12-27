# Macro9 source CAD

Both targets build from the tracked Python sources and write into a new output directory. They run independently and can be invoked from any working directory. The verified runtime uses Python 3.12.13, CadQuery 2.7.0 and cadquery-ocp 7.8.1.1.post1 with the [v22 requirements](../requirements.txt).

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python cad/v22/swarm-products/build.py macro9-usb --output /tmp/macro9-usb

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python cad/v22/swarm-products/build.py macro9-wireless-modular --output /tmp/macro9-wireless-modular
```

Each part has an assembly-world `.step` and `-WORLD-RAW.stl`, plus a `-RAW.stl` with Z normalized to the build plane. Both STL files come directly from kernel tessellation. `audit.json` records each geometry filename and SHA-256, STEP round-trip volumes, single-shell raw mesh and vertex-link results in both poses, and nominal fit checks. It also measures each of the nine Ø0.05 × 0.5 mm retained V9a markers on the delivered STEP. The audit uses exact-coordinate mesh topology and sampled hatch motion. Slicing, support removal, self-intersection screening and physical fit are separate checks.

Each target also exports `mechanical-housing-assembly.step` with named parts in their nominal installed poses. USB has two solids, the case and cover. Wireless has four solids, the upper and lower modules, cover and battery door. The build reopens the STEP and verifies the named parts, solid count, bounds and volumes. These mechanical subassemblies exclude the controller, fasteners, battery, wiring, switches and wireless barrier envelope.

## USB

The near-square 92 × 84 × 20 mm housing has a 60 × 60 mm well and a 19 mm key pitch. It exports `case` and `bottom-cover`. The audit checks the four checkpoint M4×8 stations and the installed native Reference13 mechanical proxy in the checkpoint pose, including the compact 45°-shouldered bay and small front port. Controller capture, plug insertion, actual fasteners, reset access and wiring still need fit tests. [USB housing](../dec26-macro9-compact-usb-housing/) · [Near-square layout](../dec26-macro9-near-square-layout/) · [Reference13](../dec26-nrf-reference13/)

## Modular wireless

The 92 × 84 × 31 mm housing exports `upper-key-module`, `lower-electronics-base`, `bottom-cover`, `battery-door` and `barrier-envelope`. The upper key slab is cut at local Z0 and then raised to world Z11. The audit checks four M4×8 module join stations, three cover stations and two hatch stations against the separate measured EEMB pack, noncompression and terminal guards. It samples eight downward hatch positions through 15 mm with both hatch fasteners removed. [Module](../dec26-macro9-compact-wireless-modular/) · [M4 join](../dec26-macro9-compact-wireless-M4/) · [Service hatch](../dec26-macro9-compact-wireless-service/) · [Measured EEMB source](../dec26-measured-eemb/)

The barrier file models the 1 mm insulating envelope for fit review. Material, retention and electrical isolation require validation on hardware. Other open checks include the compact controller mount, final front connector access, lead routing and service motion, real pack clearance, fastener fit and print support.

The near-square and base modular checkpoints entered Git at `4f4f410666f8e71b59c860d66d90efd67fbb4dca`. The USB housing, wireless join and wireless service hatch entered at `7943b6cb7523f977fca008e6e2e74c3a9dc71219`. The CLI regenerates the locked [V9a cutter](../dec25-swarm/switch-negative-v9a/) and the tracked board and battery reference geometry. STEP files generated within the run preserve the checkpoint feature boundaries. Prior STEP/STL donors are unnecessary for both targets.
