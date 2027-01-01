---
name: photogrammetric-meshing
description: "Reconstruct surface patches and meshes from registered photographs, silhouettes or depth maps. Track coverage, occlusions and inferred material."
---

# Photogrammetric Meshing

## Required Dependencies

Required skills:

- `camera-geometry`.

Required rules:

- `.agents/rules/camera_geometry.md`.
- `.agents/rules/photogrammetric_meshing.md`.

The mutual `photogrammetric_meshing.md ↔ photogrammetric-meshing` pair is intentional.

## Workflow

1. For a scan from overlapping photographs, follow [capture and coverage](references/capture-and-coverage.md). Verify supplied cameras and check usable evidence per patch. An isolated archive view or a request to measure a few points can stop with the supported sparse constraints.
2. Use [silhouettes and depth](references/silhouettes-and-depth.md) to select mask intersection, dense stereo or measured depth integration. Check how masks, depth conventions, resolution and failure regions affect the result. Preserve free space.
3. Follow [surface reconstruction](references/surface-reconstruction.md) to select and inspect a mesh method. Test a difficult transition and a known gap before extending a filter or closure to the full object.
4. Compare the supported observations, unfiltered surface and authorized deliverable. Check both fidelity and completeness, including holes, thin edges and poorly observed regions. Identify what changed at each stage.
5. Return the bounded surface or inspection, supporting views, scale, resolution, settings, gap and fill decisions, uncertainty and outstanding checks. Use an existing report or permitted output. An editable rebuild is a separate choice.
