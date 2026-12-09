# UI/UX validation rules

Apply this rule only when independently active through an allowed CODEX_PROJECT.md activation signal and relevant to designing, changing or reviewing visible UI, user flow, navigation, accessibility-sensitive UI, layout stability, adaptive/responsive behavior, or interaction states. Read-only review does not authorize implementation changes.

This rule is framework-agnostic. Framework, styling, motion, and browser automation details are handled by active overlays.

## Required skills

- `ui-ux-review`.

The existing mutual rule/skill pair is intentional. Both artifacts must be independently active; validate the full closure through material_dependencies.md before applying either.

## Optional coordination

Use related skills only when active:

- `playwright-ui-checks-mcp` for applicable local web browser validation and evidence gathering;
- `css-expert` when plain CSS, CSS Modules, global styles, component styles, or Vue SFC style blocks affect UI/UX;
- `css-animation-expert` when CSS motion, transitions, animations, or Vue transition CSS affect UI/UX;
- `tailwind-expert` when Tailwind utilities affect UI/UX;
- `scss-expert` when SCSS affects UI/UX.

## Source of truth

Before validating UI/UX:

1. Read `CODEX_PROJECT.md`.
2. Identify actual web/native/mixed surface, active toolkit, styling overlays, validation tools, artifact policy, accessibility and design-token policy. For web, check routes and target browsers; for native, check devices/API/window/input, applicable assistive technology and authorized project commands.
3. Inspect affected design and user-flow context, and for implementation work the changed UI code and related style/config files.
4. Load `ui-ux-review/references/patterns-and-review.md` for visible UI review checks.
5. Use project-declared validation commands or MCP workflows.

## General checks

- Layout remains stable across declared breakpoints or viewport policy.
- Focus, hover, active, disabled, loading, empty, success, and error states are handled when relevant.
- UI text and accessible names follow project language policy.
- Interactive elements are keyboard reachable where applicable.
- Color, spacing, density, and hierarchy use active project tokens or styling conventions.
- Active styling-overlay checks apply only when those overlays are active.
- Motion and animation checks apply to relevant changed behavior and the actual surface; CSS-specific checks apply only to web with the relevant active overlay.
- Browser evidence is collected for applicable web surfaces when project policy requires it. Native evidence uses actual applicable platform/device configuration, interaction and semantics; independently active android-ui-ux/android-testing supply Android criteria/mechanics. Do not require browser tools for native-only UI.
- Remaining validation gaps are stated explicitly; required unavailable checks are NOT VERIFIED. Design-only work does not require launching the app. No implicit tool or material activation.
