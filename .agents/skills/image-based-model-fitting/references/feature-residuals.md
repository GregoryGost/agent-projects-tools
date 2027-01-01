# Measure the disputed property

## Choose observations before evaluating a candidate

1. Index the source, instance, side, occurrence, property, grid and interval. Distinguish a material edge, tangent silhouette, contact, shadow, reflection and texture. Mark uncertainty due to blur, occlusion and sampling. Derive controls independently of the submitted shape. Resolve repeated elements by anchor, winding, count and exceptions before using a nearest distance.
2. Lock the camera, evaluation stage, frame and representation. Project the actual visible boundary in that grid. Clip to the view and test occlusion with depth or rays including intervening parts. A different surface point can generate a silhouette in each view. Never force it into a fixed landmark track. Preserve a visibility disagreement when an extra obstruction hides an expected edge.
3. For points report projected minus observed pixels by axis. For lines measure perpendicular offsets and endpoints. For arcs compare visible intervals in both directions. Split at occlusion, corners, changes of identity or missing segments. A signed residual requires an agreed direction such as outward from material into a hole. Keep unsigned distance where a normal or side is ambiguous.
4. For masks compute local as well as overall intersection over union, plus separate missing and extra regions. A 400 × 100 mm plate with a 20 mm diameter hole shifted by 10 mm has about 99.04% material IoU but only 24.30% hole IoU. Check the axis in the datum frame. A section or exit is still needed for through-depth claims.
5. For each feature report the best-supported interpretation, fit/check role, uncertainty, missing or surplus material, signed errors where defined, support for absence and unresolved alternatives. Use the existing coverage register to connect observation origins, properties and the exact reviewed revision. A low paired error cannot account for an omitted feature.

## Visible-interval diagnostic

From this skill directory run `python3 scripts/contour_comparison.py` with UTF-8 JSON on stdin. The two grids must identify the same view, camera solution, crop, scale, distortion treatment and pixel convention. Compare one view per invocation. Use the expected source/model revision and the actual revision that produced the projected intervals.

```json
{
  "revision":"source3/model7", "projected_revision":"source3/model7",
  "view":"front", "observed_grid":"front/pose4/rect2", "projected_grid":"front/pose4/rect2",
  "step_px":1,
  "intervals":[
    {"property":"slot.edge","side":"left","arc":"upper","group":"check","closed":false,
     "observed":[[10,12],[10,20]],"projected":[[13,12],[13,16],[13,20]]}
  ]
}
```

- Use exactly these fields. Each (property, side, arc) identifies one matched interval, with `fit` or `check` assigned from its provenance. Coordinates are [x,y] in pixels, right and down. Supply open arcs with corresponding start and end in the same order. For a full loop use `closed: true` with distinct vertices including at least three noncollinear points, omitting the repeated first vertex. Check order, identity and self-intersection before use. Split any broken loop into open intervals.
- Replace a polyline by `"missing"` for a confirmed absent interval or `"unknown"` for disputed visibility. Record extras with the original side missing. These explicit gaps remain in `gaps`, never connected by a synthetic segment. The diagnostic cannot discover an interval omitted from its input or validate its provenance. Inspect both inventories separately.
- The script samples equal arc-length subdivisions with spacing at most `step_px` and computes unsigned distance to the closest **segment** on the other curve. Open paths include both ends, closed paths sample the seam once. Each direction reports supplied source length, count, actual spacing, median (mean of the middle two for even counts), nearest-rank P95 at rank `ceil(0.95 n)`, and uniform sample maximum (`uniform_max_px`). Open paths also report corresponding endpoint errors. The example gives 3 px throughout.
- The maximum `max_px` and its location `at_px` also consider **every source vertex**. Keep the extra probes out of the median and P95 so digitization density does not bias the distribution. A short bend between grid samples can otherwise go unnoticed even after halving the step.
- For the supplied polylines the continuous maximum in each direction lies between `max_px` and `upper_bound_px`, up to rounding. Each location is within half the actual spacing of a uniform sample along the arc. Distance to the target set can change by at most that much. This bounds sampling error only. It cannot cover a feature absent from the digitized inputs.
- Compare again at half the step, especially near narrow defects. Refine when the bounds straddle the decision limit or peaks move. A sampled maximum is not an exact Hausdorff distance. Length measures only the supplied visible interval. A small one-way distance can miss a surplus extension.
- Exit 0 means every interval had a comparable pair. Exit 1 reports gaps and retains valid results, with `pairs` null if none are comparable. Exit 2 rejects malformed input, mixed grids, stale revisions, zero-length segments or excessive work. Per direction and interval the helper allows at most 100,000 samples and 5,000,000 probe-to-segment comparisons including vertex checks. These are execution limits, not accuracy thresholds. Keep the corresponding target extent when partitioning a long boundary.
