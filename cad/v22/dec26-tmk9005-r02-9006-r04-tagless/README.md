# Direct, tagless calibration pair
TMK-9005 R02 center 9005 / R02 / N25 and TMK-9006 R04 measured 6mm insert side 9006 / R04. N25 means nominal .25 mm matched receiver clearance, not insert pilot diameter. Existing witness and 3-2-1 contact geometry preserved. Standard M4x8, actual 6mm measured insert in side. Explicit monoline native rectangular/diagonal glyph primitives, cap 4.4, stroke .86, gap .9, engraving .5. Actual projected .4/.8 test passed both. Full 1mm surrounding uncut land gate, all ten exact hardware/mate/roof guards zero. Both individual raw meshes clean. No tag. Existing exterior sharp corners are historical and not addressed by this label-only candidate. Physical readability/fit and slicing not yet validated.

Rebuild native source with CadQuery 2.7/OCC:
python compact.py side --repo source-repo --helper helper --side-step input/engineering-measured6-side.step --out replay
python compact.py center --repo source-repo --helper helper --side-step input/engineering-measured6-side.step --out replay

The supplied input BRep is direct native generated measured6 candidate from the included v3_measured_candidate.py; each replay independently reconstructs and exact compares it to the source generated side. Combined STL uses exact separate mesh triangle records, rigid translates side X+16mm only, minimum gap6mm, no solid joining or remesh.

Print both bed down as provided, supports disabled, .2mm layers, .4 nozzle, three walls. Heat-set measured insert flush only in side. Let cool fully, register Y stop, hand start M4x8 and tighten gently; measure both seam ends and step. Do not force an unseated insert, file datum faces, or assume excessive torque is safe.
