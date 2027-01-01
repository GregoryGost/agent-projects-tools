---
name: reference-reconstruction
description: "Reconstruct objects and scenes from photographs, drawings and measurements. Separate variants, trace derived predictions to original sources and check feature coverage and uncertainty."
---

# Reference Reconstruction

## Required Dependencies

Required skills:

- `mechanical-geometry`.

Required rules:

- `.agents/rules/mechanical_geometry.md`.
- `.agents/rules/reference_reconstruction.md`.

The mutual `reference_reconstruction.md ↔ reference-reconstruction` pair is intentional.

## Workflow

1. Establish use, subject, variant, side, date, state and source priority. Use [source lineage](references/source-lineage.md) to group compatible views and reserve original sources before any joint inference. For machinery, equipment, furniture, props or environments, identify the features that matter at the intended scale.
2. Before looking at the proposed shape, inventory the original regions and their observable properties using [feature coverage](references/feature-coverage.md). Keep a record of what is hidden or unexamined. Independent reviewers make their own selection.
3. Use [camera and evidence checks](references/camera-and-evidence.md) to choose constraints and reserve checks. Test plausible alternatives for uncertain boundaries. Record what a further view could distinguish.
4. For authorized construction, verify the envelope, interfaces, axes, patterns and section changes before fine detail. Back-project into each usable original at matching resolution and crop. Test sensitivity to picking, distortion and scale.
5. Account for the original properties in the result. Inspect the result afresh for unsubstantiated forms and missing space. Compare affected properties again after changes. Report local signed errors, decisions, dependencies, unresolved alternatives and the next discriminating measurement.

## Optional routes

Use the [route and holdout procedure](references/camera-and-evidence.md) before numerical work. When independently active, choose `camera-geometry` for camera transfer, scale or sparse geometry, `photogrammetric-meshing` for supported surface patches and `image-based-model-fitting` for comparison or permitted adjustment of an editable form. The last two can be selected independently. Source identification and a qualitative inventory need no solver.

Use the existing report or register. The optional `scripts/reference_comparison.py` measures already paired points. The optional `scripts/reference_coverage.py` checks declared correspondences and their provenance. Neither judges the images. Use mesh, CAD, assembly and drawing workflows only where active.
