# Image-Based Model Fitting rules

Apply when `AGENT_PROJECT.md` activates `image-based-model-fitting` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `camera-geometry`.
- `image-based-model-fitting`.

Required base rule:

- `.agents/rules/camera_geometry.md`.

The mutual `image_based_model_fitting.md ↔ image-based-model-fitting` pair is intentional.

## Fitting and review

- Identify the candidate, evaluated representation, camera solution, source revision and allowed parameters. For a comparison leave the scene, cameras, model and files untouched. Do not move a camera, re-register a part or optimize the submitted shape to grade it. If registration is missing, distinguish any authorized estimate from a check of the submitted registration.
- Define named correspondences, sides, visible intervals, uncertain picks and independent controls before fitting. Separate boundary, axis, depth, contact, opening and internal section. Compare both directions. Report missing, extra and unresolved properties even if they have no numerical residual.
- Check branch identity, traversal order, returns and intersections as well as distances. Resolve loop phase by physical landmarks when observable. Test assumed connections and shared dimensions against alternatives. Keep any generated completion and its conditioning sources separate from independent evidence.
- Constrain shape changes to authorized variables with justified units and bounds. Separate measured constraints from priors, inferred symmetry and artistic choices. Keep camera controls outside the disputed feature. Diagnose confounded pose, scale, focal length and shape changes. Retain alternatives that plausible observations cannot distinguish.
- Evaluate the final candidate on observations withheld from all relevant choices. If a check drives a correction or model selection, reclassify it as fit for the affected result and obtain a fresh check or state the limit. A fresh reviewer alone does not make fitted evidence independent.
- Report local residuals, direction, visibility, remaining uncertainty and sensitivity to registration. Revisit adjacent material and voids on the evaluated result. Aggregate overlap, a small objective or an attractive render cannot clear a local defect.

## Optional coordination

A dense reconstruction is optional. Apply active Blender, CAD or assembly procedures when their outputs are in scope. Review limits and permissions continue to apply to temporary files, renders and optimization runs.
