# Adaptive layouts and window sizes

- Use actual window constraints and window size classes where available, not device type, orientation or physical screen dimensions alone. Consider available height and, when supported by the selected library and product, large/extra-large width breakpoints; do not assume three width classes exhaust current APIs. Account for resizing, multi-window, fold posture and display cutouts.

- Choose one/two pane or navigation layout based on content and existing product requirements. Preserve state, selected item and focus when layout changes; don't duplicate state owners per pane.

- Use supported adaptive Material libraries only when selected; avoid fixed dimensions that clip on compact windows or stretch content across expanded ones.

- Test required compact/medium/expanded and applicable larger widths, compact height, landscape, resizing/fold where supported, large font and keyboard; record actual window size, not marketing device name.

## Primary sources

- https://developer.android.com/develop/ui/compose/layouts/adaptive
- https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes
