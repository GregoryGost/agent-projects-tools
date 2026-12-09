# Synchronization and cross-language reentrancy

Reconstruct the lock order and happens-before relations across both languages, including callback and destructor paths. A Go mutex only protects participants using its protocol; C atomics and Go atomics over the same address are not automatically a portable shared-memory synchronization contract. Prefer a single documented synchronization domain or a native API that owns its native atomic operations. Check alignment, representation, ordering and lifetime of shared fields. Go GC barriers are not general C write barriers.

Never hold a lock across a call that can synchronously re-enter code needing that lock, unless a verified protocol makes it safe. Check native locks too: Go callbacks invoking another C call may re-enter a native library holding its own lock. Avoid joining a thread or waiting for the current callback from within that callback. Design a stop request separately from drain when reentrancy requires it. Do not make a stop timeout equivalent to quiescence.

**Bad:** mutex.Lock(); call native library; native callback attempts the same mutex. Another failure: check active flag, then release lock, then start using data which stop has already freed.
**Good:** establish admission/lease before access, use an explicit in-flight completion barrier, release locks before reentrant calls as permitted by the API, then drain before freeing. Avoid introducing a registry or lock-free queue without a real need.

Validate real concurrent native/Go accesses, callback reentry, stop/start overlap, lock inversion and callback self-stop. Go race alone does not establish native race freedom. Sources: [Go memory model](https://go.dev/ref/mem), [sync](https://pkg.go.dev/sync), [race detector](https://go.dev/doc/articles/race_detector); use C core and independently selected C concurrency guidance for native operations.
