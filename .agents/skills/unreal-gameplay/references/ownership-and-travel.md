# Choosing the state owner

| Requirement | Candidate and constraint |
| --- | --- |
| Rules and admission | GameMode on the authority. Expose relevant shared results through GameState. |
| Per-player match data | PlayerState, checking relevancy and travel behavior. |
| Local interaction | LocalPlayer or owning PlayerController. Other clients cannot rely on that controller being present. |
| Physical avatar | Pawn or Character and focused components. Possession can change independently of the player. |
| Cross-map session data | GameInstance or a matching subsystem. Do not retain obsolete world references. |

Use a World subsystem when work belongs to one world. Choose a LocalPlayer subsystem for per-seat UI or input. Avoid a new global service merely to share a value between two existing owners.

## Respawn example

Trace the old pawn, new pawn, controller and PlayerState on each relevant side. Account for replicated references arriving later. Detach handlers from the old pawn, then bind when prerequisites exist and initialize observers from current state. Test possession twice and travel with a pending callback.
