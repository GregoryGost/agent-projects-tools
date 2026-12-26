# Statements, transactions and HikariCP

Bind values through prepared statements. Map identifiers and sort directions from trusted choices. Verify null JDBC types, time zones, decimal precision, generated keys and driver-specific batch counts. A partial batch exception requires explicit transaction handling. Test streaming fetch behavior on the selected driver.

Use try-with-resources for owned handles. Respect a framework-managed connection and its transaction. Bound HikariCP `maximumPoolSize` across replicas, other pools, nested transactions and database reserves. `connectionTimeout` bounds borrowing, not SQL execution. Set coherent acquisition, statement, network and request deadlines. Verify `maxLifetime` against infrastructure limits and return of resources under cancellation.
