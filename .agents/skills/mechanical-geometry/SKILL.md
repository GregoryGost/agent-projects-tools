---
name: mechanical-geometry
description: "Manage measured, inferred and design geometry, coordinate frames, source traceability and uncertainty across 3D deliverables."
---

# Mechanical Geometry

## Required Dependencies

Required rules:

- `.agents/rules/mechanical_geometry.md`.

The mutual `mechanical_geometry.md ↔ mechanical-geometry` pair is intentional.

## Workflow

1. Fix the particular object and output purpose. Identify which features must be correct for silhouette, fit, motion, interchange or drawing release. Assign one authoritative representation per controlled quantity.
2. Define physical references before numerical offsets. Select stable seating, orientation and location features. Distinguish an assembly coordinate frame from a convenient modeling origin.
3. Use [the minimum register](references/datum-and-dimension-register.md) for dimensions and qualitative properties. Separate a feature's presence from the shape of its root, section and termination. Track controls on voids and contacts. Keep contradictions and independent evidence visible. Use existing project artifacts or report in-session as authorized.
4. Work from the coarsest supported envelope to mating surfaces and local details. Compare predicted and measured values on the same revision. Check the transformation back to the original frame and another known span. For scaled imagery or scans check the shared scale error in the register before treating multiple dimensions as corroboration.
5. Propagate changes and uncertainty to downstream decisions. Revisit affected controls on adjoining geometry, mates and drawings, including space lost or gained. Return the limiting evidence, open questions and the smallest discriminating measurement. Coordinate reconstruction, CAD, assemblies, drawings or Blender only where active.
