# Listener and acknowledgement semantics

For manual modes verify when the container commits and which thread invokes acknowledgement. With `asyncAcks` out-of-order acknowledgements within a poll can be deferred until gaps close. Delivery can pause and duplicates become more likely after failure. `nack()` is incompatible with `asyncAcks`.

Check the selected version's asynchronous listener return support. Returning normally after handing work to an unrelated executor can acknowledge too early. For batch failures identify the failed index, remaining records and exact retry behavior. Verify deserialization errors before listener invocation.
