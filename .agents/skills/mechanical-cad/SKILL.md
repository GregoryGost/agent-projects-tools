---
name: mechanical-cad
description: "Develop or reverse-engineer parametric mechanical parts, sketches, trimmed B-Rep surfaces and solids. Verify sheet metal, editable revisions and CAD exchange."
---

# Mechanical CAD

## Required Dependencies

Required skills:

- `mechanical-geometry`.

Required rules:

- `.agents/rules/mechanical_geometry.md`.
- `.agents/rules/mechanical_cad.md`.

The mutual `mechanical_cad.md ↔ mechanical-cad` pair is intentional.

## Workflow

1. Read the design brief and dimension register. Identify editable parameters, reference geometry, expected solid or surface bodies and the receiving system.
2. Choose a native parametric or direct solid workflow using `references/parametric-and-exchange.md`. Keep placement stable through revision. For recovered geometry use [reverse engineering](references/reverse-engineering.md) to verify segmented patches, trims and adjacency against the original evidence. Select a reference object or mesh derivative only when that meets the requested use.
3. Rebuild and verify feature validity and dimensions. If authorized, exercise relevant parameter extremes in an isolated variant and restore the baseline. Verify links to assemblies and drawings after topology changes.
4. Validate exchange and tessellation independently of native rebuild. Report version, settings, body diagnostics, measurable deviation and unavailable receiving-tool checks. Add assembly or drawing procedures only when active.
