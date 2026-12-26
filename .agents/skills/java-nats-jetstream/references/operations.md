# Exhaustion and lifecycle

`MaxDeliver` can emit an advisory without moving a payload to a dead-letter stream. Advisories can be missed. If recovery is required, persist the relevant events or track failures independently and reconcile against stream retention. Preserve stream sequence and operation identity. Confirm the quarantine write and restrict replay.

Stop new pulls and subscriptions, track pending publish futures and handler work, and allow acknowledgements before draining the owned jnats connection within a deadline. Verify timeout behavior and reconnect buffers. Do not delete shared streams or durable consumers during shutdown.
