# UI Automator and system surfaces

- Choose UI Automator for authorized system settings/dialogs or cross-app interactions when app-local APIs cannot observe them. Check selected AndroidX Test UI Automator API version and supported selectors/waits.

- Use stable resource IDs/semantic selectors and bounded state-based waits; avoid hardcoded coordinates, locale text or fixed delays unless unavoidable and documented. Different OEMs/locales may change surfaces.

- Do not automate consent bypass, destructive settings, or other apps' data. Only act on isolated/authorized device and specific scenario; record original state and restore permitted changes.

- Validate actual observed system state and app result, not a successful click; capture sanitized diagnostics and stop owned automation.

## Primary sources

- https://developer.android.com/training/testing/other-components/ui-automator
- https://developer.android.com/reference/androidx/test/uiautomator/package-summary
