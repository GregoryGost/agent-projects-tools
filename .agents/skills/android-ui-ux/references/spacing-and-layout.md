# Spacing and layout

- Use existing spacing/grid tokens and align related content; choose margins and gutters according to the available window, text, input and density rather than a fixed phone canvas.
- Distinguish content padding, component internal padding and interactive touch bounds. Don't overlap touch targets even if icon hit areas extend beyond visible artwork.
- Allow intrinsic height and wrapping; keep persistent actions reachable with system bars, cutouts, IME and scrolling. Insets belong to the responsible layout layer; avoid missing or doubled padding.
- Preserve logical start/end for RTL and meaningful grouping across orientation, multi-window and fold changes.
- Verify smallest supported window and maximum supported text/display scales, wide layouts and keyboard-open states; no hardcoded device-specific dimensions unless the contract requires them.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics
- https://developer.android.com/design/ui/mobile/guides/foundations/system-bars
- https://developer.android.com/guide/topics/ui/accessibility/apps
- https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
