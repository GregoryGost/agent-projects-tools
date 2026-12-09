# Dependency locking

- Identify actual lockable/resolvable configurations and lock mode, lockfiles, buildscript/included-build coverage and existing update policy. Locking records selected versions; it does not authenticate artifact bytes.

- Respect strict lock failures and update only authorized dependencies/configurations using selected Gradle's --update-locks or --write-locks as appropriate. These commands mutate files and may resolve network artifacts; no broad regeneration to make CI green.

- Review diff for unexpected transitive/variant/plugin changes; ensure intended configurations were resolved, not merely a help task. Do not claim all configurations locked if some are unvisited or intentionally excluded.

- Re-run relevant tasks without write/update flags under normal policy; preserve lockfiles with code changes and report uncovered configurations.

## Primary sources

- https://docs.gradle.org/current/userguide/dependency_locking.html
