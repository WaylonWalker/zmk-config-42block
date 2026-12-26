# Source-only replay boundary
This checkpoint omits all prior STEP/STL and actual render binaries; original archive exact digests retained separately in SOURCE-ARCHIVE-PROVENANCE.json. To recreate the prior measured6 native prelabel BRep from editable source, run:

    python v3_measured_candidate.py --repo source-repo --helper helper --out fresh-measured
    python compact.py center --repo source-repo --helper helper --side-step fresh-measured/engineering-measured6-side.step --out fresh-tagless
    python compact.py side --repo source-repo --helper helper --side-step fresh-measured/engineering-measured6-side.step --out fresh-tagless

The compact script independently regenerates and checks exact material directional difference of that supplied prelabel native generated BRep; it is not reference/donor CAD. STEP byte hash after regeneration can differ; actual native material proof matters alongside raw gate. Fresh end-to-end CAD replay of this consolidated source-only stage has NOT run (unstable cloud; prior archive actual native audits retained). Actual R02/R04 historical print plate uses separate exact native source triangles and 6 mm gap; not an assembled fit proof. Existing R04 physical print should not be discarded in favor of R05. Label R02 "9005 / R02 / N25", R04 "9006 / R04" compact native own audited format, not automatically identical to generic helper full ID and signed fit text contract.
