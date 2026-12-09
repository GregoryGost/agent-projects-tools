# Testing strategy and boundaries

- Identify actual contract and smallest faithful test: pure JVM, Android simulation, component/instrumented integration, UI flow, system/cross-app or hardware. Test behavior observable at the boundary, not private implementation unless explicitly required.

- Use fakes for deterministic external behavior where useful; integration tests cover real adapters, migrations, OS behavior and failure. Do not substitute mocks for device behavior that is the subject of acceptance.

- Trace success, empty/error, cancellation, recreation, concurrency, permissions and resource cleanup where relevant. Select coverage based on project risk, not a universal numeric threshold.

- Record independent oracle and environment; compile-only checks, previews and simulated tests cannot prove actual Android runtime.

## Primary sources

- https://developer.android.com/training/testing/fundamentals
- https://developer.android.com/training/testing/fundamentals/strategies
