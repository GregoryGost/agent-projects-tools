# Cooperative cancellation and worker lifetime

## Follow the state from request to join

- Identify each `std::stop_source`, the associated `std::stop_token` and the worker's actual token. Copies can share a stop state. A default token has no stop state. A request is sticky for the state, so a restarted operation needs a suitable fresh state.
- `std::jthread` supplies its token as the leading argument when the invocation is supported. A callable accepting no token can still run. If joinable, the destructor requests stop and then joins. A worker blocked on unrelated I/O or ignoring the token may delay that join indefinitely.
- Locate every wait, queue operation, retry and external call. Show how each can finish under stop. For a stop-aware `std::condition_variable_any` wait with a predicate, the returned Boolean reports the predicate. Define which result wins when data and stop are both observable.
- Ensure shared state exists before starting the worker and outlives its last access. Members are destroyed in reverse declaration order, after the destructor body. Check early teardown in that body, partial construction, replacement of a joinable worker and destruction on the worker's own thread.

## Avoid callback deadlocks

A `std::stop_callback` can execute synchronously during a successful stop request, or immediately during registration if stop was already requested. Its destructor may wait for an invocation running on another thread. Never assume a fixed callback thread or registration order. Check lock ownership at registration, request and teardown. Keep cleanup safe on reentry and prevent exceptions escaping the callback.

## Example observable contract

This C++20 example observes a stop even if the request precedes the wait. The predicate never becomes true. The main thread reads the result only after joining and returns a failure status on a missed stop even when assertions are disabled.

```cpp
#include <condition_variable>
#include <cstdlib>
#include <mutex>
#include <stop_token>
#include <thread>

int main() {
    std::mutex mutex;
    std::condition_variable_any ready;
    bool stopped = false;
    std::jthread worker([&](std::stop_token token) {
        std::unique_lock lock(mutex);
        const bool available = ready.wait(lock, token, [] { return false; });
        stopped = !available && token.stop_requested();
    });
    worker.request_stop();
    worker.join();
    return stopped ? EXIT_SUCCESS : EXIT_FAILURE;
}
```

For a project test, control the worker's progress to cover both registration orders and the data-ready race. Include an external test timeout. Demonstrate that no callback retains destroyed state after shutdown.
