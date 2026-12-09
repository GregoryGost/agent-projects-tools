# C ABI, type mapping and exports

Read actual C declarations, generated headers and consumers for each target: data model, widths, signedness, calling convention, struct alignment/padding/offsets, exported symbols, library/CRT and version contract. Use fixed-width types where an ABI needs fixed width, size_t for actual native sizes and uintptr_t for opaque integer handles where available. Do not assume Go int matches C int, long, bool, or a Windows HANDLE. Check range before narrowing; no Go-specific types leaking into public Go APIs via package-local C types (same named C type in two Go packages is not the same Go type).

cgo supports C declarations and type conversions with limits. Bitfields, unions, flexible arrays, misaligned fields, zero-sized trailing fields and packed layouts may not have a directly usable Go field representation; use checked C accessors/copies when necessary. Use typed C wrappers for variadic functions, macros and calls through function pointers. No direct C++ class ABI; C++ wrappers use extern "C", explicit calling convention when required, opaque ownership and contained exceptions. Respect actual C/C++ translation units.

For //export, keep the same-file preamble declarations-only (except legitimate version-documented cases, not external symbol definitions); put native definitions in a separate C source or suitable other translation unit. Include the generated header matching the built artifact in real native consumers, avoid divergent hand-maintained prototypes. Exported multiple returns may create a generated struct; prefer an existing stable C contract, not arbitrary Go struct/slice exports. _GoString_ is for scoped Go-originated strings; native callers cannot construct it as a general string ABI. Special cgo JNI/CoreFoundation/EGL typedef representations may be uintptr; follow documented C-side operations and correct zero representation.

**Bad:** cast a packed native struct to a similar Go struct and assume layout; copy an old generated header across architectures.
**Good:** validate sizeof/offsetof and actual calling/link contract, use accessors for unsupported layouts, compile/link and call actual C (and C++ if supported) consumers against the exact artifact.

Sources: [cmd/cgo](https://pkg.go.dev/cmd/cgo), [build modes](https://pkg.go.dev/cmd/go#hdr-Build_modes) and independently active C core ABI guidance.
