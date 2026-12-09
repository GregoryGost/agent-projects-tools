# Official CGO sources and version gates

Use the selected installed Go toolchain and module language level, target OS/arch, compiler/SDK and actual native API; do not enforce latest versions. Use versioned pkg.go.dev docs (select the actual release), local GOROOT doc/source and release notes for exact contracts. The following primary sources organize the research; recheck when a version-dependent or disputed claim matters.

| Contract | Primary source |
| --- | --- |
| cgo syntax, C type mapping, flags, exports, pointer passing and optimizations | https://pkg.go.dev/cmd/cgo |
| Opaque handles | https://pkg.go.dev/runtime/cgo |
| Pinning, thread affinity, reachability, cleanup and native traceback | https://pkg.go.dev/runtime |
| Unsafe pointer/string/slice operations | https://pkg.go.dev/unsafe |
| Go synchronization | https://go.dev/ref/mem |
| GC and runtime metrics | https://go.dev/doc/gc-guide ; https://pkg.go.dev/runtime/metrics |
| Build modes, build flags/cache, toolchain | https://pkg.go.dev/cmd/go ; https://go.dev/doc/toolchain |
| Signals and mixed Go/C hosts | https://pkg.go.dev/os/signal |
| File and RawConn contracts | https://pkg.go.dev/os#File ; https://pkg.go.dev/syscall#RawConn |
| Race and native instrumentation | https://go.dev/doc/articles/race_detector ; https://pkg.go.dev/cmd/go ; https://clang.llvm.org/docs/ ; https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html |
| POSIX/Linux descriptor semantics | https://pubs.opengroup.org/onlinepubs/9799919799/ ; https://man7.org/linux/man-pages/man2/dup.2.html ; https://man7.org/linux/man-pages/man2/close.2.html |
| Windows handles (when relevant) | https://learn.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-duplicatehandle ; https://learn.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-closehandle |
| Android/JNI (when relevant) | https://developer.android.com/reference/android/os/ParcelFileDescriptor ; https://developer.android.com/training/articles/perf-jni ; https://developer.android.com/ndk/guides |
| Runtime mechanism, not API | https://go.dev/src/runtime/cgocall.go ; https://go.dev/src/runtime/proc.go ; inspect matching release tag and upstream cgo tests |
| Unload limitation, upstream tracking (not specification) | https://github.com/golang/go/issues/11100 |
| Examples and supplemental guidance | https://go.dev/wiki/cgo (check against normative versioned docs) |

## Version boundaries

- Go 1.7: runtime.KeepAlive. Does not pin.
- Go 1.17: runtime/cgo.Handle and unsafe.Slice. https://go.dev/doc/go1.17
- Go 1.20: unsafe.String, StringData, SliceData. https://go.dev/doc/go1.20
- Go 1.21: runtime.Pinner, revised nested/retained pointer rules; build-time GOEXPERIMENT=cgocheck2 replaces runtime cgocheck=2. https://go.dev/doc/go1.21
- Go 1.24: #cgo noescape and nocallback annotations and runtime.AddCleanup; verify the exact toolchain before using. https://go.dev/doc/go1.24
- For other versions or features, consult https://go.dev/doc/devel/release and the matching API/source. Buildmode/sanitizer availability is target-dependent, not a version-independent capability.

Go implementation details, wiki examples, historical proposal/issue comments, and empirical tests are not contractual guarantees. Platform APIs are conditional; do not impose Linux, Android, POSIX or Windows semantics on another target. Verify native vendor contracts rather than assuming generic C semantics.
