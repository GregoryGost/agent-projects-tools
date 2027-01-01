# Reconstruct bounded volume and depth

## Silhouettes and visual hull

1. Use registered masks on the same pixel grids as the cameras. Separate foreground, definite background, uncertain boundary, occluder and outside image. A truncated image or an occluding hand cannot supply negative evidence about the hidden part. Preserve visible internal background such as a window or gap.
2. Start from a justified bounding volume. Project cells into each view using the verified camera. Carve only where a cell is contradicted by reliable background. Near mask edges use the projected footprint, subdivide or retain uncertainty. Carving an entire cell from its centre sample can erase a thin wall.
3. Intersect the permitted volumes. With exact complete silhouettes the true object lies inside the visual hull. Concavities that never alter a silhouette remain unresolved. A finite bounding box, missing views and coarse sampling also impose limits. Mark cells constrained only by the chosen box.
4. Vary mask boundaries and voxel size to see which openings survive. Reproject into independent views and test foreground and free-space conflicts. A single mask leak can cut across many views. Trace conflicts to their originating masks and poses before relaxing them.

## Multi-view stereo

For each registered reference view select neighbours with overlap, usable triangulation angles, comparable detail and a view of the same surface. For candidate depths and local normals warp a small support patch into source views. Evaluate photometric agreement on valid pixels, check texture and competing minima and refine depth across scales. Keep different surfaces separate at discontinuities. Reject unstable matches on repeated tread or reflections even when neighbouring pixels agree.

For a proposed point seen in A, unproject into 3D, transform into B and compare its predicted depth with the valid depth at that location. A nearer measured surface may occlude the point. A predicted surface well in front of a reliable farther observation may violate free space. Back-project accepted correspondences to A and inspect pixel and depth residuals. Use thresholds tied to resolution, pose and depth uncertainty. Record valid views and rejected conflicts per patch. Avoid averaging across a lip and its recessed floor.

## Measured or estimated depth

- Check synchronization, colour-to-depth registration, invalid sentinels, units, scaling, confidence, clipping and whether samples are axial Z, Euclidean range or inverse depth. For a pinhole ray `r = ((u-cx)/fx, (v-cy)/fy, 1)` use `Z r` for axial depth or `range r / ||r||` for range. Then apply the inverse extrinsics. Confusing the two bends a plane near frame edges.
- Fuse consistent samples in a common frame with visibility and uncertainty weights. Preserve thin opposed faces and view provenance. Distinct estimates derived from the same images remain correlated. Treat uncalibrated monocular predictions as proposals. Verify scale, offsets and local distortion on independent measurements before any physical claim.
- For a projective TSDF using positive values in front of the surface, integrate `clamp((Zmeasured - Zcell)/mu, -1, 1)` only for valid projected observations and cells no farther than the truncation band behind the measured surface. Accumulate weighted values and support separately. A zero weight denotes unknown space. Extract zero crossings only with adequate support. Verify the selected library's sign, band, depth convention and units. Vary voxel spacing and truncation near the narrowest gap.
- **Photometric stereo** uses a fixed view and controlled lighting variation. With calibrated illumination and justified diffuse response, solve intensity equations for the scaled normal using sufficiently independent light directions. Mask cast shadows and specular outliers. Check integrability and boundary conditions before deriving relief. Normals alone do not supply absolute position or evidence for the hidden side.

See [visual hull](https://cgvg.polito.it/Projects/VisualHull/), [dense reconstruction](https://colmap.github.io/tutorial.html), [Open3D RGB-D integration](https://www.open3d.org/docs/release/tutorial/pipelines/rgbd_integration.html) and [photometric stereo](https://meshroom-manual.readthedocs.io/en/latest/pipelines/photometric-stereo.html).
