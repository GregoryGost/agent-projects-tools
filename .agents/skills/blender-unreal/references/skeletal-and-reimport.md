# Skeletons, clips and reimport

Identify the runtime deformation skeleton, bone names and parents, bind pose, scale, influence limits and root convention. Bake required constraints into an approved export copy when necessary. Avoid exporting control bones accidentally. Preserve topology and vertex correspondence for Shape Keys. Check imported morph ranges, animation curves, sample rate, clip boundaries, root travel and contact on the target skeleton.

## Animation timing across formats

For animated USD, compare the effective scene FPS (including the FPS base), authored `timeCodesPerSecond` and `framesPerSecond`, clip duration and playback in Unreal. Blender 5.3.0 writes both fields. Builds such as 5.2.2 can omit `framesPerSecond`, causing a 30 FPS clip to import at 24 FPS. Inspect the actual file for the selected patch, distinguishing an absent field from a reader default. Check timing before editing source keys.

For glTF, verify the chosen export settings and the destination's support for any animation pointers, custom properties and texture extensions used. Check the imported values and clip range. For FBX, inspect the exporter RNA and take selection separately from import settings.

## Reimport changes another character

Identify which skeleton and material instances are shared. Compare old and incoming hierarchies, slot names and importer conflict reports before applying changes. Preserve established overrides. Resolve the actual importer and pipeline, including Interchange where enabled, from the project. Verify option support instead of transferring flags between legacy and current exporters or importers.

Compare the Blender source, isolated interchange file and authorized UE import. Reimport a disposable example if repeatability is at risk. A Blender round trip can isolate export defects but cannot demonstrate UE behavior. If UE is unavailable, state which destination checks remain open.
