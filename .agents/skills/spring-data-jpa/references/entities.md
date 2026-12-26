# Identity and transaction state

Respect provider requirements for entity construction and proxies. Use records for appropriate DTO projections. Avoid Lombok-generated entity equality or string methods that traverse lazy graphs or mutable IDs. Check cascade and orphan removal against aggregate ownership.

Check new-entity detection and use the managed result of merge. Dirty checking can issue writes at flush, including before queries. Explicitly test commit-time failures. A read-only hint is not an authorization boundary. Verify optimistic `@Version` conflicts without automatically replaying stale client decisions.
