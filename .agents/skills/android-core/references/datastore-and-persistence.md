# DataStore and persistence

- Choose Preferences or typed DataStore (e.g. Proto) for small transactional settings, Room for relational/partial updates, or other project-selected storage. DataStore and Room are not automatically encrypted.

- Use one compatible DataStore instance per file per process; do not mix single- and multi-process stores for a file. Select MultiProcessDataStore only when actual multi-process access requires it; avoid mutable serialized objects.

- Perform atomic read-modify-write with edit/updateData. Treat I/O, corruption and migration failures deliberately; do not catch all exceptions and replace valid data with defaults. Keep migrations idempotent and avoid blocking calls to the same store inside updates.

- Test concurrent updates, restart, migration from existing storage and failure/corruption policy without touching real user data.

## Primary sources

- https://developer.android.com/topic/libraries/architecture/datastore
- https://developer.android.com/training/data-storage
