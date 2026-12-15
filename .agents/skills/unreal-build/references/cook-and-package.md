# Diagnosing cooked builds

Reconstruct the existing UAT BuildCookRun or BuildGraph route. Inspect dependencies of the selected node, environment overrides, platform tools, output paths and any shared cache, distribution or upload actions. Do not copy a command line from another platform. Use a scoped output area and preserve the original failure log.

## Asset works in PIE but disappears after packaging

First identify the exact running artifact, map, target and configuration. Check primary asset scans, hard and soft paths, plugin content mounts, case sensitivity and platform exclusions. Establish whether the asset was cooked, assigned to the expected chunk and staged in the mounted container. If the asset exists, examine module loading and runtime lookup. For a native library inspect staged runtime dependencies and loader diagnostics.

Verify a focused recook when authorized and launch the actual packaged target when required. Report build, package and device results individually. Do not infer success from a previous artifact or use blanket cook-all as the fix.
