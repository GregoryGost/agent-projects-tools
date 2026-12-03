# Configuration and external integrations

## Configuration

Resolve and validate the declared configuration sources once at startup (environment, validated files, secret stores, injected settings or existing project mechanism). Fail before accepting traffic on invalid required configuration. Distinguish missing/empty/defaulted values; validate port ranges, URLs, limits and units. Do not log full configuration or assume localhost/production defaults are safe. Prefer typed, immutable settings when appropriate; do not read process.env repeatedly on a hot request path or introduce dynamic config/feature flags without requirements.

@fastify/env and env-schema are candidate JSON Schema-based helpers. If selected, verify plugin registration/order and await configuration before dependent plugins use it; don't install a second config system or require environment-only configuration. Test startup with missing/invalid values using isolated environment or injected options. Keep test secrets and config distinct from production.

## Integrations and ownership

- Register shared pools/clients with explicit lifetime and visibility; use existing ORM, driver or client rather than inventing a second abstraction. Official @fastify/postgres, @fastify/mysql, @fastify/mongodb and @fastify/redis are optional lifecycle integrations; verify plugin ownership semantics and actual versions.
- Establish readiness at startup where the service contract requires it, not by opening a connection on each request. Preserve pool budgets, concurrency, operation timeout, cancellation, transaction and retry policies. Don't introduce database integrity sweeps or migrations at startup merely because a database is configured.
- Use plugin options/decorators for shared dependencies; avoid global singletons that make independent app/test instances share mutable state. Do not wrap borrowed/shared clients in a plugin that closes them on app.close().
- Separate business/persistence behavior from the HTTP boundary when warranted. Use parameterized queries, explicit tenant boundaries and transaction ownership in the existing data-access layer. Don't impose repositories/ORM on simple or non-database services.
- For outgoing HTTP use the declared client and bounded deadlines/cancellation; propagate request correlation safely, don't forward credentials indiscriminately, retry only when semantics permit. @fastify/http-proxy and @fastify/reply-from cover proxy-specific use, not every outbound request.
- Durable work requiring retries, delivery or persistence belongs to the existing worker/queue/job mechanism if the contract calls for it. onResponse or detached promises are not durable processing; do not introduce queue infrastructure by default.
- On successful or failed initialization and close, release owned connections, subscriptions, timers and listeners; use preClose/onClose according to dependencies. Register cleanup early and handle acquisition failures before ownership transfer.

## Review

Identify the provider and consumer scope, actual version, settings contract, resource owner, failure/cancellation paths, allowed retries and teardown. Tests use injection/fakes only at the declared boundary, real isolated external dependencies when their behavior matters. No destructive tests against shared systems.

Sources: [Database guide](https://fastify.dev/docs/latest/Guides/Database/), [@fastify/env](https://github.com/fastify/fastify-env), [env-schema](https://github.com/fastify/env-schema), [@fastify/postgres](https://github.com/fastify/fastify-postgres), [@fastify/mysql](https://github.com/fastify/fastify-mysql), [@fastify/mongodb](https://github.com/fastify/fastify-mongodb), [@fastify/redis](https://github.com/fastify/fastify-redis), [Hooks](https://fastify.dev/docs/latest/Reference/Hooks/).
