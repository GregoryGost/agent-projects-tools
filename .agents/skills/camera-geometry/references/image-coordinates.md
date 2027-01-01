# Tie an observation to a ray

## Establish the image domain

Record the source locator, instance and side, original size, orientation including possible mirror, crop rectangle, resampling, lens correction, valid image region and measured grid. Give each distinct mapping a new grid ID. Keep the transformation chain and enough data to map control points in both directions. A screenshot or a scan of a print can have its own perspective, anisotropic stretch and clipping. Do not assign original EXIF intrinsics to such a view by default.

1. Choose the simplest supported projection per group. Share intrinsics only when lens, focus, zoom, sensor mode, processing and coordinates justify it. For rolling shutter or a moving linkage, separate affected observations or use a verified motion model. A panorama or fisheye needs its own ray mapping.
2. Use a known calibration or nondegenerate views of known controls spanning the image and range of tilts. Begin with constrained principal point and distortion where justified. Check per-view residual vectors near all edges as well as the centre. Compare plausible models on withheld observations. A lower training residual alone cannot justify extra distortion parameters.
3. For an ideal pinhole write `(X,Y,Z) = R P + t` for world point P, with camera axes right, down, forward. The world camera centre is `-Rᵀt`. For Z > 0 normalize to `(X/Z,Y/Z)`. For raw images apply the calibrated distortion in its correct domain, then intrinsics. For a rectified view use the actual new intrinsics and any rectification rotation. Never correct twice. For an ideal zero-skew grid use `u = fx X/Z + cx`, `v = fy Y/Z + cy`.
4. To unproject an ideal pixel use the ray through the centre with direction `Rᵀ ((u-cx)/fx, (v-cy)/fy, 1)`. Verify its forward direction, round trip and intersections against independent controls. An in-frame point may lie behind a nearer surface. Use actual occlusion evidence and the valid rectified mask.

## Pixel bookkeeping

Use top left, x right and y down here. COLMAP places the first pixel centre at (0.5, 0.5). To use an integer-centre grid subtract 0.5 from both coordinates and the principal point, unless already converted. To crop at (L,T) and resize by (sx,sy) in edge coordinates use `u' = sx (u-L)` and the analogous y expression. In integer-centre coordinates with centre-aligned resampling use `u' = sx (u+0.5-L)-0.5`. Apply the same mapping to the principal point and scale focal lengths in pixels. Verify the actual resampler. Treat image rotations, mirrors and changes of handedness explicitly.

Example. An integer-centre pick at u = 120 cropped at L = 20 and halved becomes 49.75. Its edge-coordinate representation is 50.25. Verify one central and two off-axis controls at different depths before judging geometry. Radial residuals suggest lens or resampling errors. A nearly constant half-pixel shift suggests a grid mismatch. Investigate these patterns before correcting shape.

## Known-camera diagnostic

From this skill directory run `python3 scripts/project_landmarks.py` on UTF-8 JSON from stdin. It accepts a single ideal, rectified perspective view with zero skew, the world-to-camera convention above and positive focal lengths in pixels. Supply exactly these fields.

```json
{
  "revision":"source3/model7", "view":"front", "grid":"front/rect2", "units":"mm",
  "camera_revision":"pose4",
  "camera":{
    "revision":"pose4", "grid":"front/rect2", "units":"mm",
    "projection":"rectified-pinhole", "pixels":"center-0", "size":[800,600],
    "R":[[1,0,0],[0,1,0],[0,0,1]], "t":[0,0,1000],
    "fx":1000, "fy":1000, "cx":400, "cy":300
  },
  "landmarks":[
    {"id":"datum","group":"fit","xyz":[0,0,0],"observed":[400,300],"visibility":"visible"},
    {"id":"rim","group":"check","xyz":[10,20,0],"observed":[407,316],"visibility":"visible"}
  ]
}
```

- Use the actual camera revision and image grid on the camera. The outer fields name the expected solution and grid for the observations. Units bind `xyz` and `t`. A shared relative unit does not confer metric scale. Use `center-0` for pixel centres starting at (0,0), `center-0.5` for (0.5,0.5). Bounds include the left and top edges and exclude the right and bottom edges. Size is [width,height].
- Use unique landmark IDs per view, `fit` for direct or indirect solution inputs and `check` for reserved observations. Confirm visibility separately. Mark `occluded` or `unknown` where appropriate and use null for a missing observation. No automatic depth test against other objects is performed.
- Exit 0 means every point produced a pair. Feed **only** the non-null `pairs` array to `reference_comparison.py` in the active reference skill. Keep the enclosing revision and camera information with the result. Expect predicted (410,320) and a 5 px check error here. Use the existing coverage register for origins, properties and untested regions.
- Exit 1 retains any valid pairs and lists `skipped` with reasons, including off-frame, nonpositive depth and absent visibility. A null `pairs` means no comparison is possible. Investigate skipped points, including a model projection outside a view in which the feature is present. Exit 2 rejects malformed, mixed or unsupported inputs. Rotation row dot products must match the identity within 1e-6 and orientation must be proper. This numerical input check is unrelated to measurement tolerance.

See [COLMAP camera conventions](https://colmap.github.io/format.html), [pixel centres and calibration](https://colmap.github.io/faq.html) and [OpenCV camera geometry](https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html). Verify the actual implementation and import path.
