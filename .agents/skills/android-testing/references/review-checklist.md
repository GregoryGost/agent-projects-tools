# Android Testing critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Read requirements, real implementation and callers, selected runners/frameworks, source sets, variants, build/device/API/ABI matrix and allowed commands. Derive independent behavioral oracles, including failure and lifecycle paths.
- [ ] Select the narrowest sufficient boundary: host JVM, simulated Android, instrumentation, Compose/View UI, cross-app, native runtime, physical hardware or benchmark. Do not treat compilation, previews or a different boundary as equivalent acceptance.
- [ ] Use explicit device serial/ownership and isolated test package/data; never wipe user data, change real device settings, install APKs or stop unrelated processes without authorization. Record and clean up owned emulators, ADB subprocesses, runners, logs and fixtures.
- [ ] Preserve original failures and distinguish assertion failures, environment blockers, flaky runs and skipped/unavailable checks. Use bounded synchronization and timeouts, not arbitrary sleeps or retries that conceal defects.
- [ ] Report final snapshot/artifact identity, commands, variant, runner, device/API/ABI, required checks and actual outcomes. Required unavailable checks are NOT VERIFIED; preserve architecture and resource gates.

## Task-specific coverage

- [ ] Testing strategy and boundaries: Record independent oracle and environment; compile-only checks, previews and simulated tests cannot prove actual Android runtime. See [reference](testing-strategy-and-boundaries.md).
- [ ] Local JVM unit tests: Run focused and required suite tasks with actual variant. Assert negative paths and report host environment separately from device tests. See [reference](local-unit-tests.md).
- [ ] Instrumentation and AndroidX Test: Clean up test-owned state and processes; record device/API/ABI and test/app artifact identity. See [reference](instrumentation-and-androidx-test.md).
- [ ] Activity and service testing: Record lifecycle transition observed and actual component state; no arbitrary sleep as readiness. See [reference](activity-and-service-testing.md).
- [ ] Compose testing: Verify test count and variant/device; close fixtures and avoid production-only test hooks. Screenshot tests are complementary, not semantics or real device acceptance. See [reference](compose-testing.md).
- [ ] Espresso and View testing: Use actual target variant and runtime and record executed assertions. Use UI Automator for relevant system/external surfaces, not Espresso assumptions. See [reference](espresso-and-view-testing.md).
- [ ] UI Automator and system surfaces: Validate actual observed system state and app result, not a successful click; capture sanitized diagnostics and stop owned automation. See [reference](ui-automator.md).
- [ ] Hilt, Room and DataStore tests: Clean up DB/store owner scope and files after completion; record actual schema/version and persistence/restart checks. See [reference](hilt-room-and-datastore-testing.md).
- [ ] ADB and device management: Stop only owned ADB shell/logcat sessions and forwards/reverses created for the task; never kill shared ADB server or other devices by default. See [reference](adb-and-device-management.md).
- [ ] Emulators and managed devices: Stop owned emulators and collectors on success/failure; report unavailable acceleration/image/boot as NOT VERIFIED, not PASS. See [reference](emulators-and-managed-devices.md).
- [ ] Physical device testing: Record exact device and scenario limits; a single model cannot prove behavior across OEMs, and emulator results cannot substitute for required hardware. See [reference](physical-device-testing.md).
- [ ] Permissions and process death testing: Capture pre/post state, process identity and observed result; do not label ActivityScenario.recreate as process death. See [reference](permissions-and-process-death-testing.md).
- [ ] Network and failure injection: Restore owned network/test resources, record timeline and outcome; distinguish network absence from backend error. See [reference](network-and-failure-injection.md).
- [ ] Logcat, ANR and crash diagnosis: Stop owned logcat subprocess on completion, redact secrets and report unavailable privileged tombstones or traces. See [reference](logcat-and-crash-diagnostics.md).
- [ ] Native integration testing: Report runtime checks per actual artifact/ABI/device, and distinguish leak observation from proof of leak freedom. See [reference](native-integration-testing.md).
- [ ] Performance and benchmarks: Compare before/after under controlled conditions; report noise, sample size, limitations and stop owned collectors. See [reference](performance-and-benchmarks.md).
- [ ] Test isolation and cleanup: Record created resources and their final state; if cleanup is impossible or user requested retention, identify exactly what remains. See [reference](test-isolation-and-cleanup.md).
- [ ] CI and device matrix: Mark absent required device/tool/credential or blocked run NOT VERIFIED; cleanup owned infrastructure and don't publish/deploy by default. See [reference](ci-and-test-matrix.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.
