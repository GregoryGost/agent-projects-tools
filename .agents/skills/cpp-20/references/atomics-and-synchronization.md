# Atomic operations and synchronization

## Prove the protocol

Identify the protected data and write down which operation publishes it, which read observes that publication and why object lifetime covers all accesses. A relaxed counter can count events without making adjacent payload writes visible. Preserve a correct mutex-based design unless a different mechanism solves a demonstrated problem.

- For atomic waiting, identify the value being waited on, the operation changing it and the matching notification. Use a valid load ordering for `wait`. Publishing data with a release store and observing that value with an acquire operation can establish visibility. Notification alone cannot publish the payload or make an unchanged value satisfy the wait.
- A value that changes A → B → A may leave a waiter asleep. If each transition matters, require a protocol that retains events or distinguishes generations, including wraparound. Account for shutdown while waiting. C++20 atomic wait has no built-in stop-token or timeout parameter.
- For `std::atomic_ref<T>`, verify that `T` is trivially copyable, the object satisfies `required_alignment` and outlives every referring wrapper. While any wrapper exists, access that object exclusively through corresponding atomic references. Do not concurrently create overlapping whole-object and subobject atomic references. Check the target's lock-free guarantees separately.
- `std::atomic<std::shared_ptr<T>>` can publish ownership safely. Mutation of `T` still needs its own synchronization. Check where final deletion may run and whether it can block or reenter the caller.

## Select the right invariant

| Primitive | Contract to verify | Example failure |
| --- | --- | --- |
| `std::latch` | One countdown with exactly the planned arrivals | Failed startup leaves the waiter blocked |
| `std::barrier` | Repeated phases with matching participants, completion and any `arrive_and_drop` | A cancelled participant skips the next required arrival |
| `std::counting_semaphore` | Permit bounds and balanced acquisition/release on every exit | An exception leaks a permit or a duplicate release exceeds the maximum |
| `std::binary_semaphore` | At most one outstanding permit, no mutex ownership semantics | Two producers release an already available permit |

For a semaphore, allow for spurious failure of `try_acquire`. For a barrier, check the implemented completion semantics and avoid relying on an unspecified completion thread. For all primitives, verify progress and object lifetime independently of race freedom.
