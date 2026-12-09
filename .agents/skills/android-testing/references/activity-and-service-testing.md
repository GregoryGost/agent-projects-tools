# Activity and service testing

- Use ActivityScenario/FragmentScenario or selected supported harness to drive lifecycle transitions and recreation; don't assume scenario.recreate simulates process death. Close scenarios and avoid stale Activity references.

- Test actual Service start/bind/stop and permission/FGS constraints using isolated test components, not direct callback invocation as only evidence. Distinguish started versus bound lifetime and OS policy.

- Verify repeated start/stop, navigation, owner clearing, background/foreground transitions, result delivery and cleanup; native/external work must actually stop where required.

- Record lifecycle transition observed and actual component state; no arbitrary sleep as readiness.

## Primary sources

- https://developer.android.com/training/testing/instrumented-tests/androidx-test-libraries
- https://developer.android.com/reference/androidx/test/core/app/ActivityScenario
- https://developer.android.com/reference/androidx/test/rule/ServiceTestRule
