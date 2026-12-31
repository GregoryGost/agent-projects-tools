# Game Level Design rules

Apply when the target selects `game_level_design.md + game-level-design` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `game-level-design`

The mutual `game_level_design.md ↔ game-level-design` pair is intentional.

## Constraints

- Measure in the actual player or vehicle configuration, including camera, attachments and effective collision. A visual mesh, navigation path or static width alone cannot establish traversal.
- Tie scale and timing to supported movement, turn limits and interactions. Avoid universal dimensions. Preserve intentional obstacles and out-of-scope world content.
- Separate proposed layout, blockout evidence, final art, collision, navigation and streamed behavior. Inspect actual spawn, checkpoint and fallback states.

## Acceptance

Identify route, configuration, direction, limiting pose, measured clearance or time and observed recovery. Report untested traversal modes separately.

## Optional coordination

Coordinate with active `game-playtesting` for navigation observations and `unreal-world` for engine-specific streaming. Keep physical surface response with the selected simulation materials.
