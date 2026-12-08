# Reproducible configuration and CI

- Record supported CMake/compiler/SDK versions, source revision, dependency revisions/hashes or lockfiles, generator, platform/architecture, preset/configuration and relevant environment. Separate developer-local paths/credentials from shared presets.
- Prefer isolated out-of-source build trees and distinct caches per incompatible configuration/toolchain. Preserve intentional project conventions; no automatic cleaning or rewriting shared build state.
- Make dependency selection deterministic according to project policy; inspect provider, platform-specific resolution and offline behavior. Reproducible dependency selection is not a proof of byte-identical binaries; timestamps, paths, compiler, linker and packaging may affect output.
- Keep configure, build, test, install and package matrix entries explicit. Verify minimum supported versions and relevant consumers when required; do not extrapolate a successful local Debug/Ninja run to Release/MSVC or another target.
- Inspect cache keys for compiler/SDK/generator/flags/dependency compatibility. Never use stale generated files or previous results as current acceptance. Avoid unapproved network fetch, cache upload or artifact publication.
- Record exact command, tool version, configuration, snapshot, result and missing checks; ensure cleanup of exclusively owned scratch builds/processes only.
Sources: [presets](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html), [cmake CLI](https://cmake.org/cmake/help/latest/manual/cmake.1.html), [Using Dependencies](https://cmake.org/cmake/help/latest/guide/using-dependencies/index.html).
