# Right housing

`native/porta-right-seats.sculta` is the current experimental native source. The 21 switch-seat cuts run thumb-first and all pass strict Sculta 0.4.6 evaluation. Post-cut bridges reconnect the retained socket cores. The final STL audit reports one watertight component.

`native/porta-right-blank.sculta` is an inferred exterior loft with an integral right palm rest. Its lower profiles and housing seam are provisional. `native/porta-right-deck.sculta` is a separate fallback study.

Reproduce the strict checks from the repository root:

```sh
./cad/build.sh right stages
./cad/build.sh right mesh
./cad/build.sh part --name right-seats --format step
./cad/build.sh preview --name right-seats --size 4096 --view iso
```

`experiments/` records lower-web candidates that failed strict Boolean validation. The production seat source keeps the last strict-passing web profile. The section comparison reports up to 2.7999 mm boundary distance near the thumb-seat web. Physical socket fit, minimum housing walls, and printability remain unverified.
