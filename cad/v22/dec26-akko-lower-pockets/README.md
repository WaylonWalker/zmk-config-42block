# Akko lower molding: drafted pin pockets

Photo-informed visual successor to `dec26-akko-visible-shell-precision`, source commit a3aa6aeae28826c1612ba841fed81b34b90f6c67. The underside of the owner's actual switch shows stepped surrounds at the two metal contact exits. V3 represented only uniform rectangular through-passages. This successor adds two native ruled-loft shallow pocket tools surrounding the existing through-passages. The draft and radiused corners are editable; 2.65 × 1.90 mm external mouth, 2.25 × 1.55 mm shoulder, depth 0.28 mm and 0.13 mm lead are **inferred visual values**, not manufacturer dimensions. These leave at least 0.47 mm nominal floor at the shoulder. The existing contact openings/axes, peg and clipping shapes, overall envelope and upper components are unchanged. The raw owner photos are intentionally not included.

Build in the repository with CadQuery 2.7.0:

```sh
python mx_lower_pocket_v4.py ../
python render_pocket_review.py ../
```

The argument is the repository `cad/v22` directory. The scripts only use committed source: prior V3, unmodified V9a, standard raw audit and renderer. All outputs in `out/`. No donor mesh, geometry import, mesh repair, or modification of the operational negative.

Actual native result: 143 → 177 faces, removed 1.34767155 mm³, added 0, identical bounds. Nominal stock interference against frozen native V9a remains 30.22846638 mm³ for the lower positive; the provisional positive is still not physically seated. Original negative previously audited, not regenerated here. All other seven positive pieces unchanged; exact pairwise test does not increase existing overlap. All nine 0→3.3 mm housing travel samples clear; changed depth .34 mm variant valid. Both direct STL raw topology passes (new 8142 triangles, one component, zero duplicates, zero area, boundary, nonmanifold, winding faults). This is a visual engineering candidate; physical fit, pin/terminal construction and exact molded detail remain unverified. Do not print this visual positive as a functional replacement switch.
