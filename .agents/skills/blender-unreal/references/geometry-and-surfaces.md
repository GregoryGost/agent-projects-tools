# Export geometry, collision and surfaces

Record the evaluated physical size of a recognizable object, a known forward direction and the pivot. Unreal's default distance unit is a centimeter. Use an asymmetric test piece to detect mirrored axes. Compare Blender scene units, applied transforms, exporter conversion and importer options. Check winding after negative scale. Preserve linked data and modifier dependencies. Use FBX, glTF or USD according to the asset contract, including exporter version and destination feature support.

For static meshes inspect triangulation, split normals, tangent basis, UV and lightmap ownership, material slots and any sockets. For a pipeline supporting named convex collision, match `UCX_` hull names to the rendered mesh and inspect imported shapes. Verify LOD selection, Nanite suitability and fallback geometry on target. Avoid universal reduction ratios.

Transfer material intent through textures and agreed parameters. Distinguish color textures from linear masks and verify roughness, metallic, occlusion and normal orientation. Keep channel packing explicit. Compare a lit target view before changing source textures.
