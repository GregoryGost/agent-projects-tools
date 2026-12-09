# CGO build, linker and target matrix

Read actual go.mod/go.work, installed toolchain, build tags, go env (GOOS GOARCH CGO_ENABLED CC CXX and relevant target variants), native compiler/linker/SDK/sysroot, pkg-config and native dependency versions. cgo is a toolchain capability, not a material activation signal. Verify executable, c-shared or c-archive support for each selected platform/version, package main and generated exports as applicable. Preserve target architecture, ABI, libc/CRT, minimum OS/API level and linker/loader contract. For Android verify NDK target/API, packaged ABI and actual device/emulator loader constraints; no Android requirement on other targets.

Cross builds require the correct C/C++ target compiler and libraries; host headers or pkg-config results cannot be assumed target-compatible. Inspect #cgo constraints, CFLAGS/CPPFLAGS/CXXFLAGS/LDFLAGS, environment, compiler/linker invocation, internal/external link mode and dynamic dependencies. Use scoped flags; never silently disable CGO, weaken accepted flags with broad CGO_*_ALLOW, add insecure loader search paths, switch libc or change the toolchain to make a build pass. Distinguish system/link-time dependencies from runtime resolution (RPATH/RUNPATH, install names, DLL search paths only where applicable). Keep shared-library exports and generated headers in sync.

Go's build cache may not notice changes to externally linked native libraries or headers outside tracked package inputs. Inspect dependency provenance and use an approved targeted rebuild or go build -a when needed; no unconditional cache purge. Inspect actual produced architecture, exported symbols, runtime dependencies and consumer linkage using project-supported tools (readelf/objdump/nm, otool, dumpbin or equivalents). A host build or cross-compile alone is not runtime verification. Respect command/cache/network/artifact policy; cleanup only owned temporary outputs.

**Bad:** use host gcc for a different target; use CGO_ENABLED=0 as proof the cgo path builds; check only the generated .h.
**Good:** verify target compiler and SDK and compile/link a real native caller; run on each required supported target or report NOT VERIFIED.

Sources: [cmd/cgo](https://pkg.go.dev/cmd/cgo), [cmd/go build modes and caching](https://pkg.go.dev/cmd/go), [Go toolchain](https://go.dev/doc/toolchain), target compiler/SDK docs. Coordinate independently active c-build/cmake-core for their actual scope.

## Go package and external-build details

For import "C", the Go build selects cgo files using the cgo build constraint; C/C++/assembly/Fortran companion files in the package are compiled by the appropriate tools according to cmd/cgo. Inspect actual package placement and generated files; external source/header changes are not necessarily tracked. Native dependency flags may be set with #cgo target constraints and #cgo pkg-config; inspect PKG_CONFIG and target sysroot for cross builds. cgo combines linker flags across participating packages and expands the documented ${SRCDIR} token, so verify effective command and flag scope rather than assuming a local directive affects only one linker input. Do not run go tool cgo or edit generated _cgo_export.h as the default build workflow; use the authoritative source and go build/project workflow.

For external library changes, an authorized go build -a forces recompilation of the packages in that build; also rebuild the changed native artifact and verify the actual linked/loaded library. A new compile against an old .so or a stale header is not a valid test.
