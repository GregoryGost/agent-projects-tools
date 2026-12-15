# Skeletons, clips and reimport

Identify the runtime deformation skeleton, bone names and parents, bind pose, scale, influence limits and root convention. Bake required constraints into an approved export copy when necessary. Avoid exporting control bones accidentally. Preserve topology and vertex correspondence for Shape Keys. Check imported morph ranges, animation curves, sample rate, clip boundaries, root travel and contact on the target skeleton.

## Reimport changes another character

Identify which skeleton and material instances are shared. Compare old and incoming hierarchies, slot names and importer conflict reports before applying changes. Preserve established overrides. Resolve the actual importer and pipeline, including Interchange where enabled, from the project. Verify option support instead of transferring flags between legacy and current exporters or importers.

Compare the Blender source, isolated interchange file and authorized UE import. Reimport a disposable example if repeatability is at risk. A Blender round trip can isolate export defects but cannot demonstrate UE behavior. If UE is unavailable, state which destination checks remain open.
