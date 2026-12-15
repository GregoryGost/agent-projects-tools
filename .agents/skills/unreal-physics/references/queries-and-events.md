# Collision queries and notifications

Identify the exact component and body. For a trace, follow the trace channel or object filters, ignored actors, shape and complexity settings. A line tests a path, a sweep tests a moving volume and an overlap tests intersection at a pose. Check the starting overlap and whether the caller needs the first block or all relevant results. Inspect collision geometry separately from visible render geometry.

For simulated contact check both object types, responses, collision-enabled modes and notification flags. A blocking response alone does not promise a hit event. Verify overlap event generation on both participants and observe which component emitted it.

## Apparent duplicate pickup

Record the object and component pair, step order and entry or exit state. A sub-stepped move can enter and leave during one game frame. Distinguish two valid transitions from multiple subscriptions. Make a one-shot gameplay effect idempotent at its owner instead of dropping every subsequent event that frame.
