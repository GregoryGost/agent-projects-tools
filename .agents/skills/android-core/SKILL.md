---
name: android-core
description: "Use for Android SDK and app components, lifecycle, architecture, ViewModel, Hilt, Room, DataStore, permissions, persistence and connectivity."
---

# Android Core

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_core.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- kotlin-core
- .agents/rules/kotlin_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering defaults

1. Determine the real module, app/process/component owner, manifest merge result, minSdk/targetSdk/compileSdk, OS and AndroidX versions. Distinguish device API, target-gated behavior, runtime permission, feature support and compatibility shims.
2. Model UI and data ownership, single authoritative state, restoration and lifecycle separately. No retained short-lived Activity/View/Fragment binding or implicit durable ViewModel state. Keep main-thread work bounded; distinguish cancellation from completion of external work.
3. Select only project-required libraries and architecture. Hilt, Room, DataStore, WorkManager, Compose and asynchronous libraries are not implied runtime dependencies. Respect active Kotlin coroutine/Flow materials for asynchronous engineering.
4. Validate component export/permission contracts, background-execution and foreground-service restrictions, callback registration symmetry, persistence transactions/migrations and process-death behavior. Do not rely on onDestroy for durable work or cleanup after kill.
5. Use project-authorized checks on the final saved snapshot, actual variant and representative API levels; distinguish compiler, lint, device runtime and unverified checks. Preserve request routing, architecture/DBA gates, and resource ownership.

Load only relevant references. Establish actual requirements and verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| SDK and API compatibility | references/sdk-and-api-compatibility.md |
| Application and process ownership | references/application-and-process.md |
| Activity and Fragment lifecycle | references/activity-and-fragment-lifecycle.md |
| Services and background work | references/services-and-background-work.md |
| Architecture and modularization | references/architecture-and-modularization.md |
| ViewModel and UI state | references/viewmodel-and-state.md |
| Lifecycle-aware coroutines | references/lifecycle-aware-coroutines.md |
| Saved state and restoration | references/saved-state-and-restoration.md |
| Hilt and dependency injection | references/dependency-injection-hilt.md |
| Room and transactions | references/room-and-transactions.md |
| DataStore and persistence | references/datastore-and-persistence.md |
| Permissions and Activity Result API | references/permissions-and-activity-results.md |
| Intents and app component contracts | references/intents-and-app-components.md |
| Resources and localization | references/resources-and-localization.md |
| Network and connectivity | references/network-and-connectivity.md |
| Memory, responsiveness and resource leaks | references/memory-and-resource-leaks.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

For async work coordinate with independently active kotlin-coroutines and kotlin-flow. android-compose owns Compose, android-gradle owns build and SDK/toolchain resolution, android-security owns trust boundaries, android-testing owns platform test engineering. No activation is inferred.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.
