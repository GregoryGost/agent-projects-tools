# Architecture and modularization

- Start from product boundaries, existing modules and dependency direction. Android guidance separates UI and data responsibilities; add domain/use-case layer or modules when shared logic, build isolation or complexity justifies them. Do not force Clean Architecture or MVVM/MVI labels.

- Use authoritative state with explicit input actions, observable read-only snapshots and deliberate error/loading semantics. Repositories coordinate actual sources and policies, not empty wrappers by default.

- Keep platform lifecycle and Context near Android boundaries; isolate pure logic where useful. Define data freshness, offline source of truth, transactions and failure/retry behavior from requirements.

- Review dependencies and ownership against real callers; a layer diagram alone is not proof of correct state transitions.

## Primary sources

- https://developer.android.com/topic/architecture/recommendations
- https://developer.android.com/topic/architecture/data-layer
- https://developer.android.com/topic/modularization
