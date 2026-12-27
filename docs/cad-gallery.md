# Native CAD gallery and downloads

The main gallery shows only models with every lower switch position cut from actual native source. The other layouts are listed as pending full population, with their genuinely generated six-cut representative models available below in a separate engineering proof section. Each image and archive names its exact source commit, variant and verified scope. No model is a parts release. Gallery previews are explicitly not print-eligible and have no verified current native part/revision mark. Fresh proof manifests use strict boolean print_eligible=false and native_label_verified=false. Historical manifests without these fields remain previews (not positive evidence). The gallery index states both flags globally and for every available variant, including retained previews. A temporary or durable engineering archive link does not change print eligibility.

- **Full lower population**: each switch position was cut from native source; a three-piece or split fit and print is not implied.
- **Representative**: actual native stock and keywell with three complete switch cuts per hand. A joined center is raw stock unless the proof explicitly says otherwise. Do not print this as a full keyboard.

Every image is rendered from the current run's native STL outputs. Exact raw topology must pass before a model appears in the gallery. Failed variants do not replace their last successful image; retained previews show the original source SHA. No placeholders or reuse of another model's hardware.

The [CAD workflow](https://github.com/WaylonWalker/zmk-config-42block/actions/workflows/native-cad-proof.yml) makes engineering proof ZIPs containing STEP/STL, proof metadata, and raw audits. Actions artifacts expire. A direct ZIP link is shown only when GitHub reports the exact source run, commit, artifact name/ID and a future expiry. The link says when it expires; GitHub sign-in may be required. Otherwise the gallery links the run details, not an unverified download. File names include the geometry scope, not just the keyboard model.

Durable files are only linked once an actual commit-addressed prerelease is published. The draft-release workflow is manual and creates a draft only; it does not automatically publish anything. An engineering preview is not a production keyboard kit. Firmware artifacts remain separate.

Gallery images and metadata live on the `cad-gallery` branch, not the CAD source branch. Source branch updates happen only after successful rebuilds, and the gallery never commits STL/STEP binaries.

## Full native compact and narrow variants

The canonical proof workflow can build all three native components for Compact 289 and Narrow 322 from a same-run, source-commit/digest-bound native preparation artifact. Relevant source changes automatically enable the full-family jobs; manual dispatch can override this with `full_family`. Each component must pass every native key/marker or center crossover check and raw mesh topology. The gallery independently verifies the actual raw files, preparation and component hashes, and source evidence before showing a fully populated layout. The published native STEP is directly tessellated for the joined center only after strict directed native material equivalence; no mesh repair.

A full successful layout supersedes its representative proof; later incomplete builds cannot downgrade it. The compact source proof includes the center hardware and shared route only, not final assembly/fastening. Narrow full lower population proves native key cuts and center crossovers, not variant hardware/wiring. Downloads remain engineering proofs, never production print certificates.


## Separate TickleMyKeys engineering review

The [engineering-review workflow](https://github.com/WaylonWalker/zmk-config-42block/actions/workflows/ticklemykeys-swarm-review.yml)
is separate from the canonical native gallery workflow. Its review package
records all requested targets (verified, partial, failed, missing, invalid).
The T3 branch alone may publish its independently verified rendered subset to
the separate `cad-gallery-swarm` branch; partial or missing targets never
replace an existing verified image. The canonical `cad-gallery` publication
policy is unchanged. The review completeness gate fails if any requested
target is unverified, absent or invalid, even while good evidence is retained.
See [engineering-review reproduction](ticklemykeys-swarm/REPRODUCE.md).
