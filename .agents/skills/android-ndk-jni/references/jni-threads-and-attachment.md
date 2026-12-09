# JNI threads and attachment

- JNIEnv belongs to one attached thread; never share/cache it for another thread. Cache JavaVM, call GetEnv on the current thread, AttachCurrentThread/AttachCurrentThreadAsDaemon only if needed, handle errors, and detach only threads your code attached before thread exit.

- Prefer managed-created threads when they need Java work; for native-created threads use explicit attachment ownership/TLS cleanup where appropriate. Do not detach a Java-owned caller or detach with active Java frames.

- Native callbacks can arrive concurrently, reentrantly and after cancellation; preserve lifetime of refs and deliver UI actions on the appropriate managed thread. Never assume a native thread is Android main or a Go goroutine is bound to the same OS thread.

- Test actual native-created threads, repeat attach/detach, callback failures and shutdown; CheckJNI does not replace reasoning about races.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/invocation.html
