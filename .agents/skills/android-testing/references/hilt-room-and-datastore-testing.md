# Hilt, Room and DataStore tests

- Use selected Hilt test runner/component replacements scoped to tests; avoid altering production bindings or global singletons. Close owned resources and verify injection integration separately from fake-based units.

- Room DAO/invariant tests should use a real compatible DB as required; migration tests use exported schemas and representative data, verify preservation/constraints and supported migration paths, not only opening an empty in-memory DB.

- Use isolated temporary DataStore files and appropriate single/multi-process instance semantics; test concurrent edit/update, corruption and migration without production files.

- Clean up DB/store owner scope and files after completion; record actual schema/version and persistence/restart checks.

## Primary sources

- https://developer.android.com/training/dependency-injection/hilt-testing
- https://developer.android.com/training/data-storage/room/testing-db
- https://developer.android.com/training/data-storage/room/migrating-db-versions
- https://developer.android.com/topic/libraries/architecture/datastore
