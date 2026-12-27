# Camera, lens, and lighting recipes

Units: metres in Blender after STL import at scale 0.001. CAD is millimetres. Assembled bounds: X −180…180 mm, Y −108…77 mm, Z 0…23 mm.

Color: Khronos PBR Neutral, sRGB display, exposure 0. Cycles, OptiX, adaptive sampling, OpenImageDenoise, shutter 0.40.

Palette: graphite sides, cream center, warm stone table, dark warm backdrop, one yellow accent card. Gallery cyan/orange is documentation false-color.

## Materials

| Surface | Base color | Roughness | Coat | Notes |
|---|---|---|---|---|
| Graphite print | 0.048, 0.049, 0.051 | 0.62 | 0.02 | Left and right lowers |
| Cream print | 0.72, 0.67, 0.58 | 0.54 | 0.03 | Center lower |
| Table | 0.16, 0.146, 0.130 | 0.72 | — | Warm stone |
| Backdrop | 0.028, 0.026, 0.024 | 0.94 | — | Dark warm |

Print-layer bump is a visualization aid, not a measured scan. Print color is unverified.

## Lighting

Large area sources, bounce card, negative fill. Energies are Cycles watts for this scene scale.

### Close-up

| Light | Size | Energy | Role |
|---|---|---|---|
| Key | 0.34 × 0.22 m | 0.26 | Soft overhead-left |
| Fill | 0.34 × 0.22 m | 0.10 | Camera-side lift |
| Rim | 0.20 × 0.05 m | 0.12 | Back edge |
| Graze | 0.18 × 0.025 m | 0.20 | Rake across the top plane |

### Studio wides

| Light | Size | Energy | Role |
|---|---|---|---|
| Key | 0.86 × 0.56 m | 2.15 | Large overhead soft key |
| Fill | 0.70 × 0.46 m | 0.62 | Soft camera-right fill |
| Rim | 0.52 × 0.10 m | 0.95 | Separation from backdrop |
| Graze | 0.32 × 0.04 m | 0.55 | Edge modeling |

## Cameras, 16:9

| Shot | Lens | F-stop | Start | Target |
|---|---|---|---|---|
| Proof | 85 mm | 7.1 | (−0.258, −0.228, 0.088) | (−0.154, −0.096, 0.014) |
| Arc | 80 mm | 8.0 | 30° orbit, radius 1.08 m, height 0.36 m, az −38° → −8° | board center |
| Explode | 70 mm | 9.0 | (0.04, −1.12, 0.52) | (0.00, −0.01, 0.028) |
| End hero | 80 mm | 8.0 | (−0.18, −1.10, 0.40) | board center |

## Cameras, 9:16

Same shots, reframed cameras: proof 85 mm, arc 78 mm, explode 72 mm, hero 80 mm. Sensor fit horizontal so the wide board stays in the narrow frame.

## Shot prompts

These prompts describe the intended frames for QA. They are not image-model instructions for the product.

1. Close-up of a matte graphite 3D-printed palm-rest corner. Real CAD edge radius. Soft grazing light. Warm stone table. No keys, no logos, no neon.
2. Slow 30-degree orbit over the actual Porta John 42 lower assembly: graphite sides, cream center, empty switch pockets, no keycaps.
3. Native exploded view of the three CAD lowers only. Left and right slide out. Center lifts. No fasteners.
4. Locked hero of the assembled lowers. Titles in Jost: Tickle My Keys, Porta John, In development.
