# Unreal UI rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal UI Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_ui.md + unreal-ui` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-ui`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_ui.md` and `unreal-ui` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Preserve the existing UI stack and design system. Check the owning local player, lifetime and real input path before changing bindings or global input mode.
- Separate model state from widget presentation. Pair subscriptions with the lifetime of the binding, including recycled entries, repeated activation and model replacement.
- Keep keyboard, pointer, touch and gamepad behavior coherent for supported devices. Set an accessible initial focus, visible focus state, escape route and return target where relevant.
- Verify DPI scaling, safe zones, long translations, text size, contrast, accessible names and navigation. Do not rely on color alone for essential state.
- Measure invalidation, layout, paint, bindings and animation cost before introducing caching or Retainer Panels. Preserve freshness and input responsiveness.

## Access to gameplay information

Trace critical information from authoritative state through each supported presentation channel. Preserve the ability to configure controls and recover focus before relying on an accessibility option.

## Verification

Verify visual layout and actionable behavior at the required sizes, including repeated open, dismissal and focus recovery. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected `unreal-blueprints` for Widget Blueprint graphs, `unreal-cpp` for native Slate, `unreal-performance` for traces and `apple-hig-design` for applicable project-approved design guidance.
