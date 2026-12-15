# Ranges, views and iterator validity

## Trace the whole pipeline

1. Identify the base range and each adaptor. Determine which objects own elements, store references, or capture additional state. A view may own its base. Support for adapting rvalue containers varies with adoption of P2415R2. Check both the implementation and the contract.
2. Work out when evaluation happens. Constructing a pipeline may defer almost all work. A transformation can execute again on another dereference. Preserve predicate and projection validity, capture lifetimes and ordering without assuming exactly-once side effects.
3. Determine whether each step preserves input, forward, random-access, contiguous, sized and common range properties. A preliminary distance calculation can exhaust a single-pass source. End sentinels may have different types from iterators.
4. Track iterator dependencies on both the elements and the view object. Filter and transform iterators may use a parent view to access its callable. Keeping only the original container alive can be insufficient.

## Inspect algorithm results

```cpp
#include <algorithm>
#include <concepts>
#include <ranges>
#include <vector>

using Values = std::vector<int>;
using Result = decltype(std::ranges::find(Values{1, 2}, 2));
static_assert(std::same_as<Result, std::ranges::dangling>);
static_assert(std::ranges::borrowed_range<Values&>);
static_assert(!std::ranges::borrowed_range<Values>);
```

A borrowed range allows iterators to survive the destruction of the range wrapper where the underlying storage remains valid. It gives no protection against reallocation, erasure or destruction of that storage. An lvalue passed to an algorithm can still be a local about to go out of scope.

## Review cases

- A returned lazy filter captures a function parameter by reference. Trace its use at iteration time, including after the factory returns.
- Check mutation through a filter iterator. Changing an element so it no longer satisfies the predicate violates the C++20 filter iterator contract. Also check cached positions after mutation.
- Exercise empty input, no matches, repeated traversal where supported, projection of references versus values and early termination. Validate exceptions at the point where work runs.
