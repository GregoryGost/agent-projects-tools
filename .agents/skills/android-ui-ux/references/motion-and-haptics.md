# Motion and haptics

- Animate to communicate origin, destination, state change or feedback, not merely to decorate. Use consistent project motion tokens and available Material motion; don't import Apple animation timings automatically.
- Preserve state and task continuity when transitions reverse, cancel or overlap. Avoid animation that blocks interaction or conceals pending/error state.
- Respect supported system animation settings and user preferences; ensure essential meaning and controls remain available without animation. Avoid motion-heavy backgrounds and flashing.
- Use platform-appropriate haptics for meaningful feedback when supported and permitted; do not vibrate for every tap or use haptics as the only signal. Respect system settings.
- Verify reduced/disabled animation, fast interaction, scrolling and measured performance in representative conditions.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile
- https://m3.material.io/
- https://developer.apple.com/design/human-interface-guidelines/motion
- https://developer.android.com/develop/ui/views/haptics

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
