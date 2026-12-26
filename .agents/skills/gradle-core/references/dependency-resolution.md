# Dependency resolution and repositories

- Trace plugin repositories separately from library repositories and included build settings. Prefer approved scoped repositories/content filters; avoid dynamic versions, snapshots, arbitrary mirrors or local artifacts in reproducible builds unless explicitly policy-controlled.

- Use dependencyInsight and variant-specific resolvable configurations to explain version selection, capabilities, attributes and transitives. Treat exclusions, forces and substitutions as scoped compatibility decisions; don't suppress conflict without checking actual consumers.

- Inspect duplicate classes, native library collisions, resources and licensing/provenance before choosing exclusions. Preserve credentials outside repository and output.

- Verify affected runtime/compile/test and processor graphs; note offline cache limitations and do not fetch dependencies without permission.

## Primary sources

- https://docs.gradle.org/current/userguide/declaring_repositories.html
- https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html
- https://docs.gradle.org/current/userguide/dependency_resolution.html
