# JNI registration and loading

- Read System.loadLibrary order, SONAME/DT_NEEDED, class-loader context, exported JNI_OnLoad/entrypoints and selected registration style. Prefer explicit RegisterNatives in JNI_OnLoad when appropriate; verify descriptors and return JNI version/error.

- Resolve classes/method IDs in correct loader context; handle lookup/registration failure and pending exceptions. Store JavaVM for thread attachment, never global JNIEnv. Keep only required exports using version script/visibility as compatible.

- Inspect release R8/consumer keep rules for names/signatures used by native lookup or callbacks. No broad keep-all or manual edits to generated headers.

- Test cold and repeated component initialization and minified release equivalent; distinguish process-wide library loading from session startup.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/invocation.html
- https://developer.android.com/ndk/guides/symbol-visibility
