# Animations and gestures

- Select animation API for actual ownership, interruption and transition contract (animate*AsState, transition, Animatable, visibility/layout). Avoid retaining effects after navigation or duplicating state to animate it.

- Prefer high-level clickable/draggable/scrollable semantics before raw pointer input. Consider gesture consumption, nested scrolling, cancellation and competing system gestures. Update pointerInput keys/current callbacks correctly.

- Keep expensive per-frame calculations out of broad recomposition; use layout/draw phase where suitable. Respect platform animation/accessibility settings and meaningful reduced-motion behavior as required.

- Test interruptions, rapid toggles, cancellation, multi-touch and deterministic clock-driven tests if supported.

## Primary sources

- https://developer.android.com/develop/ui/compose/animation/introduction
- https://developer.android.com/develop/ui/compose/touch-input/pointer-input
