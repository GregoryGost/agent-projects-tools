# Buffers, strings and zero-copy

Specify length and capacity separately, in bytes or elements, whether a terminator is included, encoding, writable span, alignment, null/empty policy and ownership. Validate externally supplied lengths before converting to int, C.int, size_t or multiplying by element size. Reject negative, overflowing or unrepresentable values; verify actual storage, not merely a plausible length. A non-null pointer does not prove a readable/writable range. Do not take &slice[0] when empty; pass the representation allowed by that API.

C.GoString reads through a terminator; use explicit bounded length for binary/untrusted input. C.GoStringN and C.GoBytes take C.int lengths; use checked conversion and avoid silent truncation for larger spans. C.CString copies embedded NUL bytes but conventional C string consumers stop at the first one; validate or use an explicit-length API. Never let a C writer overrun the supplied capacity.

unsafe.Slice (Go 1.17+) and unsafe.String (1.20+) alias storage, not copy it. unsafe.SliceData and unsafe.StringData (1.20+) have distinct nil/empty contracts. Check nil/length combination, integer range, actual allocation extent and alignment. The Go string view requires unchanged bytes for its entire life; a mutable native buffer cannot be treated as an immutable string. A native realloc/free invalidates all borrowed aliases. A Go slice view of C memory does not extend native lifetime. No unbounded append into foreign storage or implicit Go ownership.

**Bad:** return unsafe.Slice over a borrowed callback buffer that is freed/reused after callback return.
**Good:** copy the valid extent before returning or implement a documented borrow scope whose owner outlives every access. For async Go buffers see pointer-passing-and-pinning.md. Compare copies vs zero-copy only when the measurement justifies complexity.

Test length 0, nil with positive length, maximal/overflowing lengths, nonterminated strings, embedded NUL, malformed encoding if required, native release/reuse and concurrent access. See [unsafe](https://pkg.go.dev/unsafe) and [cmd/cgo](https://pkg.go.dev/cmd/cgo).
