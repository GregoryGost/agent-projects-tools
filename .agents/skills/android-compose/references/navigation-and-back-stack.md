# Navigation and back stack

- Determine selected Navigation Compose, Navigation 3 or other implementation and actual version. Keep its ownership/back stack and state restoration model; do not force migration. Pass stable identifiers and reconstruct data, not secrets or complex mutable domain objects.

- Use supported typed routes/keys where available, validate deep-link inputs and access before navigating. Distinguish navigation event from state, duplicate taps, pop behavior, saved state and destination lifetime.

- Handle system back and predictive back with supported APIs; avoid unconditionally consuming back. Scope ViewModel and saved state to intended entry/graph; clear obsolete state on removal.

- Test direct launch/deep link, back/up, duplicate navigation, recreation, nested stacks and denied/malformed route; validate manifest links and external caller trust.

## Primary sources

- https://developer.android.com/develop/ui/compose/navigation
- https://developer.android.com/guide/navigation/navigation-3
- https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture
