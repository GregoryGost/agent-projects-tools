# Forms, settings and onboarding

- Ask only for necessary input; use clear persistent labels, appropriate input type, autocomplete/autofill where appropriate, locale-aware validation and visible units. Placeholder alone is not a label.
- Distinguish immediate settings from staged edits; communicate save/apply behavior, persistence, invalid values and default/reset consequences. Never silently change policy-sensitive settings. Avoid duplicating system settings without a user need; group options predictably, give clear access, and use defaults justified by the actual behavior and privacy contract.
- Place field errors near their source and explain how to recover; preserve entered data on failure unless security requires clearing. Support keyboard navigation and focused-field visibility with IME.
- Prefer contextual onboarding and consent at the point of need; do not gate unrelated functionality unnecessarily. Allow skip/revisit when the product contract permits.
- Test paste, long inputs, errors, focus, cancellation, offline/retry and state restoration.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile
- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.apple.com/design/human-interface-guidelines/entering-data
- https://developer.apple.com/design/human-interface-guidelines/onboarding
- https://developer.android.com/design/ui/mobile/guides/patterns/settings

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
