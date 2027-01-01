# Building and inspecting machine parts

## Match the construction to the feature

| Region | Starting strategy | Discriminating check |
| --- | --- | --- |
| Turned hub or stepped shaft | Revolve an axial section, align bore and shoulder axes, set angular sampling from the target | Axial cut, bore runout, seam normals, silhouette and cap winding |
| Machined flange | Establish seats, cut bounded holes from the verified pattern, separate machined and cast edges | True centre coordinates, residual web at adjacent cuts, counterbore side and depth |
| Folded guard | Lay out neutral or reference surface explicitly, bends and reliefs, add thickness on the intended side | Inside/outside radius, return direction, root and end sections, actual clearance |
| Cast housing | Build section transitions and ribs, blend roots, then represent machined pads and openings | Tangency and highlight flow, parting evidence, wall transitions and flat seating |
| Stamped panel | Construct large curvature first, then beads, local embossing and hems | Sections across crowns and terminations, pinch, self-contact and thickness |

These are construction hypotheses until documented. Casting draft, shrinkage, bend allowance, cutter access and internal ribs cannot be read from surface finish alone.

## Choose local checks for the asset

| Asset | Check before detailing | Recheck after evaluation |
| --- | --- | --- |
| Machinery | Cast rib roots and ends, flange seats, section changes and openings | Offset sections at blends, seat contact and gaps around the root |
| Equipment | Panel breaks, cover lips, vents and control cutouts | Reveal width at corners, panel clearance and interrupted repeats |
| Game props including weapon props | Exterior silhouette, characteristic visible planes and proportions at the intended distance | Verify the profile and visible recesses in the gameplay view with and without surface detail |
| Furniture | Board thickness, edge profiles, joints, supports and floor contacts | Corner terminations, gaps around doors and support contact on the intended plane |
| Modular environments | Scale, grid, interface planes and opening widths | Place adjacent modules virtually or inspect an authorized assembly for seams, intrusions and repeated exceptions |

Choose a representative difficult junction first. Inspect the base, an intermediate section and the end wherever their forms differ. Also inspect the empty side of the contour. A cut can survive at its mouth while an added wall seals the space behind it.

## Stack decisions

- Test rotation, parent scale, shear and negative determinants before choosing numeric widths. Do not apply transforms blindly to instances, constraints, animation or linked data.
- Mirror at a verified datum. Check seam merge distance against nearby distinct vertices and compare exceptional left/right features. Make a circular pattern around a confirmed axis with an explicit phase and count. Preserve nonuniform exceptions.
- For booleans inspect both operands for invalid shells, coincident surfaces, near-tangent cuts, duplicate faces and insufficient overlap. Choose the solver supported by the actual build and operand conditions. Inspect the resulting loops, cap triangulation and manifold intent after cuts. Do not conceal failed geometry with smoothing.
- Decide whether a fillet precedes a cut or follows it by the resulting intersections. Bevel width mode, angle, segments, profile, miter and overlap clamping affect realized geometry. Measure the evaluated section. A width field alone does not establish a circular radius. Solidify can vary at tight concave corners. Check both wall sides.
- Use support loops or creases where subdivision controls the form. Inspect limit-shape shrinkage, poles and dense junctions. Planar n-gons can be acceptable for stable planar hard faces. Verify triangulation before baking or deformation. Avoid tiny triangles on curved transitions.
- For CAD-derived surfaces preserve trusted split normals where valid. Compare retopologized sections to the original. Align intended sharp boundaries, UV splits and tangent convention with the target bake and import. Revalidate after any normal regeneration.

Compare equivalent sections at the relevant stack stages. Check the last Array occurrence and any skipped positions, the Mirror seam and unmatched features, Boolean openings, Bevel runout and Solidify's inner clearance. Inspect the realized or instanced result required for delivery. During read-only review use available states and permitted in-memory inspection. Request missing diagnostics instead of changing the scene.

## From projected sections to an editable stack

For a cast rib, establish the seat and root footprint, take transverse sections at the root, a transition and the end, and inspect the adjacent void. Keep any unsupported back profile separate from measured controls. Build the major form before cutters, blends and local shading. Preserve constraints for a later change in height or draft.

For a stepped bore, control axis, entry diameter, ledge, depth and exit separately. Match rim projections against visible arcs. A perspective ellipse centre is generally displaced from the projected axis point. Check cutter extents, web thickness and the opposite face after each Boolean. Compare the same camera and sections before and after the bevel. If a highlight aligns but a gap vanishes, inspect evaluated geometry and identify the first failing stage.

## Acceptance views

Inspect neutral orthographic views and matching perspective, axial and offset sections, grazing reflection strips and wire overlay. Separate a positional gap (G0 failure), tangent break (G1 failure) and curvature discontinuity (G2 failure). A reflection test is qualitative. A tessellated view cannot certify analytic continuity. Require smooth flow only on intended transitions. Use neutral lighting before paint or wear, then inspect at delivery distance and under the final material. Test representative bevel corners and ends of grooves, not just long straight spans.

See Blender [Boolean](https://docs.blender.org/manual/en/5.3/modeling/modifiers/generate/booleans.html), [Bevel](https://docs.blender.org/manual/en/5.3/modeling/modifiers/generate/bevel.html), [Solidify](https://docs.blender.org/manual/en/5.3/modeling/modifiers/generate/solidify.html), [Subdivision Surface](https://docs.blender.org/manual/en/5.3/modeling/modifiers/generate/subdivision_surface.html) and the [zebra inspection principle](https://docs.mcneel.com/rhino/8mac/help/en-us/commands/zebra.htm). Check the corresponding manual and RNA for the active Blender line.

## Transfer a recovered structure without freezing its assumptions

1. On authorized construction map the supplied datum, axis directions, scale and handedness to object space. Verify one known span and a separate asymmetric point in world space, including parents. Keep recovered section positions and the evidence revision addressable. Label estimated, measured and preview-only dimensions separately.
2. For a rotational part build a meridian from ordered axial stations and radii. Preserve shoulders and intentional discontinuities. Check axis, seam, pole handling, normals and radial loss at the realized angular resolution. Fit oblique views by projecting the rim. Avoid turning a perspective ellipse into an oval cross-section.
3. For a loft or rib orient station frames consistently. Match the root, corners, material side and other landmarks between sections before connecting loops. Align seam and winding to avoid twisting. Add a station at a real profile change. Inspect intermediate cuts for bulges. Preserve a channel or topology change as its own boundary rather than bridging unmatched loops.
4. Keep source profiles, cutters and pattern controls editable as the project permits. Place the first occurrence at a witnessed phase. Check exceptions before instancing. Use scan patches only within the supported footprint. Constrain any surface projection to the intended side and extent so a thin return cannot snap to the far wall.
5. Compare the same camera rays, contour order and local sections on the construction form, evaluated stack and delivery triangulation. Trace a narrowed opening to the first failing step. Recheck under neutral material. A normal map can reproduce shading without restoring a missing edge or passage.
