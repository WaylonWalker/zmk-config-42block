# Cap and switch Z placement

Measured from the hash-verified gallery lowers and native cap / Akko V3 meshes. This is not a fit certificate.

## Case

| Feature | Measured Z |
|---|---|
| Case bottom | 0.00 mm |
| Pocket floor, all 42 keys | 3.35 mm |
| Local pocket rim, all 42 keys | 5.98–6.00 mm |
| Outer protective rim / case top | 23.00 mm |

Rim proof records `top_z` 23 mm and `lower_guard_top_z_mm` 21.9 mm.

## Caps

Native layout keeps XY and yaw. Cap Z remains the documented proxy **17.00 mm**. The native assembly renderer still requires an explicit `--cap-z-mm` because the installed datum is unconfirmed.

| Cap | Local Z | World Z at proxy 17 |
|---|---|---|
| Standard | −2.000 … 5.652 mm | 15.000 … 22.652 mm |
| Saddle | −2.000 … 5.619 mm | 15.000 … 22.619 mm |

At the proxy, standard cap tops sit **0.348 mm below** the 23 mm outer rim. Skirt bottoms sit 9.00 mm above the local pocket rim. That relationship is measured. It is not a verified sitting datum.

## Switches

Akko V3 catalog travel is 3.3 mm. Local mesh Z:

| Part | Local Z |
|---|---|
| Yellow housing | 0.000 … 8.770 mm |
| Amber shell | 4.800 … 14.650 mm |
| Stem at rest | 7.600 … 18.105 mm |
| Stem at 3.3 mm travel | 4.300 … 14.805 mm |

Catalog: assumed install pose conflicts. Native renderer review pose puts switches at Z = 0, which is also unverified.

If that Z = 0 pose were used with cap proxy 17:

- Stem rest top 18.105 mm would enter the cap origin by 1.105 mm.
- Cap skirt at 15.000 mm would sit 0.350 mm above the housing top at 14.650 mm.
- A cap seated on the rest stem would put the origin at 18.105 mm and the standard top at 23.757 mm, **0.757 mm above** the 23 mm rim.

Those combinations are reported, not used as a camera fudge. Beauty frames keep caps at the documented 17 mm proxy and leave switch pockets empty. Exploded frames show the native switch meshes as separated hardware.

## Unverified

- Actual cap sitting datum
- Actual switch install Z
- Stem-to-cap engagement
- Travel clearance against the protective rim
- Physical fit of any seated assembly
