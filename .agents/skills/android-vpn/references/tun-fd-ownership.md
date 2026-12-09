# TUN FD ownership

- Builder.establish returns an owned ParcelFileDescriptor on success. Decide whether Java keeps ownership (getFd borrows), duplicates (each owner closes its own FD, same underlying open file description), or transfers via detachFd (raw FD owner must close); adoptFd takes ownership. Never use borrowed FD after wrapper close.

- Write acceptance point for JNI/C/Go/other engine and cleanup on every failure, including native startup failure after detach. Do not duplicate merely to avoid deciding ownership; all remaining TUN references matter to interface lifetime.

- Stop admission, wake I/O with documented mechanism, drain/join and close exactly once per owned descriptor. Closing in another thread is not proof blocked I/O stopped; stale integer may refer to another object. Handle revoke and replacement idempotently.

- Test startup failure at each transfer step, repeated stop, handover, native callback and descriptor reuse; compare owned FD/thread counts after quiescence. Coordinate active android-ndk-jni/go-cgo when applicable.

## Primary sources

- https://developer.android.com/reference/android/os/ParcelFileDescriptor
- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/VpnService
- https://man7.org/linux/man-pages/man2/close.2.html
