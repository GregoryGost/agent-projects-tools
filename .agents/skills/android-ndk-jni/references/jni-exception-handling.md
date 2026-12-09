# JNI exceptions and error boundaries

- Check JNI operations with documented failure/exception semantics; after Call<Type>Method/CallStatic<Type>Method always check for pending exceptions (ExceptionCheck or ExceptionOccurred), even when a return value appears valid. Distinguish null/error sentinel from pending Java exception; managed exceptions do not unwind native frames. Most JNI calls are forbidden while an exception is pending; use only documented allowed cleanup/exception functions.

- For managed-origin calls, preserve or translate an exception according to API contract; do not clear blindly and return success. For native-origin callbacks explicitly report/clear/terminate according to defined policy before further JNI calls. Never let C++ exception or Go panic escape an unsupported C/JNI boundary.

- Ensure cleanup is safe when exceptions are pending, including release of arrays/strings/refs as permitted. Do not rely on C++ RAII destructors that call arbitrary Java methods while pending.

- Test thrown managed callback, failed allocation/lookup, invalid arguments and cleanup; retain causal error without exposing secrets.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
