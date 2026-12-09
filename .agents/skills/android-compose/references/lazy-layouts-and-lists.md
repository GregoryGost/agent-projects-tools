# Lazy layouts and lists

- Choose LazyColumn/Row/Grid for genuinely scrollable collections, not every small layout. Provide unique stable keys when item identity matters; contentType can help reuse compatible item compositions.

- Avoid zero-sized placeholder items, unbounded same-axis nested scrolling and mutable list identity assumptions. Keep item state keyed by identity; distinguish position from stable identity.

- Use correct scroll owner, pagination/load triggers and cancellation; no repeated I/O from item body. Measure actual layout, allocation and scrolling behavior.

- Test reorder/insert/delete, scroll restoration, heterogeneous items, empty/large lists and rapid updates.

## Primary sources

- https://developer.android.com/develop/ui/compose/lists
- https://developer.android.com/develop/ui/compose/performance/bestpractices
