# Native architecture and boundaries

- Map managed → JNI → native/foreign runtime boundaries and direction of callbacks. Identify actual declarations, data/ABI contracts, entrypoints, native module lifetimes, threads and every resource owner. JNI is not a general C ABI or FFI to arbitrary Go pointers.

- Choose the smallest sufficient native boundary; avoid per-field JNI crossings and unnecessary marshalling. Keep implementation details private and return explicit results/errors. Separate Android loader/API issues from native logic.

- Document one ownership table for buffers, refs, handles and FD (origin, borrow/transfer, retention, close, failure path); distinguish runtime lifetime from component session lifetime.

- Validate end-to-end startup, calls, failure, shutdown and real consumer ABI. Use language-specific materials when independently active.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/design.html
- https://developer.android.com/ndk/guides/abis
