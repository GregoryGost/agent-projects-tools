# Concepts, requirements and overload selection

## Express what the caller needs

- Start with the expressions used by the algorithm. Preserve the required value category, constness, return type, exception guarantee and iterator category. Prefer a standard concept when it describes exactly the required semantics.
- A simple requirement checks that an expression is valid. A type requirement names a type. A compound requirement can check `noexcept` and a constraint on `decltype((expression))`. A nested requirement asserts a constraint. Merely writing a Boolean expression as a simple requirement checks its validity, even when its value is false.
- Put rejection checks in dependent contexts. Invalid non-dependent code may be a hard error. A requirement invalid for every possible substitution can make the program ill-formed without a diagnostic.
- Verify semantics that compilation cannot prove, including equality preservation, strict weak ordering and multi-pass behavior. Avoid overconstraining a single-pass operation.

## Preserve ordering

C++20 compares normalized constraints through the identity of atomic constraints and equivalent parameter mappings. Reuse a named concept in the refining constraint. Repeating logically equivalent expressions at different source locations can make overloads ambiguous.

```cpp
#include <concepts>

template<class T>
concept Counted = requires(const T& x) {
    { x.count() } -> std::same_as<int>;
};

template<Counted T> constexpr int rank_of(const T&) { return 1; }
template<Counted T> requires std::copyable<T>
constexpr int rank_of(const T&) { return 2; }

struct Item { int count() const; };
static_assert(Counted<Item> && !Counted<int>);
static_assert(rank_of(Item{}) == 2);
```

Check redeclarations for consistent constraint form and order. Logically equivalent rewrites may be ill-formed without a diagnostic. For changes to SFINAE, abbreviated templates or public overloads, compare actual calls for the intended type, a near miss, a more constrained type and any supported customization. Verify overload selection as well as successful compilation.
