# Topology, Modifiers, And Transforms

## Topology

Evaluate topology against the asset purpose:

- silhouette;
- deformation;
- shading;
- UV layout;
- baking;
- downstream LOD/collision/export.

Check for accidental duplicate vertices/faces, zero-area geometry, internal faces, non-manifold edges where closed manifold geometry is expected, flipped face orientation, and loose elements.

Do not treat every n-gon or pole as an error. The question is whether it produces stable modeling/shading/export results.

## Native tools in 5.3

Blender 5.3 includes a Quad Sphere primitive and native operations from Loop Tools for relaxing edge loops, fitting them to an annotation and curving them between selected points. Inspect the built-in operator's RNA, selection and mode requirements before using it. Avoid assuming that a separately installed extension is present or has identical arguments. For 5.2 choose an available operation that preserves the required topology.

## Modifiers

Keep editable source modifiers while iteration benefits from them.

Before applying a modifier, check:

- whether the result is required by export;
- whether Shape Keys must survive;
- whether modifier order is intentional;
- whether shared mesh data would affect multiple Objects;
- whether the modifier depends on unapplied scale/other objects.

Inspect both source and evaluated geometry after material changes.

## Geometry Nodes

Geometry Nodes belongs to modeling when it generates/changes geometry.

For export, decide whether the pipeline exports evaluated realized geometry, retains procedural Blender source only, or needs special handling for instances/attributes.

Do not assume a target engine understands the Blender node graph itself.

Check the node interface on the chosen build and inspect the resulting component types. In Blender 5.3 the Import PLY node's `Geometry` output can contain a point cloud for Gaussian splats or a mesh for ordinary geometry. A mesh vertex count alone cannot validate such an export. Preserve the source and verify the component and attribute support of the destination before any conversion.

## Origins and transforms

Origin placement may encode hinge/pivot, modular snapping point, placement anchor, animation center, or procedural reference.

Do not automatically center origins.

Use dimensions and actual physical intent rather than accepting arbitrary non-uniform Object scale when downstream modifiers/physics/export rely on scale.
