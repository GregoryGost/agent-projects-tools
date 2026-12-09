# Compose architecture and UDF

- Separate a screen owner that receives authoritative state and dispatches actions from reusable rendering components. Prefer state down, events up; maintain a single owner for each writable invariant. Do not equate UDF with a required MVI framework.

- Keep business operations in ViewModel/data or other real owners. Pure rendering should not trigger storage/network writes from its body; user actions and lifecycle effects have explicit contracts.

- Distinguish screen state, local visual state and long-running component state. Represent loading, content, empty/error states from requirements; don't add generic state machines for simple UI.

- Review event delivery/recreation against actual caller and use previews/tests with independent fake state.

## Primary sources

- https://developer.android.com/develop/ui/compose/architecture
- https://developer.android.com/topic/architecture/recommendations
