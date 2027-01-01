# Fit editable forms under explicit constraints

## Define a model family

- Work in a supported datum frame. For each adjustable length, angle, axis, control point or section record unit, physical meaning, source, possible range, sharing across features and sensitivity to the view. Separate fixed design requirements, measured observations and soft assumptions. Include an asymmetric alternative before imposing symmetry.
- Start with planes, cylinders, axes and footprint. Use stable portions of a registered scan for candidate primitives when available. Check residuals at the limits of each face. A detected cylinder on a partial arc can have uncertain radius and centre. Preserve draft, blends and local departures where supported. Add cross-sections at changes in curvature, contacts and terminations. Retain the feature and section definitions for editing.
- Enumerate discrete choices such as blind or through, protruding or recessed, mirrored or original, count and pattern phase. Use ordinary continuous optimization inside each viable choice. A fixed topology cannot reveal a missing hole through small vertex motion alone.

## Solve and test

1. Freeze accepted camera solutions and registration controls. For each candidate predict the visible properties in the same grid, using evaluated geometry. Initialize from datum planes, scale anchors and sparse tracks. Avoid rigid alignment on the region being graded.
2. Define residual blocks for landmarks, matched edge normals, bidirectional contours, section dimensions and contacts. Express each block in units of its uncertainty, for example `(predicted_px - observed_px) / sigma_px`. Use covariance where shared camera or tracing errors matter. Prevent a densely sampled contour from overwhelming a single physical datum. Keep priors and robust penalties explicit and report unweighted discrepancies as well.
3. Optimize only permitted parameters, with justified bounds and comparable parameter scales. For bounded least squares inspect solver termination, active bounds, residuals and sensitivity directions. Change the start or perturb an uncertain anchor and refit. Use robust losses for outliers while retaining the excluded observations for diagnosis. A residual that disappears when a surface becomes hidden requires a visibility check.
4. If camera refinement is necessary and authorized, separate it from evaluation. Refine on stable external controls, version the new pose, recompute affected visibility and rerun all affected checks. For a joint fit inspect coupled modes by varying focal, translation and depth. Do not count constraints used to select the winning shape as independent.
5. Evaluate the final candidate on untouched controls. Compare interfaces, neighboring voids, changes in section and extremes of the chosen representation. If families remain indistinguishable, keep the alternatives and state what would decide them.

## Synthetic ambiguity test

Take parallel pinhole views with f = 1600 px, a reference plane at 1000 mm, camera centre displacement B along x and centred feature width W at setback h. Endpoints relative to the principal point are `1600 (±W/2 - B) / (1000+h)`.

- At B = 0 the solutions (W,h) = (120,60) and (113.207547…,0) yield identical endpoints. Improving front-view resolution cannot distinguish them.
- At B = 240 mm their endpoints differ by about 21.74 px each. Letting the second solution refit that baseline to about 226.42 mm can hide the error again. Establish the baseline independently.
- If the second view selects the shape it has become fit evidence. Reserve another camera or physical measurement. At B = -120 mm the competing predictions differ by about 10.87 px. Compare this with uncertainty before claiming discrimination.

## Example with a cast housing

Identify the mounting faces and pattern index from dated compatible originals. Fit the cameras to trusted flange controls. For a side rib compare the root footprint, intermediate sections, height, termination and adjacent daylight. A second photograph showing the middle alone cannot verify the end. Use an oblique view showing the end or a section. Keep a visually similar undated housing separate until compatibility is established. Build editable profiles and bores only to the supported detail and inspect the evaluated cut, entrance and exit independently.

See [shape detection](https://doc.cgal.org/latest/Shape_detection/index.html) and [bounded nonlinear least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html).
