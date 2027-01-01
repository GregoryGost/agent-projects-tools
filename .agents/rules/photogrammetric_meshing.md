# Photogrammetric Meshing rules

Apply when `AGENT_PROJECT.md` activates `photogrammetric-meshing` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `camera-geometry`.
- `photogrammetric-meshing`.

Required base rule:

- `.agents/rules/camera_geometry.md`.

The mutual `photogrammetric_meshing.md ↔ photogrammetric-meshing` pair is intentional.

## Supported reconstruction

- Confirm one compatible rigid subject per solution, verified cameras, units and mask/depth conventions. Check local ray support, occlusion, texture and baseline before choosing a dense method. Separate moving parts and disconnected components. Keep incompatible versions out of a fused scan.
- Distinguish observed surface, observed free space, uncertain or unobserved volume, interpolated material and deliberate closures. A silhouette intersection constrains an envelope. A smoothed surface, generated view, neural prediction or watertight repair cannot establish an unseen recess or exit.
- Preserve the relationship to the contributing views or measurements by region. Check visibility and depth consistency across views. Keep thin walls, gaps and separate components distinct through filtering, meshing, decimation and export. Where support fails, bound the result or keep the region open or unknown. Make any necessary closure explicit and authorized.
- For learned surfaces identify the representation and explicit extraction method. Check the input evidence, intermediate geometry where available, raw mesh and final revision on the same features. Include failures, low visibility and thin structures in comparisons. Render quality alone cannot validate a mesh.
- Evaluate coverage and distance in both directions on the relevant revision. Test named features and visible empty space separately. Report reconstruction settings, resolution, scale status, unsupported patches and independent checks. Do not infer CAD accuracy or release readiness from point density or manifoldness.
- Respect the authorized output. Review existing artifacts without starting a reconstruction that writes to disk. A request to inspect a scan does not authorize cleanup or remeshing.

## Optional coordination

Use editable fitting, Blender or CAD procedures only when active and requested. A supported patch or a documented coverage limit can be the entire result.
