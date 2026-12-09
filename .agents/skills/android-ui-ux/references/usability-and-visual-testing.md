# Usability and visual testing

- Derive expected outcomes from requirements independently of current implementation. Select relevant manual, semantics, instrumentation, screenshot and performance checks; actual usability studies require authorized participants.
- Test representative device/API/window, light/dark/dynamic theme, text/display scale, RTL/locale, navigation mode, input and failure states as appropriate. Record exclusions and reasons rather than claiming universal coverage.
- Use previews/static checks for early feedback; collect final saved artifact/commit, variant, commands, device/API/settings, expected/observed results, evidence and gaps. Screenshot baselines require controlled fixture, rendering environment and explicit review of intentional changes.
- Verify actual accessibility services and semantics, not just pixels. Use android-testing when independently active for test engineering, with device/process ownership and cleanup; native UI does not require browser tools.
- Required unavailable checks are NOT VERIFIED. Design-only scope need not run an app; label implementation/runtime evidence not performed and don't claim UX acceptance.

## Primary sources and applicability

- https://developer.android.com/guide/topics/ui/accessibility/testing
- https://developer.android.com/docs/quality-guidelines/adaptive-app-quality
- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.android.com/training/testing/fundamentals

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
