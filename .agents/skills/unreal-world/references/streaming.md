# Streaming and representation changes

Record whether the map uses level streaming or World Partition. For a missing actor identify the owning level or instance, grid, spatial loading flag, Data Layer asset and world-specific instance. Inspect actual runtime state, source position, range and readiness. Data Layers can apply even without spatial streaming. A visible Editor cell is insufficient evidence of activation in a packaged game.

## Object vanishes at distance

Trace source cell unload and HLOD proxy selection. Verify HLOD layer, exclusions, stale generated data, material fallback and bounds. Check both crossing directions, teleport and delayed activation. Verify collision and gameplay availability independently of the visible proxy. For distant coordinates trace conversions into lower precision shader, physics or external data representations before adding offsets.

With One File Per Actor compare changed packages as well as the map. A reference between actors can alter loading behavior. Keep unrelated cells and shared Level Instance sources untouched.
