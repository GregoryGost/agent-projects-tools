# System UI and notifications

- Account for status/navigation/caption bars, cutouts, gesture regions and IME. Draw appropriate backgrounds edge-to-edge while keeping actionable content safe; verify actual OS/target enforcement and contrast for both navigation modes. For Android 15/API 35 edge-to-edge enforcement depends on target SDK; later OS/target combinations may change exceptions. Verify the applicable behavior rather than assuming an opt-out.
- Use Android-owned permission dialogs, notifications, shares and settings surfaces where applicable; explain purpose before a request only when useful, handle denial and avoid coercive repeated prompts.
- Notification content reflects confirmed state, priority, channels, actionable deep links and lock-screen privacy under the actual project policy. Verify permissions, OS behavior and domain-specific foreground-service requirements separately.
- Don't mimic system prompts or suppress required OS disclosures. Widgets/shortcuts are separate surfaces with their own constraints; only include if requested.
- Test system interaction on supported API levels, return/cancellation, dark theme and keyboard.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile/guides/foundations/system-bars
- https://developer.android.com/develop/ui/views/notifications
- https://developer.android.com/training/permissions/requesting
- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge
- https://developer.android.com/design/ui/mobile/guides/home-screen/notifications

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
