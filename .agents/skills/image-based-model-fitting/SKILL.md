---
name: image-based-model-fitting
description: "Compare models with calibrated photographs or fit editable geometry from connected lines, arcs, primitives and sections. Check contour order and separate generated hypotheses from observations."
---

# Image-Based Model Fitting

## Required Dependencies

Required skills:

- `camera-geometry`.

Required rules:

- `.agents/rules/camera_geometry.md`.
- `.agents/rules/image_based_model_fitting.md`.

The mutual `image_based_model_fitting.md ↔ image-based-model-fitting` pair is intentional.

## Workflow

1. For a model compared to photographs, establish whether this is inspection or authorized construction. Inventory originals independently, then identify the candidate revision and camera controls. A request to recover only camera poses can stop with camera geometry.
2. Use [feature residuals](references/feature-residuals.md) to compare named landmarks, sections, silhouettes and negative spaces in both directions. Use the optional contour diagnostic for already paired visible intervals. Report ambiguous visibility.
3. For an inspection, report discrepancies on the supplied revision and stop. For a permitted fit, use [constrained fitting](references/constrained-fitting.md) to specify fixed datums, adjustable parameters, competing shapes and withheld checks before modifying geometry. Jointly fit related axes, rims and sections using [structural fitting](references/structural-fitting.md).
4. Consider [inverse rendering](references/inverse-rendering.md) only if justified by observable signals and available tooling. Inspect identifiability and stability before accepting a fitted parameter. For a generated proposal use the same guide to check its visible portion and identify unsupported completions.
5. Reproject the evaluated result without compensating camera changes. Inspect affected interfaces, voids, omitted and unsupported geometry. Return per-property evidence, residuals, remaining alternatives and the next discriminating measurement. A mesh scan is optional.
