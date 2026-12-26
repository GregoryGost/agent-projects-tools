# PostgreSQL

Record server version, isolation, SQLSTATE and the complete read-decide-write sequence. For serialization failure `40001` roll back and replay the entire transaction including decision logic under a bounded safe retry policy. Check deadlock `40P01` separately. Do not retry every unique violation blindly.

At Read Committed, successive statements may see different snapshots. Use a unique constraint, conditional write or suitable locking for the invariant. Verify the chosen conflict target, `RETURNING` result and concurrent outcome. An aborted transaction needs rollback or a valid savepoint recovery.
