# Room and transactions

- Read entities, DAO queries, indices/constraints, schema exports and existing migration policy. Model identity, conflict semantics, ordering and nullability; inspect actual SQL and transaction boundaries. Keep main-thread blocking access disabled in production unless explicitly justified.

- Use a transaction for multi-step invariants and test rollback, conflicts and concurrent writers. Do not perform unrelated long-running network calls in transactions. Observable queries may re-run; choose meaningful distinct state where needed.

- Export schemas and test migrations from every required supported source version through the real path. Auto migrations require explicit specs for ambiguous changes. Never use destructive fallback to hide a missing migration unless data loss is explicitly accepted.

- Validate migration on representative old data, constraints, query plan where performance matters and process restart. Treat schema changes as subject to project DBA/architecture gates.

## Primary sources

- https://developer.android.com/training/data-storage/room
- https://developer.android.com/training/data-storage/room/migrating-db-versions
- https://developer.android.com/training/data-storage/room/testing-db
