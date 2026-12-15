# From grant to completion

Map the Ability System Component (ASC) to its logical owner and current avatar. An ASC on PlayerState may outlive several pawns. Define which attributes, effects and granted abilities should persist across death. Track grant handles and detach listeners tied to the outgoing avatar without removing unrelated effects.

Check required, blocked and granted tags and resource availability at activation and commit. A cost may become unavailable during targeting. Handle failed commit with the appropriate termination and feedback. Keep task and delegate ownership consistent with per-actor or per-execution state.

## Interrupted montage

Exercise completion, interruption, cancellation and avatar teardown independently. Ensure a late task completion cannot finish a newer activation. A successful cancellation follows the engine's termination path. Avoid a second unconditional end. Check that the ability can activate again when allowed and that unrelated blocking tags survive.
