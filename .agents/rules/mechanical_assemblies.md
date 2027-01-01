# Mechanical Assemblies rules

Apply when `AGENT_PROJECT.md` activates `mechanical-assemblies` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `mechanical-geometry`.
- `mechanical-assemblies`.

Required base rule:

- `.agents/rules/mechanical_geometry.md`.

The mutual `mechanical_assemblies.md ↔ mechanical-assemblies` pair is intentional.

## Assembly contract

- Identify each component revision, placement, side, configuration and functional interface. Distinguish design contacts, intentional press fits, minimum gaps and allowed deformation. Mesh overlap alone is insufficient to classify a defect.
- For poses inferred from photographs, distinguish camera motion, rigid component motion, deformation and variant changes. Keep local frames and unobserved travel explicit. Do not infer joint limits from a few observed states.
- Derive expected degrees of freedom and physical limits before selecting mates. Check for redundant constraints, free motion and solution changes. A visually plausible animation cannot validate mechanical operation.
- Evaluate the complete requested combination of motions and configurations. Check limiting pairs and intermediate positions. Distinguish sampled, continuous and unresolved coverage. Never claim collision-free travel from endpoints alone.
- Use the actual tolerance and uncertainty model. Keep mechanical clearance, rendering overlap, collision proxies and solver margins separate. Block unsupported fit claims when uncertainty crosses a limit.

## Reporting

Associate each critical finding with a component pair, interface, pose, revision, signed result or intersection measure, units, method and criterion. Identify dependent configurations or drawings for recheck. Do not alter assembly, constraints or limits during a read-only inspection.
