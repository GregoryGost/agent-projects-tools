# Connections and persistence

Match `@ServiceConnection` support to the actual container type and connection details. Check effective endpoints when dynamic properties are present. Keep the container alive for the cached context, preferably through a single context owner when appropriate.

For persistence tests verify the actual JDBC URL and replacement settings. Run migrations for the intended dialect. Flush and clear before reading to expose SQL and first-level cache effects. Explicitly exercise deferred constraints and after-commit callbacks where relevant.
