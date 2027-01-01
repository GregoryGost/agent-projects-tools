# Recovering geometry from incomplete views

## Triage the evidence

Keep an original ID, reliable date or range, archive/page or file locator, instance, side, image size, crop/rotation history, relevant changes, visibility and confidence in identification. Group copies of the same photograph. A mirrored publication can reverse steering or fastener placement. Check lettering and asymmetric details. Catalogue illustrations can be exploded, stylized or reused across revisions. Preserve the project's explicit source priority. Do not force a dated machine and a later replacement into one camera solution.

| Evidence | Useful method | Unresolved risk |
| --- | --- | --- |
| One oblique image of a flat flange | Rectify that plane with known planar geometry or justified metric constraints | Out-of-plane geometry remains unconstrained |
| One view of a housing | Vanishing directions, camera match and explicit hypotheses about parallelism and the principal point | Depth, focal length ambiguity, hidden rear features |
| Several views with known 3D points | Estimate each camera against 3D–2D correspondences, check alternatives and positive depth | Planar ambiguity, weak baseline, reused fitting data |
| Overlapping images of one rigid instance | SfM and dense reconstruction with independent scale and check distances | Repetition, glare, weak texture, moving linkages and mixed variants |

## Route and holdout procedure

1. Decide what would discriminate each disputed property. Before estimating cameras, tracing training masks or choosing a shape, separate solution inputs from observations reserved for evaluation. Record the original plus landmark in `origin`, the precise `property` and the current `revision` using [feature coverage](feature-coverage.md). Track shared exposure, lens and scale separately. Renaming a crop does not create a new control.
2. When active, use `camera-geometry` to recover or verify measurement rays and coordinates. For isolated views choose supported planes, axes and sections. For a registered, sufficiently covered rigid subset an active `photogrammetric-meshing` can supply measured patches. Use an active `image-based-model-fitting` to compare an existing result or to fit permitted parameters with or without a scan. Stay within the active scope for simpler tasks.
3. For an unseen view needing a pose, register on unrelated stable anchors. Count those anchors as fit. Withhold the disputed landmarks and disclose shared camera errors. A reviewer with fresh context can still inherit the author's calibration bias.
4. If a reserved observation informs a correction, threshold, rejection policy, camera, scale or choice of model family, record it as `fit` for the affected revision. Recheck with untouched evidence or report the result as unvalidated. Keep the failed prediction in the history. Reusing the same observation to show that a change helped is a regression check only.

## Practical sequence

1. Preserve original pixel coordinates. Account for EXIF orientation, later resizing, cropping, pixel aspect and distortion. Compare in one defined image space. Do not undistort twice. A crop can move the principal point. Do not transfer a phone's nominal focal length directly to an unknown crop.
2. Pick reliable edges in distinct directions, not chamfer highlights, tire bulges or cast draft. A planar homography can be estimated from at least four suitable nondegenerate correspondences. Recover metric lengths only when supported by the plane's known geometry. One known length alone need not determine an arbitrary perspective transform.
3. Estimate scale from a known length in a valid reconstruction. Check with an independent span. A rim designation does not fix a loaded tire's outer diameter. Project a circle or its sampled rim to compare an oblique bore. The ellipse centre in perspective need not be the projection of the true circle centre.
4. For multiple photographs separate moving parts and solve compatible poses. Use overlapping tracks across baselines. Look for wrong matches on repeated fasteners. Hold back a view where possible. If its extrinsics must be fitted, withhold the specific check points from pose estimation too. Label the actual independence achieved.
5. For a registered scan record scale, alignment primitives, overlap, discarded regions and point-to-surface errors near interfaces. A freely fitted similarity transform can hide scale drift. A nearest-surface metric can miss a shifted repeated hole. Check named features separately.
6. Fit coarse forms first. Test a mirrored or alternate variant against the most informative unfit feature. Vary plausible line picks, scale and camera settings and report the resulting sensitivity range. Never convert pixel error to uniform millimetres across different depths.

## Choosing a check that can change the conclusion

For each ambiguous property, predict how the competing shapes would appear in a different view. An oblique photograph can separate the edges of a raised pad from a painted boundary. A section through a pocket can distinguish a floor from an exit. A second frontal crop may do neither. Use the same variant, pose and projected region. If both alternatives still fit within uncertainty, report both and the missing observation.

Trace a measurement back through crops, mirrors, rescans and indirect calibration to its original image and landmark. A renamed point on a crop is still the fitted observation. A withheld corner on that photograph can check a local prediction but shares the same camera errors. State this limitation. Do not equate identical pixel coordinates across different images with a common observation.

Check whether the surface should have been visible at the original resolution, contrast and viewing angle. Where a dark stripe could be dirt or a shadow, seek parallax, a changing occlusion boundary, a section or a direct measurement before cutting a groove. Lighting on a candidate tests its appearance and cannot supply missing historical evidence.

## Diagnostic

For a 400 × 100 face with a Ø20 through-hole displaced by 10, the outer contour still matches perfectly. Even mask overlap including the hole is about 99%. The bolt axis is still displaced by 10. Include signed axis offsets, local contours and at least one section where visible.

The optional Python 3 helper takes UTF-8 JSON on standard input and writes JSON. Supply one row per named feature and view using exactly the fields shown below. Repeated keys and duplicate feature IDs within a view are rejected. Coordinates are `[x,y]` in pixels, top left origin, y down, same crop and undistortion. `fit` includes points used indirectly in the solution. Only independent observations belong to `check`. It computes projected minus observed and Euclidean RMS per view and subset. It does not solve cameras, verify independence, set thresholds or certify accuracy.

```json
[
  {"view":"front","id":"A","group":"fit","observed":[30,40],"projected":[30,40]},
  {"view":"front","id":"B","group":"check","observed":[92,42],"projected":[95,46]}
]
```

Run `python3 scripts/reference_comparison.py` from this skill directory with the data on stdin. The example yields 0 px fit RMS and 5 px check RMS. For absent checks expect no independent result.

Use [feature coverage](feature-coverage.md) to check which properties were omitted from the pairs and to reconcile the actual result with the originals.

## Method references

- [Single view metrology](https://www.robots.ox.ac.uk/~vgg/publications/2000/Criminisi00a/) and [fSpy camera matching](https://fspy.io/basics/).
- [OpenCV pose estimation](https://docs.opencv.org/4.13.0/d5/d1f/calib3d_solvePnP.html), [COLMAP capture and reconstruction](https://colmap.github.io/tutorial.html) and [scale bars](https://agisoft.freshdesk.com/support/solutions/articles/31000148855-coded-targets-and-scale-bars).
- [Open3D ICP registration](https://www.open3d.org/docs/release/tutorial/t_pipelines/t_icp_registration.html). Verify the actual tool version before relying on defaults.
