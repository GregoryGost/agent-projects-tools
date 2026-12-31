# Unreal Performance rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Performance Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_performance.md + unreal-performance` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-performance`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_performance.md` and `unreal-performance` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Establish a user-visible symptom, target, metric and reproducible baseline before tuning. Do not prescribe global FPS, memory, polygon or texture budgets.
- Separate game, render, RHI and GPU work from waits, frame limits and presentation. Compare frame-time distributions and individual stalls, not only average FPS.
- Measure on the relevant build and device. Keep Editor overhead and diagnostic instrumentation explicit. Avoid comparing different scenes, cache states, resolutions or workloads as a single result.
- Distinguish retained objects, allocation churn, reserved memory, streaming pools and GPU residency. Match channels and symbol availability to the question.
- Treat trace capture, storage and analysis as separate operations. Bound cost and sensitive data. Use the actual authorized server and stop only task-owned captures.

## Cost of a simulated world

Pair frame measurements with completed simulation time, workload and output quality. Do not count dropped steps, skipped interactions or missing effects as equivalent work.

## Verification

Report before and after measurements, build, device, variability and any unresolved cause or regression. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected `unreal-rendering` for render changes, `unreal-testing` for repeatable scenarios, `unreal-networking` for traffic and `unreal-mcp` for Editor toolsets. Insights analysis can run independently.
