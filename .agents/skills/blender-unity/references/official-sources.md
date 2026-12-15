# Blender to Unity sources

Use the links for the selected Blender line. Check patch-sensitive behavior in the actual process.

- FBX export via the bundled add-on · [5.2](https://docs.blender.org/manual/en/5.2/files/import_export/fbx_legacy.html) / [5.3](https://docs.blender.org/manual/en/5.3/files/import_export/fbx_legacy.html)
- Exporter API · [5.2](https://docs.blender.org/api/5.2/bpy.ops.export_scene.html) / [5.3](https://docs.blender.org/api/5.3/bpy.ops.export_scene.html)
- Native FBX import · [5.2](https://docs.blender.org/manual/en/5.2/files/import_export/fbx.html) / [5.3](https://docs.blender.org/manual/en/5.3/files/import_export/fbx.html)
- Exporter options in [5.2.2](https://github.com/blender/blender/blob/v5.2.2/scripts/addons_core/io_scene_fbx/__init__.py) and [5.3.0](https://github.com/blender/blender/blob/v5.3.0/scripts/addons_core/io_scene_fbx/__init__.py)

## Unity 6.3 / 6000.3

- Unity 6.3 Manual: https://docs.unity.com/en-us/engine/6000.3/manual/
- 3D formats: https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/creating-dccassets/3d-formats
- Preparing DCC assets: https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/creating-dccassets/preparing
- ModelImporter API: https://docs.unity.com/en-us/engine/6000.3/script-reference/unityeditor/modelimporter
- TextureImporter API: https://docs.unity.com/en-us/engine/6000.3/script-reference/unityeditor/textureimporter
- TextureImporter.flipGreenChannel: https://docs.unity.com/en-us/engine/6000.3/script-reference/unityeditor/textureimporter/flipgreenchannel
- Modeling optimized characters: https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/creating-dccassets/modeling-optimized-characters
- Splitting animations: https://docs.unity.com/en-us/engine/6000.3/manual/animation-section/animation-mecanim/animation-clips/splittinganimations
- LOD Group configuration: https://docs.unity.com/en-us/engine/6000.3/manual/analysis/graphics-performance-profiling/lod/lod-group/lod-group-configure
- Shader Graph package: https://docs.unity.com/en-us/engine/6000.3/manual/packages-list/packages-all/pack-core/com-unity-shadergraph

## Source precedence

1. Target project's Unity version/packages/importer presets and existing assets.
2. Matching Blender and Unity 6000.3 official documentation.
3. This skill's portable guidance.
4. Community/DCC recipes only after checking they do not duplicate axis/scale/import conversions.
