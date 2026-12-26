# Failure classification and deadlines

Reserve budget for acquisition, remote work and cleanup. Recompute remaining time before each delay and attempt. Use capped exponential backoff with jitter and respect applicable Retry-After within budget. Avoid retrying validation, authorization, caller cancellation or unreconciled writes.

Choose a bulkhead for isolation and a circuit breaker for sustained dependency failures. Bound wait queues and half-open probes. Count only relevant failures and choose whether the breaker observes attempts or logical operations. Verify minimum volume, recovery, fallback correctness and per-instance state.
