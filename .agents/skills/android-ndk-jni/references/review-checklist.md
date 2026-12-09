# Android NDK JNI critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Establish actual JVM/native declarations, generated headers, registration and loader, target API/ABI/page-size matrix, NDK/compiler/linker, packaging and selected native language(s). Verify real consumers, not only a cross-build.
- [ ] Prove ownership, allocator pairing, pointer/buffer bounds and lifetime, thread-local JNIEnv, global/local/weak references, pending exceptions, thread attachment/detachment, callback registration and shutdown order. No exceptions or panics across an unsupported ABI.
- [ ] Define borrowed versus duplicated/transferred FDs, exact success/failure transfer point and single close owner. Stop and drain all users before closing shared handles; cancellation alone does not prove a native call returned.
- [ ] Validate every packaged and transitive SO's target ABI, native API availability, ELF/loader/dependency and page-size requirements, APK/AAB split alignment and actual 4/16-KB runtime as required. No fixed 4096 assumption or blind pickFirst/keep flags.
- [ ] Do not unload a library with active native threads, callbacks, references or runtime. For Go c-shared apply active go-cgo runtime-residence contract; stop component work, not the resident Go runtime. Do not introduce Go, C++, CMake or Kotlin merely from skill activation.
- [ ] Use authorized scoped build, symbol/ELF inspection and actual Android runtime checks. Report missing checks as NOT VERIFIED and preserve request routing and project ownership gates.

## Task-specific coverage

- [ ] Native architecture and boundaries: Validate end-to-end startup, calls, failure, shutdown and real consumer ABI. Use language-specific materials when independently active. See [reference](native-architecture-and-boundaries.md).
- [ ] NDK toolchains and native API levels: Build and load on required oldest/newest supported APIs and ABIs; report missing device coverage. See [reference](ndk-toolchains-and-api-levels.md).
- [ ] Android ABIs and ELF: Verify installation/loading and calls per required ABI; an emulator for x86_64 does not exercise ARM code. See [reference](android-abis-and-elf.md).
- [ ] JNI and C ABI type mapping: Test boundary extremes, null/error cases, correct signatures and ABI across actual clients; no unsafe pointer cast to silence warnings. See [reference](c-abi-and-type-mapping.md).
- [ ] JNI registration and loading: Test cold and repeated component initialization and minified release equivalent; distinguish process-wide library loading from session startup. See [reference](jni-registration-and-loading.md).
- [ ] JNI references and GC: Check repeated calls/callbacks, local-frame pressure, weak-reference collection, release and shutdown; use CheckJNI/JNI heap tooling when supported. See [reference](jni-references-and-gc.md).
- [ ] JNI threads and attachment: Test actual native-created threads, repeat attach/detach, callback failures and shutdown; CheckJNI does not replace reasoning about races. See [reference](jni-threads-and-attachment.md).
- [ ] JNI callbacks and class loaders: Test registration failure, concurrent unregister, callback reentry, class loading and minified release. Stop admission and drain before deleting refs. See [reference](jni-callbacks-and-classloaders.md).
- [ ] JNI exceptions and error boundaries: Test thrown managed callback, failed allocation/lookup, invalid arguments and cleanup; retain causal error without exposing secrets. See [reference](jni-exception-handling.md).
- [ ] JNI strings, arrays and buffers: Test empty/null/large/invalid data, non-ASCII and embedded NUL, concurrent access and failure cleanup; measure before zero-copy optimization. See [reference](strings-arrays-and-buffers.md).
- [ ] Native memory ownership: Test allocation failure, repeated setup/close, concurrent close/access and retained memory under representative runtime; inspect native heap separately from managed. See [reference](native-memory-ownership.md).
- [ ] Android FD ownership: Test duplicate/transfer failure, cancellation before/after acceptance, repeated sessions and FD reuse; inspect actual descriptor count and ownership traces without dumping unrelated data. See [reference](file-descriptors-and-ownership.md).
- [ ] Native concurrency and shutdown: Test concurrent start/stop, stop from callback, stale callbacks, cancellation and repeated restarts; measure actual thread/FD state. See [reference](native-concurrency-and-shutdown.md).
- [ ] Native library and runtime lifecycle: Validate repeat sessions, failed startup, owner teardown and process restart. A successful stop does not prove a library can unload. See [reference](native-library-lifecycle.md).
- [ ] CMake and external native builds: Verify actual compile/link commands, output ELF and final APK/AAB plus runtime per required ABI. See [reference](cmake-and-external-builds.md).
- [ ] Prebuilt SOs and packaging: Install/load actual target artifacts on supported runtime combinations, including 16 KB where required; report uncovered SO/ABI. See [reference](prebuilt-libraries-and-packaging.md).
- [ ] ELF symbols, visibility and linker: Preserve unstripped symbols for ndk-stack/LLDB and compare final packaged stripped ELF to expected ABI; runtime load and native calls required. See [reference](elf-symbols-and-linking.md).
- [ ] 4 KB and 16 KB page-size compatibility: Record each ABI/SO/artifact hash, ELF and packaging checks and observed runtime page size. Required missing combinations are NOT VERIFIED. See [reference](page-size-compatibility.md).
- [ ] Go c-shared integration on Android: Validate actual Java↔JNI↔C↔Go calls, callbacks from real native threads, per-ABI ELF/packaging/page-size and repeat connect/stop/error. Pure Go tests and cross-build alone are insufficient. See [reference](go-c-shared-integration.md).
- [ ] JNI performance engineering: Compare before/after release-like runtime measurements, correctness, memory/FD/GC costs and tail latency; report conditions and unsupported targets. See [reference](jni-performance.md).
- [ ] Native diagnostics and sanitizers: Preserve sanitized diagnostics and stop owned processes; report unavailable tools/runtime as NOT VERIFIED. See [reference](native-diagnostics-and-sanitizers.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.
