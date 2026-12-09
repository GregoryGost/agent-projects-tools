# Saved state and restoration

- Separate transient UI state, configuration-surviving state, saved-instance state and durable storage. Store only small reconstruction inputs (IDs, filter, selection) in Bundle/SavedStateHandle; reconstruct large or sensitive data from its authoritative source.

- SavedStateHandle is tied to saved state and task/owner lifecycle, not a general durable DB. Account for save timing and process recreation; do not promise survival of force-stop, task removal or reboot.

- Use stable keys, default/missing values and schema compatibility. Do not store large collections or secrets in saved state to work around persistence.

- Validate rotation/recreation and actual process death plus restore; check invalid or removed IDs and empty/default state.

## Primary sources

- https://developer.android.com/topic/libraries/architecture/viewmodel/viewmodel-savedstate
- https://developer.android.com/topic/libraries/architecture/saving-states
