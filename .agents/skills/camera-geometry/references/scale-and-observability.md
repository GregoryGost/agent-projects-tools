# Separate scale, fit and predictive evidence

## Bundle adjustment and physical reference

1. Record the chosen world frame and degrees of freedom. A calibrated Euclidean monocular reconstruction typically retains global translation, orientation and scale freedom. Fix the frame and one supported scale, or explicitly stay relative. Additional degeneracies can remain. An arbitrary baseline of one is a computational convention.
2. For a length L between verified points A and B in a Euclidean reconstruction, use `s = L / ||A-B||` only when the segment is stable and has the right endpoints and physical state. Apply the same similarity to the entire solution, including camera centres. Recompute world-to-camera translations as `t = -R C`. Verify unchanged image projections. A projective reconstruction requires metric constraints first.
3. Jointly refine supported camera poses, intrinsics and sparse points. Minimize the sum of robust penalties on squared, uncertainty-normalized image residuals. Use dimensionally consistent terms for independent physical constraints used for fitting. Keep a second surveyed span and check landmarks entirely out of optimization, initialization, outlier choice and parameter selection. Record any shared information.
4. Inspect the scaled Jacobian for weak directions after removing coordinate freedom. Perturb, for example, focal length and stand-off together, or scale and camera distance. Refit remaining allowed variables. If the data admit several shapes, give a sensitivity range or the alternative solutions. A prior can stabilize a solution without establishing its truth.
5. Compare local signed residuals across image position, distance, direction and camera group. Test the reserved length using the solved scale and report signed discrepancy and its effect on the intended use. A fitted distance cannot validate its own scale.

## Reproducible depth check

For parallel rectified cameras with matching focal length f in pixels, known horizontal separation B and disparity d corrected for principal point difference, depth is `Z = f B / d`. First-order sensitivity is `|δZ| ≈ Z² |δd| / (f B)` with f and B fixed. This is a local model for disparity error alone.

| f | B in mm | d in px | Depth interval for d ± 0.5 px |
| --- | --- | --- | --- |
| 1500 | 20 | 30 | 983.61 to 1016.95 mm |
| 1500 | 200 | 300 | 998.34 to 1001.67 mm |

Compute endpoints by substitution. If the disparity interval includes zero, finite maximum range is unsupported. Real calibration and baseline errors can dominate. A wider baseline also changes visibility and correspondence reliability.

## Report limits of the inference

- Vary line and point picks, distortion, crop, shared calibration, scale anchors and view subsets within defensible bounds. Perturb common errors together. Recompute pose and geometry rather than changing just the last conversion. Repeated features can lead to separate solution families.
- Distinguish a sensitivity range from a statistical confidence interval. State assumptions on bias and correlations before using covariance or resampling. An underconstrained system needs an ambiguity report. A bound imposed by the optimizer is not a measurement.
- For each controlled quantity record nominal value or range, unit, reference frame, fit observations, withheld evidence, dominant uncertainty and decision. Keep an observable direction, plane or ratio when absolute dimensions are unverified.

See [bundle adjustment](https://ceres-solver.readthedocs.io/latest/nnls_tutorial.html#bundle-adjustment), [gauge and covariance](https://ceres-solver.readthedocs.io/latest/nnls_covariance.html), [triangulation uncertainty](https://mrcal.secretsauce.net/triangulation.html) and [control and check measurements](https://agisoft.freshdesk.com/support/solutions/articles/31000162602).
