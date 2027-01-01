# Decide what can be reconstructed

## Inspect existing material first

Identify the physical instance, variant, date, pose, parts that moved, camera group, processing and rights to use the images. Map originals and derivative crops to the same origin. A matching catalogue number alone is insufficient to merge different castings into one rigid scene. In a repair sequence separate the states before alignment. On a turntable the subject and background produce different apparent motions. Mask the background consistently for matching and reconstruction, retaining attached scale references in the subject frame.

Group evidence by the required property. Keep a compact coverage record in the current report, for example:

| Region | Evidence in registered views | Route and limit |
| --- | --- | --- |
| Textured cast wall | Overlapping oblique views from both sides with parallax | Multi-view stereo, check depth against other views |
| Smooth rim on a distinct background | Reliable masks, specular highlights move | Intersect silhouettes for outer bounds, fit named arcs if supported |
| Slot with visible background | Clear ray through the slot on an independent view | Preserve the opening and check it after meshing |
| Bottom behind a lip | Every line of sight meets the lip first | Unknown depth, seek a section or a lower angle |
| Linkage moved between shots | Housing rigid, pivot angle changed | Mask the linkage or register it separately |
| Dissimilar archive views | Different assemblies or uncertain identities | Keep separate constraints, no joint dense scan |

## When capture is possible

- Decide the smallest feature and acceptable error by use. Estimate its projected size at the working distance with local foreshortening. Choose distance, lens, resolution and baseline from a pilot. Do not prescribe a fixed number of photos as proof of coverage.
- Move the camera centre. Take overlapping circuits at different elevations, close-ups tied to wider views, and opposing obliques for cavities, undersides and occlusions. Keep both short steps for reliable matching and wider baselines for depth. Pure panning cannot supply triangulation depth.
- Prefer diffuse stable lighting and sufficient depth of field. Control blur, clipping, focus changes and glare. Avoid changing the object or applying surface treatments without authorization. Reserve separate images or spans before tuning. If a length is used for scale, keep another reference for a check where possible.
- For metric work survey stable anchors or use calibrated dimensions in the same frame. Check for scale drift across the object. Preserve originals, metadata and transforms on authorized surfaces. Record the solver version and settings needed to reproduce the result.

## Check registration before dense work

Verify camera conventions and sparse landmarks at edges, across distance and near interfaces. Look for wrong loop closure, collapsed baselines, repeated bolt matches, disconnected components and inconsistent intrinsics. Inspect coverage per region after rejecting poor views. If pose or scale changes, invalidate masks tied to a changed grid, derived depths, fusions and checks as applicable.

Try a representative patch with texture, a depth discontinuity and a difficult opening. Estimate the cost of the requested resolution before a full run. If tools, permissions or coverage are insufficient, return known bounds and what remains unobserved. Do not manufacture additional views to meet a coverage target.

See [Meshroom capture guidance](https://meshroom-manual.readthedocs.io/en/latest/capturing/capturing.html) and [COLMAP reconstruction](https://colmap.github.io/tutorial.html).
