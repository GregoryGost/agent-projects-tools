# When an image formation model helps

Use rendering only where the authorized target, toolchain and observations justify it. Named landmarks and sections often provide a better constrained test for machined parts. A review of a submitted scene cannot silently mutate it, create a temporary render or leave caches.

## Select the signal

| Observation | Possible comparison | Common ambiguity |
| --- | --- | --- |
| Reliable foreground mask | Rendered silhouette and interior openings | Hidden concavity or missing depth |
| Registered depth or normals | Masked distances and angular errors | Missing returns, sign convention or scale |
| Stable diffuse appearance under known light | Radiometric residuals in a common colour space | Albedo, exposure, shadows and relief |
| Glossy metal under unknown light | Occluding contours and repeatable physical edges | Moving highlights mimic a rib or chamfer |

## Controlled procedure

1. Verify camera transfer, pixel centres, crop, clipping planes, depth convention and visibility. Compare several landmarks with an independent projection. Match rasterization, sampling and resolution. A systematic half-pixel discrepancy should not drive deformation.
2. Define the variable set and separate shape, appearance, illumination and camera. Start with fixed pose and a simple material. Fit identifiable geometry from silhouettes, depth or edge distances before introducing photometric terms. Keep exposure and material adjustments constrained by independent evidence. Exclude saturated pixels and unsupported backgrounds explicitly.
3. For differentiable rendering check whether the chosen renderer supplies useful gradients at silhouettes, visibility changes and shadows. Compare an expected smooth parameter direction against small centred finite differences. For stochastic rendering control sampling variance. Where topology or visibility changes discontinuously, compare explicit alternatives or use a suitable discontinuity-aware estimator.
4. Use regularization on deformation only when appropriate. For hard surfaces preserve sharp edges, planar faces, hole spacing, minimum wall constraints and known contacts. Validate a coarse-to-fine result at the original resolution with hard visibility. Soft masks or blur can hide narrow gaps.
5. Separate geometry error from appearance error by rechecking with neutral shading, physical cross-sections, named features and withheld originals. Report where optimization traded material, light, pose and surface changes. If a change improves color alone, do not claim new geometry.

Renderings, neural view synthesis and image-to-3D generation can propose alternatives or a starting topology. Preserve their provenance, especially for unseen backs and interiors. Check proposed shapes on real observations independently. A generated view derived from a fitted photograph cannot serve as new evidence.

See [PyTorch3D mesh fitting](https://pytorch3d.org/tutorials/fit_textured_mesh), [Mitsuba shape optimization](https://mitsuba.readthedocs.io/en/stable/src/inverse_rendering/shape_optimization.html), [nvdiffrast](https://nvlabs.github.io/nvdiffrast/) and [structured 3D generation](https://openaccess.thecvf.com/content/CVPR2025/papers/Xiang_Structured_3D_Latents_for_Scalable_and_Versatile_3D_Generation_CVPR_2025_paper.pdf).

## One or a few photographs and a generated candidate

Use this route only where a visual proposal or completion is in scope. For an inspection keep the submitted candidate fixed. For measured geometry or identification, retain the evidence limits even when a plausible model can be generated.

1. Mark the visible target, occluders, background and uncertainty. Record input camera assumptions, any normalization, crop, source IDs, conditioning images, masks, checkpoint and seed where exposed. A generated turntable contains no additional original views. Verify which inputs the chosen implementation actually consumes.
2. Choose a representation appropriate to the authorized output. [SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects) can propose an object in a scene. [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) and [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) offer shape and appearance workflows. [GenIA](https://github.com/facebookresearch/GenIA) illustrates adapting generation to image evidence. Check tool access, license, memory and output type before use. Preserve shape and appearance as separate decisions.
3. If permitted and useful, compare multiple seeds or a primitive-based alternative. Register on common undisputed anchors using a justified transform. Do not warp the disputed detail to line up the hypotheses. Mark supported regions, differing completions and shared unknowns. Agreement between runs of the same model can reflect a common prior.
4. Compare the untextured mesh against **real** observations in the correct grid. Inspect local negative space, sidedness, component boundaries, contact, thickness and topology after any retopology. A semantic part from [part generation](https://arxiv.org/abs/2506.05573) may span several real components. For the hidden side, identify the additional view or section that could reject the proposal.
5. Keep conditioning, guidance and selection views in the fit record. With one source, a matching outline checks consistency. Report unsupported rear shape, scale or cavities explicitly. Deliver a visual substitute only within the allowed departures. Do not use it to create new historical or manufacturing evidence.
