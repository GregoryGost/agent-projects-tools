# Span, extents and storage ownership

A `std::span<T>` describes contiguous live elements. Copying it copies the view. A `const std::span<T>` can still allow element writes. Use `std::span<const T>` for read-only access through the view.

## Validate before constructing or slicing

- Establish the owner, live object count, alignment and lifetime before forming a pointer/count pair. Reject invalid signed lengths before conversion. Distinguish elements, bytes and capacity. A container's reserved capacity does not extend its live range.
- For a static extent, verify that a runtime source has exactly the required count before conversion. Validate indices and slice bounds before use. C++20 span access and slicing rely on preconditions and provide no portable exception on a bad index.
- For an explicit element count, validate `offset <= size` before using `count <= size - offset`. This avoids overflow in an unchecked sum. An empty view may have a non-null data pointer.

The [standard subspan operation](https://timsong-cpp.github.io/cppwp/n4861/span.sub) also accepts `std::dynamic_extent` to mean the remaining elements after a valid offset. Preserve that option for interfaces that support it. The example below takes only exact counts, so it rejects the sentinel. Avoid passing a converted negative length as an accidental request for the entire tail.

```cpp
#include <cstddef>
#include <optional>
#include <span>

constexpr auto slice(std::span<const int> input, std::size_t offset,
                     std::size_t count) -> std::optional<std::span<const int>> {
    if (offset > input.size() || count > input.size() - offset)
        return std::nullopt;
    return input.subspan(offset, count);
}
constexpr int data[] = {3, 5};
static_assert(slice(data, 2, 0).has_value());
static_assert(!slice(data, 2, 1));
static_assert(!slice(data, 1, std::dynamic_extent));
static_assert(std::span{data}.subspan(1, std::dynamic_extent).size() == 1);
```

## Check every escape

The result above borrows the caller's data even inside `optional`. Trace returns, storage in members, reallocation, callbacks, queues and suspension. A read-only span may be constructible from a temporary container. Its elements can disappear at the end of the full expression. A coroutine taking a span by value still borrows the elements.

Use `size_bytes()` or `std::as_bytes` where the operation actually consumes object representation. Check padding, representation and byte order separately. A byte view supplies neither a serialization format nor permission to create arbitrary typed objects in that storage.
