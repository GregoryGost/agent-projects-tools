---
name: camera-geometry
description: "Match photographs, recover or verify camera poses, scale, planar measurements and sparse 3D landmarks. Check learned point maps, hybrid SfM, ambiguous geometry and weak baselines."
---

# Camera Geometry

## Required Dependencies

Required skills:

- `reference-reconstruction`.

Required rules:

- `.agents/rules/reference_reconstruction.md`.
- `.agents/rules/camera_geometry.md`.

The mutual `camera_geometry.md ↔ camera-geometry` pair is intentional.

## Workflow

1. For a request such as locating a flange in two oblique views, separate compatible originals, scope, known constraints, fit observations and withheld checks. For an inventory of references alone, stay with source assessment.
2. Follow [image coordinates](references/image-coordinates.md) to identify the camera model, image grid, units and transforms. Validate supplied cameras before reusing them. Use the optional point projector there for a compatible known camera.
3. Choose a plane, pose or multi-view solution with [pose and triangulation](references/pose-and-triangulation.md). For a series or learned outputs follow [matching and hybrid SfM](references/matching-and-hybrid-sfm.md). Verify alternative poses, track origins, parallax, reprojected features and visibility. Stop at planar or relative results where warranted.
4. Use [scale and observability](references/scale-and-observability.md) to fix the coordinate frame, refine only identifiable parameters, test independent spans and perturb uncertain inputs. For unresolved depth predict which new measurement would separate the alternatives.
5. Return the image mapping, valid camera parameters or alternatives, supported geometry by property, scale status, errors, checks and limits. Use the current report unless another output is authorized. Select an active surface or fitting workflow only if needed.
