# Select and challenge a surface

## Choose by support and topology

Inspect outliers, point spacing, orientation, camera rays, connected components, uncertainty and required openings. Preserve the measured data for comparison within the authorized scope. Do not delete sparse evidence just because it conflicts with a smooth fit.

| Input and aim | Candidate | Failure to test |
| --- | --- | --- |
| Oriented samples, smoothly varying surfaces | Screened Poisson with resolution and regularization matched to support | Extrapolation beyond scans, sealed holes, softened corners and inconsistent normals |
| Locally dense oriented points with meaningful gaps | Ball pivoting, starting with radii tied to local spacing | Small radii leave holes, large ones span slots or opposite walls |
| Registered points with observing cameras and rays | Delaunay tetrahedra with visibility or free-space labelling | Bad rays remove material, sparse sampling produces long bridges |
| Repeated registered depth observations | TSDF integration and supported zero crossings | Twin faces merge, uncertain boundaries acquire caps |
| Reliable masks without texture | Boundary of the visual hull at a tested resolution | Hidden concavities disappear, silhouettes cannot establish internal shape |

Delaunay tetrahedralization alone does not classify the solid. For Poisson inspect density together with distance to observations, visibility and known gaps. Low support can also mark an important real edge. Keep any repair needed for a downstream watertight derivative separate from the measured surface.

## Registration, editing and validation

1. Use physical datums or a supported initial alignment. If refining by ICP, restrict correspondences to overlapping stable areas and record distance gates and the transform family. Check change in registration and drift on withheld features. On planes, cylinders and patterns test unconstrained sliding or rotation. Avoid a free scale fit when checking scale.
2. Choose detail from measured spacing, effective image resolution and required tolerances. Change one parameter at a time near a thin flange and an opening. Compare sections and connected components before and after outlier removal, fusion, smoothing, remeshing, filling and decimation. Preserve a revision and recipe for each material decision.
3. For **fidelity** sample the candidate by surface area and measure distance to reliable independent reference surfaces in their observed domain. For **completeness** sample the required reference domain back to the candidate. Keep unmatched areas, missing data and known unsupported predictions visible. State sampled area, density, mask, thresholds and distances by region. A cloud used to build the mesh gives a consistency check only.
4. Compare visible contours, depth ordering, gaps and named landmarks on withheld images. Inspect triangle orientation, nonmanifold edges, holes, self-intersections and disconnected fragments according to the requested use. Separate topology from evidentiary support. For a visualization, record approved closures and their extents. For a precision interface, preserve the unverified region until an adequate measurement exists.
5. If a visible gap closes, find the first stage that bridged it by comparing the ray and local section through successive revisions. Correct that stage where authorized, then test both adjacent faces and the final delivered representation. A texture painted to resemble an opening cannot satisfy a passage requirement.

## Neural reconstructions

Use [learned stereo, neural distance fields and splat extraction](learned-surfaces.md) for the corresponding routes. Predicted cameras, tracks, depths or point maps can seed a solution. Test them like other pose or depth estimates. A radiance field or Gaussian splat describes view appearance. Extracting a surface requires an explicit method and a separate geometric check. Changes in density thresholds or regularization can move it. Keep generated backs, inferred details and synthetic views identified as hypotheses. Do not score against views derived from the candidate itself.

Method references include [Open3D surface reconstruction](https://www.open3d.org/docs/release/tutorial/geometry/surface_reconstruction.html), [ICP](https://www.open3d.org/docs/release/tutorial/pipelines/icp_registration.html), [COLMAP Delaunay meshing](https://github.com/colmap/colmap/blob/main/src/colmap/mvs/delaunay_meshing.cc), [DTU evaluation](https://openaccess.thecvf.com/content_cvpr_2014/papers/Jensen_Large_Scale_Multi-view_2014_CVPR_paper.pdf), [VGGT](https://arxiv.org/abs/2503.11651) and [SuGaR](https://arxiv.org/abs/2311.12775). Verify the available toolchain, versions and resource limits before use.
