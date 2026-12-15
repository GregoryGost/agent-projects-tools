# Focus, navigation and input ownership

Trace input from device through Slate and the active viewport to the focused widget and any CommonUI action router. Inspect the active stack, visibility, hit testing, enabled state, routing priority and whether the action was handled. Check the local player and input configuration before changing a global setting.

## Closing a modal dialog

Remember the opener if valid, move focus into the dialog on activation and define navigation across disabled or hidden items. On dismissal restore the previous context and focus a surviving element. If a list entry was recycled, resolve by item identity or choose a defined fallback. Confirm the dismiss input does not also trigger a gameplay action.

Repeat with keyboard, gamepad and a pointer-to-controller switch when supported. Check touch targets, safe areas, split-screen ownership, long translated text, reading order and visible disabled or error states. Screenshots alone cannot verify routing.
