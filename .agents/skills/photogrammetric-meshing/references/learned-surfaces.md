# Select and extract a surface from a registered series

Choose a route for the disputed **patch**. Use only permitted software, weights, images and outputs. Record implementation, settings, scale transform, input views, masks, priors and resource limits. A checkpoint, external service or GPU is never a prerequisite for the classical route. With no usable camera solution, return to sparse constraints. An existing reconstruction can be inspected without launching a new job.

## Compare under controlled conditions

- Separate fit, method selection and untouched evaluation inputs before inference. Include every view used in preprocessing or posing. If cameras, crop, masks or scale differ between runs, report the comparison as an end-to-end change. Isolate the surface method by freezing these inputs when possible.
- Start with a representative textured patch, a difficult transition and a known gap. Establish [stereo, masks or measured depth](silhouettes-and-depth.md) as a baseline where possible. Check independent geometry and free space at the required resolution. Keep rejected and unresolved regions visible.
- Keep a reversible transform between world units and the solver volume. Map coordinates, distances, sample spacing and normals back consistently. Include padding around thin structures, inspect clipping at bounds and distinguish an artificial bounding cap from data support.

## 1. Learned multi-view stereo

Suitable for registered overlapping views of a rigid surface. Compare a learned depth estimator such as [MVSAnywhere](https://github.com/nianticlabs/mvsanywhere) with conventional stereo. Confirm which camera parameters are required, whether they change, and the expected reference/source order, depth interval and image resolution.

1. Choose neighbours per patch by actual visibility, overlap, resolution and parallax. Transform intrinsics onto each model grid. Check valid pixels after padding and depth conversion with a front-facing plane at centre and periphery.
2. Keep the unfiltered depth, confidence semantics and contributing source IDs. Check predicted depths against real correspondences, independent sections and forward/backward transfers. A consistent prediction from overlapping input sets may share bias. Compare rejection rates near edges, repeated textures and glare.
3. Test fusion only after depths agree within the supported error. At a lost slot inspect the separate depth layers, then the fusion weights, sampling interval and truncation band. A smaller voxel cannot recover a layer already absent in every input. With weak texture and stable poses, compare a surface fit on that region.

## 2. Optimize a signed distance field from images

In [NeuS](https://arxiv.org/abs/2106.10689), [NeuS2](https://arxiv.org/abs/2212.05231) and [Neuralangelo](https://arxiv.org/abs/2306.03092) the geometric target is the zero set of a learned signed distance field (SDF). This differs from fusing measured depths in a truncated field (TSDF). [NeRF](https://www.matthewtancik.com/nerf) models radiance and density. A density level is not a signed distance and needs a separately justified extraction method.

1. For a bounded object with known cameras, normalize the volume and validate the inverse mapping on physical controls. Sample rays from fit views in their calibrated grids. Keep foreground, background, uncertain edges and missing coverage distinct. Exclude an occluder from both positive and negative evidence.
2. Where supported, fit geometry and appearance through rendered colour and mask residuals. Record the sign convention, visibility rule, ray sampling, field resolution, gradient regularization and any normal or depth priors. For example, an Eikonal term favours unit gradient magnitude. It supplies no observed wall. Test sensitivity to smoothing, sampling and external cues such as those in [MonoSDF](https://arxiv.org/abs/2206.00665).
3. Inspect intermediate zero crossings around a sharp lip and on both sides of a wall. Strong regularization can erase detail, while weak constraints can create extra shells. Vary one setting at a time. Compare distinct starts if topology is unstable. Do not select by training colour loss alone.
4. Sample the zero level in a justified region, for example by marching cubes. Return the mesh to the datum frame. Check winding, field sign, components and closure at the volume boundary. Extract again at a finer spacing near a critical detail. Where the two meshes disagree, report a resolution limit. A stable closed surface behind the subject can still be prior-driven.

## 3. Extract geometry from splats

Inspect how the representation defines a surface before converting it. View-dependent colour and opacity can hide layers. Ordinary [3D Gaussian Splatting](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/) centres do not provide a sampled boundary by themselves.

| Route | Extraction decision | Falsification test |
| --- | --- | --- |
| [2DGS](https://github.com/hbb1/2d-gaussian-splatting) with [bounded TSDF extraction](https://github.com/hbb1/2d-gaussian-splatting/blob/f3e3b9fa67bbd1c75e05167ff37391d8dab2a678/utils/mesh_utils.py#L160-L215) | Verify the actual rendered depth statistic, valid alpha/mask, units, truncation and voxel size before fusion | Compare the near and far layers along rays across a slit. An average may fall in empty space |
| [Gaussian Opacity Fields](https://arxiv.org/abs/2404.10772) | Identify the opacity field, chosen level, domain and discretization | Perturb the level and spacing separately. Inspect floating skins, plugged openings and the local wall offset |
| [MILo](https://arxiv.org/abs/2506.24096) | Trace how the mesh participates in optimization and which [tetrahedral extraction](https://github.com/Anttwo/MILo/blob/0c38aa65f8b768513964f13246ef1ae54f001c70/milo/mesh_extract_sdf.py#L170-L266) produced the delivered surface | Compare the rendered splats with the extracted mesh under the same cameras. Inspect thin disconnected parts and changes of connectivity |

When inspecting a supplied splat without depth or an extraction path, limit findings to verifiable appearance and available diagnostics. Do not infer thickness from a new rendered view. Consider direct mesh optimization with [inverse rendering](https://github.com/NVlabs/nvdiffrec) only where observable parameters and authorization permit it.

## Locate the first failure

Compare input measurements, field or depth layers, raw extraction and the final simplified mesh at fixed cameras. Use sections and signed offsets when geometry is available and visible empty rays where only images are available. For a slot preserved in depth but lost on extraction, retest the extraction. For a doubled wall already in depth, revisit calibration, motion, occlusion and correspondences. A bridge introduced only at decimation belongs to that stage.

Report fidelity and completeness separately as in [surface reconstruction](surface-reconstruction.md). Include success count over attempts, missing coverage, thin elements, edges, low visibility and glossy regions. If reporting an F-score, give the distance threshold, units, sampling mask, aggregation and treatment of failures. Never treat missing predictions as perfect accuracy. The [Martine study](https://arxiv.org/html/2611.11602v1) illustrates how rankings can change on thin structures with supplied cameras. A few calibrated views in a benchmark do not imply that the same number of unrelated archive photographs will register.
