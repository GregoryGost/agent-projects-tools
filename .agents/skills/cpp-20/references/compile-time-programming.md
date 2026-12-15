# Constant evaluation and template arguments

| Construct | Check |
| --- | --- |
| `constexpr` function | Verify a representative constant expression and the runtime path when supported. Calls may run at runtime. |
| `consteval` function | Immediate invocations must be constant expressions. Check all callers, default arguments and wrappers before narrowing a public interface. |
| `constinit` variable | Require static initialization for static or thread storage duration. The variable can still be mutable. Establish synchronization for later writes. |
| `std::is_constant_evaluated()` | Use an ordinary conditional to choose evaluation paths. In the condition of `if constexpr` it evaluates to true. Preserve results under trial constant evaluation. |

## Example

```cpp
#include <cstddef>
#include <type_traits>

struct Shape { std::size_t rows, columns; };
template<Shape S>
consteval std::size_t cells() { return S.rows * S.columns; }

constexpr int offset(int n) { return n + 1; }
constinit int next_id = offset(0);

static_assert(cells<Shape{2, 3}>() == 6);
static_assert(!std::is_const_v<decltype(next_id)>);
```

For a class non-type template parameter, verify structural type requirements, including public non-mutable bases and non-static data members of permitted types. Check template argument equivalence and object identity rules. User-written equality alone cannot determine specialization identity. Consider the number of instantiations and ABI exposure.

C++20 permits some transient allocations during constant evaluation. Verify the exact operation, release storage within that evaluation and prevent dangling results. Check the selected library's constexpr support separately. A runtime test alone cannot establish constant evaluability.

For review, include an ordinary runtime input where applicable, one valid constant input and a failing boundary where a diagnostic is required. Do not introduce global startup validation or force runtime input into a compile-time interface.
