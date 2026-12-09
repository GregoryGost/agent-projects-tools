# Permissions and process death testing

- Test first-run grant/deny, repeated deny, revoke and partial grant as supported by actual API/target. Use test device and real system flows where necessary; injected permission state alone does not prove UX.

- Separate configuration recreation, background stop, OS process reclaim, task removal and force-stop; these have different restart/restoration semantics. Use controlled process-death scenario preserving intended saved-state/task conditions.

- Verify authoritative persisted data and reconstruct small state, cancel or re-establish external work, and handle missing/revoked access. Do not invoke broad pm clear or reset permissions on user data without authorization.

- Capture pre/post state, process identity and observed result; do not label ActivityScenario.recreate as process death.

## Primary sources

- https://developer.android.com/training/permissions/requesting
- https://developer.android.com/topic/libraries/architecture/saving-states
- https://developer.android.com/guide/components/activities/process-lifecycle
