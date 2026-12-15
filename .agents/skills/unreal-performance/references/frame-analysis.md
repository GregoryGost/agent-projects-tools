# Frame budgets and regression experiments

Record the executable, revision, map, traversal, population, camera, quality, resolution, driver, sync and frame cap. Separate a cold run from repeated warm runs. Use an approved packaged configuration when the claim concerns players. For a project target of F frames per second the nominal frame interval is 1000/F milliseconds. Report a chosen percentile with sample duration and count, worst frames and the project's hitch threshold.

In Timing Insights align the same frame interval across Game, Render, RHI and GPU tracks. Pipelined work can overlap. Do not add thread durations to estimate frame time. Follow waits to the producer, including worker dependencies, presentation and synchronous loading.

## First encounter hitch

Collect the event window before changing quality. Compare asset IO, async loading, shader or PSO creation, GC and GPU work. Repeat the encounter after warmup and compare against an independent cold baseline where possible. Measure one proposed fix at a time. Compare visual output and other budgets. If variation exceeds the change, mark the result inconclusive.
