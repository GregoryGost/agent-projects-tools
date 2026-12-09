# Native memory ownership

- For every native/managed buffer record allocator, owner, size, access region, retention, synchronization and release routine. Pair allocation/free within same compatible allocator; avoid mixing malloc/new/Go allocations or assuming GC knows native ownership.

- Prefer explicit copy for short-lived managed or foreign memory when lifetime cannot be proven. Use bounded lengths and checked arithmetic; zero-copy requires valid pin/reference and synchronization contract. Never retain stack or borrowed pointers after call.

- Use RAII/scoped cleanup when language supports it; partial initialization unwinds only acquired resources. For native handle wrapper, define close idempotency and concurrent in-flight drain; finalizers are fallback at most.

- Test allocation failure, repeated setup/close, concurrent close/access and retained memory under representative runtime; inspect native heap separately from managed.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/ndk/guides/memory-debug
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
