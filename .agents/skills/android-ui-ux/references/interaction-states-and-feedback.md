# Interaction states and feedback

- For affected journeys identify initial, loading, empty, partial/stale, offline, error, permission denied, pending, success, disabled and cancellation states where applicable; distinguish zero results from failure.
- Show confirmed state from the authoritative domain outcome, not the user's intention or dispatch of a command. Distinguish pending, unknown, timed out and failed; optimistic updates require explicit reconciliation.
- Use determinate progress only when meaningful progress is known; use indeterminate feedback otherwise. Prevent duplicate unsafe effects; allow cancellation only when the operation supports it.
- Preserve useful existing content and input during refresh/error, label stale data, provide actionable retry or recovery and avoid endless spinners.
- Test transitions and races: double activation, out-of-order results, cancellation, process death, connectivity and return from background as applicable.

## Primary sources and applicability

- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.android.com/design/ui/mobile
- https://developer.apple.com/design/human-interface-guidelines/feedback
- https://developer.apple.com/design/human-interface-guidelines/progress-indicators

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
