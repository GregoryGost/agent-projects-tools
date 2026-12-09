# Adaptive design

- Base high-level layout on available window dimensions, not device identity or orientation alone. Current Android guidance defines width classes: compact <600dp, medium 600–<840dp, expanded 840–<1200dp, large 1200–<1600dp, extra-large >=1600dp; height compact <480dp, medium 480–<900dp, expanded >=900dp. These are design breakpoints, not guaranteed classes in every library version.
- Select actual supported classes and library APIs; account for resize, multi-window, fold posture/hinges, desktop input and short-height configurations where relevant. Do not mandate support for unrelated form factors.
- Consider list-detail, feed or supporting pane when the content and navigation justify them. Avoid merely stretching phone layouts.
- Preserve selection, scroll, draft and navigation context when panes change; don't duplicate state owners or lose work.
- Test relevant boundaries on both sides, resize/rotation, input and posture, and actual required adaptive quality tier.

## Primary sources and applicability

- https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
- https://developer.android.com/docs/quality-guidelines/adaptive-app-quality

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
