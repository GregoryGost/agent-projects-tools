# ViewModel and UI state

- Scope ViewModel to actual Activity, Fragment, navigation destination or graph owner. It survives appropriate configuration recreation, not process death or permanent removal of its owner. Keep Android UI/lifecycle objects out of long-lived ViewModels; use explicit data dependencies.

- Expose read-only UI state and accept actions. Derive screen state from authoritative data plus screen-owned input; avoid duplicated mutable sources and unbounded event buses. A one-shot event's loss/replay behavior must meet the real delivery contract.

- Where active Flow materials apply, use atomic updates for shared mutation; do not conflate durable actions into a latest-state stream without a contract. UI consumes state only while appropriate to lifecycle.

- Test initial/load/error/empty states, concurrent actions, owner clearing and recreation. Verify persisted restoration separately.

## Primary sources

- https://developer.android.com/topic/libraries/architecture/viewmodel
- https://developer.android.com/topic/architecture/ui-layer
- https://developer.android.com/topic/architecture/ui-layer/events
