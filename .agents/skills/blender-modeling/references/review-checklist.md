# Blender Modeling Review Checklist

Report separate findings for each applicable question on the identified revision. Give the observed stage, method, result and limits. For a small edit check the affected region and its dependencies. Use the approved brief for an original design.

| Question | Evidence to inspect |
| --- | --- |
| Does it match the brief and originals? | Expected properties, omitted forms, extra forms, uncertainties and approved departures |
| Is the geometry correct? | Dimensions, local sections, transitions, voids, intersections, contacts and changes across evaluation |
| Does the topology support its use? | Intentional boundaries, winding, deformation, triangles and attribute preservation |
| Does it look right? | Neutral surface and grazing views where available, then shading, UVs, bake and material at delivery distance |
| Does it work as delivered? | Relevant poses, assembled state, LODs, export and actual target import as requested and observed |

After a correction compare old and new states on the same datum or camera. State which shapes appeared, disappeared or changed, whether the original defect is resolved and which downstream checks are still current. A verified local edit does not certify unseen stages.

## Technical checks

- [ ] Dimensions/scale/origin satisfy project intent.
- [ ] Topology supports silhouette, shading, deformation, and UV needs.
- [ ] No accidental duplicate/degenerate/internal/loose geometry remains.
- [ ] Modifier stack/order and application state are intentional.
- [ ] Source versus evaluated geometry was distinguished.
- [ ] Face orientation and normals/shading are correct.
- [ ] UV seams, distortion, overlap, padding, and map ownership are intentional.
- [ ] Shape Keys/weights/attributes were checked before topology changes.
- [ ] High/low/cage/collision/LOD roles are unambiguous.
- [ ] No undeclared polygon/texel/LOD budget was introduced.
