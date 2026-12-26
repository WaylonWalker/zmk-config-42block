# Source-only replay boundary
Run measured6 native prelabel generator from sibling dec26-tmk9005-r02-9006-r04-tagless as described in its source-only replay note, then:

    python edge_successor.py side --repo ../dec26-tmk9005-r02-9006-r04-tagless/source-repo --helper ../dec26-tmk9005-r02-9006-r04-tagless/helper --side-step /your/generated/engineering-measured6-side.step --out fresh-edge

Actual historical R05 proof is a bounded engineering alternative only, no physical approval and no replacing current R04. Source-only consolidation not replayed. Original binary digests retained, not binaries.
