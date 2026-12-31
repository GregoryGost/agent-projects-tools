---
name: unreal-performance
description: "Use for UE 5.9 Unreal Insights traces, CPU and GPU cost, memory, streaming, hitches and benchmarks."
---

# Unreal Performance

Use only for Unreal Engine 5.9.x within the enabled **Unreal Performance Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_performance.md + unreal-performance` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_performance.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_performance.md` and `unreal-performance` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Define a repeatable scene or interaction, its correctness criteria and a measurable regression target.
2. Capture the smallest useful baseline. Identify the critical path and test a competing explanation using an isolated change.
3. Repeat under comparable conditions and inspect outliers, memory and visual or gameplay tradeoffs.
4. Report before and after measurements, build, device, variability and any unresolved cause or regression.

## Cost of a simulated world

Use a fixed input trace and repeat the same route at controlled population and contact density. Record simulated seconds per wall second, missed steps, catch-up bursts, active bodies, effects and streaming load. Compare CPU, GPU and waits around the first slow frame.

Measure distributions for steady travel and bursts separately. Match output trajectories, input latency and essential feedback against acceptance limits before claiming a gain. Use active `simulation-core` for time accounting and `game-vfx` for effect budgets.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Frame budgets and regression experiments](references/frame-analysis.md)
- [Residency, traces and tool ownership](references/memory-and-capture.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected `unreal-rendering` for render changes, `unreal-testing` for repeatable scenarios, `unreal-networking` for traffic and `unreal-mcp` for Editor toolsets. Insights analysis can run independently.
