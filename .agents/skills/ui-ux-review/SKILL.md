---
name: ui-ux-review
description: "Use for UI/UX review of responsive layout, interaction states, accessibility, visual stability, and surface-appropriate evidence."
---

# UI/UX Review

Use this skill only when independently active and the task designs, changes or reviews visible UI, user flows, adaptive/responsive behavior, accessibility-sensitive UI, layout stability, or interaction states. Review-only tasks report findings without mutating the app.

## Required Dependencies

- .agents/rules/ui_ux_validation.md

The existing mutual rule/skill pair is intentional. Both artifacts must be independently active; validate the full closure through material_dependencies.md before applying either.

Load references when needed:

- `references/patterns-and-review.md` for UI/UX review patterns and validation prompts.
- `references/official-sources.md` for accessibility, browser evidence, and UI review sources.

## Optional coordination

When independently active and relevant, use `apple-hig-design` and, if selected, `.agents/rules/apple_design.md` for the rationale behind design decisions. Review against the approved project design and applicable accessibility baseline, not an automatic Apple visual style. This does not activate either material or change required validation evidence.

## Workflow

1. Read `AGENT_PROJECT.md`.
2. Identify actual surface(s), active toolkit and design/styling overlays, applicable accessibility baseline, validation commands and artifact policy. For web, confirm browser targets and routes; for native, confirm device/API/window/input and applicable assistive technology.
3. Inspect the affected design and user-flow context, and for implementation work the changed UI code and related style/config files.
4. Check layout, hierarchy, interaction states, accessibility-sensitive behavior, responsive behavior, and visible error/loading/empty states.
5. Apply active styling overlay checks only when those profiles are active: CSS, CSS animation, Tailwind, SCSS, or project-specific styling.
6. Use independently active `playwright-ui-checks-mcp` for applicable web browser validation; native visual evidence does not imply Playwright. For native Android, coordinate with independently active `android-ui-ux` and `android-testing`; use project-authorized native evidence.
7. Report gaps when required app, device, route, backend, tool or environment is unavailable. Required unperformed checks are NOT VERIFIED; design-only work does not require runtime evidence.

## Review Checklist

- [ ] The affected design, existing UI or visible change is covered by the requested UI/UX review.
- [ ] Responsive behavior is checked for declared breakpoints or viewport policy.
- [ ] Focus, hover, active, disabled, loading, empty, success, and error states are considered when relevant.
- [ ] Surface-appropriate semantics, accessible names, roles, state and actions are considered.
- [ ] Color, spacing, hierarchy, and density follow active design tokens or project styling conventions.
- [ ] Active styling overlays were applied only when active.
- [ ] Browser evidence is captured for web surfaces when required; native evidence covers applicable runtime configuration, interaction and accessibility.
- [ ] Remaining validation gaps are explicit.
