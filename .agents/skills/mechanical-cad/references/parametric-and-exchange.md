# Parametric part and exchange checks

## Choose the representation

A native CAD document can preserve sketches, feature dependencies and design configurations. A script-driven model may use a verified project stack such as CadQuery or build123d. Treat edits to executable generators as software work. A STEP transfer may retain precise geometry, assembly structure and selected metadata depending on schema and implementations. Verify actual import. A Blender sketch constraint add-on does not by itself establish a valid B-Rep solid. A visually closed mesh is insufficient evidence of an analytic boundary.

## Design for controlled revision

1. Root sketches in stable datum planes and axes. Prefer geometric constraints for coincidence, tangency, parallelism and symmetry when intended. Use driving dimensions for independent inputs and driven dimensions for observations. Record intentional free parameters and solution branch. Detect solver conflicts, degenerate lines, open wires, duplicate edges and self-intersection.
2. Prefer semantic datum or construction references over generated face numbers. Verify persistent names and the referenced face's geometry after changes. A rebuild with a mapped but wrong face can succeed. Test the actual seating plane normal, pattern centre, bore count and side.
3. Select feature order by purpose. Examples include an axial profile and revolved blank, ribs and bosses, machined seats, patterns and local blends. Check that cuts pass through the intended material at every configuration. Avoid zero-thickness connections and coincident slivers.
4. For sheet metal identify the referenced surface, thickness, inside radius, bend direction, relief and corner treatment. Under a chosen neutral-axis convention the bend allowance is `|angle in radians| × (inside radius + K × thickness)`. K, tooling, material, grain and springback require a supported process basis. Never release a flat pattern from an unverified visual bend. Compare folded and unfolded lengths at the correct tangency points.
5. Where allowed, vary controlling parameters within their design envelope, recompute from a clean state and examine the feature tree, sketch status, solids, assembly mates and attached dimensions. Restore and verify the original revision. During read-only review use existing results or independent non-mutating inspection and list untested cases.

## Validate the actual handoff

- Native checks include closed and oriented shells for solids, invalid edges/faces, self-interference, tolerances in model units and body count. Include a separate intersection check where the kernel's validity checker lacks coverage. Check sections and critical radii. Mass needs supported density and scope. Volume agreement alone can hide a relocated feature.
- For neutral exchange record source/recipient versions, schema, units, assembly placement, names and expected styling or PMI. Reopen the result. Inspect orientation, body and instance count, common datums, parameter correspondence where promised, bounding spans, volume and several critical features. Record any sewn edges, changed tolerances or removed faces. A healed result needs its own revision.
- For tessellation distinguish linear/chordal and angular deflection and whether settings are relative. An inscribed regular N-gon on radius R has maximum radial loss `R × (1 − cos(π/N))`. Evaluate small bores and large sweeping radii independently. This estimate covers that circle only. Measure section deviations, silhouette, cracks, local normals and unit conversion on the exported mesh. Do not substitute polygon count for deviation.

## Tool references

- [FreeCAD geometry checks](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Part_CheckGeometry.md) and [topological naming](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Topological_naming_problem.md).
- [Open CASCADE validity checks](https://dev.opencascade.org/doc/refman/html/class_b_rep_check___analyzer.html) and [meshing](https://dev.opencascade.org/doc/overview/html/occt_user_guides__mesh.html).
- [CadQuery import and export](https://cadquery.readthedocs.io/en/stable/importexport.html), [CAD Sketcher](https://www.cadsketcher.com/) and [КОМПАС-3D sheet development](https://help.ascon.ru/KOMPAS/24/ru-RU/779_92_4_1_opredelenie_dliny_ra.html).
