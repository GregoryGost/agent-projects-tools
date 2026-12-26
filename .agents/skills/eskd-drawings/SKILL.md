---
name: eskd-drawings
description: "Prepare and review engineering drawings under ЕСКД, including document type, editions, dimensions, revisions and export integrity."
---

# ESKD Drawings

## Required Dependencies

Required rules:

- `.agents/rules/eskd_drawings.md`.

The mutual `eskd_drawings.md ↔ eskd-drawings` pair is intentional.

## Workflow

1. Establish purpose, jurisdiction, applicable issue date and outputs. Use `references/standards.md` to locate and verify the edition set. Resolve conflicting requirements before formal acceptance.
2. Select the document kind and identify controlling geometry. Maintain traceability for confirmed, inferred, project-selected and unknown dimensions even without a 3D model.
3. Follow `references/sheet-and-revision.md` for sheet planning, dimensioning, model changes and release checks. Keep incomplete reconstruction status visible throughout.
4. Compare design values, true geometry and displayed dimensions independently. Where appropriate `scripts/dimension_consistency.py` checks prepared data as described in `references/dimension-check.md`.
5. Report scope and revision, verified provisions and locations, geometry findings, export fidelity, unresolved questions and intended use. Keep normative, project-specific and visual issues distinct.
