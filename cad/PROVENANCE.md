# CAD source provenance

The CAD sources are consolidated from the committed local Porta John project, with the later layout-integrity audit from commit `9edd220`. The local source branch remains preserved in `~/git/worktree/porta-john-layout-audit` because its primary checkout has no configured tracking branch.

The migration includes the native and experimental models from `handwired-sculta` and `porta-john-v3`, the v4-v6 covers, center and left-side candidates, v7 cap/accessory STEP references and placement data, v8 routing evidence and router, v9 center returns, v10 right housing and strict audit work, and v11 provisional hardware models and FeatureScript input. The v3 routing sources are the consolidated copies of `porta-routing-v2`.

The target repository's ZMK firmware, overlay, keymap, and the PR #1 visual layout are preserved. The CAD audit now compares the geometry data with `config/portajohn.json` and keeps the v8/v9/v11 geometry copies for source comparison.

Original STEP and FeatureScript assets are retained under `reference/`. The v3 original housing STEP, v7 full housing-with-plate STEP, and v7 110-capboard STEP use Git LFS. Derived center STEP files and historical FeatureScript captures are labeled as derived or captured references.

Historical ZIP files, generated renders, STL/GLB preview meshes, duplicate meshes, and package-local Git metadata are not copied. The v11 assembly renders are not treated as source geometry. The five v7 FeatureScript captures are preserved with their source capture names and `.fs` extensions.
