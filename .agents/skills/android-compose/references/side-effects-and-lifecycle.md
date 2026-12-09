# Compose side effects and lifecycle

- Choose effect by lifetime: LaunchedEffect for composition-bound suspend work with key-based restart, rememberCoroutineScope for event-driven composition-owned work, DisposableEffect for registration/disposal, SideEffect for publication after successful composition.

- Do not launch jobs or mutate external state in rendering body. Use current values/rememberUpdatedState for long-running callbacks when changes should not restart an effect; include all true restart dependencies in keys.

- Composition lifetime is not foreground lifecycle. Use lifecycle-aware collectors/effects for work limited to STARTED/RESUMED; callbacks and upstream resources must release on actual cancellation/disposal.

- Test key changes, removal, navigation, stop/start and stale callbacks. No generic LaunchedEffect(Unit) workaround for incorrect owners.

## Primary sources

- https://developer.android.com/develop/ui/compose/side-effects
- https://developer.android.com/topic/libraries/architecture/coroutines
