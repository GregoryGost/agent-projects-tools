---
name: android-ndk-jni
description: "Use for Android NDK, JNI and ART, native ABI/ELF, threads and JVM references, memory and FD ownership, prebuilt libraries, 16 KB pages and runtime diagnostics."
---

# Android NDK JNI

Read AGENTS.md, CODEX_PROJECT.md and actual relevant source/configuration. Apply android_ndk_jni.md only when independently active. File presence, SDK/library presence or mention in a task is not activation. This standalone skill has no required material dependencies.

## Workflow and engineering defaults

1. Establish actual JVM/native declarations, generated headers, registration and loader, target API/ABI/page-size matrix, NDK/compiler/linker, packaging and selected native language(s). Verify real consumers, not only a cross-build.
2. Prove ownership, allocator pairing, pointer/buffer bounds and lifetime, thread-local JNIEnv, global/local/weak references, pending exceptions, thread attachment/detachment, callback registration and shutdown order. No exceptions or panics across an unsupported ABI.
3. Define borrowed versus duplicated/transferred FDs, exact success/failure transfer point and single close owner. Stop and drain all users before closing shared handles; cancellation alone does not prove a native call returned.
4. Validate every packaged and transitive SO's target ABI, native API availability, ELF/loader/dependency and page-size requirements, APK/AAB split alignment and actual 4/16-KB runtime as required. No fixed 4096 assumption or blind pickFirst/keep flags.
5. Do not unload a library with active native threads, callbacks, references or runtime. For Go c-shared apply active go-cgo runtime-residence contract; stop component work, not the resident Go runtime. Do not introduce Go, C++, CMake or Kotlin merely from skill activation.
6. Use authorized scoped build, symbol/ELF inspection and actual Android runtime checks. Report missing checks as NOT VERIFIED and preserve request routing and project ownership gates.

Load only relevant references. Verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Native architecture and boundaries | references/native-architecture-and-boundaries.md |
| NDK toolchains and native API levels | references/ndk-toolchains-and-api-levels.md |
| Android ABIs and ELF | references/android-abis-and-elf.md |
| JNI and C ABI type mapping | references/c-abi-and-type-mapping.md |
| JNI registration and loading | references/jni-registration-and-loading.md |
| JNI references and GC | references/jni-references-and-gc.md |
| JNI threads and attachment | references/jni-threads-and-attachment.md |
| JNI callbacks and class loaders | references/jni-callbacks-and-classloaders.md |
| JNI exceptions and error boundaries | references/jni-exception-handling.md |
| JNI strings, arrays and buffers | references/strings-arrays-and-buffers.md |
| Native memory ownership | references/native-memory-ownership.md |
| Android FD ownership | references/file-descriptors-and-ownership.md |
| Native concurrency and shutdown | references/native-concurrency-and-shutdown.md |
| Native library and runtime lifecycle | references/native-library-lifecycle.md |
| CMake and external native builds | references/cmake-and-external-builds.md |
| Prebuilt SOs and packaging | references/prebuilt-libraries-and-packaging.md |
| ELF symbols, visibility and linker | references/elf-symbols-and-linking.md |
| 4 KB and 16 KB page-size compatibility | references/page-size-compatibility.md |
| Go c-shared integration on Android | references/go-c-shared-integration.md |
| JNI performance engineering | references/jni-performance.md |
| Native diagnostics and sanitizers | references/native-diagnostics-and-sanitizers.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Coordinate with independently active c-core/c-build/c-concurrency/c-testing for C, cpp-core/cpp-cmake/cpp-testing for C++, cmake-core for CMake, kotlin-core for Kotlin, go-core/go-cgo/go-testing for Go, android-gradle for packaging, android-testing for platform evidence, android-security for trust boundaries. No native language or build system is implied.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.

When independently active, network-core and protocol/network-stack skills own packet and socket contracts, network-dataplane owns stage ownership and forwarding, while Android NDK JNI retains JNI references, native FD transfer, ABI and thread/runtime lifecycle. No networking or VPN is implied.
