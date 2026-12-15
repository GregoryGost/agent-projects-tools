# Geometry, materials and lighting

Record camera, resolution, exposure, temporal history and platform settings. Compare the same scene under the chosen forward or deferred path. Check Nanite support and fallback representation separately from the collision mesh. Identify which geometry Lumen traces, whether screen traces mask missing data and whether the selected software or hardware ray tracing path can represent the object. Inspect Surface Cache coverage and shadow maps, including Virtual Shadow Maps if enabled.

## A material looks different after packaging

Trace parent, instance overrides, Material Functions and shader switches. Check texture color versus numeric sampling, normal orientation, UVs and resident mips. Compare a stable close-up after streaming with a cold view. Isolate exposure, tonemapping and other post effects before modifying source textures. Verify device profile overrides, shader platform, quality permutation and cooked references. Check the intended lower-cost path on constrained devices rather than extrapolating from desktop preview.
