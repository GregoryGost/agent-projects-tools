# Completion, context and shutdown

Pin the executor at asynchronous boundaries when isolation matters. `CompletableFuture` async methods commonly use the common pool by default. Non-async continuations can execute on the completing thread. `orTimeout` and `CompletableFuture.cancel` do not guarantee underlying work stops. Propagate deadlines to the operation, close owned handles and handle late results.

Restore interrupt status when catching an interruption that cannot be propagated and exit according to contract. Capture only approved context and restore the prior MDC in a finally block. Stop admission, allow a bounded drain, escalate as authorized and account for tasks returned by `shutdownNow`. Never shut down a shared executor owned elsewhere.
