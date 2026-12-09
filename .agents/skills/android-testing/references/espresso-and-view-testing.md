# Espresso and View testing

- Use selected Espresso matchers/actions/assertions for the app's Views; choose meaningful IDs/content rather than screen positions. View hierarchy and Compose semantics require different APIs.

- Use built-in synchronization and registered idling resources for relevant external async work; unregister idling resources and avoid sleeping/polling without deadlines.

- Test user-observable behavior, error and back navigation, with realistic view state; avoid asserting incidental layout hierarchy.

- Use actual target variant and runtime and record executed assertions. Use UI Automator for relevant system/external surfaces, not Espresso assumptions.

## Primary sources

- https://developer.android.com/training/testing/espresso
- https://developer.android.com/training/testing/espresso/idling-resource
