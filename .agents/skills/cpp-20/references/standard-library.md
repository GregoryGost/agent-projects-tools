# C++20 library review

Check the selected implementation and the operations actually used. Support can arrive in stages within a single header. Use [feature detection](feature-detection.md) for the applicable feature revisions.

## Text and source information

- For `std::format`, check argument types, format specification and custom formatter lifetime. Implementations applying P2216R3 check format strings at compile time for the affected overloads. If the project accepts a runtime pattern, check the existing `std::vformat` path and handling of `std::format_error`, output size and allocations.
- `std::format_args` can refer to an argument store and borrowed objects. Keep both alive through formatting. Do not retain a temporary store for deferred logging. Check truncation and the returned full size when using `format_to_n`. It does not append a null terminator.
- For `std::source_location`, a default argument using `current()` is intended to capture the call site. Forward that value through wrappers when the original caller matters. Check actual provider output and the project's source path disclosure policy. Avoid relying on exact function-name spelling.

## Object representations and bits

- `std::bit_cast` requires equal sizes and trivially copyable source and destination types. Verify the destination can represent the produced bits and account for padding and indeterminate bits. Preserving an object representation does not perform numeric conversion, byte swapping or lifetime management of unrelated storage.
- `std::endian::native` can differ from both common orders. Handle the actual supported platforms. For protocols, verify explicit widths, shifts, signedness and byte order with known byte sequences. `std::byteswap` is a C++23 facility.
- For `std::bit_ceil`, check representability before evaluation. For `std::popcount` and related operations, verify unsigned input width and promotion behavior.

## Dates and time

Validate calendar dates with the relevant `ok()` check. Month arithmetic can produce invalid dates. Distinguish an instant, a local civil time and an elapsed interval. Use a monotonic clock for elapsed deadlines when required. For time zones, verify the deployed database and define behavior for a missing zone, ambiguous local time and skipped local time.

```cpp
#include <bit>
#include <chrono>
using namespace std::chrono;
static_assert((2024y / February / 29).ok());
static_assert(!(2023y / February / 29).ok());
static_assert(std::popcount(0b1011u) == 3);
```

An accepted calendar expression leaves time-zone conversion and chrono formatting unverified. Exercise those operations only where the project uses them.
