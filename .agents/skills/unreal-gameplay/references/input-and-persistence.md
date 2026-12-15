# Input routing and saved state

For Enhanced Input, map the action's value type to the mapping context, modifiers and triggers. Check priority, consumption and whether the callback means started, continuously triggered, completed or cancelled. Remove only the context owned by this feature. Test keyboard and gamepad as applicable, interrupted actions, menu focus and a second local player. Identify which update needs per-frame data and which can use a timer or event.

## Restore without duplicating effects

Separate the save schema from live object pointers. Resolve stable IDs only after the destination world and dependent assets are ready. Validate schema version and bounds before applying data. Make repeated load behavior explicit, especially when setters broadcast events or grant items. Order asynchronous saves to the same slot and reject stale callbacks. Test a new profile, an older fixture and an interrupted save using disposable slots. Never overwrite the user's only copy during validation.
