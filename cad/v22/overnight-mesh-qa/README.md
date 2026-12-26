# Binary STL manifold audit

Run this standalone gate alongside the existing raw mesh QA when checking a
source-exported part. It reads one binary STL, emits a JSON report with the
SHA-256 of the audited bytes, and uses Python 3.11 or later with only the
standard library. The Linux invocation below caps process address space at
2 GiB. Run parts serially.

```sh
prlimit --as=2147483648:2147483648 -- \
  python3 -B cad/v22/overnight-mesh-qa/audit_stl.py --expected-components 1 part.stl
```

Omit `--expected-components` if the expected shell count is unknown. The
audit counts components by faces sharing complete edges. Intentional
separate shells can pass when every shell is closed and the total matches
the supplied count. Exit status is 0 for a pass, 1 for a failed gate, and 2
for input, resource, or invocation errors.

Vertices match by numerical equality of their stored binary32 coordinates,
including equality of positive and negative zero. Every edge of the
closed surface must have two incident faces, traversed in opposite
directions. The link of a vertex has one node per incident mesh edge and
one link edge per incident triangle. A closed manifold vertex has one
connected link and degree two at every link node. Two tetrahedra sharing
only a vertex give that vertex two link cycles even though every mesh
edge has two incident faces.

The report counts all defects and shows up to eight failing vertex links.
An edge with a single incident face is counted as a boundary edge, and an
edge with more than two is counted as nonmanifold. Shared edges of any
incidence contribute to component connectivity. Facets with a repeated
vertex fail the gate and are excluded from the connectivity calculations.
Duplicate facets also fail, regardless of winding.

The parser accepts 1 to 1,000,000 fixed-size binary STL facets per run.
Memory scales with mesh size. The audit covers coordinate topology and
local winding, with geometry checks such as collinearity of distinct
vertices, signed volume, intersections, and STEP equivalence left to
separate gates. Stored facet normals and attributes are ignored.

```sh
python3 -B -m unittest discover -s cad/v22/overnight-mesh-qa -v
```
