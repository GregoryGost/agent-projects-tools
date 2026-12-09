# Intents and app component contracts

- Distinguish explicit/internal and implicit/external intents, app links, receivers, started/bound services and providers. Inspect effective manifest export, intent filters and permissions for every variant. Resolve implicit external targets and verify input.

- Validate extras, URI/ClipData and caller trust before using them; use explicit intents for private operations. Receiver registration flags and exported requirements are API/target-dependent. Keep onReceive bounded; choose the appropriate handoff for longer work.

- Use scoped URI grants and compatible component contracts; do not equate an intent filter with authorization. Handle absent handlers and process recreation.

- Test expected callers, malformed or missing extras, untrusted inputs and denied access. Coordinate detailed threat review with active android-security.

## Primary sources

- https://developer.android.com/guide/components/intents-filters
- https://developer.android.com/develop/background-work/background-tasks/broadcasts
- https://developer.android.com/guide/topics/providers/content-providers
