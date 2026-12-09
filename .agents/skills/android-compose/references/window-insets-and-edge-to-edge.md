# Window insets and edge-to-edge

- Check target/device edge-to-edge enforcement and actual Activity configuration. Treat status/navigation bars, display cutout, IME and gesture insets independently; draw background appropriately but keep controls and readable content safe.

- Use documented WindowInsets, Scaffold content padding and inset consumption intentionally; avoid double padding or manual fixed status bar sizes. Consider scrollable content and keyboard focus.

- Preserve system gesture and predictive-back behavior; do not disable edge-to-edge globally to hide a layout issue.

- Check gesture and three-button navigation, keyboard shown/hidden, rotation, cutout and target-specific edge-to-edge behavior.

## Primary sources

- https://developer.android.com/develop/ui/compose/system/insets
- https://developer.android.com/develop/ui/views/layout/edge-to-edge
