# Android Core rules

Activate only through exact android_core.md Active Rules entry, android-core Active Stack Profiles entry, or enabled Android Core Profile naming the exact pair. File presence is not activation.

## Required skills

- android-core
- kotlin-core

Required rules (independently active):
- .agents/rules/kotlin_core.md

Validate the complete transitive dependency closure through material_dependencies.md.

## Engineering constraints

- Determine the real module, app/process/component owner, manifest merge result, minSdk/targetSdk/compileSdk, OS and AndroidX versions. Distinguish device API, target-gated behavior, runtime permission, feature support and compatibility shims.
- Model UI and data ownership, single authoritative state, restoration and lifecycle separately. No retained short-lived Activity/View/Fragment binding or implicit durable ViewModel state. Keep main-thread work bounded; distinguish cancellation from completion of external work.
- Select only project-required libraries and architecture. Hilt, Room, DataStore, WorkManager, Compose and asynchronous libraries are not implied runtime dependencies. Respect active Kotlin coroutine/Flow materials for asynchronous engineering.
- Validate component export/permission contracts, background-execution and foreground-service restrictions, callback registration symmetry, persistence transactions/migrations and process-death behavior. Do not rely on onDestroy for durable work or cleanup after kill.
- Use project-authorized checks on the final saved snapshot, actual variant and representative API levels; distinguish compiler, lint, device runtime and unverified checks. Preserve request routing, architecture/DBA gates, and resource ownership.
- For async work coordinate with independently active kotlin-coroutines and kotlin-flow. android-compose owns Compose, android-gradle owns build and SDK/toolchain resolution, android-security owns trust boundaries, android-testing owns platform test engineering. No activation is inferred.
- Use focused android-core references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.
