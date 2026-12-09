# Errors, panic and foreign unwinding

Map routine errors into the existing API's documented status codes, output parameters and lifetime of error text; distinguish timeout/cancel, invalid state/input, native errors and internal faults when the contract needs them. Document output validity on failure, partial allocation and ownership after transfer. Do not expose Go error interfaces or Go pointer-bearing values as arbitrary retained C objects.

cgo can capture errno as a second result of a C call; errno may remain nonzero on success, so interpret it only if the function's primary return convention indicates failure. Capture native thread-local error state in the same call/wrapper (e.g. GetLastError or WSAGetLastError as appropriate). For native string errors define bounded encoding, ownership, concurrent access and matching release; no global shared last-error buffer without a contract.

Prevent foreign exceptions or nonlocal jumps across Go frames. Contain C++ exceptions in the C++ wrapper, map expected Go failures to a status. An unhandled panic in Go code can terminate the entire host; if the public contract calls for recovery, use defer/recover on the panicking goroutine at the exported boundary, ensure safe rollback and map to a defined error. Recovery cannot catch runtime fatal errors, native UB, arbitrary process signals, or panics on other goroutines. Do not silently continue after a violated invariant or claim recovery guarantees process survival.

**Bad:** treat any nonzero errno as failure; let longjmp or a C++ exception cross Go; call log.Fatal for a routine library error.
**Good:** check the documented native return value, map error without leaking internal addresses/data, release partial resources and ensure callers can distinguish valid outputs.

Test both success with stale errno and failure; exercise output and cleanup contracts, recoverable panics only when specified and fatal scenarios in a separate process. See [cmd/cgo](https://pkg.go.dev/cmd/cgo), [Go specification](https://go.dev/ref/spec#Handling_panics) and platform/library docs.
