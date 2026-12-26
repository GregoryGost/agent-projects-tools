# Inbox, outbox and external effects

For a local database effect, use a unique operation key scoped to the consumer and tenant. In one transaction claim the key, check for conflicting payloads, apply the change and persist any outgoing event. A failed transaction must leave the work retryable. Commit before acknowledging. Reconcile redelivery against committed state.

An outbox relay can crash after broker acceptance and before marking sent. Preserve the same event ID on resend. Bound retention by the real replay horizon. Ensure relay concurrency preserves required per-key ordering. An external nontransactional call needs its own idempotency or reconciliation protocol.
