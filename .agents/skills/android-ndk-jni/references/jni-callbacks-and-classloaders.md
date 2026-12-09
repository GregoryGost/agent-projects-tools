# JNI callbacks and class loaders

- Resolve app classes in JNI_OnLoad or a managed-origin context with correct class loader; FindClass on an attached native thread can use system loader and fail for app classes. Cache valid class/method IDs and global refs deliberately, or use explicit loader if required.

- Define callback registration token, target owner, allowed thread, delivery ordering and reentrancy. Do not hold non-reentrant locks across arbitrary managed callback; prevent stale session callbacks and keep owners alive through in-flight calls.

- Check pending exception after method lookup/call and choose documented propagation/report/clear policy. Native-created threads lack a managed caller to receive an exception automatically.

- Test registration failure, concurrent unregister, callback reentry, class loading and minified release. Stop admission and drain before deleting refs.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
