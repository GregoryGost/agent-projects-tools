# JNI strings, arrays and buffers

- GetStringUTFChars/NewStringUTF use modified UTF-8, not arbitrary UTF-8 bytes; validate encoding or use explicit UTF-16/byte conversion for external strings. Always release acquired chars/array elements per contract, even when isCopy is false.

- Array element access may copy or pin; choose region APIs for bounded copies, avoid blocking or arbitrary JNI calls in critical regions, and define read/write/release mode. Check null, bounds, signed lengths and overflow.

- DirectByteBuffer shares native storage; establish capacity, bounds, order, owner and valid lifetime through all consumers. NewDirectByteBuffer does not automatically transfer/free native allocation. Handle unsupported address/null and prohibit use after free.

- Test empty/null/large/invalid data, non-ASCII and embedded NUL, concurrent access and failure cleanup; measure before zero-copy optimization.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/functions.html
