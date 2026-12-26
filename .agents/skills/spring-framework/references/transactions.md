# Transaction and event semantics

Check propagation, isolation, timeout and rollback rules. By default unchecked exceptions and errors trigger rollback. Check configured all-exception defaults and checked failures explicitly. An inner rollback-only marker can fail the outer commit. `REQUIRES_NEW` may need an additional connection while the outer resource remains held.

An after-commit listener can lose work on process failure. Durable delivery may require an atomic outbox. Ensure writes performed after commit have an actual transaction. Verify no-transaction behavior and fallback policy.
