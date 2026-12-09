# Recomposition, stability and identity

- Read where state is observed in composition, layout or draw; invalidation does not necessarily mean every child rerenders. Composables may be skipped, restarted, reordered or discarded; rendering must be safe under these conditions.

- Use stable inputs and correct item/call-site identity; verify strong skipping behavior in the actual compiler version. @Stable/@Immutable are promises, not directives that repair mutable objects or incorrect equality.

- Use derivedStateOf only when inputs change more often than useful output, and remember expensive pure calculations with correct keys. Avoid premature caching and missing invalidation.

- Measure relevant release-like frame timing, traces and compiler reports before optimization; recomposition count alone is not a performance regression.

## Primary sources

- https://developer.android.com/develop/ui/compose/lifecycle
- https://developer.android.com/develop/ui/compose/performance/stability
- https://developer.android.com/develop/ui/compose/performance/bestpractices
