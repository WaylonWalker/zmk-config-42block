# Native CAD gallery and downloads

The main gallery shows only models with every lower switch position cut from actual native source. The other layouts are listed as pending full population, with their genuinely generated six-cut representative models available below in a separate engineering proof section. Each image and archive names its exact source commit, variant and verified scope. No model is a parts release.

- **Full lower population**: each switch position was cut from native source; a three-piece or split fit and print is not implied.
- **Representative**: actual native stock and keywell with three complete switch cuts per hand. A joined center is raw stock unless the proof explicitly says otherwise. Do not print this as a full keyboard.

Every image is rendered from the current run's native STL outputs. Exact raw topology must pass before a model appears in the gallery. Failed variants do not replace their last successful image; retained previews show the original source SHA. No placeholders or reuse of another model's hardware.

The [CAD workflow](https://github.com/WaylonWalker/zmk-config-42block/actions/workflows/native-cad-proof.yml) makes engineering proof ZIPs containing STEP/STL, proof metadata, and raw audits. Actions artifacts expire. A direct ZIP link is shown only when GitHub reports the exact source run, commit, artifact name/ID and a future expiry. The link says when it expires; GitHub sign-in may be required. Otherwise the gallery links the run details, not an unverified download. File names include the geometry scope, not just the keyboard model.

Durable files are only linked once an actual commit-addressed prerelease is published. The draft-release workflow is manual and creates a draft only; it does not automatically publish anything. An engineering preview is not a production keyboard kit. Firmware artifacts remain separate.

Gallery images and metadata live on the `cad-gallery` branch, not the CAD source branch. Source branch updates happen only after successful rebuilds, and the gallery never commits STL/STEP binaries.
