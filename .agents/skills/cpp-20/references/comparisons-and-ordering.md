# Equality, ordering and rewritten operators

## Audit the relation before choosing syntax

- Decide what constitutes equality, equivalence and ordering for the caller. A defaulted comparison includes base subobjects and non-static data members in declaration order, including caches and bookkeeping fields that may not belong to the domain relation.
- A defaulted `operator<=>` can cause an implicit defaulted `operator==` when no equality operator is explicitly declared under the applicable rules. A hand-written three-way comparison supplies no such guarantee. Check whether a generated operator is deleted by a non-comparable subobject.
- Review rewritten and reversed candidates for `==`, `!=` and relational expressions with both operand orders. Verify conversions, hidden friends and heterogeneous calls on the selected compiler, including applied defect reports.
- Distinguish strong, weak and partial ordering. With a partial order, an unordered pair can satisfy neither less-than, greater-than nor equality. Never infer equality just because neither operand is less.

## Example

```cpp
#include <compare>
#include <concepts>

struct Reading {
    double value;
    auto operator<=>(const Reading&) const = default;
};
static_assert(std::same_as<decltype(Reading{1} <=> Reading{2}),
                           std::partial_ordering>);
static_assert(Reading{1} == Reading{1});
```

When NaNs are admitted, ordinary floating-point less-than over unrestricted inputs does not provide the strict weak ordering required by sorting and ordered containers. Determine the project's policy for unordered values. Test equivalence classes, symmetry of equality, irreflexivity and transitivity, including transitivity of comparator equivalence. If keys are hashed, verify equal keys hash equally.

For shared C++17 headers, preserve the existing comparison surface. Adding an unguarded spaceship declaration changes the required dialect. Compare the behavior of existing callers before replacing hand-written operators.
