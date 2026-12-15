# CAD quality contract

A strict kernel pass is necessary, but does not establish that a component is ready to print or that it matches the original design. Distinguish these independent levels in status and review artifacts:

| Level | Evidence required |
| --- | --- |
| Strict evaluation | Pinned kernel, no shifted Boolean tools or invariant violations |
| Printable topology | Independently exported mesh: expected connected components, closed manifold, consistent winding, no degenerate or duplicate faces |
| Shape fidelity | Reference hashes, section comparisons, both directed surface-distance distributions, critical mating feature dimensions |
| Surface quality | Continuous intended curved regions, inspect sections and geometric face normals (not shaded vertex normals); no terraces introduced by constant-height extrusions |
| Design intent | Named parameters and reusable features; routine dimension edits do not require re-slicing the original STEP |
| Fit and assembly | Installed transforms, interface clearances, no unintended overlaps, switch travel and socket retention |
| Routing | Verified electrical net topology and clearance/wall audit on final solids, with intentional openings explicitly excluded |
| Physical validation | Measured hardware and prototype fit/print tests |

Do not label a component complete until the applicable levels pass. A development approximation may still be published when labeled as such.

## Current corrective work

- The left keywell evaluates strictly but its exported STL has 22 disconnected components in CI run 49409896120. Repair the geometry and independently verify one connected printable solid.
- Both caps now use lofts and curved cuts; their latest shape fidelity and normal continuity checks fail. Retain the smooth candidates and refine them against STEP sections. Both underside plates and the battery door still use section-layer reconstruction. Preserve these as diagnostic baselines, not finished parametric models. Replace curved regions with feature-based geometry, including lofts or analytic cuts. Finer terraces and smoothed render normals are not acceptable final fixes.
- The right housing has provisional exterior geometry and added retention bridges. Check the actual DUROCK socket envelope and the reported 2.7999 mm local cutter discrepancy before certifying fit.
- Full native assembly and electrical routing remain incomplete.

For each replacement, publish original/new sections and close-ups, critical fit dimensions, strict and independent mesh reports, and the exact source revision. Surface-normal orientation statistics can flag terracing but cannot alone certify smoothness or reject intentionally flat features.

Reference assets are local-only today; a future reference retrieval mechanism must preserve their hashes and make fidelity checks reproducible. Do not silently substitute a different reference.
