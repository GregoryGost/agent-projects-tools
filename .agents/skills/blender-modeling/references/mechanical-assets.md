# Mechanical mesh checks

1. Record the source revision, target representation and critical features before simplification. Compare at least the relevant axial, transverse and offset sections on the same datum scheme. Check planar drift, minimum web thickness, bore profile, feature side and silhouette.
2. For Geometry Nodes inspect inputs, unit conversions, attribute domains, named attributes, instance transforms and material indices. Test representative parameter values within the declared range when authorized. Verify what the exporter actually evaluates. Realization can change topology, IDs and memory use.
3. For retopology preserve sharp transitions, mating boundaries and UV needs. Sample local deviations near holes and edges as well as overall distance. Record whether the distance is bidirectional and whether the comparison aligned away a real offset.
4. Choose triangulation order relative to normal generation, baking and skinning. Inspect concave caps, thin triangles, diagonal flips, mirrored UVs and tangent splits after export. Confirm correspondence of vertex-dependent data and LODs. A stable triangle count does not prove stable indices.
5. For procedural and deformed parts check the intended pose set. Require manifold topology only where the representation calls for a closed shell. Keep open sheet edges and intentionally separate pieces distinguishable from defects.

## Transfer from a reconstructed surface

Identify the raw scan revision, supported areas, uncertain boundaries, deliberately filled areas, scale and alignment. Separate measured shape from smoothing noise and baked texture. If rebuilding, retain the authorized source and compare a representative hard edge, thin web and opening before applying a global operation. For a mesh reference keep the registration stable through the comparison.

- Prefer explicit loops around bores and landmarks at section changes. Constrain shrinkwrap or projection to the intended face or group and check for transfers through thin walls. A voxel remesh can fuse gaps or round an interface. Verify both sides and the smallest required passage after evaluation.
- Compare the final geometry to the supported scan in both directions and to original views excluded from construction. Recheck gaps and sections at the delivery LOD. Track intentional deviations and areas that inherited conjectural fill. A normal map can supply shading detail only.

See [Blender retopology](https://docs.blender.org/manual/en/5.3/modeling/meshes/retopology.html). Check the actual version, modifier order and data transfer support.
