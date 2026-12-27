# Exploded-view craft notes

Research used for the Porta John 42 exploded-view film. These are timing and lighting choices, not a claim that the assembly is manufactured.

## Unslop rules used here

- One idea: the board starts whole, then separates so the native parts can be read.
- Real CAD only. No invented screws, sockets, wiring, legends, or placeholder hardware.
- One camera move. No cuts between near-identical angles.
- One speed ramp, tied to the separation beat.
- Shine comes from a moving strip light. Printed plastic stays matte.
- No neon, particles, floating labels, whoosh, music, or stock-ad voice.
- Silent. Engineering-preview label in 2D.

## Exploded-view motion

- Start from the assembled product, then separate. [Grafiska Design Studio](https://www.grafiskadesignstudio.com/post/exploded-view-animation)
- Move groups along clean assembly axes. Caps lift on Z, case halves slide on X, the center rises on Z. Scattered diagonals read as chaos. Same source, and [XO3D exploded animation notes](https://xo3d.co.uk/resources/3d-animation/product-animation/exploded-animations/).
- Stagger: caps first, then switches, then hardware, then case. A short pause on the exploded hold lets the structure read. [Yesilcam exploded-view notes](https://yesilcamstudios.com/articles/exploded-view-product-animation)
- Ease in and out. Linear motion looks robotic. Grafiska table above.
- Keep spacing wide enough to read each layer, tight enough that the product still feels like one object.
- A standalone explode usually wants about 4–10 seconds. XO3D, Jack Robertson notes.
- Keep the separation and hold on one continuous camera. A cut between near-identical angles makes parts appear to jump. [Voyager CAD-to-animation notes](https://voyager.so/blog/cad-model-to-product-animation)

## Speed ramp

- A ramp is emphasis. Use it once, on the beat that matters. [Northwest Media Systems](https://northwestmediasystems.com/blog/speed-ramping-time-remapping-corporate-video/)
- Establish real time first, then change speed so the contrast reads. [ONCE on slow motion in TVCs](https://oncevisual.com/en/video-production/1191.html)
- Ease the speed change. An instant jump reads as an error. Northwest Media Systems.
- This film builds the ramp in Blender with real frames and Bézier / Auto Clamped handles, so no optical-flow interpolation is invented. [Blender F-curve properties](https://docs.blender.org/manual/en/latest/editors/graph_editor/fcurves/properties.html)
- Motion blur shutter is modest. Cycles does not motion-blur moving lights. [Blender motion blur](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/motion_blur.html)

Timeline at 24 fps, 240 frames / 10 s:

| Frames | Beat |
|---|---|
| 1–24 | Assembled hold, light starts to travel |
| 24–54 | Caps lift; speed rises through the separation |
| 46–108 | Switches appear above the rim and rise |
| 56–114 | Native hardware separates |
| 64–120 | Case halves open |
| 120–240 | Exploded hold, second light pass, small camera drift |

## Light, pop, and shine

- Large source, soft shadow; small source, hard shadow. Fill stays weaker than key. [ARRI Lighting Handbook PDF](https://www.arri.com/resource/blob/83996/409091c612f371b0c68b41d9dcb636db/arri-lighting-handbook-english-data.pdf)
- Product lighting: Chimera-style key, bounce, and a separation light. Same handbook, product showcase.
- Rim light separates parts from the background. Grafiska lighting row.
- Cycles area Spread acts like a grid. Multiple Importance Sample helps glossy hits. [Cycles light settings](https://docs.blender.org/manual/en/latest/render/cycles/light_settings.html)
- On matte plastic, a sweep reads as a travelling brightness gradient, strongest with a narrow source and a quieter surround. [HSM product-lighting notes](https://hsmuniversity.org/ca/course/phot-310-commercial-and-product-photography/lesson-4-lighting-products-quality-falloff-and-gradients), [PetaPixel product guide](https://petapixel.com/product-photography-guide/)
- Sweep energy peaks on the fast part of the explode, then a slower second pass crosses the held exploded stack.

## What this film refuses

- Generic “cinematic” adjectives in place of lens, light, and one move. [Orelon product-shot notes](https://orelon.ai/blog/cinematic-product-videos-ai-spinning-reel-workflow)
- Combining orbit, zoom, refocus, and light sweep as equal competing moves. [Filmotion shot-prompt notes](https://filmotion.ai/blog/prompt-product-video-shots-not-abstract-ideas)
- Image or video generators for the product. Geometry stays in Blender.
