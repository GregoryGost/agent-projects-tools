# Perceived performance

- Identify the actual slow journey and user-visible latency: initial content, interaction response, scroll, transition or refresh. Separate network/backend waits from render problems.
- Keep useful content stable during updates and show truthful progress; placeholders should approximate intended geometry when practical. Avoid fake progress, flicker and unnecessary layout shifts.
- Allow safe interaction/cancel while work is pending according to the domain contract; prevent duplicate non-idempotent operations.
- Define a project-relevant performance acceptance criterion and collect representative traces/benchmarks in an appropriate build and device; do not invent universal frame or startup budgets.
- Route Compose/render implementation and benchmark execution to active technical materials. Previews and debug screenshots do not prove smoothness.

## Primary sources and applicability

- https://developer.android.com/docs/quality-guidelines/core-app-quality
- https://developer.android.com/topic/performance/vitals
- https://developer.apple.com/design/human-interface-guidelines/loading

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
