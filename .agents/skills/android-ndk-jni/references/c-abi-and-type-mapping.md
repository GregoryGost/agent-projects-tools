# JNI and C ABI type mapping

- Use generated headers or verified JNI signatures and exact jni.h types; jint/jlong are fixed-width JNI types, not arbitrary C long/intptr_t. Map signedness, jboolean, jsize, array bounds and UTF encodings explicitly.

- Use extern "C" for required C-linkage entrypoints in C++; JNIEXPORT/JNICALL or RegisterNatives signatures must match exactly. Avoid exposing C++ STL/exceptions or Go-specific runtime types through an unversioned C ABI.

- Use fixed-width fields and explicit lengths/ownership in cross-language interfaces; check size/alignment/offset for structs on each target, pointer width and overflow before conversions. Opaque handles are not interchangeable with object references.

- Test boundary extremes, null/error cases, correct signatures and ABI across actual clients; no unsafe pointer cast to silence warnings.

## Primary sources

- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/types.html
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/ndk/guides/abis
