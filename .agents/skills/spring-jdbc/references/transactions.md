# Transactions and streaming

Check `@Transactional` proxy entry, DataSource identity, any routing key and exception translation. Preserve the underlying SQL state and vendor code for retry classification without logging parameter values. Do not manually commit a managed transaction.

Consume and close `queryForStream` results inside the connection lifetime. Verify real fetch size behavior. For keyset pagination order by a stable unique tuple, match the continuation predicate including null ordering and define consistency under concurrent inserts.
