# MySQL InnoDB

Confirm InnoDB, isolation, index choice, access order and affected rows under the deployed Connector/J settings. Check gap and next-key locking for range scans. A locking read or update without an appropriate index can cause unexpected contention.

An InnoDB deadlock rolls back the victim transaction. By default a lock wait timeout rolls back the statement only. Check `innodb_rollback_on_timeout` and framework rollback behavior. For whole-unit retry explicitly clean up any remaining transaction first. Account for DDL that commits implicitly.
