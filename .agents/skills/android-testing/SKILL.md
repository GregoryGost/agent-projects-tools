---
name: android-testing
description: "Use for Android unit and instrumentation tests, Compose/Espresso, UI Automator, ADB, emulators, physical devices, Logcat, test isolation and runtime evidence."
---

# Android Testing

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_testing.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- android-core
- .agents/rules/android_core.md
- kotlin-testing
- .agents/rules/kotlin_testing.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering defaults

1. Read requirements, real implementation and callers, selected runners/frameworks, source sets, variants, build/device/API/ABI matrix and allowed commands. Derive independent behavioral oracles, including failure and lifecycle paths.
2. Select the narrowest sufficient boundary: host JVM, simulated Android, instrumentation, Compose/View UI, cross-app, native runtime, physical hardware or benchmark. Do not treat compilation, previews or a different boundary as equivalent acceptance.
3. Use explicit device serial/ownership and isolated test package/data; never wipe user data, change real device settings, install APKs or stop unrelated processes without authorization. Record and clean up owned emulators, ADB subprocesses, runners, logs and fixtures.
4. Preserve original failures and distinguish assertion failures, environment blockers, flaky runs and skipped/unavailable checks. Use bounded synchronization and timeouts, not arbitrary sleeps or retries that conceal defects.
5. Report final snapshot/artifact identity, commands, variant, runner, device/API/ABI, required checks and actual outcomes. Required unavailable checks are NOT VERIFIED; preserve architecture and resource gates.

Load only relevant references. Verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Testing strategy and boundaries | references/testing-strategy-and-boundaries.md |
| Local JVM unit tests | references/local-unit-tests.md |
| Instrumentation and AndroidX Test | references/instrumentation-and-androidx-test.md |
| Activity and service testing | references/activity-and-service-testing.md |
| Compose testing | references/compose-testing.md |
| Espresso and View testing | references/espresso-and-view-testing.md |
| UI Automator and system surfaces | references/ui-automator.md |
| Hilt, Room and DataStore tests | references/hilt-room-and-datastore-testing.md |
| ADB and device management | references/adb-and-device-management.md |
| Emulators and managed devices | references/emulators-and-managed-devices.md |
| Physical device testing | references/physical-device-testing.md |
| Permissions and process death testing | references/permissions-and-process-death-testing.md |
| Network and failure injection | references/network-and-failure-injection.md |
| Logcat, ANR and crash diagnosis | references/logcat-and-crash-diagnostics.md |
| Native integration testing | references/native-integration-testing.md |
| Performance and benchmarks | references/performance-and-benchmarks.md |
| Test isolation and cleanup | references/test-isolation-and-cleanup.md |
| CI and device matrix | references/ci-and-test-matrix.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Use independently active android-ui-ux for user-flow, visual and accessibility acceptance criteria, android-compose for Compose correctness, android-ndk-jni/go-cgo for native boundaries, android-vpn and android-security for their domain oracles, android-gradle for build configuration, and active kotlin-coroutines/kotlin-flow for async primitives. No test framework, emulator or SDK is automatically installed or activated.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.

When independently active, network-testing owns isolated network topology, fault injection, capture and actual egress evidence; Android testing retains device/API, instrumentation, permissions and lifecycle evidence. No live network changes are implied.
