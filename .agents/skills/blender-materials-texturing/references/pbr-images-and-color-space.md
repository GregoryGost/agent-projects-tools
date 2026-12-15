# PBR, Images, And Color Space

## Lookdev

Use Blender materials to express source visual intent.

Principled BSDF is a useful PBR starting point. Target engines can use different parameters, packing, BRDF implementations and shader features.

Do not treat node-graph similarity as proof of runtime equivalence.

Blender 5.3 adds EEVEE Material Lighting nodes and brings more Geometry Nodes utilities to shading. Check node availability, socket identifiers and render engine support. If a target lacks a node, retain the editable graph and choose a supported equivalent or bake according to project policy. Verify a representative render with the intended engine.

## OpenColorIO and image settings

Check the active configuration before assigning a space. A Blender Project in 5.3 can supply its own OCIO configuration. When available, `image.colorspace_settings.interop_id` identifies a space across configurations. For instance, `data` represents numeric data. Verify that the identifier resolves in the active configuration and read back the result. The `name` property remains available. In 5.2, or when an identifier is unavailable, choose a verified name from the actual configuration.

Recheck interpretation after linking, appending or switching configurations. An image data-block can be shared by multiple materials. Resolve conflicting color and numeric uses before changing shared settings.

## Image semantic classification

Classify images before configuring them.

### Display/color data

Examples:

- Base Color / albedo;
- painted color;
- emissive color when treated as color.

These participate in the active color-management workflow.

### Numeric/data textures

Examples:

- tangent normal;
- roughness;
- metallic;
- AO;
- height;
- masks;
- packed channels.

These should be treated as numeric data. Avoid unintended display transforms.

## External and packed images

An Image data-block can reference an external file or contain packed/generated data.

Before export or hand-off, check source type, filepath, packed state, dirty/unsaved image state, bit depth/format, and destination ownership.

Do not assume `.blend` persistence equals external texture persistence.

## Channel packing

Define channel meaning explicitly:

```text
R = ...
G = ...
B = ...
A = ...
```

Never infer a project's packing convention from one asset unless the project declares it as policy.
