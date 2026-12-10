# Android Testing rules

Activate only through exact android_testing.md Active Rules entry, android-testing Active Stack Profiles entry, or enabled Android Testing Profile naming the exact pair. File presence is not activation.

## Required skills

- android-testing
- android-core
- kotlin-testing

Required rules (independently active):
- .agents/rules/android_core.md
- .agents/rules/kotlin_testing.md

Validate the complete transitive dependency closure through material_dependencies.md.

## Engineering constraints

- Read requirements, real implementation and callers, selected runners/frameworks, source sets, variants, build/device/API/ABI matrix and allowed commands. Derive independent behavioral oracles, including failure and lifecycle paths.
- Select the narrowest sufficient boundary: host JVM, simulated Android, instrumentation, Compose/View UI, cross-app, native runtime, physical hardware or benchmark. Do not treat compilation, previews or a different boundary as equivalent acceptance.
- Use explicit device serial/ownership and isolated test package/data; never wipe user data, change real device settings, install APKs or stop unrelated processes without authorization. Record and clean up owned emulators, ADB subprocesses, runners, logs and fixtures.
- Preserve original failures and distinguish assertion failures, environment blockers, flaky runs and skipped/unavailable checks. Use bounded synchronization and timeouts, not arbitrary sleeps or retries that conceal defects.
- Report final snapshot/artifact identity, commands, variant, runner, device/API/ABI, required checks and actual outcomes. Required unavailable checks are NOT VERIFIED; preserve architecture and resource gates.
- Use independently active android-ui-ux for user-flow, visual and accessibility acceptance criteria, android-compose for Compose correctness, android-ndk-jni/go-cgo for native boundaries, android-vpn and android-security for their domain oracles, android-gradle for build configuration, and active kotlin-coroutines/kotlin-flow for async primitives. No test framework, emulator or SDK is automatically installed or activated.
- Use focused android-testing references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.
