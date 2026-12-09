# CGO validation and native test strategy

Use the project's declared commands, permissions, effective Go/compiler/target versions and real CGO build. Select checks matching changed contracts; do not require all tools or target variants for unrelated edits. Run on the final saved snapshot with actual tags, native libs and build mode. Required unavailable/skipped or mismatched checks are NOT VERIFIED.

- go vet and selected gopls analyzers can catch some unsafe/cgo mistakes, not prove lifetime. Use ordinary go test with CGO_ENABLED=1 for affected packages as supported; do not claim a pure-Go fallback covers native behavior. A _test.go file cannot directly import "C" in normal cgo use; use the existing binding/native fixture or scoped non-test bridge as appropriate.
- Default GODEBUG=cgocheck=1 checks common pointer violations. From Go 1.21 the thorough check is selected at build time (GOEXPERIMENT=cgocheck2), not GODEBUG=cgocheck=2. Verify toolchain support; build the actual artifact under the required check. Do not use cgocheck=0 or suppression to pass validation. Checks cannot find all native retention or lifetime bugs.
- Go -race instruments supported Go code; it is not proof of native race freedom. For -asan/-msan and native ASan/LSan/UBSan/TSan, verify supported GOOS/GOARCH/compiler, linked runtimes, instrumentation of affected native libraries, compatibility and symbolization. Do not assume Go race and native TSan, or arbitrary sanitizers, can be combined; use separate compatible builds. Uninstrumented libraries and allocation domains remain coverage gaps. Valgrind only if suitable for the actual runtime/target.
- For changed imported C ABI, exercise the actual Go-to-C binding with the selected native library. For changed exported ABI, compile/link/run a native test consumer against the generated header/artifact. Test calls from real foreign threads and reentrant callbacks when supported. Cross-build/symbol checks do not prove execution on target. For fatal runtime, invalid pointer or host-failure tests use disposable subprocesses and check exit behavior; do not deliberately corrupt the working host or unload the Go runtime in acceptance.
- Use matching deterministic success/failure/partial-init, zero/boundary lengths, overflow, registration failures and drain races, cancellation/blocking, FD ownership/reuse, callback after stop, supported restart and leak tests. Assert actual observable outcomes, not only lack of a crash. Check asynchronous completion rather than sleeps. Cleanup owned test processes, files, handles, native allocations and artifacts.

Example command shapes (only if authorized/supported; substitute the actual package scope and target):
```sh
CGO_ENABLED=1 go test -count=1 ./affected/...
GOEXPERIMENT=cgocheck2 CGO_ENABLED=1 go test -count=1 ./affected/...
```

Select separate race/sanitizer configurations where relevant: the actual toolchain's supported go test -race, go test -asan or go test -msan flags, not an assumed combination. For c-shared/c-archive, rebuild the actual library and run the native host tests against that exact artifact.

Sources: [cmd/cgo](https://pkg.go.dev/cmd/cgo), [Go 1.21](https://go.dev/doc/go1.21), [cmd/go](https://pkg.go.dev/cmd/go), [race detector](https://go.dev/doc/articles/race_detector), [Clang sanitizer docs](https://clang.llvm.org/docs/), [GCC instrumentation](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html).
