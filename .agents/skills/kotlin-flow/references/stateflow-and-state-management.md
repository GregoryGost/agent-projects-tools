# StateFlow and state ownership

Use StateFlow for current observable state, not a queue of transitions. Define legitimate initial state, equality semantics and authoritative owner. Prefer private MutableStateFlow and public StateFlow via asStateFlow; expose mutation only when intentional. Publish stable, effectively immutable snapshots; val/read-only collections and data class copy do not guarantee deep immutability. In-place mutation or equality ignoring relevant fields can prevent notification. Slow collectors may skip intermediate states; equal values are conflated via equals. StateFlow never normally completes or fails; model terminal/error state explicitly if needed.

Use atomic update/updateAndGet/getAndUpdate or compareAndSet when supported for concurrent read-modify-write, not a separate read and assignment. Update functions may be invoked multiple times under contention: keep them free of externally visible effects. Atomic update of one StateFlow does not enforce invariants across multiple flows or resources. If transitions must be serialized or coupled, choose one state object, mutex or appropriate owner protocol. Keep long-lived work outside atomic transform; prevent stale asynchronous results overwriting newer state where the contract requires it.

Example (illustrative, verify API version and project conventions):

    private val _state = MutableStateFlow(CounterState(0))
    val state: StateFlow<CounterState> = _state.asStateFlow()
    fun increment() = _state.update { it.copy(count = it.count + 1) }

CounterState is assumed to be a data class with immutable count. Test state.value and required observed behavior; do not expect every assignment to be emitted. Sources: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-state-flow/ ; https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/update.html
