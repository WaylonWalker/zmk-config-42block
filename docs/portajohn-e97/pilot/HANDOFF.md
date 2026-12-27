# Porta John 42 pilot handoff

The BOM, wire-allowance calculator and timed assembly matrix are in payload `00e3bf9779b2f02ead96816e75b2b98ed088377e`, based on coordination checkpoint `4821dda096f33234358239411772a2977247a411`. The engineering references stay on the `e97` workstreams. The canonical Dot checkpoint is `a242a0c`.

- [Parts, measurements, supplier references and acceptance sequence](README.md)
- [Purchasing quantities and cost assumptions](parts.csv)
- Verified 42 unique positions, 20 local bus estimates, 1,860 mm bare-wire allowance and 6,665 mm provisional stranded-wire allowance. The purchase plan reserves 3 m and 10 m respectively. The final native terminal and withdrawal route determines individual cuts.
- Estimated purchase allowance is $93.34–189.55 USB-first, $14–36 additional battery stage, and $107.34–225.55 combined. The bounds assume US pricing, stock pack sizes and the documented five-part filament baseline.
- `python docs/portajohn-e97/pilot/check_pilot.py` and `git diff --check` passed. The script checks the exact pinned source layout and recomputes the estimates.

Remaining inputs from Waylon are the actual tested V9a socket and switch lot, printed seam/coupon screw and insert stack, installed controller and USB plug envelope, switch/reset samples, exact protected battery/connector variant and real wire OD. The candidate branch still needs verified connector retention, latch and full service path, including battery, driver, desk and cover clearance. Record first-article slice-warning disposition, continuity, USB tests and mechanical service before treating the pilot as complete.

CAD service checkout `8426ab8e88f9852efbe124b22e3fb32bf371ab1a` adds the `{x=±24 mm, y=25 mm}` portal pair, four provisional Ø2.2 mm keeper holes and 15.6874 mm swept stubs. The BOM keeps its purchase allowances. Final lengths require terminal reaches and slack measurements. The blocked front M4 path and unqualified carrier retention remain first-article gates. [CAD handoff](https://github.com/WaylonWalker/zmk-config-42block/blob/8426ab8e88f9852efbe124b22e3fb32bf371ab1a/cad/v22/coord-e97-harness-service/HANDOFF.md)
