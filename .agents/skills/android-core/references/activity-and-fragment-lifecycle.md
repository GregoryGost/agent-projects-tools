# Activity and Fragment lifecycle

- Map create/start/resume/pause/stop/destroy and the Fragment view lifecycle separately. A stopped activity may remain alive; a Fragment can outlive its view. Register observers against the actual owner (viewLifecycleOwner for view-bound work).

- Keep view bindings only between creation and onDestroyView; remove listeners and stop UI-owned work at its actual boundary. Avoid duplicate registration on repeated start/resume. Do not presume onDestroy will run after process kill.

- Handle multi-window, configuration changes, navigation back stack and state restoration instead of blocking recreation through manifest flags by default.

- Test recreation, back stack removal, repeated stop/start, and view destruction with surviving fragment; check listener count and stale updates.

## Primary sources

- https://developer.android.com/guide/components/activities/activity-lifecycle
- https://developer.android.com/guide/fragments/lifecycle
