# Camera Geometry rules

Apply when `AGENT_PROJECT.md` activates `camera-geometry` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `reference-reconstruction`.
- `camera-geometry`.

Required base rule:

- `.agents/rules/reference_reconstruction.md`.

The mutual `camera_geometry.md ↔ camera-geometry` pair is intentional.

## Measurement boundary

- Identify each original, variant, instance, rigid state, crop and pixel convention. Bind observations to the matching image, calibration and pose revision. Account for resampling, distortion, mirrors and changes of frame before measuring. Do not mix units, fit incompatible instances as a rigid set or silently pool different intrinsics.
- Separate a plane measurement, a direction, an unscaled reconstruction and a metric reconstruction. State which constraints remove each ambiguity. Preserve viable mirror, pose, focal and depth alternatives. If viewpoints supply only rotation, do not claim new depth from parallax.
- Establish scale from a supported physical constraint in the applicable frame. A good fit, EXIF data or an assumed lens alone cannot supply object scale. Keep validation distances out of the solution. Report shared scale and calibration errors.
- Check direction, handedness, positive depth, field of view, actual visibility and residuals by region. Test predictions against independent observations. Vary uncertain inputs and repeat the solve where permitted. Limit each conclusion to the supported precision and degrees of freedom.
- For imported or learned geometry distinguish observed rays, predicted points and virtual tracks. Check the actual export path and input dependencies. Confidence, format and track count alone cannot establish metric precision or independent depth. Verify physical matches and sensitivity to the prior or report the dependency.
- A precomputed pose still needs convention and control checks. Reuse a verified pose within its scope. During review inspect the recorded state and available observations without changing cameras, writing caches or exporting a scene. Report unavailable checks.

## Optional coordination

Use surface reconstruction or editable fitting only when the corresponding pair is active and the task needs it. Sparse measurements can stand alone. An application or solver is a runtime choice and grants no permission to install software, upload images or modify originals.
