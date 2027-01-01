# Reconstruct a part from connected features

Use for sparse or unevenly covered views when a few physical relations constrain more than dense matching. For comparison only, apply the tests to the supplied state and report missing evidence. Construction and camera adjustment require their own authorization.

## Define the structure before solving

1. Attach features to the correct occurrence and local frame. Identify datums, section planes, oriented axes, finite straight edges, circles, swept profiles and free patches. Label each trace as fixed material boundary, tangent contour, occlusion, marking or uncertain cue. Recompute the tangent point for each view. A highlight or a moving silhouette is not a fixed 3D track.
2. Connect endpoints to boundaries and faces. Mark measured incidences, intended contacts and shared dimensions separately from possible parallelism, tangency, equal radii, symmetry, draft or coaxiality. A drawn crossing can be an occlusion. Require visibility of the junction or independent evidence before connecting it.
3. For each relation decide whether it is fixed by the design, a measured constraint with uncertainty or a candidate assumption. Keep a version without each disputed relation. Record what can slide, rotate or trade off against camera, radius or depth. Preserve alternative profiles when a parameter depends entirely on a prior.
4. Initialize in a supported frame. For lines intersect distinct back-projection planes, then use measured endpoints or adjoining surfaces to bound the line. Fit each rim in its own plane with the visible arc, accounting for cropping. A partial arc and a near-frontal view can leave centre and inclination ambiguous.

## Fit related quantities together

For a body of revolution let `o` be the datum, `a` a unit axis and `u,v` orthonormal directions transverse to `a`. At station `s` project samples of `o + s a + r(s) (u cos(t) + v sin(t))` through each verified camera. Fix an axial origin and the observable frame freedoms. Use a constant radius, a taper or separate section radii according to evidence. Keep unobserved internal shoulders unknown. Compute the visible envelope from the actual surface for side views.

- Start with the shared planes and axes. Then solve the supported radii, offsets and end conditions jointly over fit views. Use image-normal distances for lines, independent endpoint residuals for extent, projected visible arcs for rims, and physical residuals for reliable dimensions. Bound partial arcs by their visible intervals. Check the visible material side. Normalize by uncertainty and balance each physical group as in [constrained fitting](constrained-fitting.md).
- Freeze accepted cameras for shape work. When a joint camera and structure solve is specifically authorized, use stable controls outside the disputed shape, fix the gauge and monitor coupled pose/shape modes. Version the result and freeze it before evaluation. Rerun with a relation removed or a different initialization. If dropping coaxiality frees an unobserved offset, disclose it.
- Recheck ordered intervals, contact and clearance with [feature residuals](feature-residuals.md). Inspect marks and negative space independently of the shape used to predict them. Report the supported parameter interval, contrary evidence, sensitivity and a discriminating measurement per disputed region.

## Example with a cast housing

| Feature | Fit | Try to disprove |
| --- | --- | --- |
| Mounting flange | Rectify the supported plane, set a datum and scale from a known span. Fit rim, bolt circle, count and phase | Check another span, off-plane points, reversed handedness and a skipped hole |
| Rear flange | Fit a separate plane, setback and axis direction | Vary the setback and tilt under the same cameras. Compare the exposed return in a side view |
| Boss and bore | Compare cylindrical and drafted sections. Model the outer wall and cut separately | Check entry, shoulder, floor or exit and remaining web. A dark centre gives no cut depth |
| Rib | Tie the root footprint to the seat, then take transverse sections at changes and runout | Inspect the adjacent slit, a crossing shadow and the opposite face. Try an unconnected edge |
| Smooth casting | Use supported section transitions or locally registered patches | Hold out a section near the blend. Recheck after remeshing or bevels |

On an eight-position regular flange, shifting every index by one and the phase by one pitch in the opposite direction preserves the point set. An independently identified port or missing bolt may break that symmetry. Without a witness give the phase modulo the symmetry. A low nearest-edge distance cannot resolve indexing.

For implementations see [LIMAP](https://github.com/cvg/limap), its [primitive example](https://github.com/cvg/limap/blob/8033773bc00704fe8ec4d12265827eae170dff9f/runners/examples/primitive_example.py) and [structure adjustment](https://github.com/cvg/limap/blob/8033773bc00704fe8ec4d12265827eae170dff9f/src/limap/estimators/bundle_adjustment/structure_bundle_adjustment.cc#L25-L64). [Curve-Aware Gaussian Splatting](https://arxiv.org/abs/2506.21401) is another way to propose curves from multi-view edges. Validate any extracted line or curve against the intended physical boundary before constraining the part.
