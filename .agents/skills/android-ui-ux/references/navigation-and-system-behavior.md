# Navigation and system behavior

- Distinguish Android Back (history/system), Up (app hierarchy), modal dismissal, tab switch and cross-app return. Preserve native navigation expectations and declared deep-link behavior; don't copy iOS back gestures.
- Match destination count, hierarchy and available space to the project's navigation bar, rail, drawer or other appropriate pattern; keep selection synchronized with the actual destination. Android mobile guidance suggests a navigation bar for roughly three to five peer destinations and rail adaptation for larger windows; secondary tabs group sibling content. Treat these as pattern guidance, not a required destination count, and distinguish bottom app bar actions from primary navigation.
- Support system predictive Back on applicable OS/target/library configurations; verify commit and cancellation, nested handlers, sheets/dialogs and return to launcher or other app. Do not intercept Back merely for custom animation.
- Protect unsaved work using scoped, meaningful recovery/confirmation rather than trapping the user.
- Test gesture and button navigation, direct entry/deep links, process recreation and adaptive pane transitions as applicable. Route technical navigation to active implementation material.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back
- https://developer.android.com/design/ui/mobile/guides/foundations/system-bars
- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns
- https://developer.android.com/develop/adaptive-apps/guides/build-adaptive-navigation

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
