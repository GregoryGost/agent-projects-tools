---
name: reference-reconstruction
description: "Reconstruct machinery from photographs, partial drawings and measurements using camera matching, independent views and uncertainty bounds."
---

# Reference Reconstruction

## Required Dependencies

Required skills:

- `mechanical-geometry`.

Required rules:

- `.agents/rules/mechanical_geometry.md`.
- `.agents/rules/reference_reconstruction.md`.

The mutual `reference_reconstruction.md ↔ reference-reconstruction` pair is intentional.

## Workflow

1. Form a source inventory indexed by subject, date, side and view. Resolve variants before pooling photos. Choose the most discriminating view for every uncertain feature.
2. Select an appropriate camera or scan method in `references/camera-and-evidence.md`. Estimate poses with a stable set of anchors and retain other observations for verification.
3. Construct the envelope, interfaces, axes, patterns, section changes and only then small features. Back-project into each usable original view at matching resolution and crop.
4. Report signed residuals per feature, separate fitted and withheld evidence and test plausible changes in picking, distortion and scale. The optional `scripts/reference_comparison.py` summarizes already corresponding projected and observed image points.
5. Preserve alternate hypotheses for occluded construction. Return the register and next discriminating measurement. Choose mesh, CAD, assembly or drawing workflows only under selected profiles.
