# Product-film lessons

Notes from official Blender 5.3 and ARRI pages, plus tabletop practice for a geometry-locked CAD film. Re-read the live pages before a new film; software defaults change.

## Source fidelity

- Import CAD meshes at the units they were authored in. Blender STL import has Scale, Scene Unit, and Forward/Up axis controls. Porta John STLs in this gallery are millimetres; import with scale `0.001` into a metric metre scene. [STL import](https://docs.blender.org/manual/en/latest/files/import_export/stl.html)
- Keep scene units metric. Unit scale changes the displayed length, not the internal metre size used by lights and cameras. [Scene units](https://docs.blender.org/manual/en/latest/scene_layout/scene/properties.html)
- Gallery false-color is documentation, not a paint spec. Match silhouette, pocket layout, and seams to the stills. Treat print color as unverified unless a physical photo or spec exists.
- Separate source parts can make an exploded view. Leave empty pockets empty unless keycap, fastener, or wiring meshes exist.
- Power-holder and grip meshes may exist as hardware proof. Read their limitation notes before showing them as an installed assembly.

## Photographic lighting

- Light quality follows source size, not wattage. A large diffused source makes soft shadows; a small source makes hard shadows. [ARRI Lighting Handbook](https://www.arri.com/en/learn/lighting/lighting-handbook) and the English PDF [ARRI Lighting Handbook PDF](https://www.arri.com/resource/blob/83996/409091c612f371b0c68b41d9dcb636db/arri-lighting-handbook-english-data.pdf)
- ARRI’s product-lighting showcase lights a dark or reflective product with a Chimera Lightbank key, a second fixture for background separation, and a white bounce card in front of the table. Bounce opens the camera-side shadow without a second hard shadow. Same handbook, Lighting Showcase, product lighting.
- Fill should be softer and weaker than key. Hard fill creates a second shadow. Less fill reads more dramatic. Handbook, Fill Light.
- Tabletop commercials often pair a large soft key with a harder accent to model the product, then finish with small cards and flags. [Winnie Heun on SkyPanel X tabletop](https://www.arri.com/news-en/dp-winnie-heun-using-skypanel-x-for-a-high-speed-tabletop-shoot)
- Continuous sources help still-life and tabletop because the reflection can be judged live. [ARRI Orbiter still life](https://www.arri.com/news-en/arri-orbiter-shines-the-light-on-still-life-photography)
- Grazing light reveals printed texture and edge radius. Keep a dark card opposite the key so the far edge stays modeled.

## Blender lighting and materials

- Cycles area lights have Spread: smaller spread is more directional, like a gridded softbox. Enable Multiple Importance Sample for glossy product surfaces. [Cycles light settings](https://docs.blender.org/manual/en/latest/render/cycles/light_settings.html)
- Principled BSDF is OpenPBR-based. Roughness, metallic, IOR, coat, and sheen cover matte plastic, coated plastic, and dusty print surfaces. [Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)
- For product color fidelity, Khronos PBR Neutral is aimed at well-exposed product work. AgX holds highlights and is the default filmic view. [Displays and views](https://docs.blender.org/manual/en/latest/render/color_management/displays_views.html)
- Work in scene-linear color; convert only for display. [Color management](https://docs.blender.org/manual/en/latest/render/color_management/index.html)

## Camera and motion

- Perspective focal length changes field of view. Longer lenses flatten product form. Depth of field uses F-Stop and a focus object or distance. Title-safe margins keep type off the edge. [Cameras](https://docs.blender.org/manual/en/latest/render/cameras.html)
- A 30° hero arc is a short orbit, not a 360° turntable. Ease in and out. Keep the product still and move the camera.
- Follow Path can put a camera on a rail; pair it with a Track To constraint so the lens stays on the product. [Follow Path](https://docs.blender.org/manual/en/latest/animation/constraints/relationship/follow_path.html)
- Motion blur sells camera moves. Shutter 0.5 is a common film starting point. Orthographic cameras do not get camera motion blur. Light motion is not included in motion blur. [Motion blur](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/motion_blur.html)

## Rendering

- Use GPU compute when available. OptiX uses RTX hardware ray tracing. [GPU rendering](https://docs.blender.org/manual/en/latest/render/cycles/gpu_rendering.html)
- Adaptive sampling plus denoise is the practical path for animation. OpenImageDenoise with albedo and normal passes holds edges. Animate the seed so residual noise does not crawl. [Sampling](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/sampling.html)
- Dense CAD tessellation is valid source. If memory or time requires a derived display mesh, keep the original STL, record the reduction, and QA the silhouette against the gallery stills.

## Edit pacing and type

- One idea per shot. Hold the end card long enough to read three short lines.
- Exact titles belong in a compositor or 2D overlay.
- Restrained geometric sans, one accent color, no neon, no floating UI, no voiceover.
- 9:16 needs its own camera. A center crop of a 16:9 keyboard hero usually cuts the board.

## Porta John 42 facts used on the first film

- Gallery: [cad-gallery](https://github.com/WaylonWalker/zmk-config-42block/tree/cad-gallery)
- Manifest: [joined42/manifest.json](https://github.com/WaylonWalker/zmk-config-42block/blob/cad-gallery/joined42/manifest.json)
- Iso still: [joined42/iso.png](https://github.com/WaylonWalker/zmk-config-42block/blob/cad-gallery/joined42/iso.png)
- Size 360 × 185 mm, 42/42 native lower cuts
- Film meshes downloaded from source `292068269377`. A later gallery refresh lists source `b44a27d34227` with the same STL hashes and a caption-only still change
- Caption: engineering preview only; center hardware proof, not integrated assembly
- Native parts: left, center, right lowers. Assembled bounds about X −180…180 mm, Y −108…77 mm, Z 0…23 mm
- Power holder and grip meshes exist, with proof notes that physical fit is not confirmed
- No keycap meshes in this gallery pack
