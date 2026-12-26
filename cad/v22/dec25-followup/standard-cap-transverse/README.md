# Accepted standard v22 cap: transverse analytic sphere parameterization

This is NOT a standard cap redesign. Exact same previously approved native source dimensions, loft, shell, dish, rim and stem features. Only physical sphere's analytic parameter axis changed from Z to Y, moving the singular tessellation pole outside the trimmed cap. Sphere geometry unchanged. No mesh records were removed, no tolerance relaxation, no geometry import. Native raw STL now passes without prior zero-area record filter.

Generate using Python + CadQuery 2.7.0:
    python standard_shell_v22_transverse.py standard-v22-transverse-direct.step
This exports STEP and raw STL directly by source, with no modifications to generated mesh. See source-diff.patch. Canonical assembly coordinate orientation same as accepted model; not a print-support certification.

Verification:
- direct native raw STL 81,210 triangles, one component and positive signed volume; zero boundary, nonmanifold, degenerate triangles or inconsistent winding.
- actual source rebuilt one valid BRep with all original fillets.
- independently audited accepted adaptive volume 1089.036918951132, transverse 1089.036724855071mm³, delta -0.000194mm³ or -.0000178%; bbox max difference 2.26e-13mm.
- accepted vs transverse raw mesh 100k sampled surfaces each direction: max .01234/.01251mm, p95 .00524/.00520mm, common .05mm grid material discrepancy .96825mm³. Different tessellations of same native geometry. Same BRep tessellation settings diagnostic max .02966/.02701mm, p95 .00969/.00957; .05mm occupancy discrepancy1.63425mm³.
- Original reference vs transverse generated candidate: p95 .035168/.035339mm, worst .055863/.055912mm, preserving accepted cap quality. Original proprietary loft/bottom rounding approximations remain; no claim of exact original or physical fit.
No original/private reference geometry in package; audit comparisons need original and accepted files separately.
