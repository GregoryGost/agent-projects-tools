# State, events and delivery

For each action record the producer, authoritative actor, owning connection, recipients and whether observers joining later need the result. A client interaction with an unowned world object may need to travel through its owned controller or pawn. Check target validity and game rules on the server. Ownership determines routing, not permission to accept every request.

## A door opened before another client joined

Replicate the durable open state. Derive presentation idempotently from the current value and keep a one-shot sound distinct. Use a RepNotify where appropriate. Ensure authoritative and initial paths also establish the correct presentation. Check default values, unresolved references and late relevance. Avoid depending on the order of unrelated notifications.

If only distant clients miss updates, inspect relevancy and connection-specific filtering before increasing frequency. Verify the selected backend's wake or flush behavior before changing dormant state. Confirm both object and owning actor participate in replication. Compare actor counts and bandwidth before changing priorities.
