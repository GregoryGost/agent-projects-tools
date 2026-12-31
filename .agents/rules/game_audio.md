# Game Audio rules

Apply when the target selects `game_audio.md + game-audio` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `game-audio`

The mutual `game_audio.md ↔ game-audio` pair is intentional.

## Constraints

- Use approved assets and preserve ownership of event triggers, playback and mix state. Distinguish an authoritative event, a continuous parameter and a playback instance.
- Identify listener and emitter frames, distance units, perspective, attenuation and occlusion policy. Never drive authoritative game state from incidental audibility or voice culling.
- Define priorities and fallbacks under load. Preserve critical information when audio is muted, masked or unavailable. Avoid global audio setting changes without scope.

## Acceptance

Identify the event, emitter, listener, output, concurrency conditions, audible or measured result and cleanup. Mark missing listening or device evidence explicitly.

## Optional coordination

Use active `game-accessibility` for equivalent cues and the selected editor and performance materials for implementation and profiling.
