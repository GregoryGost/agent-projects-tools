# SDK and API compatibility

- Read the effective module SDK levels and manifest, actual device API, extension/feature availability, AndroidX version and target-gated behavior. compileSdk exposes symbols; minSdk constrains install/support; targetSdk changes compatibility behavior. None proves runtime availability.

- Use SDK_INT/extension and feature checks or compatible AndroidX APIs where documented; annotations communicate requirements but do not perform runtime guards. Trace the older-API branch and permission failures.

- Before upgrading targetSdk audit version-specific changes (including edge-to-edge, storage, notifications, foreground execution and local network access where applicable). Do not increase minSdk to silence a diagnostic without authorization.

- Evidence: affected variant lint/API checks and behavior on the minimum and relevant newer target/device combinations; record unavailable combinations.

## Primary sources

- https://developer.android.com/guide/topics/manifest/uses-sdk-element
- https://developer.android.com/about/versions
