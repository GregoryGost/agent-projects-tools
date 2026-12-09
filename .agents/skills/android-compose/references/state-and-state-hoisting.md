# State and state hoisting

- Hoist only to the lowest common owner that reads or writes state (and related state changed together); use value/onValueChange or domain actions for reusable components. UI element state can stay local; screen/business state may belong in ViewModel.

- Snapshot state observes supported mutations, not arbitrary mutable collections or object internals. Publish immutable snapshots or use appropriate snapshot collections; avoid two-way synchronization loops.

- Use remember for composition lifetime, keyed by semantic identity when appropriate; collect Flow with collectAsStateWithLifecycle when the selected AndroidX API is available. Preserve stream semantics under active Flow guidance.

- Check repeated input, concurrent producer update, state retention and removal. Do not assert state is saved merely because remember was used.

## Primary sources

- https://developer.android.com/develop/ui/compose/state
- https://developer.android.com/develop/ui/compose/state-hoisting
