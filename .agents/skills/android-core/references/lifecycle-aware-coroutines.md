# Lifecycle-aware coroutines

- Use this Android-specific guidance with independently active Kotlin coroutine/Flow materials for those primitives. Identify the owner of each Job: ViewModel, view lifecycle, operation or explicitly managed longer-lived component. Do not create an unowned global scope.

- viewModelScope cancels on ViewModel clearing, not on every UI stop. lifecycleScope cancels on destruction. repeatOnLifecycle restarts and cancels its block with the requested lifecycle state; invoke registration once per owner, and use child launches for independent parallel collectors.

- Collect UI Flow with the supported lifecycle-aware mechanism (Compose collection is android-compose territory). Keep writes outside restartable collection unless their restart/idempotency contract requires it.

- Test start/stop cycles, cancellation, re-subscription, callback removal and late completion. A cancelled Job does not prove a native/blocking API has returned.

## Primary sources

- https://developer.android.com/topic/libraries/architecture/coroutines
- https://developer.android.com/topic/architecture/recommendations
