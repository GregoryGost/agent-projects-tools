# Android Core critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Determine the real module, app/process/component owner, manifest merge result, minSdk/targetSdk/compileSdk, OS and AndroidX versions. Distinguish device API, target-gated behavior, runtime permission, feature support and compatibility shims.
- [ ] Model UI and data ownership, single authoritative state, restoration and lifecycle separately. No retained short-lived Activity/View/Fragment binding or implicit durable ViewModel state. Keep main-thread work bounded; distinguish cancellation from completion of external work.
- [ ] Select only project-required libraries and architecture. Hilt, Room, DataStore, WorkManager, Compose and asynchronous libraries are not implied runtime dependencies. Respect active Kotlin coroutine/Flow materials for asynchronous engineering.
- [ ] Validate component export/permission contracts, background-execution and foreground-service restrictions, callback registration symmetry, persistence transactions/migrations and process-death behavior. Do not rely on onDestroy for durable work or cleanup after kill.
- [ ] Use project-authorized checks on the final saved snapshot, actual variant and representative API levels; distinguish compiler, lint, device runtime and unverified checks. Preserve request routing, architecture/DBA gates, and resource ownership.

## Task-specific coverage

- [ ] SDK and API compatibility: Evidence: affected variant lint/API checks and behavior on the minimum and relevant newer target/device combinations; record unavailable combinations. See [reference](sdk-and-api-compatibility.md).
- [ ] Application and process ownership: Validate cold start, recreation and real process restart; do not treat force-stop, rotation and OS process reclaim as equivalent. See [reference](application-and-process.md).
- [ ] Activity and Fragment lifecycle: Test recreation, back stack removal, repeated stop/start, and view destruction with surviving fragment; check listener count and stale updates. See [reference](activity-and-fragment-lifecycle.md).
- [ ] Services and background work: Check cancellation, repeated start, partial startup, process restart, background restriction and clean stop; stop only owned work and report missing runtime evidence. See [reference](services-and-background-work.md).
- [ ] Architecture and modularization: Review dependencies and ownership against real callers; a layer diagram alone is not proof of correct state transitions. See [reference](architecture-and-modularization.md).
- [ ] ViewModel and UI state: Test initial/load/error/empty states, concurrent actions, owner clearing and recreation. Verify persisted restoration separately. See [reference](viewmodel-and-state.md).
- [ ] Lifecycle-aware coroutines: Test start/stop cycles, cancellation, re-subscription, callback removal and late completion. A cancelled Job does not prove a native/blocking API has returned. See [reference](lifecycle-aware-coroutines.md).
- [ ] Saved state and restoration: Validate rotation/recreation and actual process death plus restore; check invalid or removed IDs and empty/default state. See [reference](saved-state-and-restoration.md).
- [ ] Hilt and dependency injection: Check graph compilation, variant-specific replacements and lifecycle tests; use selected Hilt testing facilities for actual integration instead of production singleton mutation. See [reference](dependency-injection-hilt.md).
- [ ] Room and transactions: Validate migration on representative old data, constraints, query plan where performance matters and process restart. Treat schema changes as subject to project DBA/architecture gates. See [reference](room-and-transactions.md).
- [ ] DataStore and persistence: Test concurrent updates, restart, migration from existing storage and failure/corruption policy without touching real user data. See [reference](datastore-and-persistence.md).
- [ ] Permissions and Activity Result API: Check merged manifest and denial, grant, revoke, recreation and limited access on relevant versions; avoid destructive ADB grant/reset on user devices. See [reference](permissions-and-activity-results.md).
- [ ] Intents and app component contracts: Test expected callers, malformed or missing extras, untrusted inputs and denied access. Coordinate detailed threat review with active android-security. See [reference](intents-and-app-components.md).
- [ ] Resources and localization: Validate representative locales and configuration changes, long/large text and missing translations; do not introduce new languages or design requirements without scope. See [reference](resources-and-localization.md).
- [ ] Network and connectivity: Test loss, handover, denied access and endpoint failure. Never infer service success solely from a transport or connectivity flag. See [reference](network-and-connectivity.md).
- [ ] Memory, responsiveness and resource leaks: Repeat start/stop/recreation and compare retained objects and resource counts after quiescence. Don't infer leak-free from a single heap sample. See [reference](memory-and-resource-leaks.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.
