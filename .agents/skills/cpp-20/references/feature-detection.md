# Verify the feature actually used

## Check three separate facts

1. **Contract.** Read the supported minimum for this target and its consumers. A compiler default above that minimum can conceal a portability defect. Distinguish ISO and extension modes. Neither acceptance in a newer mode nor recognition of a flag establishes the promised dialect.
2. **Front end.** Inspect the driver and effective invocation, including per-source overrides. In a conforming C++20 mode `__cplusplus` is `202002L`. For MSVC check `_MSVC_LANG` and whether `/Zc:__cplusplus` is in effect. Check the relevant `__cpp_*` macro and revision, such as `__cpp_concepts` or `__cpp_impl_coroutine`.
3. **Library and runtime.** Identify the actual headers, standard library, sysroot and linked runtime. Look for `__cpp_lib_*` in the relevant header or C++20 `<version>`. Check the required **value** for the operation. For example, coroutine syntax and `__cpp_lib_coroutine` cover different parts of the implementation. A header can exist with its contents disabled in the current mode.

## Example capability check

This isolated C++20 example asks for the C++20 span revision and exercises the operation. Keep probes outside shared C++17 headers unless the existing contract explicitly needs conditional compilation.

```cpp
#include <version>
#if !defined(__cpp_lib_span) || __cpp_lib_span < 202002L
#error "This check needs the C++20 span revision"
#endif
#include <span>
constexpr int samples[] = {4, 8};
static_assert(std::span{samples}.subspan<1>().front() == 8);
```

Check the vendor's implementation table and defect history when a macro lags an implementation. Reproduce the exact operation in the target context. For runtime-backed functionality such as time zones, validate linking and data availability on the deployment platform as well.

## Common false positives

- A Clang version alone does not identify libc++ versus libstdc++. Check the selected library even when the compiler stays fixed.
- `__has_include` tests availability of a header. It cannot establish the API revision or runtime support.
- `std::expected`, `std::ranges::to`, `std::generator`, `std::print` and the standard library module `import std;` belong to C++23. A vendor backport does not make them portable C++20.
- A missing feature warrants a precise compatibility report. Follow an existing fallback policy if one applies. Do not silently add a polyfill or raise toolchain requirements.
