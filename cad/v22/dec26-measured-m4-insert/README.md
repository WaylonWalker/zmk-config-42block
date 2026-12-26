# M4 × 6 measured heat-set insert — reference hardware (provisional)
Owner-provided caliper photographs reviewed: photos 1–13, plus one prior photo of the insert held at a printed part. No photos or imported image-derived mesh are included.

| Datum | Reading (mm) | Interpretation |
| --- | ---: | --- |
| 1 | 6.00 | Axial overall length, high confidence |
| 2 | 6.01 | Maximum observed OD, high confidence (not a tolerance) |
| 3 | 5.16 | Probable smooth lead OD; jaw contacts angled, remeasure if critical |
| 4 | 5.87 | Probable other knurled band OD |
| 5 | 1.85 | Probable first knurl axial extent |
| 6 | 1.55 | Partial apparent band reading, endpoints uncertain |
| 7 | 4.44 | Probable span of both patterned bands including separator |
| 8 | 3.24 | Partial span, not assigned without confirmation |
| 9 | unreadable | Internal jaws shown, display unavailable |
| 10 | 3.39 | Indicative internal minor bore; not thread-gage measurement |
| 11 | 4.24 | Indicative opening/entry ID; no chamfer depth measured |
| 12 | cropped | Internal jaws shown, no full reading |
| 13 | no scale | Overall visual reference |
| prior closeup | no scale | Opposed knurl bands, visible threads, smooth lead; no exact count |

The owner used an M4 screw in the installed insert. This identifies the hardware, but exact internal pitch, contact and thread form are not modeled. The two opposing knurled bands are editable ruled native lofts with a continuous cylindrical core, not tessellated imported geometry. Their tooth count 12, radial depth .24, twist 28°, separator .45, separator OD 5.16, crest fraction, phase and interval count are illustrative; the second band 2.14 and lead 1.56 derive from probable measurements. These are adjustable, not invented certified dimensions.

- `envelope()`: full observed Ø6.01×6.00 mm cylinder for conservative clearance checks. Does not establish production maximum/tolerance, is NOT a heat-set pilot cutter.
- `visual()`: native non-threaded illustrative detailed hardware for renders/checks, never used as negative. Includes open smooth bore and illustrative entry bevel. Do not print substitute hardware.
- `placed(...)`: +Z inward insertion axis from the specified setting face.

Replay CadQuery 2.7.0: `python measured_insert.py --out out`. Optional unchanged R04/R02 independent placement audit and native render: `python verify_render.py <compact-label-r04/bundle> out`. Historical source base is WaylonWalker/zmk-config-42block commit 292068269377e65fe2867020d0273df28f8c79d2; exact separate R04 STEP source proof pinned by SHA256 in audit (not inferred from base commit). No coupon geometry changes.

Native bounds envelope 6.01×6.01×6.00 mm exactly; visual entirely within measured envelope, axial 6.00. Both valid one-solid BReps and raw mesh audits pass all defect categories. At unchanged R04 nominal setting plane t=4 along true bore, measured envelope overlaps existing Ø5.6 pilot material (expected required melt volume), not R02. Indicative lead has nominal zero overlap and should enter per the geometry, not proof of real fit. No measured heating/material flow, tolerances, clamp, or strength.
