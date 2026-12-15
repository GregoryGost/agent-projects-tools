# Coroutine ownership and resumption

## Reconstruct the protocol

C++20 defines coroutine machinery. The project's return type, promise, awaiters and executor determine scheduling, cancellation, result delivery and ownership. Inspect them before inferring that a call starts work, moves threads or waits for completion.

1. Identify how the frame and promise are created, how parameter copies are initialized, how the return object receives access and whether `initial_suspend` delays the body. A borrowed argument can expire before the first statement.
2. For each `co_await`, follow any promise transformation, awaiter selection, `await_ready`, `await_suspend` and `await_resume`. Account for an immediately ready operation, an actual suspension, a false return from a Boolean suspend hook, transfer to another coroutine or an exception where applicable.
3. For `co_yield`, check the promise's `yield_value` and how long a yielded reference remains valid. For `co_return` and failure, trace result storage, `return_value` or `return_void`, `unhandled_exception`, continuation delivery and `final_suspend`.
4. Identify the owner responsible for releasing a suspended frame. A copied `std::coroutine_handle` does not extend its lifetime. A coroutine that completes without remaining suspended at the end can already have destroyed its frame. Never resume a final-suspended coroutine. Call `destroy()` only on a live suspended frame under the agreed ownership protocol.

## Inspect races at suspension

- A published continuation can resume on another thread before `await_suspend` returns. Once published, the awaiter may have been destroyed. Finish initialization before publishing, provide synchronization, and avoid touching expired state afterwards.
- Map completion, cancellation and abandonment to the single decision that transfers responsibility for resumption or cleanup. Quiesce queued callbacks before destroying their target. A stop request alone cannot establish quiescence. Checking `done()` on a handle cannot synchronize a race.
- Trace `this`, reference parameters, spans and captures across each suspension. A capturing coroutine lambda may outlive its closure even if the lambda captures a smart pointer by value. Prefer an explicit owning value parameter where ownership is required.
- Release locks before a potential suspension. Check executor affinity on resumption, reentrancy, error propagation and whether any blocking wait prevents progress on the same executor.

## Review case — abandoned task

A caller immediately drops a task while its callback is queued. Determine whether the task contract allows detachment, cancels and drains, or transfers ownership to a scheduler. Verify that late completion cannot resume a destroyed frame and that the result and frame are each released exactly once. Use the existing runtime's test controls.
