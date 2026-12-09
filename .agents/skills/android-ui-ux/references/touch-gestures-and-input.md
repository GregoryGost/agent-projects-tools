# Touch, gestures and input

- Android recommends at least 48x48dp touch targets; actual interactive bounds may be larger than visible icons. Check spacing and prevent overlapping expanded targets. For precise pointer-only input smaller targets may be appropriate under the Android guidance; retain touch requirements on mixed-input surfaces. Don't copy Apple point values or web CSS metrics.
- Keep essential actions available without hidden gestures, drag, long press, hover or precise multi-touch alone. Provide an equivalent accessible action and keyboard/pointer path where applicable.
- Respect OS gesture regions, touch slop, scrolling, nested interactions and cancellation. Avoid unnecessary system gesture exclusions.
- Verify visible focus and sensible traversal, keyboard activation, switch access, IME behavior and stylus/pointer support where relevant. Avoid touch-only assumptions on large screens.
- Test fast/repeated taps and competing gestures; show correct pressed/disabled state and avoid accidental repeated effects.

## Primary sources and applicability

- https://developer.android.com/guide/topics/ui/accessibility/apps
- https://developer.android.com/design/ui/mobile/guides/foundations/system-bars
- https://developer.apple.com/design/human-interface-guidelines/gestures

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
