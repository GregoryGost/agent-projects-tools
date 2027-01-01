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
