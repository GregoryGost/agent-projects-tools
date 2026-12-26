# Microsoft SQL Server (MSSQL)

Check edition, database `READ_COMMITTED_SNAPSHOT`, `ALLOW_SNAPSHOT_ISOLATION`, transaction isolation and `SET XACT_ABORT`. Inspect `XACT_STATE()` where the session is usable. At -1 the transaction is uncommittable and requires a full rollback. At 0 there is no active transaction. At 1 it can commit but the business operation may still require rollback.

Check lock order and actual plans before choosing hints. `READPAST` has isolation and row-versioning restrictions and does not skip every page lock. `WITH (SNAPSHOT)` targets memory-optimized tables. Test competing sessions, deadlock victim handling and stored procedure error propagation with the actual JDBC driver.
