# Buffers and streaming

Check codec limits and independent total stream quotas. Avoid unbounded aggregation by `collectList` or buffer joins. Establish whether the operator, codec or consumer owns each reference. Release manually retained buffers on success, error and cancellation.

Use supported discard hooks such as `doOnDiscard` for operators that discard owned pooled values. Avoid releasing an already forwarded reference. With StepVerifier control initial demand, request, cancel and use bounded verification time. Virtual time requires lazy creation of time-based operators.
