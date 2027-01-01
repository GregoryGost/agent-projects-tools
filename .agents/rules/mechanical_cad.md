# Mechanical CAD rules

Apply when `AGENT_PROJECT.md` activates `mechanical-cad` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `mechanical-geometry`.
- `mechanical-cad`.

Required base rule:

- `.agents/rules/mechanical_geometry.md`.

The mutual `mechanical_cad.md ↔ mechanical-cad` pair is intentional.

## Parametric design and verification

- Establish the requested deliverable, version, kernel, unit system, configuration and source of truth. Native parametric history, imported boundary representation (B-Rep), constrained sketches and polygonal approximations provide different evidence. Do not promise editable feature history after neutral exchange without verifying it.
- Drive geometry from named dimensions, datums and functional relations. Resolve unintended degrees of freedom, redundant constraints and fragile references. Do not fix unknown dimensions at arbitrary values to report a fully constrained design.
- For recovered geometry verify surface support, trim loops, adjacency, material side and end conditions separately. Keep inferred closures visible. Confirm actual editability before claiming a reconstructed feature history.
- Validate recompute results, intended body count, shell/solid integrity and key interfaces separately. Compare the result after authorized parameter or configuration changes. Record untested branches and unsupported manufacturing claims.
- Preserve the original across import, topology repair, unit conversion and meshing. Require authorization for healing or destructive changes. Check the delivered representation in a receiving tool against the same source revision.

## Tool selection

Use the project's verified CAD environment. No specific kernel, add-on, server, license or conversion service is implied. Do not install tools, execute embedded macros, alter design scripts or upload models without matching authorization.
