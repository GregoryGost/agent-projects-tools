# Schema and deployment

Use the existing Flyway or Liquibase history and migration owner. Avoid rewriting an applied migration. Check transactional DDL, online index support, metadata locks, backfill impact and execution privileges for the exact engine. Separate application startup permissions from administrative permissions.

For rolling deployment expand compatibly, backfill in bounded resumable units, verify invariants, switch readers and writers, then retire obsolete schema only after rollback compatibility is addressed. Test an upgrade from representative prior state and a fresh schema. Execution against shared databases requires approval.
