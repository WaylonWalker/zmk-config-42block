# TickleMyKeys progress for Dot

## Film review

- [Latest labeled 10-second exploded view](film/renders/explodevid/porta-john-42-explodevid-16x9-labeled.mp4)
- [Unlabeled 10-second cut](film/renders/explodevid/porta-john-42-explodevid-16x9.mp4) and [3-second proof](film/renders/explodevid/proof/porta-john-42-explodevid-proof-16x9-labeled.mp4)
- [Contact sheet](film/handoff/explodevid-contact-sheet.png), [storyboard](film/handoff/EXPLODE-STORYBOARD.md), and [exploded film notes](film/handoff/EXPLODE-README.md)
- [Editable exploded film scene](film/blender/porta-john-42-explodevid.blend), [iteration 2 assembled scene](film/blender/porta-john-42-iter2-assembled.blend), and [iteration 2 exploded scene](film/blender/porta-john-42-iter2-exploded.blend)
- [Earlier 15-second landscape draft](film/renders/cuts/porta-john-42-16x9.mp4) and [portrait draft](film/renders/cuts/porta-john-42-9x16.mp4)

The films are silent Blender/Cycles engineering previews. The animated cap placement uses a 17 mm proxy, and the exploded motion stages individual native parts for inspection. The [unverified items](film/handoff/EXPLODE-UNVERIFIED.md) describe what the motion leaves open. The [asset request for Dot](film/source/REQUEST-TO-DOT.md) lists the missing native STEP/STL inputs and available hashes.

## Rebuild the exploded scene

From `ticklemykeys/`, use Blender and the checked-in source folder. The output path below keeps a new scene separate from the original.

```sh
sha256sum -c SOURCE-SHA256SUMS
blender -b --disable-autoexec -P film/blender/build_scene.py -- \
  --source film/source --out /tmp/porta-john-42-explodevid-review.blend \
  --shot explodevid --aspect 16:9 --res 1280 --samples 56
```

The [original source record](film/handoff/SOURCE.md) documents the earlier gallery builds used for the film. The three lower shell STL SHA-256 values also match the exact `e97e3485` CI parts. [Source-native CI run](https://github.com/WaylonWalker/zmk-config-42block/actions/runs/52038115222)

## Project archive

The [project archive](README.md), [research notes](research.md), [keyboard gallery](keyboard-pictures.md), and [POSSE post and media catalog](posse/README.md) accompany the film. The original Markdown posts keep their syndication and media URLs. `SOURCE-SHA256SUMS` covers the imported files from `/home/waylon/ticklemykeys`.

The repository snapshot selects review media, editable scenes, rebuild inputs, and the public archive text and indexes. The local source folder still holds the nested checkouts, environment, historical Blender backups, bulk social media mirror, and rendered frame caches.

## Engineering checkpoints

- [A1 manufacturing evidence and inspection checklist](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-manufacturing-a1/docs/portajohn-e97/manufacturing). Five exact native parts sliced. Physical inspection and the floating-region warnings still require review.
- [Firmware builds](https://github.com/WaylonWalker/zmk-config-42block/blob/coord/portajohn-e97-firmware/docs/portajohn-e97/firmware/RESULTS.md). All five targets compiled. Hardware validation is pending.
- [Detachable harness CAD review](https://github.com/WaylonWalker/zmk-config-42block/tree/coord/portajohn-e97-cad-native/cad/v22/coord-e97-harness-native). The original JST placement intersects native stock. The follow-up pocket and service path are separate work.

The packaged rebuild uses the original STL inputs. Native STEP references are identified in the source manifests and CI run.
