# Design system and tokens

- Inventory current theme, reusable primitives, component variants, token names and overrides. Prefer existing abstractions over ad hoc screen styles; do not add a second design system or rewrite legacy screens outside scope.
- Distinguish primitive values, semantic roles and component-specific tokens. Define paired foreground/background roles, typography roles, spacing, shape, elevation, motion and interaction state where useful.
- Keep disabled, selected, focused, error and pressed visuals coherent across components; ensure states remain distinguishable without color alone.
- Express changes as a small token/component diff plus affected screens and intentional exceptions. Avoid hardcoded visual values unless a local invariant is justified.
- Verify light/dark and applicable dynamic themes, text enlargement, RTL, component variants and contrast in rendered output.

## Primary sources and applicability

- https://developer.android.com/develop/ui/compose/designsystems/material3
- https://developer.android.com/design/ui/mobile/guides/styles/themes
- https://m3.material.io/

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
