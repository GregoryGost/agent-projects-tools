# Android NDK JNI rules

Activate only through exact android_ndk_jni.md Active Rules entry, android-ndk-jni Active Stack Profiles entry, or enabled Android NDK JNI Profile naming the exact pair. File presence is not activation.

## Required skills

- android-ndk-jni

## Engineering constraints

- Establish actual JVM/native declarations, generated headers, registration and loader, target API/ABI/page-size matrix, NDK/compiler/linker, packaging and selected native language(s). Verify real consumers, not only a cross-build.
- Prove ownership, allocator pairing, pointer/buffer bounds and lifetime, thread-local JNIEnv, global/local/weak references, pending exceptions, thread attachment/detachment, callback registration and shutdown order. No exceptions or panics across an unsupported ABI.
- Define borrowed versus duplicated/transferred FDs, exact success/failure transfer point and single close owner. Stop and drain all users before closing shared handles; cancellation alone does not prove a native call returned.
- Validate every packaged and transitive SO's target ABI, native API availability, ELF/loader/dependency and page-size requirements, APK/AAB split alignment and actual 4/16-KB runtime as required. No fixed 4096 assumption or blind pickFirst/keep flags.
- Do not unload a library with active native threads, callbacks, references or runtime. For Go c-shared apply active go-cgo runtime-residence contract; stop component work, not the resident Go runtime. Do not introduce Go, C++, CMake or Kotlin merely from skill activation.
- Use authorized scoped build, symbol/ELF inspection and actual Android runtime checks. Report missing checks as NOT VERIFIED and preserve request routing and project ownership gates.
- Coordinate with independently active c-core/c-build/c-concurrency/c-testing for C, cpp-core/cpp-cmake/cpp-testing for C++, cmake-core for CMake, kotlin-core for Kotlin, go-core/go-cgo/go-testing for Go, android-gradle for packaging, android-testing for platform evidence, android-security for trust boundaries. No native language or build system is implied.
- Use focused android-ndk-jni references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.
