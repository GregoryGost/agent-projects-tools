# State saving and restoration

- Choose remember for composition-only state, rememberSaveable for small saveable UI state across supported recreation, ViewModel for screen owner state, SavedStateHandle for small reconstruction inputs, persistent data for durable state.

- Use Saver only for well-defined compact data; save IDs instead of objects/secrets/large lists. Scope state to actual navigation entry and stable identity; check removed destination and task semantics.

- Do not restore active native/remote resources by serializing handles; re-establish from authoritative state. Account for process death, unsupported values and missing data.

- Use state-restoration test helpers when selected and real recreation/process-death tests where required; test changed data and default values.

## Primary sources

- https://developer.android.com/develop/ui/compose/state-saving
- https://developer.android.com/topic/libraries/architecture/saving-states
