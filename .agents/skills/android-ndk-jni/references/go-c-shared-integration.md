# Go c-shared integration on Android

- For an actual Go consumer/library, coordinate independently active go-cgo, go-core and C boundary materials. Verify supported Go release/buildmode/GOOS=android/GOARCH, selected NDK compiler/API and generated C header for each ABI. Do not assume Linux c-shared artifact is Android-compatible.

- Keep JNI/ART references separate from Go handles/pointers. JNI local ref cannot survive call; native callback context must use supported Go handle or C-owned storage under go-cgo rules, not arbitrary Go pointer retention. Verify allocator and thread-attachment ownership through all layers.

- Define FD acceptance point across Kotlin→JNI→C→Go including startup failure, and one close owner per descriptor. Native stop must wake/drain Go operations and callbacks before release; never dlclose a live Go c-shared runtime. No context timeout as proof of native termination.

- Validate actual Java↔JNI↔C↔Go calls, callbacks from real native threads, per-ABI ELF/packaging/page-size and repeat connect/stop/error. Pure Go tests and cross-build alone are insufficient.

## Primary sources

- https://pkg.go.dev/cmd/cgo
- https://pkg.go.dev/runtime/cgo
- https://pkg.go.dev/cmd/go
- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/guide/practices/page-sizes
