---
name: mechanical-assemblies
description: "Check machinery interfaces, assembly constraints, degrees of freedom, clearance chains and combined motion. Recover compatible rigid states from photographs."
---

# Mechanical Assemblies

## Required Dependencies

Required skills:

- `mechanical-geometry`.

Required rules:

- `.agents/rules/mechanical_geometry.md`.
- `.agents/rules/mechanical_assemblies.md`.

The mutual `mechanical_assemblies.md ↔ mechanical-assemblies` pair is intentional.

## Workflow

1. Map occurrences to part revisions, local frames and installation variants. Identify a fixed frame and a minimal joint graph. Mark flexible elements separately.
2. Use [interfaces and motion](references/interfaces-and-motion.md) for the interface and pose matrices. For photographs in different states, separate camera motion from component motion relative to a fixed base. Derive expected travel and joint constraints. Test the nominal assembly and verify which degrees of freedom remain.
3. Evaluate critical stack-ups and interference over combined motion. Refine near minima, discontinuities and stops. Preserve uncertain states and invalid configurations.
4. Reconcile native assembly measurements, preview motion and runtime proxies where relevant. Report what is established and what still needs measurement. Assembly checks can use a verified mesh workflow without a CAD installation.
