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
3. Check connected axes, rims and sections with [structural fitting](references/structural-fitting.md). For generated proposals use the [image evidence and generation guide](references/inverse-rendering.md) to separate supported regions from completions. In inspection mode use only existing evidence on the fixed candidate, report discrepancies and stop without fitting, generating or changing the scene.
4. For a permitted fit, use [constrained fitting](references/constrained-fitting.md) to specify fixed datums, adjustable parameters, competing shapes and withheld checks before modifying geometry. Fit related features jointly where supported. Consider inverse rendering only if justified by observable signals and available tooling. Inspect identifiability and stability before accepting a fitted parameter.
5. Reproject the evaluated result without compensating camera changes. Inspect affected interfaces, voids, omitted and unsupported geometry. Return per-property evidence, residuals, remaining alternatives and the next discriminating measurement. A mesh scan is optional.
