# Compose testing

- Use selected Compose test rule and semantics APIs; prefer meaningful role/text/state/content description or stable test tags where necessary. Understand merged versus unmerged tree; avoid brittle hierarchy/coordinate selectors.

- Compose synchronization handles supported recomposition and animation clock; external I/O or Android system work may need explicit bounded wait/idling integration. Use mainClock only for supported time-controlled effects, not wall-clock network time.

- Test actions, state transitions, error/loading, navigation, accessibility and restoration against independent expected results. Include actual interactions, not only node existence.

- Verify test count and variant/device; close fixtures and avoid production-only test hooks. Screenshot tests are complementary, not semantics or real device acceptance.

## Primary sources

- https://developer.android.com/develop/ui/compose/testing
- https://developer.android.com/develop/ui/compose/testing/synchronization
- https://developer.android.com/develop/ui/compose/testing/apis
