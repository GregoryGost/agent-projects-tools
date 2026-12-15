# Widget data flow and cost

Distinguish widget initialization from repeated construction, activation and assignment of list items. Initialize the visible value when binding. Remove callbacks on unbind and test replacing the model while the old one still receives updates. For MVVM check the actual ViewModel source and FieldNotify broadcasts, including dependent computed fields. Avoid triggering a feedback loop when reflecting an edit back into the view.

Identify whether the issue is stale data, update frequency, layout, paint or GPU composition. For large lists check virtualization and reuse. Prefer change events for sparse updates and bounded per-frame work for continuous values. Invalidation saves work on stable subtrees. A Retainer Panel trades drawing cost for a render target and possible visual latency. Compare the changed screen under the same animation, focus and input load before accepting the trade.
