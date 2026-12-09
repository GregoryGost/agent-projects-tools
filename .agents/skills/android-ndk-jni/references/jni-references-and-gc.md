# JNI references and GC

- Local references normally live for the native call and owning thread; do not retain them asynchronously or compare raw jobject values for identity (use IsSameObject). On attached native threads local refs can persist until detach; delete in loops or use local frames. Check EnsureLocalCapacity/PushLocalFrame failure when reserving many references; JNI only guarantees a minimum of 16 local slots on entry.

- Use NewGlobalRef for retained strong references, check failure/pending exception and DeleteGlobalRef only after all users drain. Weak global refs do not keep objects alive; promote with NewLocalRef or NewGlobalRef, then handle null/failure before use; checking the weak reference alone is racy with GC.

- jmethodID/jfieldID are not jobject references; cache against valid class lifetime with suitable class reference/loader policy. Do not rely on GC to close external resources.

- Check repeated calls/callbacks, local-frame pressure, weak-reference collection, release and shutdown; use CheckJNI/JNI heap tooling when supported.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
